# ideia
## Uma feature é uma resposta com hora marcada
"Bicicletas na estação" parece um número. Para um sistema, falta quase tudo: em que estação, em que instante, visto por quem e quando. A definição abaixo resolve essas perguntas de uma vez, e o resto da aula sai dela.

::: definicao Feature, com seus relógios
Uma **feature** é uma função $f(k, t)$ que devolve um valor para uma chave $k$, como a estação 214, em um instante $t$. Cada valor guardado carrega dois instantes: $o$, quando o fato **ocorreu**, e $c$, quando o valor **chegou** a um lugar em que o modelo pode lê-lo. Uma previsão feita em $t$ só pode usar valores com $o \le t$ **e** $c \le t$.
:::

O segundo "e" é o que separa um conjunto de treino honesto de um que promete demais. Voltaremos a ele com um programa.

Uma **plataforma de features** é o sistema que guarda essas funções, calcula os valores, entrega o de agora a quem prevê e o de antes a quem treina. O mecanismo está em [aula:fstore] e [aula:pit]. Aqui, a pergunta é a de uma banca: *você precisa de uma, com que ritmo, e o que vai dar errado?*

## Quatro promessas, e cada autora insiste em uma
A palavra cobre coisas diferentes conforme quem fala. Ler três definições lado a lado evita uma discussão em que todo mundo está certo.

Laurel Orr e colegas, alguns dos quais construíram a primeira plataforma industrial em 2017, falam de padronizar e gerir features e fluxos de trabalho, com menos esforço das equipes [@orr2021, p. 1]. A promessa é **reuso**. Javier de la Rúa Martínez e colegas, que mantêm uma plataforma aberta, põem no centro a consistência entre as etapas de calcular, treinar e prever [@martinez2024, p. 1-3]. A promessa é **mesma conta nos dois lados**. Eric Breck e colegas, do Google, partem do dado: vigiar o que entra, porque um erro ali anula o ganho de qualquer modelo [@breck2019, p. 1]. A promessa é **conferência**. A quarta, **atualidade**, é a que o cliente pede em voz alta.

| Promessa | O que evita | Quanto custa mantê-la | Quem percebe a falta |
|---|---|---|---|
| Atualidade | decidir com o número velho | processamento e plantão | quem usa a previsão |
| Mesma conta nos dois lados | modelo bom no teste e ruim na rua | uma definição só, em um lugar só | ninguém, por semanas |
| História correta no tempo | treinar com o futuro | dois instantes em cada linha | ninguém, até a estreia |
| Reuso | dez versões de "cliente ativo" | catálogo, dono, contrato | a segunda equipe |

A segunda linha é a que mais custa e a que menos aparece. Xuanhe Zhou e colegas citam o caso de um banco digital em que "saldo da conta" era o saldo do instante para quem fazia o aplicativo e o saldo da véspera para quem treinava o modelo. Contam que, na experiência deles, conferir se os dois lados dizem a mesma coisa pode levar meses, e até um ano [@zhou2025, p. 2]. É relato de quem faz a solução. O exemplo do saldo dispensa a confiança neles: duas equipes, um nome, duas contas, e nenhum programa que reclame.

Uma plataforma pode cumprir uma e falhar nas outras. Em entrevista, quando ouvir "precisamos de uma feature store", pergunte qual das quatro está doendo. As respostas pedem compras diferentes.

O reuso tem um número que circula. Martínez e colegas citam o relato do Facebook: a maioria das features usada por muitos modelos, e as cem mais populares em mais de cem modelos cada uma [@martinez2024, p. 1]. É uma empresa com milhares de modelos. O serviço Pedala tem um. O argumento do reuso não se aplica, e dizer isso à banca vale mais do que citar o número.

## O parente mais velho é a visão materializada
Nada disso nasceu com o aprendizado de máquina. Bancos de dados guardam há décadas o resultado de uma consulta para não recalculá-la, e isso se chama **visão materializada**. Quando o dado de origem muda, a cópia fica velha, e alguém precisa decidir quando refazê-la. Martin Kleppmann explica a troca em termos que servem aqui sem mudança: a leitura fica mais rápida, e cada escrita fica mais cara [@kleppmann2017, p. 101].

O que o aprendizado de máquina acrescentou foi a exigência de **viajar no tempo**. Um relatório quer o valor de agora. Um treino quer o valor que se via às 8h20 de uma terça-feira de março. É essa exigência, e não o volume, que torna a plataforma diferente de um cache.

::: debate Uma categoria nova ou um banco de dados com outro nome?
**A favor de uma categoria nova.** Bancos de uso geral não fazem bem a junção que respeita o tempo, e a consulta escrita à mão tende a sair complexa e com erro [@martinez2024, p. 5]. Há medições de sistemas especializados com ganhos grandes em janelas longas [@zhou2025, p. 1].

**Contra.** Os dois textos são de quem vende ou mantém plataformas. Para poucas features e um modelo, uma tabela com duas colunas de hora e uma consulta bem testada cumprem as quatro promessas.

**O que decide.** O número de *leitores independentes*. Com um modelo, a definição mora no código dele. Com cinco modelos de três equipes, ela precisa morar em algum lugar com dono. O volume quase nunca é o motivo. Esta é a leitura da aula, e a seção "Quebre de propósito" traz o contraexemplo.
:::

## O que fica com as aulas vizinhas
- O caso de três sistemas de IA, com a ordem entre eles, está em [aula:sdia]. A busca com geração está em [aula:sdrag].
- O relógio da entrevista está em [aula:metodosd]; as perguntas de abertura, em [aula:abrircaso].
- Escolher entre lote, sob demanda e fluxo para o **modelo** está em [aula:serving]. Aqui a escolha é para a **feature**.
- O registro com dois instantes em um saldo de banco está em [aula:saldoreal]. Um caso com decisão em milésimos de segundo está em [aula:sdantifraude].

# imagine
## O placar acerta no silêncio e engana na torcida
O placar velho não pisca. Esse é o centro da aula: um valor atrasado tem a mesma aparência de um valor certo, e quem lê não tem como desconfiar.

A imagem engana em três pontos. No estádio, o jogo está à vista, e qualquer pessoa corrige o placar com os olhos. O modelo só vê o placar. No futebol, o número muda poucas vezes; em uma estação, a cada minuto. E o placar não influencia o jogo. A previsão de Iolanda influencia: ela manda o caminhão, o caminhão enche a estação, e o próximo número já é resultado da previsão anterior.

Guarde o terceiro ponto. Ele volta como a falha mais difícil de enxergar.

# preveja
## "Mais atual é sempre melhor"
Em dezembro de 2026, Lu Yi e colegas publicaram um teste que separa duas coisas que costumam andar juntas. Eles compararam regras para escolher qual tarefa de atualização roda primeiro quando falta máquina. A regra deles cortou o atraso acumulado em 54,6% em relação à alternativa. O erro da **previsão** ficou praticamente igual: 1,45% acima do ideal com a regra nova e 1,43% com a antiga [@yi2026, p. 1]. A autoria conclui que o ganho de atualidade, sozinho, não informa quanto custa um minuto de atraso na aplicação [@yi2026, p. 5].

É um experimento pequeno, com uma série de vendas de casas e rajadas artificiais, ainda sem revisão por pares conhecida. Serve como contraexemplo, e um contraexemplo derruba um "sempre".

Há uma razão para isso acontecer. Chaokun Chang, Eric Lo e Chunxiao Ye exploram o fato de que muitos modelos toleram entradas aproximadas: calculando features com parte dos dados, aceleraram as previsões entre 5,3 e 16,6 vezes, quase sem perda de acerto [@chang2024, p. 1]. O modelo olha dezenas de valores, e um deles um pouco errado raramente muda a decisão.

**O contrário também acontece.** Sarah Wooders e colegas mostram um caso em que o erro da previsão acompanha de perto o tempo desde a última atualização [@wooders2023, p. 2]. Os três estudos convivem sem briga. A pergunta "quanto a atualidade vale?" não tem resposta geral. Tem a resposta do seu modelo, medida.

## "O modelo novo ganha do histórico"
Sorath Asnani, em uma dissertação do Politecnico di Torino, comparou três modelos com uma alternativa modesta para prever bicicletas em 268 estações, com dados de 2008. A alternativa era a média histórica. O erro médio, em bicicletas [@asnani2018, p. 33-37]:

| Antecedência | Média histórica | Melhor modelo | Floresta aleatória |
|---|---|---|---|
| 10 minutos | 1,19 | 1,23 | 1,90 |
| 30 minutos | 1,86 | 1,89 | 2,51 |
| 60 minutos | 2,59 | 2,50 | 3,13 |

Até meia hora, a média ganhou de todos. Em uma hora, um modelo estatístico ganhou por um décimo de bicicleta e pediu sete horas de treino para cada antecedência, 42 no total [@asnani2018, p. 32-37]. A floresta aleatória, o modelo mais popular dos três, ficou em último, e a autoria suspeita da falta de dados de clima e feriado.

Dois limites: são trinta horas de teste, em 28 e 29 de junho de 2008, um fim de semana, e é uma cidade. Há um terceiro, que só aparece lendo a tabela com calma. A dissertação não explica em detalhe como a média foi calculada. O erro dela cresce com a antecedência, e uma média fixa daquele horário erraria o mesmo a dez ou a sessenta minutos. Então é provável que seja uma média de valores recentes, e não a média do horário que Iolanda usa como plano B. Essa leitura é nossa.

O recado para a banca sobrevive: *traga a comparação com uma conta modesta antes de falar em plataforma*. Só não diga que este estudo aprovou o seu plano B. Meça o seu. Se ele já erra menos que o modelo, o plano B é o plano.

## "O erro de um dia simulado diz o suficiente"
A folha de Iolanda dizia 1,3 bicicleta de erro para quinze minutos. Ela veio de **um** dia. A próxima seção repete a simulação em 24 dias, e o 1,3 aparece como um dos dias de sorte.

Esse erro é comum e tem conserto barato. Quando um número vem de sorteio, peça a faixa antes de pedir mais precisão. Uma média de um dia escolhida para decidir quatro mil por mês merece vinte minutos a mais de máquina.

