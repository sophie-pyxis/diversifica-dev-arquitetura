# ideia
## Uma proposta é a mesma promessa escrita em quatro línguas
Paco escreveu "ondas, com cópia para o antigo" na decisão. No desenho, isso virou uma seta tracejada. No plano, uma conferência todo dia. Na folha de segurança, não virou nada, e deveria: alguém precisa de permissão para gravar no sistema antigo. Quatro folhas, uma promessa, e uma das traduções não foi feita.

As aulas deste nível ensinam cada língua com a sua gramática. [aula:adr] ensina a dizer por quê. [aula:c4cont], a dizer quem fala com quem. [aula:strangler], a dizer em que ordem. Uma banca lê as quatro ao mesmo tempo, e as perguntas difíceis caem quase sempre **entre** elas.

::: definicao Fio
Um **fio** é uma afirmação que precisa aparecer em mais de uma folha da proposta: "o novo manda no dado", "o antigo recebe cópia até junho", "ninguém apaga matrícula". O fio está **inteiro** quando todas as folhas que dependem dele o dizem, e dizem a mesma coisa. Está **partido** quando uma se cala ou contradiz a outra.
:::

O nome é desta aula. Ele dá uma forma nova de revisar. Em vez de reler a aula de decisão e depois a de desenho, pegue uma frase de uma folha e escreva a mesma frase nas outras três, de memória. Onde você travar, está a aula que faltou.

```svg alt="Quatro folhas ligadas por um fio amarelo; as três primeiras têm uma frase cada, e a de segurança está vazia, com ligação tracejada" legenda="Desça pelo fio. A mesma promessa muda de forma em cada folha. Na última, falta a permissão para gravar no antigo."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">uma promessa, quatro folhas</text><rect x="14" y="44" width="124" height="40" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="76" y="69" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">Decisão</text><path d="M138 64H168" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><text x="176" y="69" font-size="15" fill="#e6edf3" text-anchor="start">ondas, com cópia para o antigo</text><rect x="14" y="96" width="124" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="76" y="121" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">Desenho</text><path d="M138 116H168" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><text x="176" y="121" font-size="15" fill="#e6edf3" text-anchor="start">seta tracejada até o antigo</text><rect x="14" y="148" width="124" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="76" y="173" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Migração</text><path d="M138 168H168" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><text x="176" y="173" font-size="15" fill="#e6edf3" text-anchor="start">conferência todo dia</text><rect x="14" y="200" width="124" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="76" y="225" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">Segurança</text><path d="M138 220H168" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-dasharray="4 7"/><text x="176" y="225" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">ninguém escreveu</text><path d="M153 64V220" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-dasharray="2 0"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M153 64V168"/></circle><text x="200" y="274" font-size="15" fill="#a9b7c6" text-anchor="middle">a linha amarela é o fio; o fim está partido</text></svg>
```

## Por que traduzir é a parte difícil
Shaaron Ainsworth e Nicolas Van Labeke estudam como as pessoas aprendem com várias representações do mesmo assunto: um texto, um gráfico, uma equação. Cada uma tem a sua dificuldade própria. Existe uma tarefa que só aparece quando há mais de uma, que é entender **a relação entre elas**. Segundo os autores, um grande número de estudos observou que quem está aprendendo acha essa tradução difícil. Integrar formatos diferentes é, em muitas áreas, uma marca de quem já domina o assunto [@ainsworth2002, p. 4].

O trabalho fala de ciência na escola, e não de arquitetura. A semelhança com a nossa mesa é forte demais para ignorar, e é leitura desta aula. Quem está começando lê o ADR e entende. Lê o desenho e entende. Pergunte "que seta do desenho é esta frase do ADR?" e vem o silêncio.

Há uma consequência para o estudo. Se você revisa cada bloco em separado e acerta tudo, treinou quatro línguas e nenhuma tradução.

## O que cada folha consegue dizer, e o que ela não tem como dizer
| Folha | Diz bem | Não tem lugar para dizer |
|---|---|---|
| Decisão | O motivo, o que foi recusado, o preço | O que acontece quando a rede cai no meio |
| Desenho | Quem fala com quem, por onde o erro passa | Quando a seta deixa de existir |
| Migração | A ordem, o limite, a volta | Por que aceitamos dois sistemas |
| Segurança e tempo real | Quem pode, em quanto tempo, o que se perde | Se a pessoa que pode ainda trabalha aqui |

A última coluna explica por que as folhas parecem completas a quem as escreveu. O ADR de Paco não diz o que acontece quando a cópia falha porque **um ADR não tem um campo para isso**. O desenho não mostra que a seta tracejada acaba em junho porque setas não têm validade. O silêncio é do formato, e quem escreveu não o sente como falta.

## Quais blocos o nível tem, e quais pares ninguém treina
O mapa divide o nível em seis: decidir, desenhar, estilos, integrar, modernizar, e segurança com tempo real. Seis blocos formam quinze pares. As aulas fazem as pontes mais naturais, como decidir com desenhar. Quase ninguém revisa *estilos com segurança* ou *desenhar com modernizar*.

Os exercícios desta aula foram montados para passar pelos quinze. Cada um atravessa três blocos, e a parte "Linha a linha" prova que seis bastariam. São doze, para que cada par apareça ao menos duas vezes, em casos diferentes.

## O que esta revisão deixa para as irmãs
[aula:revisao14] traz o calendário e a pesquisa sobre lembrar em vez de reler. [aula:revisao13] ensina a ler o próprio caderno de erros. [aula:revisao17] mostra aulas certas que brigam por causa das premissas. [aula:revisao18] classifica o erro e escolhe o conserto. Nada disso volta aqui.

Uma pergunta delas, porém, tem resposta útil para quem revisa arquitetura: **desenhar ajuda a aprender?** Depende de o texto estar aberto ou fechado. Garrett O'Day e Jeffrey Karpicke deram textos a estudantes. Alguns montaram um mapa de conceitos com o texto ao lado. Outros fecharam o texto e escreveram o que lembravam. Uma semana depois, em perguntas de inferência, quem tinha lembrado acertou 84%, e quem tinha desenhado olhando, 65%. Fazer as duas coisas levou mais tempo e não superou lembrar [@oday2021, p. 994].

Um estudo anterior do mesmo laboratório, contado nesse artigo, completa a resposta. Com o texto **fechado**, tanto montar o mapa quanto escrever parágrafos ajudou a lembrar uma semana depois, em comparação com as mesmas tarefas de texto aberto [@oday2021, p. 987]. O que ensina é buscar na memória; a forma, você escolhe. Para arquitetura, isso libera o lápis e fecha a pasta: redesenhar os contêineres da sua última proposta sem olhar é revisão de verdade. Passar o desenho a limpo com o original ao lado é caligrafia.

# imagine
O ensaio que começa no compasso 40 acerta no principal: entrar no meio é uma habilidade, e só se treina entrando no meio.

A imagem esconde uma peça que explica esta aula. Os músicos de uma orquestra não têm a música inteira na estante. Cada um tem a **sua parte**: a flauta vê a flauta, com pausas numeradas. Só a regente tem a **grade**, a folha grande em que todas as partes aparecem alinhadas, compasso por compasso. Uma flautista pode tocar a parte dela sem um erro e entrar um compasso antes do oboé.

As folhas de uma proposta são partes. Falta quase sempre a grade. A tabela de fios desta aula é uma tentativa de escrevê-la, com uma linha por promessa e uma coluna por folha.

A imagem também engana. Na orquestra, o compositor escreveu a grade primeiro e tirou as partes dela. Em um projeto, as partes nascem antes, escritas por pessoas diferentes em semanas diferentes, e a grade precisa ser reconstruída. Por isso ela traz surpresas. Uma regente que lê a grade pela primeira vez no concerto está na posição da banca quando recebe a sua proposta.

# preveja
## Quatro pessoas lendo tudo, ou cada uma com uma pergunta?
A escola tem quatro pessoas para revisar a proposta. Duas maneiras: as quatro leem tudo com atenção, ou cada uma recebe um papel, como o de quem vai testar, o de quem vai construir e o de quem vai usar. Qual grupo acha mais problemas? Escreva a aposta.

Victor Basili e colegas testaram a ideia com profissionais que desenvolviam software para a agência espacial dos Estados Unidos. Na leitura por perspectiva, cada pessoa não só lê com um papel: ela **produz** algo. Quem testa escreve casos de teste, quem constrói esboça um desenho, quem usa escreve um pedaço do manual [@basili1996, p. 5 do manuscrito]. Depois, as listas foram somadas em equipes simuladas de três.

```svg alt="Quatro pares de barras: 44 e 53%; 30 e 31%; 48 e 62%; 79 e 85%" legenda="Cada par é uma rodada e um tipo de documento, em Basili e colegas. As equipes foram montadas na análise, somando leituras individuais."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">defeitos achados por equipes de três</text><text x="14" y="74" font-size="15" fill="#e6edf3" text-anchor="start">1ª, genérico</text><rect x="128" y="48" width="93.03" height="17" rx="4" fill="#94a3b8" /><text x="229.03" y="62" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">44%</text><rect x="128" y="69" width="111.09" height="17" rx="4" fill="#34d399" /><text x="247.09" y="83" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">53%</text><text x="14" y="130" font-size="15" fill="#e6edf3" text-anchor="start">1ª, agência</text><rect x="128" y="104" width="63.21" height="17" rx="4" fill="#94a3b8" /><text x="199.21" y="118" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">30%</text><rect x="128" y="125" width="65.73" height="17" rx="4" fill="#34d399" /><text x="201.73" y="139" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">31%</text><text x="14" y="186" font-size="15" fill="#e6edf3" text-anchor="start">2ª, genérico</text><rect x="128" y="160" width="101.22" height="17" rx="4" fill="#94a3b8" /><text x="237.22" y="174" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">48%</text><rect x="128" y="181" width="131.04" height="17" rx="4" fill="#34d399" /><text x="267.04" y="195" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">62%</text><text x="14" y="242" font-size="15" fill="#e6edf3" text-anchor="start">2ª, agência</text><rect x="128" y="216" width="166.53" height="17" rx="4" fill="#94a3b8" /><text x="302.53" y="230" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">79%</text><rect x="128" y="237" width="179.13" height="17" rx="4" fill="#34d399" /><text x="315.13" y="251" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">85%</text><rect x="60" y="280" width="16" height="14" rx="4" fill="#94a3b8" /><text x="82" y="293" font-size="15" fill="#94a3b8" text-anchor="start">leitura habitual</text><rect x="206" y="280" width="16" height="14" rx="4" fill="#34d399" /><text x="228" y="293" font-size="15" fill="#34d399" text-anchor="start">por perspectiva</text></svg>
```

