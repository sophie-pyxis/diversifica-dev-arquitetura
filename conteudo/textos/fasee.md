# ideia
## A palavra "pacote" esconde três cortes diferentes
A primeira passada juntou quatro lacunas em três ondas. Para subir daí, é preciso separar palavras que a reunião usa como se fossem uma só.

::: definicao Cinco palavras, uma por pergunta
**Lacuna**: uma diferença entre o que existe hoje e o que o alvo pede. Responde *o que falta?*

**Pacote de trabalho**: um grupo de lacunas fechadas juntas porque só juntas mudam a vida de alguém. Responde *o que se compra de uma vez?*

**Projeto**: a forma de executar um pacote, com equipe, contrato e datas. Responde *quem faz, e como?*

**Estado intermediário**: a organização inteira, funcionando, depois de um ou mais pacotes. Responde *como se trabalha enquanto o resto não chega?*

**Parada**: um estado intermediário em que se aceitaria ficar. Responde *e se o dinheiro acabar aqui?*
:::

As definições são desta aula. A mais esquecida é a última. Todo plano tem estados intermediários, porque o tempo passa e as coisas chegam em dias diferentes. Poucos têm paradas, porque uma parada precisa ser desenhada.

Os três cortes ficam assim. Entre lacuna e pacote, o critério é **resultado**. Entre pacote e projeto, o critério é **execução**: um pacote pode ter três contratos, e um contrato pode atender dois pacotes. Entre estado e parada, o critério é **autonomia**. Quem usa um critério só para os três acaba com pacotes no formato do organograma ou do edital.

## O que o padrão diz, e até onde esta aula o leu
A fase E pertence ao ADM, o método do TOGAF, padrão do The Open Group, com direitos reservados. A página pública do padrão informa a edição, a estrutura em partes e a correção técnica de maio de 2025 [@c220]. Os capítulos do ADM, onde a fase é descrita, pediram cadastro quando tentamos lê-los, em 29 de dezembro de 2026. **Não os abrimos.** Tudo o que segue é explicação desta aula, apoiada em pesquisa e em auditorias, e não resumo do capítulo.

O papel da fase, na leitura usada no curso, cabe em uma frase: receber as diferenças achadas nas fases anteriores e devolver um conjunto de pacotes, com os estados por onde a organização vai passar. A escolha de quais diferenças merecem dinheiro é assunto de [aula:lacuna]. O calendário financiado é assunto de [aula:fasef]. O ciclo inteiro está em [aula:togaf].

## O plano desenhava o destino e esquecia quem viaja
A pesquisa sobre arquitetura corporativa reclamou cedo de um buraco nos planos. Sabine Buckl e colegas, da Universidade Técnica de Munique, notaram em 2009 que os planos mostravam os estados futuros e deixavam de lado o projeto de tecnologia, que é quem transforma um estado no outro. Propuseram um desenho de roteiro que traz os projetos para dentro da figura e um modelo que diz que informação esse desenho exige [@buckl2009].

Um ano depois, Stephan Aier e Bettina Gleichauf, da Universidade de St. Gallen, apontaram um problema vizinho: os modelos deixavam a empresa transparente e a **transformação** opaca. Eles separaram dois relógios. Um diz quando o modelo foi escrito. O outro diz quando o que ele descreve vale. E propuseram um conjunto de operações para descrever a diferença entre o modelo de hoje e o de amanhã [@aier2010].

Os dois relógios resolvem uma briga comum. "Esse desenho está errado, o cadastro único não existe." O desenho pode estar certo, para 2028. Todo estado intermediário precisa de duas datas escritas no canto: quando foi desenhado e a partir de quando vale.

Aier e Jan Saat olharam depois como seis organizações planejavam de fato a transformação com modelos. Os processos não eram iguais. Eles os agruparam e os ligaram à forma que a arquitetura corporativa tinha em cada casa, e concluíram que o processo de planejar deve ser ajustado a essa forma [@aier2011]. Lemos só os resumos dos três trabalhos. Eles sustentam a existência do problema, e não provam que um roteiro bem desenhado dá resultado melhor.

## A mesma ideia apareceu no software em 1978
Quem programa conhece a queixa. A equipe atrasou, quis entregar uma parte e descobriu que nenhuma parte funcionava antes de tudo estar pronto. David Parnas abriu um artigo com essa frase, em 1978, e a versão de revista saiu no ano seguinte [@parnas1979]. A resposta dele foi projetar, antes do programa, a lista de quem **usa** quem. Uma peça A usa a peça B quando A só cumpre o que promete se existir uma B correta.

Se essa lista não tem círculo, as peças se organizam em níveis. Cada nível, com tudo o que está abaixo, é um pedaço que se pode testar e usar. Parnas propôs quatro condições para deixar A usar B. A fica mais simples por isso. B não fica muito mais complicada por não poder usar A. Existe um pedaço útil com B e sem A. E ninguém consegue imaginar um pedaço útil com A e sem B [@parnas1979].

Troque "peça" por "lacuna" e as duas últimas condições viram perguntas de parede para a fase E:

- **Há alguém que se beneficie de B sem A?** Se há, B pode ficar em um pacote anterior.
- **Há alguém que se beneficie de A sem B?** Se há, a seta entre as duas é mais fraca do que a equipe pensa.

A troca é desta aula. Parnas escreveu sobre programas, e uma organização tem gente, contrato e hábito, que não cabem em uma lista de uso. O que passa de um mundo ao outro é a ordem do trabalho: primeiro se decide que subconjuntos precisam funcionar, e depois se desenham as peças.

## Três formas de depender pedem três formas de agrupar
A seta esconde uma diferença. A teoria das organizações, com James Thompson, em 1967, separou três formas de interdependência, e a revisão de Bathallath e colegas mostra como a pesquisa sobre projetos de tecnologia as adotou [@bathallath2016, p. 71]. Lemos a revisão, e não o livro de Thompson.

| Forma | O que acontece | Na rede de laboratórios desta aula | Consequência para o pacote |
|---|---|---|---|
| Em comum | As duas partes não conversam, e ambas sustentam o mesmo resultado | Aviso de amostra perdida e agenda | Podem ir em qualquer ordem |
| Em sequência | A saída de uma é a entrada da outra | Cadastro, depois etiqueta | A ordem é obrigatória; o pacote, não |
| Recíproca | Cada uma precisa da outra | Regra de assinatura e formato do laudo | Mesmo pacote, ou uma delas é cortada em duas |

A terceira linha é a que gera a frase "todos prontos para começar assim que o anterior terminar". Ela tem conserto, e ele está na seção "Linha a linha".

## Por que duas metades podem valer menos que nada
A ideia de pacote tem uma justificativa econômica, e ela vem de fora da tecnologia. Paul Milgrom e John Roberts estudaram sistemas em que as partes se **complementam**: fazer mais de uma aumenta o ganho de fazer mais da outra. Usaram essa matemática para examinar a passagem para a manufatura moderna e a organização de uma empresa concreta, a Lincoln Electric [@milgrom1995].

Em letras: seja $v(S)$ o valor mensal de ter fechado o conjunto $S$ de lacunas. Duas lacunas $a$ e $b$ se complementam quando

$$ v(\{a,b\}) - v(\{b\}) > v(\{a\}) - v(\varnothing) $$

O ganho de ter $a$ é maior para quem já tem $b$. A desigualdade tem três graus, e cada um pede uma decisão.

| Grau | Exemplo em uma rede de laboratórios | Valor de cada parte sozinha | Decisão |
|---|---|---|---|
| Fraco | Agenda única e aviso por mensagem | As duas já servem; juntas servem mais | Podem ficar em pacotes separados |
| Forte | Cadastro único e etiqueta com código | O cadastro sozinho não muda a vida de ninguém | Mesmo pacote |
| Hostil | Laudo só no telefone, sem ajuda para quem não usa telefone | A primeira sozinha piora a vida de parte das pessoas | Mesmo pacote, e a segunda chega antes ou junto |

O terceiro grau é o que mais escapa. Nele, $v(\{a\})$ é negativo. A organização entrega, comemora, e um grupo de pessoas fica pior que antes. Nenhum gráfico de progresso mostra isso, porque o progresso é real.

::: limite Complementaridade é hipótese, e precisa de prova no seu caso
O artigo de Milgrom e Roberts oferece uma teoria e a aplica a exemplos. Ele não mede se as lacunas da sua empresa se complementam. Quem diz "é tudo ou nada" costuma ter interesse no tudo. Peça o caso concreto: que pessoa fica pior se fizermos só a primeira metade?
:::

## Vizinhas que cuidam do resto
- Quem espera quem, e como descobrir as esperas que ninguém declarou: [aula:dependencia].
- A fila ótima quando um item destrava outro: [aula:portfolio].
- O tamanho da troca, de uma vez ou aos poucos: [aula:bigbang].
- Qual jornada vai na frente: [aula:primeirajornada].
- A conta de manter o antigo e o novo: [aula:dualrun].
- O critério para passar de uma onda à seguinte: [aula:marcos].

O que sobra, e fica aqui: **como desenhar as fronteiras** dos pacotes, para que cada parada se sustente sozinha.

# imagine
## O que a reforma ensina e o que ela esconde
**Onde acerta.** O cano vem antes da pia, e isso não se negocia. A cozinha inteira vale mais que meia cozinha e meio banheiro. E a família dorme ali todas as noites: não existe "período de obras" fora da vida.

**Onde engana.** Na casa, quem paga, quem decide e quem aguenta a poeira são as mesmas pessoas. Em uma organização, a diretoria escolhe a ordem, a equipe de tecnologia executa e o balcão de atendimento convive com o meio pronto. Quem sofre o estado intermediário raramente está na sala em que ele é desenhado.

**O que esconde.** A reforma sugere que toda etapa terminada soma. Há obras em que uma etapa terminada **subtrai**. Quebrar a parede que separava a sala do quarto é progresso para quem quer uma sala maior, e é a perda de um quarto para quem dormia nele. Se a obra parar ali, a casa tem um cômodo a menos.

## A pergunta que a imagem deixa
Antes de derrubar qualquer parede, a família poderia perguntar: "se o dinheiro acabar no dia seguinte, a gente mora bem assim?" É a pergunta desta aula inteira. Ela é feita antes, com o martelo ainda na caixa, porque depois a resposta já não muda nada.

# preveja
## Quatro previsões que costumam sair erradas
A pergunta da primeira passada tinha uma resposta certa, porque as setas estavam escritas. Na vida real, a previsão falha antes: nas setas que ninguém escreveu e no valor que todo mundo supõe.

**"Cada lacuna tem uma ou duas dependências, mais ou menos iguais."** Elas se concentram. Pär Carlshamre e colegas examinaram cinco produtos de cinco empresas, com 20 requisitos prioritários de cada um. Cerca de 20% dos requisitos respondiam por 75% das ligações, e poucos não se ligavam a nada [@carlshamre2001]. São requisitos de produto, e não lacunas de arquitetura; a transposição é desta aula. A lição prática é procurar primeiro os poucos itens em que quase tudo encosta. O agrupamento se decide em volta deles.

