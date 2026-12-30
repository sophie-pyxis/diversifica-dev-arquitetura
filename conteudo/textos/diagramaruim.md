# ideia
## Um desenho falha de dois jeitos: ele engana ou deixa adivinhar
A primeira passada deu duas perguntas: as caixas estão no mesmo nível, e cada seta diz o que acontece? Falta explicar por que essas duas, e o que fica de fora delas.

Comece pelo que a parceira Lúcia fez com o desenho da Nova Trilha. Ela não o achou feio. Ela tirou conclusões dele e, onde não conseguiu, escreveu uma dúvida. Um diagrama é julgado pelo que a leitora conclui.

::: definicao Defeito de diagrama, nesta aula
Uma parte do desenho que leva uma pessoa cuidadosa, com a legenda na mão, a uma conclusão falsa sobre o sistema, ou que a deixa escolher entre duas ou mais conclusões sem dizer qual vale.
:::

A definição separa dois males. Um desenho que **engana** afirma algo falso: a seta aponta para o lado errado, a peça já saiu do ar. Um desenho que **deixa adivinhar** não afirma nada falso. A seta sem texto entre a Agenda e o Banco é verdadeira. Existe uma ligação ali. O defeito está em permitir que Lúcia leia "grava", "consulta" ou "apaga", e siga adiante achando que leu.

A definição também deixa coisas de fora. Cor antiga, fonte sem graça e caixa torta incomodam. Só viram defeito se mudarem a conclusão de alguém. Era o engano de Wagner: ele queria consertar o que o incomodava, e não o que confundia Lúcia.

## Cinco tipos de defeito, conhecidos desde os anos 1990
A engenharia de software estudou isso com outro nome. Guilherme Travassos, da COPPE/UFRJ, trabalhava com colegas da Universidade de Maryland em técnicas para revisar desenhos de projeto. Em 1999, eles adaptaram aos diagramas uma lista de cinco defeitos que já servia para revisar requisitos [@travassos1999, p. 4]. Os números de página são os do arquivo que os autores publicam. A coluna da direita é nossa, para diagramas de arquitetura.

| Tipo | O que acontece | Na arquitetura |
|---|---|---|
| Omissão | Falta algo necessário | A fila que existe e ninguém desenhou |
| Fato incorreto | O desenho contradiz a realidade | A seta invertida |
| Inconsistência | Duas partes discordam | "Agenda" em uma folha, "Serviço de visitas" na outra |
| Ambiguidade | Cabe mais de uma leitura | A seta sem texto, ou com "usa" |
| Informação estranha | Algo que não pertence ali | A função no meio dos contêineres |

A lista mostra onde a primeira passada mira. A seta muda é **ambiguidade**. O nível misturado é **informação estranha**, e também traz ambiguidade, porque a leitora não sabe se deve tratar a função como um serviço. Esses dois tipos se acham olhando o papel. **Omissão e fato incorreto, não.** Para achá-los é preciso comparar o desenho com outra coisa: o sistema, o contrato, a pessoa que opera. A seção "Quebre de propósito" traz dois acidentes investigados em que essa diferença pesou.

## Um desenho informal é o normal, e não o desvio
Um conselho antigo diz: use uma linguagem padronizada e o problema acaba. Vale ver o que as pessoas fazem.

Sebastian Baltes e Stephan Diehl perguntaram a 394 pessoas da área, em 2013, sobre o último esboço que tinham feito. Em 40% deles não havia nenhum elemento da UML, a linguagem padronizada mais conhecida. Só 9% usavam apenas UML. E 68% foram considerados informais por quem desenhou [@baltes2014, p. 7]. O mais importante vem depois: um terço dos esboços seria usado por um mês ou mais [@baltes2014, p. 6]. O desenho feito para uma conversa sobrevive à conversa.

É essa viagem que cria o defeito. Malvina Latifaj e colegas acompanharam arquitetos de uma grande fabricante europeia. Eles contam que o desenho rápido funciona no contexto em que nasceu e gera leituras erradas quando sai dele [@latifaj2026, p. 1]. O grupo separa dois problemas que costumam ser tratados como um só [@latifaj2026, p. 2-3]:

- **Ambiguidade de conceito.** As pessoas não combinaram o que é um "serviço", ou o que uma ligação quer dizer.
- **Variação de notação.** O conceito é claro, e cada time o desenha de um jeito.

A observação que vale guardar é deles também: um desenho pode ter aparência perfeitamente uniforme e a leitora continuar sem saber o que são aquelas caixas [@latifaj2026, p. 2]. Wagner propôs uma ferramenta nova. Ferramenta nova cura o segundo problema. O de Lúcia era o primeiro.

## Por que tanta coisa depende da seta
A seta é o sinal mais barato de um desenho. Um risco e uma ponta. Julie Heiser e Barbara Tversky mediram o que ela faz com a leitura. Deram a 67 estudantes o desenho de um freio, de uma bomba de bicicleta ou de um sistema de roldanas, com ou sem setas, e pediram uma descrição.

Sem setas, as pessoas descreveram **do que a coisa é feita**: 1,65 afirmação sobre estrutura, em média, contra 0,52 de quem viu setas. Com setas, descreveram **o que a coisa faz**: 2,24 afirmações sobre funcionamento, contra 1,26 [@heiser2006, p. 585]. São diferenças grandes, de 0,9 e 0,8 desvio-padrão, na nossa conta. Em um segundo experimento, 67% das pessoas que leram uma descrição de funcionamento puseram setas no próprio desenho. Entre as que leram uma descrição de estrutura, 16% [@heiser2006, p. 588].

Então uma seta não é um traço neutro. **Ela promete uma história.** Quando a história não vem escrita, a leitora inventa uma, porque foi isso que o sinal pediu.

E o sinal serve para histórias demais. As mesmas autoras lembram que uma seta pode indicar ordem, movimento, força ou causa, cada uma com uma palavra própria na língua, e todas com o mesmo risco no papel [@heiser2006, p. 583, 590]. Na arquitetura, a lista é outra: pede, grava, avisa, copia, depende de, foi feito por.

```svg alt="Duas caixas, Agenda e Banco, ligadas por uma seta com interrogação; embaixo, cinco verbos possíveis para a mesma seta" legenda="Leia a seta de cima como frase. Cada linha de baixo é uma continuação que a leitora pode inventar. O desenho não ajuda a escolher."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="20" y="16" width="110" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="75" y="44" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Agenda</text><rect x="270" y="16" width="110" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="325" y="44" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Banco</text><path d="M134 39H258" stroke="#a9b7c6" stroke-width="2.5"/><path d="M266 39l-10 -6v12z" fill="#a9b7c6"/><text x="200" y="30" font-size="20" fill="#facc15" text-anchor="middle" font-weight="700">?</text><text x="200" y="92" font-size="15" fill="#a9b7c6" text-anchor="middle">o mesmo risco pode querer dizer</text><path d="M60 115H122" stroke="#34d399" stroke-width="2.5"/><path d="M130 115l-10 -6v12z" fill="#34d399"/><text x="148" y="120" font-size="16" fill="#e6edf3" text-anchor="start">grava visita</text><path d="M60 143H122" stroke="#6aaeff" stroke-width="2.5"/><path d="M130 143l-10 -6v12z" fill="#6aaeff"/><text x="148" y="148" font-size="16" fill="#e6edf3" text-anchor="start">consulta visita</text><path d="M60 171H122" stroke="#fb8b8b" stroke-width="2.5"/><path d="M130 171l-10 -6v12z" fill="#fb8b8b"/><text x="148" y="176" font-size="16" fill="#e6edf3" text-anchor="start">apaga visita</text><path d="M60 199H122" stroke="#c084fc" stroke-width="2.5"/><path d="M130 199l-10 -6v12z" fill="#c084fc"/><text x="148" y="204" font-size="16" fill="#e6edf3" text-anchor="start">copia visitas</text><path d="M60 227H122" stroke="#f472b6" stroke-width="2.5"/><path d="M130 227l-10 -6v12z" fill="#f472b6"/><text x="148" y="232" font-size="16" fill="#e6edf3" text-anchor="start">avisa que mudou</text></svg>
```

## Nível é uma relação entre as caixas, e não uma etiqueta
"Contêiner" parece uma qualidade da caixa, como "azul". Veja a Nova Trilha de novo. O Cálculo de rota está **dentro** da Agenda. O desenho põe os dois lado a lado, ligados por uma seta, como se fossem vizinhos.

É essa a forma mais grave de misturar níveis: uma caixa e um pedaço dela, desenhados como duas coisas. A leitora soma duas onde só há uma. Conta dois times, duas máquinas, duas faturas.

Há uma forma mais leve. A função de um serviço aparece sozinha, sem o serviço dela por perto. Ninguém conta em dobro, e mesmo assim a comparação engana, porque um tijolo ficou do tamanho de uma casa. Em "Linha a linha" essa diferença vira uma regra que se confere.

## O que fica com as aulas vizinhas
Escolher o nível pela pergunta é de [aula:c4]. O que entra em cada diagrama está em [aula:c4ctx], [aula:c4cont] e [aula:c4comp]. Distinguir chamada, evento e carga pelo traço é de [aula:assincc4]. Linhas cruzadas e posição das caixas são de [aula:cruzamentos], e forma, cor e ícone, de [aula:notacao]. O que cada público quer ver está em [aula:visoes]. Decidir o que o desenho deve provar é a aula seguinte, [aula:umponto]. Aqui ficam **achar o defeito e consertá-lo** em um desenho que já existe.

# imagine
## O mapa do parque acerta no zoom e engana na culpa
**Onde acerta.** Placa de cidade ao lado de placa de banco de praça é nível misturado, e a trilha sem nome é a seta muda. Nos dois casos, cada pedaço está certo e o conjunto não leva ninguém a lugar nenhum.

**Onde engana.** No parque, a pessoa perdida percebe que está perdida. Diante de um diagrama, raramente. Ela completa a trilha sem nome com o que lhe parece provável e continua andando, confiante. O engano aparece semanas depois, em um código que chama a peça errada.

**O que esconde.** O parque está ali fora, e qualquer pessoa pode andar até a placa e conferir. O sistema da cooperativa não se vê da janela. Quem lê o desenho muitas vezes não tem outro acesso a ele. Por isso um diagrama ruim causa mais dano a quem está mais longe: a parceira, a auditora, a pessoa que entrou ontem.

# preveja
## Prevemos que quem desenhou é a pior pessoa para revisar
A história da mesa parece provar: Wagner não via o que faltava. A pesquisa pede mais cuidado do que o ditado.

A versão forte vem de um experimento de 1993 com redações. Estudantes que revisaram o próprio texto, logo depois de escrevê-lo, acharam 20% menos erros do que os que revisaram um texto conhecido de outra pessoa. Só que havia cerca de dez pessoas por grupo. Um estudo maior, de 2009, encontrou o contrário: a familiaridade ajudou [@burgoyne2022, p. 2]. Em 2022, Alexander Burgoyne e colegas refizeram a pergunta com rastreamento do olhar, em dois experimentos. No primeiro, nenhum sinal do efeito. No segundo, um efeito fraco, que pode ser acaso [@burgoyne2022, p. 1].