Nas quatro comparações, as equipes por perspectiva acharam mais. Nas duas da rodada de 1995, a diferença passou com folga no teste estatístico que os autores usaram [@basili1996, p. 16-17 do manuscrito]. Na segunda, a de documentos da própria agência na rodada inicial, foi quase nada.

Antes de adotar, leia quem somou os estudos depois. Marcus Ciolkowski juntou os experimentos disponíveis em uma análise quantitativa. A leitura por perspectiva venceu a leitura sem método. **Perdeu para a lista de verificação.** E apareceram sinais fortes de que o resultado dependia de quem fazia a pesquisa [@ciolkowski2009]. Lemos o resumo.

O que fica para a sua revisão? Ler "com atenção" é o pior dos três. Uma lista curta de perguntas funciona ao menos tão bem quanto um papel. E a parte da ideia de Basili que esta aula aproveita é a que menos gente copia: **produzir algo a partir da folha**. Quem lê a decisão e desenha a seta descobre se a frase tinha informação suficiente para ser desenhada.

## Um cartão na mesa muda a conversa?
Você entrega a uma equipe um maço de cartões com palavras: suposição, risco, restrição, troca, opção, problema. Nada mais. Ajuda?

Antony Tang e colegas fizeram isso com doze equipes de estudantes, seis delas com os cartões, e compararam também cinco equipes de profissionais. Com cartões, as equipes de estudantes analisaram mais suposições, mais riscos, mais trocas e estruturaram mais o problema. **Duas coisas não mudaram de modo claro: a análise de restrições e a geração de opções** [@tang2018, p. 29]. Entre profissionais a tendência foi parecida, com equipes de menos para um teste. As equipes com cartões usaram quase 20% mais tempo em média, diferença que o teste dos autores não distingue do acaso. Elas também tinham três pausas marcadas para refletir [@tang2018, p. 28 e 34]. Parte do ganho pode vir da pausa, e não do cartão.

O resultado que não apareceu é o mais útil. Um lembrete faz a pessoa pensar mais sobre o que já está na mesa. Não põe na mesa a opção que ninguém trouxe, nem a restrição que ninguém contou. Para essas duas, você precisa de outra pessoa ou de outro documento. Dirce perguntou "por que não trocar tudo nas férias?" sem cartão nenhum: ela **era** o cartão.

Um estudo anterior do mesmo grupo mostra o outro limite. Com perguntas de reflexão feitas por quem ensinava, a discussão das equipes melhorou, mas só quando havia algum conhecimento do assunto. Quem não conhecia o domínio não conseguia trazer informação relevante, por melhor que fosse a pergunta [@razavian2016, p. 29 e 31 do relatório]. Revisão misturada supõe a primeira visita feita. Se tudo parecer novo, volte à aula do bloco.

## Quanto uma onda de 10% consegue enxergar?
A folha da escola diz que a primeira onda, com 100 matrículas, não teve erro. O limite é 0,5%. Suponha que o sistema novo já tivesse, naquele dia, o defeito que aparecerá depois, com 1,1% de erro. Qual era a chance de a primeira onda passar assim mesmo? Pense em um número antes de seguir. A resposta está na próxima parte, e ela muda o jeito de ler o plano inteiro.

# rodar
## A grade da escola, com um fio por linha
O programa guarda, para cada fio, o que cada folha diz. `None` quer dizer que a folha se cala. As frases vêm da parte curta e do que a banca descobriu lendo em voz alta.

```python rodar
FOLHAS = ("decisão", "desenho", "migração", "segurança")
FIOS = {
    "cópia para o antigo": ("um semestre", "tracejada", "diária", None),
    "quem manda no dado": ("o novo", "duas setas", "o novo", "o novo"),
    "aviso à família": (None, "sem verbo", None, None),
    "apagar matrícula": (None, None, None, "permitido"),
    "data do fim": ("um semestre", None, "um mês depois", None),
}


def falta_em(ditos):
    return [f for f, dito in zip(FOLHAS, ditos) if dito is None]


print("fio                    dito em  falta em")
for nome, ditos in FIOS.items():
    falta = falta_em(ditos)
    onde = ", ".join(falta) or "nenhuma"
    print(f"{nome:22} {4 - len(falta)} de 4   {onde}")
```

Leia a coluna do meio com desconfiança. "Quem manda no dado" aparece nas quatro folhas e é o fio **mais perigoso** da lista. Três dizem "o novo". O desenho mostra duas setas entrando no mesmo lugar, o que quer dizer dois donos. O programa conta presença, e não concordância. Uma pessoa precisa ler a linha.

O segundo achado está na última linha. "Um semestre" e "um mês depois da última onda" são duas datas para o mesmo fim. Podem coincidir. Se a última onda atrasar, deixam de coincidir, e alguém terá prometido à direção que o sistema antigo morre em junho enquanto o plano diz agosto.

Os outros três fios são silêncios. O aviso à família só existe em uma seta sem verbo: ninguém decidiu, ninguém planejou e ninguém deu permissão para enviar. A permissão de apagar só existe na folha de segurança: nenhuma decisão a pediu.

Repare no custo. A banca levou uma reunião para achar isso. A grade leva vinte minutos, e quem a preenche é quem escreveu as folhas.

## O que as três ondas enxergavam
O segundo programa responde à previsão. Ele calcula a chance de cada onda ficar dentro do limite, conforme o erro verdadeiro do sistema. Supõe que as matrículas erram de forma independente, com a mesma chance.

```python rodar
from math import comb

LIMITE = 0.005
ONDAS = (100, 400, 1000)


def passa(n, erro):
    """chance de a onda de n casos ficar dentro do limite"""
    aceita = int(n * LIMITE)
    return sum(comb(n, k) * erro**k * (1 - erro) ** (n - k) for k in range(aceita + 1))


print("erros aceitos:", [int(n * LIMITE) for n in ONDAS])
print("erro real    100 casos   400 casos  1000 casos")
for erro in (0.002, 0.005, 0.011, 0.02):
    chances = "".join(f"{passa(n, erro):12.0%}" for n in ONDAS)
    print(f"{erro:9.1%}{chances}")
```

Com 100 casos, o limite de 0,5% aceita **zero** erros, porque meio erro não existe. Agora leia a linha de 1,1%. Um sistema com o defeito inteiro passaria pela primeira onda uma vez em três. Pela segunda, em 18% das vezes. A onda de 100% quase não deixa passar.

Leia também a primeira linha. Um sistema bom, com 0,2% de erro, seria **reprovado** pela primeira onda em quase uma de cada cinco tentativas. A onda pequena erra para os dois lados.

A conclusão não é abandonar a onda pequena. Ela protege: um desastre atinge 100 famílias, e não 1.000. O que ela não faz é **provar**. A frase honesta para a ata é outra: "a primeira onda mostrou que o sistema não quebra na frente de todo mundo; sobre o limite de 0,5%, ainda não sabemos nada". [aula:coorte] separa esses dois papéis, e a aula sobre critério para avançar uma onda ([aula:gateonda]) cuida do momento de seguir.

```svg alt="Três ondas: com 100 casos passam 82% dos bons e 33% dos defeituosos; com 400, 95% e 18%; com 1.000, 98% e 4%" legenda="Uma onda boa deixaria a barra verde em cem e a vermelha em zero. A de 100 casos separa mal os dois."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">quem passa por cada onda</text><path d="M22 200H126" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><rect x="28" y="89.3" width="40" height="110.7" rx="4" fill="#34d399" /><text x="48" y="81.3" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">82%</text><rect x="76" y="155.45" width="40" height="44.55" rx="4" fill="#fb8b8b" /><text x="96" y="147.45" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">33%</text><text x="74" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">100 casos</text><path d="M148 200H252" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><rect x="154" y="71.75" width="40" height="128.25" rx="4" fill="#34d399" /><text x="174" y="63.75" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">95%</text><rect x="202" y="175.7" width="40" height="24.3" rx="4" fill="#fb8b8b" /><text x="222" y="167.7" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">18%</text><text x="200" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">400 casos</text><path d="M274 200H378" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><rect x="280" y="67.7" width="40" height="132.3" rx="4" fill="#34d399" /><text x="300" y="59.7" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">98%</text><rect x="328" y="194.6" width="40" height="5.4" rx="4" fill="#fb8b8b" /><text x="348" y="186.6" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">4%</text><text x="326" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">1.000 casos</text><rect x="24" y="240" width="16" height="14" rx="4" fill="#34d399" /><text x="46" y="253" font-size="15" fill="#34d399" text-anchor="start">sistema bom, 0,2% de erro</text><rect x="24" y="260" width="16" height="10" rx="4" fill="#fb8b8b" /><text x="46" y="270" font-size="15" fill="#fb8b8b" text-anchor="start">sistema com defeito, 1,1% de erro</text></svg>
```

A independência também merece uma ressalva. Se o defeito só aparece em matrícula de irmãos, e a primeira onda foi feita com o curso de adultos, ela podia ter mil casos sem ver nada. Quantidade não substitui variedade.

## Uma frase traduzida, passo a passo
O caso é novo: uma associação de feiras de rua, fictícia. O ADR dela tem a frase: *"O feirante pode trocar de ponto pelo celular até as 18h da véspera; aceitamos que a prefeitura receba a lista com atraso."* Tente traduzi-la antes de ler.