**"Depois de mapeadas, as dependências ficam quietas."** Sameer Bathallath e colegas revisaram a literatura sobre dependências entre projetos de tecnologia e descrevem uma rede que continua mudando com o tempo. Separam três dificuldades: os tipos de dependência, o modo como elas interagem e o efeito que têm sobre custo e benefício [@bathallath2016]. O pacote desenhado em janeiro foi desenhado para a rede de janeiro.

**"O valor sobe a cada pacote entregue."** Pode descer. A seção "Veja acontecer" traz uma conta em que o terceiro pacote deixa a rede pior do que estava com dois, e só o quarto compensa. O plano tem um vale no meio, e ninguém o vê quando a apresentação mostra o começo e o fim.

**"Comprar pronto encurta tudo."** Encurta a construção e acrescenta uma contratação. A dependência não sai da parede: muda de dono. Mais adiante há a conta de quantos meses de ganho são precisos para a troca valer.

## Faça a sua antes de continuar
A Rede Jatobá é fictícia, com 34 postos de coleta de exames. O laudo demora cinco dias e a promessa é de dois. A equipe achou nove lacunas:

| Letra | Lacuna | Espera por |
|---|---|---|
| A | Um cadastro só por pessoa | nada |
| B | Etiqueta com código na coleta | A |
| C | Laudo assinado em formato digital | nada |
| D | Laudo entregue no telefone | A, C, I |
| E | Agenda que respeita a capacidade das máquinas | G |
| F | Aviso no mesmo dia quando a amostra se perde | B |
| G | Aparelhos que conversam com o sistema | B |
| H | Painel do prazo | G |
| I | Atendimento para quem não usa telefone | nada |

Anote três previsões. Quantas paradas possíveis existem, contando "não fazer nada" e "fazer tudo"? Se cada área ficar com as suas lacunas, o plano anda? E, se o dinheiro acabasse na metade, onde você gostaria de estar?

A primeira resposta surpreende quase todo mundo: são **59**. Existem 512 conjuntos possíveis de nove lacunas, e as setas eliminam 453. As que sobram são muito mais do que uma diretoria consegue discutir. Agrupar serve, antes de tudo, para reduzir 59 conversas a sete.

# rodar
## O primeiro agrupamento seguiu o organograma e deu um nó
A Rede Jatobá começou pelo caminho natural. Cada área pegou as suas lacunas.

| Pacote da área | Lacunas | Depende de |
|---|---|---|
| Recepção | A cadastro, E agenda, I atendimento | Laboratório |
| Coleta | B etiqueta, F aviso | Recepção |
| Laboratório | C assinatura, G aparelhos, H painel | Coleta |
| Digital | D laudo no telefone | Recepção, Laboratório |

Leia a última coluna em círculo. A recepção espera o laboratório, porque a agenda precisa saber quanto as máquinas aguentam. O laboratório espera a coleta, por causa da etiqueta. A coleta espera a recepção, por causa do cadastro. Três áreas competentes, e nenhuma pode terminar.

Repare no que aconteceu. **Entre as nove lacunas não há círculo algum.** A corrente é reta: cadastro, etiqueta, aparelhos, agenda. O nó nasceu no agrupamento, quando o começo e o fim da corrente foram parar na mesma caixa. Quem olha só o quadro das áreas conclui que o problema é técnico e pede um ensaio, como na primeira passada. Aqui o remédio era cortar em outro lugar.

```svg alt="Dois quadros com as mesmas quatro lacunas em corrente, cadastro, etiqueta, aparelhos e agenda. No de cima, cadastro e agenda estão na mesma caixa e as setas formam um círculo. No de baixo, a caixa junta cadastro e etiqueta, e as setas só descem para a direita" legenda="A corrente é a mesma nos dois quadros. Em cima, a caixa pega as duas pontas e fecha um círculo. Embaixo, a caixa pega vizinhas, e as setas seguem em um sentido só."
<svg viewBox="0 0 400 396" font-family="system-ui"><rect width="400" height="396" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Caixa nas duas pontas: círculo</text><rect x="14" y="42" width="132" height="136" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><rect x="26" y="54" width="108" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="80" y="78" font-size="15" text-anchor="middle" fill="#e6edf3">cadastro</text><rect x="26" y="128" width="108" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="80" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">agenda</text><rect x="270" y="54" width="116" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="328" y="78" font-size="15" text-anchor="middle" fill="#e6edf3">etiqueta</text><rect x="270" y="128" width="116" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="328" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">aparelhos</text><path d="M134 73H261" stroke="#a9bdd3" stroke-width="2.5"/><path d="M270 73l-11 -6v12z" fill="#a9bdd3"/><path d="M328 92V119" stroke="#a9bdd3" stroke-width="2.5"/><path d="M328 128l-6 -11h12z" fill="#a9bdd3"/><path d="M270 147H143" stroke="#a9bdd3" stroke-width="2.5"/><path d="M134 147l11 -6v12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M134 73H328V147H134"/></circle><path d="M14 200H386" stroke="#33404f" stroke-width="1.5"/><text x="14" y="230" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Caixa em vizinhas: um sentido só</text><rect x="14" y="246" width="132" height="136" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2" stroke-dasharray="7 5"/><rect x="26" y="258" width="108" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="80" y="282" font-size="15" text-anchor="middle" fill="#e6edf3">cadastro</text><rect x="26" y="332" width="108" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="80" y="356" font-size="15" text-anchor="middle" fill="#e6edf3">etiqueta</text><rect x="270" y="332" width="116" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="328" y="356" font-size="15" text-anchor="middle" fill="#e6edf3">aparelhos</text><rect x="270" y="258" width="116" height="38" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="328" y="282" font-size="15" text-anchor="middle" fill="#e6edf3">agenda</text><path d="M80 296V323" stroke="#a9bdd3" stroke-width="2.5"/><path d="M80 332l-6 -11h12z" fill="#a9bdd3"/><path d="M134 351H261" stroke="#a9bdd3" stroke-width="2.5"/><path d="M270 351l-11 -6v12z" fill="#a9bdd3"/><path d="M328 332V305" stroke="#a9bdd3" stroke-width="2.5"/><path d="M328 296l-6 11h12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M80 296V351H328V296"/></circle></svg>
```

## O segundo agrupamento seguiu a pergunta "quem percebe?"
Na semana seguinte, a equipe trocou a pergunta. Em vez de "de quem é?", perguntou "o que uma pessoa passa a conseguir?". Saíram quatro pacotes.

| Pacote | Lacunas | Quem percebe | Depende de |
|---|---|---|---|
| 1. Amostra que não se perde | A, B, F | Quem precisava voltar para colher de novo | nada |
| 2. Laudo na mão | C, I, D | Quem vinha ao posto só para buscar papel | 1 |
| 3. Máquina que conversa | G, H | Quem digitava resultados | 1 |
| 4. Horário que existe | E | Quem esperava na fila com hora marcada | 3 |

O pacote 2 contém a lacuna I, o atendimento para quem não usa telefone. Na primeira versão ela era "da recepção" e viria depois. Colocada ali, ela deixa de ser um gesto de boa vontade e passa a ser condição de entrega. É o grau hostil da tabela da seção anterior, resolvido pela fronteira do pacote.

## Sete paradas, com a conta de cada uma
Com quatro pacotes e três setas, sobram sete estados possíveis. A equipe estimou o custo de cada pacote, em milhares de reais, e o benefício por mês depois de pronto. Para comparar, contou 36 meses de benefício para todos, sem juros. **Números inventados.**

| Pacote | Custo | Benefício por mês | 36 meses menos o custo |
|---|---|---|---|
| 1 | 600 | 30 | 1.080 − 600 = 480 |
| 2 | 300 | 25 | 900 − 300 = 600 |
| 3 | 900 | 20 | 720 − 900 = −180 |
| 4 | 250 | 15 | 540 − 250 = 290 |

Agora as paradas. Cada linha é um lugar onde o dinheiro poderia acabar.

| Parada | Gasto | Benefício por mês | Saldo em 36 meses |
|---|---|---|---|
| Nenhum pacote | 0 | 0 | 0 |
| 1 | 600 | 30 | 480 |
| 1 e 2 | 900 | 55 | 1.080 |
| 1 e 3 | 1.500 | 50 | 300 |
| 1, 2 e 3 | 1.800 | 75 | 900 |
| 1, 3 e 4 | 1.750 | 65 | 590 |
| Todos | 2.050 | 90 | 1.190 |

A tabela muda a conversa em três pontos.

**A parada com dois pacotes é um lugar bom de verdade.** Ela guarda 1.080 dos 1.190 do plano inteiro, 91%, por 900 dos 2.050 de gasto, 44%.

**A parada com três é um vale.** Quem para ali tem 180 a menos do que tinha com dois. O pacote 3 funciona, as máquinas conversam, e a conta piorou.

**Os pacotes 3 e 4 são uma decisão só.** Juntos somam 110. Separados, o primeiro parece um erro e o segundo parece uma pechincha. Se a diretoria aprovar o 3 e deixar o 4 para "avaliar depois", ela comprou o vale.

```svg alt="Linha do saldo em cinco pontos: zero, 480 com o pacote 1, 1.080 com 1 e 2, desce para 900 com 1, 2 e 3, e sobe a 1.190 com os quatro" legenda="A altura é o saldo em 36 meses, em milhares. O ponto verde é uma parada que se defende. O vermelho é o vale: tudo funciona, e a conta é pior que a do ponto anterior."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M34 214.0H386" stroke="#64748b" stroke-width="2"/><polyline points="58,214 134,146 210,61 286,86 362,45" fill="none" stroke="#a9bdd3" stroke-width="3"/><circle cx="58" cy="214" r="8" fill="#94a3b8"/><text x="58" y="198.0" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">0</text><text x="58" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">nada</text><circle cx="134" cy="146" r="8" fill="#6aaeff"/><text x="114" y="129.84" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">480</text><text x="134" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><circle cx="210" cy="61" r="8" fill="#34d399"/><text x="210" y="44.640000000000015" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">1.080</text><text x="210" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">1 e 2</text><circle cx="286" cy="86" r="8" fill="#fb8b8b"/><text x="286" y="116.20000000000002" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">900</text><text x="286" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">1, 2 e 3</text><circle cx="362" cy="45" r="8" fill="#facc15"/><text x="362" y="29.02000000000001" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">1.190</text><text x="362" y="238" font-size="15" text-anchor="middle" fill="#b9c5d2">todos</text><text x="286" y="136.20000000000002" font-size="15" text-anchor="middle" fill="#fb8b8b">o vale</text><text x="200" y="272" font-size="15" text-anchor="middle" fill="#b9c5d2">Saldo em 36 meses, em mil. Números inventados.</text></svg>
```

## A pergunta que sobrou para a diretoria
A reunião começou com nove lacunas e quatro áreas. Terminou com duas perguntas curtas:

