# ideia
## O caminho crítico é uma propriedade da rede, e não de uma tarefa
Na primeira passada, o caminho crítico apareceu como a sequência mais longa. Para usar essa frase em um caso difícil, é preciso dizer o que é "sequência", o que é "longa" e o que está sendo suposto sem aviso.

::: definicao Rede, caminho e folga
Uma **rede de tarefas** tem um conjunto de tarefas, uma duração $d_t \ge 0$ para cada uma e setas que dizem quem espera quem. Não pode haver volta: nenhuma tarefa espera por si mesma, nem por meio de outras.
Um **caminho** é uma sequência de tarefas em que cada uma espera a anterior. O seu comprimento é a soma das durações.
O **término cedo** $C_t$ é o primeiro dia em que a tarefa pode acabar. O **término tarde** $L_t$ é o último dia em que ela pode acabar sem empurrar o fim do projeto.
A **folga total** é $F_t = L_t - C_t$. A **folga livre** é o quanto a tarefa pode atrasar sem mexer no início de nenhuma outra.
O **caminho crítico** é um caminho de comprimento máximo. Pode haver mais de um.
:::

Três consequências saem direto da definição, e cada uma corrige um hábito de reunião.

A primeira: "crítica" não descreve o conteúdo da tarefa. O guia de cronogramas do Government Accountability Office, o órgão de auditoria do Congresso dos Estados Unidos, insiste nesse ponto. Uma tarefa importante pode não ser crítica, e uma tarefa banal, como um treinamento, pode estar no caminho e atrasar tudo [@gao2015, p. 77]. A palavra tem um sentido técnico, e usá-la como elogio ou como alarme estraga o relatório.

A segunda: a criticidade é relativa às outras tarefas. Nada mudou nas fotos da Cooperativa Girassol quando as telas cresceram para 12 dias. Mesmo assim, as fotos deixaram de ser críticas. Quem olha apenas para a própria tarefa não tem como saber se está no caminho.

A terceira: a definição supõe gente à vontade. A rede só registra "esta espera aquela". Se duas tarefas sem seta entre elas precisam da mesma pessoa, a rede não vê o conflito. O desafio da primeira passada mostrou isso com Nina, e a seção sobre a pessoa na rede mostra por que o problema muda de natureza.

## Existem várias folgas, e uma delas pertence a várias pessoas ao mesmo tempo
A folga total parece um saldo de cada tarefa. Não é. Imagine que, na Girassol, as telas fossem divididas em duas partes seguidas: desenhar, 3 dias, e programar, 4 dias. O caminho das telas continua com 3 dias de sobra. O programa de cronograma vai escrever "folga 3" ao lado de desenhar **e** "folga 3" ao lado de programar. Não são 6 dias. São os mesmos 3, mostrados duas vezes.

O guia do GAO tem um exemplo parecido, em uma casa em construção. Escavar para o esgoto e inspecionar o esgoto têm 4 dias de folga total cada um, no mesmo caminho. Só a inspeção tem 4 dias de folga **livre**: se a escavação atrasar, ela empurra a inspeção no mesmo tanto [@gao2015, p. 93]. A folga total é compartilhada ao longo do caminho, e quem a gasta primeiro a tira de quem vem depois [@gao2015, p. 96].

| Folga | Pergunta que responde | Quem é avisado se ela for usada |
|---|---|---|
| Total | Posso atrasar sem mudar a data final? | Todas as tarefas do mesmo caminho |
| Livre | Posso atrasar sem incomodar ninguém? | Ninguém |
| Zero | Quanto custa um dia aqui? | Quem fez a promessa da data |

Dessa diferença sai uma regra de convivência. Quem tem folga livre decide sozinho. Quem só tem folga total precisa perguntar, porque o tempo que vai gastar também é de outra pessoa. A regra é desta aula; a conta que a sustenta está na seção seguinte sobre atrasos.

O mesmo guia avisa que a folga também não é margem de segurança. Ela nasce do formato da rede, e a margem é uma escolha [@gao2015, p. 92]. Uma tarefa pode ter 40 dias de folga porque ninguém ligou a seta que faltava. Em um sistema da agência de aviação dos Estados Unidos, os auditores acharam 325 das 481 tarefas restantes, 68%, com mais de mil dias de folga. Quase tudo vinha de tarefas amarradas a um marco final com data fixa [@gao2015, p. 94]. Folga enorme costuma ser defeito do desenho, e não conforto.

## "Mais longo" e "menor folga" são definições diferentes quando há datas fixas
Os livros dão as duas definições como se fossem uma só: o caminho mais longo e o conjunto de tarefas com folga zero. Elas coincidem na rede limpa, sem datas impostas. Se alguém escreve "a vistoria tem de ser no dia 20", elas se separam.

Uma data imposta no meio da rede cria folga zero, ou negativa, em tarefas que não seguram o fim do projeto. O guia do GAO mostra um caso em que as tarefas de menor folga formam um caminho e as que determinam a data final formam outro. A recomendação é clara: havendo divergência, vale o caminho mais longo, porque é ele que empurra a data [@gao2015, p. 78-79]. Calendários diferentes causam o mesmo efeito. Se uma equipe trabalha no sábado e a outra não, a folga ganha um dia que não existe para quem vem depois [@gao2015, p. 82].

Quando um relatório disser "tarefa crítica", pergunte qual das duas definições o programa usou. É uma pergunta curta e separa quem leu a rede de quem leu a cor da barra.

## Uma invenção com dois berços e uma briga de paternidade
A história mais repetida diz que o método nasceu duas vezes, quase ao mesmo tempo. De um lado, a empresa química DuPont e a fabricante de computadores Remington Rand criaram o **CPM**, o método do caminho crítico. Do outro, a Marinha dos Estados Unidos criou o PERT, para o míssil Polaris. A parte do PERT que trata de três estimativas está em [aula:pert].

O artigo que deu a base matemática do CPM saiu em 1961. James Kelley descreveu o método como um modelo que junta a sequência, a duração e o **custo** de cada parte do projeto. O problema é um tipo especial de programação linear e se resolve por fluxo em rede [@kelley1961]. A palavra custo importa. O CPM nasceu para responder a uma pergunta de dinheiro: quanto pagar para terminar antes, e em que tarefa pagar? A versão que ficou nos cursos, a das duas passadas, é um pedaço da ideia.

A história dos dois berços foi contestada. Charles Smith, Vivek Sharma e Gregory Baecher compararam as formas originais dos dois métodos, as datas e as ligações pessoais entre as equipes. Eles sustentam que o CPM derivou do PERT e foi apresentado como ideia original para não parecer vazamento de um programa secreto da Guerra Fria. Admitem também que a influência possa ter corrido nos dois sentidos, e lembram que os conceitos já circulavam antes de 1955 [@smith2020]. Lemos o resumo desse estudo, e não o texto; trate a tese como uma hipótese séria, e não como caso encerrado.

O que essa briga ensina a quem coordena um projeto? A leitura desta aula é que o método apareceu em lugares com três condições especiais: muitas tarefas conhecidas de antemão, durações razoavelmente estimáveis e um dono capaz de pagar para acelerar. Quando falta uma delas, o desenho continua bonito e deixa de prever.

## Já em 1964 havia um segundo conceito, para quando falta gente
Três anos depois do artigo de Kelley, Jerome Wiest escreveu que o CPM, o PERT e seus parentes supõem recursos ilimitados. Quando eles são limitados, os conceitos de caminho crítico e de folga perdem o sentido habitual, porque uma tarefa também espera pela pessoa ou pela máquina. Ele propôs um novo cálculo de folga e deu nome ao que aparece no lugar do caminho: a **sequência crítica** [@wiest1964].

::: debate Sequência crítica, corrente crítica e caminho crítico
O **caminho crítico** segue só as setas de dependência. A **sequência crítica** de Wiest segue também as esperas por recurso. Décadas depois, a mesma noção ficou famosa com o nome de **corrente crítica**, dentro da teoria das restrições, que está em [aula:restricao].
Willy Herroelen e Roel Leus, da Universidade Católica de Lovaina, escreveram um artigo só para desfazer confusões que circulam entre gerentes sobre o papel de cada um desses conceitos e sobre as margens colocadas no plano [@herroelen2005].
O guia do GAO trata as três expressões, caminho crítico de recursos, caminho crítico limitado por recursos e corrente crítica, como nomes da mesma coisa. Ele a chama de modelo mais realista da duração mínima e reconhece que nem os programas mais sofisticados a calculam bem [@gao2015, p. 87].
:::

A diferença prática é esta. No caminho crítico, a pergunta é "que tarefa segura a data?". Na sequência crítica, é "que tarefa **ou que pessoa** segura a data?". Muitos planos falham por responder só à primeira.

## A palavra viajou, e em cada lugar ganhou outro uso
Nos hospitais, "critical pathway" virou um dos nomes do plano de cuidado que descreve os passos essenciais para uma pessoa com certo problema clínico. Thomas Rotter e colegas listam o termo ao lado de "integrated care pathway" e "care map" [@rotter2012, p. 1]. Ali, o caminho é uma recomendação do que fazer. Não é a sequência que segura a data. Duas pessoas em uma reunião sobre saúde podem usar a mesma expressão para coisas distintas.

Nos programas de computador com várias linhas de execução, o sentido original voltou inteiro. Charlie Curtsinger e Emery Berger dão um exemplo com duas funções que rodam lado a lado, uma de 6,7 segundos e outra de 6,4. Apagar a primeira por completo melhora o programa em 4,5%, porque a segunda passa a ser o caminho crítico [@curtsinger2015, p. 1]. É o caso de Renato na primeira passada: a ajuda nas fotos só vale até o ponto em que as telas assumem.

Eles criaram uma ferramenta que mede o efeito de acelerar cada linha **antes** de alguém gastar tempo com isso. O raciocínio serve para projetos. Em vez de perguntar "onde se gasta mais tempo?", pergunte "se esta parte encolhesse, o fim mudaria?". A seção de execução faz essa conta para a loja da Girassol.

# imagine
## O feijão acerta a conta e esconde o fogão
A cozinha acerta no essencial. O almoço sai com o prato mais lento, e vigiar tudo por igual é desperdiçar atenção. Ela acerta também em um detalhe: o arroz tem folga até certo ponto. Meia hora de atraso não aparece; duas horas, sim.

A imagem engana em três pontos.

**O fogão tem poucas bocas.** Se só houver uma, o arroz não cozinha ao lado do feijão, e o almoço vira a soma dos dois. A analogia supõe bocas livres, assim como a rede supõe pessoas livres.

**Quem cozinha sabe os tempos.** O feijão de casa leva quase sempre o mesmo. Em um projeto novo, a duração é uma aposta. Pode acontecer de o prato vigiado ser o errado, sem que ninguém tenha se distraído.

**A cozinha tem uma cozinheira só.** Ninguém cobra o arroz por ter atrasado, nem o feijão por segurar a mesa. Em um projeto, cada prato tem nome e sobrenome. Dizer "você está no caminho crítico" muda como a pessoa é tratada, e isso a imagem não mostra.