**Sublinhe o verbo e o preço.** O verbo é *trocar*. O preço é *a prefeitura recebe com atraso*. Uma frase de decisão sem preço ainda não dá para traduzir: falta saber o que se aceitou perder.

**Para o desenho.** Quem troca? Uma pessoa, com um celular. O que ela muda? O mapa de pontos. A quem isso interessa? À prefeitura e à feirante vizinha. A primeira versão tem uma pessoa, duas caixas e três setas. Ao pôr o verbo na seta da prefeitura aparece a primeira dúvida: ela *recebe* a lista ou *busca* a lista? O ADR não diz. **A tradução achou um buraco na decisão.**

**Para o plano.** Hoje a troca é feita por telefone, com um caderno. Na primeira feira com o aplicativo, quem manda: o caderno ou o mapa? Se os dois valerem, duas pessoas podem ganhar o mesmo ponto. O plano precisa de uma frase que o ADR não tinha: "a partir da feira de sábado, dia 7, o telefone também grava no mapa, e o caderno é fechado".

**Para a segurança e o tempo.** "Até as 18h" de que relógio? Quem pode trocar o ponto de outra pessoa, e fica registrado? O que a tela mostra às 18h03?

**De volta à decisão.** Quatro perguntas novas. Três se resolvem em uma conversa. Uma muda a decisão: quem trocava por telefone não tem celular, e a frase "pelo celular" as excluía sem que ninguém notasse. A versão nova diz "pelo celular ou pelo telefone da associação".

Conte os achados: quatro buracos em uma frase de duas linhas que todos tinham aprovado. Nenhum era erro de português, e nenhum aparecia relendo.

## Uma hora de revisão em que nada é relido
1. **Cinco minutos.** Pegue uma proposta sua, ou a da escola. Escolha uma frase da decisão que contenha um verbo e um preço.
2. **Quinze minutos.** Com tudo fechado, desenhe os contêineres que essa frase exige. Verbo em cada seta. Marque a linha que ficou em dúvida.
3. **Quinze minutos.** Ainda de memória, escreva o plano: primeira onda, limite, como volta, quando a volta acaba.
4. **Dez minutos.** Escreva quem precisa de que permissão para o plano acontecer, e que dado aparece na tela de alguém com atraso.
5. **Quinze minutos.** Abra as folhas originais e compare **fio por fio**. Para cada fio partido, uma linha: que folha se calou e que aula ensina a escrever aquilo.

O passo 5 costuma trazer uma irritação: "eu sabia isso". Sabia, e não escreveu. Para quem vai ler a proposta, as duas coisas são iguais.

# linhas
## Seis perguntas bastam para tocar em todos os pares
Uma revisão misturada costuma ser montada no olho: umas perguntas de cada bloco, em ordem sorteada. Se o objetivo é treinar as **junções**, dá para fazer melhor, e dá para saber quando parar.

::: teorema Quantas perguntas de três blocos cobrem todos os pares
Há seis blocos, e cada pergunta atravessa exatamente três. São necessárias pelo menos seis perguntas para que todo par de blocos apareça junto em alguma, e seis são suficientes.
:::
::: demonstracao
*Pelo menos seis.* Fixe um bloco. Ele precisa aparecer com cada um dos outros cinco. Uma pergunta que o contém traz só dois companheiros, então ele precisa estar em pelo menos três perguntas, porque duas dariam quatro companheiros. Somando os seis blocos, são pelo menos $6 \times 3 = 18$ presenças. Cada pergunta tem três. Logo são pelo menos $18/3 = 6$.

*Seis bastam.* Numere os blocos de 1 a 6 e use as perguntas 123, 124, 345, 346, 156 e 256. Confira os quinze pares: 12, 13 e 23 estão na primeira; 14 e 24, na segunda; 34, 35 e 45, na terceira; 36 e 46, na quarta; 15, 16 e 56, na quinta; 25 e 26, na sexta.
:::

Com 1 = decidir, 2 = desenhar, 3 = estilos, 4 = integrar, 5 = modernizar e 6 = segurança e tempo real, as seis perguntas da prova são os exercícios 2 a 7 desta aula. Os exercícios 8 a 13 repetem os trios com outros casos.

A prova serve além daqui. Uma banca com seis especialistas que só pode reunir três de cada vez precisa de seis reuniões para que toda dupla converse. Uma reunião com os seis juntos resolve em uma, e nela metade das pessoas costuma ficar calada; esse segundo custo a matemática não vê.

## Datas se resolvem aos pares; escolhas, não
O fio da data do fim estava partido em duas folhas. Como conferir se um conjunto de folhas pode ser verdadeiro ao mesmo tempo? A primeira ideia é comparar duas a duas. Às vezes isso é suficiente, e às vezes engana. A diferença é precisa.

::: teorema Janelas que combinam duas a duas combinam todas
Cada folha aceita uma janela contínua de datas, com começo e fim. Se toda dupla de folhas tem ao menos uma data em comum, então existe uma data que serve a **todas** as folhas.
:::
::: demonstracao
Chame de $c$ o começo mais tardio entre todas as janelas e de $f$ o fim mais cedo. A janela que começa em $c$ e a que termina em $f$ têm uma data em comum, por hipótese, ou são a mesma janela. Nos dois casos, $c \le f$. Agora tome a data $c$. Toda janela começa em $c$ ou antes, porque $c$ é o começo mais tardio. E toda janela termina em $f$ ou depois, portanto não antes de $c$. Logo $c$ está dentro de todas.
:::

É um caso particular de um resultado de geometria conhecido pelo nome de Helly. Para a escola: a decisão aceita desligar o antigo entre janeiro e junho; o plano, entre maio e agosto; a secretaria, entre junho e julho. As três duplas combinam. Então há uma data comum, e é junho.

Agora troque datas por escolhas. A decisão aceita *ondas* ou *sombra*. O plano da equipe sabe fazer *sombra* ou *virada*. A segurança autoriza *virada* ou *ondas*. Compare aos pares: decisão e plano concordam em sombra, plano e segurança em virada, segurança e decisão em ondas. **Toda dupla sai da reunião feliz, e não existe opção que sirva às três.**

A prova quebra porque as escolhas não têm ordem: não há um "começo mais tardio" entre ondas, sombra e virada. A regra prática que sai daqui é curta. Prazos, orçamentos e limites de erro podem ser acertados em conversas de dois. Escolhas de desenho precisam de todo mundo na mesma sala, ou de uma lista em que cada folha marque o que aceita. [aula:visoesconjunto] trata do caso em que uma folha central serve de referência para as outras.

## Uma gramática para traduzir
As traduções se repetem. A tabela junta as que mais aparecem neste nível. Ela diz o que procurar em cada folha quando uma frase começa em outra.

| Se a decisão diz | O desenho precisa mostrar | A migração precisa dizer | Segurança e tempo precisam dizer |
|---|---|---|---|
| "aceitamos dois sistemas" | as duas caixas e a seta entre elas | quando uma sai | quem ainda entra na antiga |
| "avisar em vez de esperar" | uma seta diferente, com legenda | quem recebe os avisos que ficaram na fila na virada | por quanto tempo o aviso vale |
| "só este serviço grava" | uma única seta de gravação | em que dia o direito de gravar passa | que conta grava, e a regra que reprova as outras |
| "recusamos a opção B" | nada, e o motivo na nota | o que faria B voltar | que risco de B deixou de existir |
| "revemos se passar de X" | onde X é medido | quem olha na semana da onda | quem pode ver o número |
| "compramos pronto" | a caixa de fora, com dono | como os dados voltam se sairmos | o que o fornecedor consegue ler |

A quarta linha surpreende. Uma recusa não tem desenho, e por isso é a primeira coisa que alguém refaz sem saber. É o caso em que uma regra testada vale mais que uma figura, como mostra [aula:fitness].

Use a tabela ao contrário também. Uma seta que não corresponde a nenhuma frase da decisão foi escolhida por alguém, em algum momento, sem registro. Uma permissão que não corresponde a nenhuma seta é acesso sem motivo.

## Uma frase, seis blocos, seis trabalhos
"O sistema antigo continua ligado." A frase tem cinco palavras e cabe em qualquer reunião. Passe-a pelos blocos.

| Bloco | A pergunta que ele faz | O que escrever |
|---|---|---|
| Decidir | Quanto custa por mês, e até quando aceitamos? | Uma linha de preço e uma data que alguém assina |
| Desenhar | Quem ainda fala com ele, e por onde? | As setas que restaram, com o verbo |
| Estilos | Que formato antigo ele obriga o novo a respeitar? | O nome da peça que traduz, e quando ela sai |
| Integrar | Ele recebe ou pede? Quem nota se parar? | A direção da seta e o alarme |
| Modernizar | Ele ainda é a volta, ou já é só um arquivo? | O último dia em que voltar funciona |
| Proteger | Quem tem acesso a ele e já não deveria ter? | A lista de contas e a data da limpeza |

A última linha é a que mais some. Todo o cuidado de acesso vai para o sistema novo. O antigo fica ligado "por segurança", com as contas de quem saiu há três anos. Em uma volta de emergência, essas contas voltam a valer.

## Doze pares que este nível deixa grudados
Cubra a coluna do meio e diga a diferença em uma frase, sem usar as palavras da primeira coluna.

| Par | A pergunta que separa | Onde refazer |
|---|---|---|
| evento e comando | quem manda espera que algo aconteça, ou só conta o que houve? | [aula:eventos] |
| contêiner e componente | ele executa sozinho ou mora dentro de outro? | [aula:c4cont] |
| fachada e gateway | nasceu para sair ou para ficar? | [aula:fachada] |
| gateway e BFF | a regra é de todos os canais ou de um só? | [aula:bff] |
| camada anticorrupção e modelo canônico | traduz para mim ou para todo mundo? | [aula:acl] |
| tráfego-sombra e onda | alguém recebe a resposta do sistema novo? | [aula:sombra] |
| expandir e contrair | as duas versões ainda leem a tabela? | [aula:expandir] |
| cópia e dono | se os dois números forem diferentes, qual está errado? | [aula:fonteverdade] |
| autenticar e autorizar | quem é você, ou o que você pode aqui? | [aula:zerotrust] |
| mascarar e anonimizar | alguém consegue desfazer? | [aula:protecao] |
| monólito e monólito modular | uma equipe consegue mudar uma parte sem ler as outras? | [aula:monolito] |
| critério de qualidade e desejo | que número faria a gente dizer não? | [aula:atributos] |