1. Aprovamos os pacotes 1 e 2, com direito de parar ali?
2. Quando eles estiverem rodando, aprovamos 3 e 4 **juntos**, por 1.150, para ganhar 110?

A segunda pergunta tem margem pequena. Se o benefício dos dois cair de 35 para 32 por mês, o saldo da dupla fica em $36 \times 32 - 1.150 = 2$, praticamente zero. Isso não manda recusar. Manda medir com cuidado, nos dois primeiros pacotes, se as estimativas da equipe costumam se confirmar. As paradas compram esse tempo de observação. O valor de esperar por informação tem conta própria, em [aula:opcoes].

## Seis mil e quinhentos futuros, e só duas respostas
A equipe não acredita nas próprias estimativas, e faz bem. Oito números entraram na tabela: quatro custos e quatro benefícios. Dê a cada um três valores possíveis, um abaixo, o estimado e um acima. São $3^8 = 6.561$ combinações. Calcule as sete paradas em cada uma e veja qual ganha. A conta foi feita por programa para esta aula.

| Erro admitido em cada número | Ganha "todos" | Ganha "1 e 2" | Ganha qualquer outra |
|---|---|---|---|
| 10% para cima ou para baixo | 84% | 16% | nenhuma vez |
| 20% | 69% | 31% | nenhuma vez |
| 30% | 63% | 37% | nenhuma vez |

A última coluna é a que decide a reunião. Em nenhuma das combinações a melhor resposta deixa de fora os pacotes 1 e 2. **A primeira aprovação não depende de acertar a estimativa.** A segunda depende muito.

As porcentagens não são probabilidades. A conta tratou as combinações como igualmente possíveis e os erros como independentes, e nenhuma das duas coisas é verdade: equipe otimista em um pacote costuma ser otimista nos outros. O que a tabela mostra é até onde a **decisão** aguenta o erro. É uma pergunta mais útil para a diretoria do que "qual é o número certo?".

::: experimento Faça com os seus cartões
Escreva cada lacuna em um cartão e ligue com barbante quem espera quem. Agrupe primeiro por área e procure círculos **entre as caixas**. Depois agrupe pela frase "a partir daqui, uma pessoa consegue...". Conte as paradas possíveis nos dois casos. Se o segundo agrupamento deixar mais de oito paradas, tente juntar pacotes; se deixar uma só, você desenhou uma troca de uma vez.
:::

## Como a rede trabalha em cada parada
Saldo diz se vale a pena parar. Falta dizer se dá para **trabalhar** ali. A equipe escreveu, para as duas paradas que a diretoria levaria a sério, o que cada pessoa encontra na segunda-feira de manhã.

| Pergunta | Parada com 1 e 2 | Parada com os quatro |
|---|---|---|
| Onde está o cadastro certo? | No cadastro único, em todos os 34 postos | No mesmo lugar |
| Como o resultado chega ao laudo? | Digitado por uma pessoa e conferido por outra | Vem do aparelho; uma pessoa confere os casos fora da faixa |
| Como a agenda sabe a capacidade? | Uma planilha, refeita toda sexta-feira | Pela fila real das máquinas |
| Quem atende quem não usa telefone? | Uma pessoa por posto, com horário afixado | A mesma |
| O que ainda se paga do antigo? | O programa de digitação, até o fim do contrato | Nada, depois da retirada |
| Quem é dono da parada? | Lúcia, das operações | Lúcia, das operações |

A segunda coluna tem duas linhas feias: a digitação e a planilha de sexta-feira. Elas **ficam no papel de propósito**. Se a rede parar ali por dois anos, alguém vai digitar por dois anos, e essa pessoa precisa constar do orçamento. Uma parada sem linha feia costuma ser uma parada que ninguém examinou.

# linhas
## A regra das ondas supõe que os pacotes já estão certos
A quinta linha da folha dizia: um pacote só entra quando tudo de que ele depende já foi entregue. Ela funciona depois que alguém desenhou as caixas. Esta seção abre a parte anterior: **que agrupamentos permitem que exista alguma onda?** A resposta cabe em duas provas curtas, e elas viram um teste de parede.

## Juntar duas pontas de uma corrente fecha um círculo
Desenhe as lacunas como pontos e as esperas como setas. Uma seta de $a$ para $b$ quer dizer que $a$ vem antes. Sem círculo, existe pelo menos uma ordem possível, resultado provado em [aula:dependencia]. Agora ponha um grupo $P$ de lacunas dentro de uma caixa e trate a caixa como um ponto só.

::: definicao Grupo sem buraco
Um grupo $P$ é **sem buraco** quando nenhum caminho de setas sai de $P$, passa por alguém de fora e volta a entrar em $P$. O nome é desta aula; a matemática chama essa propriedade de convexidade.
:::

::: teorema Uma caixa só
Em um conjunto de lacunas sem círculo, tratar $P$ como um pacote mantém o plano sem círculo se, e somente se, $P$ é sem buraco.
:::

::: demonstracao
**Com buraco, há círculo.** Se um caminho sai de $P$, visita $x$ de fora e volta, então a caixa vem antes de $x$ e $x$ vem antes da caixa. É um círculo de duas voltas.

**Com círculo, há buraco.** Suponha que surgiu um círculo depois de criar a caixa. Ele passa pela caixa, porque antes dela não havia círculo algum. Siga as setas a partir da caixa. O caminho sai de alguma lacuna de $P$, visita pelo menos uma de fora e retorna a alguma lacuna de $P$. Esse trecho é exatamente um buraco.
:::

No primeiro quadro da Rede Jatobá, a recepção tinha A e E. O caminho A, B, G, E sai da recepção, passa pela coleta e pelo laboratório e volta. O buraco tem dois moradores.

## Quando duas lacunas se pedem, corte uma ao meio
Até aqui o círculo nasceu das caixas. Às vezes ele já está nas lacunas: X precisa de Y, e Y precisa de X. Nenhum agrupamento desfaz isso, a não ser pôr as duas juntas.

Parnas encontrou o mesmo problema entre programas e deu ao conserto o nome de sanduíche. Divide-se uma das peças em duas, de modo que uma metade fique embaixo e a outra em cima [@parnas1979]. Com lacunas: Y vira Y1, o pouco que X realmente precisa, e Y2, o resto, que pode esperar por X. A ordem passa a ser Y1, X, Y2.

O conserto da primeira passada foi exatamente esse. O status queria ver o piloto, e o piloto queria o status. O piloto foi cortado em "ensaio com dez casos" e "piloto medido". O ensaio é a fatia de baixo.

```svg alt="À esquerda, status e piloto com setas nos dois sentidos, formando um círculo. À direita, três faixas empilhadas: ensaio com dez casos embaixo, status no meio e piloto medido em cima, com setas que só sobem" legenda="Leia da esquerda para a direita. O círculo some quando um dos dois é cortado em uma parte pequena, que vem antes, e outra grande, que vem depois."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="96" y="28" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">Um pede o outro</text><text x="292" y="28" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Um foi cortado</text><rect x="30" y="60" width="132" height="50" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="96" y="90" font-size="15" text-anchor="middle" fill="#e6edf3">status</text><rect x="30" y="172" width="132" height="50" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="96" y="202" font-size="15" text-anchor="middle" fill="#e6edf3">piloto</text><path d="M66 110V163" stroke="#a9bdd3" stroke-width="2.5"/><path d="M66 172l-6 -11h12z" fill="#a9bdd3"/><path d="M126 172V119" stroke="#a9bdd3" stroke-width="2.5"/><path d="M126 110l-6 11h12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M66 110V172H126V110Z"/></circle><path d="M196 44V238" stroke="#33404f" stroke-width="1.5"/><rect x="216" y="44" width="170" height="50" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="301" y="74" font-size="15" text-anchor="middle" fill="#e6edf3">piloto medido</text><rect x="216" y="120" width="170" height="50" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="301" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">status</text><rect x="216" y="196" width="170" height="42" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="301" y="222" font-size="15" text-anchor="middle" fill="#e6edf3">ensaio, 10 casos</text><path d="M301 196V179" stroke="#a9bdd3" stroke-width="2.5"/><path d="M301 170l-6 11h12z" fill="#a9bdd3"/><path d="M301 120V103" stroke="#a9bdd3" stroke-width="2.5"/><path d="M301 94l-6 11h12z" fill="#a9bdd3"/><text x="200" y="260" font-size="15" text-anchor="middle" fill="#b9c5d2">Leia a coluna da direita de baixo para cima.</text></svg>
```

O corte só serve se passar por três perguntas. A metade de baixo existe sem a de cima? Ela responde de verdade ao que o outro lado pediu, ou responde a uma versão que ninguém pediu? E alguém ficou responsável pela metade de cima, que agora parece opcional? A terceira pergunta é a que falha. O pedaço que sobra de um sanduíche some da lista com facilidade.

## Várias caixas boas podem formar um conjunto ruim
Seria cômodo examinar uma caixa por vez. Não funciona. Tome quatro lacunas e duas setas: $a$ antes de $b$, e $c$ antes de $d$. Agrupe $\{a, d\}$ e $\{b, c\}$. Nenhuma das duas caixas tem buraco, porque nenhum caminho sai e volta à mesma. Mas a primeira espera a segunda, por causa de $c$ e $d$, e a segunda espera a primeira, por causa de $a$ e $b$.

Isso acontece todos os dias com dois fornecedores. Cada contrato, lido sozinho, está perfeito. O fornecedor X entrega $a$ e precisa de algo do Y para entregar $d$. O Y precisa de $a$ para entregar $b$. Os dois esperam, e os dois têm razão.

Existe um jeito de cortar que nunca dá nó, quando as lacunas não têm círculo entre si. Ele parte das paradas, e não das caixas.

::: definicao Conjunto fechado
Um conjunto $F$ de lacunas é **fechado** quando contém tudo de que seus membros precisam. É o que pode estar pronto em um dado momento sem que nada ali esteja esperando.
:::

::: teorema Fatias entre paradas
Um agrupamento em pacotes pode ser posto em ordem se, e somente se, existe uma sequência de conjuntos fechados $\varnothing = F_0 \subset F_1 \subset \dots \subset F_k$, terminando em todas as lacunas, em que cada pacote é uma fatia $F_i \setminus F_{i-1}$.
:::

::: demonstracao
**Se há sequência, há ordem.** Tome uma seta de $a$ para $b$, com $b$ na fatia $i$. Como $F_i$ é fechado, $a$ está em $F_i$, e portanto em uma fatia de número menor ou igual a $i$. Nenhuma seta aponta de uma fatia posterior para uma anterior. Fazer as fatias na ordem dos números respeita tudo.

**Se há ordem, há sequência.** Ponha os pacotes na ordem possível, $P_1, \dots, P_k$, e chame de $F_i$ a união dos $i$ primeiros. Se $b$ está em $F_i$ e $a$ vem antes de $b$, então $a$ está no mesmo pacote que $b$ ou em um anterior. Logo $a$ está em $F_i$, e $F_i$ é fechado.
:::