Portanto, "quem fez não enxerga" não está provado para erros de digitação. Para diagramas, não encontramos um teste direto. O que sustenta a leitora de fora é outro argumento, e ele é mais sólido: **o defeito de Lúcia não é visível para Wagner porque, para ele, não há defeito.** Ele sabe o que a seta quer dizer. Falta informação no papel e não falta na cabeça dele. Nenhum esforço de atenção revela uma falta que não existe para quem olha. A dificuldade de imaginar o que o outro não sabe está medida, e volta em [aula:umponto].

## Prevemos que quem conhece o assunto acha mais defeitos
Parece óbvio chamar a pessoa mais experiente. Christian Lange e Michel Chaudron deram modelos com defeitos a 111 estudantes e 48 profissionais. O resumo do estudo diz que os defeitos muitas vezes passam despercebidos e provocam interpretações erradas [@lange2006]. Lemos só o resumo. A tese de Werner Heijstek, que discute o artigo, acrescenta um detalhe surpreendente: conhecer o assunto do sistema **diminuiu** bastante a detecção. A explicação oferecida é que a pessoa preenche a falta com o que já sabe [@heijstek2012, p. 125].

A experiência ajuda em outra coisa. No estudo do próprio Heijstek, quem tinha mais prática profissional caiu menos em pistas falsas, informações parecidas com a resposta certa [@heijstek2012, p. 124]. As duas descobertas convivem bem. **A veterana desconfia do que está escrito. A novata tropeça no que não está.** Você precisa das duas, e em papéis diferentes.

## Prevemos que uma boa olhada pega quase tudo
Cornelia Haisjackl e colegas plantaram defeitos em dois modelos de processo e pediram a doze pessoas treinadas que os achassem, pensando em voz alta. É um estudo pequeno, feito para entender como as pessoas procuram. As contagens dão uma ideia do tamanho do que escapa [@haisjackl2016].

```svg alt="Cinco barras: atividade absurda, 92%; rótulo ruim, 63%; seta invertida, 39%; nomes trocados, 29%; marca que sumiu, 17%" legenda="Cada barra mostra em que parte das vezes o defeito foi percebido. O absurdo salta aos olhos. O plausível passa. Doze pessoas, dois modelos de processo. Dados de Haisjackl e colegas."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">quem percebeu cada tipo de defeito</text><text x="20" y="48" font-size="15" fill="#a9b7c6" text-anchor="start">atividade absurda</text><rect x="20" y="54" width="285" height="16" rx="4" fill="#34d399"/><text x="313.2" y="68" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">92%</text><text x="20" y="90" font-size="15" fill="#a9b7c6" text-anchor="start">rótulo ruim</text><rect x="20" y="96" width="195" height="16" rx="4" fill="#34d399"/><text x="223.3" y="110" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">63%</text><text x="20" y="132" font-size="15" fill="#a9b7c6" text-anchor="start">seta de fluxo invertida</text><rect x="20" y="138" width="121" height="16" rx="4" fill="#facc15"/><text x="148.9" y="152" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">39%</text><text x="20" y="174" font-size="15" fill="#a9b7c6" text-anchor="start">nomes trocados entre raias</text><rect x="20" y="180" width="90" height="16" rx="4" fill="#fb8b8b"/><text x="117.9" y="194" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">29%</text><text x="20" y="216" font-size="15" fill="#a9b7c6" text-anchor="start">marca que sumiu</text><rect x="20" y="222" width="53" height="16" rx="4" fill="#fb8b8b"/><text x="80.7" y="236" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">17%</text></svg>
```

No primeiro modelo, com 14 defeitos, uma pessoa sozinha achou em média 40% deles. No segundo, com 25, achou 66%. (O artigo imprime 41,67% para o primeiro. As parcelas que ele mesmo lista somam 67 em 168, que dão 39,9%. Usamos a soma.) Setas de fluxo desenhadas ao contrário foram percebidas em 39% das vezes. Raias com os nomes trocados, em 29%. Atividades absurdas, como "sair para fumar" no meio de uma compra, em 92%.

E houve o outro lado: em cada modelo, as pessoas marcaram 42 coisas que **não** eram defeito [@haisjackl2016].

As pessoas também não sabem o quanto deixaram passar. No estudo de Travassos, 44 estudantes revisaram desenhos por cerca de três horas e acharam, em média, 11 defeitos cada um. Eles estimaram ter encontrado 56% do total. Os autores avisam que revisores costumam se superestimar [@travassos1999, p. 6].

## Prevemos que, na dúvida, a pessoa vai perguntar
Lúcia perguntou dez vezes. É o caso feliz. Heijstek pôs 47 pessoas diante de um texto e de um diagrama do mesmo sistema, um de cada lado da mesa, e fez perguntas. Algumas respostas só estavam em uma das duas folhas. Para achá-las, era preciso virar um pouco a cabeça. Não havia limite de tempo.

Nove das 47 pessoas responderam a pelo menos uma dessas perguntas olhando só a folha que **não** tinha a resposta. Ninguém as obrigou a chutar [@heijstek2012, p. 123]. Duas tinham bastante experiência na indústria. De dez respostas dadas assim, uma estava certa.

O mesmo estudo trazia uma contradição de propósito entre o texto e o diagrama do exemplo. Entre quem olhou os dois, só 35% ficaram com o texto [@heijstek2012, p. 125]. **Quando as duas folhas brigam, o desenho costuma ganhar.** É um voto de confiança enorme em caixas e riscos, e uma boa razão para não publicá-los pela metade.

## Prevemos que um diagrama consertado agrada
Depois do conserto, esperamos aplauso. Guy Marshall e colegas testaram algo bem próximo disso. Reuniram regras de clareza a partir de entrevistas e da pesquisa anterior, e pediram a dez pesquisadores que aplicassem as regras aos próprios diagramas de redes neurais. Depois, cada pessoa comparou o antes e o depois dos desenhos dos colegas, sem saber qual era qual.

Em 40 comparações, 14 preferiram a versão consertada, 10 preferiram a original e 16 não viram diferença [@marshall2025]. Com 14 contra 10, o acaso explica bem o resultado: moedas honestas dariam 14 ou mais em 27% das vezes. Os autores dizem que o estudo não foi desenhado para provar esse ponto, e suspeitam que parte das piores notas veio de mudanças nas setas que a lista não pedia.

Leve daí duas coisas. Consertar por lista, sem olhar para o que confunde, pode piorar. E **preferência não é a medida certa**. A pergunta para Lúcia não é "ficou melhor?". É "o que acontece quando a visita é marcada?".

# rodar
## Iraci leu em voz alta. Uma máquina consegue?
Parte do que Iraci fez é mecânica: olhar o nível de cada caixa, procurar setas vazias, conferir se toda ponta de seta encontra uma caixa. Travassos e colegas chegaram a uma conclusão parecida em 1999. As pessoas achavam cansativo conferir se as palavras de um desenho batiam com as do outro. Os autores decidiram automatizar o que pudessem dessa parte e guardar a atenção humana para o sentido [@travassos1999, p. 7].

O programa a seguir descreve um diagrama como texto e aplica quatro perguntas: nível, verbo, ponta sem caixa e caixa sem seta. Depois examina três desenhos da cooperativa. O terceiro tem uma armadilha.

```python rodar
VAGOS = {"", "usa", "chama", "dados", "integra"}


def conferir(caixas, setas):
    achados = []
    for nome, nivel in caixas.items():
        if nivel != "contêiner":
            achados.append(f"nível: {nome} é {nivel}")
    for de, verbo, para in setas:
        if verbo in VAGOS:
            achados.append(f"verbo: {de} -[{verbo}]-> {para}")
        for ponta in (de, para):
            if ponta not in caixas:
                achados.append(f"não existe: {ponta}")
    ligadas = {p for de, _, para in setas for p in (de, para)}
    for nome in caixas:
        if nome not in ligadas:
            achados.append(f"solta: {nome}")
    return achados or ["nada a dizer"]


C = "contêiner"
antes = {"App": C, "Agenda": C, "Banco": C, "Rota": "função"}
depois = {"App": C, "Agenda": C, "Banco": C}
DESENHOS = {
    "antes": (
        antes,
        [("App", "pede horário", "Agenda"), ("Agenda", "", "Banco"), ("Agenda", "usa", "Rota")],
    ),
    "depois": (depois, [("App", "pede horário", "Agenda"), ("Agenda", "grava visita", "Banco")]),
    "falso": (depois, [("App", "pede horário", "Agenda"), ("Banco", "grava visita", "Agenda")]),
}
for nome, desenho in DESENHOS.items():
    print(nome)
    for linha in conferir(*desenho):
        print("   ", linha)
```

O primeiro desenho recebe os três achados da primeira passada. O segundo passa. O terceiro também passa, e **está errado**: diz que o Banco grava a visita na Agenda. A ponta da seta foi trocada. Há verbo, há caixa, há nível, e a frase é falsa.

Esse resultado mostra o tamanho exato da ajuda. O programa acha ambiguidade e informação estranha, porque elas moram no papel. Ele é cego para fato incorreto e para omissão, porque não conhece o sistema. Um diagrama aprovado por uma ferramenta está **bem escrito**. Ninguém disse que ele é verdadeiro.

::: limite A lista de palavras vagas é da casa
"Integra" está na lista desta aula. Em uma empresa em que "integra" tem um significado combinado e escrito na legenda, a palavra pode ficar. A lista também não pega "processa", "gerencia" nem "sincroniza", que costumam esconder a mesma dúvida. Comece com poucas palavras e acrescente a cada pergunta que uma leitora fizer.
:::

## A leitura em voz alta, com roteiro
A leitura de Iraci funciona melhor com papéis definidos. Este roteiro é da aula. Ele junta a primeira passada, a lista de revisão do modelo C4 [@c4check] e um cuidado tirado dos estudos acima.

1. **Quem desenhou fica em silêncio.** Se Wagner explicar, a sala passa a ler Wagner.
2. **A leitora de fora diz o que o desenho é.** Tipo, assunto e data, só com o título. Se não conseguir, pare e conserte o título.
3. **Ela lê cada seta como frase:** sujeito, verbo, objeto. "O App pede horário à Agenda."
4. **Ela conta uma história do começo ao fim.** Por exemplo: "uma moradora marca uma coleta. O que acontece?". É aqui que aparecem as omissões.
5. **Alguém que opera o sistema ouve e discorda.** Essa pessoa sabe o que roda de madrugada, o que caiu na semana passada e o que foi desligado sem festa.
6. **Quem desenhou anota três coisas:** onde a leitora parou, onde ela afirmou algo falso e onde ela perguntou "e se?".

O passo 5 é o que mais falta. A leitora de fora acha o que está **mudo**. Só quem conhece o sistema acha o que está **errado**. Travassos chamava as duas direções de leitura horizontal, entre os desenhos, e vertical, do desenho contra o que se pediu. Os números combinam com a ideia: quem leu na horizontal achou mais ambiguidades e inconsistências, 5,3 contra 2,9 em média. Na vertical, apareceram um pouco mais de omissões e fatos incorretos, 6,8 contra 5,4, diferença que pode ser acaso [@travassos1999, p. 6].

## Duas leitoras não acham o dobro
Se uma pessoa vê metade dos defeitos, duas veriam três quartos: a segunda acha metade do que sobrou. A conta parece justa, e promete demais. Ela supõe que todo defeito tem a mesma chance de ser visto. As contagens do estudo com doze pessoas mostram que não: de 92% para as atividades absurdas a 17% para uma marca que sumiu do desenho [@haisjackl2016].