## O caminho de volta: que aula reabrir, e por qual sinal
A primeira coluna descreve o que apareceu na sua resposta. A terceira só entra se o erro se repetir.

| O que a sua resposta fez | Reabra | Se repetir |
|---|---|---|
| Apresentou uma opção só | [aula:tradeoff] | [aula:antiadr] |
| Deu o total da matriz como motivo | [aula:tradeoff] | [aula:matrizestilo] |
| Não disse o que faria mudar de ideia | [aula:adrvivo] | [aula:reversivel] |
| Usou o mesmo rigor para tudo | [aula:reversivel] | [aula:decisao] |
| Escreveu "rápido", "seguro" ou "escalável" sem número | [aula:atributos] | [aula:docdesenho] |
| Desenhou seta sem verbo ou sem direção | [aula:diagramaruim] | [aula:assincc4] |
| Misturou sistemas e peças internas na mesma figura | [aula:c4] | [aula:c4comp] |
| Esqueceu pessoas e sistemas de fora | [aula:c4ctx] | [aula:visoesconjunto] |
| Separou em serviços porque "escala" | [aula:micro] | [aula:monolito] |
| Escolheu o estilo pelo nome | [aula:estilos] | [aula:matrizestilo] |
| Chamou e esperou quando podia avisar | [aula:sincassinc] | [aula:eventos] |
| Deixou o modelo antigo entrar no novo | [aula:acl] | [aula:canonico] |
| Dois serviços na mesma tabela | [aula:bancocomum] | [aula:bancoserv] |
| Começou pela jornada mais difícil | [aula:primeirajornada] | [aula:strangler] |
| Disse "se der errado, voltamos" sem prazo | [aula:corte] | [aula:reversivel] |
| Gravou dos dois lados e chamou de cópia | [aula:fonteverdade] | [aula:bidirecional] |
| Comparou só o total na conferência | [aula:reconciliar] | [aula:migrarbanco] |
| Avançou a onda pela data | [aula:gateonda] | [aula:coorte] |
| Protegeu a pessoa e esqueceu o objeto | [aula:ameaca] | [aula:menorpriv] |
| Mostrou um número velho sem a hora dele | [aula:saldoreal] | [aula:statusopen] |
| Escreveu uma regra que ninguém testa | [aula:fitness] | [aula:cincofitness] |

São 21 sinais para quase cem aulas. O mapa é um julgamento desta aula. Se um sinal mandar você à página errada duas vezes, risque-o e escreva o seu.

## Cinco choques entre blocos, e o que decide cada um
**Guardar a volta contra limpar o acesso.** Modernizar quer o antigo pronto para voltar. Proteger quer contas e portas fechadas. *O que decide:* quem usaria a volta. Deixe ligado o caminho que o plano de volta usa e feche todos os outros. Se ninguém sabe dizer que contas são essas, a volta nunca foi ensaiada.

**Um só dono do dado contra um canal rápido.** Integrar quer uma fonte. O tempo real quer resposta em 200 milissegundos, e a fonte leva 900. *O que decide:* o que a pessoa faz com o número. Se ela só olha, uma cópia com a hora ao lado resolve. Se ela gasta com base nele, a consulta vai ao dono no momento de gastar, e o número da tela é informativo.

**Decidir tarde contra desenhar cedo.** [aula:reversivel] recomenda adiar o que é caro de desfazer. A equipe precisa de um desenho para começar na segunda. *O que decide:* que setas do desenho dependem da escolha adiada. Pinte-as de outra cor. Se forem duas em dez, comece pelas oito. Se forem sete, a decisão não pode mais ser adiada.

**Menos peças contra defesa em camadas.** O monólito tem uma porta. Um pedido protegido passa por vários controles. *O que decide:* o que cada controle pega que o anterior não pega. Dois controles que falham pelo mesmo motivo contam como um. [aula:cincofitness] prova isso para verificações, e o raciocínio vale aqui.

**Regra testada contra exceção de migração.** A regra diz que só o dono grava. Durante três meses, a cópia para o antigo grava em outro lugar. *O que decide:* se a exceção tem nome e data. Escreva-a **dentro** do teste: "exceto a cópia para o antigo, até 30 de junho". No dia 1º de julho o teste reprova sozinho, e alguém precisa responder. Desligar o teste durante a migração é a maneira mais comum de descobrir, em dezembro, que ele ficou desligado.

# quebre
## A volta que perdeu Cida tinha três folhas certas
Releia o caso da lista velha com os fios na mão. A decisão dizia "com cópia para o antigo". O desenho tinha a seta tracejada. O plano dizia que a volta era possível. Na terça-feira, a cópia falhou, e **as três folhas continuaram certas**. Nenhuma delas é atualizada por uma falha.

É o limite da grade. Ela confere se as folhas concordam entre si. Não confere se o mundo concorda com elas. Para isso existem a conferência diária e o ensaio. O programa dos fios dá "inteiro" para uma promessa que parou de ser cumprida às três da tarde.

A regra que junta as duas coisas: todo fio que sustenta uma volta precisa de **um sinal no mundo**, com nome de quem olha. Para a cópia, "número de matrículas dos dois lados, às oito da manhã, Lúcia". Sem isso, a palavra "cópia" na decisão é um desejo. [aula:reversivel] conta três empresas que descobriram, no pior dia, qual peça da volta faltava.

## Um caso real: o formulário de matrícula que saiu incompleto
Em dezembro de 2023, o órgão que administra o auxílio estudantil federal dos Estados Unidos trocou o sistema que recebe os pedidos de bolsa e empréstimo. É, em escala nacional, o problema da Pauta Viva: estudantes, prazos de escola, um sistema antigo e um novo. O órgão de auditoria do Congresso publicou o que encontrou [@gao2025]. Leia e nomeie o bloco de cada fato antes da tabela.

- O contrato definia o sistema em 25 exigências, todas previstas para o lançamento. Em agosto de 2024, oito meses depois, nove ainda não estavam no ar, entre elas a de **corrigir** um pedido já enviado.
- O sistema não foi testado com estudantes, famílias e faculdades de verdade antes do lançamento. O motivo dado foi falta de tempo.
- Quem tinha nascido no ano 2000 não conseguia passar de uma parte do formulário.
- Estudantes com pai, mãe ou cônjuge sem número de seguridade social encontraram barreiras sérias para terminar.
- Nos cinco primeiros meses, 4,0 dos 5,4 milhões de ligações para a central de ajuda ficaram sem resposta.

| Fato | Bloco da queixa | Fio partido |
|---|---|---|
| Nove exigências fora | Decisão | O que ficou de fora mudou, e quem dependia não foi reescrito |
| Sem teste com gente real | Migração | "Pronto" não tinha critério visto por quem usa |
| Nascidos em 2000 | Parece código | O caso não estava em nenhuma folha de teste |
| Família sem o número | Desenho | Uma pessoa que existe não aparecia no contexto |
| Ligações sem resposta | Integração | A central de ajuda é uma peça do sistema, e ficou fora do desenho |

A classificação é desta aula, e o relatório não fala em blocos.

O ano seguinte é a parte que ensina a consertar. A nova edição abriu em quatro fases, de outubro a novembro de 2024. A primeira recebeu cerca de 680 pedidos; a segunda, perto de mil; a terceira, 10 mil; a quarta, que terminou aberta a quem quisesse, levou o total a 122.340. O órgão disse que procurou de propósito gente fora do caso típico, incluindo famílias com e sem o número. Encontrou e corrigiu cerca de 30 defeitos, com engenheiros na sala vendo as pessoas usarem, e lançou sem defeito crítico conhecido [@gao2025].

Repare no que as fases tinham e a primeira onda da escola não tem: **variedade escolhida**. As 680 primeiras respostas não provavam uma taxa de erro. Mostravam se cada tipo de pessoa conseguia chegar ao fim.

::: limite O que esse caso não prova
O relatório compara dois anos do mesmo órgão. Entre um e outro mudaram o prazo, a atenção pública, a equipe e o próprio formulário, que já existia. Não dá para dizer que as quatro fases causaram a melhora. A auditoria ainda aponta falta de plano escrito para os próximos testes. O número de defeitos foi informado por quem os corrigiu.
:::

## Ver o erro dos outros ensina menos do que parece
Esta aula mostra propostas com defeito e pede que você os ache. Funciona? Ecenaz Alemdag e colegas reuniram 42 trabalhos que compararam exemplos com erro e exemplos corretos ou resolução de problemas. O efeito médio foi positivo e fraco: 0,136. A diferença veio do que acontecia depois. Quando a pessoa precisava **explicar o erro**, ou recebia uma explicação dele, aprendia mais do que quando só o via [@alemdag2025]. Lemos o resumo.

Traduza para o seu estudo. Achar a seta sem verbo e sorrir vale pouco. Escreva a linha que falta: "sem o verbo, a equipe de avisos pode achar que precisa responder na hora, e a matrícula trava se ela cair". Se você não consegue escrever a consequência, achou o defeito por hábito.

## Consistência também pode ser um defeito
Quatro folhas que dizem a mesma coisa dão uma sensação de solidez. Às vezes ela vem de uma pessoa só, que copiou a frase quatro vezes. O acordo entre as folhas prova que elas têm a mesma origem, e não que a frase é verdadeira.

Rebekka Wohlrab e colegas perguntaram a profissionais sobre inconsistências em descrições de arquitetura, em dois questionários com 93 e 72 respostas. Diferenças de **palavra** incomodam pouco. As que doem são de interface, de regra e de padrão, e a consequência costuma aparecer tarde, quando consertar já é caro [@wohlrab2019, p. 9 do manuscrito]. A maioria trabalhava em empresas com mais de 2.000 pessoas, muitas do setor automotivo; uma escola de música fica longe dali.