A consequência inverte o hábito. A maioria das equipes desenha os pacotes e depois pergunta por onde passar. O teorema diz que dá no mesmo, e é mais seguro, **desenhar primeiro as paradas e chamar de pacote o que há entre uma e outra**. Quem começa pelas paradas não consegue produzir um nó, mesmo que tente.

::: exemplo A Rede Jatobá refeita pelas paradas
Primeira parada desejada: "ninguém volta para colher de novo". Precisa de F e B, que precisam de A. Fechando, {A, B, F}. Segunda: "ninguém vem buscar papel". Precisa de D, que pede A, C e I. O que falta é {C, D, I}. Terceira: "os horários são reais". Precisa de E, que pede G; sobra H, que fica junto de G. Saíram os mesmos pacotes, sem que alguém tenha discutido caixas.
:::

## Paradas podem ser somadas e cruzadas
Duas equipes propõem paradas diferentes. Uma quer {A, B, F}; a outra, {A, C, D, I}. É preciso escolher?

::: teorema União e interseção
Se $F$ e $G$ são fechados, $F \cup G$ e $F \cap G$ também são.
:::

::: demonstracao
Tome $b$ em $F \cup G$ e $a$ de que $b$ precisa. Se $b$ está em $F$, então $a$ está em $F$; se está em $G$, então $a$ está em $G$. Nos dois casos, $a$ está na união. Para a interseção: se $b$ está em $F$ e em $G$, $a$ está em $F$ e em $G$.
:::

A **interseção** é o que as duas equipes querem de qualquer jeito. Na rede, é {A}, o cadastro. Dá para começar por ela hoje, sem resolver a disputa. A **união** é a primeira parada em que as duas ficam satisfeitas. Entre uma e outra está o que de fato se discute. Muita reunião de prioridade termina quando alguém desenha essas duas linhas no quadro.

O teorema fala de dependência, e não de dinheiro nem de gente. A união pode custar mais do que existe, e pode pedir a mesma pessoa em dois lugares.

## As práticas antigas também têm setas, e puxam de volta
Tudo o que foi dito trata do que falta construir. Uma parada também contém o que **já existia**. Erik Brynjolfsson, Amy Renshaw e Marshall van Alstyne, do MIT, desenharam uma ferramenta para isso, a matriz da mudança, que aparece em [aula:kotter] pelo lado de quem conduz as pessoas. Ela põe lado a lado três quadros: as práticas atuais, as desejadas e o encontro entre as duas. Em cada cruzamento marca-se se uma prática reforça ou atrapalha a outra [@brynjolfsson1996].

Duas conclusões deles mexem com esta aula. Um conjunto de práticas que se reforçam é estável, mesmo quando é ruim, e resiste a perder uma peça. E a mudança deve parar **só depois que um bloco antigo inteiro saiu**. Se a pressão acaba com o bloco meio solto, as práticas antigas voltam ao lugar [@brynjolfsson1996].

Isso acrescenta uma condição ao que chamamos de parada. O conjunto fechado garante que nada do novo está esperando. Falta garantir que nada do antigo está **desfazendo**.

::: definicao Parada que se sustenta
Chame de *conflito* o par formado por uma lacuna nova $n$ e uma prática antiga $v$ que a anula. Uma parada $F$ se sustenta quando é fechada e, para cada $n$ de $F$ em conflito com $v$, a retirada de $v$ também está em $F$.
:::

A segunda exigência não pede matemática nova. Crie uma lacuna "retirar $v$" e desenhe uma seta dela para $n$. A parada que se sustenta vira um conjunto fechado comum, e as provas anteriores valem sem mudança. **Retirada é lacuna, com cartão, dono e custo.** Quem deixa as retiradas em um pacote final, chamado "desativação", desenhou paradas em que o antigo continua mandando.

Na Rede Jatobá, a etiqueta com código (B) convive mal com a prancheta em que a coleta anota o nome à mão. Se as duas ficarem, metade das amostras chegará com dois nomes. A retirada da prancheta entra no pacote 1, junto de B. Custa quase nada e ninguém a tinha escrito.

## Achar a melhor parada é um problema resolvido
Dê a cada pacote um número: benefício menos custo no período combinado. Alguns são positivos, outros negativos. A melhor parada é o conjunto fechado de maior soma. Em 1976, Jean-Claude Picard estudou exatamente esse problema: pontos com valores, setas de dependência e o conjunto fechado de valor máximo, que generaliza seleções de projetos com custo comum estudadas antes dele [@picard1976].

Com quatro pacotes, a tabela resolve. O que importa reter é a **forma** da resposta, porque ela protege contra dois erros opostos.

::: teorema Quando vale aceitar um pacote negativo
Seja $F$ uma parada e $S$ um grupo de pacotes que, somado a $F$, ainda é fechado. Se os valores se somam, ir de $F$ a $F \cup S$ melhora o saldo se, e somente se, a soma dos valores de $S$ é positiva.
:::

A prova é uma subtração. A leitura é menos óbvia. Um pacote negativo **não deve** ser recusado por ser negativo, porque pode abrir a porta para outros. E **não deve** ser aprovado sozinho com o argumento de que abre a porta. O que se aprova é $S$ inteiro. No caso da rede, $S$ é a dupla 3 e 4, que soma 110. Aprovar 3 sozinho é aprovar −180 com uma promessa verbal de 290.

::: limite O que a soma ignora
Os benefícios foram tratados como se cada um valesse o mesmo em qualquer companhia. A seção sobre metades mostrou que isso falha. Se o pacote 2 rende mais quando o 3 existe, refaça a tabela **por parada**, e não por pacote: estime o benefício mensal de cada uma das sete situações. São sete conversas, e cabem em uma tarde.
:::

## Cada estado intermediário tem quatro contas
Uma parada que funciona no quadro pode quebrar na operação. Quatro perguntas cobrem a maior parte do que costuma faltar. A lista é desta aula, tirada dos casos da próxima seção.

1. **Serviço.** Existe alguém que era atendido antes e deixou de ser? Se existe, a parada é hostil para essa pessoa, e falta uma lacuna no pacote.
2. **Verdade.** Para cada dado que duas partes do sistema usam, há um lugar só que decide? Se há dois, escreva qual vence e quem confere.
3. **Trabalho manual.** O que uma pessoa faz à mão porque o próximo pacote não chegou? Quantas horas por semana, e de quem é o salário?
4. **Sobra.** O que ficou comprado e sem uso? O que se paga por mês para guardá-lo, e serve para outra coisa?

A terceira tem um valor que se calcula. Na parada com os pacotes 1 e 2, duas pessoas digitam resultados. Suponha 120 horas por mês, a 50 reais a hora: 6 mil por mês. A tabela da seção anterior dizia 55 de benefício. Se ele já descontava a digitação, está certo. Se não, o benefício é 49, o saldo cai de 1.080 para $36 \times 49 - 900 = 864$, e a parada continua boa. Sem a pergunta, ninguém teria notado os 216 mil.

## Comprar, construir ou reaproveitar: a escolha muda as setas
A comparação completa entre construir, comprar e alugar tem uma aula própria, [aula:makebuy], com teoria, casos e lei. O que pertence à fase E é mais estreito: **a origem de cada peça altera o desenho dos pacotes**. A mesma lacuna, fechada de outro jeito, tem outras setas.

| Origem | Seta que aparece | O que ela faz com a parada |
|---|---|---|
| Construir | Espera por pessoas que sabem fazer | O pacote pode encolher; dá para entregar metade |
| Comprar pronto | Espera por contratação, e pela configuração do fornecedor | O produto traz lacunas que você não pediu; o pacote incha |
| Contratar sob medida | Espera por especificação fechada antes | A fronteira do pacote vira cláusula; mudar custa aditivo |
| Reaproveitar o que a casa tem | Espera pela equipe dona da peça | A sua parada passa a depender da agenda de outra área |
| Reaproveitar o que outra organização fez | Espera por adaptação e por quem mantenha | Barato no começo; a manutenção precisa de dono desde já |

A penúltima linha é a mais traiçoeira. Reaproveitar parece eliminar trabalho, e elimina. Também acrescenta uma seta para fora do seu controle.

A pesquisa ajuda a medir o entusiasmo. Jacob Krüger e Thorsten Berger entrevistaram pessoas de uma grande empresa e reuniram 57 publicações sobre duas maneiras de reusar software: **copiar e adaptar** um sistema, ou manter uma **plataforma** comum, de que saem as variantes. Confirmaram parte do que se repete: preparar algo para ser reusado custa mais do que fazê-lo para um uso só, e depois cada reuso sai mais barato. Também encontraram o que contraria o senso comum. Propagar uma mudança pode ser mais caro na plataforma do que nas cópias, e, na prática, as duas maneiras convivem sem fronteira nítida [@kruger2020, p. 432]. Uma pessoa entrevistada resumiu o risco de quem está de fora: a equipe da plataforma às vezes quebra algo que imaginava sem uso [@kruger2020, p. 441].

Quem decide também costuma ficar insatisfeito. Kai Petersen e colegas reuniram 22 casos industriais de escolha da origem de um componente. A decisão final foi vista de forma negativa em nove, positiva em sete, e nem uma coisa nem outra nos demais [@petersen2018]. Não é um placar que recomende uma origem. É um placar que recomenda guardar o motivo da escolha.

No governo federal brasileiro, comparar é obrigação. O estudo técnico preliminar de uma contratação de tecnologia precisa olhar o que outros órgãos adotaram, o que o mercado oferece e os softwares públicos disponíveis [@in94, art. 11]. A exigência incide sobre a compra. Para a fase E, a leitura é outra: faça a comparação **antes** de fechar a fronteira do pacote, porque a resposta pode mudar a fronteira.

## No setor público brasileiro, a lei traz a sua própria tesoura
Uma prefeitura ou um ministério não corta o pacote sozinho. A lei de licitações corta também, com outro critério. O objeto deve ser dividido quando a divisão for tecnicamente viável e economicamente vantajosa, para ampliar a competição [@lei14133, arts. 40 e 47]. A divisão não será adotada quando o objeto for um sistema único e integrado e houver risco para o conjunto [@lei14133, art. 40, § 3º]. O estudo técnico preliminar precisa justificar a escolha, dividir ou não, e apontar as contratações correlatas ou interdependentes [@lei14133, art. 18, § 1º]. A norma federal de contratação de tecnologia repete a exigência de justificar [@in94, art. 12, § 2º]. Lemos os dois textos em dezembro de 2026, na versão atualizada publicada pela Câmara dos Deputados e pelo Governo Digital.

São duas tesouras com perguntas diferentes.

| | Item de contratação | Pacote de trabalho |
|---|---|---|
| Pergunta | Quem pode competir por este pedaço? | Quem se beneficia quando este pedaço fica pronto? |
| Corta bem quando | Há vários fornecedores para cada parte | Cada parte serve a alguém |
| Erro típico | Dividir o que só funciona junto | Juntar o que poderia ser disputado |

O conflito aparece quando os dois cortes caem em lugares diferentes. Dois itens, dois vencedores, dois cronogramas, e uma parada que precisa dos dois. A linha férrea inglesa da próxima seção é isso em grande escala.