# preveja
## O engano tem três versões, e cada uma troca a folga por outra coisa
A pergunta da primeira passada pedia o efeito de 2 dias de atraso nas telas. Quem responde "2" soma o atraso direto na data. Quem responde "7" confunde a duração da tarefa com o prejuízo. Há um terceiro engano, que a pergunta não testava: achar que a data só depende da tarefa mais longa. O frete é a segunda tarefa mais demorada da lista e tem a maior folga.

Não encontramos, nesta busca, um experimento que medisse quantas pessoas erram exatamente essa conta. O que existe são estudos vizinhos, e vale dizer até onde cada um alcança.

## Na mão de estudantes, o caminho crítico foi um critério entre cinco
Mathieu Wauters e Mario Vanhoucke analisaram os registros de 444 estudantes de engenharia e de gestão, em quatro instituições da Bélgica, do Reino Unido e da França. Cada pessoa jogou um simulador em que era preciso acelerar tarefas, com custo, para cumprir um prazo que mudou no meio do projeto [@wauters2016, p. 5].

Ninguém jogou ao acaso. As decisões puderam ser descritas por cinco peças: a janela de tempo olhada, o uso ou não da criticidade, a ordem de preferência, o número de tarefas mexidas e a ação tomada [@wauters2016, p. 6-7]. As pessoas mexiam em tarefas críticas e também em tarefas não críticas. Na média, ficaram a menos de 2% do menor custo possível [@wauters2016, p. 6].

Esse resultado é animador e pede cuidado. Os participantes tinham aprendido o método, recebiam a rede pronta e viam a criticidade calculada pelo programa. O estudo mostra que gente treinada, com o desenho na mão, decide bem. Não diz nada sobre quem nunca desenhou a rede, e a maioria não tinha experiência de trabalho.

O achado mais útil está nos erros de julgamento, testados depois em redes geradas por computador. Quando não se sabe se o projeto é complexo, sai mais barato supor que é do que supor que não é [@wauters2016, p. 19]. Traduzindo para a Girassol: na dúvida sobre se as telas podem virar o caminho, vigie as telas também.

## Quase todo mundo acha provável demais que tudo dê certo junto
O teste geral só começa quando frete, fotos e telas chegam. São três condições ao mesmo tempo. A psicologia chama isso de evento **conjuntivo**, e a tendência a superestimá-lo é um dos achados mais repetidos da área, com centenas de estudos.

Håkan Nilsson, Jörg Rieskamp e Mirjam Jenny foram além de confirmar o erro. No primeiro experimento, as pessoas ganharam experiência com cada evento separado. Passaram a ordenar melhor as combinações, e a superestimação continuou: em média, 18 pontos percentuais no primeiro bloco e 17 no segundo. No segundo experimento, as probabilidades de cada parte ficaram à vista, e o erro diminuiu, sem sumir [@nilsson2013].

A lição para uma reunião é concreta. Saber mais sobre cada tarefa não conserta a conta do conjunto. Escrever ao lado de cada seta que chega a chance de ela chegar a tempo ajuda mais. Isto é uma transposição desta aula: o experimento usou sorteios, e não cronogramas.

::: exemplo Três chegadas com 60% cada uma
O guia do GAO faz a conta com dois testes independentes, cada um com 60% de chance de acabar no dia. A chance de os dois acabarem é $0{,}6 \times 0{,}6 = 36\%$. Com um terceiro, cai para 22% [@gao2015, p. 101]. Nenhum dos três responsáveis mentiu ao dizer "provavelmente chego a tempo". A frase "provavelmente chegamos a tempo" é falsa.
:::

O guia relata um caso extremo na guarda costeira dos Estados Unidos: um marco de entrega de navio com 57 tarefas chegando nele, já 5 dias atrasado, e um único risco registrado para um cronograma de 3.920 tarefas [@gao2015, p. 102]. Antes de discutir quem está atrasado, conte as setas que chegam. A matemática desse encontro, com a correção da média, está em [aula:pert].

# rodar
## O quadro de Jussara em vinte linhas, e o que cada dia compra
O quadro da primeira passada cabe em um programa curto. Ele faz a passada para a frente, a passada para trás e depois repete a conta mudando **uma** tarefa por vez. Procure, na saída, os trechos em que a data não se mexe.

```python rodar
dura = {"cadastro": 5, "frete": 8, "fotos": 10, "telas": 7, "teste": 6}
espera = {
    "cadastro": [],
    "frete": [],
    "fotos": ["cadastro"],
    "telas": ["cadastro"],
    "teste": ["frete", "fotos", "telas"],
}


def passadas(dura):
    cedo = {}
    for t in dura:
        antes = [cedo[a] for a in espera[t]]
        cedo[t] = dura[t] + max(antes, default=0)
    fim, tarde = max(cedo.values()), {}
    for t in reversed(list(dura)):
        depois = [tarde[d] - dura[d] for d in dura if t in espera[d]]
        tarde[t] = min(depois, default=fim)
    return fim, {t: tarde[t] - cedo[t] for t in dura}


def linha(t):
    _, folga = passadas(dura)
    datas = [passadas({**dura, t: dura[t] + k})[0] for k in (-4, -2, 0, 2, 4, 8)]
    return f"{t:9} folga {folga[t]}  " + str(datas)


print("mudança:           -4  -2   0  +2  +4  +8")
print("\n".join(linha(t) for t in dura))
```

Leia a linha das telas. De 4 dias a menos até 2 dias a mais, a loja abre no dia 21. Com 4 a mais, abre no 22: três foram absorvidos e um passou. Com 8 a mais, abre no 26: três foram absorvidos e cinco passaram.

Agora leia a linha das fotos para o lado esquerdo. Dois dias a menos compram dois dias. Quatro a menos compram só três, porque as telas passam a segurar o teste. O cadastro e o teste não têm esse limite: estão em todos os caminhos que importam, e cada dia ganho neles aparece inteiro na data.

```svg alt="Gráfico com três linhas. A das fotos sobe desde o zero. A das telas fica plana até 3 dias de atraso e depois sobe. A do frete fica plana até 7 dias." legenda="Leia na horizontal quanto uma tarefa atrasou, sozinha. Na vertical, quando a loja abre. A folga é o comprimento do trecho plano. Passado o joelho, um dia custa um dia em qualquer das três."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M60 26V210H384" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="52" y="187" font-size="15" fill="#a9b7c6" text-anchor="end">21</text><text x="52" y="133" font-size="15" fill="#a9b7c6" text-anchor="end">24</text><text x="52" y="79" font-size="15" fill="#a9b7c6" text-anchor="end">27</text><text x="60" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="174" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="326" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><path d="M60 182L364 38" stroke="#facc15" stroke-width="4"/><path d="M60 182H174L364 92" fill="none" stroke="#6aaeff" stroke-width="4" stroke-dasharray="11 5"/><path d="M174 182H326L364 164" fill="none" stroke="#f472b6" stroke-width="4" stroke-dasharray="3 5"/><text x="223.4" y="81.19999999999997" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">fotos</text><text x="307.0" y="147.8" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">telas</text><text x="257.6" y="174" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">frete</text><text x="60" y="18" font-size="15" fill="#a9b7c6" text-anchor="start">dia da abertura</text><text x="222" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">dias de atraso em uma só tarefa</text></svg>
```

O desenho mostra a forma geral. A data final responde a cada tarefa com um trecho plano e um trecho inclinado. A folga total é o comprimento do trecho plano. Nada de proporcional acontece no meio: meio atraso não dá meio prejuízo. Por isso a pergunta "quanto a tarefa atrasou?" tem pouca utilidade sozinha. A útil é "de que lado do joelho estamos?".

O custo da conta é baixo. Cada seta é visitada uma vez em cada passada, e o trabalho cresce em proporção ao número de tarefas mais o número de setas. Uma rede com 10 mil tarefas leva um piscar de olhos. Refazer a conta toda semana só é caro porque alguém precisa contar a verdade sobre as durações.

## Quando a duração é uma faixa, "crítico" vira uma chance
As durações do quadro são números únicos. Jussara sabe que não são certas. Ela pede a cada pessoa um mínimo, um valor mais comum e um máximo, tudo inventado para esta aula:

| Tarefa | Mínimo | Mais comum | Máximo |
|---|---|---|---|
| Cadastro | 4 | 5 | 8 |
| Frete | 6 | 8 | 14 |
| Fotos | 8 | 10 | 16 |
| Telas | 5 | 7 | 16 |
| Teste | 5 | 6 | 10 |

Os valores mais comuns são os mesmos do plano. O programa sorteia 20 mil projetos e anota quem foi a última tarefa a chegar ao teste.

```python rodar
import random

faixa = {
    "cadastro": (4, 5, 8),
    "frete": (6, 8, 14),
    "fotos": (8, 10, 16),
    "telas": (5, 7, 16),
    "teste": (5, 6, 10),
}


def sortear(vezes, semente=17):
    r = random.Random(semente)
    vence, datas = {"fotos": 0, "telas": 0, "frete": 0}, []
    for _ in range(vezes):
        d = {t: r.triangular(a, c, b) for t, (a, b, c) in faixa.items()}
        chega = {
            "fotos": d["cadastro"] + d["fotos"],
            "telas": d["cadastro"] + d["telas"],
            "frete": d["frete"],
        }
        ultima = max(chega, key=chega.get)
        vence[ultima] += 1
        datas.append(chega[ultima] + d["teste"])
    return vence, sorted(datas)


vence, datas = sortear(20_000)
n = len(datas)
for t, v in vence.items():
    print(f"{t} segurou a data em {v / n:.1%}")
print(f"data média: {sum(datas) / n:.1f}")
for alvo in (21, 24, 25, 28):
    print(alvo, f"{sum(x <= alvo for x in datas) / n:.0%}")
```

Três leituras, da mais visível à mais importante.

**O caminho planejado perdeu em um de cada quatro projetos.** As telas tinham folga 3 no papel e seguraram a data em 25% dos sorteios. O frete, com folga 7, quase nunca: 3 vezes em 20 mil. A folga do plano ordenou bem as tarefas e não disse o tamanho do risco.

**A data do plano era quase impossível.** O dia 21 foi cumprido em 5% dos projetos. Cada pessoa informou honestamente o valor mais comum. A soma dos valores mais comuns é que não é o resultado mais comum, porque todas as faixas têm mais espaço para o lado ruim.

**Trocar o valor mais comum pela média ainda não resolve tudo.** Com as médias de cada faixa, as duas passadas dão o dia 24. A média dos sorteios é 24,5. O meio dia que falta vem do encontro: o teste espera o maior de três números incertos, e a média do maior passa do maior das médias. Aqui o efeito é pequeno, porque um caminho domina. Ele cresce quando os caminhos têm tamanhos parecidos.