O programa usa seis dessas taxas, arredondadas, e compara as duas contas.

```python rodar
# chance de uma pessoa perceber cada tipo de defeito
VISTO = {
    "atividade absurda": 0.92,
    "decisão mal montada": 0.88,
    "rótulo ruim": 0.63,
    "raias trocadas": 0.29,
    "evento no lugar errado": 0.25,
    "marca que sumiu": 0.17,
}
media = sum(VISTO.values()) / len(VISTO)
print(f"uma pessoa: {media:.0%}")
print("pessoas  conta simples  conta por tipo")
for k in (2, 3, 5):
    simples = 1 - (1 - media) ** k
    por_tipo = sum(1 - (1 - p) ** k for p in VISTO.values())
    por_tipo /= len(VISTO)
    print(f"{k:>7}  {simples:>13.0%}  {por_tipo:>14.0%}")
```

Com três pessoas, a conta simples promete 89%. A conta por tipo dá 77%. O que falta são sempre os mesmos defeitos, os discretos, que quase ninguém vê.

::: teorema Chances desiguais rendem menos do que a média promete
Sejam $p_1, \dots, p_n$ as chances de uma pessoa ver cada um de $n$ defeitos, e $\bar p$ a média delas. Se $k$ pessoas revisam de modo independente, com $k \ge 2$, a proporção esperada de defeitos vistos por alguém é no máximo $1 - (1-\bar p)^k$. A igualdade só acontece quando todos os $p_i$ são iguais.
:::

::: demonstracao
O defeito $i$ escapa de todas com chance $(1-p_i)^k$. A proporção esperada que escapa é $\frac{1}{n}\sum_i (1-p_i)^k$. A função $f(x) = (1-x)^k$ é estritamente convexa em $[0,1]$ para $k \ge 2$. Pela desigualdade de Jensen, a média de $f(p_i)$ é pelo menos $f(\bar p)$, com igualdade só se todos os $p_i$ coincidem. Então escapa, em média, pelo menos $(1-\bar p)^k$, e é vista no máximo a diferença até 1.
:::

A saída não é chamar uma sexta pessoa igual às outras. É **mudar a pergunta** de uma delas. Uma participante do estudo achou todos os cruzamentos de linha porque saiu à procura deles. Os outros quase não os mencionaram [@haisjackl2016]. Dê a cada leitora uma caça diferente: uma só com as pontas das setas, outra só com os níveis, outra só com a história do começo ao fim. O número de pessoas que vale a pena reunir para revisar um texto está em [aula:docdesenho].

## A ordem do conserto economiza trabalho
Na cooperativa, Wagner procurava um verbo para a seta que ia até o Cálculo de rota quando percebeu que a caixa não devia estar ali. O verbo que ele quase achou teria ido para o lixo. Há uma ordem que evita isso.

1. **Título, tipo e data.** Eles definem o que é defeito. Uma função em um desenho de componentes está em casa.
2. **Níveis.** Tirar uma caixa apaga as setas dela. Cada verbo escrito antes disso é aposta.
3. **O que falta.** Uma caixa nova traz setas novas. Pergunte pelas omissões antes de caprichar nas palavras.
4. **Direção.** Decida o que a ponta significa e aplique em todas.
5. **Verbos.** Agora cada palavra vai ficar.
6. **Legenda.** Só no fim se sabe quais sinais sobraram.
7. **Posição e aparência.** Mudar de lugar antes disso é fazer duas vezes.

É uma ordem de dependência, e não de importância. Se a reunião começa em dez minutos, inverta: ponha verbos nas três setas que contam a história principal e escreva "rascunho" no título.

## Quarenta defeitos e uma tarde: por onde começar
Um desenho antigo pode ter dezenas de falhas. Consertar na ordem em que aparecem gasta a tarde nas inofensivas. Três perguntas grosseiras ajudam a escolher:

- **Quantas pessoas vão ler esta parte** antes da próxima versão?
- **Que parte delas vai concluir errado?** Chute em quartos: quase ninguém, um quarto, metade, quase todas.
- **O que acontece se concluírem errado?** Um e-mail a mais, um dia perdido, um incidente.

O produto das três é o prejuízo esperado, e só serve para comparar. A tabela traz a cooperativa, com números inventados. O custo está em horas.

| Defeito | Leitoras | Concluem errado | Custo por engano | Prejuízo |
|---|---|---|---|---|
| Função no meio dos contêineres | 12 | metade | 2 | 12 |
| Seta sem texto até o Banco | 12 | três quartos | 1 | 9 |
| Falta dizer que o App perde o sinal | 3 | quase todas | 16 | 48 |
| Cilindro sem legenda | 12 | um quarto | 0,2 | 0,6 |

A terceira linha não estava na lista de ninguém. Ela só aparece quando se pergunta o que falta. Três leitoras a encontrariam, as que vão programar o aplicativo, e cada uma perderia dois dias. **Poucas leitoras com muito a perder pesam mais do que muitas com pouco.** Por isso a contagem de defeitos é uma medida ruim da qualidade de um desenho: nesta tabela, dois defeitos estão a oitenta vezes de distância um do outro.

Se você não consegue preencher a segunda coluna, já sabe o próximo passo. Mostre o desenho a quatro pessoas e pergunte.

# linhas
## Quantos sistemas cabem no mesmo desenho?
"Seta sem texto é ruim" soa como gosto. Dá para medir o estrago com uma contagem.

Entre a Agenda e o Banco, uma leitora sensata admite, digamos, cinco relações: grava, consulta, apaga, copia, avisa. Uma seta muda é compatível com as cinco. "Usa" também é. "Grava visita" é compatível com uma.

::: definicao Leituras que um rótulo permite
Seja $R$ o conjunto das relações que a leitora considera possíveis entre duas caixas. Um rótulo $w$ permite as relações de $R$ para as quais a frase continua verdadeira. Chame esse conjunto de $R_w$. O que o rótulo informa, em bits, é $\log_2 \dfrac{\lvert R \rvert}{\lvert R_w \rvert}$, quando as relações são igualmente prováveis.
:::

::: teorema "Usa" informa zero
Se $w$ é verdadeiro para toda relação de $R$, então $w$ não elimina leitura nenhuma e informa 0 bit. E, se as setas são lidas de modo independente, o número de sistemas compatíveis com o desenho é o produto dos $\lvert R_w \rvert$ de cada uma.
:::

::: demonstracao
Se $w$ vale para todas, $R_w = R$, e o logaritmo de 1 é zero. Um sistema compatível escolhe uma relação permitida para cada seta. Pela regra do produto, as escolhas se multiplicam.
:::

No desenho original da cooperativa há três setas. "Pede horário" permite uma leitura, a muda permite cinco e "usa" permite cinco. Cabem $1 \times 5 \times 5 = 25$ sistemas diferentes naquela folha. No desenho consertado cabe um. Lúcia não estava lendo mal. Ela recebeu vinte e cinco sistemas e perguntou qual deles era o de verdade.

O mesmo cálculo explica por que "usa" engana mais do que o vazio. Os dois informam zero. O vazio **avisa** que falta algo. "Usa" ocupa o lugar da resposta.

::: limite O número 5 é uma suposição
Quantas relações cabem na cabeça da leitora depende dela. Quem já trabalhou com agendas talvez descarte "apaga" na hora. A conta serve para comparar dois rótulos para a mesma pessoa. Não serve para dizer que um desenho é "25 vezes pior".
:::

## O verbo precisa de um objeto
Por que "grava visita", e não só "grava"? O conselho de usar verbo com objeto é antigo e tinha pouca prova. Jan Mendling e Hajo Reijers foram procurá-la nos rótulos de atividades de modelos de processo, que são caixas, e não setas.

Primeiro olharam 604 modelos de um fornecedor de sistemas de gestão, com quase vinte mil rótulos. Em 60% havia verbo e objeto. Em 34%, a ação virou substantivo, como "impressão de aviso". Em 6%, não havia ação nenhuma [@mendling2008, p. 118-119]. O segundo grupo tem um problema curioso: "impressão de aviso" pode ser imprimir um aviso ou avisar que algo foi impresso.

Depois mostraram um processo real de reclamações a 29 estudantes e pediram os três rótulos mais ambíguos. A chance de um rótulo ser apontado foi de 13% com verbo e objeto, 24% com a ação em forma de substantivo e 45% sem ação [@mendling2008, p. 123]. Os rótulos com verbo e objeto também foram considerados mais úteis.

::: limite Percepção, e não acerto
O estudo pergunta o que parece ambíguo. Não mede quem entendeu errado. São estudantes de uma universidade, um modelo só, e os rótulos de cada estilo eram diferentes entre si em outras coisas além do estilo. Levar o resultado de caixas para setas é extensão nossa.
:::

O modelo C4 recomenda a mesma direção para as setas: texto coerente com o sentido da ponta, o mais específico possível, de preferência evitando palavras soltas como "Uses" [@c4nota]. A tabela traduz isso para situações comuns. Os exemplos são da aula.

| No desenho | Pergunta que abre a dúvida | Depois |
|---|---|---|
| usa | Para obter o quê? | consulta endereço |
| dados | Quais, e quem começa? | envia peso da coleta |
| integra | O que passa de um lado a outro? | copia cadastro toda noite |
| sincroniza | Quem vence se os dois mudarem? | atualiza telefone; o Cadastro vence |
| gerencia | O que deixa de acontecer sem isto? | libera caminhão |
| HTTPS | E para quê? | pede horário (HTTPS) |

A última linha é um engano frequente de quem é técnico. O protocolo diz **como** se fala. Ele cabe entre parênteses, depois do assunto.

## Um dicionário de verbos da casa
Verbos precisos ainda podem brigar entre si. Um time escreve "grava", outro "salva", um terceiro "persiste". A leitora se pergunta se são três coisas. Mendling e Reijers lembram que um manual de processos do MIT organizou as ações a partir de oito verbos muito gerais, como criar, modificar, destruir e decidir, e que listas de verbos da língua geral não servem direito para negócios [@mendling2008, p. 118, 126]. Cada casa precisa da sua.

O dicionário cabe em meia página. Para cada verbo, uma linha com o que muda depois que ele acontece.

- **Consulta:** nada muda do outro lado.
- **Grava:** o outro lado passa a guardar algo novo.
- **Altera:** algo que já existia fica diferente.
- **Pede:** o outro lado precisa responder, e a resposta importa.
- **Avisa:** ninguém espera resposta.
- **Copia:** os dois lados ficam com o mesmo dado, e um deles envelhece.

Repare que a definição de cada um fala de **consequência**, e não de tecnologia. É por isso que o dicionário ajuda também quem não programa. "Copia" conta a Lúcia que o endereço dela vai existir em dois lugares e pode ficar diferente. Os significados das palavras do negócio, como "coleta" e "visita", moram em [aula:glossario].

## A ponta da seta precisa de uma convenção só
"App → Agenda." A ponta mostra quem começa a conversa? Para onde o dado vai? De quem o App depende? Na cooperativa, as três respostas coincidem no pedido e se separam na consulta. Quando a Agenda **consulta** o Banco, ela começa a conversa, e o dado volta para ela.