## "Se o dado chegou, estava disponível"
Pergunte a um grupo quando a leitura das 8h15 ficou disponível. A maioria responde "às 8h15". A leitura ocorreu às 8h15, foi enviada, entrou em uma fila, foi calculada e gravada. Tyler Akidau e colegas organizam o assunto com dois eixos, o tempo em que o evento ocorreu e o tempo em que ele foi processado, e mostram que a distância entre os dois varia sem parar [@akidau2015, p. 3-4]. Todo desenho que tem um eixo só esconde essa distância em algum lugar, e ela reaparece como "o modelo era melhor no teste".

# rodar
## A simulação de novo, com mais de um dia e com a demora do caminho
Iolanda decidiu com um dia. Rode vinte e quatro, e acrescente uma pergunta que ninguém fez no treino: *quanto tempo passa entre a leitura na estação e o valor pronto para o modelo?*

```python rodar
import random

LUGARES, DIA = 40, 1440


def dia(semente):
    """Um dia: a cada minuto, -1, 0 ou +1 bicicleta."""
    r = random.Random(semente)
    n, serie = 20, []
    for _ in range(DIA):
        serie.append(n)
        n = min(LUGARES, max(0, n + r.choice((-1, 0, 1))))
    return serie


def erro(serie, ritmo, atraso=0):
    """Erro médio e pior, com rodada a cada `ritmo` minutos."""
    e = []
    for i in range(ritmo + atraso, DIA):
        lido = i - (i - atraso) % ritmo - atraso
        e.append(abs(serie[i] - serie[lido]))
    return sum(e) / len(e), max(e)


def medir(dias=24):
    series = [dia(s) for s in range(dias)]
    casos = ((60, 0), (15, 0), (5, 0), (15, 5), (10, 5))
    for ritmo, atraso in casos:
        pares = [erro(s, ritmo, atraso) for s in series]
        medias = sorted(m for m, _ in pares)
        print(
            f"ritmo {ritmo:2}, atraso {atraso}:"
            f" média {sum(medias) / dias:.1f}"
            f" (dias de {medias[0]:.1f} a {medias[-1]:.1f}),"
            f" pior {max(p for _, p in pares)}"
        )


medir()
```

Compare a linha de quinze minutos sem atraso com a da folha. A média de vinte e quatro dias é 1,5, e os dias vão de 1,3 a 1,7. O 1,3 de Iolanda estava na ponta boa. O pior minuto foi 12, e não 7. A decisão resiste: 1,5 ainda cabe no limite de 2.

Agora leia a linha com cinco minutos de atraso. Coletar, calcular e gravar leva tempo, e durante esse tempo a estação muda. O erro médio sobe para **2,1 e passa do limite**. O ritmo que a aula escolheu só serve se a tubulação for quase instantânea. Com dez minutos de ritmo e os mesmos cinco de atraso, o erro volta a 1,9.

```svg alt="Gráfico em dente de serra da idade do valor. Sem atraso, a idade vai de 0 a 15 minutos. Com 5 minutos de atraso no caminho, vai de 5 a 20. A linha do atraso fica sempre acima da outra." legenda="A idade cresce um minuto por minuto e cai a cada chegada. O atraso do caminho levanta o desenho inteiro: nem no melhor instante o valor é atual."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">idade do valor, em minutos</text><path d="M48 44V220H390" fill="none" stroke="#a9bdd3" stroke-width="2"/><text x="40" y="187.0" font-size="15" text-anchor="end" fill="#a9b7c6">5</text><path d="M48 182H390" stroke="#2a3a4a" stroke-width="1"/><text x="40" y="111.0" font-size="15" text-anchor="end" fill="#a9b7c6">15</text><path d="M48 106H390" stroke="#2a3a4a" stroke-width="1"/><text x="40" y="73.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><path d="M48 68H390" stroke="#2a3a4a" stroke-width="1"/><path d="M48 220L147 106L147 220L246 106L246 220L345 106L345 220" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M48 182L147 68L147 182L246 68L246 182L345 68L345 182" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="7s" repeatCount="indefinite" path="M48 182L147 68L147 182L246 68L246 182L345 68L345 182"/></circle><rect x="60" y="242" width="14" height="14" fill="#fb8b8b"/><text x="82" y="254" font-size="15" text-anchor="start" fill="#e6edf3">com 5 min de caminho</text><rect x="60" y="266" width="14" height="14" fill="#6aaeff"/><text x="82" y="278" font-size="15" text-anchor="start" fill="#e6edf3">sem atraso no caminho</text></svg>
```

A frase para a banca muda: "o ritmo é de quinze minutos" vira "**a idade do valor no momento do uso fica entre cinco e vinte minutos**". A primeira descreve o relógio de quem atualiza. A segunda descreve o que o modelo vê, e só ela pode ser comparada com o limite de Keiko.

## A conversa que continua depois da escolha
Na primeira passada, Iolanda terminou com a pergunta certa sobre o treino. Uma banca de nível principal segue por mais vinte minutos. Pessoas, empresa e valores continuam inventados.

### O que entra na previsão
**Damião:** "Quais features, além das bicicletas de agora?"

**Iolanda:** "Começo pela decisão. Keiko manda um caminhão que leva quarenta minutos para chegar. Então não me interessa quantas bicicletas há agora. Interessa quantas haverá daqui a quarenta minutos, e se alguém vai ficar sem."

**Damião:** "E isso muda as features?"

**Iolanda:** "Muda. O número de agora ajuda, e a hora do dia, o dia da semana e a chuva ajudam tanto quanto. Essas três não atrasam: a hora eu sei, e a previsão de chuva sai de hora em hora. **Só uma feature da lista precisa de pressa.**"

**Damião:** "Você tinha falado em 3 milhões de pessoas com sessenta features cada uma."

**Iolanda:** "Tinha, porque estava na folha. Agora pergunto: a previsão é por estação. Para que eu quero o histórico de cada pessoa? São 900 estações com umas vinte features. Dezoito mil números. Isso cabe em uma planilha."

*Damião ri, e ela não.* **Iolanda:** "É sério. A conta de 1,44 GB estava certa e respondia a uma pergunta que ninguém fez. E guardar o trajeto de 3 milhões de pessoas para prever estação é um risco que eu não quero assumir de graça."

*O que ficou na mesa:* o horizonte da decisão, que trocou a pergunta; uma feature urgente em vinte; e um volume que sumiu quando a chave certa apareceu.

### Onde mora cada valor
**Damião:** "Desenhe."

**Iolanda:** "Quatro caixas. As estações mandam leituras. Um **histórico** guarda todas, com as duas horas, e nunca apaga: correção entra como linha nova. Um **cálculo** roda a cada dez minutos e produz as vinte features. Uma **tabela atual**, com uma linha por estação, é o que o modelo lê. O treino lê o histórico, com a mesma definição do cálculo."

**Damião:** "Por que não treinar com a tabela atual?"

**Iolanda:** "Porque ela esqueceu. Só sabe o valor de agora."

**Damião:** "E a mesma definição, como você garante?"

**Iolanda:** "Um arquivo só, chamado pelos dois lados. E uma prova: toda previsão grava as features que usou. Uma vez por dia, eu recalculo uma amostra a partir do histórico e comparo com o que foi usado. Se divergir em mais de uma em mil, alguém olha."

É a regra do guia do Google citada na primeira passada, com uma vantagem prática relatada no mesmo texto: equipes que mediram a diferença às vezes se surpreenderam [@googlerules, regra 29].

### A correção que chega tarde
**Damião:** "O sensor da estação 214 travou às 8h15 e disse 9. Às 9h10 alguém corrigiu para 5. Com qual você treina?"

**Iolanda:** "Com 9."

**Damião:** "Mas 9 está errado."

**Iolanda:** "Está. Só que às 8h20 o modelo via 9, e às 8h20 de amanhã ele também vai ver o que o sensor disser. Se eu treinar com 5, ensino o modelo a confiar em sensores que não travam. O 5 serve para outra coisa: é a **resposta certa**, o que eu quero que ele acerte. Na entrada, o valor visto. No gabarito, o valor corrigido."

*O que ficou na mesa:* a mesma correção tem dois usos opostos, e trocar um pelo outro é o erro mais comum desta aula. A seção "Linha a linha" mostra a consulta.

### Quando uma parte para
**Damião:** "O cálculo parou. O que aparece?"

**Iolanda:** "Cada valor leva a sua idade. Até trinta minutos, uso normal. Acima disso, a média do horário, com a marca na tela. Se a chuva faltar, sigo sem ela, porque medi que faz pouca diferença. Se faltar o número de bicicletas em mais de um quinto das estações, a tela avisa Keiko de que a previsão está cega naquele bairro."

**Damião:** "E na volta? Tudo de uma vez?"

**Iolanda:** "Primeiro as estações em que a falta dói mais. Não sei ainda a melhor ordem."

A dúvida de Iolanda virou pesquisa. Lu Yi e colegas simularam a volta de features depois de uma pane e viram que a ordem de conserto muda a perda acumulada até o fim, às vezes bastante. Viram também que acender uma feature assim que ela fica pronta, com as outras ainda no valor de reserva, pode **piorar** a previsão por um tempo [@yi2026b, p. 1]. O modelo aprendeu a usá-las juntas. É uma simulação, em um manuscrito que ainda não passou, até onde sabemos, por revisão de pares.

### A pergunta que derruba o caso
**Damião:** "Última. A estação do hospital ficou vazia das 7h às 9h, todos os dias, por três meses. Quantas bicicletas o seu modelo diz que ela precisa?"

Iolanda abre a boca e fecha. **Iolanda:** "Poucas. Porque eu conto retiradas, e de estação vazia ninguém retira. O meu dado diz que não há procura."

**Damião:** "E o que o caminhão faz?"

**Iolanda:** "Vai para outro lugar. E amanhã ela fica vazia de novo. Eu desenhei uma máquina que **prova que está certa** deixando gente sem bicicleta."

*O que ficou na mesa:* a falha mais séria do caso não tem nada a ver com atraso. Nenhum ritmo de atualização conserta um dado que não registra quem desistiu. A seção "Quebre de propósito" mostra o que fazer.

## A pergunta que não tem diagrama
Damião fecha o caderno. "Agora eu sou Celina, diretora de operações. Quero ver outra coisa." A cena seguinte costuma decidir vagas de principal e de direção, e quase ninguém treina para ela. Continua tudo inventado.