Há uma ajuda pouco notada na própria norma. O documento que abre o pedido de contratação deve indicar a vinculação ou dependência com outros pedidos, para determinar **a sequência em que as contratações serão feitas** [@in94, art. 10, § 1º]. É a seta da fase E, escrita em um formulário oficial. Preenchida com "não se aplica", ela esconde o que a parede mostrou. Preenchida com o nome do outro pedido, ela leva o desenho das paradas para dentro do processo.

Uma saída que costuma respeitar as duas perguntas: dividir em **itens** por mercado e amarrar as **entregas** por parada, com a mesma data de aceite para tudo o que uma parada exige. Se isso cabe no seu caso, é a equipe jurídica quem diz. Esta aula explica a relação entre os dois cortes e não substitui esse parecer.

## A conta que decide entre a peça pronta e a peça feita
Volte aos pacotes 3 e 4 da rede. Um fornecedor oferece um produto que integra os aparelhos e já traz a agenda. Custa 950, mais 8 por mês de assinatura. Construir custa $900 + 250 = 1.150$, sem assinatura, com a manutenção já dentro do benefício estimado. Os dois rendem os mesmos 35 por mês. **Números inventados.**

Em 36 meses de uso, o produto custa $950 + 36 \times 8 = 1.238$. O benefício é $36 \times 35 = 1.260$. Saldo: 22. A construção tem saldo 110. Por essa conta, construir ganha por 88.

O fornecedor responde que entrega antes. Quanto antes precisa ser? Cada mês de vantagem vale 35 de benefício, menos os 8 da assinatura desse mês: 27.

$$ 22 + 27m > 110 \quad\Longrightarrow\quad m > \frac{88}{27} \approx 3{,}3 $$

O produto precisa chegar pelo menos quatro meses antes, contando a **contratação**. Em um órgão público, a contratação sozinha pode consumir essa vantagem. Em uma rede privada com o fornecedor já homologado, talvez não.

Falta a parte que a conta não mostra. Com o produto, os pacotes 3 e 4 viram um só, e o vale desaparece: não existe mais a parada com as máquinas integradas e sem agenda. Isso é bom. Em troca, some também a possibilidade de fazer só o 3 e descobrir que as máquinas já resolviam o problema. **Comprar junta pacotes. Construir permite separá-los.** Qual das duas coisas vale mais depende de quanto se confia na estimativa.

```svg alt="Reta de meses de vantagem de zero a seis. O saldo de construir é uma linha horizontal em 110. O saldo de comprar começa em 22 e sobe, cruzando a outra pouco depois de três meses" legenda="Eixo de baixo: quantos meses antes o produto entrega. A linha azul é construir. A amarela é comprar. Antes do cruzamento, construir ganha; depois, comprar."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M52 24V214H366" fill="none" stroke="#64748b" stroke-width="2"/><text x="52" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">0</text><text x="102" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><text x="152" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">2</text><text x="202" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">3</text><text x="252" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">4</text><text x="302" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">5</text><text x="352" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">6</text><text x="44" y="171.5" font-size="15" text-anchor="end" fill="#b9c5d2">50</text><text x="44" y="124.0" font-size="15" text-anchor="end" fill="#b9c5d2">100</text><text x="44" y="76.5" font-size="15" text-anchor="end" fill="#b9c5d2">150</text><path d="M52 110H352" stroke="#6aaeff" stroke-width="4"/><path d="M52 193L352 39" stroke="#facc15" stroke-width="4" stroke-dasharray="10 5"/><path d="M215 110V214" stroke="#e6edf3" stroke-width="2" stroke-dasharray="4 4"/><circle cx="215" cy="110" r="7" fill="#e6edf3"/><text x="60" y="99.5" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">construir: 110</text><text x="236" y="157.0" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">comprar: 22 + 27m</text><text x="200" y="262" font-size="15" text-anchor="middle" fill="#e6edf3">meses de vantagem de quem compra (m)</text><text x="200" y="282" font-size="15" text-anchor="middle" fill="#b9c5d2">Saldo em mil. Números inventados.</text></svg>
```

## O tamanho do pacote é uma negociação entre dois custos
Pacotes grandes demoram a servir alguém. Pacotes pequenos cobram um pedágio por entrega: outra homologação, outro treinamento, outra janela. Um modelo de lápis mostra a troca.

Suponha um trabalho de $T$ meses, dividido em $n$ pacotes iguais. Cada entrega custa um pedágio $k$, em mil reais. O benefício total, quando tudo estiver pronto, é $b$ por mês, e cada pacote libera uma parte igual dele. Se os pacotes saem em intervalos iguais, o benefício que se perde esperando, em comparação com receber tudo no primeiro dia, é

$$ \text{espera}(n) = \frac{b\,T}{n^2}\,(1 + 2 + \dots + n) = \frac{b\,T}{2}\left(1 + \frac{1}{n}\right) $$

O primeiro pacote sai em $T/n$ e leva $b/n$; o segundo, em $2T/n$; e assim por diante. Somando o pedágio $kn$ e procurando o menor total, chega-se a

$$ n^{*} = \sqrt{\frac{b\,T}{2k}} $$

::: exemplo Dezoito meses de trabalho
Com $T = 18$, $b = 90$ e $k = 60$, a raiz é $\sqrt{1620/120} \approx 3{,}7$. Quatro pacotes custam $810 \times 1{,}25 + 240 = 1.252{,}5$. Três custam $810 \times 1{,}333 + 180 = 1.260$. Um só custa $1.620 + 60 = 1.680$. De três para quatro, a diferença é quase nada; de um para três, são 420 mil.
:::

Duas lições saem da fórmula, e nenhuma é o número exato. A primeira: **perto do ótimo, a curva é chata**. Discutir se são três ou quatro pacotes raramente paga a reunião. Sair de um para três paga. A segunda: quem quer pacotes menores deve atacar o pedágio $k$. Se homologar custa 60 mil por entrega, o problema está na homologação. Reduzir $k$ à quarta parte dobra o número ideal de pacotes.

O modelo supõe pacotes iguais e benefício repartido por igual, o que as nossas próprias lacunas desmentem. Use-o para entender a direção, e não para escolher $n$.

# quebre
## Um programa que nunca tinha sido desenhado como conjunto
A linha ferroviária que liga Londres ao oeste da Inglaterra e ao sul do País de Gales recebeu, a partir de 2007, uma série de projetos: trens novos, eletrificação, sinalização, estações. Cada um tinha dono. O ministério comprava os trens. A gestora da rede fazia as obras. Em 2016, o órgão nacional de auditoria britânico contou o que aconteceu quando as setas entre eles foram descobertas tarde [@nao2016].

O caso de negócio que juntou todas as partes ficou pronto em março de 2015. Os trens já estavam encomendados havia mais de dois anos, e as obras de eletrificação tinham começado havia mais de um [@nao2016, p. 7]. O contrato dos trens criou datas fixas para a eletrificação quando a gestora da rede tinha acabado de descobrir que precisaria desenvolver um tipo novo de eletrificação [@nao2016, p. 7]. Também não havia um caminho crítico, com as dependências entre as etapas, antes do início das obras [@nao2016, p. 8].

O custo estimado do trecho principal da eletrificação subiu 1,2 bilhão de libras em relação a 2014, 70%, e chegou a 2,8 bilhões [@nao2016, p. 7]. A conclusão do relatório aponta duas causas somadas: a falta de um plano que juntasse os projetos e as fraquezas na gestão da obra, como estimativas otimistas e levantamentos incompletos [@nao2016, p. 7, 8, 10]. A primeira é a que interessa à fase E. A segunda lembra que um bom corte não conserta uma obra mal estimada.

Em linguagem desta aula: havia projetos, e faltavam pacotes. O pacote "trem elétrico circulando" precisava de trem **e** de fio, e cada metade foi contratada por uma casa.

## O que salvou o meio do caminho foi uma peça que servia aos dois mundos
A mesma história tem uma segunda metade, menos contada. Em maio de 2016, o ministério decidiu que todos os trens de longa distância seriam bimodais, capazes de andar com eletricidade ou com diesel [@nao2016, p. 6]. Alguns trechos foram adiados por falta de orçamento [@nao2016, p. 9], e a eletrificação encolheu.

A avaliação feita depois da abertura mediu o resultado. Com a obra menor, a rede entregou pouco menos de 95% da quilometragem elétrica de longa distância que o plano completo previa. Parte da perda foi compensada porque os trens bimodais passaram a usar a rede elétrica também em serviços para o oeste, que não estavam no plano original [@dft2023, p. 12]. O corte poupou 0,90 bilhão de libras em relação à estimativa de 2017, embora o total ainda ficasse 0,47 bilhão acima da primeira [@dft2023, p. 13]. A conclusão da avaliação é que a redução de escopo afetou pouco os benefícios para quem viaja [@dft2023, p. 15].

O trem bimodal é uma **peça de transição que virou permanente**. Ele tornou autônoma uma parada que, com trens só elétricos, teria sido um beco. Em tecnologia da informação, o papel é o de um adaptador, de um contrato de dados que os dois sistemas entendem, de uma tela que mostra casos dos dois caminhos.

Três cuidados impedem que o caso vire propaganda. A peça tem preço: a auditoria estimou em até 330 milhões de libras o aumento de custo líquido causado pelos atrasos, com a mudança dos trens na conta [@nao2016, p. 8]. A avaliação classificou o investimento de longa distância como de baixo valor pelo dinheiro, com relação de 1,27 entre benefício e custo [@dft2023, p. 15]. E a pandemia atrapalhou a medida de demanda. O caso mostra que **parar bem** é possível. Não mostra que o programa foi um bom negócio.

## Uma parada escolhida às pressas pode ficar pior que o ponto de partida
Em outubro de 2023, o governo britânico cancelou a segunda fase de uma linha de alta velocidade, a que seguiria para o norte, e manteve a primeira, entre Londres e a região de Birmingham. A primeira fase tinha sido desenhada como parte de um conjunto. Virou uma parada sem ter sido projetada para isso.

O que a auditoria encontrou em 2024 serve de lista de verificação para qualquer plano:

- **Serviço pior em um trecho.** Os trens novos vão seguir viagem pela linha antiga e, sem mudanças em estações e infraestrutura, terão menos assentos do que os que já circulam ali [@nao2024, p. 10].
- **Sobra.** Já havia 592 milhões de libras gastos em terrenos e cerca de mil imóveis da fase cancelada [@nao2024, p. 7].
- **Preço de fechar.** Desmontar a segunda fase deve levar três anos e custar até 100 milhões [@nao2024, p. 7].
- **Obra que segue sem uso.** Em uma estação, todas as plataformas serão construídas, embora nem todas entrem em operação no programa, porque mudar sairia mais caro [@nao2024, p. 6].

Dois anos depois, a mesma instituição registrou uma conta que todo comitê deveria ver uma vez. O ministério calculou a relação entre benefício e custo de **terminar**, comparada com a de cancelar tudo: entre 1,5 e 6,4. E informou qual teria sido a relação se os custos de hoje fossem conhecidos quando a obra começou, em 2020: entre 0,3 e 0,4 [@nao2026, p. 7].