A recomendação deles não é descrever tudo e manter tudo igual. É separar o que existe hoje do que está planejado, e pôr na descrição antecipada **o mínimo de elementos, sobretudo os que atravessam equipes** [@wohlrab2019, p. 7 do manuscrito].

Isso corrige um exagero possível desta aula. Se a grade tem quarenta fios, ninguém a mantém. Escolha os que atravessam pessoas: o que uma equipe promete e outra precisa cumprir. O resto pode divergir por uma semana sem que ninguém se machuque.

## Quem recebe precisa devolver a frase
Uma promessa escrita por uma pessoa e cumprida por outra passa por uma entrega. Hospitais fazem isso a cada troca de turno, e lá alguém mediu o que acontece quando a entrega é organizada.

Amy Starmer e colegas acompanharam 10.740 internações em nove hospitais, antes e depois de padronizar a passagem entre residentes. Os erros médicos caíram de 24,5 para 18,8 por 100 internações, 23% a menos. Em três dos nove hospitais a queda não ficou clara. E a conversa não ficou mais longa [@starmer2014]. Lemos o resumo. O estudo compara dois períodos, sem sorteio, e outras melhorias podem ter vindo junto. [aula:interacao] conta as cinco partes do roteiro e o que se viu depois em mais hospitais.

O que trazer para uma proposta? Peça a quem vai cumprir o fio que o **escreva com as próprias palavras**, na folha dela. "Você disse que copiamos até junho. Entendi que, se a cópia parar em um sábado, eu volto ao antigo no domingo. É isso?" Muitas vezes não é. A comparação com o hospital é nossa: ninguém mediu isso em arquitetura, que tenhamos encontrado.

A diferença entre concordar e devolver é grande. "Tudo certo por mim" conserva o mal-entendido inteiro. Uma frase devolvida o mostra em dez segundos.

## O fio partido que três pessoas viram e ninguém disse
No corredor, depois da reunião, Quirino comenta: "fiquei com uma dúvida boba. Quem avisa a escola quando a visita é cancelada?". Lucinda para de andar. "Eu também não achei." Pascoal diz que imaginou que estivesse na folha dela. A proposta tinha sido aprovada havia seis minutos.

A cena é composta e fictícia. Um museu de ciências vai trocar o caderno de visitas escolares por um sistema de agendamento. Josefa escreveu a decisão, Pascoal o desenho, Lucinda o plano e Quirino a folha de acesso. Emerenciana, que dirige o museu, abriu a reunião com simpatia: "espero que hoje seja só para assinar". Durante quarenta minutos, três pessoas tiveram a mesma dúvida, e cada uma concluiu que o problema era dela.

Volte aos quarenta minutos e veja o que cada silêncio protegia. **Quirino** é o mais novo ali, e perguntar o que todos pareciam saber custava caro. **Pascoal** almoça com Josefa, que passou três fins de semana naquele texto. **Lucinda** achou que a resposta estava em outra folha, e não quis dizer em público que não a tinha lido. Nenhum deles foi covarde. Cada um leu o silêncio dos outros como resposta.

### O nome disso, e onde foi medido
A psicologia chama de **ignorância pluralista**: quase todos têm uma dúvida, e cada um acredita ser o único. James Westphal e Michael Bednar a procuraram em um lugar cheio de gente experiente e com poder para falar: conselhos de administração de empresas médias dos Estados Unidos. Quando a empresa ia mal, conselheiros de fora subestimavam o quanto os colegas partilhavam da preocupação deles com a estratégia. Por isso falavam menos, e a estratégia mudava menos [@westphal2005]. Lemos o resumo.

O mesmo estudo traz um dado que contraria um conselho comum. O efeito dependia da composição do grupo: pesavam a semelhança entre os conselheiros e os laços de amizade entre eles. O resumo não diz quanto. Portanto, "somos um time unido" não é prova de que as dúvidas apareceram. E são questionários de conselheiros, em outro país; levar isso a uma mesa de quatro pessoas é da aula.

Uma conta mostra por que não dá para contar com a coragem. Suponha que cada um dos três tivesse 30% de chance de falar, sem influência dos outros. A dúvida apareceria em 66% das reuniões. Em uma de cada três, ninguém falaria. E a suposição é otimista, porque quem vê os outros calados fala menos ainda.

### Reabrir ou consertar em silêncio
Quirino volta à mesa com um problema que ele mesmo criou ao comentar. Duas respostas são razoáveis.

**Consertar sem alarde.** Lucinda acrescenta uma linha no plano, "a recepção telefona", e amanhã ninguém se lembra. É rápido e poupa Josefa. Mas a decisão continua dizendo que "o sistema avisa", e agora há duas folhas com respostas diferentes. A próxima pessoa a ler vai escolher uma.

**Reabrir.** Emerenciana precisa voltar atrás em algo que já assinou. A aprovação atrasa seis dias, e a primeira escola, que contava com a data, terá de esperar. Josefa ouve, na frente de todos, que faltou uma frase no texto dela.

Quirino procura Josefa **antes** de procurar a diretora. "Achei um buraco que está nas quatro folhas, inclusive na minha. Quero reabrir, e prefiro que você saiba por mim." Ela não gosta. Pergunta por que ele não falou na hora. Ele responde: "porque achei que só eu não sabia". Ela pensa um pouco e diz que também tinha ficado em dúvida, na terça, escrevendo.

Eram **quatro**.

A proposta é reaberta. Os seis dias se perdem mesmo. A escola que esperava remarca, reclama, e tem razão.

::: exercicio Uma frase para reabrir o que já foi aprovado
Você percebeu, uma hora depois da aprovação, que nenhuma folha diz quem faz uma coisa importante. Diga em voz alta o que falaria a quem assinou. Cabe em trinta segundos. Depois escreva.
:::
::: solucao
Uma versão: "Emerenciana, preciso reabrir um ponto do que aprovamos às dez. Nenhuma das quatro folhas diz quem avisa a escola quando a visita é cancelada, e a minha é uma delas. Eu tive a dúvida na reunião e não falei. Se deixarmos assim, uma turma chega e encontra a porta fechada. Proponho decidir isso até quarta e assinar de novo só esse trecho. O custo é adiar a primeira visita em seis dias."

**Correção, de 0 a 5.** Diz o buraco em uma frase que quem não é técnica entende (1). Inclui a própria folha e o próprio silêncio (1). Mostra a consequência em gente, e não em documento (1). Pede algo pequeno, com data (1). Diz o preço de reabrir (1). Perde dois pontos quem conta quem mais ficou calado: essa parte é de cada um.
:::

**Um degrau acima.** Quem é principal não pede coragem na próxima reunião. Pede que cada pessoa escreva, antes de abrir a boca, uma dúvida que não conseguiu resolver, e lê todas sem dizer de quem são. Leva três minutos. Uma diretora repara na frase com que abriu a manhã. "Espero que hoje seja só para assinar" era gentileza com quem tinha trabalhado muito, e **avisou a todos o preço de uma pergunta**. Na vez seguinte, ela abre assim: "eu assino quando alguém me disser onde esta proposta quebra".

## Seis frases que costumam esconder um fio partido
| Frase da proposta | A tradução que ninguém fez |
|---|---|
| "Integração com o legado" | Quem chama quem, e o que acontece às três da manhã |
| "Se necessário, fazemos rollback" | Até que dia, com que dados, e quem aperta |
| "Os dados serão sincronizados" | Quem ganha quando os dois lados discordam |
| "Acesso restrito à equipe" | Que contas, e o que acontece quando alguém sai da equipe |
| "Em tempo quase real" | Quantos segundos, e o que a tela diz enquanto isso |
| "A arquitetura permite evoluir" | Que mudança concreta ficou mais barata, e qual ficou mais cara |

São todas verdadeiras, e nenhuma pode ser desmentida. É o sinal: uma frase que não pode estar errada ainda não prometeu nada.

## No Brasil: livros escritos para quem já sabe
Guilherme Germoglio Barbosa, em seu mestrado em Campina Grande, avaliou os livros de arquitetura de software disponíveis para uma turma de graduação. A queixa dele não é de qualidade. É de público: boa parte supõe que o leitor já trabalha na área, com exemplos militares ou de grandes sistemas que nada dizem a quem está começando [@barbosa2009, p. 5]. Alguns cursos, nota ele, reduzem a disciplina aos padrões, o que é útil e insuficiente [@barbosa2009, p. 4]. A resposta foi escrever um livro-texto construído sobre exemplos que a turma reconhece.

É a leitura de um autor, feita em 2009, e ele não mediu o aprendizado das turmas. Mesmo assim, dá um motivo para o jeito desta revisão. Quem só viu cada assunto em um caso gigante não treinou a tradução em nenhum. Uma rádio, uma feira e uma creche têm todas as junções que um sistema grande tem, e cabem em uma folha.

## Quando esta revisão atrapalha
**Quando a proposta é de um dia.** Uma troca que se desfaz em uma hora não precisa de quatro folhas. A grade dela é uma mensagem.

**Quando você ainda não viu os blocos.** As perguntas de reflexão só ajudaram quem já conhecia o assunto. Misturar cedo demais produz respostas vagas em tudo.

**Quando vira caça ao colega.** Achar fios partidos na proposta dos outros é agradável e costuma ser malfeito. Comece pela sua, em voz alta. Na revisão da outra pessoa, traga a pergunta, e não o defeito: "onde está escrito quem avisa a família?".

**Quando a resposta não está nas folhas.** Lúcia sabia que alguém apaga matrículas em março. Nenhuma folha dizia, e nenhuma releitura diria. Se três fios seguidos dependem de um fato que ninguém escreveu, levante e pergunte.

# agora
## Como usar estes casos
São doze casos curtos, uma demonstração e uma questão de qualificação. Nenhum diz de que bloco é. Escreva a resposta e, embaixo, **que folha você precisou abrir de memória**. Cada solução termina com os blocos que o caso atravessa e as aulas onde refazer. Na segunda volta, não repita o caso: pegue a sua resposta e traduza-a para uma folha que ela não usou.