```svg alt="Três barras horizontais: fotos 75 por cento, telas 25 por cento e frete perto de zero, com as folgas 0, 3 e 7 do plano." legenda="Cada barra diz em quantos sorteios aquela tarefa foi a última a chegar ao teste. O plano dava folga 3 às telas e, mesmo assim, elas seguraram a data em um de cada quatro projetos. Durações inventadas."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="94" y="72" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">fotos</text><rect x="104" y="52" width="210" height="28" rx="4" fill="none" stroke="#4b5968" stroke-width="2"/><rect x="104" y="52" width="157" height="28" rx="4" fill="#facc15"/><text x="322" y="72" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">75%</text><text x="104" y="97" font-size="15" fill="#a9b7c6" text-anchor="start">folga no plano: 0</text><text x="94" y="128" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">telas</text><rect x="104" y="108" width="210" height="28" rx="4" fill="none" stroke="#4b5968" stroke-width="2"/><rect x="104" y="108" width="53" height="28" rx="4" fill="#6aaeff"/><text x="322" y="128" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">25%</text><text x="104" y="153" font-size="15" fill="#a9b7c6" text-anchor="start">folga no plano: 3</text><text x="94" y="184" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">frete</text><rect x="104" y="164" width="210" height="28" rx="4" fill="none" stroke="#4b5968" stroke-width="2"/><text x="322" y="184" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">~0%</text><text x="104" y="209" font-size="15" fill="#a9b7c6" text-anchor="start">folga no plano: 7</text><text x="200" y="26" font-size="16" fill="#a9b7c6" text-anchor="middle">quem segurou a data em 20.000 sorteios</text></svg>
```

A chance de uma tarefa estar no caminho mais longo tem nome na literatura: **índice de criticidade**. Bajis Dodin e Salah Elmaghraby o definem como a soma das chances de cada caminho que passa pela tarefa ser o mais longo. Em redes com durações aleatórias, calculá-lo não é imediato, e eles propuseram uma aproximação que ficou próxima da simulação em redes grandes [@dodin1985].

::: limite O que esse sorteio não sabe
Os números são inventados e as tarefas foram sorteadas de forma independente. Na vida real, a chuva atrasa as fotos **e** a visita aos produtores que alimenta o cadastro. Quando a mesma causa atinge várias tarefas, a data espalha mais. O sorteio também supõe que ninguém reage: nenhuma pessoa muda de tarefa quando o atraso aparece. Um projeto de verdade tem gente que conserta o plano no meio do caminho.
:::

O índice tem uma fraqueza que ajuda a escolher onde agir. Uma tarefa que está sempre no caminho e que dura sempre 1 dia tem índice 100% e quase nada a oferecer. Vigiar é uma coisa; investir é outra. Antes de pôr dinheiro, junte três perguntas: com que frequência ela segura a data, quanto a duração dela varia e quanto se consegue encurtar.

## Antes de confiar no caminho, confira a rede em oito perguntas
O cálculo é exato e obedece à rede que recebeu. Se faltar uma seta, ele devolve um caminho errado com a mesma segurança. As perguntas abaixo foram montadas a partir das verificações do guia do GAO para o caminho crítico e para a folga [@gao2015, p. 80-89 e 93-97]. A redação e a ordem são nossas.

1. Todo o trabalho está na rede, inclusive o que é feito por fornecedor, cliente e aprovação?
2. Toda tarefa, menos a primeira, espera alguém? Toda tarefa, menos a última, segura alguém?
3. O caminho vai de hoje até a entrega sem buraco? Um buraco costuma ser uma data imposta ou uma espera que ninguém nomeou.
4. Há datas fixas no meio? Quem as impôs, e o que acontece se forem retiradas?
5. Há esperas sem dono, do tipo "aguardar 10 dias"? Troque cada uma por uma tarefa com nome, como "análise do contrato pelo jurídico".
6. Alguma tarefa de acompanhamento, como "coordenar o projeto", aparece no caminho? Ela dura o que o projeto durar e não segura nada.
7. As folgas muito grandes fazem sentido para quem faz o trabalho?
8. Quem executa olha para o caminho e o reconhece? O guia pede que ele faça sentido para quem entende do assunto [@gao2015, p. 87].

Aplique à Girassol. A pergunta 1 acha uma falta: ninguém pôs na rede a aprovação dos preços pela diretoria. A pergunta 2 acha outra: o contrato de frete segura o teste, mas também deveria segurar a página de prazos de entrega, que faz parte das telas. Se essa seta existir, as telas deixam de poder começar no dia 5 por inteiro. Dez minutos de perguntas mudam a rede mais do que uma semana de ajuste nas durações.

## O que muda na segunda-feira de Jussara
Com essa segunda conta, Jussara troca o relatório. Em vez de uma lista de tarefas críticas, leva ao conselho três linhas:

1. Caminho de hoje: cadastro, fotos e teste, dia 21 se nada variar.
2. Quem pode assumir: telas, em cerca de um de cada quatro cenários das nossas faixas.
3. O que faria isso acontecer: Téo passar de 10 dias enquanto Nina termina em 10.

A terceira linha é a que alguém consegue usar. Ela transforma uma porcentagem em um sinal que dá para observar na quarta-feira. Quanto de margem pôr depois do teste, e com que regra de uso, é o assunto de [aula:buffer].

# linhas
## A maior soma é a menor data: a prova cabe em duas frases
Parece estranho que um problema de **mínimo** (a primeira data possível) tenha como resposta um **máximo** (o caminho mais longo). A prova mostra que os dois são a mesma coisa vista de lados opostos.

::: teorema A data mínima é o comprimento do caminho mais longo
Em uma rede sem voltas, com durações $d_t \ge 0$ e sem limite de pessoas, a menor data de término possível é igual ao comprimento do caminho mais longo.
:::

::: demonstracao
**Nenhuma agenda termina antes.** Pegue um caminho qualquer $t_1, t_2, \dots, t_k$. Em qualquer agenda válida, $t_2$ começa depois que $t_1$ acaba, $t_3$ depois que $t_2$ acaba, e assim por diante. Logo, o fim do projeto é pelo menos $d_{t_1} + \dots + d_{t_k}$. Como isso vale para todo caminho, vale para o mais longo.
**Existe uma agenda que termina ali.** Comece cada tarefa assim que todas as anteriores acabarem. O término é
$$ C_t = d_t + \max_{p \to t} C_p $$
com máximo zero para quem não espera ninguém. A tarefa $p$ que atinge o máximo é a que realmente segurou $t$. Ande para trás por essas tarefas até chegar a uma que não espera ninguém. O percurso é um caminho, e a soma das suas durações é $C_t$. Então a última tarefa a terminar acaba em uma data que é o comprimento de algum caminho, e essa data não passa do mais longo.
As duas partes juntas dão a igualdade.
:::

A segunda metade da prova é um método de investigação. Para achar o caminho crítico de um projeto real, pergunte à última tarefa: "quem chegou por último e segurou você?". Repita a pergunta para quem ela apontar. Em poucas conversas, o caminho aparece, mesmo sem programa nenhum.

A primeira metade é um **certificado**. Quem quiser provar ao conselho que a loja não abre antes do dia 21 não precisa mostrar todas as agendas possíveis. Mostra cadastro, fotos e teste. Enquanto essas três durações e essas duas setas forem verdadeiras, nenhuma agenda esperta termina antes. Discutir a data passa a ser discutir cinco fatos, e não a competência de quem planejou.

Esse par, uma solução de um lado e um certificado do outro, é o que a programação linear chama de dualidade. Foi por essa porta que Kelley entrou, com a conta de custo junto [@kelley1961].

## A folga é um limite exato para um atraso sozinho, e só para ele
::: teorema O preço de um atraso
Seja $T$ a data mínima e $F_t$ a folga total da tarefa $t$. Se só $t$ demora $\delta \ge 0$ dias a mais, a nova data é
$$ T' = T + \max(0,\ \delta - F_t) $$
:::

::: demonstracao
Chame de $q_t$ o comprimento do trecho mais longo que vem **depois** de $t$. O último dia em que $t$ pode acabar é $L_t = T - q_t$. Então $F_t = T - q_t - C_t$, e o caminho mais longo que passa por $t$ mede $C_t + q_t = T - F_t$.
Com o atraso, os caminhos que passam por $t$ crescem $\delta$, e o mais longo deles vai a $T - F_t + \delta$. Os outros não mudam e medem no máximo $T$.
Se $F_t > 0$, o caminho de comprimento $T$ não passa por $t$ e continua lá. A nova data é o maior entre $T$ e $T - F_t + \delta$. Se $F_t = 0$, o caminho que passa por $t$ mede $T + \delta$, e ele é o maior. Nos dois casos a fórmula vale.
:::

O enunciado tem uma palavra que as reuniões perdem: **só**. A folga de cada tarefa foi calculada com todas as outras no prazo.

::: exemplo Dois atrasos permitidos que juntos quebram a data
Volte às telas divididas em desenhar (3 dias) e programar (4 dias), com 3 dias de folga cada uma. Quem desenha atrasa 2: cabe. Quem programa atrasa 2: cabe. Os dois respeitaram a folga escrita ao lado do próprio nome. O caminho das telas foi de 12 para 16 dias, passou das fotos, que acabam no 15, e a loja abre no dia 22.
Ninguém mentiu e ninguém descumpriu o combinado. O erro estava em publicar a folga por tarefa sem dizer que era uma só.
:::

Isso muda a forma de publicar o quadro. Escreva a folga **no caminho**, e não na tarefa: "telas, desenhar e programar: 3 dias para as duas". A frase cabe em uma etiqueta e evita a briga.

Para encurtar, a fórmula se inverte, e aparece outro limite. Tirar dias de uma tarefa crítica só ajuda até o segundo caminho mais longo assumir. Nas fotos, esse limite é 3. Quem paga por 5 dias de aceleração ali compra 3 e joga fora 2.

## Pagar para encurtar é tratável quando o preço é proporcional, e intratável quando há pacotes
A pergunta original de Kelley era de dinheiro. Cada tarefa pode ser encurtada pagando. Qual é o jeito mais barato de cumprir um prazo?

A resposta depende da forma do preço. Se cada dia a menos custa sempre o mesmo, dentro de uma faixa, o problema tem algoritmo rápido. Fulkerson e Kelley o resolveram em 1961, como lembra Ola Svensson, da Escola Politécnica Federal de Lausanne [@svensson2012, p. 2]. Se o preço vem em pacotes ("contratar a segunda equipe: 4 dias a menos por 9 mil"), a situação muda. A versão com opções discretas é NP-difícil em sentido forte [@daboul2022, p. 2]. Em palavras comuns: não se conhece método que resolva todos os casos grandes em tempo razoável, e há fortes motivos para achar que ele não existe.

A pesquisa recente mede o tamanho da dificuldade. Siad Daboul, Stephan Held e Jens Vygen, da Universidade de Bonn, mostraram que com cadeias de até duas tarefas o problema continua tratável. Com três, já é difícil. Para cadeias de até $d$ tarefas, eles têm um método rápido que gasta no máximo $d/2$ vezes o mínimo, e mostram que não se deve esperar muito mais do que isso [@daboul2022, p. 2-3]. Svensson já havia mostrado que, sob uma conjectura aceita por boa parte da área, nenhum fator constante serve para todas as redes [@svensson2012, p. 3].