**Damião (Celina):** "Tenho duas áreas brigando. A operação diz que uma estação está *em falta* quando tem zero bicicletas. O time do aplicativo, do Tadeu, diz que é quando tem menos de três. No painel de um, faltam bicicletas em 4% das estações. No do outro, em 13%. Os dois me mostraram o gráfico na mesma reunião. Você vai fazer uma definição só, não vai? É para isso que serve a plataforma."

**Iolanda:** "Antes de responder, preciso saber o que cada um perde se a definição do outro ganhar."

**Damião (Celina):** "Keiko tem uma meta: menos de 5%. Com a conta do Tadeu, ela estoura a meta sem ter feito nada diferente. E o Tadeu mostra 'poucas bicicletas' no aplicativo. Se a regra for zero, a pessoa caminha até a estação e encontra duas quebradas."

**Iolanda:** "Então nenhum dos dois está errado, nem está sendo difícil. São duas perguntas com o mesmo nome. Keiko pergunta se o caminhão falhou. Tadeu pergunta se vale a pena a pessoa ir até lá."

**Damião (Celina):** "Eu quero *um* número."

**Iolanda:** "Posso dar um número por pergunta. Eu guardaria dois valores com nomes diferentes: `estacao_vazia` e `estacao_com_poucas`. Cada um com dono: Keiko e Tadeu. O modelo do caminhão usa a contagem, que serve aos dois. O que não faço é escolher a definição sozinha e chamar de decisão técnica. Isso mudaria a meta da Keiko por dentro de um arquivo."

**Damião (Celina):** "E se eu mandar escolher?"

**Iolanda:** "Aí a decisão é sua, e eu ajudo com a recomendação. Eu diria: para a meta, fica *vazia*, porque foi com ela que os 5% foram combinados. Se você quiser a mais exigente, mude a definição e a meta **no mesmo dia**, com a Keiko na sala. E eu escreveria no registro quem fica pior com a escolha."

**Damião (Celina):** "O Tadeu vai dizer que você protegeu a Keiko."

**Iolanda:** "Pode dizer. Por isso eu falaria com os dois antes, separados, com a mesma folha. E perguntaria a ele o que faltou no meu resumo do problema dele. Se ele souber da escolha pelo painel, eu errei, mesmo que a escolha esteja certa."

*O que ficou na mesa:* o interesse de cada lado dito com respeito; a fronteira entre o que é dela e o que é da diretora; e um preço, dois valores para manter em vez de um.

### O segundo golpe, uma cadeira acima
**Damião:** "Mudo a cadeira. A diretora é você. Três times usariam a plataforma. Ela custa 9 mil por mês de base, mais 1,5 mil por time. Cada time, sozinho, gasta 4 mil para fazer o seu. Todos querem usar, ninguém quer pagar. O que você faz?"

**Iolanda** escreve. "Três sozinhos: 12 mil. Os três na plataforma: 13,5. **Ainda não compensa.** Com quatro times, 16 contra 15. Então eu não peço dinheiro a ninguém agora."

**Damião:** "O chefe de tecnologia já anunciou a plataforma."

**Iolanda:** "Então preciso falar com ele hoje, antes de mostrar a conta a outra pessoa. Levo uma saída que ele possa defender: começamos pela parte que serve com três times, a definição escrita e o histórico com dois instantes, e marcamos o que faria a gente construir o resto. Se eu mostrar a conta na reunião de todos, ganho a discussão e perco a pessoa de quem o projeto depende."

**Damião:** "Isso não é esconder?"

**Iolanda:** "Seria, se a conta não chegasse à reunião. Ela chega. A ordem é o que muda: primeiro a pessoa que se expôs, depois a sala, no mesmo dia e com o mesmo número. Se ele pedir para eu tirar o número da folha, eu digo não."

Uma pessoa principal é avaliada aqui por *enxergar os dois interesses e não decidir o que não é seu*. Uma diretora é avaliada por *decidir, financiar e responder por quem perdeu*. A mesma cena, duas réguas. O que cada nível precisa mostrar está em [aula:senioridade]; perguntas de liderança e cultura, em [aula:lideranca].

## O que Damião escreveu
- **Entende o problema.** "Trocou a pergunta de *agora* para *daqui a quarenta minutos*."
- **Julgamento.** "Jogou fora 3 milhões de linhas da própria conta. Defendeu uma tabela de 900."
- **Tempo.** "Separou entrada de gabarito na correção tardia. É raro."
- **Falha.** "Não viu sozinha a procura escondida. Quando perguntei, chegou ao ciclo inteiro em duas frases."
- **Pessoas.** "Perguntou o que cada um perdia antes de propor. Devolveu à diretora a decisão que era da diretora. Recusou o que eu pedi, com educação e com motivo."
- **Dúvida.** "Falou em ouvir Keiko e Tadeu. Não falou de quem recebe o caminhão às cinco da manhã nem de quem mora perto do hospital."

# linhas
## O erro cresce com a raiz da idade
A folha de Iolanda tem três pontos: um dia, quinze minutos, fluxo. Entre eles há uma curva, e saber a forma dela permite responder a qualquer "e se for dez?" sem rodar nada.

::: teorema Erro de um valor velho em um passeio sorteado
Se a cada minuto o número muda por um passo independente de média zero e variância $\sigma^2$, e o valor lido tem $a$ minutos, então o erro médio, para $a$ grande e longe das bordas, é
$$ E\,\lvert X_t - X_{t-a} \rvert \approx \sigma \sqrt{\frac{2a}{\pi}} $$
:::
::: demonstracao
A diferença $X_t - X_{t-a}$ é a soma de $a$ passos independentes. Tem média zero e variância $a\sigma^2$. Pelo teorema central do limite, ela se aproxima de uma normal com esse desvio, $\sigma\sqrt{a}$. O valor absoluto médio de uma normal de média zero e desvio $s$ é $s\sqrt{2/\pi}$. Trocar $s$ por $\sigma\sqrt{a}$ dá o resultado. $\blacksquare$
:::

No sorteio da aula, os passos são $-1$, $0$ e $1$ com chances iguais, então $\sigma^2 = 2/3$, e o erro é perto de $0{,}65\sqrt{a}$.

A raiz tem uma consequência que contraria a intuição: **para cortar o erro pela metade, a idade precisa cair a um quarto**. As primeiras melhorias de ritmo rendem muito, e as últimas, quase nada. É por isso que o lote diário é tão ruim, e o fluxo, tão pouco melhor que quinze minutos.

A borda também conta. A estação vai de 0 a 40, e o número bate nas pontas. Por isso o lote diário erra perto de doze na folha, e não os dezesseis que a raiz daria. E o passeio sorteado não tem manhã nem tarde. Se a estação esvazia três bicicletas a cada dez minutos na hora do pico, a parte previsível do erro cresce **em linha reta** com a idade. Meça os dois regimes em separado: a média do dia esconde o pico, que é a hora em que Keiko decide.

## O caminho também envelhece o valor
Se as rodadas acontecem a cada $\Delta$ minutos e o caminho leva $d$, a idade no uso percorre todos os valores entre $d$ e $d + \Delta$. A média do erro sai de uma integral:

$$ \bar{E}(d, \Delta) = \frac{1}{\Delta} \int_d^{d+\Delta} \kappa \sqrt{a}\; da = \frac{2\kappa}{3}\cdot\frac{(d+\Delta)^{3/2} - d^{3/2}}{\Delta}, \qquad \kappa = \sigma\sqrt{2/\pi} $$

Com $d = 0$ e $\Delta = 15$, dá 1,7. Com $d = 5$, 2,3. A simulação mostrou 1,5 e 2,1, um pouco menos, porque conta minutos inteiros e o minuto da chegada tem idade zero. A diferença entre os dois casos é a mesma.

O estudo da idade de um dado virou um ramo da teoria de comunicações. Roy Yates e colegas reúnem os resultados e abrem com um aviso que cabe na nossa sala: atualizar em tempo não é a mesma coisa que usar a rede ao máximo, nem que entregar com o menor atraso [@yates2021, p. 1]. Quem manda atualizações depressa demais cria fila, e a fila envelhece tudo o que está nela. Yin Sun e colegas mostram um caso em que **esperar um pouco antes de mandar** deixa o destino mais atual do que mandar sem parar [@sun2017, p. 1-2]. Se o seu fluxo está congestionado, aumentar o ritmo piora a idade.

## O horizonte da decisão pesa mais que o atraso
Iolanda disse que o caminhão leva quarenta minutos. Ponha isso na conta. Usar o último número para adivinhar o que haverá daqui a $h$ minutos, com um valor de idade $a$, erra como um valor de idade $h + a$.

| Desenho | Erro sobre *agora* | Erro sobre *daqui a 40 minutos* |
|---|---|---|
| Ritmo de 15, caminho de 5 | 2,3 | 4,7 |
| Ritmo de 10, caminho de 5 | 2,0 | 4,6 |
| Fluxo, caminho de 1 | 0,7 | 4,2 |

Os valores saem das fórmulas acima. A coluna da esquerda sugere que o fluxo é três vezes melhor. A da direita diz que ele melhora a decisão em pouco mais de um décimo. **Quase todo o erro vem do futuro, e nenhuma plataforma atualiza o futuro.**

Isso cria um problema com o limite de Keiko. Ela aceita errar duas bicicletas, e a folha comparou esse limite com o erro sobre *agora*. O que ela sente é o erro sobre *a chegada do caminhão*. Medido assim, nenhum dos três ritmos cabe. Ou o limite é outro, ou a previsão precisa de mais do que o último número: hora, chuva, dia da semana. É aí que um modelo ganha o salário. Perguntar "o limite de duas vale para quando?" deveria ter vindo antes de qualquer curva.

## O ritmo certo não costuma ser um número redondo
Suponha que o custo por mês tenha uma parte fixa e uma parte por rodada. Os números da folha combinam com 870 fixos mais 47 mil divididos pelo ritmo em minutos: quinze minutos dão 4 mil, e um dia, 900.