Jalves Nicacio e Fabio Petrillo, da Universidade do Québec em Chicoutimi, esbarraram nisso ao gerar diagramas a partir de arquivos de configuração. Nas figuras publicadas em blogs técnicos, a seta seguia o caminho do dado. Na figura gerada, seguia a dependência, e as pontas saíram **invertidas** [@nicacio2020, p. 7]. Nenhuma das duas está errada. As duas juntas, sim.

Eles também contam que, em dezenas de diagramas de implantação publicados por empresas, cada um trazia ao menos um destes problemas: caixas com cor ou borda sem explicação, setas de sentido incerto ou um símbolo usado contra o costume [@nicacio2020, p. 3]. A amostra não foi sorteada, e os autores tratam o trabalho como preliminar.

O estudo mais completo sobre setas vem dos livros de biologia. Kate Wright e colegas contaram: 632 das 1.214 figuras de um livro introdutório tinham setas. Em outro livro, analisaram 230 setas de 86 figuras e acharam 21 estilos para 12 significados, quase sem relação entre um e outro. O significado "movimento" aparecia com doze estilos. Alguns estilos carregavam até onze significados [@wright2018].

Catorze estudantes foram entrevistados diante de sete dessas figuras. **Todos** interpretaram alguma seta de um jeito diferente do que a equipe de pesquisa definiu, quinze vezes por entrevista, em média. Quem tinha mais anos de curso não errou claramente menos [@wright2018].

Uma parte da pesquisa vale para o seu próximo desenho. Mostraram uma seta reta comum, sozinha, e ela não significava nada em especial. Ao lado de uma seta tracejada, a mesma seta reta passou a significar "resultado certo" para 53% das pessoas, porque a tracejada parecia "resultado incerto" para 64% [@wright2018]. **Um segundo tipo de seta muda o sentido do primeiro.** Só use dois traços quando a diferença importar, e escreva na legenda o que cada um quer dizer. Que diferença merece um traço próprio é assunto de [aula:assincc4].

A medicina já desistiu de um tipo de seta. A lista de símbolos perigosos do instituto americano que recebe relatos de erros de medicação inclui as setas para cima e para baixo, usadas como "aumentar" e "diminuir". Elas foram lidas com o sentido contrário ou confundidas com outro sinal. O problema aparece sobretudo na escrita à mão. A recomendação é escrever a palavra [@ismp2024, p. 7]. Quando o engano custa caro, o verbo volta para o lugar do risco.

## Um nível só: a regra que dá para conferir
Voltemos à função dentro da Agenda. A frase "misturou os níveis" pode ser trocada por uma pergunta exata: **alguma caixa deste desenho está dentro de outra caixa deste desenho, sem que a figura mostre isso?**

```svg alt="À esquerda, a caixa Rota desenhada dentro da Agenda; à direita, Agenda e Rota separadas e ligadas por uma seta" legenda="A mesma peça, dois desenhos. À esquerda a figura mostra que uma contém a outra. À direita, quem soma as caixas conta a Rota duas vezes."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="100" y="24" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">contida</text><rect x="20" y="40" width="160" height="130" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="100" y="64" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Agenda</text><rect x="40" y="86" width="120" height="60" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="100" y="121" font-size="16" fill="#e6edf3" text-anchor="middle">Rota</text><text x="300" y="24" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">lado a lado</text><rect x="220" y="40" width="160" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="300" y="71" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Agenda</text><rect x="220" y="120" width="160" height="50" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="300" y="151" font-size="16" fill="#e6edf3" text-anchor="middle">Rota</text><path d="M300 92V110" stroke="#a9b7c6" stroke-width="2.5"/><path d="M300 118l-6 -10h12z" fill="#a9b7c6"/><path d="M200 20V206" stroke="#33404f" stroke-width="2"/><text x="100" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">uma coisa só</text><text x="300" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">parecem duas</text></svg>
```

::: definicao Desenho sem dupla contagem
Imagine o sistema como uma árvore: o sistema contém contêineres, que contêm componentes, que contêm funções. Um conjunto de caixas não conta nada em dobro quando nenhuma delas contém outra do mesmo conjunto. A matemática chama isso de anticadeia.
:::

::: teorema Sem dupla contagem, as somas valem
Suponha que cada pedaço do sistema tenha um custo, um time ou uma falha registrada, e que o total de uma caixa seja a soma dos seus pedaços. Se nenhuma caixa do desenho contém outra, a soma das caixas é a soma dos pedaços que elas cobrem, cada um contado uma vez. Se uma contém outra, os pedaços da menor são contados duas vezes.
:::

::: demonstracao
Em uma árvore, os lugares onde um pedaço está contido formam um caminho até o topo. Quaisquer duas caixas que contenham o mesmo pedaço estão nesse caminho, e por isso uma contém a outra. Se nenhuma contém outra, cada pedaço está em no máximo uma caixa, e a soma o conta uma vez. Se $A$ contém $B$ e as duas estão desenhadas, todo pedaço de $B$ entra no total de $A$ e no de $B$.
:::

A regra pega o caso grave. O caso leve passa por ela: uma função desenhada longe do serviço que a contém não gera dupla contagem, e ainda põe um tijolo ao lado de uma casa. Para esse, vale a segunda pergunta, que é a do modelo C4: a leitora consegue dizer o **tipo** de cada elemento [@c4check]? Se os tipos são "contêiner, contêiner, função", o desenho mudou de assunto no meio.

::: debate Misturar de propósito pode ser bom
Às vezes a história pede um zoom. A falha está em uma função, e a diretoria precisa ver onde ela mora. A saída é desenhar a função **dentro** da caixa da Agenda, com a moldura visível. A regra desta aula aceita: a figura mostra a contenção, e ninguém soma as duas. O que ela recusa é o pedaço fantasiado de vizinho.
:::

## Ao tirar uma caixa, as setas dela sobem
Tirar o Cálculo de rota foi tranquilo porque a única seta dele vinha da própria Agenda. E se ele consultasse um serviço de mapas fora da cooperativa? Apagar a caixa apagaria também a única pista de que o sistema depende de alguém de fora. A seta precisa **subir**: vira "Agenda consulta mapa".

::: definicao Subir uma seta de nível
Cada pedaço pertence a uma caixa. Se o pedaço $a$, da caixa $A$, fala com o pedaço $b$, da caixa $B$, e $A \ne B$, desenha-se uma seta de $A$ para $B$. Setas entre pedaços da mesma caixa somem.
:::

Essa operação guarda uma coisa e perde outra. Saber qual é qual evita uma leitura errada muito comum.

::: teorema O desenho de cima preserva caminhos e pode inventar outros
Se existe um caminho de setas do pedaço $a$ ao pedaço $b$, existe no desenho de cima um caminho da caixa de $a$ à caixa de $b$, ou as duas são a mesma caixa. O contrário não vale: pode haver caminho entre as caixas sem haver caminho entre os pedaços.
:::

::: demonstracao
Siga o caminho dos pedaços, um passo por vez. Cada passo ou fica na mesma caixa, e nada muda em cima, ou troca de caixa, e então existe a seta correspondente. Juntando os passos, chega-se da caixa de $a$ à caixa de $b$.

Para o contrário, um exemplo derruba a afirmação. A Balança envia o peso a um pedaço da Agenda, a "ficha da coleta". Outro pedaço da Agenda, o "lembrete", manda mensagens ao Aviso. A ficha e o lembrete não se falam. Em cima, lê-se Balança → Agenda → Aviso. Embaixo, o peso nunca chega ao Aviso.
:::

```svg alt="Em cima, Balança para Agenda para Aviso; embaixo, dentro da Agenda, ficha e lembrete aparecem sem ligação entre si" legenda="Siga o peso da coleta. No desenho de cima ele parece chegar ao Aviso. Por dentro, ele para na ficha. O X marca a ligação que não existe."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="20" y="22" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">por fora: há um caminho</text><rect x="16" y="34" width="100" height="42" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="66" y="61" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Balança</text><rect x="150" y="34" width="100" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="61" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Agenda</text><rect x="284" y="34" width="100" height="42" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="334" y="61" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Aviso</text><path d="M118 55H140" stroke="#a9b7c6" stroke-width="2.5"/><path d="M148 55l-10 -6v12z" fill="#a9b7c6"/><path d="M252 55H274" stroke="#a9b7c6" stroke-width="2.5"/><path d="M282 55l-10 -6v12z" fill="#a9b7c6"/><text x="20" y="112" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">por dentro: não há</text><rect x="16" y="150" width="80" height="42" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="56" y="177" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Balança</text><rect x="304" y="216" width="80" height="42" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="344" y="243" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Aviso</text><rect x="126" y="126" width="148" height="148" rx="8" fill="#1b1a12" stroke="#facc15" stroke-width="2"/><text x="200" y="148" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Agenda</text><rect x="142" y="156" width="116" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="180" font-size="15" fill="#e6edf3" text-anchor="middle">ficha</text><rect x="142" y="222" width="116" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">lembrete</text><path d="M98 174H132" stroke="#a9b7c6" stroke-width="2.5"/><path d="M140 174l-10 -6v12z" fill="#a9b7c6"/><path d="M260 240H294" stroke="#a9b7c6" stroke-width="2.5"/><path d="M302 240l-10 -6v12z" fill="#a9b7c6"/><path d="M186 202l28 12M214 202l-28 12" stroke="#fb8b8b" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M98 174H140"/></circle></svg>
```

O uso prático cabe em duas frases. **Se o desenho completo não mostra caminho de A até B, não há caminho.** Isso serve para dizer "o serviço de mapas não recebe o telefone da moradora". **Se mostra, talvez haja.** Isso não prova que o dado chega lá, e exige olhar por dentro. Auditorias de privacidade costumam errar dos dois lados. A palavra "completo" carrega um peso: se uma seta foi esquecida, a primeira frase cai.

## Duas folhas do mesmo sistema precisam concordar
A operação de subir setas serve também para comparar desenhos. Suponha que a cooperativa tenha a folha dos contêineres e, para a Agenda, uma folha dos componentes. Suba todas as setas da folha de dentro e ponha o resultado ao lado da folha de fora. Há três sobras possíveis, e cada uma pede uma pergunta diferente.

| O que sobra | O que pode ser | Pergunta |
|---|---|---|
| Seta que existe embaixo e não em cima | Omissão na folha de fora | "Desde quando isto conversa com aquilo?" |
| Seta que existe em cima e não embaixo | Ligação desligada, ou folha de dentro incompleta | "Quem ainda usa isto?" |
| Nome que só aparece em uma das folhas | Inconsistência de nomes | "São duas coisas ou uma só com dois nomes?" |

A primeira linha é a mais valiosa. Ela pega de graça um tipo de defeito que a leitura de um desenho só não pega, porque o outro desenho faz o papel do sistema. Vale também entre a folha de contêineres e a de contexto, e entre o seu desenho e o da parceira. Quando Lúcia desenhar o lado dela, as duas setas da fronteira deveriam ser a mesma seta. Compare as frases.

::: limite Concordar não é acertar
Duas folhas copiadas uma da outra concordam sempre, inclusive nos erros. A comparação só vale quando elas foram feitas a partir de fontes diferentes: pessoas diferentes, ou uma pessoa e um arquivo de configuração.
:::