Pessoas, organizações e números são fictícios.

::: exercicio 1. Básico: a rádio de cinco caixas
A rádio comunitária Onda Curta decidiu, em um ADR de março: "um programa só, dividido em módulos, porque somos três pessoas". O desenho de contêineres, de junho, mostra cinco caixas que executam, cada uma com seu banco. Ninguém registrou mudança. Qual das duas folhas está errada?
:::
::: solucao
Ainda não dá para saber, e é essa a resposta. Há três histórias possíveis. A equipe separou o programa e não registrou. A equipe desenhou módulos como se fossem contêineres. Ou alguém desenhou o plano para o ano que vem e não escreveu "futuro".

A pergunta que separa: "quantos processos sobem quando vocês ligam o sistema?". Se a resposta for um, o desenho errou o nível. Se for cinco, a decisão de março deixou de valer sem que ninguém dissesse, e o motivo dela, três pessoas, precisa ser relido.

Não peça para "atualizar a documentação". Peça o fato, e depois conserte a folha que mentiu.

**Blocos:** decidir, desenhar, estilos. **Onde refazer:** [aula:c4cont], [aula:adrvivo], [aula:monolito].
:::

::: exercicio 2. Básico: o estoque que dorme
Um banco de alimentos avisa as cozinhas parceiras quando chega comida. O ADR diz "avisar por evento". O desenho mostra uma seta cheia, "envia estoque". O sistema de uma das cozinhas fica desligado das duas às quatro da manhã. Chegam 240 avisos por dia, espalhados por igual. O que muda se a seta for chamada, e não evento? Que linha falta no ADR?
:::
::: solucao
Como chamada, os avisos das duas horas desligadas falham: $240 \times 2/24 = 20$ por dia. Quem chama precisa decidir o que fazer com eles, e o desenho não diz. Como evento guardado, os vinte esperam e chegam às quatro.

Falta no ADR a **validade**. Um aviso de sopa pronta que chega duas horas depois pode fazer alguém dirigir à toa. A linha: "avisos com mais de uma hora não são entregues; o sistema oferece à cozinha seguinte". O evento resolveu a queda, e criou uma pergunta que a chamada não tinha.

No desenho, a seta de evento precisa parecer diferente da chamada, com legenda. A seta cheia de hoje faz a equipe da cozinha construir o lado errado.

**Blocos:** decidir, desenhar, integrar. **Onde refazer:** [aula:sincassinc], [aula:assincc4], [aula:eventos].
:::

::: exercicio 3. Intermediário: o preço que mora em dois lugares
Uma cooperativa de táxis quer tirar o cálculo de preço do sistema grande e pôr em um serviço próprio. Os dois vão ler e gravar a mesma tabela de tarifas "só durante a transição". A equipe pergunta se começa criando o serviço ou mexendo na tabela. Responda e diga o que fazer com a palavra "transição".
:::
::: solucao
Nem um, nem outro. Comece decidindo **quem grava**. Com dois gravando, um reajuste feito em um lado pode ser desfeito pelo outro, e o passageiro paga o preço de ontem.

Uma ordem que funciona: criar o serviço apenas lendo; fazer o sistema grande pedir o preço a ele, e comparar as duas respostas por algumas semanas sem que o passageiro perceba; passar a gravação para o serviço em um dia combinado; e só então fechar o acesso do sistema grande à tabela. Mudar o formato da tabela vem depois, quando há um leitor só.

"Transição" precisa de uma data e de um teste. Escreva na esteira: "o sistema grande não grava em tarifas depois de 30 de setembro". A tabela compartilhada temporária é uma das coisas mais duradouras que existem.

**Blocos:** estilos, integrar, modernizar. **Onde refazer:** [aula:bancocomum], [aula:sombra], [aula:fonteverdade].
:::

::: exercicio 4. Intermediário: o resultado que chegou duas vezes
Um laboratório usa uma função que acorda quando chega um exame e envia o resultado ao celular do paciente. Às vezes ela roda duas vezes para o mesmo exame. Ela tem permissão para ler e gravar em **todas** as pastas de exames. A tela mostra "resultado disponível", sem hora. Ache um problema de cada um de três blocos e diga qual você conserta primeiro.
:::
::: solucao
*Integrar:* a entrega pode se repetir, e o envio não tem como reconhecer a repetição. O paciente recebe duas mensagens; se a segunda vier de um exame corrigido, ele não sabe qual vale. *Proteger:* a função precisa ler a pasta dos exames prontos e marcar o envio. Gravar em todas permite que um defeito apague exames. *Tempo real e estilos:* a função acorda quando pode, e pode demorar. Sem a hora do exame na tela, um resultado de ontem parece o de hoje.

Primeiro, a permissão. É o único dos três em que o estrago não tem volta, e o conserto não depende de código novo. Depois, a chave de repetição: um registro por exame e versão, conferido antes de enviar. Por último, a hora.

Quem começa pela mensagem duplicada conserta o que os pacientes reclamam. É um bom motivo, e o pior dos três danos continua aberto.

**Blocos:** estilos, integrar, segurança e tempo real. **Onde refazer:** [aula:serverless], [aula:menorpriv], [aula:saldoreal].
:::

::: exercicio 5. Intermediário: a volta que abre uma porta
Uma editora trocou o sistema de contratos. O antigo fica ligado por três meses, para a volta. Ele tem 31 contas; nove são de gente que já saiu. As opções, com notas de 0 a 4: *deixar como está*, voltar 4 e exposição 1; *deixar só a conta que a volta usa*, voltar 3 e exposição 4; *desligar em uma semana*, voltar 1 e exposição 4. Voltar pesa 3. A partir de que peso para a exposição a segunda opção vence?
:::
::: solucao
Chame o peso da exposição de $w$. Os totais são $12 + w$, $9 + 4w$ e $3 + 4w$. A segunda vence a primeira quando $9 + 4w > 12 + w$, isto é, $w > 1$. Ela vence a terceira sempre, por 6 pontos.

Então a decisão depende de uma pergunta de uma linha: exposição pesa mais que um terço do que pesa voltar? Para contratos com dados pessoais, quase toda casa dirá que sim.

O que a conta não mostra é por que a nota de voltar caiu de 4 para 3. Com as contas fechadas, uma volta de emergência obriga alguém a reabri-las. Quanto tempo leva? Se for vinte minutos, e a volta precisa acontecer em quinze, a nota está errada. Ensaie com as contas fechadas.

**Blocos:** decidir, modernizar, proteger. **Onde refazer:** [aula:tradeoff], [aula:corte], [aula:menorpriv].
:::

::: exercicio 6. Intermediário: a seta que ninguém desenhou
Durante a migração do cadastro de uma rede de academias, uma pessoa exporta toda noite uma planilha do sistema novo e a envia à equipe do antigo, para conferência. A planilha tem nome, documento e telefone de 18 mil pessoas. O desenho de contêineres não a mostra. "É temporário", dizem. O que você desenha, o que tira da planilha e o que escreve no plano?
:::
::: solucao
Desenhe a seta. Tracejada, com verbo, dono e data: "exporta cadastro para conferência, toda noite, até 15 de maio". O temporário é a parte do sistema que menos gente revisa, e por isso é a que mais precisa aparecer.

Da planilha, tire quase tudo. Para conferir, bastam um identificador que não revele a pessoa, um resumo calculado dos campos e a data da última mudança. Se o resumo diferir, alguém autorizado abre o caso dentro do sistema. O resumo de um documento curto pode ser adivinhado por tentativa, então use uma chave secreta no cálculo.

No plano: onde o arquivo fica, quem o abre, em quantos dias é apagado e quem confirma que foi. A conferência continua diária. O que muda é que ela deixa de criar uma cópia do cadastro por noite na caixa de entrada de alguém.

**Blocos:** desenhar, modernizar, proteger. **Onde refazer:** [aula:c4cont], [aula:reconciliar], [aula:protecao].
:::

::: exercicio 7. Intermediário: a matriz que contou equipes
A matriz de estilos de uma rede de bibliotecas deu vitória a serviços separados: 31 a 26. O critério "equipes podem publicar sem esperar as outras" pesou 4, com nota 4 para serviços e 1 para o monólito modular. O desenho mostra nove serviços. A rede tem duas equipes. O que você refaz?
:::
::: solucao
Refaça a nota, e não o peso. Com duas equipes, o ganho de publicar separado existe para **uma** fronteira, e não para nove. Uma nota 2 ou 3 para o monólito modular, com dois módulos e publicação frequente, é defensável. Cada ponto a mais na nota vale quatro no total: com nota 2, o placar vira 31 a 30; com nota 3, 31 a 34.

A decisão muda com um ponto. Não é caso para mais uma rodada de notas. É caso para uma pergunta de fato: quantas vezes, no último trimestre, uma equipe esperou a outra para publicar? Se foram duas, ninguém precisa de nove serviços. Se foram trinta, dois serviços já resolvem.

O desenho entregou o defeito que a matriz escondia. O número nove não saiu de critério nenhum.

**Blocos:** decidir, desenhar, estilos. **Onde refazer:** [aula:matrizestilo], [aula:micro], [aula:diagramaruim].
:::

::: exercicio 8. Intermediário: três tentativas, uma porta
Uma prefeitura pôs uma porta única na frente de três aplicativos. Ela aguenta 300 pedidos por segundo. No pico chegam 180. O ADR registra: "folga de 40%". Cada aplicativo tenta de novo, até três vezes ao todo, quando a resposta demora. O que acontece em um dia em que o sistema de trás fica lento? Que linha entra no desenho?
:::
::: solucao
Se todos os pedidos demorarem, cada um vira até três: $180 \times 3 = 540$ por segundo em uma porta de 300. A folga registrada no ADR valia para o dia bom. No dia ruim, a própria reação dos aplicativos derruba a porta, e com ela os serviços que não estavam lentos.