Os dois números estão certos ao mesmo tempo. Quem começa sem desenhar paradas chega a um ponto em que continuar é razoável e ter começado não foi. O dinheiro já gasto sai da conta, como deve, e o custo de sair entra. Uma parada bem desenhada mantém baixo esse custo de sair, e por isso mantém aberta a pergunta "vale continuar?".

## Quarenta trens sem trilho
O veículo leve sobre trilhos de Cuiabá e Várzea Grande, em Mato Grosso, foi previsto para a Copa de 2014. As obras pararam em dezembro daquele ano. O Tribunal de Contas da União examinou o financiamento, que considerou regular, e registrou o que contribuiu para a paralisação: compras em descompasso com o avanço das obras, escassez de projetos e adiantamentos por bens pouco usuais [@tcu2019]. Há também ações judiciais e investigação policial sobre o caso, e nada aqui resume o conjunto a um erro de ordem.

Fique com a parte que interessa à fase E: **a compra andou na frente do pacote que a tornaria útil.** Os trens existiam. A parada "trens guardados" não servia a ninguém e custava guarda e manutenção.

Em julho de 2024, com mediação do Tribunal, os estados da Bahia e de Mato Grosso assinaram um acordo. A Bahia comprou as 40 composições por 820 milhões de reais, em quatro parcelas anuais, para usar em Salvador, e o fabricante ficou de recuperar o que o tempo estragou [@tcu2024]. O valor da sobra, dez anos depois, dependeu de uma pergunta que cabe em qualquer pacote: **se pararmos aqui, isto serve para outra pessoa?** O trem serviu, com reparo e com uma cidade que precisava dele. Um sistema feito sob medida, com as regras de uma empresa só, raramente encontra outra Salvador. Essa comparação é da aula.

A dissertação de Juliana de Souza, na Universidade Federal de Mato Grosso, olhou para quem não estava em nenhuma dessas contas: o comércio e as pessoas em volta das obras paradas. Com entrevistas, questionários e observação perto de um viaduto, ela registra prejuízo ao comércio do entorno e insatisfação da população [@souza2018]. Lemos só o resumo. A linha "serviço" da lista das quatro contas nasceu daí: o estado intermediário tem moradores.

```svg alt="Três faixas. Na primeira, um trem bimodal passa de um trecho com fio para um trecho sem fio e segue. Na segunda, uma linha termina e emenda em outra, com menos assentos. Na terceira, trens guardados sem trilho à frente" legenda="Três paradas reais. Em cima, uma peça que serve aos dois lados deixa o serviço seguir. No meio, o serviço segue com perda em um trecho. Embaixo, a peça comprada não tem onde rodar."
<svg viewBox="0 0 400 390" font-family="system-ui"><rect width="400" height="390" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">1. A peça serve aos dois lados</text><path d="M14 100H386" stroke="#94a3b8" stroke-width="4"/><path d="M14 46H210" stroke="#facc15" stroke-width="3"/><rect x="60" y="64" width="62" height="24" rx="7" fill="#34d399"/><rect x="68" y="69" width="12" height="9" fill="#0f1419"/><rect x="85" y="69" width="12" height="9" fill="#0f1419"/><rect x="102" y="69" width="12" height="9" fill="#0f1419"/><circle cx="74" cy="91" r="5" fill="#a9bdd3"/><circle cx="108" cy="91" r="5" fill="#a9bdd3"/><path d="M91 64L82 54L91 46" fill="none" stroke="#e6edf3" stroke-width="2"/><text x="300" y="60" font-size="15" text-anchor="middle" fill="#b9c5d2">sem fio, a diesel</text><text x="150" y="122" font-size="15" text-anchor="middle" fill="#b9c5d2">com fio</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M122 78H380"/></circle><path d="M14 134H386" stroke="#33404f" stroke-width="1.5"/><text x="14" y="160" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">2. O serviço segue, com perda</text><path d="M14 224H200" stroke="#6aaeff" stroke-width="6"/><path d="M200 224H386" stroke="#94a3b8" stroke-width="3"/><rect x="150" y="188" width="62" height="24" rx="7" fill="#facc15"/><rect x="158" y="193" width="12" height="9" fill="#0f1419"/><rect x="175" y="193" width="12" height="9" fill="#0f1419"/><rect x="192" y="193" width="12" height="9" fill="#0f1419"/><circle cx="164" cy="215" r="5" fill="#a9bdd3"/><circle cx="198" cy="215" r="5" fill="#a9bdd3"/><path d="M222 200H281" stroke="#a9bdd3" stroke-width="2.5"/><path d="M290 200l-11 -6v12z" fill="#a9bdd3"/><text x="100" y="246" font-size="15" text-anchor="middle" fill="#b9c5d2">linha nova</text><text x="288" y="246" font-size="15" text-anchor="middle" fill="#b9c5d2">linha antiga, menos assentos</text><path d="M14 260H386" stroke="#33404f" stroke-width="1.5"/><text x="14" y="286" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">3. A peça não tem onde rodar</text><rect x="20" y="304" width="62" height="24" rx="7" fill="#fb8b8b"/><rect x="28" y="309" width="12" height="9" fill="#0f1419"/><rect x="45" y="309" width="12" height="9" fill="#0f1419"/><rect x="62" y="309" width="12" height="9" fill="#0f1419"/><circle cx="34" cy="331" r="5" fill="#a9bdd3"/><circle cx="68" cy="331" r="5" fill="#a9bdd3"/><rect x="90" y="304" width="62" height="24" rx="7" fill="#fb8b8b"/><rect x="98" y="309" width="12" height="9" fill="#0f1419"/><rect x="115" y="309" width="12" height="9" fill="#0f1419"/><rect x="132" y="309" width="12" height="9" fill="#0f1419"/><circle cx="104" cy="331" r="5" fill="#a9bdd3"/><circle cx="138" cy="331" r="5" fill="#a9bdd3"/><rect x="160" y="304" width="62" height="24" rx="7" fill="#fb8b8b"/><rect x="168" y="309" width="12" height="9" fill="#0f1419"/><rect x="185" y="309" width="12" height="9" fill="#0f1419"/><rect x="202" y="309" width="12" height="9" fill="#0f1419"/><circle cx="174" cy="331" r="5" fill="#a9bdd3"/><circle cx="208" cy="331" r="5" fill="#a9bdd3"/><path d="M250 336H386" stroke="#94a3b8" stroke-width="4" stroke-dasharray="8 8"/><text x="318" y="322" font-size="15" text-anchor="middle" fill="#b9c5d2">via por fazer</text><text x="200" y="372" font-size="15" text-anchor="middle" fill="#b9c5d2">40 trens guardados por dez anos</text></svg>
```

## A fábrica que comprou a máquina nova e trabalhou como na antiga
O quarto caso não tem obra. Uma fabricante de produtos médicos dos Estados Unidos, chamada de MacroMed no estudo, perdeu mercado e comprou equipamentos flexíveis, capazes de trocar de produto depressa. O pagamento por peça foi eliminado, e reduzir o estoque virou meta escrita. A produtividade quase não melhorou e, em algumas medidas, piorou [@brynjolfsson1996].

As visitas à fábrica mostraram por quê. As pessoas usavam a máquina nova como usavam a antiga: deixavam-na sempre ligada, com o mínimo de trocas, e o estoque crescia. A ideia de que máquina parada é prejuízo continuava valendo na cabeça de todos, embora já não valesse para o lucro nem para o salário. Do outro lado, algumas chefias falavam em autonomia e diziam em particular que não confiavam em quem operava [@brynjolfsson1996].

Pelo critério da seta, a parada estava pronta. A máquina tinha sido comprada, instalada e ligada. Nada esperava por nada. O que faltava era retirar o que a anulava. A empresa acabou separando uma parte da fábrica para começar com as práticas novas todas juntas.

É um caso só, contado por quem criou a ferramenta usada para explicá-lo, e a empresa aparece com nome fictício. Não prova que a matriz funciona. Mostra bem um tipo de falha que nenhum desenho de dependência técnica enxerga.

## Seis meses por decreto não criam pacotes
Se o problema é a entrega que demora, por que não mandar entregar a cada seis meses? O governo dos Estados Unidos tentou. Em 2010, a orientação do órgão de orçamento pedia que grandes investimentos em tecnologia entregassem algo em uso a cada 12 meses. Depois o prazo caiu para seis.

A auditoria do Congresso examinou 89 investimentos em cinco departamentos. Em 2014, 23 planejavam entregar a cada seis meses, um em cada quatro, e 41 a cada doze, menos da metade [@gao2014]. Dois anos depois, o painel público do governo dizia que 64% dos projetos de software entregariam em seis meses. Quando a auditoria pediu os dados diretamente a sete departamentos, a proporção ficou perto da metade [@gao2016].

Três lições para quem agrupa lacunas:

- **O prazo não diz o que conta como entrega.** Dos cinco departamentos, só um tinha definido por inteiro o que era "funcionalidade" [@gao2014]. Sem a frase "a partir daqui, uma pessoa consegue...", qualquer coisa cabe na meta.
- **Nem tudo se corta.** Os cinco disseram que alguns programas não permitem, por exemplo quando dependem de obra física ou de segurança de pessoas. A própria auditoria aceitou o argumento [@gao2014].
- **O dinheiro também corta.** Verba insuficiente ou atrasada foi citada pelos cinco como obstáculo [@gao2014]. É a ponte para a aula seguinte, [aula:fasef].

O relatório mostra planos e declarações. Não compara o resultado de quem entregou em pedaços com o de quem não entregou.

## O que as três obras têm em comum e o que não provam
| Pergunta | Oeste inglês | Linha de alta velocidade | Cuiabá |
|---|---|---|---|
| A parada tinha sido desenhada? | Não | Não | Não |
| Alguém é servido nela? | Sim, quase como no plano | Sim, com perda em um trecho | Não |
| O que permitiu, ou impediu? | Uma peça que serve aos dois mundos | Trens pensados para plataformas longas | Compra antes da via |
| A sobra serve a outros? | Pouco se discutiu | Terrenos, com venda lenta | Trens, com venda dez anos depois |

São obras, e não sistemas. Foram escolhidas porque auditorias independentes contaram o meio do caminho, coisa rara em projetos de empresa. A transposição é desta aula. E três casos escolhidos por serem instrutivos não dizem com que frequência uma parada dá certo. Não encontramos nesta busca um estudo que compare, em muitos programas de tecnologia, planos com e sem paradas desenhadas.

## Cinco modos de estragar um pacote bem escrito
**O pacote "fundação".** Só tem lacunas que ninguém percebe: cadastro, barramento, plataforma. O nome bonito esconde que a primeira parada não serve a pessoa alguma. Conserto: puxe para dentro dele a menor lacuna que alguém perceba. Na rede, F, o aviso no mesmo dia.