Dois erros de bolso saem dessa teoria, e os dois aparecem em reuniões pequenas.

::: exemplo O mais barato que não compra nada
A tarefa A vem antes de B e de C, que correm lado a lado e duram o mesmo. Encurtar A em 1 dia custa 5. Encurtar B custa 3, e C também 3. As três são críticas. Quem escolhe "a crítica mais barata" paga 3 por B e não ganha nada, porque C continua segurando. Para ganhar um dia, ou se paga 5 em A, ou 6 em B **e** C juntas. O certo é A, a mais cara das três.
:::

::: exemplo O passo a passo que paga em dobro
É preciso ganhar 2 dias. A tarefa A vende 1 dia por 5. A tarefa E, no mesmo caminho, vende um pacote de 2 dias por 8. Quem resolve um dia de cada vez compra primeiro o de 5, porque é o menor gasto que rende um dia. Falta outro dia, e a única opção que resta é o pacote de 8. Total: 13. Quem olhou os dois dias juntos pagou 8.
:::

A saída para um projeto comum não é estudar algoritmos. É comparar **combinações** e não tarefas, e escrever a meta inteira antes de comprar o primeiro dia. Com dez opções, listar as combinações em uma planilha resolve. Com cem, vale um programa de otimização e alguém que saiba conferir o resultado.

## Quando uma pessoa entra na rede, a conta deixa de ser curta
No desafio da primeira passada, Nina ficou com as fotos e as telas. A solução foi desenhar uma seta entre elas. Repare no que aconteceu: a seta não existia no trabalho, e **alguém escolheu** o sentido. Fotos primeiro ou telas primeiro?

Para a Girassol, tanto faz: $5 + 10 + 7 + 6 = 28$ nos dois sentidos. Com muitas tarefas e poucas pessoas, cada par em disputa pede uma escolha dessas, e o número de combinações explode.

::: teorema Com duas pessoas, até sem setas a decisão é difícil
Decidir se um conjunto de tarefas independentes, com durações inteiras de soma $S$, cabe em $S/2$ dias com duas pessoas iguais, sem interromper tarefa, é o mesmo que decidir se os números podem ser divididos em dois grupos de soma igual.
:::

::: demonstracao
Se cabe, as duas pessoas têm juntas $S/2 + S/2 = S$ dias disponíveis, e o trabalho soma $S$. Ninguém ficou parado. As tarefas de cada pessoa somam $S/2$: são os dois grupos.
Se existem dois grupos de soma $S/2$, dê um a cada pessoa. Cada uma trabalha sem parar e acaba no dia $S/2$.
:::

Dividir números em dois grupos iguais é o **problema da partição**, um dos casos clássicos de problema difícil. A versão completa, com setas e várias equipes, é NP-difícil em sentido forte. Evgenii Goncharov, que publicou em 2025 um método novo para ela, resume a situação: métodos exatos só são viáveis em projetos pequenos, e nos grandes se usam regras aproximadas [@goncharov2025, p. 2].

Existe uma boa notícia. Duas contas de guardanapo cercam a resposta. Nenhuma agenda termina antes do caminho mais longo $K$. E nenhuma termina antes do trabalho total $W$ dividido por $m$ pessoas. Ronald Graham provou, em 1969, um resultado que limita o erro pelo outro lado.

::: teorema A regra "pegue a primeira tarefa pronta" perde menos do que o dobro
Com $m$ pessoas iguais, se ninguém fica parado enquanto há tarefa pronta, o término é menor do que o dobro da melhor data possível. Mais precisamente, é no máximo $2 - 1/m$ vezes ela.
:::

::: demonstracao
O argumento é de Graham [@graham1969, p. 419-420], dito aqui em palavras. Olhe a última tarefa a terminar. Se em algum momento antes dela alguém estava parado, por que ela não começou? Só pode ser porque alguma tarefa de que ela dependia ainda corria. Repita a pergunta para essa outra. Aparece uma cadeia de dependências que cobre **todos** os momentos em que alguém ficou parado.
Seja $D$ a melhor data. A cadeia é um caminho da rede e não passa de $D$. Enquanto ela corre, há no máximo $m-1$ pessoas paradas. O tempo parado total é, então, no máximo $(m-1)D$. O trabalho total é no máximo $mD$. Somando e dividindo por $m$:
$$ \text{término} \le \frac{mD + (m-1)D}{m} = \left(2 - \frac{1}{m}\right) D $$
:::

Para Jussara, isso vira uma regra de decisão. Se a agenda montada à mão está perto do maior entre $K$ e $W/m$, pare de otimizar. Se está longe, vale uma tarde de trabalho para reordenar. O teorema supõe pessoas iguais, e ninguém é igual a ninguém; quando só uma sabe fotografar, conte $W/m$ separado para ela.

## A rede proíbe voltas, e o trabalho as tem
A definição pede uma rede sem voltas. O teste da loja, porém, acha defeito, alguém conserta e o teste recomeça. Isso é uma volta, e o desenho não tem onde colocá-la.

A saída comum é desenhar o caso feliz: teste, 6 dias, uma vez só. Veja o que se perde. Suponha que cada rodada de teste falhe com chance de 30%, sempre a mesma, e que consertar leve 2 dias antes de testar de novo por mais 6. O número médio de repetições é $0{,}3 / 0{,}7 = 0{,}43$. Cada uma custa 8 dias. O teste dura, em média, $6 + 0{,}43 \times 8 \approx 9{,}4$ dias, e não 6. A loja ganhou mais de três dias de atraso médio que nenhuma caixa mostra, e eles caem no caminho crítico.

Há três jeitos honestos de lidar com isso. Desenhar a segunda rodada como tarefa provável, com a chance escrita. Usar na caixa a duração média já com as repetições, e dizer que é assim. Ou reconhecer que aquele trecho é descoberta, tirá-lo da rede e combinar um limite de tempo para ele. O que não funciona é deixar a volta fora do desenho e cobrar quem testa.

## O programa pode mostrar uma folga que não existe
Coloque Nina nas duas tarefas e peça ao programa que resolva o conflito. Ele põe as fotos do dia 5 ao 15 e as telas do 15 ao 22. A data nova, 28, está certa. Agora olhe a folga que ele mostra nas fotos. Pelas setas, só o teste espera por elas, e o teste começa no 22. O programa escreve: folga de 7 dias.

É falso. Se as fotos atrasarem 1 dia, Nina começa as telas 1 dia depois, e a loja atrasa 1 dia. A folga verdadeira é zero.

Essa diferença tem nome: **folga fantasma**. Kyunghwan Kim a definiu, na tese de doutorado que defendeu na Virginia Tech, como a distância entre a folga teórica e a real quando os recursos são limitados, e construiu um método que cria as setas que faltam [@kim2003]. Dezessete anos depois, na mesma universidade, Diana Franco Duran registrou que programas conhecidos continuavam a calcular as datas certas e a folga errada, porque ignoram a disputa pelo recurso [@franco2020].

O conserto não depende do programa. Toda vez que alguém resolver um conflito de pessoa, escreva a seta e o motivo: "telas depois das fotos: mesma pessoa". Se um dia outra pessoa assumir as telas, a seta sai junto com o motivo.

## A quem pertence a folga? A resposta é jurídica e muda quem paga
Em um contrato, a folga vale dinheiro. Suponha que uma empresa prometeu entregar no dia 100 e planejou acabar no 90. Os 10 dias de folga são dela, porque foi ela que se organizou? Ou são do projeto, e o cliente também pode gastá-los?

A Society of Construction Law, do Reino Unido, publicou um protocolo que virou referência em disputas de obra. A posição dele, quando o contrato não diz nada, é que a folga não serve com exclusividade a nenhum dos lados. Um atraso do cliente só dá direito a mais prazo se reduzir a folga do caminho abaixo de zero [@scl2017, p. 6 e 29].

A regra parece neutra e tem uma consequência dura, que o próprio protocolo reconhece. Se o cliente atrasa primeiro e consome a folga, um atraso posterior da empresa, que antes seria inofensivo, passa a gerar multa [@scl2017, p. 28].

```svg alt="Duas linhas do tempo. Nas duas o plano acabava no dia 90, o prazo é o dia 100 e a entrega sai no dia 108. Na primeira, o atraso de 10 dias da prefeitura vem antes do de 8 da empresa. Na segunda, a ordem se inverte." legenda="Os mesmos dois atrasos, em ordens diferentes. A linha tracejada é o prazo do contrato. Quem atrasa depois que a folga acabou é quem passa da linha. Caso fictício, com a leitura em que a folga serve a quem chegar primeiro."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="250" y="30" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">prazo: dia 100</text><text x="20" y="66" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">A prefeitura atrasa primeiro</text><rect x="140" y="80" width="107" height="32" rx="4" fill="#6aaeff"/><text x="193.0" y="102" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">prefeitura 10</text><rect x="250" y="80" width="85" height="32" rx="4" fill="#f472b6"/><text x="292.0" y="102" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">empresa 8</text><rect x="30" y="80" width="107" height="32" rx="4" fill="#334155"/><text x="85" y="102" font-size="15" fill="#e6edf3" text-anchor="middle">plano: 90</text><path d="M250 40V118M250 112V119" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="380" y="136" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">empresa responde por 8 dias</text><text x="20" y="174" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">A empresa atrasa primeiro</text><rect x="140" y="188" width="85" height="32" rx="4" fill="#f472b6"/><text x="182.0" y="210" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">empresa 8</text><rect x="228" y="188" width="107" height="32" rx="4" fill="#6aaeff"/><text x="281.0" y="210" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">prefeitura 10</text><rect x="30" y="188" width="107" height="32" rx="4" fill="#334155"/><text x="85" y="210" font-size="15" fill="#e6edf3" text-anchor="middle">plano: 90</text><path d="M250 160V187M250 220V227" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="380" y="244" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">prefeitura responde por 8 dias</text><text x="200" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle">os dois casos terminam no dia 108</text></svg>
```

Os dois casos do desenho têm os mesmos atrasos e o mesmo dia de entrega. Muda a ordem, e muda quem responde. Quem quiser evitar isso escreve no contrato. O protocolo recomenda tratar do assunto antes de assinar, observa que a palavra folga quase nunca aparece nos modelos de contrato e sugere que a empresa registre no cronograma, como tarefa própria, o tempo que reservou para os seus riscos [@scl2017, p. 28-29].

Há um segundo problema, o dos **atrasos concorrentes**. Os dois lados atrasam no mesmo período, e cada um aponta para o outro. Para o protocolo, só existe concorrência se os dois eventos atingem o caminho crítico. Se um deles acontece dentro da folga criada pelo outro, não causou nada. O texto admite que há duas visões jurídicas rivais e escolhe uma [@scl2017, p. 30-31]. O caminho crítico, aqui, deixa de ser ferramenta de planejamento e vira teoria da causa.