```svg alt="Duas curvas contra o ritmo em minutos. O erro sobe devagar conforme o ritmo aumenta e cruza o limite de 2 perto de 22 minutos. O custo cai depressa. Um ponto marca o fluxo, a 15 mil, no lugar em que o lote de três minutos e pouco custa o mesmo." legenda="Sem atraso no caminho. À esquerda de três minutos e pouco, o lote apressado custa mais que o fluxo. À direita, cada minuto a mais economiza cada vez menos."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M46 34V206H390" fill="none" stroke="#a9bdd3" stroke-width="2"/><path d="M57 206L67 186L78 173L88 164L99 156L110 150L120 143L131 138L141 133L152 128L163 123L173 119L184 115L194 111L205 107L216 104L226 100L237 97L247 94L258 90L269 87L279 84L290 81L300 79L311 76L322 73L332 70L343 68L353 65L364 62L375 60" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M83 56L88 73L94 87L99 98L104 107L110 115L115 121L120 126L126 131L131 135L136 139L141 142L147 145L152 148L157 150L163 152L168 154L173 156L178 157L184 159L189 160L194 162L200 163L205 164L210 165L216 166L221 167L226 168L232 169L237 169L242 170L247 171L253 172L258 172L263 173L269 173L274 174L279 174L284 175L290 175L295 176L300 176L306 177L311 177L316 178L322 178L327 178L332 179L338 179L343 179L348 180L353 180L359 180L364 180L369 181L375 181" fill="none" stroke="#facc15" stroke-width="3"/><path d="M46 82H390" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="141.39999999999998" y="75" font-size="15" text-anchor="start" fill="#34d399">limite de 2</text><text x="99.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="152.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="205.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="258.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="364.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="218" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">ritmo, em minutos</text><text x="388" y="40.46924624702919" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">erro médio</text><text x="388" y="168.8" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">custo por mês</text><text x="93.298" y="50.5" font-size="15" text-anchor="start" fill="#e6edf3">fluxo: 15 mil</text><circle cx="81" cy="48" r="6" fill="#e6edf3"/></svg>
```

Três leituras saem do desenho.

**Quinze era uma escolha confortável.** Sem atraso no caminho, vinte minutos ainda caberiam no limite, por 3,2 mil. Com cinco minutos de atraso, o ritmo de dez é que cabe, por 5,6 mil. Investir em encurtar o caminho pode sair mais barato do que acelerar as rodadas.

**O lote apressado perde do fluxo.** O custo das rodadas passa de 15 mil quando o ritmo cai abaixo de 3,3 minutos. A partir dali, quem precisa de pressa deve mudar de máquina, e não de agenda.

**Existe um ótimo, se alguém disser quanto custa uma bicicleta de erro.**

::: teorema Ritmo ótimo
Se cada rodada custa o equivalente a $b/\Delta$ por mês, e cada unidade de erro médio custa $L$ por mês, com erro $\tfrac{2}{3}\kappa\sqrt{\Delta}$, o custo total é mínimo em
$$ \Delta^* = \left(\frac{3b}{L\,\kappa}\right)^{2/3} $$
:::
::: demonstracao
O total é $T(\Delta) = b/\Delta + \tfrac{2}{3} L \kappa \Delta^{1/2}$. A derivada, $-b/\Delta^2 + \tfrac{1}{3} L\kappa \Delta^{-1/2}$, é negativa para $\Delta$ pequeno, positiva para $\Delta$ grande, e se anula uma vez só, quando $\Delta^{3/2} = 3b/(L\kappa)$. $\blacksquare$
:::

A fórmula fica mais útil ao contrário. Escolher quinze minutos equivale a dizer que uma bicicleta de erro médio custa cerca de 3,7 mil por mês. Keiko concorda com esse valor? Se ela disser mil, o ritmo certo é 36 minutos. Se disser dez mil, é menos de oito. **A pergunta "que ritmo?" é a pergunta "quanto dói errar?" com outra roupa.**

## Nem toda estação merece o mesmo ritmo
As 900 estações recebem tratamento igual em quase todo desenho. Suponha que haja um orçamento de $B$ atualizações por minuto, e que cada estação $i$ tenha um peso $w_i$, quanto dói errar nela, e uma agitação $\sigma_i$.

::: teorema Divisão de um orçamento de atualizações
Entre todas as frequências $r_i > 0$ com $\sum r_i = B$, a soma $\sum w_i \sigma_i\, r_i^{-1/2}$ é mínima quando $r_i$ é proporcional a $(w_i \sigma_i)^{2/3}$.
:::
::: demonstracao
O ritmo da estação é $\Delta_i = 1/r_i$, e o erro dela é proporcional a $\sigma_i r_i^{-1/2}$. Cada termo é convexo em $r_i$, e a restrição é linear; então um ponto em que as derivadas se igualam é o mínimo. A derivada de $w_i\sigma_i r_i^{-1/2}$ é $-\tfrac12 w_i\sigma_i r_i^{-3/2}$. Igualar a uma constante dá $r_i^{3/2} \propto w_i\sigma_i$. $\blacksquare$
:::

Uma estação oito vezes mais importante merece **quatro** vezes mais atualizações, e não oito. Um exemplo com números inventados: cem estações centrais com produto 30, oitocentas tranquilas com produto 1, e o mesmo orçamento de quinze minutos para todas. A divisão ótima dá três minutos às centrais e perto de meia hora às outras. O erro ponderado cai um terço, sem gastar nada.

Wooders e colegas fazem isso em um sistema real: usam o erro observado na previsão para decidir que chave atualizar. Em um caso, reduziram o erro em até 32,7%, ou o custo de cálculo em até 1,6 vez [@wooders2023, p. 1]. A teoria de cópias que envelhecem é anterior às features. Junghoo Cho e Hector Garcia-Molina perguntaram, em 2000, de quanto em quanto tempo copiar cada item de um banco, e chegaram a um conselho que parece contradizer o nosso: com pouco orçamento, vale desistir do que muda depressa demais [@cho2000, p. 13-15].

Os dois resultados estão certos, porque medem coisas diferentes. Cho e Garcia-Molina contam uma cópia como atual ou velha, sem meio-termo. O que muda a cada segundo nunca fica atual, e gastar com ele é jogar fora. Aqui, um valor um pouco velho erra um pouco, e refrescá-lo rende. **A medida escolhida decide quem recebe atenção.** É bom que a banca ouça isso de você antes de perguntar.

A divisão ótima levanta uma objeção que a fórmula não vê. Se o peso é a receita, os bairros da ponta ficam com meia hora de atraso para sempre. Quem define $w_i$ está decidindo quem é bem atendido.

Dá para pôr preço na objeção. Exija que nenhuma estação passe de vinte minutos e dê o que sobrar às centrais: elas ficam com cinco minutos em vez de três. O erro ponderado cai 30%, e não 35%. **Proteger a ponta custou cinco pontos.** Uma diretora consegue decidir com esse número. Com a frase "seria injusto", não consegue.

## O que muda devagar pede outra conta
O bairro da estação não passeia; ele troca de vez em quando. Se as mudanças acontecem ao acaso, em média $\lambda$ por dia, e a cópia é refeita a cada $\Delta$ dias, ela está atual, em média, durante uma fração do tempo igual a

$$ \frac{1}{\Delta}\int_0^\Delta e^{-\lambda a}\, da = \frac{1 - e^{-\lambda\Delta}}{\lambda\Delta} $$

porque $e^{-\lambda a}$ é a chance de nada ter mudado em $a$ dias. "Estação em manutenção" muda uma vez por semana. Com lote diário, a cópia está certa em 93% do tempo. Nos outros 7%, o modelo manda bicicletas para uma estação fechada. Esse valor não deveria vir de lote algum: ele muda pouco, e muda por um **ato** de alguém. Quem fecha a estação avisa. Um evento por mudança custa quase nada e está sempre atual.

A regra que sobra: *o que passeia, atualize por relógio; o que troca por um ato, atualize pelo ato*.

## Dois instantes por linha, em uma consulta
A conversa sobre o sensor travado vira código. A tabela guarda quando cada leitura ocorreu e quando chegou. Duas previsões são feitas, às 8h20 e às 8h40.

```sql rodar
create table leituras (
  ocorreu time, chegou time, bicicletas int
);
insert into leituras values
  ('08:00', '08:01', 12),
  ('08:15', '08:16', 9),
  ('08:15', '09:10', 5),
  ('08:30', '08:52', 2);
create table previsoes (feita time);
insert into previsoes values ('08:20'), ('08:40');

select
  p.feita,
  (select l.bicicletas from leituras l
    where l.ocorreu <= p.feita
    order by l.ocorreu desc, l.chegou desc
    limit 1) as um_relogio,
  (select l.bicicletas from leituras l
    where l.ocorreu <= p.feita and l.chegou <= p.feita
    order by l.ocorreu desc, l.chegou desc
    limit 1) as dois_relogios
from previsoes p
order by p.feita;
```

A coluna `um_relogio` olha só quando o fato ocorreu. Às 8h20, ela devolve 5: a correção que só chegaria às 9h10. Às 8h40, devolve 2, que só chegou às 8h52. As duas são **informação do futuro**. A coluna `dois_relogios` devolve 9 nas duas vezes, que é o que o modelo de fato via.

```svg alt="Duas linhas do tempo. Em cima, quando ocorreu: 8h15 e 8h30. Embaixo, quando chegou: o 9 às 8h16, o 2 às 8h52 e o 5 às 9h10. Uma linha vertical marca a previsão das 8h20. Só o 9 chegou antes dela." legenda="Siga a linha roxa até embaixo. O que está à direita dela não existia para o modelo, mesmo que tenha ocorrido antes."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="14" y="62" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">ocorreu</text><text x="14" y="206" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">chegou</text><path d="M30 80H392" stroke="#6aaeff" stroke-width="3"/><path d="M30 160H392" stroke="#34d399" stroke-width="3"/><path d="M66 80L72 160" stroke="#e6edf3" stroke-width="2"/><circle cx="66" cy="80" r="6" fill="#e6edf3"/><circle cx="72" cy="160" r="6" fill="#e6edf3"/><path d="M66 80L358 160" stroke="#fb8b8b" stroke-width="2"/><circle cx="66" cy="80" r="6" fill="#fb8b8b"/><circle cx="358" cy="160" r="6" fill="#fb8b8b"/><path d="M146 80L263 160" stroke="#facc15" stroke-width="2"/><circle cx="146" cy="80" r="6" fill="#facc15"/><circle cx="263" cy="160" r="6" fill="#facc15"/><path d="M93 34V206" stroke="#c084fc" stroke-width="3" stroke-dasharray="7 5"/><text x="97.0" y="28" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">previsão, 8h20</text><text x="60.5" y="182" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">9</text><text x="262.6" y="182" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">2</text><text x="358.0" y="182" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">5</text><text x="150.0" y="68" font-size="15" text-anchor="start" fill="#a9b7c6">8h30</text><text x="358.0" y="140" font-size="15" text-anchor="end" fill="#a9b7c6">9h10</text></svg>
```