O conserto fica na decisão e na integração: tentar de novo só uma vez, com espera crescente e sorteada, e um limite por aplicativo na porta. O número do ADR passa a ser: "180 no pico, 360 com uma repetição, e acima de 300 a porta recusa os pedidos que podem esperar".

No desenho, escreva ao lado de cada seta que chega à porta o número máximo de tentativas. É um detalhe que ninguém desenha, e a banca não tem como perguntar o que não vê.

**Blocos:** decidir, desenhar, integrar. **Onde refazer:** [aula:gateway], [aula:c4din], [aula:sincassinc].
:::

::: exercicio 9. Intermediário: os últimos 4%
Uma cooperativa agrícola migrou três de cinco jornadas. As duas que faltam são usadas por 4% das pessoas. Manter o antigo custa 18 mil por mês. Migrar as duas custa 70 mil e quatro meses. A alternativa é atender esses 4% à mão, por 5 mil por mês, começando daqui a um mês. O que o dinheiro diz, e o que ele não diz?
:::
::: solucao
Migrar: $70 + 4 \times 18 = 142$ mil, e depois nada. Atender à mão: um mês de antigo, 18, e depois 5 por mês. Em um ano de atendimento, 78. Os dois caminhos empatam quando $18 + 5m = 142$, ou $m \approx 25$ meses. Se as jornadas vão existir por menos de dois anos, o dinheiro prefere a mão.

O que ele não diz: quem são os 4%. Se forem pessoas sem internet, o atendimento à mão talvez seja **melhor** que a tela. Se forem as produtoras com contratos maiores, uma fila manual pode custar o contrato. E falta saber o que as três jornadas prontas ainda buscam no antigo; se alguma consulta passa por ele, desligar não é uma opção.

A resposta fraca é "completar por coerência". Coerência não paga 142 mil.

**Blocos:** estilos, integrar, modernizar. **Onde refazer:** [aula:setecaminhos], [aula:strangler], [aula:medirmig].
:::

::: exercicio 10. Intermediário: cinco vagas que não existem
Um estacionamento mostra na entrada quantas vagas estão livres. Cada saída e cada entrada geram um evento. O painel se atualiza a cada 40 segundos. No pico, entram 12 carros por minuto, e quase ninguém sai. O painel mostra "5 livres". Qual a chance de o motorista encontrar vaga? O que o painel deveria mostrar?
:::
::: solucao
Em 40 segundos entram, em média, $12 \times 40/60 = 8$ carros. No fim do intervalo, as cinco vagas já acabaram, com três carros a mais. No começo do intervalo, elas existem. Se os oito chegam espaçados por igual e ninguém sai, cinco acham vaga: a chance é de $5/8$, perto de 62%. Na média do ciclo, a informação já nasceu vencida para quem chega depois dos primeiros 25 segundos.

Acelerar o painel é a resposta cara. Duas mais baratas: mostrar "lotado" quando restarem menos que oito vagas e o fluxo for de entrada, o que manda embora alguns carros que caberiam; ou mostrar faixas, "muitas", "poucas", "lotado", que é o que o dado de fato sabe.

Falta o bloco que ninguém lembra. A cancela lê a placa e grava a hora. Esse registro serve à cobrança. Se alguém consegue consultar quem entrou e quando, o painel de vagas virou um sistema de localização de pessoas.

**Blocos:** estilos, integrar, segurança e tempo real. **Onde refazer:** [aula:eventos], [aula:saldoreal], [aula:protecao].
:::

::: exercicio 11. Avançado: quantos casos limpos sustentam 0,5%?
A escola quer dizer à direção, com 95% de confiança, que o erro do sistema novo é menor que 0,5%. (a) Quantas matrículas seguidas sem nenhum erro são necessárias, se elas são independentes? (b) A primeira onda tem 100. O que se pode dizer depois dela? (c) A escola tem mil matrículas por semestre. Que decisão isso muda? (d) Que matrículas você poria nas primeiras cem?
:::
::: solucao
(a) Se o erro fosse exatamente 0,5%, a chance de $n$ casos limpos seria $0{,}995^n$. Quer-se que ela seja no máximo 5%: $n \ge \ln 0{,}05 / \ln 0{,}995 \approx 598$. Perto de 600.

(b) Com 100 limpos, 95% de confiança só exclui erros acima de $1 - 0{,}05^{1/100} \approx 3\%$. A frase honesta é "menos de 3%".

(c) Provar o limite com casos limpos gastaria mais da metade do semestre. Então o limite de 0,5% não pode ser a única porta entre ondas pequenas. Troque a pergunta das primeiras: "todo tipo de matrícula chegou ao fim, e a conferência bateu campo a campo?". Guarde a taxa para a onda grande, e mantenha a volta aberta até lá.

(d) Uma de cada tipo raro: irmãos, bolsa, transferência no meio do período, duas matrículas da mesma pessoa, alguém que usa leitor de tela, alguém com nome longo e com acento. E combine quem pode ver os dados delas durante a conferência.

**Blocos:** decidir, modernizar, proteger. **Onde refazer:** [aula:primeirajornada], [aula:coorte], [aula:gateonda].
:::

::: exercicio 12. Avançado: três folhas que se dão bem duas a duas
Uma rede de clínicas vai desligar o prontuário antigo. *Datas:* a direção aceita de 10 de março a 30 de abril; a equipe, de 1º de abril a 31 de maio; o jurídico, de 15 de abril a 15 de junho. *Forma de arquivo:* a direção aceita A ou B; a equipe sabe fazer B ou C; o jurídico aprova C ou A. (a) Existe data comum? (b) Existe forma comum? (c) Desenhe como apareceria o erro se cada dupla se reunisse em separado. (d) Mostre que, se cada folha aceitar pelo menos duas das três formas e ao menos **uma** folha aceitar as três, a forma comum existe.
:::
::: solucao
(a) Sim. O começo mais tardio é 15 de abril, e o fim mais cedo, 30 de abril. As três aceitam qualquer dia entre os dois.

(b) Não. Direção e equipe ficariam com B, que o jurídico não aprova. Equipe e jurídico, com C, que a direção recusa. Jurídico e direção, com A, que a equipe não sabe fazer.

(c) Um triângulo com uma pessoa em cada ponta e a letra combinada em cada lado: B, C, A. As três reuniões terminam em acordo, e a ata de cada uma está certa.

(d) Retire a folha que aceita tudo; ela não atrapalha. Sobram duas folhas, cada uma com pelo menos duas das três formas. Se não tivessem nenhuma em comum, seriam pelo menos quatro formas, e só há três. Logo há uma comum, e a folha que aceita tudo a aceita. O argumento sugere a saída do item (b): faça **uma** das três folhas aceitar a forma que lhe falta. Pergunte a cada uma quanto isso custaria e pague a mais barata.

Falta quem abre o arquivo daqui a oito anos. Um prontuário guardado em formato que ninguém lê está protegido e perdido.

**Blocos:** desenhar, modernizar, proteger. **Onde refazer:** [aula:visoesconjunto], [aula:setecaminhos], [aula:cia].
:::

::: exercicio 13. Avançado: monte a sua própria revisão
(a) Com quatro blocos e perguntas de três, mostre que duas perguntas não cobrem todos os pares e que três cobrem. (b) Com cinco blocos, mostre que são necessárias pelo menos quatro e ache quatro que servem. (c) Se cada pergunta atravessasse só dois blocos, quantas seriam necessárias para seis? (d) Por que não fazer perguntas de seis blocos?
:::
::: solucao
(a) Duas perguntas de três blocos, entre quatro, deixam de fora um bloco cada uma. Se deixam o mesmo, ele não aparece. Se deixam blocos diferentes, digamos 4 na primeira e 3 na segunda, o par 34 nunca aparece junto. Três servem: 123, 124 e 134 cobrem 12, 13, 23, 14, 24 e 34.

(b) Cada bloco tem quatro companheiros e ganha dois por pergunta: precisa de duas perguntas pelo menos. São $5 \times 2 = 10$ presenças, e $10/3$ passa de 3. Logo, quatro. Servem 123, 145, 245 e 345: confira os dez pares.

(c) Quinze, uma por par. A pergunta de três blocos vale por três de dois.

(d) Uma só cobriria os quinze pares no papel. Na prática, uma pergunta de seis blocos é um projeto. Quem erra não sabe em que junção errou. Três é o ponto em que ainda dá para dizer "o problema estava entre estes dois".

**Onde refazer:** o teorema da parte "Linha a linha".
:::

## Uma questão de qualificação: a fila das creches
::: exercicio 14. O que a secretária deve assinar?
A prefeitura de Serra Clara, fictícia, vai trocar o sistema de vagas em creche. São 6.200 crianças em uma **fila única** e 48 creches. A posição na fila depende de renda, distância e irmãos. A proposta chega com quatro folhas e um anexo.

1. *Decisão:* "Migração em ondas, por creche, começando com 10. Recusada a virada única, por risco."
2. *Desenho:* o aplicativo da família chama a fila, e a fila chama cada creche. Não há telefone nem balcão. A legenda diz "tempo real".
3. *Migração:* cada creche passa a usar o sistema novo na sua onda; as outras continuam no antigo. Limite: "99% sem erro". Volta: "a qualquer momento".
4. *Segurança:* a direção de cada creche vê a lista completa, "para transparência".
5. *Anexo:* piloto em duas creches do centro, 310 inscrições, nenhum erro. A posição na fila é recalculada de madrugada. Pesquisa de 2024: 18% das famílias não têm celular próprio.

(a) Liste os fios partidos. (b) Diga o que o piloto prova. (c) Aponte o fato que derruba o plano e proponha outro em até oito linhas. (d) O que ainda precisa ser perguntado?
:::
::: solucao
**(a) Fios partidos.** *Quem manda na posição:* a decisão divide por creche, e a fila é única. Durante as ondas haveria duas filas. *Hora do dado:* "tempo real" no desenho, madrugada no anexo. *Quem usa:* 18% das famílias não aparecem no contexto. *Volta:* "a qualquer momento" deixa de ser verdade na primeira vaga aceita só no novo. *Acesso:* renda e endereço de 6.200 famílias para 48 direções, sem motivo na decisão.