**No Brasil**, a lei de licitações e contratos trata de prazo sem usar essa linguagem. Em caso de impedimento, paralisação ou suspensão do contrato, o cronograma é prorrogado automaticamente pelo tempo correspondente, com registro por apostila (Lei 14.133, de 2021, art. 115, § 5º). A mesma lei define a matriz de riscos como a cláusula que distribui os riscos e as responsabilidades entre as partes (art. 6º, inciso XXVII) [@lei14133]. O texto não diz se um impedimento que atinge só uma tarefa com folga prorroga o prazo inteiro. Essa pergunta é desta aula, e a resposta depende do contrato, da matriz e de quem julga. A matriz é o lugar para escrever a regra da folga antes que ela seja necessária.

Nada disso é aconselhamento jurídico. Diante de uma disputa real, procure uma advogada ou um advogado que trabalhe com contratos de obra ou de tecnologia, e leve o histórico dos cronogramas, e não só o último.

# quebre
## Uma ferrovia de bilhões chamou de caminho crítico um plano que não era
O erro da primeira passada foi vigiar um caminho antigo. O caso documentado mais instrutivo é pior: apresentar como caminho crítico um plano que nunca foi calculado a partir das dependências.

A linha Crossrail, hoje Elizabeth, cruza Londres de leste a oeste, com cerca de 26 milhas de túneis e 10 estações novas. Desde 2010 havia uma data fixa: dezembro de 2018. Em agosto de 2018, a quatro meses do prazo, a empresa responsável anunciou que não conseguiria. O National Audit Office, órgão que audita as contas públicas do Reino Unido, investigou e publicou o relatório em maio de 2019 [@nao2019, p. 6-7].

O que os auditores acharam sobre o cronograma cabe em quatro fatos.

- O plano que guiou a obra a partir de 2015 era um conjunto de planos mais ou menos separados, um para cada parte. Não mostrava as dependências entre projetos e contratos [@nao2019, p. 27].
- Ele foi pensado para fazer os fornecedores andarem mais depressa, e foi apresentado como o caminho crítico do programa [@nao2019, p. 27].
- A cada atualização, em 2016, 2017 e 2018, as metas ficaram mais apertadas, e o avanço real se afastou delas logo depois. O ritmo suposto tinha pouca semelhança com o ritmo que as empreiteiras já haviam mostrado [@nao2019, p. 27].
- Em fevereiro de 2018, a direção do programa disse aos patrocinadores que aquele plano sempre fora ambicioso e que, se os programas das principais empreiteiras fossem somados, a obra acabaria em 2020 [@nao2019, p. 27].

O último fato é o mais revelador. A informação certa existia e foi dita em uma reunião formal, seis meses antes do anúncio. O documento oficial continuou com a outra data.

A causa não foi falta de método. Um plano pode ter duas funções: **pressionar** e **prever**. As duas são legítimas. O relatório reconhece que pressionar fornecedores é útil e compreensível. O problema foi não haver, ao lado do plano ambicioso, um plano realista e integrado. Sem ele, a empresa não tinha como escolher a sequência mais econômica nem decidir a data de abertura [@nao2019, p. 27]. Um caminho crítico calculado com durações de desejo descreve o desejo.

Os custos acompanharam. As mudanças de projeto e de cronograma dos contratos somaram cerca de 2,5 bilhões de libras entre 2013 e 2018 [@nao2019, p. 7]. Havia 36 contratos principais, e a empresa central assumiu o risco das passagens de um para o outro. Quando uma estação atrasava, quem esperava por ela tinha de ser compensado.

::: limite O que este caso não prova
O relatório foi escrito depois do fato, com base em documentos e entrevistas, e declara que não pretende apontar culpados. Um caso só não mede com que frequência isso acontece. Também não sabemos o que teria ocorrido com um plano integrado desde 2015: a obra era difícil de qualquer jeito, e parte do atraso poderia existir com o melhor dos cronogramas.
:::

## A lista de tarefas favoritas esconde a que vai atrasar
O mesmo padrão aparece em escala menor e com outro disfarce. Um programa de modernização do serviço de imigração dos Estados Unidos tinha 18 cronogramas separados. Para facilitar os relatórios, a equipe montou uma ferramenta de alto nível com tarefas escolhidas de cada um. A direção se preocupou com um detalhe: as informações do resumo não batiam com as dos cronogramas de origem. E, nos dois cronogramas que os auditores examinaram, faltavam ligações em mais de 60% das tarefas restantes de um e em 40% das do outro. Nenhum dos dois tinha um caminho crítico válido [@gao2015, p. 86].

O guia do GAO tira daí uma regra: não escolha de antemão as tarefas que vão para o resumo. Tarefas importantes por custo ou escopo não são, por isso, as que seguram a data, e quem só acompanha as favoritas deixa de ver as que passaram a mandar [@gao2015, p. 85]. O resumo tem de ser **calculado** a partir do detalhe.

Há um teste rápido para qualquer resumo que chegue à sua mesa. Escolha uma tarefa que não está nele e pergunte: "se esta atrasar um mês, o resumo muda?". Se a resposta for "não sei", o resumo é uma vitrine.

## Trabalhar mais depressa e ter mais gente podem adiar o fim
A intuição diz que encurtar tarefas ou somar pessoas nunca piora a data. Na rede sem limite de gente, a intuição está certa: a fórmula do atraso, lida ao contrário, só desce. Com pessoas limitadas e uma regra fixa de "pegue a primeira tarefa pronta da lista", ela falha.

O exemplo é de Graham, com nove tarefas [@graham1969, p. 416-419]. A tarefa 9 é a mais longa, 9 dias, e espera só a tarefa 1. As tarefas 5 a 8 esperam a 4. A regra não muda entre os três casos.

```python rodar
import heapq

dura = {1: 3, 2: 2, 3: 2, 4: 2, 5: 4, 6: 4, 7: 4, 8: 4, 9: 9}
antes = {5: [4], 6: [4], 7: [4], 8: [4], 9: [1]}


def agenda(pessoas, dura):
    fila, ativas, prontas = list(dura), [], set()
    livres, agora = pessoas, 0
    while fila or ativas:
        for t in list(fila):
            pode = set(antes.get(t, [])) <= prontas
            if livres and pode:
                heapq.heappush(ativas, (agora + dura[t], t))
                fila.remove(t)
                livres -= 1
        agora = ativas[0][0]
        while ativas and ativas[0][0] == agora:
            prontas.add(heapq.heappop(ativas)[1])
            livres += 1
    return agora


menores = {t: d - 1 for t, d in dura.items()}
print("3 pessoas, durações originais:", agenda(3, dura))
print("3 pessoas, 1 dia a menos em tudo:", agenda(3, menores))
print("4 pessoas, durações originais:", agenda(4, dura))
```

Com três pessoas, o trabalho acaba no dia 12. Encurte **todas** as tarefas em 1 dia, e ele acaba no 13. Mantenha as durações e contrate uma quarta pessoa, e ele acaba no 15.

```svg alt="Dois quadros de três pessoas e nove tarefas. No de cima, tudo acaba no dia 12. No de baixo, com cada tarefa um dia mais curta, acaba no dia 13, porque a tarefa 9 começa mais tarde." legenda="Cada faixa é uma pessoa e cada número é uma tarefa. Em cima, a tarefa 9 começa no dia 3. Embaixo, as três pessoas pegaram tarefas curtas no dia 2, e a 9, que é a mais longa, só começou no dia 5. Exemplo de Graham."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="20" y="30" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Durações originais</text><rect x="40" y="44" width="264" height="26" fill="#1d2733"/><rect x="41" y="44" width="64" height="26" rx="3" fill="#facc15"/><text x="73.0" y="63" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><rect x="107" y="44" width="196" height="26" rx="3" fill="#facc15"/><text x="205.0" y="63" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">9</text><rect x="40" y="76" width="264" height="26" fill="#1d2733"/><rect x="41" y="76" width="42" height="26" rx="3" fill="#6aaeff"/><text x="62.0" y="95" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><rect x="85" y="76" width="42" height="26" rx="3" fill="#6aaeff"/><text x="106.0" y="95" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">4</text><rect x="129" y="76" width="86" height="26" rx="3" fill="#6aaeff"/><text x="172.0" y="95" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">5</text><rect x="217" y="76" width="86" height="26" rx="3" fill="#6aaeff"/><text x="260.0" y="95" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">7</text><rect x="40" y="108" width="264" height="26" fill="#1d2733"/><rect x="41" y="108" width="42" height="26" rx="3" fill="#6aaeff"/><text x="62.0" y="127" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><rect x="129" y="108" width="86" height="26" rx="3" fill="#6aaeff"/><text x="172.0" y="127" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">6</text><rect x="217" y="108" width="86" height="26" rx="3" fill="#6aaeff"/><text x="260.0" y="127" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">8</text><path d="M304 38V140" stroke="#fb8b8b" stroke-width="3"/><text x="312" y="96" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">dia 12</text><text x="20" y="176" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Um dia a menos em cada tarefa</text><rect x="40" y="190" width="286" height="26" fill="#1d2733"/><rect x="41" y="190" width="42" height="26" rx="3" fill="#facc15"/><text x="62.0" y="209" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><rect x="85" y="190" width="64" height="26" rx="3" fill="#6aaeff"/><text x="117.0" y="209" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">5</text><rect x="151" y="190" width="64" height="26" rx="3" fill="#6aaeff"/><text x="183.0" y="209" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">8</text><rect x="40" y="222" width="286" height="26" fill="#1d2733"/><rect x="41" y="222" width="20" height="26" rx="3" fill="#6aaeff"/><text x="51.0" y="241" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><rect x="63" y="222" width="20" height="26" rx="3" fill="#6aaeff"/><text x="73.0" y="241" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">4</text><rect x="85" y="222" width="64" height="26" rx="3" fill="#6aaeff"/><text x="117.0" y="241" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">6</text><rect x="151" y="222" width="174" height="26" rx="3" fill="#facc15"/><text x="238.0" y="241" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">9</text><rect x="40" y="254" width="286" height="26" fill="#1d2733"/><rect x="41" y="254" width="20" height="26" rx="3" fill="#6aaeff"/><text x="51.0" y="273" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><rect x="85" y="254" width="64" height="26" rx="3" fill="#6aaeff"/><text x="117.0" y="273" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">7</text><path d="M326 184V286" stroke="#fb8b8b" stroke-width="3"/><text x="334" y="242" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">dia 13</text><text x="200" y="318" font-size="15" fill="#a9b7c6" text-anchor="middle">amarelo: a cadeia de 1 e 9; azul: as outras</text></svg>
```

O desenho mostra a causa. No plano original, quando a tarefa 1 terminou, havia alguém livre para pegar a 9. Com tudo mais curto, a tarefa 4 acabou no mesmo instante que a 1. As tarefas 5, 6 e 7 vinham antes na lista, e as três pessoas as pegaram. A tarefa longa, a única que não podia esperar, ficou para depois. Ninguém errou a regra. A regra é que não enxerga o caminho.