## Mais detalhe ajudou, e só até onde foi medido
Se palavras nas setas ajudam, mais palavras ajudariam mais? Ariadi Nugroho testou algo próximo no doutorado, na Universidade de Leiden. Eram 53 mestrandos e dois modelos do mesmo sistema de biblioteca, com 23 diagramas cada um. Um trazia rótulos nas associações, nomes reais nas mensagens, atributos e parâmetros. O outro, quase nada disso.

Quem recebeu o modelo detalhado acertou 75% das perguntas, contra 67% [@nugroho2010, p. 88]. A diferença equivale a 0,58 desvio-padrão, na nossa conta. A vantagem em **velocidade** apareceu em um teste e deixou de ser clara em outro, que levava em conta a experiência [@nugroho2010, p. 93-94].

Em 2024, ele e Michel Chaudron repetiram o experimento com 23 mestrandos em Jacarta. De novo, mais acertos com detalhe, 64% contra 52%, e nenhuma diferença de velocidade [@nugroho2026, p. 1099-1100]. Juntando os dois com pesos pela precisão, a vantagem fica perto de 10 pontos percentuais, com margem de 3 a 16. A junção é nossa, e simples: dois estudos, o mesmo autor, o mesmo material.

Repare **onde** os grupos se separaram. Quem tinha o modelo pobre errou por falta do parâmetro de uma mensagem, por ler um trecho como nome de classe e por não saber para que servia uma peça [@nugroho2010, p. 95-96]. São erros de adivinhação. O detalhe ajudou quando respondia a uma pergunta que a pessoa precisava fazer.

E no trabalho real? Nugroho olhou também um sistema industrial em Java. Classes cujas mensagens tinham mais detalhe no diagrama saíram com menos defeitos no código [@nugroho2010, p. 138]. Seria uma bela conclusão para esta aula. A mesma tese conta que, em dois outros projetos analisados depois, o resultado **não** se repetiu. A explicação oferecida é que aqueles times usavam os diagramas de outro jeito [@nugroho2010, p. 137]. Guarde como pista, e não como prova.

::: limite Detalhe certo para quem?
As perguntas eram sobre como construir o sistema, e quem respondeu estudava computação. O artigo de 2026 cita um estudo com 11 pessoas em que o modelo com **menos** detalhe foi um pouco melhor para manter código [@nugroho2026, p. 1096]. Um diagrama para a diretoria com 123 operações nas caixas seria um desastre que esse experimento não previu, porque não o testou.
:::

## Dividir também tem preço
Tirar o Cálculo de rota do desenho manda a leitora buscá-lo em outra folha. Stefan Zugal e colegas descrevem as duas forças que agem quando se divide um modelo em níveis. Esconder o que não interessa **alivia** a leitura. Obrigar a pessoa a ir e voltar entre as partes, e a juntá-las na cabeça, **pesa** [@zugal2015, p. 9-11]. Os estudos anteriores que eles reúnem vão de efeito positivo a negativo. O próprio artigo é teórico e pede testes.

A regra que sai daí é da aula: **se a pergunta da leitora cabe em uma folha, não a faça usar duas.** Lúcia quer saber como a coleta chega ao caminhão. O Cálculo de rota não entra nessa pergunta, e pode sair sem custo. Para a programadora que vai mexer na rota, a resposta seria outra, e o desenho também.

## O desenho da Nova Trilha, antes e depois
```svg alt="Antes: quatro caixas iguais, com uma seta sem texto e outra com usa. Depois: App pede horário à Agenda, que grava visita no Banco, com título, data e legenda" legenda="O desenho de cima é ruim de propósito. Tente ler cada seta como frase nos dois. O que mudou foi o que se pode concluir, e quase nada da aparência."
<svg viewBox="0 0 400 334" font-family="system-ui"><rect width="400" height="334" fill="#0f1419"/><text x="20" y="22" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">Antes</text><rect x="16" y="36" width="88" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2"/><text x="60" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">App</text><rect x="212" y="36" width="80" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2"/><text x="252" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">Agenda</text><rect x="312" y="110" width="74" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2"/><text x="349" y="137" font-size="15" fill="#e6edf3" text-anchor="middle">Banco</text><rect x="120" y="110" width="120" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2"/><text x="180" y="137" font-size="15" fill="#e6edf3" text-anchor="middle">Cálculo de rota</text><path d="M106 58H202" stroke="#a9b7c6" stroke-width="2.5"/><path d="M210 58l-10 -6v12z" fill="#a9b7c6"/><text x="158" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">pede horário</text><path d="M280 82L326 104" stroke="#a9b7c6" stroke-width="2.5"/><path d="M334 108l-11 0l5 -10z" fill="#a9b7c6"/><path d="M232 82L204 102" stroke="#a9b7c6" stroke-width="2.5"/><path d="M196 108l5 -10l6 8z" fill="#a9b7c6"/><text x="196" y="98" font-size="15" fill="#a9b7c6" text-anchor="end">usa</text><path d="M10 172H390" stroke="#33404f" stroke-width="2"/><text x="20" y="196" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Depois</text><text x="20" y="218" font-size="15" fill="#e6edf3" text-anchor="start">Agendamento de coleta: contêineres, 12 de março</text><rect x="12" y="234" width="62" height="48" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="43" y="263" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">App</text><rect x="158" y="234" width="84" height="48" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="263" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Agenda</text><path d="M306 238v38a41.0 8 0 0 0 82 0v-38" fill="#17202c" stroke="#34d399" stroke-width="2"/><ellipse cx="347.0" cy="238" rx="41.0" ry="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="347" y="266" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Banco</text><path d="M76 258H148" stroke="#a9b7c6" stroke-width="2.5"/><path d="M156 258l-10 -6v12z" fill="#a9b7c6"/><text x="114" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">pede</text><text x="114" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">horário</text><path d="M244 258H296" stroke="#a9b7c6" stroke-width="2.5"/><path d="M304 258l-10 -6v12z" fill="#a9b7c6"/><text x="273" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">grava</text><text x="273" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">visita</text><rect x="20" y="304" width="24" height="16" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="52" y="318" font-size="15" fill="#a9b7c6" text-anchor="start">o que roda</text><path d="M200 308v8a12.0 8 0 0 0 24 0v-8" fill="#17202c" stroke="#34d399" stroke-width="2"/><ellipse cx="212.0" cy="308" rx="12.0" ry="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="232" y="318" font-size="15" fill="#a9b7c6" text-anchor="start">o que guarda</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M76 258H156"/></circle></svg>
```

O conserto coube em quatro gestos. Uma caixa saiu. Uma seta ganhou verbo. Uma legenda nasceu. E o título passou a dizer o que a folha é e de quando ela é. As cores continuam as mesmas.

::: exemplo A ficha que acompanha o desenho
**Título.** Nova Trilha: contêineres do agendamento de coleta. **Data.** 12 de março. **Dona.** Iraci.

**Como ler.** Retângulo é o que roda. Cilindro é o que guarda. A ponta mostra quem começa a conversa.

**O que ficou de fora.** O cálculo de rota, que é parte da Agenda e tem desenho próprio. O pagamento às cooperadas, que é outro sistema.

**O que não sabemos.** Se o App guarda coletas quando está sem sinal. Vamos conferir com quem cuida do aplicativo até sexta.

**Última leitura de fora.** Davi, do financeiro, em 11 de março. Travou no cilindro.
:::

A linha "o que não sabemos" merece defesa. Um desenho com uma dúvida escrita parece menos profissional do que um desenho liso. É também o único dos dois em que Lúcia pode confiar, porque ele separa o que foi conferido do que foi suposto.

# quebre
## A peça que o desenho não mostrava
Em 2 de abril de 2019, um pedaço de metal do tamanho de um punho se soltou de um filtro em uma fábrica química de Crosby, no Texas. O gás inflamável que vazou explodiu. Um trabalhador morreu, dois tiveram queimaduras graves, e pelo menos outras 28 pessoas se feriram [@csb2023, p. 8].

A agência federal que investiga acidentes químicos publicou o relatório em 2023. Ele aponta três problemas: a resposta à emergência, a falta de um jeito de fechar as válvulas de longe e a avaliação de riscos [@csb2023, p. 9]. A terceira parte é uma história de diagrama.

O filtro era de ferro fundido, um material quebradiço que as normas do setor proíbem ou desaconselham para esse uso. Fábricas assim são obrigadas a reunir uma equipe para procurar perigos, e a equipe trabalha em cima do desenho da tubulação. Siga o desenho ao longo dos anos.

| Quando | O que se fez | O que o desenho mostrava |
|---|---|---|
| Setembro de 2014 | Primeira avaliação do sistema novo | Nenhum filtro naquele trecho [@csb2023, p. 62] |
| Maio de 2015 | Aprovação da mudança | O mesmo desenho, ainda sem o filtro [@csb2023, p. 62] |
| Outubro de 2015 | Conferência antes de ligar | A lista dizia que a tubulação era de aço inoxidável [@csb2023, p. 63] |
| Dezembro de 2015 | O filtro rachou e vazou. Foi trocado por outro igual | Nada mudou [@csb2023, p. 63-64] |
| Novembro de 2018 | Avaliação refeita, com oito pessoas | O filtro aparecia, marcado como aço inoxidável [@csb2023, p. 64-65] |

Primeiro o desenho **omitia** a peça. Depois a mostrava com um **fato incorreto**. A equipe de 2018 tinha gente experiente, e quem conduzia a reunião somava 42 anos de profissão [@csb2023, p. 64]. A agência escreve que uma pessoa que revisasse aquele desenho provavelmente concluiria que o filtro era de aço [@csb2023, p. 65]. A leitora foi cuidadosa, e o papel a enganou.

Agora imagine o conferidor desta aula diante de um desenho assim. Ele procura níveis misturados, textos vagos e pontas soltas. Uma peça ausente não deixa ponta solta, e um material errado é uma frase completa. **Nada a dizer.** O que teria achado o erro era outra coisa: levar o desenho até a tubulação e olhar, ou ouvir quem trocou o filtro em 2015.

::: limite O desenho não causou a explosão
O relatório conclui que as avaliações deixaram passar ou entenderam mal o perigo do filtro, e que percebê-lo **poderia** ter evitado o acidente [@csb2023, p. 66]. Havia outras falhas graves, e ninguém sabe o que teria acontecido com um desenho certo. O caso é de tubulação, e não de software. Ele entra aqui porque está documentado com um detalhe que falhas de software raramente recebem.
:::

A regra para a Nova Trilha é um passo a mais no roteiro: **uma vez por trimestre, alguém anda do desenho até o sistema**. Abra a lista do que está rodando e risque cada item que tem caixa. O que sobrar dos dois lados é omissão ou fantasma.

## Duas vistas na mesma folha, e uma delas calou
O segundo caso é mais antigo e mais parecido com o nosso, porque a folha continha a resposta. Em 1º de dezembro de 1974, um voo com 92 pessoas se aproximava de Washington com tempo ruim. A tripulação foi autorizada a fazer a aproximação e desceu a 1.800 pés, uns 550 metros. O avião bateu em um monte. Ninguém sobreviveu [@ntsb1975, p. 1].

A tripulação seguia uma carta de aproximação. Essas cartas trazem duas vistas do mesmo caminho: uma de cima, a **planta**, e uma de lado, o **perfil**. O perfil mostrava a altitude de 1.800 pés. Ela valia só depois de um certo ponto. Antes dele, no trecho de chegada, o mínimo era 3.400. Esse outro número e o próprio ponto estavam na planta. No perfil publicado, não apareciam [@ntsb1975, p. 14, 38].