O detalhe que surpreende quem usa plataformas prontas: a consulta de um relógio é o **padrão** em pelo menos uma das mais usadas. A documentação do Feast, lida em 30 de dezembro de 2026, diz que a junção histórica restringe só o instante do evento, e que um valor corrigido depois pode ser devolvido. Para exigir os dois instantes, é preciso pedir, com o parâmetro `filter_by_created_timestamp=True` [@feast]. Ninguém escondeu nada: está escrito. Mas a pessoa que lê "correto no tempo" e não passa o parâmetro monta um treino que viu correções que o modelo não verá.

## Treinar com o valor atrasado: quanto se ganha
Damião terminou a primeira passada com essa pergunta, e a resposta foi "com o atrasado". Dá para provar que é o certo, e medir quanto vale.

::: teorema O melhor uso de um valor atrasado
Seja $Y$ o que se quer prever, $X$ o valor atual e $V$ o valor visto, com atraso. Entre todas as funções de $V$, a que minimiza o erro quadrático médio é $m(V) = E[Y \mid V]$. Uma função $f$ aprendida com $X$ e aplicada a $V$ erra a mais exatamente $E\bigl[(f(V) - m(V))^2\bigr]$.
:::
::: demonstracao
Para qualquer função $f$, escreva $Y - f(V) = (Y - m(V)) + (m(V) - f(V))$. Ao elevar ao quadrado e tirar a média, o termo cruzado é $2E[(Y - m(V))(m(V) - f(V))]$. Fixado $V$, o segundo fator é constante, e o primeiro tem média zero, pela definição de $m$. O termo some. Sobra $E[(Y-m(V))^2] + E[(m(V) - f(V))^2]$. A primeira parcela não depende de $f$; a segunda é zero só quando $f = m$. $\blacksquare$
:::

Quanto vale essa segunda parcela? Tome $X$ e $V$ com a mesma variância e correlação $\rho$, e $Y$ proporcional a $X$ mais um ruído. O erro causado pelo atraso é proporcional a $2(1-\rho)$ quando se treina com o valor certo e a $1 - \rho^2$ quando se treina com o atrasado. A razão entre os dois é $(1+\rho)/2$.

| Correlação entre o valor visto e o atual | Erro do atraso que o treino certo remove |
|---|---|
| 0,95 | 2,5% |
| 0,80 | 10% |
| 0,50 | 25% |

O resultado incomoda um pouco. **Para um atraso curto, treinar com o valor atrasado quase não muda o erro.** Então por que a primeira passada mostrou dois avisos virando um? Porque ali a estação estava esvaziando. Havia tendência, e o valor visto errava sempre **para o mesmo lado**. Um erro que tem lado é um desvio, e o treino certo o remove por inteiro. Um erro que balança para os dois lados é ruído, e treino nenhum remove.

A regra prática continua, com o motivo afinado: treine com o valor visto porque ele custa o mesmo e protege do caso com tendência, que é justamente a hora do pico.

## O tamanho, refeito com a chave certa
A conta da primeira passada, 3 milhões de pessoas, 60 features e 8 bytes, dava 1,44 GB. Faltou olhar a **escrita**. Refazer tudo a cada quinze minutos são 3 milhões de linhas em 900 segundos, ou 3.300 por segundo, dia e noite, para pessoas que na maioria não abriram o aplicativo. São 138 GB gravados por dia para manter 1,44 GB.

Duas saídas, em ordem. A primeira é a de Iolanda: a chave é a estação, são 900 linhas, e o assunto acaba. A segunda, quando a pessoa é mesmo a chave, é atualizar só quem teve movimento e calcular na hora o que depende do pedido. Martínez e colegas separam os dois casos com nomes próprios, transformação reutilizável e transformação sob demanda, e avisam contra um terceiro: gravar a feature já normalizada para um modelo obriga a reescrever tudo quando a média muda [@martinez2024, p. 2-3].

## Uma definição única também distribui poder
Keiko e Tadeu discutiam zero ou três bicicletas. Parecia uma conversa sobre nomes. Era sobre quem pode dizer que as coisas vão bem.

Lynne Markus mostrou esse mecanismo em 1980, em dois sistemas de informação. Quando um sistema muda quem enxerga o quê, quem perde a posição resiste, e a resistência fala a língua da técnica. A história está em [aula:tecnicapolitica]. Aqui interessa o que ela prevê para uma plataforma de features: *a equipe que perde a definição vai reclamar do formato, da demora e da documentação*. As queixas podem ser verdadeiras. Atendê-las não encerra o assunto.

Philippe Aghion e Jean Tirole dão a peça que falta. Eles separam a autoridade **formal**, o direito de decidir, da autoridade **real**, o controle de fato. A segunda acompanha a informação: quem sabe mais acaba decidindo, porque o outro lado carimba [@aghion1997, p. 1]. Leia a cena com isso. Celina tem a autoridade formal sobre o que é *falta*. Quem escreve o arquivo da feature tem a real. Se Iolanda escolhesse sozinha, ninguém notaria por meses, e ela teria mudado a meta de uma colega sem mandato. É por isso que a pergunta da diretora volta para a diretora.

### Quanto custa deixar o peso em aberto
Volte aos pesos $w_i$, que decidem quem espera três minutos e quem espera meia hora. Suponha que não haja regra escrita e que o time da plataforma decida caso a caso. O que as outras áreas farão?

Paul Milgrom e John Roberts deram um nome ao que acontece: **custos de influência**. São o tempo gasto tentando mover a decisão, as decisões piores que saem daí e o custo das defesas contra isso [@milgrom1990, p. 58 e 80]. Eles observam que ninguém precisa agir de má-fé. Quem decide depende da informação de quem será afetado, e é natural que cada um conte a parte que o favorece [@milgrom1990, p. 81].

Um modelo pequeno mostra o tamanho que isso pode ter.

::: teorema Disputa por um privilégio
$n$ áreas iguais disputam uma vaga de atualização rápida que vale $V$ para quem a ganhar. Cada área $i$ gasta $x_i$ em reuniões e pedidos, e a chance de ganhar é a parte dela no esforço total, $x_i / \sum_j x_j$. No equilíbrio em que todas gastam o mesmo, cada uma gasta $V(n-1)/n^2$, e o grupo inteiro gasta
$$ V \, \frac{n-1}{n} $$
:::
::: demonstracao
Seja $Y$ o gasto das outras. A área $i$ escolhe $x$ para maximizar $V x/(x+Y) - x$. A derivada, $V Y/(x+Y)^2 - 1$, diminui com $x$; o máximo está onde ela se anula, isto é, em $V Y = (x+Y)^2$. Se todas gastam $x$, então $Y = (n-1)x$ e $V(n-1)x = n^2 x^2$. Sai $x = V(n-1)/n^2$. Somando $n$ áreas, chega-se ao total. $\blacksquare$
:::

Com quatro áreas e uma vaga que vale 12 mil por mês, o grupo queima 9 mil para decidir quem fica com ela. **Três quartos do prêmio viram reunião.** O modelo é grosseiro: supõe que esforço compra chance, que todas são iguais e que o esforço não informa nada. Na vida, um bom pedido traz informação útil. O que ele mostra bem é a direção. Quanto mais áreas e mais aberto o critério, mais do valor some na disputa.

A defesa que Milgrom e Roberts descrevem é limitar de propósito a liberdade de quem decide, mesmo que uma decisão ou outra saia pior [@milgrom1990, p. 81-83]. Para Iolanda, isso é uma página: o peso é o número de pessoas que dependem da estação, medido pela *taxa*, com um piso de vinte minutos para todas; revisão a cada três meses; exceção só por escrito, com prazo para acabar.

### O que faz a regra ser aceita
Uma regra pode ser boa e ser recebida como imposição. Jason Colquitt e colegas juntaram 183 estudos sobre justiça em organizações. Um resultado contraria o conselho mais repetido. *Ter voz* no processo se liga à percepção de que ele foi justo. Porém se liga menos do que um grupo de critérios proposto por Gerald Leventhal, que inclui ser consistente, evitar interesse próprio, usar informação correta e poder ser corrigido [@colquitt2001, p. 426 e 435].

Traduza para a sala. Ouvir Tadeu e seguir em frente é pouco. Convence mais mostrar que a mesma regra valeu para a área da diretora, que o número usado está certo e que há um dia marcado para rever. São correlações, quase todas de questionário, e a regra pode ser justa e errada ao mesmo tempo.

### O reuso é um bem comum, e alguém precisa pagar por ele
A promessa de *reuso* tem um problema de incentivo que cabe em duas linhas. Deixar uma feature pronta para outras equipes custa $r$ a quem a criou: nome claro, descrição, alarme, atender a dúvidas. Cada uma das outras $m$ equipes economiza $s$. Para a empresa, vale a pena quando $m\,s > r$. Para quem paga $r$, o ganho é zero, seja qual for o $m$. Se nada mais mudar, ninguém faz, e a plataforma vira um depósito de features sem dono.

Com $r$ de três dias, $s$ de dois dias e três equipes interessadas, a empresa deixa seis dias na mesa para economizar três. Quem mostra isso à diretoria não está pedindo boa vontade. Está pedindo que o custo acompanhe o benefício.

Elinor Ostrom estudou grupos que cuidaram bem de um recurso comum por muito tempo, e encontrou essa regra entre as que se repetiam: a divisão dos custos é proporcional à dos benefícios. Outra é que as pessoas afetadas participam de mudar as regras [@ostrom2009, p. 422]. Ela estudou água, pesca e pasto. Uma definição não se gasta com o uso, e a comparação para aí. O que se gasta é o *tempo de quem a mantém*, e esse se comporta como a água.

Na prática, três arranjos funcionam em tamanhos diferentes. A equipe que cria recebe o tempo de volta, como meta reconhecida. Quem usa paga uma parte pequena. Ou um time central mantém, com verba própria. O primeiro serve para poucas equipes; o último só compensa a partir do ponto em que a conta da seção "Veja acontecer" vira, quatro times nos números de lá. O desenho dos donos está em [aula:donos], e a cobrança por uso, em [aula:showback].