Graham também provou que o estrago tem limite. Pelo teorema da seção anterior, a mesma equipe não chega ao dobro. A lição prática está no conserto: ponha a tarefa 9 no começo da lista, e os três casos acabam nos dias 12, 10 e 12. Neste exemplo, a data volta a obedecer à intuição. Quem distribui trabalho por ordem de chegada, em uma equipe pequena com uma tarefa longa pendurada, está sujeito a isso. A prioridade precisa conhecer a rede.

Somar pessoas tem ainda o custo de ensinar e de coordenar, que o exemplo ignora de propósito. Ele é assunto de [aula:brooks].

## Exigir o método em contrato não mostrou obras mais pontuais
Se o caminho crítico ajuda, projetos obrigados a usá-lo deveriam atrasar menos. O departamento de transportes da Carolina do Sul, nos Estados Unidos, pediu a uma universidade que verificasse. A partir de 2007, ele passou a exigir o cronograma CPM nas obras de maior risco. Robert Mullen, Nathan Huynh e colegas compararam milhares de contratos antes e depois [@mullen2018, p. iv].

| Período | Obras | Sem CPM, passaram do prazo original | Com CPM, passaram do prazo original |
|---|---|---|---|
| Antes da exigência | 1.856 | 58,7% | 47,8% |
| Depois da exigência | 2.097 | 47,5% | 54,3% |

A diferença trocou de sinal. Antes, as obras com CPM atrasavam menos. Depois, atrasavam mais. Se a conta fosse feita com o prazo já ajustado por aditivos, a distância quase sumia: 16,1% contra 14,5% no segundo período. Separando por tipo, tamanho, duração e região, os autores não acharam padrão [@mullen2018, p. iv e 67-68].

Seria errado concluir que o método atrapalha. Depois de 2007, quem recebia a exigência eram justamente as obras mais arriscadas. É a mesma armadilha de comparar a mortalidade de quem foi internado com a de quem ficou em casa. A medicina chama isso de confusão por indicação: a razão que levou ao tratamento também leva ao resultado ruim.

Seria igualmente errado concluir que o método ajuda. Os autores listam explicações que não dependem do risco. Uma ferramenta de cronograma não ataca as causas do atraso. As durações usadas são números únicos. E a empreiteira pode estar tocando a obra com um cronograma diferente do que entregou [@mullen2018, p. 68].

Essa última hipótese tem apoio no próprio estudo. De 45 empreiteiras que responderam ao questionário, em 16 estados, três quartos disseram manter um cronograma de trabalho separado do contratual [@mullen2018, p. iii]. O caminho crítico que o cliente vigia pode ser de um documento que ninguém segue.

A medicina passou pela mesma dificuldade com os seus caminhos de cuidado. Rotter e colegas partiram de 260 estudos que tratavam de fato do assunto, e só 27 tinham desenho confiável. A maioria dos descartados comparava o antes e o depois, sem grupo de controle, e esse tipo de estudo tende a exagerar o efeito [@rotter2012, p. 1 e 5]. Quando alguém disser "adotamos o caminho crítico e o prazo melhorou", faça a pergunta que eles fizeram: melhorou em comparação com quem?

## Quem usa gosta, e a pesquisa sobre gostar tem limites
Hylton Olivieri e colegas perguntaram a 532 profissionais da construção, sendo 168 do Brasil, como usam três formas de planejar: o CPM, o planejamento colaborativo conhecido como Last Planner e os métodos por local da obra. O CPM é o mais usado, por 71%, e 79% de quem o usa faz análise do caminho crítico com frequência [@olivieri2019, p. 14-17 do manuscrito].

O contraste aparece nas tarefas do dia. Sobre a análise do que pode impedir o trabalho da semana, 65% de quem usa o Last Planner a avaliou bem, contra 46% de quem usa CPM. Os autores esperavam que o CPM se destacasse em atrasos e disputas, e essa hipótese não se confirmou: o Last Planner foi mais associado à redução de atrasos e de brigas [@olivieri2019, p. 21-23 do manuscrito].

O estudo tem limites que os autores declaram. A amostra foi reunida por redes profissionais e sociais, sem sorteio. As respostas são opiniões. E quem escolhe um método costuma gostar dele. O que se pode levar é modesto: o caminho crítico responde "o que segura a data?", e outra conversa precisa responder "o que falta para a tarefa de amanhã poder começar?". Quem usa só a primeira pergunta deixa a segunda sem dono.

## Em redes grandes, o atraso entra por portas que não estavam na lista
Duas pesquisas com dados de obras reais discutem se olhar o caminho crítico é suficiente quando a rede tem milhares de tarefas.

Alexei Vazquez e colegas estudaram 77 projetos de construção, com 323 cronogramas de 100 a 16 mil tarefas. Quanto maior a rede, menor a **fração** de tarefas no caminho crítico, com um expoente de cerca de −0,79 [@vazquez2023]. Traduzindo: quando a rede fica dez vezes maior, a fração cai para uns 16% do que era. O número de tarefas críticas até cresce, umas 1,6 vez, mas some no meio das outras. Eles também mediram em quantas tarefas o atraso passou da folga total. O resultado não acompanhou o tamanho do caminho crítico. Acompanhou a densidade das ligações e a chance de cada ligação passar o atraso adiante.

Marc Santolini, Christos Ellinas e Christos Nicolaides examinaram 14 projetos de engenharia. Um desvio em uma tarefa se associava a desvios em tarefas até quatro passos adiante. Nos projetos com pior desempenho, os maiores desvios estavam em tarefas com grande **alcance**, isto é, com muita coisa pendurada depois delas [@santolini2021].

::: debate O caminho crítico morreu?
Vazquez e colegas concluem que o caminho crítico tem aplicação limitada em projetos grandes e que o atraso é propriedade da rede inteira.
A leitura desta aula é mais estreita. A data final continua sendo o comprimento do caminho mais longo: isso é um teorema, e nenhum dado o derruba. O que os dados derrubam é a **lista fixa**. Se uma tarefa atrasou mais do que a sua folga, um caminho que passa por ela ficou mais longo do que o antigo. Ela entrou no caminho. A lista do primeiro dia é que não a tinha.
Há cautelas. Os dois estudos têm autores que trabalham na mesma empresa do ramo de projetos, e um dos artigos declara que ela pagou o salário de um deles. A medida usada foi a fração de tarefas atrasadas, e não os dias de atraso do projeto. E associação entre vizinhas pode vir de uma causa comum, como a mesma equipe, sem que uma tenha passado o atraso à outra.
:::

Para o dia a dia, os dois estudos sugerem um segundo olhar barato. Ao lado da folga, conte quantas tarefas dependem de cada uma, direta ou indiretamente. Uma tarefa com folga 3 e quarenta dependentes merece mais conversa do que uma com folga 3 e nenhum.

## Ser crítico tem um preço, e ele cai sobre pessoas
O quadro diz "folga zero". Quem lê ouve "a culpa vai ser sua". A cooperativa pôs o nome de Nina ao lado das fotos, e a partir desse dia toda chuva virou uma falha dela.

Três efeitos merecem vigilância. São inferências desta aula a partir da estrutura do método, e não resultados de um estudo que tenhamos encontrado.

**A pressão se concentra em quem já não tem margem.** Quem está no caminho recebe as ligações, as horas extras e as perguntas. O descanso dessa pessoa também sustenta a data, e raramente aparece no quadro.

**Quem tem folga é tratado como quem trabalha menos.** Téo tem 3 dias de sobra porque outra tarefa demora mais, e não porque produz pouco. Folga é posição na rede, e não medida de esforço.

**A informação piora.** Se avisar que a tarefa cresceu significa virar o centro da próxima reunião, a pessoa avisa tarde. O caminho crítico depende de durações honestas, e a forma de usá-lo pode destruí-las.

O cuidado cabe em três combinados. O quadro mostra tarefas, e o nome aparece como contato. A primeira pergunta para quem está no caminho é "do que você precisa?". E quem avisa cedo que a folga acabou recebe agradecimento em público, porque deu ao grupo os dias que ainda restavam.

No Brasil, olhar apenas para o caminho de execução deixa de fora boa parte do que para uma obra pública. O Tribunal de Contas da União analisou 38.412 contratos com recursos federais e classificou 14.403 como paralisados ou inacabados, 37,5% do total [@tcu2019, p. 8]. Entre as obras paradas do programa de aceleração do crescimento, o motivo mais comum foi técnico, em 47% dos casos, e as visitas encontraram problemas que começavam antes da obra, no projeto básico [@tcu2019, p. 23]. André Brasil de Carvalho, em tese de doutorado na Universidade Federal do Pará, reuniu doze causas frequentes de atraso em quatro grupos: suprimentos, mão de obra, gestão do projeto e tempo, no sentido de clima [@carvalho2023, p. 8]. Um caminho crítico que começa no primeiro dia de obra já nasceu tarde. Ponha na rede o projeto, a licença, a compra e a aprovação.

## A seta que ninguém quis desenhar
Um hospital veterinário fictício vai abrir uma sala de imagem. Dirce coordena e desenhou a rede na parede. A obra elétrica leva 12 dias. A compra do aparelho tem o pedido, de 2 dias, e a entrega, de 10. Depois das duas vêm a instalação, de 4, e o treino, de 3. Os dois caminhos empatam em 12, e a sala abre no dia 19.

Gaspar, da obra, olha o quadro e marca trabalho para dois sábados. "Se a elétrica é crítica, a gente aperta."

A estagiária, copiando a rede para o arquivo, faz a pergunta: "entre o pedido e a entrega, quem assina?". Silêncio. Todo mundo ali sabe. Quem assina é Eunice, a diretora clínica. As cinco últimas compras esperaram a assinatura dela por 6, 9, 11, 8 e 11 dias. A média é 9.

Com a espera no lugar, a compra leva 21 dias, e a sala abre no **dia 28**. A elétrica tem 9 dias de folga. Os sábados de Gaspar não compram nada. O caminho crítico passa pela mesa da diretora, e o quadro da parede tinha escondido isso com um traço curto, sem número.

### Por que ninguém disse
As razões aparecem no corredor, e todas são decentes. Dirce achou que Eunice já sabia. O comprador não quis parecer que cobrava a chefe. Gaspar supôs que assinatura não é tarefa. E Eunice opera animais três dias por semana: assina à noite, quando chega em casa.

Frances Milliken, Elizabeth Morrison e Patricia Hewlin entrevistaram 40 pessoas empregadas. A maioria já tinha deixado de levar uma preocupação à chefia. O motivo mais citado foi o medo de ser malvista e estragar relações [@milliken2003]. Já James Detert e Amy Edmondson acharam algo mais fundo: regras que as pessoas carregam sem examinar, sobre quando falar é arriscado, e que ajudam a explicar o silêncio no trabalho [@detert2011]. Lemos os dois resumos.

Juntos, eles dividem o problema de Dirce em dois. Pode ser que falar custe caro ali. E pode ser que ninguém tenha testado há anos. **Só uma conversa separa um caso do outro**, e ela pode ser desenhada para custar pouco. Quando a espera é por outro time, e não por quem manda, veja a cena de [aula:dependencia].