A agência que investigou concluiu que a causa provável foi a decisão da tripulação de descer cedo demais, e que essa decisão resultou de procedimentos pouco claros entre pilotos e controladores. Entre os fatores que contribuíram, listou o perfil incompleto e a confusão, conhecida havia anos, sobre o que "autorizado para a aproximação" queria dizer [@ntsb1975, p. 40]. Quem voava lia "o caminho está livre". Quem controlava queria dizer "agora é com vocês" [@ntsb1975, p. 23, 38].

Aqui estão, em uma folha só, três defeitos desta aula. O perfil tinha uma **omissão**. As duas vistas eram **inconsistentes**. E o rótulo mais importante da conversa era **ambíguo**. O comandante chegou a notar o número 3.400 na planta e decidiu que ele não se aplicava ao trecho em que estavam [@ntsb1975, p. 38].

O detalhe que mais ensina veio antes. Outra tripulação já tinha feito a mesma leitura, na mesma aproximação, e escapou. O comandante contou que olhou o perfil, viu os 1.800 pés e não reparou no mínimo do trecho anterior [@ntsb1975, p. 23]. A empresa dele publicou um lembrete para os próprios pilotos e achou que não era preciso avisar a autoridade. Também não havia um canal formal para contar esse tipo de engano a todo mundo [@ntsb1975, p. 23].

::: limite Nem todos os investigadores concordaram
O relatório traz votos divergentes sobre quanto pesou a decisão da tripulação e quanto pesou o controle do voo [@ntsb1975, p. 47]. A planta tinha a informação, e a agência escreveu que ela deveria ter alertado o comandante [@ntsb1975, p. 40]. Um desenho incompleto raramente age sozinho. Ele retira uma das chances de perceber o erro.
:::

Traga as três lições para a arquitetura. **Se duas vistas mostram a mesma peça, confira se dizem o mesmo sobre ela**, porque a leitora vai olhar uma só. **Quando alguém lê errado e nada acontece, trate como defeito do desenho**, conserte e conte aos outros. E **o rótulo que as duas pontas entendem de jeitos opostos é mais perigoso do que o rótulo que ninguém entende.**

## O verbo perfeito na seta errada
O terceiro desenho do programa, com o Banco gravando na Agenda, parece um erro de distração. Ele é comum, por um motivo: a pressa de cumprir a lista. Quem precisa preencher vinte verbos antes de uma revisão escreve o que soa bem. A lista de textos vagos recusa "usa". Ela aceita qualquer mentira específica.

É o mesmo caminho da primeira passada, um degrau acima. Lá, a regra "toda seta tem texto" produziu setas com "usa". Aqui, a regra "nenhuma seta vaga" pode produzir verbos inventados. O segundo resultado é **pior**, porque a leitora perde o sinal de que falta algo. Uma seta muda pede uma pergunta. "Grava visita" encerra a conversa.

Dois cuidados ajudam. Permita, na regra, a seta com ponto de interrogação: "copia cadastro?" passa na revisão, e aparece na lista de dúvidas da ficha. E sorteie duas setas por mês para conferir no sistema. Duas são poucas para garantir o desenho e suficientes para que ninguém invente.

## O conserto que apaga a briga
Imagine que duas pessoas da equipe leem a mesma seta de modos opostos. Uma diz que a Agenda avisa o caminhão. A outra diz que o caminhão pergunta à Agenda. Para fechar o desenho, alguém escreve "sincroniza". As duas aceitam. O desenho fica limpo, e a discordância sai da sala sem ser resolvida.

O rótulo vago, nesse caso, não era preguiça. Era um **acordo de paz**. Trocá-lo por um verbo preciso reabre a conversa, e é isso que o conserto deve fazer. Antes de escolher a palavra, pergunte às duas pessoas em separado: "o que acontece às três da tarde quando uma coleta é cancelada?". Se as respostas não batem, o diagrama achou um problema do sistema, e não de desenho.

## O desenho que a sala aplaudiu
Há um defeito que nenhuma lista pega, porque a figura passa em todas as perguntas de estilo. Esta cena é composta e fictícia.

"Finalmente um desenho bonito nesta empresa", diz Armando, que dirige uma maratona de rua com 9 mil inscritos. Na tela, o sistema da prova: catorze caixas em degradê, ícones finos, linhas que nunca se cruzam. Valquíria, contratada para isso, sorri. Doze pessoas batem palmas. Alguém pede a versão em alta resolução para o patrocinador.

No dia seguinte, Zeca, que coordena as tendas médicas, liga para Mafalda, da equipe de sistemas. "Não quero ser chato. Se um corredor desmaia no quilômetro 30 e o chip dele para, quem avisa a ambulância? Não achei no desenho. Deve ser óbvio, todo mundo entendeu."

Mafalda também tinha aplaudido. Também não sabia.

### Onze cartões
Ela não convoca reunião. Passa pelas outras onze pessoas que estavam na sala, fora Valquíria, com um cartão e uma pergunta: *"olhando a figura, quem avisa a ambulância?"*. Pede resposta por escrito, sem conversa e sem nome.

| Resposta no cartão | Pessoas |
|---|---|
| A cronometragem | 4 |
| Não sei | 3 |
| O aplicativo do corredor | 2 |
| O posto médico | 1 |
| A central | 1 |

Oito pessoas responderam com alguma certeza, e deram quatro respostas diferentes. Três admitiram não saber, no papel. Na sala, ninguém. A resposta verdadeira era pior: **ninguém avisava**. A cronometragem percebia o chip parado e mostrava um ponto amarelo em um painel que não estava no desenho, e que ninguém olhava depois do meio-dia.

### Por que doze pessoas calaram
Cada uma viu onze aplaudindo e concluiu que a dúvida era só sua. James Westphal e Michael Bednar encontraram algo parecido em um lugar mais caro, os conselhos de administração. Em empresas de tamanho médio nos Estados Unidos que iam mal, as pessoas de fora que integravam o conselho tendiam a **subestimar quanto os colegas partilhavam a sua preocupação** com a estratégia. Falavam menos, e a estratégia continuava [@westphal2005]. O nome disso é ignorância pluralista. Lemos o resumo. Conselho não é reunião de maratona, e a semelhança é leitura nossa.

Existe uma explicação mais simples, e ela merece vir junto: a figura parecia dar conta de tudo, e a gente só descobre que não entende um mecanismo quando tenta explicá-lo. Esse resultado está contado em [aula:docdesenho]. O cartão mistura os dois remédios. Obriga a explicar, e mostra a cada um que não está só.

### Contar a quem?
Os interesses são menos opostos do que parecem. **Valquíria** entregou o que lhe pediram: uma peça para o patrocinador. Ninguém lhe falou de ambulância. O nome dela está no rodapé, e a próxima contratação depende da reputação deste. **Armando** precisa que o patrocinador se sinta seguro, e aplaudir em público o amarra ao desenho. **Zeca** responde por gente caída no asfalto, e já pediu desculpas por perguntar.

Mafalda pensa em mandar a tabela no grupo. É rápido e expõe Valquíria diante de quem a aplaudiu. Pensa em falar com ela a sós e pedir uma seta a mais. É gentil, e a falta não é de seta: é de alguém olhando o painel. Uma correção discreta deixaria o buraco na prova e taparia o do papel.

Faz as duas coisas em ordem. Primeiro, ainda de manhã, conta a Armando e a Zeca o que descobriu do painel, porque isso é segurança de pessoas e não espera delicadeza. Depois procura Valquíria: "A sua figura serve para o patrocinador, e eu a usaria assim. Para o dia da prova, falta outra folha. Pode me ajudar com a legenda, e o Zeca com o caminho do socorro?".

Valquíria fica seca. Pergunta quem reclamou. Mafalda diz a verdade: "onze pessoas responderam, eu inclusive teria errado, e não vou dizer quem escreveu o quê". A folha nova tem seis caixas, fundo branco e um nome de plantão ao lado do painel. É feia. Está presa com fita em cada tenda.

O que se perdeu: a amizade que começava com Valquíria, e a versão única. Agora são duas figuras para manter de acordo. No rodapé da bonita, Mafalda pôs: *"para apresentação; no dia da prova vale a folha das tendas"*.

**Um degrau acima.** Uma principal, quando uma figura é muito elogiada, pede a alguém que a use ali mesmo para contar um caso ruim do começo ao fim. Armando tem outra lição, e ela cabe em dez segundos. **Ele falou primeiro.** Depois do "finalmente", discordar da beleza era discordar dele, e dizer "não entendi" era confessar. Quem dirige pode segurar o elogio até ouvir duas perguntas. Costuma ser o silêncio dele, e não o convite a falar, que abre a sala. O peso da opinião de quem manda está em [aula:hippo].

::: exercicio A pergunta do cartão
Uma diretora elogiou o diagrama novo do sistema de doações de uma ONG. Você acha que quase ninguém entendeu, e não tem certeza. Escreva a pergunta que poria no cartão, a quem entregaria e o que diria a quem desenhou, antes de distribuir. Até seis frases.
:::
::: solucao
Pergunta: "Uma doação feita no sábado aparece para a tesouraria em que dia, e por onde ela passa?". Entrego a quem usa o resultado, quem atende doadores e quem opera o sistema, sem nome no cartão. A quem desenhou: "A figura foi bem recebida, e eu quero saber se ela responde à dúvida da tesouraria. Vou perguntar a oito pessoas, por escrito, e mostro as respostas primeiro a você. Se errarem, pode ser a figura, a pergunta ou o sistema. Quer trocar alguma palavra da pergunta?"

**Correção, de 0 a 5.** A pergunta pede um caminho ou uma consequência, e não uma opinião (2). As respostas são escritas e sem nome (1). Quem desenhou sabe antes e vê primeiro (1). Admite que a própria suspeita pode estar errada (1). "Todos entenderam?" vale zero no primeiro item.
:::

## O modelo detalhado demais que ninguém abria
O defeito oposto ao da cooperativa também foi documentado. Adriana Lopes Damian e colegas acompanharam uma equipe de 14 pessoas que refazia um sistema de boletins para organizações militares. A equipe tinha descrições de casos de uso e telas desenhadas. Os riscos de mal-entendido se concentravam nos casos de uso, por dois motivos: informação desatualizada e informação em **excesso** [@damian2021b, p. 11].

Uma pessoa da equipe contou que o volume de detalhes criava diferenças que não afetavam o funcionamento, e que as telas resolviam as dúvidas dela. O analista que escrevia os documentos supôs que tinha posto tanto nas telas que o time deixou de consultar o resto [@damian2021b, p. 11]. É uma equipe só, estudada quando o trabalho já estava no fim.

O detalhe tem dois custos: alguém precisa lê-lo, e alguém precisa mantê-lo verdadeiro. O segundo custo cresce todo mês. Um diagrama com vinte verbos precisos e três deles vencidos engana mais do que um com cinco verbos em dia.