**O pacote "resto".** O último da lista junta o que ninguém quis discutir, quase sempre o atendimento a casos difíceis e a retirada do antigo. Ele é o primeiro a ser cortado. Conserto: cada retirada mora no pacote que ela protege.

**A dependência de favor.** "A equipe de identidade vai nos ajudar." Uma seta para fora do programa, sem data nem nome. Conserto: ou ela vira compromisso escrito da outra equipe, ou o pacote muda para não precisar dela.

**A parada sem despesa.** O plano diz que se pode parar ali e não diz quanto custa ficar. Contrato do sistema antigo, digitação, conferência: se não há linha, a parada é teatro.

**A fronteira que segue o contrato.** O fornecedor vende em três módulos, e o plano ganha três pacotes. A fronteira de quem vende responde a outra pergunta. Conserto: compre como for possível e **entregue** pelas paradas.

## Quando o desenho por resultado faz mal
Cortar por resultado visível tem um defeito conhecido por quem mantém sistemas. Cada pacote puxa a parte da fundação de que precisa e deixa o resto. Depois de quatro pacotes, há quatro pedaços de fundação que não combinam. O argumento contrário merece respeito: às vezes convém pagar por uma base inteira antes, sem que ninguém perceba, porque emendar depois custa mais.

As duas posições têm condições. A base antes compensa quando ela é **bem conhecida**, quando muitos pacotes a usarão e quando mudar depois é caro. O resultado antes compensa quando ainda se discute do que as pessoas precisam. Na dúvida, um meio-termo: no primeiro pacote, faça a fundação com o tamanho do que aquele pacote usa e o **desenho** do que os quatro usarão. Custa mais projeto e quase nenhuma obra.

O outro risco é político. "Uma parada em que se aceitaria ficar" é lida por algumas pessoas como convite para cortar o resto. Pode ser mesmo. Uma equipe que esconde da diretoria que dá para parar no segundo pacote protege o próprio programa e tira de quem paga uma decisão que era dela. Mostre a parada, mostre o vale, e defenda o que vem depois com número.

## O chefe que saiu da parede sem projeto
Iraci é a arquiteta principal da Rede Jatobá. Na segunda-feira ela refez a parede, das quatro caixas por área para os quatro pacotes por resultado. Na terça, encontrou Wagner parado diante dos cartões. Ele chefia o laboratório há catorze anos.

"Procurei o Laboratório Digital", disse ele. "A assinatura foi para o laudo. Os aparelhos e o painel estão no pacote 3, que a senhora chama de vale. Eu tinha um projeto. Agora tenho três cartões na festa dos outros."

O agrupamento está certo, e as provas desta aula o sustentam. Wagner também está certo. **Quem desenha pacotes por resultado redistribui verba, equipe e assunto na reunião de diretoria.** A parede não dizia isso, e Iraci só tinha pensado nas setas.

### O que cada pessoa tem a perder
Wagner prometeu à equipe dele uma obra com nome. Duas analistas recusaram outra vaga por causa dela. Lúcia, das operações, ganhou as paradas sem ter pedido, e herdou a conta de quem digita. Otávio, do jurídico, passou a depender de um pacote que não é o seu para cumprir a data do certificado. Bruna, a diretora, aprovou o corte novo em dez minutos, porque a conta era boa. Ninguém ali age por vaidade. Um projeto com nome é o que, em muitas casas, permite contratar, falar e ser lembrado.

Charles Galunic e Kathleen Eisenhardt acompanharam por dezoito meses dez divisões de uma grande empresa de tecnologia, com mais de oitenta pessoas ouvidas. A pergunta era como uma divisão **perde** uma área que era sua. Acharam três caminhos. Quem começava um negócio novo o perdia por falhar nele e por disputa com outra divisão. Quem crescia depressa soltava o que era lateral para cuidar do centro. E divisões maduras perdiam o próprio centro, quando a maneira de trabalhar delas deixava de combinar com o mercado. Para a corporação, essas trocas eram um modo de se adaptar [@galunic1996]. Lemos o resumo. São divisões de negócio, e não pacotes de arquitetura, e o estudo olha a empresa mais do que a pessoa que ficou sem o território.

Iraci tira daí uma pergunta para fazer a Wagner sem rodeio: o que ele perdeu era o **centro** do laboratório ou uma parte lateral? Assinar laudo é lateral. Saber se um resultado pode ser liberado é o centro.

### Três arranjos, e o que cada um cobra
O primeiro seria devolver a caixa "Laboratório". Wagner sai satisfeito, e volta o círculo entre as áreas. O segundo é manter tudo e pedir maturidade. Custa zero na planilha e aparece em março, quando os aparelhos atrasarem e ninguém do laboratório se surpreender.

Ficou o terceiro. Os pacotes não mudam. Muda quem responde. Wagner passa a dono da **decisão** dos pacotes 3 e 4 juntos: ele leva à diretoria a pergunta dos 1.150 mil, com direito de recomendar que não se faça. E a regra de liberar um resultado fora da faixa, em qualquer pacote, é do laboratório, por escrito.

**O preço.** O chefe da recepção, que esperava o pacote 4, terá o horário das agendas decidido por outra área, e reclamou com razão. Uma das duas analistas saiu assim mesmo. E Wagner pode recomendar contra um pacote de que Iraci gosta. Ela aceitou esse risco: dono que só pode dizer sim é enfeite.

Ela também disse a ele o que tinha feito errado: "Eu mudei a sua área de lugar em uma parede e deixei que o senhor descobrisse sozinho. O corte eu mantenho. O modo, não repito."

::: exercicio A conversa antes da parede
Você redesenhou os pacotes de um programa, e a área de cadastro perdeu o projeto que levava o nome dela. Escreva, em até seis frases, o que diz à chefe dessa área **antes** de mostrar o desenho novo. Depois escreva a linha que entra na ficha do pacote.
:::
::: solucao
Uma versão: "Quero mostrar uma coisa antes da reunião. No desenho novo, não existe mais um projeto de cadastro. As lacunas continuam, dentro do pacote 'sou reconhecida em qualquer posto', porque sozinhas elas não mudavam a vida de ninguém. Isso tira de você um nome e uma verba própria. O que é o centro do seu trabalho e não pode ser decidido por outra área? Se eu tiver cortado errado, é hoje que consigo mudar". Na ficha: "Regra de unir dois cadastros: decide a área de cadastro, em todos os pacotes".

**Correção, de 0 a 5.** Conversa antes de o desenho ficar público (1). Diz com clareza o que a área perde (1). Explica o corte pelo resultado, e não pela opinião da arquiteta (1). Pergunta pelo centro do trabalho e admite mudar (1). Deixa uma decisão real por escrito, e não um título (1).
:::

**Um degrau acima.** Quem é principal faz uma segunda lista ao lado das lacunas: quem tinha um projeto e deixa de ter, e procura essas pessoas primeiro. Bruna, a diretora, precisa olhar para mais longe. Há três anos ela só abre vaga e só chama à mesa quem "tem projeto". Foi ela quem transformou uma caixa na parede em condição para existir. Enquanto a regra for essa, toda proposta de cortar por resultado encontrará um Wagner, e ele terá motivo.

## Quem mora no estado intermediário
O desenho pergunta quem ganha com cada parada. Falta perguntar quem a sustenta. Na Rede Jatobá, a parada com dois pacotes existe porque duas pessoas digitam. O cartão diz "processo manual provisório". Para elas, é o emprego, com prazo indefinido e nenhum treinamento, porque "vai acabar logo".

Três compromissos cabem no próprio pacote: dizer a essas pessoas por quanto tempo, no mínimo, a função existe; contar o trabalho delas como custo, e não como dado do ambiente; e combinar antes o que fazem quando a parada terminar. Não é gentileza. Se elas saírem no meio, a parada cai.

# agora
## A ficha de um pacote, preenchida
Uma página por pacote. Esta é a do segundo pacote da Rede Jatobá, fictícia.

| Campo | Conteúdo |
|---|---|
| Nome, dito por quem recebe | "Recebo meu laudo sem voltar ao posto" |
| Lacunas | C assinatura digital, I atendimento sem telefone, D laudo no telefone |
| Espera por | Pacote 1, cadastro único em todos os postos |
| Setas para fora do programa | Certificado digital, com a área jurídica; data 14/03; responsável Otávio |
| Origem de cada peça | C: comprar. D: construir sobre o aplicativo que já existe. I: ninguém compra nem constrói; é gente e horário |
| Alternativas recusadas | Aplicativo pronto de fornecedor: não aceita o cadastro único antes de 2029 |
| Custo e benefício | 300 mil; 25 mil por mês |
| Quem perde se só metade sair | Quem não usa telefone, se D sair sem I |
| Trabalho manual enquanto o próximo não chega | Digitação de resultados, 120 h por mês, no orçamento de operações |
| O que sobra se pararmos | Contrato de assinatura, com cancelamento em 60 dias |
| O que sai junto | Impressão automática do laudo no posto; quem pedir papel continua recebendo |
| Dona da parada | Lúcia, operações |

Dois campos fazem quase todo o trabalho: **quem perde se só metade sair** e **o que sobra se pararmos**. Comece por eles quando tiver dez minutos.

## Noventa minutos para chegar às paradas
1. **10 min.** Leiam em voz alta a lista de lacunas. Quem não entende um cartão pede que ele seja reescrito.
2. **15 min.** Cada pessoa escreve, sozinha, duas paradas: "se o dinheiro acabasse, eu aceitaria ficar quando...".
3. **20 min.** Para cada parada, o grupo fecha o conjunto: do que isto precisa? E disso, o que precisa?
4. **10 min.** Desenhem a interseção e a união das duas paradas mais defendidas.
5. **15 min.** Chamem de pacote o que há entre uma parada e a seguinte. Deem um nome que alguém de fora entenda.
6. **15 min.** Passem as quatro contas em cada parada: serviço, verdade, trabalho manual, sobra.
7. **5 min.** Escrevam a decisão pedida: até onde aprovar agora, e o que só pode ser aprovado em bloco.

Convide uma pessoa que trabalhará na parada, e não só quem a construirá. Com menos de quatro lacunas, dispense a reunião: uma lista com responsável resolve.

## Quatro perguntas para o plano que outra pessoa trouxe
- Em que mês, pela primeira vez, alguém de fora da equipe percebe uma diferença?
- Se pararmos depois do segundo pacote, quem fica pior do que hoje?
- Há algum pacote que só faz sentido com o seguinte? Então por que são duas aprovações?
- Que seta sai do programa, e que pessoa está na outra ponta?

## Exercícios
::: exercicio 1. Achar o buraco
Lacunas: M antes de N, N antes de O, M antes de P. Um pacote junta M e O. Que problema ele cria? Proponha dois agrupamentos que funcionam.
:::

::: solucao
O caminho M, N, O sai do pacote e volta. O pacote espera N, e N espera o pacote. Dois agrupamentos bons: {M, N, O} e {P}; ou {M} e {N, O, P}. No segundo, confira: M vem antes de tudo o que está na outra caixa, e nada volta.
:::