### Três jeitos de desenhar a mesma espera
| No quadro | O que protege | O que estraga |
|---|---|---|
| "Processo de compra: 21 dias" | Ninguém se expõe | A espera some outra vez dentro de uma caixa, e Gaspar continua nos sábados |
| "Eunice: 9 dias", na parede, sem aviso | A verdade fica à vista | A diretora se descobre em público, e a próxima verdade não chega à parede |
| "Decisão de compra: 9 dias", mostrada a ela antes | A rede fica certa, e ela pode agir | Exige que Dirce vá sozinha a uma sala em que ninguém foi |

Dirce vai, com a folha dobrada. "Doutora, achei 9 dias que ninguém tinha contado. São os que a compra espera pela decisão. Não é reclamação: a senhora assina à noite porque de dia está operando. Se a espera cair para 3, a sala abre no dia 22, e não no 28. O que a senhora prefere: meia hora fixa às quartas, ou alguém que assine até um valor?"

Eunice leva um tempo olhando os cinco números. A primeira pergunta é defensiva: "quem mais viu isto?". Dirce responde a verdade: "a equipe sabe. Eu quis que a senhora visse antes de ir para a parede". A segunda já é outra: "até que valor seria?".

**O preço da escolha.** Eunice delegou compras até um teto, e no segundo mês alguém comprou um suporte errado. Ela lembrou a Dirce, sem sorrir, de quem tinha sido a ideia. O pessoal do financeiro perdeu o hábito de pedir "só uma assinatura" no corredor. E Gaspar já tinha gasto um sábado da equipe.

::: exercicio Desenhe a espera
Escolha um projeto seu e procure uma espera que esteja fora da rede, de preferência a de alguém com mais poder do que você. Escreva o nome neutro da tarefa, de onde veio o número e a conversa com a pessoa, em até cinco frases, com duas saídas para ela escolher. Diga também o que faria se a conversa não fosse segura.
:::
::: solucao
Nome: "decisão sobre o contrato: 7 dias". Origem: as quatro últimas levaram 5, 8, 7 e 8. Conversa: "Medi quanto cada etapa espera, e uma delas é a decisão do contrato. Quero que você veja antes dos outros. Se ela cair para 2 dias, ganhamos uma semana. Prefere um horário fixo ou um valor até o qual a equipe decide?". Se não for segura: levar só o número agregado, junto com outras esperas, por alguém que tenha a confiança da pessoa, ou registrar a etapa como suposição do plano.

**Correção, de 0 a 5.** A tarefa descreve uma decisão, e não um defeito de alguém (1). O número vem de casos contados (1). A pessoa vê antes dos demais (1). Há duas saídas reais, e a data que cada uma compra (1). Tem um plano para quando falar é arriscado (1).
:::

**Um degrau acima.** Quem é principal passa os olhos pelas setas à procura das que chegam a quem manda, porque são as que a equipe desenha sem número. Uma diretora faz a pergunta antes da estagiária: "qual parte deste quadro espera por mim?". Os 9 dias de Eunice nunca foram segredo. O que ela criou, sem uma palavra dura, foi uma equipe que achou mais confortável trabalhar no sábado do que contar a ela.

# agora
## Do quadro no papel à disputa sem resposta única
Os exercícios sobem de dificuldade. Faça cada um no papel antes de abrir a solução. O desafio da primeira passada, com Nina nas duas tarefas, continua valendo como aquecimento.

::: exercicio Duas passadas e um dinheiro mal gasto
Uma escola prepara a feira de ciências. As tarefas, com dias e esperas, são: A, tema, 4 dias; B, convites, 6 dias, depois de A; C, compra de material, 3 dias, depois de A; D, inscrições, 5 dias, depois de B; E, experimentos, 9 dias, depois de C; F, montagem, 2 dias, depois de D e de E.
a) Em que dia a feira fica pronta, e qual é a folga de cada tarefa?
b) A direção oferece dinheiro para encurtar os experimentos em 3 dias. Quantos dias a feira ganha?
c) Que pergunta você faria antes de aceitar?
:::

::: solucao
a) Para a frente: A acaba no 4, B no 10, C no 7, D no 15, E no 16, F no 18. A feira fica pronta no dia 18. Para trás: E e D podem acabar até o 16. E tem folga 0; D, folga 1. B pode acabar até o 11: folga 1. C pode acabar até o 7: folga 0. A tem folga 0. Caminho crítico: A, C, E, F.
b) Um dia. O caminho A, B, D, F mede $4 + 6 + 5 + 2 = 17$. Com E em 6 dias, o caminho antigo cai para 15, e o de 17 assume.
c) "O dinheiro pode ser dividido entre os experimentos e as inscrições?" Tirar 2 dias de E e 1 de B, ou de D, leva a feira ao dia 16. São os mesmos três dias comprados, e eles rendem 2 em vez de 1.
:::

::: exercicio A folga que duas pessoas gastaram
Na mesma feira, Beatriz cuida dos convites e Davi das inscrições. O quadro mostra "folga 1" para cada um. Os dois atrasam 1 dia e dizem que estavam autorizados. Em que dia a feira fica pronta? Reescreva a informação do quadro de modo que a confusão não se repita.
:::

::: solucao
O caminho A, B, D, F passa de 17 para 19 dias, e a feira fica pronta no dia 19, um dia depois do previsto. A folga total era 1 para o caminho todo.
Uma forma de escrever: "Convites e inscrições têm, juntos, 1 dia. Quem precisar dele avisa a outra pessoa antes de usar." A folga livre dos convites é 0, e a das inscrições é 1. Então Beatriz sempre afeta Davi, e Davi só afeta alguém se passar de 1 dia.
:::

::: exercicio Comprar dias na loja da Girassol
Preços inventados. Cadastro: 1 dia a menos por 900. Fotos: até 4 dias, por 400 cada. Telas: até 3 dias, por 300 cada. Teste: até 2 dias, por 800 cada. O frete não encurta. Qual é o gasto mínimo para abrir no dia 18? E no dia 17? Explique por que a segunda compra tem duas tarefas.
:::

::: solucao
**Dia 18:** 3 dias de fotos, 1.200. Nenhuma tarefa crítica é mais barata por dia, e o limite de 3 dias das fotos, antes que as telas assumam, ainda não foi passado.
**Dia 17:** depois de 3 dias de fotos, fotos e telas acabam juntas. O quarto dia pode vir de três lugares: teste por 800, cadastro por 900, ou fotos **e** telas juntas por $400 + 300 = 700$. A terceira é a mais barata. Total: 1.900.
Com dois caminhos críticos lado a lado, encurtar um só não muda nada. É preciso cortar os dois, ou uma tarefa que esteja em ambos. Conferimos todas as combinações por computador, e 1.900 é o mínimo.
A escada de preços é 400, 400, 400, 700 e 800 por dia. Ela só sobe. Cada dia ganho deixa mais caminhos empatados, e o seguinte custa mais. Use isso para negociar: "o primeiro dia é barato; o quinto custa o dobro".
:::

::: exercicio Três chegadas que não são independentes
Frete, fotos e telas têm, cada uma, 60% de chance de chegar até o dia combinado. Um colega multiplica e diz 22%. Entre que valores pode estar a chance real de as três chegarem? Dê uma história para cada extremo.
:::

::: solucao
A chance conjunta não passa da menor das três: 60%. E não fica abaixo de $0{,}6 + 0{,}6 + 0{,}6 - 2 = -0{,}2$, que vira zero, porque chance não é negativa. Então ela está entre 0% e 60%.
**Perto de 60%:** as três dependem da mesma coisa, como a liberação do dinheiro. Se ela sai, tudo chega; se não sai, nada chega.
**Perto de 0%:** as três disputam a mesma pessoa. Quando uma vai bem, é porque as outras foram deixadas de lado.
**22%** é o caso sem ligação nenhuma. Quem multiplica está afirmando independência, e deveria dizer isso em voz alta. Uma causa comum, aqui, **aumenta** a chance de cumprir o encontro; em uma sequência, ela espalha mais o total. O efeito da ligação depende do formato da rede.
:::

::: exercicio O índice de criticidade é um preço
Suponha durações aleatórias contínuas, de modo que dois caminhos nunca empatem. Encurte a tarefa $t$ em uma quantidade fixa e muito pequena $\varepsilon$, em todos os cenários. Mostre que a data média cai $\varepsilon$ vezes o índice de criticidade de $t$. Depois, explique por que a conta deixa de valer para reduções grandes.
:::

::: solucao
Fixe um cenário. A data é o maior comprimento entre os caminhos. Esse máximo é atingido por um só caminho, e existe uma distância positiva até o segundo.
Se $t$ está no caminho mais longo e $\varepsilon$ é menor do que essa distância, a data cai exatamente $\varepsilon$. Se $t$ não está, o caminho mais longo não muda, e a data não cai.
Ao tirar a média, a queda por unidade de $\varepsilon$ é 1 nos cenários em que $t$ é crítica e 0 nos outros, a menos dos cenários em que a distância é menor que $\varepsilon$. A chance desses últimos vai a zero quando $\varepsilon$ vai a zero, e neles a queda fica entre 0 e $\varepsilon$, então eles não pesam no limite. Logo,
$$ \lim_{\varepsilon \to 0} \frac{E[T] - E[T_\varepsilon]}{\varepsilon} = \Pr[t \text{ está no caminho mais longo}] $$
**Leitura:** o índice é o valor, em dias médios, de cada dia que se tira da tarefa. Um dia de aceleração que custa 400 em uma tarefa com índice 25% custa, na verdade, 1.600 por dia médio ganho.
**Reduções grandes:** conforme $t$ encolhe, ela deixa de ser crítica em mais cenários, e o ganho por dia diminui. Nas faixas da Girassol, uma redução minúscula nas fotos rende 0,75 dia por dia. Uma redução de 1 dia inteiro rende 0,70.
O argumento é nosso; a definição do índice é a de Dodin e Elmaghraby [@dodin1985].
:::

## Um caso de qualificação: 8 dias de atraso e três valores defensáveis
::: exercicio Quem responde pelos 8 dias?
O caso é fictício. A prefeitura de Vila Serena contratou a empresa Ateliê Norte para entregar um sistema de agendamento de consultas até o dia 100. O contrato prevê multa por dia de atraso e **não fala de folga**. A entrega saiu no dia 108.

O cronograma assinado tem quatro partes. A prefeitura entrega os dados antigos no dia 30, e a empresa leva 20 dias para migrá-los. Em paralelo, a empresa configura o sistema do dia 5 ao 45. Quando migração e configuração acabam, há 25 dias de teste e 15 de treinamento. Término planejado: dia 90.

O que aconteceu, segundo cada documento:

1. A prefeitura entregou os dados no dia 40. Os dois lados concordam.
2. A pessoa que configurava ficou 8 dias afastada. A configuração acabou no dia 53. Está no diário interno da empresa, que não avisou a prefeitura.
3. O teste levou 29 dias, e não 25. A empresa culpa "requisitos pouco claros". O registro de defeitos mostra erros de programação.
4. O treinamento começou 4 dias depois do fim do teste. A empresa diz que a sala prometida estava ocupada. A prefeitura diz que ofereceu outra, por mensagem, e que ninguém respondeu. A mensagem existe. Não se sabe se a outra sala servia.