## E se o melhor conserto for um parágrafo?
Esta aula supõe que vale a pena consertar o diagrama. A suposição merece um teste, e ele existe. Heijstek esperava mostrar, com as 47 pessoas, que diagramas comunicam arquitetura melhor do que texto. O experimento não confirmou. Com o diagrama mais completo, as pessoas acertaram em média 7,35 de 12 perguntas. Com o texto mais completo, 7,70 [@heijstek2012, p. 118-120]. A diferença pode ser acaso. Nem nas perguntas sobre quem se liga a quem, terreno natural do desenho, o diagrama venceu [@heijstek2012, p. 122].

O incômodo maior está em outra linha. Quem preferia diagramas respondia mais depressa e dava ao diagrama nota mais alta do que ele merecia. O autor fala em falsa confiança [@heijstek2012, p. 121-122].

Os desenhos do estudo estavam limpos: os pesquisadores corrigiram as ambiguidades antes. Ou seja, um diagrama **bom** empatou com um texto bom. Um diagrama com setas mudas começa perdendo. Se três frases explicam a cooperativa, escreva as três frases, e use o desenho para o que elas dizem mal, como a visão do conjunto. As pessoas do estudo olhavam primeiro para o diagrama na maior parte das perguntas [@heijstek2012, p. 122]. Ele serve de porta de entrada, e o texto ao lado precisa contar a mesma história.

## Pedir a uma máquina que leia o desenho
Dá para mandar a figura a um modelo de linguagem que enxerga imagens e perguntar o que está errado. Ajuda? Shuyin Ouyang e colegas reuniram 154 diagramas de arquitetura e 2.431 perguntas e testaram onze modelos. O melhor acertou 70%. O pior, 18% [@ouyang2026, p. 1].

O padrão dos erros interessa mais do que a nota. Ler o texto escrito em uma seta foi das tarefas mais fáceis. Descobrir **qual** relação tem um certo texto, ou a que caixa pertence um atributo, foi das mais difíceis [@ouyang2026, p. 5]. O acerto caiu em quase todos os modelos conforme o desenho crescia. No melhor deles, foi de 76% nos menores a 65% nos maiores [@ouyang2026, p. 5].

Em outra frente, Jie Liang e colegas pediram a modelos que consertassem diagramas de classes que eles próprios tinham gerado, em três casos. Classes sem uso e ciclos foram todos corrigidos. Entre as ligações erradas ou esquecidas, o conserto chegou a 46% [@liang2026, p. 1]. São artigos ainda sem revisão por pares, e os modelos mudam rápido.

Os dois resultados apontam para o mesmo lugar. A máquina vai bem no que está escrito e tropeça no que liga uma coisa a outra, justamente onde mora o sentido. Use-a para uma tarefa em que o erro dela é barato: "escreva cada seta como uma frase". Depois leia as frases em voz alta. Se alguma soar absurda, ou a máquina leu mal, ou o desenho está ruim. Nos dois casos você ganhou uma pergunta.

## Quem paga pela clareza, e quem paga pela falta dela
**Quem chegou ontem.** A equipe da fabricante europeia contou que depender do que está só na cabeça das pessoas prolonga a entrada de quem é novo e aumenta o risco de erro [@latifaj2026, p. 3]. O desenho mudo cobra da pessoa com menos poder para reclamar.

**Quem trabalha em outra língua.** No experimento com 47 pessoas, a característica que mais pesou no número de acertos foi a distância entre a língua materna da pessoa e o inglês dos materiais. Quanto maior a distância, menos acertos, mesmo com diagramas na mesa [@heijstek2012, p. 126, 130]. O desenho não é uma língua universal. Verbos curtos e comuns ajudam mais do que siglas.

**A leitora de fora.** Davi parou o trabalho dele para apontar um cilindro. Se a cada mês a mesma pessoa simpática é chamada, a clareza vira trabalho invisível de alguém. Faça rodízio, ponha o nome dela na ficha e agradeça com a correção feita.

**Quem desenhou.** Ler em voz alta, na frente do time, um desenho cheio de falhas pode ser humilhante. A regra é falar do papel: "esta seta não me diz", e não "você não disse". Uma equipe que ri do primeiro desenho ruim recebe, no mês seguinte, desenho nenhum.

## Quem tem o direito de mexer
Um diagrama com um só dono para de ser corrigido quando essa pessoa entra em férias. Um diagrama sem dono recebe seis cores e três convenções em um mês. As duas situações acabam na mesma folha ilegível.

A combinação que propomos é da aula: **qualquer pessoa pode marcar um defeito, e uma pessoa responde pela próxima versão.** Marcar é barato e não pede permissão. Uma interrogação ao lado da seta, com nome e data, já vale. Responder é aceitar, recusar com motivo ou admitir que ninguém sabe. O prazo cabe na ficha.

A separação protege nos dois sentidos. Quem é novo pode apontar a seta muda sem parecer que está acusando alguém. Quem responde pelo desenho não precisa defender cada traço no corredor. E a lista de marcas abertas mostra, melhor do que qualquer nota de qualidade, em que parte do sistema o time ainda não se entende.

## Quando não consertar
- **O desenho é de uma conversa que acabou.** Um terço dos esboços da pesquisa durou no máximo um dia [@baltes2014, p. 6]. Fotografe se quiser, escreva "rascunho" e deixe ir.
- **O sistema mudou mais do que o desenho.** Se metade das caixas saiu do ar, comece de uma folha em branco e do que está rodando.
- **A pergunta é uma lista.** "Quais serviços existem e quem cuida deles?" se responde com uma tabela, que se ordena e se procura.
- **A discussão é sobre nomes.** Se cada time chama uma coisa diferente de "cliente", o desenho vai herdar a confusão. Primeiro [aula:glossario].
- **Ninguém vai mantê-lo.** Um desenho bonito e abandonado vira o filtro de aço inoxidável. Melhor uma data de validade no canto.

# agora
## Exercícios, do verbo à demonstração
::: exercicio Verbo, objeto e consequência
Reescreva cada rótulo de modo que uma pessoa de fora saiba o que mudou depois. Se faltar informação, escreva a pergunta que você faria.
(a) Portal → Pagamentos: "integra".
(b) Estoque → Loja: "dados".
(c) Matrícula → Biblioteca: "sincroniza alunos".
(d) Sensor → Painel: "MQTT".
(e) Agenda → Auditoria: "registra".
:::

::: solucao
(a) Falta saber o que passa. Pergunta: "o Portal cobra, consulta uma cobrança ou recebe a confirmação?". Se cobra: "pede cobrança". (b) "envia quantidade disponível", se for o Estoque quem começa. A seta também pode estar invertida: talvez a Loja consulte. (c) Pergunta: "quem vence se a biblioteca corrigir um nome?". Se só a Matrícula manda: "copia cadastro de alunos toda noite". (d) É o protocolo. "envia temperatura (MQTT)". (e) Quase bom: falta o objeto. "registra alteração de horário".

Quem corrige aceita respostas diferentes, desde que cada uma seja uma frase completa e diga o que muda. Uma resposta que troca "integra" por "conecta" não resolve.
:::

::: exercicio Achar a caixa em dobro
Um diagrama tem as caixas Loja, Carrinho, Pagamentos, Banco da loja e Tabela de pedidos. O Carrinho é um componente da Loja. A Tabela de pedidos fica no Banco da loja. O time estima manter cada caixa em 10 horas por mês, e lê no desenho um total de 50. (a) Quais pares quebram a regra da dupla contagem? (b) Qual é o total correto, se as 10 horas de cada caixa grande já incluem o que há dentro dela? (c) O que se perde ao tirar as duas menores?
:::

::: solucao
(a) Loja e Carrinho, Banco da loja e Tabela de pedidos. (b) Sobram três caixas que não se contêm: 30 horas. O desenho inflou a conta em 20. (c) Perde-se a informação de que o Carrinho e a tabela existem. Se alguém precisa dela, há duas saídas honestas: desenhá-los **dentro** das caixas grandes ou fazer uma folha de componentes da Loja.
:::

::: exercicio Quantas leituras?
Um desenho tem quatro setas. Duas são mudas, e a leitora admite três relações para cada uma. Uma diz "usa", com as mesmas três. A última diz "envia fatura", mas não tem ponta: é um traço. (a) Quantos sistemas cabem na folha? (b) Você só tem tempo de consertar uma seta. Qual reduz mais? (c) Por que a resposta de (b) pode ser a errada na vida real?
:::

::: solucao
(a) $3 \times 3 \times 3 \times 2 = 54$. O traço sem ponta permite dois sentidos. (b) Qualquer uma das três primeiras divide o total por 3 e deixa 18. A do traço divide por 2 e deixa 27. (c) A contagem trata todos os enganos como iguais. Se inverter quem envia a fatura faz a empresa pagar em vez de receber, a seta do traço vem primeiro. O número de leituras mede a dúvida, e não o prejuízo.
:::

::: exercicio O caminho que não existe
No desenho de contêineres lê-se: Cadastro → Relatórios → Fornecedor externo. A encarregada de dados pergunta: "o CPF das pessoas chega ao fornecedor?". (a) O desenho é suficiente para dizer que sim? (b) E se não houvesse caminho nenhum entre Cadastro e Fornecedor? (c) Que duas perguntas você faria a quem cuida de Relatórios?
:::

::: solucao
(a) Não. O caminho entre as caixas pode juntar dois pedaços de Relatórios que não se falam. (b) Se o desenho estivesse completo, a resposta seria não. O teorema garante que caminho entre pedaços aparece como caminho entre caixas. A condição "completo" precisa ser conferida, e não suposta. (c) "Qual parte de Relatórios recebe o CPF?" e "o que exatamente vai no arquivo para o fornecedor, campo por campo?".

Um erro comum é responder (a) com "sim, por garantia". A cautela é boa para a investigação e ruim para o registro. Escreva "possível, em verificação".
:::

::: exercicio A média engana quem planeja a revisão
Metade dos defeitos de um desenho é vista por 90% das pessoas, e a outra metade, por 10%. (a) Que proporção uma pessoa acha, em média? (b) Que proporção duas acham, em média, e o que a conta simples prometeria? (c) Quantas pessoas são necessárias para achar, em média, pelo menos metade dos defeitos difíceis?
:::

::: solucao
(a) $(0{,}9 + 0{,}1)/2 = 50\%$. (b) Os fáceis escapam com chance $0{,}01$, e os difíceis, com $0{,}81$. São vistos $(0{,}99 + 0{,}19)/2 = 59\%$. A conta simples daria $1 - 0{,}5^2 = 75\%$. (c) Queremos $1 - 0{,}9^k \ge 0{,}5$, ou $k \ge \ln 0{,}5 / \ln 0{,}9 \approx 6{,}6$. São sete pessoas. É muito para uma folha. Sai mais barato dar a uma pessoa a tarefa específica de procurar aquele tipo de defeito.
:::

::: exercicio Quando a seta de cima não inventa caminhos
Considere a operação de subir setas de nível. Prove: se, em cada caixa, qualquer pedaço que recebe uma seta de fora alcança todos os pedaços que mandam setas para fora, então todo caminho entre caixas diferentes no desenho de cima corresponde a um caminho entre pedaços embaixo.
:::