# quebre
## O dado que concorda com qualquer decisão
Iolanda disse que tinha desenhado uma máquina que prova que está certa. É possível demonstrar isso, e a demonstração é curta.

Um caminhão reparte $S$ bicicletas entre estações, toda noite. Na estação $i$, a procura é $D_i$, e ninguém a vê. O sistema vê as retiradas. Se havia $x_i$ bicicletas, saíram $\min(x_i, D_i)$. Na noite seguinte, o caminhão reparte na proporção do que saiu.

::: teorema Na escassez, a divisão se confirma sozinha
Se $x_i \le D_i$ em todas as estações, com $\sum x_i = S$, a repartição da noite seguinte é igual à de hoje. E isso vale para **qualquer** divisão com essa propriedade.
:::
::: demonstracao
Se $x_i \le D_i$, saem exatamente $x_i$ bicicletas. A soma das retiradas é $S$. A parte que cabe à estação $i$ é $S \cdot x_i / S = x_i$. $\blacksquare$
:::

Leia o que está escrito ali. O dado não diz se a divisão é boa. Ele devolve a divisão que recebeu. Se alguém começou mandando pouco ao hospital, o histórico passa a dizer que o hospital precisa de pouco, para sempre, e com números perfeitos.

```python rodar
PROCURA = {"centro": 10, "hospital": 10}  # pessoas por dia
FROTA = 16  # bicicletas que o caminhão reparte toda noite


def um_dia(estoque):
    """O que o sistema vê: retiradas e parte do dia com bicicleta."""
    visto = {}
    for lugar, tem in estoque.items():
        saiu = min(tem, PROCURA[lugar])
        aberta = min(1, tem / PROCURA[lugar])
        visto[lugar] = (saiu, aberta)
    return visto


def repartir(pesos):
    total = sum(pesos.values())
    return {k: FROTA * p / total for k, p in pesos.items()}


def rodar(estoque, corrige, dias=30):
    for _ in range(dias):
        visto = um_dia(estoque)
        pesos = {k: saiu / aberta if corrige else saiu for k, (saiu, aberta) in visto.items()}
        estoque = repartir(pesos)
    return estoque


for hospital in (2, 4, 7, 8):
    inicio = {"centro": FROTA - hospital, "hospital": hospital}
    bruto = rodar(inicio, corrige=False)["hospital"]
    justo = rodar(inicio, corrige=True)["hospital"]
    print(
        f"hospital começa com {hospital}:"
        f" pelas retiradas, acaba com {bruto:.1f};"
        f" pela taxa, com {justo:.1f}"
    )
```

As duas estações têm a **mesma** procura, dez pessoas por dia, e há bicicletas para dezesseis. O justo seria oito para cada uma. Guiado pelas retiradas, o caminhão deixa o hospital com seis quando ele começa com duas ou quatro, e com sete quando começa com sete. O sistema melhora um pouco e trava. Rode por trinta dias ou por trezentos: não muda.

A última coluna usa a **taxa**: retiradas divididas pela parte do dia em que havia bicicleta. Se quatro bicicletas acabaram em quatro décimos do dia, o ritmo era de dez por dia. Em uma noite, a divisão chega a oito e oito. Nenhum modelo novo entrou. Entrou uma feature que faltava: *por quanto tempo a estação esteve vazia*.

```svg alt="Ciclo de quatro caixas. A estação vazia gera zero retiradas, que geram previsão de pouca procura, que manda o caminhão a outro lugar, e a estação continua vazia. No centro: quem desistiu não aparece." legenda="Siga as setas uma volta inteira. Nenhuma caixa está com defeito. O que falta está no meio, e nenhuma delas o registra."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M80 45H320V195H80Z"/></circle><rect x="20" y="20" width="120" height="50" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="80.0" y="41" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Estação</text><text x="80.0" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">vazia</text><rect x="260" y="20" width="120" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="320.0" y="41" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Dado</text><text x="320.0" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">0 retiradas</text><rect x="260" y="170" width="120" height="50" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="320.0" y="191" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Previsão</text><text x="320.0" y="210" font-size="15" text-anchor="middle" fill="#a9b7c6">pouca procura</text><rect x="20" y="170" width="120" height="50" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="80.0" y="191" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Caminhão</text><text x="80.0" y="210" font-size="15" text-anchor="middle" fill="#a9b7c6">vai a outra</text><path d="M140 45L259 45" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="259.0,45.0 250.0,40.0 250.0,50.0" fill="#94a3b8"/><path d="M320 70L320 169" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="320.0,169.0 315.0,160.0 325.0,160.0" fill="#94a3b8"/><path d="M260 195L141 195" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="141.0,195.0 150.0,200.0 150.0,190.0" fill="#94a3b8"/><path d="M80 170L80 71" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="80.0,71.0 85.0,80.0 75.0,80.0" fill="#94a3b8"/><text x="200" y="115" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">quem desistiu</text><text x="200" y="135" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">não aparece</text></svg>
```

### O que se sabe sobre esse ciclo fora da aula
O conserto pela taxa é antigo na pesquisa de bicicletas compartilhadas. Alice Paul, Kyran Flynn e Cassandra Overney o descrevem como o costume dos primeiros trabalhos, e mostram o que ele perde: quem encontra a estação vazia pode andar até a vizinha e aparecer como procura *de lá* [@paul2023, p. 3 e 12]. Daniele Gammelli e colegas chamam o dado de **censurado**, porque a oferta corta a procura, e testaram modelos com 379 dias de aluguel em Copenhague. Eles cortaram dados de propósito, para saber a resposta. Com corte leve, o modelo comum e o que conhece o corte empataram. Com corte forte, o comum passou a acreditar no número cortado [@gammelli2020, p. 10-12].

Danielle Ensign e colegas estudaram a mesma forma em um lugar em que ela machuca mais: programas que mandam a polícia aonde mais crime foi *descoberto*. Provaram, em um modelo, que o sistema pode voltar sempre ao mesmo bairro, seja qual for a taxa real. Ocorrências relatadas por moradores atenuam o ciclo e não o eliminam [@ensign2018, p. 1]. O remédio deles é parente do nosso: dar menos peso ao que foi visto onde se olhou mais [@ensign2018, p. 7-8]. Juan Perdomo e colegas estudaram o caso geral, em que a previsão muda o que ela tenta prever, e as condições para que treinar de novo leve a um ponto estável [@perdomo2020, p. 1]. Estável, como o hospital com seis bicicletas, não quer dizer bom.

A literatura brasileira conhece o desequilíbrio. Natália Campos, no CEFET-MG, comparou modelos para prever a procura a partir de deslocamentos e clima, e abre o trabalho lembrando que a estação sem bicicleta empurra a pessoa para outro transporte [@campos2025]. O resumo, que foi o que lemos, não diz se essa procura perdida foi recuperada na conta. É a primeira pergunta que faríamos a ela.

## Cinco por cento de cada região
Providence, nos Estados Unidos, exigia de cada empresa de patinetes compartilhados que ao menos 5% das viagens acontecessem em cada uma de cinco regiões. A cidade não queria que o serviço ficasse só nos bairros de procura alta [@paul2023, p. 2]. As empresas descumpriam a meta com frequência. E a prefeitura não sabia responder à pergunta que importava: **faltavam patinetes ou faltava gente querendo?** [@paul2023, p. 5].

Pare um instante aí. A mesma tabela de viagens servia às duas versões. A empresa podia dizer "não há procura". Os moradores podiam dizer "nunca há patinete". Nenhum dos dois mentia, e o dado não separava um do outro. A equipe de pesquisa trabalhou com a cidade para estimar a procura em vez de contar viagens.

Três lições para quem desenha.

**A feature que falta tem um lado.** Sem registrar o tempo vazio, a dúvida favorece quem já é bem atendido. Escolher o que medir foi uma decisão política antes de ser técnica, ainda que ninguém a tenha tomado de propósito.

**Uma meta sobre viagens castiga pela coisa errada.** Uma empresa que enche a região de patinetes e não acha público descumpre a meta. Outra, que põe poucos e aluga todos, também. Uma meta sobre *disponibilidade* separa as duas. Metas que mudam o que medem são assunto de [aula:goodhart].

**Quem está de fora não aparece como erro.** Débora Benedini comparou quem usa bicicleta própria e compartilhada em São Paulo. No resumo do trabalho, ampliar a infraestrutura parece atrair grupos que antes não pensavam em pedalar, como mulheres e pessoas de baixa renda [@benedini2018]. A procura de amanhã depende da oferta de hoje. Um modelo treinado com ontem não tem como dizer isso.

## O futuro que entra pela porta da frente
A consulta com um relógio, na seção "Linha a linha", usava uma correção que ainda não tinha chegado. Esse erro tem nome, **vazamento**, e tem censo.

Sayash Kapoor e Arvind Narayanan reuniram revisões de 17 campos da ciência e contaram 294 artigos afetados por algum tipo de vazamento. Depois refizeram estudos sobre previsão de guerras civis que relatavam vantagem de modelos complexos. Corrigido o erro, a vantagem sumiu [@kapoor2023]. A versão preliminar do mesmo trabalho falava em 329 artigos; o número que vale é o da revista.

Eric Breck e colegas contam a variante que mora nas plataformas de features. Uma feature é o número de cliques em um anúncio. No uso, o modelo vê os cliques daquele instante. Semanas depois, alguém monta o treino consultando a mesma tabela, que já soma os cliques que vieram **depois**. Eles chamam isso de viagem no tempo [@breck2019, p. 6]. Nenhuma linha de código está errada. A tabela mudou entre as duas leituras.

O mesmo artigo traz o caso inverso, com preço. No Google Play, algumas features existiam no treino e faltavam sempre no registro do uso. Eliminar a diferença aumentou em 2% as instalações vindas da página principal da loja [@breck2019, p. 9]. É a empresa contando o próprio sucesso, em um caso. O detalhe que importa é outro: antes disso, *nada estava quebrado*.

## Três milhões de trajetos que ninguém precisava guardar
Na conversa, Iolanda trocou a chave: de 3 milhões de pessoas para 900 estações. Ela disse que era menos trabalho. Era também menos dano possível.