Diga por quantos dias a empresa responde. Mostre a conta, as leituras possíveis e que informação decidiria entre elas.
:::

::: solucao
**Primeiro, a rede.** Plano: a migração acaba no $30 + 20 = 50$ e a configuração no 45, com 5 dias de folga. O teste vai ao 75 e o treinamento ao 90. Folga até o prazo do contrato: 10 dias.

**Passo a passo, com um evento por vez.**

| Evento | Término previsto | O que mudou |
|---|---|---|
| Plano assinado | 90 | sobram 10 dias até o prazo |
| Dados no dia 40 | 100 | a migração acaba no 60; a folga até o prazo acabou |
| Afastamento de 8 dias | 100 | a configuração acaba no 53, antes da migração: não segurou nada |
| Teste com 4 dias a mais | 104 | atraso da empresa, no caminho crítico |
| Sala, 4 dias | 108 | atraso em disputa, no caminho crítico |

**O afastamento é uma isca.** Ele parece grave e está no diário da própria empresa. Mas o atraso dos dados deu à configuração 10 dias a mais de folga, e 8 couberam. Ele não causou nenhum dia. Esconder o fato, porém, custa credibilidade em todo o resto.

**Leitura A, prazo do contrato.** Sem cláusula, a folga não é exclusiva de ninguém, como propõe o protocolo britânico [@scl2017, p. 6 e 29]. O atraso dos dados consumiu a folga e não passou do dia 100: não gera mais prazo. Depois disso, os 4 dias do teste são da empresa. A sala decide o resto. Se a falha foi da prefeitura, o prazo vai ao 104, e a empresa responde por **4 dias**. Se a outra sala servia, responde por **8 dias**.

**Leitura B, término planejado.** Se o contrato, os anexos ou o direito aplicável derem à empresa o tempo que a prefeitura lhe tirou, os 10 dias dos dados entram no prazo, que vai ao 110. A entrega no 108 está em dia: **zero**. Em contrato público brasileiro, a empresa pode sustentar que a falta dos dados foi um impedimento e pedir a prorrogação pelo tempo correspondente [@lei14133]. A prefeitura pode responder que só parte do trabalho parou. É uma questão jurídica em aberto neste caso.

**O que decidiria.** O texto exato da cláusula de prorrogação. A matriz de riscos, se houver. As atas em que a empresa avisou, ou não, sobre os dados. A capacidade e os equipamentos da outra sala. A versão do cronograma que os dois lados usavam no dia 40.

**Critérios de correção.**
- Recalcula a rede depois de cada evento, em ordem, e não só no fim: 25 pontos.
- Percebe que o afastamento não é crítico e explica por quê: 20 pontos.
- Apresenta pelo menos duas leituras da folga com a consequência de cada uma: 20 pontos.
- Separa fato aceito, fato em disputa e interpretação: 15 pontos.
- Diz que documento mudaria a resposta: 10 pontos.
- Reconhece o limite do próprio parecer e indica quem deve decidir: 10 pontos.
Uma resposta com um número só, mesmo que seja 4, perde metade dos pontos. O caso foi escrito para ter 0, 4 e 8 como valores defensáveis.
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Em equipes de software, com que frequência a tarefa que segurou a entrega estava na lista de tarefas vigiadas no começo?

**Método.** Escolha de 10 a 15 entregas já terminadas, em uma ou duas organizações. Para cada uma, recupere o plano inicial e a lista do que era acompanhado. Depois, reconstrua o caminho de trás para a frente, com a pergunta da demonstração: "quem chegou por último e segurou você?". Faça isso com duas pessoas que trabalharam na entrega, separadamente.

**Dado.** Proporção de entregas em que a última corrente continha ao menos uma tarefa fora da lista. Tipo de elo que faltava: tarefa, pessoa, aprovação ou fornecedor. Concordância entre as duas pessoas.

**Ameaças à validade.** Memória reconstruída depois do fato. Entregas canceladas, que somem da amostra. Medo de apontar colegas: garanta anonimato e pergunte por tarefas, e não por nomes. Peça autorização formal e siga as regras de ética em pesquisa da sua instituição.

**O que esperar.** Se quase todas as correntes estavam na lista, a vigilância comum funciona ali. Se metade não estava, o ganho está em recalcular, e não em cobrar mais.

# lembrar
## Quatro frases para levar
A data mínima é o caminho mais longo, e o próprio caminho é a prova dela.

A folga vale para um atraso sozinho e pertence ao caminho inteiro.

A lista de tarefas críticas envelhece; o cálculo, refeito, não.

A rede não enxerga pessoas até que alguém desenhe a seta.

## O que ainda se discute, e em que condição cada lado tem razão
**Vigiar o caminho ou vigiar a rede?** Vazquez e colegas dizem que o caminho perde utilidade quando a rede cresce [@vazquez2023]. O GAO continua a pôr o caminho no centro e pede atenção também ao que está quase crítico [@gao2015, p. 88]. Em uma rede de vinte tarefas, com um caminho bem mais longo que os outros, o GAO tem razão: dá para vigiar o caminho e o segundo colocado. Em uma rede de dez mil, com centenas de caminhos quase empatados, uma lista curta é ilusão de controle. O que decide é a distância entre o primeiro caminho e os seguintes, comparada com o quanto as durações variam.

**Um plano pode ser meta e previsão ao mesmo tempo?** O caso da Crossrail sugere que não. Quem defende metas apertadas diz que sem pressão o trabalho se espalha no tempo disponível. Os auditores não negam a pressão; pedem um segundo plano, realista, ao lado do primeiro [@nao2019, p. 27]. A separação entre os dois já apareceu em [aula:estimativa].

**A origem importa?** Se o CPM derivou do PERT, como sustentam Smith e colegas [@smith2020], a história de dois métodos com filosofias opostas, um para a indústria e outro para a pesquisa, fica mais fraca. Para quem usa, o efeito é pequeno. Para quem ensina, sai um conselho: não escolha entre eles pelo nome, e sim pelo que se sabe das durações.

**O método é neutro?** Nos contratos, ele decide quem paga. No quadro, ele decide quem é cobrado. A conta é a mesma para todo mundo; o uso, não.

## Três perguntas abertas e como atacar cada uma
::: aberto Dá para encurtar projetos com pacotes de preço de forma quase ótima?
**Por que está aberta:** Daboul, Held e Vygen têm um método que gasta no máximo $d/2$ vezes o mínimo, em cadeias de até $d$ tarefas. Eles mostram, sob conjecturas aceitas, que não se consegue menos de $(d+2)/4$. Entre os dois valores há um intervalo sem resposta [@daboul2022, p. 3].
**Método:** análise matemática para casos especiais; experimentos com redes de projetos reais, comparando o método com o ótimo calculado.
**Dado:** redes com cadeias curtas, comuns em equipes pequenas, e tabelas de preço verdadeiras.
**Ameaça:** redes sorteadas por computador podem ser mais fáceis ou mais difíceis do que as de verdade.
**O que mudaria a conclusão:** se, em redes reais, a escolha gulosa ficar a poucos por cento do ótimo, a dificuldade teórica pesa pouco na prática.
:::

::: aberto Que grupo de tarefas derruba o projeto quando falha junto?
**Por que está aberta:** Fei Wu, Erik Demeulemeester e Jannik Matuschke observam que os modelos costumam tratar atrasos como independentes, e que isso pode subestimar muito o pior caso. Eles propõem grupos de tarefas que atrasam pela mesma causa. Achar o pior conjunto de grupos é NP-difícil, até em situações simples [@wu2026, p. 1-3].
**Método:** em um projeto real, listar as causas comuns (uma fornecedora, uma pessoa, um ambiente de teste), marcar as tarefas atingidas por cada uma e recalcular a data com uma e com duas causas ativas.
**Dado:** registro de atrasos com a causa, em pelo menos vinte projetos parecidos.
**Ameaça:** a causa anotada costuma ser a que cria menos conflito.
**O que mudaria a conclusão:** se duas ou três causas explicarem quase todos os piores casos, vigiar causas rende mais do que vigiar tarefas.
:::

::: aberto Exigir o caminho crítico melhora a pontualidade?
**Por que está aberta:** o estudo da Carolina do Sul encontrou sinais opostos em dois períodos, e os próprios autores apontam que a exigência recai sobre as obras mais arriscadas [@mullen2018, p. 68].
**Método:** se a regra usa um corte, como o valor do contrato, comparar obras logo acima e logo abaixo dele. Outra saída é aproveitar a entrada em vigor em datas diferentes por região.
**Dado:** contratos públicos com valor, prazo original, aditivos e data de entrega. No Brasil, parte disso é aberta.
**Ameaça:** contratos podem ser divididos para ficar abaixo do corte. E "ter o cronograma" não quer dizer usá-lo.
**O que mudaria a conclusão:** um ganho claro perto do corte mostraria efeito do método; nenhum ganho mostraria que a exigência virou papel.
:::

## O que fazer na segunda-feira
Pegue o projeto que mais preocupa você e reserve quarenta minutos com quem faz o trabalho.

1. Comece pela última tarefa e pergunte: "quem você está esperando por último?". Ande para trás até chegar a algo que começa hoje.
2. Ao lado de cada tarefa, escreva **quem** a faz. Onde o mesmo nome aparece em duas tarefas paralelas, desenhe a seta e o motivo.
3. Some o caminho. Some o segundo mais longo. Escreva a diferença entre os dois em letras grandes: é quanto você pode ganhar antes de o problema mudar de lugar.
4. Conte as setas que chegam ao teste final. Se forem mais de três, pergunte a chance de **todas** chegarem.
5. Escreva a folga no caminho, com os nomes de quem a divide.
6. Marque o dia da próxima conta. Uma vez por semana, ou no momento em que alguém passar da folga.

Leve ao conselho esta frase pronta: "Hoje, quem segura a data é ___. Se ___ crescer mais de ___ dias, passa a ser ___. Para adiantar, o próximo dia custa ___."

## Quando não usar, e o que mudaria esta aula
Não use quando o trabalho é uma fila de itens parecidos e independentes. Nesse caso, prever pela vazão custa menos e erra menos, como mostra [aula:previsao]. Não use quando a próxima tarefa depende do que se vai descobrir na atual: a rede vai fingir uma certeza que não existe. E não use para cobrar uma pessoa.

Três coisas mudariam a conclusão. A primeira seria um estudo com sorteio, ou perto disso, mostrando que recalcular o caminho toda semana não muda o resultado. A segunda, evidência de que as equipes acham sozinhas, sem desenho, quem segura a data. A terceira, um programa de uso comum que calcule direito a folga com pessoas compartilhadas e tire de nós a obrigação de desenhar a seta. Até lá, vale a pergunta de Jussara: qual dessas tarefas segura a abertura?