::: solucao
Tome um caminho de caixas $A_0 \to A_1 \to \dots \to A_n$. Cada seta de cima vem de alguma seta de baixo: existem $s_i$ em $A_i$ e $e_{i+1}$ em $A_{i+1}$ com $s_i \to e_{i+1}$, para $i = 0, \dots, n-1$. Comece em $s_0$ e chegue a $e_1$. Em $A_1$, o pedaço $e_1$ recebe uma seta de fora, e $s_1$ manda uma para fora. Pela hipótese, há um caminho de $e_1$ a $s_1$. De $s_1$ passa-se a $e_2$, e assim por diante, até $e_n$, em $A_n$. Emendando os trechos, temos um caminho de um pedaço de $A_0$ a um pedaço de $A_n$.

A hipótese descreve uma caixa **coesa**, em que tudo o que entra pode influenciar tudo o que sai. Uma Agenda que mistura ficha e lembrete, sem ligação entre eles, falha na hipótese. O desenho de cima fica menos confiável justamente nas caixas que fazem coisas demais.
:::

## Um caso de qualificação: o diagrama da rede Jatobá
A rede Jatobá, fictícia, liga onze bancos de leite humano. Em três dias, uma auditora da secretaria de saúde vai usar o diagrama de contêineres para decidir se o rastreio do leite, da doadora ao bebê, é confiável. O desenho tem onze caixas e catorze setas, e a data de dois anos atrás.

O que se sabe:

- A seta entre **Cadastro** e **Laboratório** diz "sincroniza". Célia, que programa, afirma que o Cadastro envia os dados à noite. Os registros da última semana mostram chamadas nos dois sentidos, durante o dia. O documento antigo diz que o Laboratório busca.
- A caixa **Cálculo de validade** aparece como contêiner. Bento, da operação, diz que ela "já foi um serviço, e hoje ninguém sabe".
- Existe uma **planilha** em que três bancos anotam transferências de frascos. Ela não está no desenho. A coordenadora pede que não apareça: "vai parecer que é improvisado".
- Um modelo de linguagem gerou uma versão nova a partir do código. Ela tem 34 caixas, não traz a planilha e mostra o Cálculo de validade dentro do Laboratório.
- Há uma pessoa disponível por seis horas ao todo.

::: exercicio O que você entrega em três dias?
Escreva: (1) a ordem do que faria nas seis horas e o que deixaria de fazer; (2) o que escreveria na seta entre Cadastro e Laboratório se a dúvida não se resolver; (3) o que diria à coordenadora sobre a planilha; (4) que uso faria do desenho gerado; (5) uma situação em que a sua escolha estaria errada.
:::

::: solucao
Há mais de uma resposta defensável. Uma delas:

**1.** Uma hora para ler o desenho em voz alta com alguém que não o conhece e com Bento. Duas para seguir **um frasco real** da doadora ao bebê, do lado de quem opera, anotando por onde ele passa. É o que a auditora vai querer saber, e o caminho mais curto para achar omissões. Uma para a seta do Cadastro. Uma para redesenhar só o caminho do frasco, com seis ou sete caixas. Uma para a leitura final e a ficha. Fica sem conserto o que não toca o rastreio: o desenho grande vai anexo, com a data antiga e o aviso "não revisado".

**2.** "troca dados de doadora; sentido e horário em verificação", com a data em que a resposta chega. Os registros provam que existe conversa nos dois sentidos. Não provam quem começa cada uma nem para quê. Escrever a versão de Célia seria trocar uma ambiguidade por um possível fato incorreto.

**3.** Que a planilha **precisa** aparecer. Um rastreio com um trecho fora do desenho é exatamente o que a auditora procura, e ela pode encontrar a planilha em qualquer um dos três bancos. O argumento para a coordenadora: desenhada, ela é um risco conhecido, com plano. Omitida, é uma ocultação. Se a ordem for omitir, quem desenha deve recusar assinar a ficha e dizer por quê, por escrito.

**4.** Usá-lo como lista de conferência contra omissões, e não como entrega. A posição do Cálculo de validade dentro do Laboratório é um indício bom, a confirmar com Bento. A ausência da planilha mostra o limite: o código não sabe do que as pessoas fazem à mão.

**5.** Se a auditora quiser avaliar a segurança de toda a rede, e não o rastreio, uma folha com sete caixas esconderia sistemas que ela precisa ver. Perguntar a ela qual é a decisão, antes de tudo, custa um telefonema.

**Critérios de correção.** *Suficiente:* separa o que está mudo do que está errado, e não inventa um verbo para fechar a seta. *Bom:* parte do caminho do frasco, e não da ordem das caixas, e explica o que deixou de fazer. *Excelente:* trata o pedido da coordenadora como questão ética com consequência para a paciente, usa o desenho gerado como evidência parcial e reconhece que os registros não resolvem a dúvida sobre quem começa. *Insuficiente:* redesenha as onze caixas, "atualiza" a data sem conferir ou deixa a planilha de fora em silêncio.
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Trocar rótulos vagos por verbos com objeto reduz conclusões erradas em um diagrama de contêineres, ou só o deixa com cara de melhor?

**Método.** Use um sistema fictício com seis caixas e sete setas. Faça duas versões que mudem **apenas** os rótulos: vagos ou específicos. Sorteie a versão de cada participante. Peça que respondam a oito afirmações com "verdadeiro", "falso" ou "o desenho não diz". Inclua quatro que a versão vaga não permite responder. Peça também uma nota de clareza.

**Dado.** O principal é a proporção de respostas "verdadeiro" ou "falso" quando a certa era "o desenho não diz". Ela mede a adivinhação, que é o dano desta aula. O secundário é a diferença entre a nota de clareza e os acertos.

**Tamanho.** Para distinguir 55% de 75% de pessoas que adivinham ao menos uma vez, com 80% de chance de perceber a diferença e 5% de alarme falso, são cerca de 90 pessoas por versão. Com vinte por grupo, o resultado serve de piloto, e não de resposta.

**Ameaças à validade.** Quem recebe a opção "o desenho não diz" passa a desconfiar mais do que no trabalho. Os verbos específicos também são mais longos, e o tamanho pode ajudar por si: inclua uma terceira versão com rótulos longos e vazios. Estudantes de computação leem diagramas de um jeito, e clientes, de outro.

**O que mudaria a conclusão.** Se as pessoas marcarem "o desenho não diz" diante de "usa", o rótulo vago engana menos do que esta aula supõe. O problema dele seria a demora, e o conselho ficaria mais brando.

# lembrar
## O que está firme, o que é provável e o que é aposta
**Firme.** Uma seta sem texto e uma seta com "usa" não eliminam leitura nenhuma. Uma caixa desenhada ao lado do que a contém é contada em dobro. O desenho resumido pode mostrar um caminho que não existe. Essas três afirmações se demonstram.

**Provável.** Setas fazem a leitora procurar uma história de funcionamento. Rótulos com verbo e objeto parecem menos ambíguos. Rótulos e nomes reais melhoram as respostas de quem vai construir. Uma pessoa sozinha deixa passar boa parte dos defeitos. Há experimentos para cada uma, quase todos com estudantes e com desenhos vizinhos dos nossos, e não com diagramas de contêineres.

**Aposta.** Que consertar os níveis e os verbos de um diagrama C4 leve a decisões melhores. Não encontramos um estudo que meça isso. Nesta busca também não apareceu nenhum experimento que mude **só** o nível misturado e mantenha o resto. A regra se apoia no argumento da dupla contagem, e não em medida.

## Três discussões que continuam
**Lista de conferência ou reflexão?** A lista do modelo C4 pergunta se cada coisa está presente. Adriana Damian, Clarisse de Souza e Tayana Conte seguiram outro caminho. As diretivas delas, criadas no doutorado de Damian na Universidade Federal do Amazonas, pedem que a pessoa que desenha pense em quem vai consumir o desenho: diga a verdade, diga o necessário e não mais, diga com ordem, diga com clareza [@damian2021b, p. 4]. O grupo as avaliou com 105 participantes da indústria e da universidade e relata menos defeitos nascidos de mal-entendido [@damian2021]. Quem avaliou foram as próprias autoras, e do resumo da tese não se tira o tamanho do efeito. As duas abordagens se completam: a lista é boa para quem revisa, e a reflexão, para quem ainda vai desenhar.

**Desenhar ou gerar?** Um diagrama tirado do sistema não omite o que está rodando. Também não sabe por que cada ligação existe. A proposta de Latifaj e colegas fica no meio: a pessoa continua desenhando na ferramenta de sempre, e o programa avisa, sem bloquear, sobre elementos sem tipo, sem rótulo ou soltos [@latifaj2026, p. 3-5]. O desenho gerado é melhor contra omissão. O desenhado é melhor contra ambiguidade. Um time que tem os dois pode comparar um com o outro, e a diferença é a lista de trabalho.

**Rigor desde o começo ou só no fim?** Cobrar legenda de um rabisco de quadro mata a conversa. Deixar o rabisco virar documento sem conserto engana a parceira. O gatilho que propomos é a viagem: **quando o desenho sair da sala em que nasceu, ele precisa passar pela leitura.** É um critério da aula, tirado da observação de que os problemas aparecem fora do contexto original [@latifaj2026, p. 1].

## Perguntas em aberto e como investigar cada uma
**O nível misturado muda as conclusões?** *Método:* o mesmo sistema em duas versões, com e sem um componente entre os contêineres, em sorteio. *Dado:* quantas máquinas, times e contratos a pessoa diz que existem. *Ameaça:* quem conhece o modelo C4 desconfia da caixa estranha e corrige de cabeça. *Mudaria a conclusão:* nenhuma diferença nas contagens, sinal de que as pessoas resolvem a mistura sozinhas.

**Uma seta com interrogação produz perguntas ou descrédito?** *Método:* enviar a equipes reais desenhos com dúvidas escritas ou escondidas. *Dado:* número de perguntas e nota de confiança no documento. *Ameaça:* na primeira vez, a novidade chama atenção. *Mudaria a conclusão:* menos confiança e nenhuma pergunta a mais. A ficha com "não sabemos" teria de ser repensada.

**A leitora de fora continua de fora por quanto tempo?** *Método:* a mesma pessoa lê uma versão nova por mês, durante seis meses, e a cada mês uma estreante lê também. *Dado:* defeitos plantados que cada uma acha. *Ameaça:* a pessoa aprende os truques de quem planta. *Mudaria a conclusão:* se a veterana não piorar, o rodízio perde o motivo de atenção, e fica só o de justiça.

## Uma folha para a segunda-feira
1. Escolha o diagrama que mais viaja. Pode ser o que vai para fornecedores ou o da página de boas-vindas.
2. Leia o título em voz alta. Ele diz o tipo, o assunto e a data?
3. Procure uma caixa que esteja dentro de outra e apareça ao lado dela. Tire-a, ou desenhe a contenção. Suba as setas dela.
4. Liste o que está rodando e compare com as caixas. Anote as sobras dos dois lados.
5. Decida o que a ponta da seta quer dizer e escreva na legenda.
6. Transforme cada seta em frase com verbo e objeto. Onde não souber, ponha interrogação.
7. Peça a duas pessoas que leiam: uma que nunca viu o sistema e uma que o opera. Fique em silêncio.
8. Escreva na ficha o que ficou de fora, o que não se sabe e quem leu por último.
9. Marque no calendário a próxima caminhada do desenho até o sistema.

**Se você é quem recebe o desenho.** Devolva frases. "Entendi que a Agenda grava a visita e avisa o motorista. É isso?" Uma frase errada mostra o defeito melhor do que "está confuso", e custa menos à pessoa que desenhou.