**(b) O piloto.** Com 310 casos limpos, 95% de confiança exclui erros acima de cerca de 1%, se as inscrições forem parecidas com as demais. Em 6.200, 1% são 62 crianças. "99% sem erro", o limite escolhido, aceita justamente isso. E o piloto foi no centro, onde celular e internet são mais comuns. Ele não diz nada sobre quem usa o balcão.

**(c) O fato que derruba.** A fila não se divide. Se dez creches chamam pela lista nova e trinta e oito pela antiga, uma criança pode ser chamada duas vezes, e outra, ultrapassada. Cortar por creche é seguro para um sistema de merenda, e injusto para uma fila.

Um plano possível: "O sistema antigo continua chamando. O novo calcula a mesma fila toda noite, sem chamar ninguém, e as diferenças de posição são explicadas uma a uma por quatro semanas. A passagem é de uma vez, em uma data sem chamada marcada, com a fila congelada por um dia e publicada antes e depois. A volta vale até a primeira chamada feita pelo novo; depois dela, corrige-se para a frente. O balcão grava no mesmo sistema, com a mesma ordem. A tela mostra 'posição calculada hoje às 4h'. Cada creche vê as crianças que pode chamar, e não a lista inteira. Toda mudança de posição guarda quem a fez e por quê."

A decisão original recusou a virada única "por risco". A proposta tem uma virada, e ela é mais segura que as ondas, porque a sombra vem antes e a fila fica com um dono. **As ondas eram a resposta certa para outra pergunta.**

**(d) Perguntas.** O critério de desempate está escrito na lei ou na cabeça de alguém? O antigo calcula certo? Quem ligou para reclamar de posição no ano passado, e tinha razão? O que acontece com a família que perde o aviso? Alguém do balcão leu a proposta?

**Critérios de correção.** (1) Viu que a fila única não pode ser dividida por creche: 3 pontos. (2) Limitou o que o piloto prova, com número ou com a diferença do público: 2. (3) Notou que quem não tem celular sumiu do desenho: 1. (4) Pôs fim à volta "a qualquer momento": 1. (5) Reduziu o acesso à lista e explicou por quê: 1. (6) Propôs comparação antes da passagem, com alguém que explique as diferenças: 1. (7) Levou a quem decide uma frase que ela entende: 1. Quem manteve as ondas por creche e resolveu a fila de outro modo, por exemplo por faixa de idade com vagas separadas, pode ganhar a nota inteira se mostrar que as faixas não disputam as mesmas vagas.
:::

## Uma grade consertada
Compare com o começo. São os cinco fios da escola depois da banca.

::: exemplo A grade da Pauta Viva
| Fio | Decisão | Desenho | Migração | Segurança |
|---|---|---|---|---|
| Cópia para o antigo | até 30 de junho, preço de dois sistemas | tracejada, "copia matrícula" | contagem às 8h, Lúcia | conta própria, só grava |
| Dono do dado | o novo, desde a onda 1 | uma seta de gravação | o antigo só recebe | ninguém mais grava |
| Aviso à família | anunciar e seguir | seta de evento, "matrícula feita" | os avisos do antigo param na mesma onda | envia, e não lê o cadastro |
| Apagar | não apagamos; cancelamos | sem seta | sem efeito | permissão retirada, com data |
| Fim do antigo | 30 de junho, ou nova decisão | a caixa sai do desenho | última conferência em 29 de junho | contas fechadas no dia 30 |
:::

Leia uma coluna de cima para baixo, e você tem uma folha. Leia uma linha, e tem uma promessa. A banca lê linhas.

A quarta linha mudou de conteúdo, e não só de forma. Quando alguém perguntou por que o sistema podia apagar, a escola descobriu que nunca quis apagar. Preencher uma célula vazia às vezes é escrever uma decisão que ninguém tinha tomado.

## Um roteiro de pesquisa para um semestre
**Pergunta.** Traduzir uma frase da decisão para as outras folhas, antes de revisar, faz as pessoas acharem mais contradições entre folhas?

**Quem.** De 60 a 90 pessoas que trabalham com software, sorteadas em três grupos.

**Desenho.** Todas recebem a mesma proposta de quatro folhas, com dez defeitos plantados: cinco dentro de uma folha e cinco entre folhas. Um grupo lê com atenção. Outro usa uma lista de doze perguntas. O terceiro traduz três frases para as outras folhas e depois lê. O tempo total é igual.

**Medida.** Defeitos de cada tipo e alarmes falsos, contados por duas pessoas que não sabem o grupo. Duas semanas depois, uma segunda proposta, sem instrução nenhuma.

**Ameaças.** Os defeitos plantados podem favorecer a tradução, porque quem os escreve conhece a hipótese: peça-os a alguém de fora. Ciolkowski encontrou sinais de que o resultado desse tipo de estudo acompanha quem o faz [@ciolkowski2009]; registre a análise antes de coletar.

**O que mudaria a conclusão.** Se a lista empatar com a tradução nos defeitos entre folhas, esta aula deveria trocar os fios por uma boa lista, que é mais barata de ensinar.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| Lembrar com o texto fechado rende mais que desenhar com ele aberto | medido em dois experimentos com estudantes |
| Traduzir entre representações é difícil para quem começa | observado em muitos estudos de ensino de ciências; a ponte com arquitetura é da aula |
| Ler por perspectiva supera ler sem método | medido, e com sinal de influência de quem pesquisa |
| Ler por perspectiva supera uma lista de perguntas | a análise conjunta diz o contrário |
| Cartões fazem discutir mais riscos e suposições | medido com doze equipes de estudantes; opções e restrições não mudaram |
| Seis perguntas de três blocos cobrem os quinze pares | provado aqui |
| Janelas de datas se resolvem aos pares, e escolhas não | provado aqui |
| Uma onda de 100 casos não prova um limite de 0,5% | conta, com casos independentes |
| A grade de fios acha o que a leitura não acha | aposta desta aula, com um teste proposto |

## O que está em disputa hoje
::: debate Vale a pena manter as folhas iguais entre si?
**Sim.** Uma contradição entre folhas vira duas equipes construindo coisas diferentes. Descobrir na proposta custa uma tarde.

**Não tudo.** Diferenças de palavra incomodam pouco a quem trabalha com isso, e a orientação do grupo de Wohlrab é descrever antes o mínimo, com atenção ao que atravessa equipes [@wohlrab2019, p. 7 e 9 do manuscrito]. O resto é trabalho de manutenção sem leitor.

**A posição desta aula.** Mantenha iguais os fios em que uma pessoa promete algo que outra cumpre. Deixe o resto envelhecer com data.
:::

::: debate Uma assistente de inteligência artificial deveria conferir os fios?
**A favor.** Comparar quatro textos e apontar o que um diz e o outro não é trabalho repetitivo, e a máquina não se cansa na folha três.

**Contra.** O fio mais importante costuma ser o que **nenhuma** folha diz. As famílias sem celular não estavam em lugar nenhum. Uma ferramenta que compara o que foi escrito dá nota alta a quatro silêncios iguais. E quem recebe a lista pronta deixa de fazer a tradução, que é a parte que ensina.

**Onde fica cada uma.** Faça a grade primeiro, de memória. Depois peça a comparação à máquina e procure o que ela achou e você não. Não encontramos, nesta busca, estudo que medisse isso em propostas de arquitetura; a recomendação é desta aula.
:::

## Perguntas em aberto, e como investigar cada uma
::: aberto O que traz uma opção que ninguém pôs na mesa?
Os cartões não aumentaram de modo claro o número de opções [@tang2018, p. 29]. **Pergunta:** trocar uma pessoa da equipe por alguém de outra área aumenta? **Método:** mesmas tarefas, com e sem a troca, sorteadas. **Dado:** opções distintas, contadas por quem não conhece os grupos. **Ameaça:** a pessoa nova também muda o tempo de conversa. **Mudaria a conclusão:** mais opções sem nenhuma melhor.
:::

::: aberto Que defeitos moram entre as folhas, e quantos são?
Os estudos de leitura contaram defeitos dentro de um documento. **Pergunta:** em propostas reais, que parte dos problemas que chegaram à operação era visível comparando duas folhas? **Método:** voltar de vinte incidentes para a proposta original. **Ameaça:** quem lê já sabe o que aconteceu. Misture incidentes com projetos que correram bem, sem dizer qual é qual.
:::

::: aberto Fases com variedade escolhida enxergam mais que fases por percentual?
O caso do auxílio estudantil mostra fases que procuraram gente fora do comum [@gao2025], sem comparação. **Pergunta:** com o mesmo número de casos, a escolha acha mais defeitos do que o sorteio? **Método:** plantar defeitos de tipos diferentes em um sistema de ensaio e simular as duas formas. **Mudaria a conclusão:** defeitos concentrados no caso comum, que o sorteio acharia primeiro.
:::

## Uma folha para a próxima proposta
1. **Que frase da decisão tem um verbo e um preço?**
2. **Onde ela aparece no desenho, no plano e na segurança?**
3. **Qual folha se calou, e quem ia cumprir aquilo?**
4. **Que sinal no mundo avisa que a frase deixou de ser verdade?**
5. **Quem usa o sistema e não aparece em nenhuma folha?**

Se só der tempo de uma, fique com a quinta. As outras quatro acham contradições entre pessoas que estavam na sala.

## O que faria esta aula mudar
- Um experimento em que uma lista de perguntas ache tantos defeitos entre folhas quanto a tradução, em menos tempo.
- Evidência de que quem revisa três blocos de uma vez lembra menos de cada um depois de um mês. Os trios dariam lugar a pares.
- Leitoras e leitores mostrando que os 21 sinais mandam reabrir a página errada.

Quando você conseguir escrever uma grade de cinco fios sem abrir aula nenhuma, está na hora de [aula:projeto15]. Lá, as quatro folhas são suas, e alguém vai lê-las sem você por perto.