::: exercicio 2. Contar paradas
Quatro pacotes em corrente, 1 antes de 2, 2 antes de 3, 3 antes de 4. Quantas paradas existem? E se os quatro não dependerem uns dos outros?
:::

::: solucao
Em corrente, 5: nenhum, 1, 1 e 2, até 3, todos. Sem dependência, todo conjunto é fechado: $2^4 = 16$. Dependência reduz a escolha e simplifica a conversa. Independência dá liberdade e exige critério.
:::

::: exercicio 3. O vale
Pacotes: X custa 200 e rende 10 por mês; Y depende de X, custa 400 e rende 8; Z depende de Y, custa 100 e rende 9. Período de 40 meses. Qual é a melhor parada? O que você pede à diretoria?
:::

::: solucao
X: $400 - 200 = 200$. Y: $320 - 400 = -80$. Z: $360 - 100 = 260$. Paradas: X, 200; X e Y, 120; os três, 380. A melhor é fazer tudo. A parada com X e Y é um vale. Peça X agora e, depois, Y e Z em uma aprovação só, que somam 180. Se Z render 5 em vez de 9, ele vale 100, a dupla vale 20, e a resposta passa a depender de uma estimativa frágil: convém medir antes.
:::

::: exercicio 4. O prazo do fornecedor
Construir tem saldo 90. Comprar tem saldo 15 e rende 20 por mês de antecipação, já descontada a assinatura. A contratação leva 5 meses. O fornecedor instala em 4 meses; a equipe constrói em 12. Comprar ganha?
:::

::: solucao
Comprar chega em $5 + 4 = 9$ meses, 3 antes. Saldo: $15 + 3 \times 20 = 75$, menor que 90. Construir ganha por pouco. Se a contratação levasse 4 meses, a vantagem seria de 4 meses e o saldo, 95. **Um mês de contratação decide.** Pergunte quanto demoraram as três últimas, e não quanto deveria demorar.
:::

::: exercicio 5. Demonstração
Prove que o número de paradas nunca diminui quando se retira uma seta de dependência.
:::

::: solucao
Seja $F$ fechado com a seta. Todas as exigências continuam satisfeitas quando se elimina uma delas. Logo $F$ é fechado sem a seta. Todo conjunto fechado de antes continua sendo depois, e outros podem aparecer. O número não diminui.

Leitura: cada adaptador que elimina uma dependência compra paradas novas. O trem bimodal fez isso.
:::

::: exercicio 6. O sanduíche
Uma escola quer trocar o boletim em papel por um portal. A secretaria só abre o portal depois que os professores lançarem as notas nele. Os professores só lançam depois que o portal estiver aberto e testado. Desfaça o círculo e diga o que pode sumir da lista.
:::

::: solucao
O que cada lado precisa ver é menor do que o que pede. Corte o portal em dois: *portal para uma turma, com notas do bimestre passado*, que não espera ninguém, e *portal para todas as famílias*. A ordem fica: portal de uma turma, lançamento pelos professores, portal para todas.

O que pode sumir é a metade de cima, porque depois do primeiro mês "o portal já existe". Escreva também a retirada: enquanto o boletim em papel continuar valendo como documento, parte dos professores vai preencher os dois, e o papel ganha, por ser o que já conhecem.
:::

::: exercicio 7. O corte da lei e o corte do uso
Um tribunal quer audiências por vídeo em 40 comarcas. São três partes: equipamento de sala, sistema de agendamento e link de internet. Há dezenas de fornecedores de cada uma. Alguém propõe três licitações independentes. O que você pergunta antes de concordar?
:::

::: solucao
Primeiro, o que é uma parada aqui: **uma comarca** com as três partes, e não uma parte em 40 comarcas. Três contratos com ordens de entrega próprias podem produzir 40 salas equipadas e nenhuma audiência.

A divisão em três itens pode ser boa para a competição. O que precisa ser igual nos três é a **lista de comarcas por ordem** e a data de aceite por comarca. Pergunte também o que acontece com quem ganhou o equipamento se o link atrasar: recebe pela entrega ou pela sala em funcionamento? E registre a dependência entre os pedidos no documento que os abre. A resposta que recusa a divisão em nome do "sistema integrado" precisa mostrar o risco ao conjunto, e não a comodidade de ter um fornecedor só.
:::

## Uma questão de qualificação: a central de vagas
**O caso, fictício.** O consórcio de saúde do Vale do Araçá reúne 11 municípios. Quer uma central única de vagas para consultas. As lacunas: cadastro comum (K), regras de prioridade iguais (R), agenda dos hospitais em um sistema só (S), aviso por mensagem (V), atendimento presencial para quem não recebe mensagem (W), painel público da fila (Q) e retirada das 11 filas em papel (T). Setas: K antes de S e de V; R antes de S; S antes de Q e de T; W antes de V.

**Os dados não combinam.** A coordenação diz que R leva dois meses. A ata da última reunião mostra que três municípios não aceitam a regra proposta. O fornecedor da agenda diz que "o produto já vem com regras de prioridade". O governo do estado paga, se houver resultado visível antes de dezembro. Um hospital já comprou um sistema próprio.

**O pedido.** Em até duas páginas: os pacotes, as paradas, a que você recomenda como primeira, o que comprar, construir ou reaproveitar, e o que você **não** sabe.

::: solucao
Não há resposta única. Há respostas que se defendem.

**Uma delas.** Pacote 1: {K, W, V}, "sou avisado da minha consulta", sobre as filas de hoje. É fechado, serve antes de dezembro e não depende do acordo que falta. Pacote 2: {R, S}, com R tratado como negociação, com pauta e prazo, e não como tarefa. Pacote 3: {Q, T}. A parada depois do primeiro é boa: 11 filas continuam, com aviso.

**Outra, igualmente séria.** Começar por R, sem tecnologia, com os oito municípios que concordam. Ganha-se a parte difícil cedo. Perde-se o resultado visível de dezembro.

**A armadilha.** Aceitar que o produto resolve R. Ele traz *uma* regra. Quem fica para trás na fila é decisão pública, e comprar o produto a tomaria sem que ninguém votasse.

**A correção observa seis pontos.** Os conjuntos são fechados. W não ficou para o fim. A discordância sobre R aparece como risco com nome, e não como nota de rodapé. O hospital que já comprou é tratado como peça a reaproveitar ou como exceção escrita. A primeira parada tem custo de permanência. O texto diz o que falta saber e como descobrir. Falha grave: propor a central completa para dezembro.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Em programas de tecnologia do governo federal, os contratos encerrados antes do fim deixam algo em uso?

**Método.** Tome contratos de desenvolvimento encerrados antecipadamente em dois ou três órgãos, com termo de encerramento público. Para cada um, classifique: o que foi entregue está em uso, foi guardado ou se perdeu. Duas pessoas classificam em separado. Compare contratos cujas etapas foram descritas por resultado com os descritos por módulo.

**Dado.** Contratos, termos aditivos e termos de recebimento; perguntas por pedido de acesso à informação quando faltar.

**Ameaças à validade.** Quem escreve etapas melhores pode também gerir melhor. "Em uso" depende de quem responde. Contrato encerrado é amostra de casos ruins. O estudo descreve e levanta hipótese; não prova causa.

# lembrar
## O que está firme e o que é aposta
**Demonstrado.** Agrupar lacunas pode criar um círculo que elas não tinham. Fatiar entre conjuntos fechados nunca cria. União e interseção de paradas são paradas. São provas, e valem sempre que as setas estiverem certas.

**Observado em estudos e auditorias.** Dependências se concentram em poucos itens, em cinco produtos examinados [@carlshamre2001]. Planos de arquitetura deixavam de fora os projetos [@buckl2009]. Programas sem desenho conjunto pagaram caro por isso, nos casos que lemos [@nao2016].

**Observado em um caso.** Tecnologia nova com práticas antigas intactas rendeu pouco, na fábrica estudada por Brynjolfsson e colegas [@brynjolfsson1996].

**Aposta razoável.** Que desenhar as paradas antes dos pacotes melhora o resultado de um programa. O argumento é bom, os casos apontam na mesma direção, e não encontramos quem tenha medido.

## O que ainda se discute
**Dá para calcular os pacotes?** Tyson Browning reviu em 2001 o uso de matrizes que mostram quem se liga a quem em produtos, equipes, atividades e parâmetros, com exemplos industriais, e discutiu benefícios e barreiras [@browning2001]. A tradição da engenharia aposta em algoritmos que agrupam o que se liga muito. A desta aula agrupa pelo que alguém percebe. As duas discordam quando itens muito ligados não servem a ninguém sozinhos. Uma pesquisa útil daria a mesma lista de lacunas aos dois métodos e compararia as paradas.

**O dinheiro deve seguir pedaços que se vendem?** Mark Denne e Jane Cleland-Huang defenderam, em 2004, financiar o software em pedaços que o cliente valoriza, na sequência que aumenta o valor presente do projeto [@denne2004]. Gustavo Taveira, Antonio Juarez Alencar e Eber Schmitz, da Universidade Federal do Rio de Janeiro, levaram a ideia de um projeto para o conjunto deles, com as partes comuns feitas uma vez só [@taveira2010]. No método, a base que ninguém compra também se divide, e cada pedaço dela é construído quando alguma entrega o pede [@taveira2010, p. 24]. É uma resposta ao pacote "fundação". Falta discutir o caso em que quem recebe não compra: serviço público, regulação, segurança. Ali, "o que o cliente valoriza" não aparece em preço.

**Como incluir a incerteza sem afogar a reunião?** Camila Dutra, em tese na Universidade Federal do Rio Grande do Sul, construiu um modelo com 38 critérios, interdependência entre projetos e simulação, e o validou parcialmente em empresas [@dutra2012]. É rigoroso e pede muito dado. A tabela de sete paradas pede pouco e ignora a incerteza. Olawole Oni, em tese na University College London, testou a pergunta em 32 problemas de planejamento de entregas de software: os planos escolhidos com a incerteza na conta tiveram maior valor esperado e maior pontualidade esperada do que os escolhidos sem ela [@oni2020]. São valores medidos dentro de um modelo, e não em empresas, e ele mesmo avisa que o resultado pode não valer fora desses 32 casos [@oni2020, p. 106]. Falta saber em que ponto o modelo maior passa a mudar decisões reais.

## O que faria esta aula mudar de conselho
- Um estudo com muitos programas mostrando que paradas desenhadas são usadas para cortar o que deveria continuar, com perda para quem seria atendido.
- Evidência de que fundações completas, feitas antes, custam menos no total em organizações comuns.
- Um caso documentado em que o corte por área funcionou melhor, com as razões.

## Se você guardar cinco frases
1. Desenhe primeiro as paradas; pacote é o que há entre uma e outra.
2. Um pacote que só vale com o seguinte se aprova junto com o seguinte.
3. Comprar, construir e reaproveitar mudam as setas, e não só o preço.
4. Retirada é lacuna: sem ela, o antigo desfaz o novo.
5. Toda parada tem moradores. Pergunte a eles antes.