Yves-Alexandre de Montjoye e colegas estudaram quinze meses de localização de um milhão e meio de pessoas, com registros por hora e na precisão das antenas de telefone. Quatro pontos no espaço e no tempo eram suficientes para distinguir 95% delas. Tornar o dado mais grosseiro ajudava pouco [@montjoye2013]. Distinguir não é dar nome, e o passo que falta costuma ser curto: quem sabe onde você mora e trabalha já tem dois dos quatro pontos.

A LGPD pede que o tratamento se limite ao mínimo necessário para a finalidade. Ela também diz que um dado anonimizado volta a contar como pessoal se a anonimização puder ser revertida com esforço razoável [@lgpd, art. 6º, III, e art. 12]. Prever *estação* não pede trajeto de ninguém. Aplicar a lei a um caso é trabalho da área jurídica. Escolher uma chave que dispense a discussão é trabalho de quem desenha.

Em uma banca, essa é uma das poucas respostas que melhora custo, prazo e risco ao mesmo tempo. Diga as três coisas.

## O limite que ninguém consegue cumprir
A decisão de Iolanda manda usar o plano B quando o valor passa de trinta minutos. Alguém cuidadoso propõe apertar: "vamos exigir cinco minutos".

Amit Rajula tratou disso em 2026, com duas contas pequenas e úteis. A idade máxima de um valor é a soma do caminho, do ritmo e da demora de leitura. A **mínima** é o caminho mais a leitura. Um limite abaixo da mínima nunca é cumprido: a feature vive no plano B, e isso não depende do plano B escolhido [@rajula2026, p. 4].

Ponha os números de Iolanda. O caminho é de cinco minutos, e o ritmo, de quinze. A idade varia de cinco a vinte. Com limite de trinta, ninguém cai. Com limite de doze, cai quem está entre doze e vinte: oito minutos em quinze, **53% do tempo**. Com limite de quatro, tudo cai, sempre. O painel diria "sistema no ar". O modelo estaria usando a média do horário em todas as previsões.

Rajula simulou cinco features e viu o erro da decisão saltar de 0,4% para 92% ao apertar o limite em dois centésimos [@rajula2026, p. 5]. O tombo reapareceu em um sistema montado com programas reais, em carga sintética [@rajula2026, p. 6-7]. É um manuscrito de um autor só, sem revisão por pares conhecida, e a regra de decisão era artificial. A conta do limite mínimo, porém, qualquer pessoa refaz.

O mesmo trabalho traz um aviso para quem simula. Quando o relógio dos pedidos e o das atualizações batem juntos, a simulação lê sempre no melhor instante e **enxerga menos atraso do que existe** [@rajula2026, p. 7-8]. O programa do começo desta aula escapa disso porque mede em todos os minutos, e não só no minuto da atualização. Vale conferir o seu.

## Quando não construir
- **Um modelo, uma equipe, vinte features.** Uma tabela com dois instantes, uma consulta testada e uma amostra guardada do que foi servido. É o caso do Pedala hoje.
- **A média do horário já decide bem.** Publique a média.
- **A definição muda toda semana.** Ainda se está descobrindo o que perguntar. Congelar cedo cria um catálogo de ideias abandonadas.
- **A dor é outra.** Se as equipes brigam pela definição, um programa novo muda o lugar da briga. A conversa de Keiko e Tadeu vem antes.
- **Um incentivo resolve melhor do que uma previsão.** Christine Fricker e Nicolas Gast mostram, em um modelo, que mesmo em uma cidade perfeitamente equilibrada sobram estações vazias ou cheias. E que pedir a quem devolve para escolher a mais vazia entre duas estações derruba essa parcela de forma drástica, mesmo se só uma parte das pessoas aceitar [@fricker2016, p. 1 e 3]. Um aviso no aplicativo e um pequeno desconto podem valer mais do que o melhor modelo.
- **O caminhão não obedece à previsão.** Quem dirige conhece a feira de quinta e o portão que fecha às seis. Se a rota sai da experiência, descubra por quê antes de melhorar o número que ninguém segue. Talvez a pessoa saiba algo que falta na tabela.

O último item responde à dúvida que Damião deixou anotada. Keiko fala pela operação. Quem dirige o caminhão às cinco da manhã, e quem encontra a estação vazia na porta do hospital, sabem coisas que Keiko não sabe. Uma hora no banco do carona custa menos do que qualquer ritmo da folha.

# agora
## A folha que cabe em uma página
Preencha antes de falar de ferramenta. A coluna do meio é a do Pedala, inventada. A da direita diz o que uma linha vazia costuma custar.

| Linha | Pedala | Se ficar em branco |
|---|---|---|
| Decisão e antecedência | para onde vai o caminhão, daqui a 40 minutos | você otimiza o número de agora |
| Chave e quantidade | estação, 900 linhas, 20 features | a conta sai para 3 milhões de pessoas |
| Limite de erro, e *para quando* | 2 bicicletas, na chegada do caminhão | o limite serve à opção preferida |
| Idade no uso | de 5 a 20 minutos | alguém promete "15" |
| Dois instantes por linha | ocorreu e chegou | o treino vê o futuro |
| O que o dado não registra | quem desistiu; tempo vazio | a previsão se confirma |
| Plano B, com teto de uso | média do horário, até 20% das estações | o plano B vira o normal |
| Quem define e quem decide a meta | Tadeu, Keiko; Celina | a definição muda uma meta em silêncio |
| O que faria mudar | segundo modelo, quarto time | a plataforma vem antes da necessidade |

## Exercícios, do reconhecimento à qualificação
::: exercicio 1. Que idade o modelo vê?
As rodadas acontecem a cada 8 minutos, e o caminho leva 2. (a) Entre que idades está o valor no uso? (b) Alguém reduz o ritmo para 4 e, com mais carga, o caminho passa a levar 7. Melhorou?
:::
::: solucao
**(a)** Entre 2 e 10 minutos. **(b)** Agora vai de 7 a 11. A mínima subiu de 2 para 7, a máxima subiu de 10 para 11, e a média foi de 6 para 9. Piorou, com o dobro de rodadas. É a fila que envelhece o que está nela. Sem medir o caminho, o painel comemoraria "ritmo de 4 minutos".
:::

::: exercicio 2. Entrada ou gabarito
Diga se cada valor entra como **entrada** do treino, como **gabarito** ou em nenhum dos dois. A previsão foi feita às 8h20, para 9h. (a) Leitura das 8h10, gravada às 8h12. (b) Correção dessa leitura, gravada às 11h. (c) Contagem das 9h, gravada às 9h01. (d) Contagem das 9h, corrigida no dia seguinte. (e) A chuva que caiu às 9h, medida às 9h05.
:::
::: solucao
**(a)** Entrada: ocorreu e chegou antes das 8h20. **(b)** Nenhum dos dois. Não era visível, e não é o que se quer prever. Serve para medir o quanto o sensor erra. **(c)** Gabarito, se não houver coisa melhor. **(d)** Gabarito, de preferência: o que se quer acertar é a verdade. **(e)** Nenhum dos dois, e é a armadilha. Às 8h20 só existia a *previsão* de chuva. Treinar com a chuva medida ensina o modelo a usar um serviço de clima que nunca erra.
:::

::: exercicio 3. O limite que derruba a feature
O caminho leva 4 minutos, e o ritmo é de 20. Com que frequência a feature cai no plano B se o limite de idade for (a) 24, (b) 15, (c) 3? Escreva a fórmula geral.
:::
::: solucao
A idade varia por igual entre $d$ e $d + \Delta$, se os pedidos chegam sem combinar com as rodadas. A parte acima do limite $L$ é $\dfrac{d + \Delta - L}{\Delta}$, cortada entre 0 e 1.

**(a)** $0$. **(b)** $(24 - 15)/20 = 45\%$. **(c)** $1$: a idade mínima é 4, e nenhum valor passa. Em (c), acelerar o ritmo não ajuda. O caminho é que precisa encurtar. A desigualdade $L < d$ é a condição de Rajula para a queda permanente [@rajula2026, p. 4].
:::

::: exercicio 4. A procura escondida, à mão
Duas estações, doze horas de serviço. A do parque teve 60 retiradas e nunca ficou vazia. A do hospital teve 24 e esteve vazia por nove horas. (a) Qual tem mais procura? (b) O que pode estar errado na sua conta?
:::
::: solucao
**(a)** Parque: 60 em 12 horas, 5 por hora. Hospital: 24 em 3 horas, 8 por hora, ou 96 no dia. O hospital tem mais procura, e aparecia com menos da metade.

**(b)** Três coisas. A procura muda ao longo do dia: se as três horas com bicicleta foram as da troca de turno, 8 por hora não vale para a tarde. Parte de quem não achou bicicleta no hospital pode ter andado até o parque, e contar as duas soma a mesma pessoa duas vezes. E uma bicicleta quebrada conta como presente. A taxa é um começo muito melhor que a contagem, e ainda é uma estimativa.
:::

::: exercicio 5. Prove o que acontece quando sobra um pouco
No modelo do caminhão, há duas estações com procura $D$ cada uma e uma frota $S$, com $D < S < 2D$. Uma começa com $0 < x_0 \le S - D$. Mostre que, repartindo pelas retiradas, ela se aproxima de $S - D$ e nunca passa daí.
:::
::: solucao
Se a primeira tem $x \le S - D$, a segunda tem $S - x \ge D$, e dela saem $D$. A regra dá à primeira $g(x) = \dfrac{S x}{x + D}$.

Os pontos em que $g(x) = x$, com $x > 0$, exigem $x + D = S$, ou seja, $x = S - D$. A função $g$ é crescente. Se $0 < x < S - D$, então $x + D < S$, logo $g(x) > x$; e, por ser crescente, $g(x) < g(S-D) = S - D$. A sequência cresce e tem teto. Logo converge, e o limite é um ponto com $g(x) = x$ maior que zero: só pode ser $S - D$. $\blacksquare$

Com $S = 16$ e $D = 10$, o limite é 6, o número que o programa mostrou. A segunda estação fica com tudo de que precisa, e a primeira absorve **toda** a falta. O sistema melhora no começo, e é essa melhora que convence a sala de que está funcionando.
:::

::: exercicio 6. Escreva a mensagem
Tadeu soube pelo painel que a meta ficou com a definição de Keiko. Ele escreve no canal geral: "Bom saber que a plataforma já escolheu lado". Escreva a sua resposta, em até seis linhas, e diga onde a mandaria.
:::
::: solucao
Uma versão, em mensagem direta, com uma linha no canal para não deixar a pergunta sem resposta: "Tadeu, você devia ter ouvido isso de mim antes do painel. Erro meu. A decisão foi da Celina e vale para a *meta*, porque os 5% foram combinados com aquela conta. O seu número continua, com o seu nome, e é o que o aplicativo usa. Tenho quinze minutos hoje às 15h para ver o que falta nele. O que eu não entendi do seu lado?"

No canal: "Falei com o Tadeu. São duas medidas, as duas ficam, e a página com a definição de cada uma está aqui."

**Como corrigir, em dez pontos:** assume o que é seu, sem explicação comprida (2); diz quem decidiu e o motivo, sem se esconder atrás da diretora (2); mostra o que ele mantém (2); faz uma pergunta de verdade (2); escolhe o canal certo para cada parte (2). Perde três pontos quem responde à ironia com ironia e quem escreve para a plateia. A explicação mais simples é que ele foi surpreendido, e isso aconteceu mesmo.
:::

::: exercicio 7. Nível de qualificação: os ônibus de Vale do Sereno
A prefeitura fictícia de Vale do Sereno quer uma plataforma de features para prever a lotação dos ônibus e mandar carros extras. Você tem uma página para recomendar, e estes fatos:

1. São 180 linhas de ônibus. O fornecedor propõe fluxo contínuo por 60 mil ao mês. Um lote de cinco minutos sairia por 11 mil.
2. Um carro extra leva 35 minutos para entrar em operação.
3. A lotação vem da catraca. Quem não consegue subir não passa por ela.
4. No teste, o modelo errou 6 passageiros em média, e a média do horário errou 7. No uso, durante um mês, o modelo errou 11.
5. A equipe montou o treino consultando a tabela de lotação atual, que é corrigida toda madrugada.
6. Duas associações de moradores da zona norte reclamam de ônibus cheios. O painel mostra a zona norte com lotação média "normal".
7. O secretário anunciou a plataforma em uma entrevista. A eleição é em nove meses.
8. A empresa que opera os ônibus recebe por passageiro transportado. Ela mantém a tabela da catraca.
:::
::: solucao
**Mais de uma recomendação se defende.** Estes são os pontos que uma boa página enfrenta.

*O ritmo é a parte menos importante.* Com 35 minutos até o carro entrar, quase todo o erro vem do futuro. Pagar 49 mil a mais por minutos de atualidade não muda a decisão. Vale mostrar a conta pela raiz da idade e dizer que ela supõe um passeio sem tendência, que um ônibus na hora do pico não segue.

*O fato 5 explica boa parte do 4.* O treino viu a tabela corrigida de madrugada; o uso vê a da hora. De 6 para 11 é o preço do vazamento, ou parte dele. Refazer o teste com dois instantes vem **antes** de comprar qualquer coisa. Repare ainda que, com 7, a média do horário ganha do modelo real.

*Os fatos 3 e 6 são o mesmo fato.* A catraca não vê quem ficou no ponto. A lotação "normal" da zona norte pode ser um ônibus que já chega cheio e passa direto. O sinal que falta é o tempo com lotação máxima, ou o ônibus que passou sem parar. Uma contagem na calçada, em dez pontos, por uma semana, resolve a dúvida por pouco dinheiro.

*O fato 8 pede cuidado sem acusação.* A empresa ganha por passageiro contado e mantém a contagem. Isso é um interesse, e não uma prova de nada. A saída é de desenho: uma segunda fonte independente e uma regra escrita de correção, com registro de quem mudou o quê.

*O fato 7 é parte do problema.* O secretário se expôs. Uma recomendação que só diz "não" o deixa sem saída, e ele defenderá a compra. Ofereça algo que ele possa mostrar em noventa dias: a contagem na zona norte e os primeiros carros extras decididos por ela. É melhor para os moradores e melhor para ele. Diga a mesma conta a ele e à equipe técnica.

**Uma defesa possível:** não contratar a plataforma agora; consertar o histórico; usar a média do horário com alerta de lotação máxima; contar na calçada; rever em noventa dias, com o critério para comprar já escrito. **Outra defesa possível:** contratar o lote de 11 mil, se a equipe da prefeitura não tiver quem mantenha o histórico, com cláusula de saída.

**Como corrigir, em vinte pontos.** Liga antecedência a ritmo (3). Acha o vazamento e refaz a comparação antes de decidir (4). Liga a catraca à queixa da zona norte (4). Trata o interesse da empresa sem acusar e com um controle (3). Dá ao secretário uma saída honesta (3). Diz o que mudaria a recomendação, com data (3). Perde cinco pontos quem desenha a plataforma na primeira metade da página.

**Lida como principal**, a página é avaliada pelos fatos 3, 4 e 5. **Lida como diretora**, pelos fatos 6, 7 e 8. Quem quer os dois cargos precisa das duas metades.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Em previsão de disponibilidade de bicicletas, quanto do erro vem da idade do valor e quanto vem do horizonte?

**Por que vale.** As contas desta aula dizem que o horizonte domina, e supõem um passeio sorteado. O pico da manhã não é isso.

**Dado.** Muitas cidades publicam a situação das estações, minuto a minuto, em formato aberto. Guarde seis semanas de uma cidade, com o instante informado e o instante em que você recebeu. O segundo é o que quase ninguém guarda.

**Método.** Para cada estação, atrase o valor de propósito em 0, 5, 10, 15 e 30 minutos e preveja 10, 40 e 90 minutos à frente. Use duas regras: repetir o último valor e somar a ele a variação média do horário. Analise pico e fora do pico em separado. Treine nas primeiras quatro semanas e teste nas duas últimas.

**Ameaças à validade.** Uma cidade é um caso. Dias seguidos se parecem, e tratá-los como independentes dá intervalos estreitos demais; sorteie dias inteiros. O operador já move bicicletas, e parte do que você prevê é a decisão dele. Estações vazias precisam de tratamento à parte, ou o estudo repete o defeito que esta aula critica.

# lembrar
## O que está firme e o que é escolha
**Provado, sob hipóteses:** em um passeio sorteado, o erro cresce com a raiz da idade. O melhor uso de um valor atrasado é aprender com ele atrasado. Um limite de idade menor que o caminho nunca é cumprido. Na escassez, repartir pelo que foi atendido confirma qualquer divisão.

**Medido, com limites:** uma conta modesta ganhou de modelos em um estudo de bicicletas, até meia hora à frente. Menos atraso nem sempre melhora a previsão. Vazamento de dados apareceu em 17 campos da ciência. Processos consistentes e corrigíveis se ligam a decisões percebidas como justas.

**Escolha, com dono:** quanto dói errar, quem espera mais, o que quer dizer *em falta*, quem paga pelo que outros vão usar. Nenhuma fórmula desta aula responde a essas quatro. Elas mostram o preço de cada resposta.

## Perguntas em aberto
**Quanto vale um minuto de atualidade?** O estudo de Lu Yi e colegas termina sem essa resposta para a aplicação [@yi2026, p. 5], e o de Wooders e colegas a estima com o erro observado [@wooders2023, p. 1]. *Como investigar:* atrasar uma feature de propósito, para uma parte sorteada das decisões, e medir o resultado da decisão. *Ameaça:* atrasar de propósito prejudica alguém; comece onde o dano é pequeno e avise quem opera.

**Em que ordem consertar?** Com cinco features paradas, há 120 ordens possíveis, e testar todas ainda é viável. Com vinte, não é. E o próprio estudo mostra que, somado o tempo de planejar, o ganho médio ficou negativo em nove de doze situações [@yi2026b, p. 1]. *Como investigar:* medir quando uma ordem fixa, escrita antes, já resolve. *Ameaça:* panes reais derrubam features que dependem umas das outras.

**Como avaliar quando a resposta demora?** Shreya Shankar, Bernease Herman e Aditya Parameswaran mostram, com corridas de táxi, que gabaritos atrasados e incompletos fazem a medida de acerto contar outra história [@shankar2022b, p. 1-3]. Em bicicletas, o gabarito chega em quarenta minutos. Em crédito, em meses. *Como investigar:* simular o atraso em um conjunto completo e ver quando o alarme toca tarde demais.

**Como estimar quem desistiu quando as estações são vizinhas?** O modelo de Paul e colegas supõe uma forma para a decisão de caminhar [@paul2023, p. 3]. *Como investigar:* esvaziar por sorteio não é aceitável; usar estações fechadas para obra como experimento natural. *Ameaça:* a obra também muda a rua.

**O reuso acontece?** Os números de muitas equipes usando as mesmas features vêm de empresas muito grandes, contados por elas. Não encontramos, nesta busca, um estudo independente que medisse quantas features de uma plataforma são usadas por mais de um modelo, nem quem pagou por isso. *Como investigar:* cinco organizações, o registro de leituras de um ano e entrevistas com quem criou e com quem usou.

## O que levar para uma banca
- *"A área quer tempo real."* Pergunte a decisão, a antecedência e quanto dói errar. Mostre quanto do erro vem do futuro.
- *"Que ritmo?"* Responda com a idade no uso, do mínimo ao máximo, e não com o relógio da rodada.
- *"Com que valor treina?"* Visto na entrada, corrigido no gabarito.
- *"E se parar?"* Limite de idade, plano B, teto de uso do plano B, e quem recebe o aviso.
- *"O seu dado está certo?"* Diga o que ele não registra e quem some nele.
- *"Duas áreas, duas definições?"* O que cada uma perde. Dois nomes, dois donos, e a meta volta para quem a combinou.
- *"Você construiria a plataforma?"* Quantos leitores, qual das quatro promessas dói, a partir de que número compensa.

## Para a segunda-feira
1. Escolha uma feature e escreva a idade mínima e a máxima dela no uso. Se não souber, você achou a primeira tarefa.
2. Rode a consulta de treino com um relógio e com dois. Conte quantas linhas mudam.
3. Pergunte a quem opera: "quando esse número está errado, como você percebe?".
4. Liste os casos que nunca chegam à sua tabela. Escolha um e invente um jeito barato de contá-lo.
5. Ache uma definição que muda a meta de alguém. Descubra se essa pessoa sabe.

Para treinar o caso com outra pessoa e receber nota, use [aula:treino]. O caso seguinte, sobre cópias que precisam bater ao centavo, é [aula:sdcontrato].
