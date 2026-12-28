# ideia
## Uma regra decidida antes de conhecer o caso
A primeira passada mostrou uma conferência que lê um plano e responde. Há um nome antigo para a escolha que ela representa, e ele vem do direito.

O economista e jurista Louis Kaplow separou dois modos de dar conteúdo a uma ordem. Em uma **regra**, o conteúdo é decidido antes de as pessoas agirem: "proibido passar de 90 por hora". Em um **padrão**, ele é decidido depois, por quem julga: "proibido dirigir em velocidade excessiva" [@kaplow1992, p. 559-560]. A diferença entre os dois, para ele, está em *quando* o trabalho de definir é feito, e não em ser rígido ou brando.

"Recurso acima de 1.000 por mês pede uma conversa" é uma regra. "Use os recursos com responsabilidade" é um padrão. O custo muda de lugar. Na regra, alguém gasta tempo uma vez, para escrever bem. No padrão, gasta-se tempo em cada caso, para interpretar. Daí sai a primeira consequência prática: **a frequência decide**. Para situações que se repetem com o mesmo jeito, a regra compensa. Para o caso raro, com circunstâncias próprias, o padrão costuma ser melhor [@kaplow1992, p. 563].

::: definicao Regra de custo no código, nesta aula
Uma função escrita, guardada e versionada como programa, que recebe a **descrição** de uma mudança de infraestrutura e devolve uma de três respostas: passa, não passa ou precisa de uma pessoa. Ela responde **antes** de o recurso existir, do mesmo modo para todos, e diz por quê.
:::

Três partes dessa definição serão defendidas ao longo da aula. A palavra *descrição* avisa que a regra lê um texto, e não o futuro. As *três* respostas, em vez de duas, evitam o erro do preço zero. E o *por quê* separa uma regra que ensina de uma que irrita.

## Quanto uma regra precisa ser usada para se pagar
A ideia de Kaplow cabe em uma conta. Escrever, testar e manter a regra custa $F$. Cada caso tratado por ela custa $r$. Cada caso tratado por conversa custa $s$. Com $n$ casos, a regra ganha quando

$$ F + n\,r \le n\,s \quad\Longleftrightarrow\quad n \ge \frac{F}{s - r} $$

Com números inventados: a regra custa 2.000 para nascer, um caso pela regra custa 2, e pela conversa, 60. O ponto de virada é $2.000/58$, ou 35 casos. Uma empresa com dez mudanças por mês chega lá em três meses e meio. Uma com uma mudança por mês leva quase três anos, e até lá a regra envelheceu.

A conta responde a uma pergunta que quase nunca se faz: *devemos automatizar isto?* Para "todo recurso precisa de dono", que vale para todos os planos, sim. Para "a mudança do banco principal para outra região", que acontece uma vez, chame as pessoas.

## Toda regra curta erra para os dois lados
Uma regra que cabe em uma linha trata igual coisas que não são iguais. Kaplow dá um exemplo com produtos químicos: uma norma que cobra o mesmo de todos desestimula os inofensivos e desestimula de menos os perigosos [@kaplow1992, p. 591]. "Acima de 1.000" faz isso. Barra o treino que se paga em três semanas e deixa passar o recurso de 900 que ninguém usa.

A reação natural é acrescentar condições: menos se for de dados, menos se for fim de mês, menos se o time for novo. O autor lembra o preço. O detalhe só melhora o comportamento se as pessoas o conhecem na hora de agir. Se ninguém entende a regra complicada, paga-se por ela sem ganhar nada, e a simples era melhor [@kaplow1992, p. 592].

Um teste para a sua equipe: peça a três pessoas que publicam toda semana que digam, sem consultar, o que a regra barra. Se erram, a próxima condição a acrescentar vai piorar o resultado.

## Impedir antes, corrigir depois
A aula [aula:operarcusto] trata do que se faz com um gasto que já corre. Aqui a ação vem antes. Quando compensa cada uma?

| | Antes de criar | Depois de criar |
|---|---|---|
| o que se sabe | o tipo, a quantidade, o dono declarado | o uso e o gasto de verdade |
| quanto custa errar | o tempo de reescrever um texto | os dias até alguém ver, mais o conserto |
| quem é afetado pela regra | todos, inclusive quem está certo | quem se desviou |
| o que escapa | o que depende do uso | o que não volta atrás |

A terceira linha é a menos lembrada. A conferência posterior incomoda quem errou. A regra anterior passa na frente de **todo mundo**, e a maioria não tinha problema nenhum. O preço dela é pago por inocentes, em espera e em irritação. Por isso ela precisa ser rápida e precisa errar pouco.

Steven Shavell fez a mesma pergunta sobre segurança: quando fixar uma norma antes, e quando deixar a pessoa responder pelo dano depois? Ele apontou quatro coisas que decidem: quem conhece melhor o risco, se quem causa o dano tem como pagar por ele, se há chance de ninguém ser cobrado e quanto custa administrar cada caminho [@shavell1984]. Lemos o resumo do artigo.

Passe a nuvem por esse filtro, em uma leitura desta aula. Sobre o motivo de uma máquina, Túlio sabe mais do que Wanda: ponto para o depois. Sobre a chance de ninguém ser cobrado, o recurso sem dono é o caso perfeito: ponto para o antes. Uma equipe pequena que gera uma fatura de 50 mil não tem como compensar o erro: ponto para o antes. A regra do dono e a regra do valor nascem de razões diferentes, e por isso merecem forças diferentes.

Junte as linhas e aparece um critério. Barre antes o que é caro por dia, difícil de desfazer e visível no texto. Deixe para depois o que só o uso revela. O dono em branco é o caso mais claro do primeiro grupo: custa dez segundos para corrigir no plano e, na fatura, exige descobrir quem saiu da empresa.

## Em que idioma a regra é escrita, e o que isso garante
A prática se chama **política como código**: a regra sai do meio dos programas e passa a viver em arquivos próprios, em uma linguagem feita para isso [@cutler2024, p. 2]. Os ganhos são os de qualquer programa: histórico, revisão, teste e uma resposta igual para a mesma entrada.

Nem toda linguagem garante o mesmo. A Cedar, criada na AWS para decidir acesso, foi desenhada com duas propriedades que valem como lista de compras. A primeira: nada é permitido por padrão. A segunda: a ordem em que as regras são lidas não muda a decisão. As propriedades foram demonstradas com um assistente de provas [@cutler2024, p. 2-3]. O artigo é de quem fez a linguagem, e a prova é pública.

Para custo, traduza assim. **O que a regra faz com o que não reconhece?** Se a resposta é "deixa passar", você tem um buraco, e a próxima parte mostra como ele aparece sem ninguém escrever nada errado. **Duas regras em ordem diferente dão o mesmo resultado?** Se não dão, ninguém consegue prever a resposta lendo uma delas.

## Três forças, e a que falta escolher
A mesma regra pode agir com forças diferentes. A documentação do Sentinel, da HashiCorp, distingue três níveis: **aviso**, em que a falha é registrada e a mudança segue; **obrigatória com exceção**, em que alguém autorizado pode liberar, e isso fica registrado; e **obrigatória sem exceção**, em que só retirando a regra se passa [@sentinel2026]. No Azure, a distinção equivalente é entre os efeitos *audit*, que registra, e *deny*, que recusa [@azurepol2026]. As páginas foram lidas em 28/12/2026.

Repare em uma escolha de desenho do Sentinel: a força fica **fora** do texto da regra [@sentinel2026]. O mesmo "acima de 1.000" pode avisar em teste e barrar em produção. Isso permite estrear uma regra como aviso e endurecê-la depois, sem reescrever nada.

A Cajueiro usa a segunda força no valor e a terceira no dono. Faz sentido: existe motivo legítimo para uma máquina cara, e não existe motivo legítimo para um recurso de ninguém.

## Vizinhos com que se confunde
**Limite de orçamento.** Age sobre dinheiro já gasto, com atraso de até um dia ou mais. Está em [aula:operarcusto].

**Cota do fornecedor.** Um teto de quantidade aplicado na hora pelo serviço. Não conhece dono nem motivo. É a rede embaixo da regra.

**Aprovação de mudança.** Uma pessoa lê cada caso. A parte "Quebre de propósito" traz o que se mediu sobre isso.

**Exceção e alçada.** Quem pode aceitar um risco, por quanto tempo e com que registro é o tema de [aula:apetite] e [aula:alcada]. Aqui, a exceção aparece como parte da regra.

**Conserto do molde.** Se o molde que todos copiam já nasce com o tipo certo e o campo de dono, há menos o que barrar. É o parente mais barato da regra, e volta em "Linha a linha".

# imagine
## O que a barra do túnel acerta
Ela é passiva, barata e igual para todos. Fica antes do ponto sem volta. E a resposta é imediata: a pancada acontece enquanto a motorista ainda está dirigindo, com o caminho na cabeça e um retorno à direita.

## O que ela esconde
**A barra mede uma coisa só.** Altura. Um caminhão baixo e pesado demais passa por ela e racha a ponte adiante. A regra de custo mede preço de tabela, e deixa passar o recurso barato que vai transferir dados o mês inteiro.

**A carga pode ser dividida.** Quem quer levar cinco metros de altura faz duas viagens de dois e meio. A barra nunca vê a soma. Isso acontece com pedidos de infraestrutura e, como veremos, com compras do governo.

**Existe a estrada velha.** Se há um desvio sem barra, os caminhões altos vão por ele. A barra parece funcionar perfeitamente, porque nada bate nela.

**A ambulância também é alta.** Uma barra não distingue urgência. Se o único jeito de passar é derrubá-la, alguém a derruba na pior hora, e ela não é recolocada.

**Ninguém pergunta quem escolheu a altura.** Ela foi medida quando o túnel abriu. Depois, o asfalto foi refeito duas vezes, e o vão diminuiu dez centímetros.

Cada um desses cinco pontos vira uma seção adiante.

# preveja
## A regra pega o que se vê no texto
A pergunta da folha era quantos recursos passam. Faça uma pergunta mais difícil: que tipo de desperdício uma regra que só lê texto consegue achar?

Uma dissertação de mestrado da Universidade de Groningen testou isso. O autor analisou 567 mudanças em arquivos de infraestrutura de 414 projetos abertos, encontrou três bons hábitos e sete maus hábitos de custo, e escreveu regras automáticas para quatro deles [@bolhuis2024, p. 14, 21, 45]. Depois mediu o acerto.

| O que a regra procura | De cada 100 avisos, certos | De cada 100 casos, achados |
|---|---|---|
| tabela de banco com capacidade fixa demais | 82 a 100 | 93 a 100 |
| tipo de máquina de geração antiga | 67 a 80 | 52 a 60 |
| armazenamento sem regra de descarte | 11 a 14 | 100 |

Os intervalos juntam as duas ferramentas testadas. A quarta regra, que procurava projetos sem alerta de orçamento, existia em uma ferramenta só e acertou 32 de cada 100 [@bolhuis2024, p. 39]. O próprio autor avisa que a segunda coluna é pessimista: um defeito real que ninguém tinha corrigido contou como engano, e vários eram achados legítimos [@bolhuis2024, p. 40, 46].

A tabela contraria a intuição de que uma regra é boa ou ruim em bloco. A primeira linha pode barrar. A terceira, com um acerto em cada sete a nove avisos, só pode sugerir. **A força da regra acompanha o acerto dela**, e isso se decide regra por regra.

## O maior desperdício é quase invisível no texto
Outro estudo, da Polytechnique Montréal, definiu sete sinais de desperdício em arquivos de infraestrutura e perguntou a 19 profissionais se cada um era má prática. Reservar recurso demais ganhou quase por unanimidade, com 94,7%. Em seguida procurou os sinais em mais de 26 mil arquivos abertos. O campeão das opiniões apareceu em 0,01% deles [@kosbar2025, p. 1, 10-11].

As pessoas estão erradas? É mais provável que o texto não diga. Um arquivo mostra que a máquina tem 16 núcleos. Não mostra que ela usa dois. "Demais" é uma relação entre o que se pediu e o que se usa, e só metade dela está escrita.

Essa é a fronteira da aula. A regra no plano pega o recurso sem dono, o tipo proibido, a geração velha, a soma alta. O tamanho exagerado precisa do uso medido, assunto de [aula:otimizar].

## Cinco previsões que costumam falhar
**"Vai barrar os irresponsáveis."** Quem mais bate na regra é quem mais publica. Em geral, é quem mais trabalha com infraestrutura.

**"O preço do plano é o que vamos pagar."** O plano estima o que tem preço por hora. O que depende de uso fica de fora. A estimativa de custo da HashiCorp mostra uma lista de recursos **não estimados** ao lado do total, e avisa que o preço de alguns é imprevisível [@hcpcusto2026]. Leia essa lista antes de ler o total.

**"Se nada foi barrado, está tudo certo."** Pode ser que tudo esteja certo. Pode ser que ninguém esteja usando o caminho com barra.

**"Um limite por recurso controla o gasto."** Doze mudanças de 190 por mês ficam todas abaixo de 200. Somadas, são 2.280 por mês a mais. Nenhuma pediu conversa.

**"A exceção é um caso raro."** É uma medida da qualidade da regra. Quando mais da metade dos bloqueios termina em exceção, a regra está perguntando errado.

# rodar
## Por que dois minutos mudam tudo
A cena começou com uma resposta em dois minutos. Parece um detalhe de velocidade. Existe um relato que sugere que é o centro da questão.

Uma equipe do Facebook tinha uma ferramenta que achava defeitos em programas. Primeiro, ela rodava à noite, sobre o código inteiro, e gerava uma lista. A equipe escolheu de 20 a 30 defeitos, entregou às pessoas mais indicadas e esperou. Quase ninguém corrigiu nada. Então mudaram uma coisa: a ferramenta passou a comentar na hora da revisão, sobre a mudança que a pessoa estava fazendo. A proporção de defeitos corrigidos foi de perto de zero para mais de 70% [@distefano2019, p. 1, 3].

A análise era a mesma. A taxa de engano também. Mudaram o **momento** e o **destinatário**. As explicações que as próprias pessoas deram foram duas: ninguém precisou largar o que fazia para lembrar de um problema antigo, e o aviso chegava a quem tinha acabado de causar aquilo [@distefano2019, p. 3].

É um relato de quem construiu a ferramenta, sem grupo de comparação, e fala de defeitos, e não de custo. O salto é grande demais para ser ignorado mesmo assim. Para a Cajueiro, ele muda a prioridade: uma lista mensal perfeita de recursos caros provavelmente vale menos do que uma regra modesta no plano.

O Google chegou ao mesmo lugar por outro caminho. Primeiro tentou um painel com os defeitos achados toda noite, e quase ninguém o abriu. Depois organizou uma semana de mutirão, com centenas de pessoas. Elas examinaram 3.954 avisos e corrigiram 16% deles [@sadowski2018, p. 61]. Só quando a análise entrou no compilador e na revisão ela virou hábito.

Quem já fez um "mutirão de custo" reconhece a cena. Ele rende uma foto boa e um punhado de máquinas desligadas, e em três meses a lista está do mesmo tamanho.

### Cinco lugares para a mesma regra
Se o momento importa tanto, vale listar os momentos possíveis.

| Onde a regra roda | A pessoa ainda pensa nisso? | O que a regra sabe | Força que combina |
|---|---|---|---|
| no editor, enquanto escreve | sim, neste segundo | só o arquivo aberto | sugestão |
| na máquina dela, antes de enviar | sim | o projeto inteiro | sugestão, sem plateia |
| na revisão do plano | sim, e quem revisa também | o plano, com a diferença | aviso ou bloqueio |
| na porta do fornecedor | talvez | um recurso por vez | negação do que não tem defesa |
| depois, à noite | não | tudo o que existe | aviso ao dono |

A velocidade decide se os dois primeiros lugares são possíveis. Na dissertação de Groningen, uma ferramenta levava em média menos de meio segundo para examinar um projeto, e a outra, cerca de trinta [@bolhuis2024, p. 42]. Com meio segundo, dá para responder enquanto a pessoa digita. Com trinta, ela já trocou de janela.

A mesma regra pode rodar em mais de um lugar. A recusa pública da revisão fica rara quando a sugestão discreta veio antes.

### Uma razão que não se sustenta tão bem
Costuma-se justificar a regra antecipada com outra frase: "quanto mais tarde se acha um problema, mais caro fica consertar". Ela é repetida desde os anos 1970. Um estudo procurou o efeito em 171 projetos de software, de 2006 a 2014, e não o encontrou: resolver mais tarde não custava, de modo consistente, mais esforço [@menzies2016, p. 1]. Os projetos seguiam todos um mesmo método disciplinado, e os autores discutem esse limite [@menzies2016, p. 3].

O argumento desta aula não precisa daquela frase. Desligar uma máquina em março dá o mesmo trabalho que em janeiro. O que encarece é o **aluguel pago no meio**. Um defeito parado em um programa pode não custar nada enquanto ninguém tropeça nele. Um recurso esquecido custa todo dia.

## Três respostas, calculadas
Túlio, Noel e Íris mandam um plano com uma novidade: a máquina `enorme`, sem preço na tabela. O programa abaixo faz a conta da Cajueiro com duas estratégias. A ingênua usa zero quando falta o preço. A cuidadosa trabalha com o menor e o maior custo possíveis. Rode e troque os números.

```python rodar
INF = float("inf")
LIMITE = 1000
precos = {"pequena": (50, 50), "média": (100, 100), "gigante": (2400, 2400), "banco": (300, 1400)}
plano = [
    ("loja", "pequena", 4, "Íris"),
    ("treino", "gigante", 1, "Túlio"),
    ("teste", "média", 2, ""),
    ("busca", "enorme", 3, "Íris"),
    ("pedidos", "banco", 1, "Noel"),
]


def ingenua(tipo, qtd):
    preco = precos.get(tipo, (0, 0))[0]
    return "barra" if preco * qtd > LIMITE else "passa"


def cuidadosa(tipo, qtd, dono):
    menor, maior = precos.get(tipo, (0, INF))
    menor, maior = menor * qtd, maior * qtd
    if not dono:
        return "barra: sem dono"
    if menor > LIMITE:
        return f"barra: {menor} > {LIMITE}"
    if maior <= LIMITE:
        return "passa"
    return f"revisa: de {menor} a {maior}"


print("pedido   ingênua  cuidadosa")
for nome, tipo, qtd, dono in plano:
    print(f"{nome:8} {ingenua(tipo, qtd):8}", cuidadosa(tipo, qtd, dono).replace("inf", "?"))
```

A coluna ingênua aprovou a máquina `enorme`. A cuidadosa sabe que o custo está entre zero e "não sei", e manda para revisão. Compare com o banco de dados, cujo preço depende do uso: entre 300 e 1.400 por mês. O limite de 1.000 cai dentro da faixa, e a resposta honesta é uma pergunta sobre o uso.

```svg alt="Quatro linhas contra um limite de 1.000. Loja é um ponto em 200, treino um ponto em 2.400, busca uma faixa pontilhada sem fim e pedidos uma faixa de 300 a 1.400 que cruza o limite" legenda="Olhe a posição de cada marca em relação ao tracejado. Ponto ou faixa inteira à esquerda passa, inteira à direita barra, e a que cruza pede uma pessoa. Valores inventados."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><path d="M184 40V276" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="184.0" y="28" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">limite 1.000</text><text x="14" y="71" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">loja</text><circle cx="114" cy="66" r="9" fill="#34d399"/><text x="131.6" y="71" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">passa</text><text x="14" y="127" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">treino</text><circle cx="307" cy="122" r="9" fill="#fb8b8b"/><text x="289.2" y="127" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">barra</text><text x="14" y="183" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">busca</text><path d="M96 178H325" stroke="#facc15" stroke-width="9" stroke-linecap="round" stroke-dasharray="1 15"/><text x="228.0" y="166" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">revisa</text><text x="14" y="257" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">pedidos</text><path d="M122 252H219" stroke="#facc15" stroke-width="9" stroke-linecap="round"/><text x="228.0" y="240" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">revisa</text><rect x="92" y="190" width="262" height="22" fill="#0f1419"/><text x="96.0" y="206" font-size="15" text-anchor="start" fill="#a9b7c6">sem preço: de zero a não sei</text></svg>
```

Três respostas parecem um luxo. Elas são o que separa "a regra aprovou" de "a regra não tinha opinião". No mundo de duas respostas, essas duas frases têm a mesma cor.

## A conversa que o limite deve abrir
O limite de 1.000 abriu uma conversa de cinco minutos, e a máquina ganhou data para sair. De onde vem o 1.000? A maioria das equipes escolhe um número redondo. Dá para fazer melhor com três estimativas.

Seja $w$ o custo de parar uma pessoa e pedir uma conversa, contando a espera. Seja $s$ a fração do custo que a conversa costuma tirar, em média, incluindo as vezes em que não tira nada. Seja $m$ quantos meses o recurso viveria. Uma conversa sobre um pedido de $x$ por mês rende $s\,x\,m$. Ela compensa quando

$$ x \ge \frac{w}{s\,m} $$

Com números inventados: um pedido de aprovação simples custa 60, a conversa tira 5% em média, e o recurso vive seis meses. O limite é $60/(0{,}05 \times 6) = 200$. Um bloqueio, que para o trabalho e envolve mais gente, custa 300: o limite é 1.000. São os dois números da Cajueiro.

A fórmula ensina mais do que o resultado. **Se a espera cair pela metade, o limite certo cai pela metade.** Uma equipe que responde em uma hora pode perguntar mais vezes sem prejudicar ninguém. E o contrário: se a resposta passar a levar três dias, o limite de 200 ficou baixo demais, mesmo que nenhum preço tenha mudado.

O número mais incerto é $s$. Meça: das últimas vinte conversas, em quantas o pedido mudou, e quanto?

## O que um país aprendeu pedindo autorização
A medicina faz essa pergunta em escala. Nos Estados Unidos, planos de saúde exigem **autorização prévia** para certos remédios: a médica preenche um formulário e justifica. É uma regra de custo que age antes.

Um estudo aproveitou o fato de que parte das pessoas pobres e idosas é distribuída por sorteio entre planos com regras diferentes. A exigência reduziu o uso do remédio em 27%. Metade das pessoas afetadas foi para outro remédio parecido. A outra metade ficou sem nenhum. O gasto caiu cerca de 100 dólares por pessoa ao ano, e a papelada custou cerca de 10 [@brot2026, p. 1-3].

Pela conta do dinheiro, dez para um, a regra funciona. Continue lendo. Os autores simularam a mesma exigência para **todos** os remédios. Aí a papelada passaria do que se economiza. O ganho existe porque a regra foi posta onde o preço é alto e os usuários são poucos [@brot2026, p. 3]. É a fórmula do limite, observada longe da computação.

E há o que a conta não mostra. Metade ficou sem remédio, e os autores não conseguem dizer o que isso fez com a saúde: a margem de erro inclui tanto uma piora importante quanto uma melhora [@brot2026, p. 33]. **Uma regra de custo mostra o que economizou e não mostra o que impediu.** Na Cajueiro, o equivalente é o experimento que Túlio desiste de pedir. Ele não aparece em relatório nenhum.

## A primeira semana, vista por quem é barrado
Noel mudou de atitude porque a recusa vinha com motivo e saída. A pesquisa sobre burocracia tem palavras para isso. Paul Adler e Bryan Borys distinguiram procedimentos **coercivos**, feitos para obrigar e à prova de erro, de procedimentos **habilitadores**, que ajudam a pessoa a dominar a tarefa. O resumo que usamos vem de uma revisão de 2019, que lista quatro princípios que separam um do outro [@bisbe2019, p. 12]. A coluna da direita é leitura desta aula.

| Princípio | Regra coerciva | Regra habilitadora |
|---|---|---|
| reparo | "negado" | "negado: falta o dono; preencha `dono` na linha 14" |
| transparência interna | a regra é um segredo da plataforma | o texto da regra está a um clique |
| transparência global | a pessoa vê só a recusa | a pessoa vê o gasto do time e por que o limite existe |
| flexibilidade | contornar é infração | há exceção com motivo, data e resposta no mesmo dia |

A mesma verificação, o mesmo limite, a mesma recusa. O que muda é o que a pessoa consegue fazer depois. A revisão acrescenta um ponto que protege contra autoengano: quem decide se a regra ajuda ou oprime é **quem trabalha com ela**, e não quem a desenhou [@bisbe2019, p. 12]. Pergunte a Noel, e não a Wanda.

# linhas
## Linhas 1 e 2: três respostas são o mínimo honesto
A regra 1 compara um custo com um limite. O custo de um plano quase nunca é um número só. Ele é uma faixa: do menor valor possível ao maior, dado o que ainda não se sabe. Com um preço desconhecido, a faixa vai de zero a infinito. Vale provar qual é a melhor regra que se pode escrever sobre faixas.

::: teorema A regra de três respostas é a melhor possível
Seja o custo verdadeiro um número qualquer da faixa $[a, b]$, e $L$ o limite. A regra "passa se $b \le L$; barra se $a > L$; revisa nos outros casos" nunca aprova o que ultrapassa o limite nem barra o que cabe nele. E toda regra com essa garantia revisa ao menos os mesmos casos.
:::

::: demonstracao
**Nunca erra.** Se $b \le L$, todo custo da faixa cabe no limite, e aprovar está certo. Se $a > L$, todo custo da faixa ultrapassa, e barrar está certo.

**Não dá para revisar menos.** Suponha $a \le L < b$. O custo verdadeiro pode ser $a$, que cabe, ou $b$, que não cabe. Uma regra que aprova esse plano erra quando o custo é $b$. Uma regra que o barra erra quando o custo é $a$. A que nunca erra só pode revisar.
:::

A prova tem uma consequência que muda o trabalho da equipe. **O jeito de reduzir a fila de revisão é estreitar a faixa**, e não afrouxar a regra. Saber que o banco terá no máximo 200 mil leituras por mês corta o topo da faixa e resolve o caso sem reunião.

Isso pode ser parcialmente automatizado. Pesquisadores mostraram que o próprio desenho da infraestrutura limita o uso: se cada pedido que entra gera no máximo três gravações, um milhão de pedidos gera no máximo três milhões. Eles transformaram essas ligações em restrições e as entregaram a um programa que as resolve, em mais de mil arquivos reais [@qiao2024, p. 1-3]. A limitação que registram é importante: não havia estimativas reais de uso para comparar, porque esse dado é segredo de empresa [@qiao2024, p. 9].

A mesma faixa serve para erro de estimativa. Se os seus planos costumam errar até 20% para cima ou para baixo, um plano de 900 tem custo entre 720 e 1.080. Com limite de 1.000, só passa direto o que foi estimado em até 833, e só barra direto o que passou de 1.250. Entre os dois, a precisão da estimativa não sustenta a certeza da regra.

## Como o buraco do preço zero aparece sozinho
A equipe da aula escreveu "sem preço, use zero". Ninguém precisa escrever isso para cair no mesmo buraco. Veja uma regra em Rego, a linguagem do Open Policy Agent. O trecho serve para leitura e não é executado aqui.

```rego
package custo

import rego.v1

deny contains msg if {
    some r in input.recursos
    data.precos[r.tipo] * r.quantidade > 1000
    msg := sprintf("%s passa de 1.000 por mês", [r.nome])
}

revisar contains msg if {
    some r in input.recursos
    not data.precos[r.tipo]
    msg := sprintf("%s: tipo sem preço na tabela", [r.nome])
}
```

Leia só a primeira regra: "negue se o preço vezes a quantidade passa de 1.000". O que acontece com a máquina `enorme`, que não está na tabela? O preço não existe. A documentação da linguagem explica que um valor inexistente é *indefinido*, e que uma comparação com algo indefinido também é indefinida [@rego2026]. A condição não é falsa. Ela não acontece. A regra não produz nenhuma recusa, e um sistema que aprova quando não há recusas aprova.

Ninguém escreveu "use zero". O silêncio da linguagem fez o mesmo papel. É por isso que a segunda regra precisa existir: ela pergunta explicitamente pelo que falta.

A lacuna não é rara. A documentação sobre planos do Terraform lista três coisas que podem não estar disponíveis na hora de conferir: valores calculados só na aplicação, blocos que dependem da execução e resultados de certas funções [@opaterraform2026]. Para cada campo que a sua regra lê, pergunte: *e se ele vier vazio?* Escreva um teste com o campo vazio antes de escrever o teste com o campo certo.

## Linha 3: a tabela é uma dependência com prazo de validade
"Preços por mês: pequena 50, média 100, gigante 2.400." Toda regra de valor carrega uma tabela, e ela envelhece de três modos. O fornecedor muda o preço. A empresa negocia desconto. Surgem tipos novos.

O terceiro é o pior, porque o tipo novo costuma ser o mais procurado. A parte curta manda revisar a tabela com mais de 90 dias. Acrescente um sinal que não depende de calendário: **quantos planos por semana caíram em "preço desconhecido"**. Se o número sobe, a tabela está velha hoje, tenha a idade que tiver.

E o desconto? Uma regra que usa preço de tabela, em uma empresa com 30% de desconto, barra cedo demais. Isso pode ser bom. O limite não precisa ser contábil. Ele precisa ser **estável e explicável**. Escolha preço de tabela para a regra e preço negociado para o relatório, e escreva qual é qual.

## Linha 4: a soma que a regra por recurso não vê
"Vinte e uma pequenas já passariam de 1.000." A observação da parte curta esconde um problema geral. Se a regra olha uma coisa por vez, quem quiser passar divide.

::: teorema Dividir vence qualquer limite por pedido
Seja uma regra que aprova todo pedido de custo até $L$, com $L > 0$, olhando um pedido por vez. Qualquer total $X$ passa, dividido em $\lceil X/L \rceil$ pedidos. Se a regra compara com $L$ a **soma** dos pedidos do mesmo grupo na mesma janela de tempo, dividir não muda a decisão final.
:::

::: demonstracao
Divida $X$ em $\lceil X/L \rceil$ partes iguais. Cada uma custa no máximo $L$ e é aprovada.
Com a soma, o total acumulado depois do último pedido é $X$, qualquer que seja a divisão. Se $X > L$, em algum pedido a soma ultrapassa $L$, e ali a regra para.
:::

```svg alt="Três cenas. Um pedido de 2.400 cruza a linha do limite e é barrado. Três pedidos de 800 ficam antes da linha e passam. A soma dos três cruza a linha e abre conversa" legenda="O tracejado é o mesmo limite de 1.000 nas três cenas. O dinheiro é igual em todas; muda o que a regra decide comparar."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">um pedido de 2.400</text><text x="14" y="122" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">três pedidos de 800</text><text x="14" y="216" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">soma do trimestre: 2.400</text><rect x="14" y="40" width="283" height="36" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="344" y="64" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">barra</text><rect x="14" y="134" width="94" height="14" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="14" y="152" width="94" height="14" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="14" y="170" width="94" height="14" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="344" y="164" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">passa</text><rect x="14" y="228" width="91" height="36" rx="6" fill="#3b3413" stroke="#facc15" stroke-width="3"/><rect x="108" y="228" width="91" height="36" rx="6" fill="#3b3413" stroke="#facc15" stroke-width="3"/><rect x="203" y="228" width="91" height="36" rx="6" fill="#3b3413" stroke="#facc15" stroke-width="3"/><text x="344" y="252" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">conversa</text><path d="M132 36V82" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M132 130V188" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M132 224V270" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="5 4"/><text x="140.0" y="102" font-size="15" text-anchor="start" fill="#a9b7c6">limite 1.000</text></svg>
```

Isso não é suspeita de má-fé. Pedidos pequenos são boa prática de engenharia. A regra é que confundiu "mudança pequena" com "impacto pequeno".

O governo brasileiro convive com o mesmo problema há décadas. Compras de baixo valor dispensam licitação. Um estudo com dados de 2013 a 2020 encontrou cerca de 17 vezes mais compras logo abaixo do limite do que logo acima, e umas cinco vezes mais do que se esperaria sem o efeito do limite. O caminho era fragmentar compras parecidas [@fazio2023, p. 4, 14-15].

A Lei 14.133, de 2021, responde com a segunda metade do teorema. O parágrafo 1º do artigo 75 manda somar o que a unidade gastou no ano e o que foi gasto com objetos de mesma natureza [@lei14133]. Texto consultado no portal da Câmara em 28/12/2026. Traduzido: a janela é o ano, o grupo é a unidade e o ramo de atividade.

Para a Cajueiro, a tradução é uma linha a mais na conferência: *quanto este time já somou neste trimestre, com esta mudança incluída?* A soma aparece no comentário de todo plano. Só acima de um valor ela pede conversa. As doze mudanças de 190 passam a ter uma décima segunda que diz: "com esta, são 2.280 por mês a mais desde outubro".

## A diferença tem dois sinais, e um tipo que engana
Um plano não só cria. A descrição que o Terraform produz marca, para cada recurso, a ação: criar, alterar, apagar, ou apagar e criar de novo, nas duas ordens possíveis [@tfjson2026]. Uma regra de custo que soma só o que nasce ignora três situações.

**A substituição.** Trocar uma máquina por outra pode manter o preço e, ainda assim, deixar as duas ligadas por algumas horas. Para uma máquina comum, isso não pesa. Para um banco grande, com cópia dos dados, pode durar dias.

**A queda.** Um plano que reduz 2.000 por mês passa por qualquer limite e recebe elogio. Ele pode estar apagando a cópia de segurança. Uma redução grande merece a mesma pergunta que um aumento grande: *o que deixa de existir?* A regra de custo é uma das poucas que veem isso, e quase nunca é escrita para olhar para baixo.

**A troca de categoria.** Sai uma máquina de 400, e entra um serviço cobrado por uso. O plano mostra −400. A faixa verdadeira vai de −400 a um valor que depende de quanto se usar. O certo é revisar, e o placar verde diz o contrário.

A Cajueiro acrescentou uma linha: diferença acima de 200 **para cima ou para baixo** pede um olhar.

## Em que moeda está o limite?
Para empresas brasileiras há uma pergunta a mais. Parte dos serviços de nuvem tem preço em dólar, e o orçamento é em reais. Se o limite é de 1.000 reais e a tabela é convertida todo dia, uma alta de 10% no câmbio faz um pedido de 910 passar a ser barrado. Ninguém mudou nada.

Há duas escolhas honestas. Limite na moeda da tabela: a regra fica estável, e finanças acompanha o câmbio em outro lugar. Limite em reais com **câmbio fixo do trimestre**: a regra conversa com o orçamento e não treme todo dia. A terceira, câmbio do dia, é a que aparece quando ninguém escolhe. Ela produz recusas que a pessoa não consegue explicar, e regra inexplicável perde respeito depressa.

## Linhas 5 e 6: o dono que é um nome e o dono que responde
A regra 2 exige dono. Noel escreveu o próprio nome em dez segundos. A regra verificou que o campo tem texto. Ela não verificou que a pessoa existe, que aceitou e que ainda trabalha ali.

Endureça em degraus, do mais barato ao mais caro:

| Degrau | O que se confere | O que ainda escapa |
|---|---|---|
| campo preenchido | há algum texto | "teste", "a definir", "eu" |
| valor de uma lista | o time existe no cadastro | o time não sabe |
| time, e não pessoa | sobrevive a férias e demissão | time que foi extinto |
| confirmação periódica | alguém responde "é nosso" | quase nada |

O terceiro degrau costuma ser o melhor negócio. O nome de uma pessoa vence quando ela muda de área. Os onze testes de 200 da história eram de gente que já tinha mudado de equipe. Todos tinham dono no papel.

## Quanto uma regra precisa acertar para barrar
"Errar pouco" precisa de um número. O Google publicou o dele, e ele depende da força. Na revisão de código, onde o aviso é uma sugestão, uma análise pode ter até 10% de **enganos efetivos**. No compilador, onde a falha interrompe o trabalho de todos, nenhum: a análise nunca deve parar um programa correto [@sadowski2018, p. 62].

A palavra *efetivo* guarda a ideia mais útil do artigo. Um engano efetivo é um aviso diante do qual a pessoa **não fez nada**. Se a regra estava tecnicamente certa e ninguém entendeu, conta como engano. Se estava errada e a pessoa melhorou algo mesmo assim, não conta [@sadowski2018, p. 59]. Quem julga é quem recebe.

Cada aviso lá tem um botão "não foi útil". Quando a proporção desses cliques passa de 10%, a análise é desligada até alguém consertá-la [@sadowski2018, p. 63]. A regra tem um dono, e o dono pode perdê-la.

Leve os três números para o custo:

- uma regra que **barra** só entra se, em semanas de observação, não barrou ninguém por engano;
- uma regra que **avisa** pode errar uma vez em dez;
- uma regra que passa disso é **desligada**, e não "mantida por segurança".

Nessa régua, a regra 2 da Cajueiro está pronta para barrar. A regra 1, que barra pedidos legítimos por desenho, só cabe porque a exceção é rápida. E a regra do descarte de arquivos, com um acerto em sete a nove, não deveria nem comentar.

## A regra também é um programa, e tem propriedades para testar
Exemplos de teste conferem casos. Há uma propriedade que vale conferir sempre.

::: definicao Regra monótona
Uma regra de custo é **monótona** se acrescentar gasto a um plano nunca melhora a resposta. Na ordem "passa, revisa, barra", o plano maior recebe resposta igual ou mais severa.
:::

Seria de esperar que toda regra fosse assim, e muitas não são. Um limite sobre a *média* por máquina deixa de barrar quando se juntam máquinas baratas. Um desconto automático "acima de dez recursos, só avisa" premia quem engorda o plano.

::: teorema Juntar regras monótonas mantém a propriedade
Se cada regra de um conjunto é monótona e a resposta final é a mais severa entre todas, então o conjunto é monótono, e a ordem de leitura das regras não importa.
:::

::: demonstracao
Seja $P$ um plano e $P'$ o mesmo plano com gasto a mais. Para cada regra $i$, a resposta $R_i(P')$ é ao menos tão severa quanto $R_i(P)$. O máximo de uma lista não diminui quando nenhum dos seus itens diminui. Logo $\max_i R_i(P') \ge \max_i R_i(P)$. O máximo também não depende da ordem dos itens.
:::

A consequência é um teste que se escreve uma vez: pegue planos reais, acrescente um recurso ao acaso e confira que a resposta não ficou mais branda. Ele acha erros que ninguém pensou em procurar. E o teorema diz o que evitar: exceções escritas como "se X, então ignore as outras regras" quebram a segunda hipótese. Exceção boa é um registro que muda **uma** regra, para **um** recurso, até **uma** data.

## O que uma boa recusa contém
Reúna o que a aula mostrou em um texto só. A mensagem abaixo é a versão da Cajueiro.

| Peça | Texto |
|---|---|
| o quê | `treino` não passa: 2.400 por mês, limite de 1.000 |
| por quê | acima desse valor, conversamos antes; uma destas ficou ligada o ano passado inteiro |
| como resolver sozinho | dez máquinas médias custam 1.000 e passam, se o trabalho puder ser dividido |
| como pedir exceção | responda com motivo e data de fim; Wanda decide hoje |
| o que a regra não viu | o custo de transferência de dados não está na conta |

A última linha é rara e vale muito. Uma regra que declara o próprio ponto cego ensina a pessoa a olhar para ele, e evita que "passou" seja lido como "está barato".

## Mudar a regra sem abrir um buraco
Seis meses depois, alguém reescreve a regra para ficar mais legível. Como saber se ela ainda barra o mesmo?

Testes com exemplos ajudam e deixam frestas. A pergunta completa é: *existe algum plano que a versão antiga barrava e a nova aprova?* Para a linguagem Cedar, isso tem resposta automática. As regras são traduzidas para fórmulas de lógica, e um programa procura um pedido em que as duas versões discordem. Se acha, mostra o contraexemplo. Se não acha, elas são equivalentes, e os autores provam que o método não erra para nenhum dos lados [@cutler2024, p. 6-7, 17].

Você provavelmente não tem essa ferramenta para custo. Dá para chegar perto sem ela. Guarde os planos dos últimos três meses, com a resposta que cada um recebeu. Rode a versão nova sobre todos. Leia **cada** diferença, uma por uma, e classifique: era o que queríamos mudar, ou é surpresa? Uma surpresa já impede a publicação.

O mesmo exame serve para mudar o limite. Antes de ir de 1.000 para 1.500, liste os pedidos do trimestre que passariam a entrar direto. Se são doze, leia os doze. A discussão sai do número redondo e vai para casos com nome.

## O que ficou mais caro quando o limite subiu
O Brasil fez esse experimento em escala. Em junho de 2018, o limite das compras pequenas do governo federal passou de 8.000 para 17.600 reais. O estudo já citado comparou órgãos que costumavam comprar logo acima do limite novo com os demais. Os mais expostos passaram a comprar mais abaixo da linha e a pagar mais pelo mesmo produto: 4% a mais para cada dez pontos de exposição. Quando se leva em conta a qualidade da marca, o efeito cai para 2,6% e deixa de se distinguir do acaso [@fazio2023, p. 16-17].

Leia as duas metades. Subir o limite mudou o comportamento de quem estava perto dele, e só de quem estava perto. E parte do que parecia desperdício era preferência por coisa melhor. Para a sua regra, isso dá um roteiro de avaliação: compare os times que viviam perto do limite com os que viviam longe, antes e depois. É mais informativo do que olhar a fatura inteira.

## O molde barra mais do que a barra
Existe um jeito de precisar menos da regra. Se a plataforma oferece um molde que já nasce com tipo pequeno, campo de dono obrigatório, desligamento à noite em teste e regra de descarte, a maioria dos planos passa sem ninguém pensar nisso. A pessoa que precisa de outra coisa muda o molde, e a mudança é a informação.

O caso do Google contado em [aula:operarcusto] usou essa força: o ajuste automático virou padrão para serviços pequenos, com direito de sair, quase sem reclamação [@rzadca2020, p. 12].

A psicologia mediu a força do que já vem marcado. Uma metanálise de 58 estudos, com mais de 73 mil participantes, encontrou efeito médio de 0,68 desvio, bastante grande para esse tipo de pesquisa. Encontrou também muita variação, com alguns estudos sem efeito. O padrão pesa mais quando parece uma recomendação de quem o escolheu [@jachimowicz2019]. A tradução é direta: o molde precisa dizer *por que* aquele tamanho.

Compare os dois caminhos em um mês com 100 planos. Sem molde, 30 falham, e cada um custa uma ida e volta. Com molde usado em 80 planos, sobram 20 feitos à mão, dos quais 6 falham. A regra é a mesma. O número de pessoas interrompidas caiu cinco vezes. Os números são inventados, e a proporção é o que importa: **cada recusa repetida é um pedido de melhoria no molde.**

# quebre
## O bloqueio que funcionou bem demais
Uma regra que barra é melhor do que uma que avisa? Um experimento respondeu que sim, e foi interrompido por causa disso.

Dois hospitais da Filadélfia queriam evitar a receita conjunta de dois remédios que interagem de modo perigoso. Avisos comuns eram ignorados. Em 2006, 1.981 profissionais foram sorteados em dois grupos: um recebia um bloqueio quase total, o outro seguia a prática comum. No grupo do bloqueio, a resposta desejada veio em 57,2% das vezes. No outro, em 13,5% [@strom2010].

O estudo terminou antes da hora. Quatro pacientes do grupo do bloqueio tiveram o tratamento atrasado, e precisavam dele com urgência [@strom2010].

```svg alt="Duas barras: resposta desejada em 13,5% dos casos na prática comum e em 57,2% com o quase bloqueio. Embaixo, quatro figuras de pessoas marcam os pacientes com atraso no grupo do bloqueio" legenda="Compare o ganho em cima com o preço embaixo. Os dois vieram da mesma regra. Dados do resumo do experimento de 2006 e 2007."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">resposta desejada</text><text x="14" y="58" font-size="15" text-anchor="start" fill="#e6edf3">prática comum</text><rect x="14" y="66" width="300" height="20" rx="5" fill="#17202c"/><rect x="14" y="66" width="40" height="20" rx="5" fill="#6aaeff"/><text x="324" y="82" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">13,5%</text><text x="14" y="116" font-size="15" text-anchor="start" fill="#e6edf3">quase bloqueio</text><rect x="14" y="124" width="300" height="20" rx="5" fill="#17202c"/><rect x="14" y="124" width="172" height="20" rx="5" fill="#facc15"/><text x="324" y="140" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">57,2%</text><text x="14" y="190" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">pacientes com atraso</text><circle cx="30" cy="212" r="7" fill="#fb8b8b"/><path d="M21 240q0-16 9-16t9 16z" fill="#fb8b8b"/><circle cx="60" cy="212" r="7" fill="#fb8b8b"/><path d="M51 240q0-16 9-16t9 16z" fill="#fb8b8b"/><circle cx="90" cy="212" r="7" fill="#fb8b8b"/><path d="M81 240q0-16 9-16t9 16z" fill="#fb8b8b"/><circle cx="120" cy="212" r="7" fill="#fb8b8b"/><path d="M111 240q0-16 9-16t9 16z" fill="#fb8b8b"/><text x="150" y="234" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">4, e o estudo parou</text></svg>
```

A regra estava certa em geral e errada em quatro casos. Quem a escreveu conhecia a interação perigosa. Não conhecia a paciente. Lemos o resumo do estudo, e não o texto inteiro.

Uma revisão posterior, com 32 estudos de bloqueios em sistemas de saúde, dá o quadro maior. Nos quatro que compararam bloqueio e aviso, o bloqueio foi melhor em três. Onze relataram efeitos indesejados: pessoas que passaram a evitar o caminho bloqueado, mais alertas e atraso no cuidado. Os estudos com boa experiência citavam participação forte de quem usa e ajustes sucessivos [@powers2018].

Traga para o custo três decisões:

- **Bloqueio exige uma saída que funcione às três da manhã.** Se o serviço caiu e a correção precisa de uma máquina grande, a regra não pode depender de Wanda acordar. Uma saída de emergência, com registro e revisão no dia seguinte, é parte da regra.
- **Meça o atraso, e não só o acerto.** "Quantos planos barramos" é a metade boa. "Quanto tempo ficaram parados, e o que esperava por eles" é a outra.
- **Procure quem parou de bater na barra.** Evitar o caminho é o efeito colateral mais silencioso.

## A estrada velha continua aberta
A Cajueiro barra no plano. O que acontece com quem cria um recurso clicando no painel do fornecedor?

Seja $c$ a fração dos recursos que nasce pelo caminho conferido, e $d$ a fração dos problemas que a regra acha nesse caminho. O que ela impede, no total, é $c \times d$. Com 60% pelo caminho e uma regra que acha 95%, impede 57%. Melhorar a regra até 100% leva a 60%. Levar 90% dos recursos para o caminho, com uma regra pior, que acha 70%, leva a 63%.

**Uma regra mediana no caminho de todos vence uma regra excelente no caminho de alguns.** Antes de refinar, meça $c$: compare a lista de recursos que existem com a lista do que foi criado por plano. A diferença é a estrada velha.

Fechá-la é trabalho do fornecedor, e não da conferência. Uma política de negação no Azure recusa o pedido por qualquer caminho [@azurepol2026]. Na AWS, uma política da organização limita o que as contas podem fazer. A documentação avisa que ela não vale para a conta de gestão e recomenda testar em poucas contas antes de aplicar a todas [@awsscp2026]. Consulta de 28/12/2026.

A divisão de tarefas fica assim: o fornecedor nega pouco e para todos, como tipos proibidos e regiões fora do país. A conferência no plano explica muito e para quem publica. Quem usa só o primeiro recebe mensagens ruins. Quem usa só o segundo tem uma porta aberta ao lado.

## Quarenta regras boas formam um portão ruim
A primeira regra deu certo, e vieram outras: região, etiqueta, versão, criptografia, tamanho, horário. Cada uma erra em 1% dos planos. Nenhuma parece culpada.

Se os erros forem independentes, a chance de um plano correto ser parado por alguma delas é $1 - 0{,}99^{k}$. Com cinco regras, 5%. Com quarenta, **33%**. Um em cada três planos bons para no portão. Para manter 5% com quarenta regras, cada uma teria de errar perto de uma vez em mil.

Os erros verdadeiros não são independentes, e o número exato muda. A direção fica: o acerto exigido de cada regra cresce com o número de vizinhas. Daí uma política que parece dura e protege todas: **para entrar uma regra que barra, outra sai ou vira aviso.** Um portão tem orçamento de paciência, e ele é de todos.

## A fila da exceção decide se a regra é justa
A regra da Cajueiro só é defensável porque a exceção sai no mesmo dia. Isso depende de folga. Suponha que Wanda consiga tratar dez pedidos por dia, e que eles cheguem ao acaso. O tempo médio até a resposta, no modelo de fila mais simples, é $1/(10 - \lambda)$ dias, com $\lambda$ pedidos chegando por dia. A prova está em [aula:fila].

| Pedidos por dia | Ocupação de Wanda | Espera média |
|---|---|---|
| 6 | 60% | um quarto de dia |
| 9 | 90% | um dia |
| 9,5 | 95% | dois dias |

De seis para nove pedidos, a carga sobe 50% e a espera quadruplica. A fila não avisa antes. Um dia ela está ótima, e no mês seguinte os times descobriram a estrada velha. Acompanhe a ocupação de quem decide exceções, e não só o tempo médio do mês passado. Quando passar de uns 70%, mude o limite, divida o plantão ou automatize a exceção que se repete.

## O comitê que não reduz falhas
Se a regra automática erra, por que não uma pessoa lendo cada mudança? A pesquisa mais citada sobre o assunto vem do programa DORA. No relatório de 2019, quem respondeu que mudanças importantes precisavam da aprovação de um comitê externo ou de uma chefia tinha 2,6 vezes mais chance de estar no grupo de pior desempenho de entrega. Os autores procuraram a contrapartida esperada, menos falhas, e não a encontraram [@dora2019, p. 50].

O mesmo relatório dá, de passagem, o exemplo desta aula. Sugere revisão por colegas combinada com limites automáticos, como impedir uma mudança que aumente o custo de computação ou armazenamento acima de certo valor [@dora2019, p. 49].

Dois cuidados. É uma pesquisa por questionário, com quem quis responder, e mostra associação. Empresas com problemas criam comitês, e então a seta pode apontar ao contrário. E o resultado fala de aprovar **cada** mudança. O relatório reserva ao comitê outro papel, o de decidir trocas que exigem a liderança [@dora2019, p. 51]. Um limite que separa os casos é o que permite ao comitê fazer só isso.

## A economia que ninguém consegue mostrar
Toda regra que barra é cobrada por resultado, e a conta mais comum está errada. Ela soma o valor dos pedidos recusados. Faça a conta honesta com um caso inventado.

Túlio pediu uma máquina de 2.400 por mês, sem data. Depois da conversa, saiu a mesma máquina, por três semanas. O que a regra economizou?

| Jeito de contar | Conta | Resultado |
|---|---|---|
| valor barrado | 2.400 × 12 meses | 28.800 |
| pedido menos criado, no ano | 2.400 × (12 − 0,7) | 27.120 |
| o que teria acontecido sem a regra | alguém notaria na fatura, em dois meses | 2.400 × (2 − 0,7) = 3.120 |

A terceira linha é a única que responde à pergunta. Ela exige um palpite sobre o que teria acontecido, o **contrafactual**, e por isso quase nunca aparece. Escreva o palpite e a razão dele. "Dois meses, porque foi o que levamos nas últimas três vezes" é um número discutível. Os 28.800 parecem firmes e não têm base.

Há dois efeitos que nem a terceira linha vê, e eles puxam para lados opostos.

**O pedido que não foi feito.** Quem sabe da regra já pede menor. É economia de verdade, e não deixa rastro. Também é onde mora o experimento abandonado.

**O pedido inflado.** Quem sabe que vai ser cortado pede a mais. A regra corta, anuncia a economia, e todos ficam no ponto em que estariam. Se os pedidos sobem e os cortes sobem juntos, desconfie. Como provar a economia de um corte, em geral, é assunto de [aula:antifinops].

## Menos liberdade nem sempre é menos desperdício
A história das compras brasileiras tem uma segunda metade, que complica a primeira. Comprar com mais liberdade, logo abaixo do limite, saía 16,6% mais caro para o mesmo produto. Cerca de dois quintos dessa diferença vinham de produtos de melhor qualidade. Hospitais que usaram a liberdade para comprar remédios essenciais melhores tiveram mortalidade menor entre internados [@fazio2023, p. 1, 3]. O autor também encontrou favorecimento a empresas com ligação política [@fazio2023, p. 3-4]. As duas coisas são verdade ao mesmo tempo.

Uma tese de doutorado da PUC-Rio olhou outro momento: a pandemia, quando a lei permitiu mais compras sem licitação, acima dos limites comuns. Os municípios usaram a liberdade, sobretudo para itens de emergência. A autora não encontrou sinal de que isso levasse a fornecedores ligados a favorecimento nem a preços maiores em um conjunto de produtos da crise [@sales2024, p. 6].

Nenhum dos dois estudos fala de nuvem. Os dois avisam contra uma leitura apressada da própria regra: **o que ela impede não é automaticamente desperdício.** A máquina cara que Túlio pediu pode ser o jeito mais barato de terminar o trabalho. Uma hora de uma máquina gigante pode custar menos do que três semanas de uma pequena. Regra que olha o preço por mês, e não o custo da tarefa, erra nesse caso sempre para o mesmo lado.

## Quando a regra vira o assunto
Uma regra criada para abrir conversas pode acabar com elas. O sinal é a frase "o plano passou". Passou quer dizer que nenhuma das condições escritas foi violada. Não quer dizer que alguém pensou no custo.

O estudo dos repositórios abertos dá uma medida do ponto de partida. Entre as mudanças motivadas por custo, os rótulos mais comuns eram consciência e economia. O rótulo de política, isto é, regras gerais para evitar gasto excessivo, era raro nas mudanças e não apareceu em nenhuma das 208 discussões [@feitosa2024, p. 8]. A dissertação de Groningen, que continua esse trabalho, conclui que as pessoas agem depois do problema, e que o mesmo mau hábito volta no mesmo projeto [@bolhuis2024, p. 45].

A regra resolve a parte da volta. Ela não cria a consciência que o primeiro estudo achou. Por isso o resultado de uma regra madura não é "zero bloqueios". É a pergunta de custo feita por alguém na revisão, em um plano que passou.

## Quando quem escreve o plano é uma máquina
Até aqui, uma pessoa escrevia o plano e outra o conferia. Uma parte crescente dos planos sai de assistentes de escrita de código. O que muda para a regra?

Um estudo de 2025, revisto em 2026, pediu a seis modelos de linguagem que escrevessem infraestrutura para 153 situações reais. Na primeira tentativa, de 20,8% a 30,2% dos textos funcionavam. Com ciclos de correção automática, a proporção subiu muito. O dado que interessa aqui é outro: só 25,2% dos textos traziam todos os recursos e atributos que o pedido exigia, e a conformidade com regras de segurança foi de 8,4% [@zhang2025, p. 1, 15]. O estudo não mediu custo.

Três inferências, desta aula e não do estudo. A primeira: um texto que **funciona** pode estar longe do que foi pedido, e "funciona" é o que o ciclo automático persegue. Se a regra de custo não estiver no ciclo, o assistente aprende a acertar tudo, menos ela. A segunda: a mensagem de recusa passa a ter dois leitores. "Falta `dono` na linha 14" serve a uma pessoa e a um programa. "Fale com a plataforma" não serve ao programa.

A terceira é a mais séria. Um assistente que recebe "acima do limite" pode resolver dividindo o recurso em dois, porque isso faz a recusa sumir. Não há má intenção, e o teorema da divisão se aplica. A soma por time e por trimestre deixa de ser refinamento e vira o controle principal. E o campo de dono precisa de uma pessoa que aceite. "Criado pelo assistente" é uma forma nova do campo em branco.

## Quem perde
**Quem está começando.** A pessoa nova bate em todas as regras na primeira semana, e cada recusa é pública. Uma conferência que roda na máquina dela, antes de enviar, transforma vergonha em aprendizado.

**Quem pesquisa.** Trabalho exploratório pede recursos estranhos por pouco tempo. Uma regra por mês trata três dias como trinta. Aceite "2.400 por mês, por três dias, 240 no total".

**Quem vira polícia.** Wanda queria uma plataforma boa e passou a ser a pessoa que diz não. Se a fila de exceções tem um nome só, a regra depende de uma pessoa não adoecer. Divida o plantão das exceções entre os times.

**Quem não tem voz no limite.** O valor de 1.000 foi escolhido por quem raramente pede máquina grande. A revisão trimestral do limite precisa de alguém que bate nele.

**Quem aparece no registro.** O histórico de recusas por autora existe e vai tentar alguém. Ele mede quem mexe com infraestrutura, e não quem desperdiça. Some por regra, e não por pessoa.

## O que a evidência sustenta
| Afirmação | O que existe | Confiança |
|---|---|---|
| resposta na hora da revisão é mais atendida do que lista posterior | relato forte de uma empresa, sobre defeitos | média |
| bloquear muda mais do que avisar | experimento com sorteio e revisão, em saúde | alta ali, por analogia aqui |
| bloquear causa atraso e fuga | os mesmos estudos | alta ali, por analogia aqui |
| regra por texto acha geração antiga e configuração fixa | uma dissertação, em projetos abertos | média |
| regra por texto acha tamanho exagerado | quase nada encontrado | baixa |
| limite por pedido gera divisão de pedidos | dados de compras no Brasil | alta ali; em nuvem, não medido |
| regra de custo no plano reduz a fatura | não encontramos estudo com comparação nesta busca | nenhuma |

# agora
## A ficha de uma regra, preenchida
Uma regra que não cabe nesta ficha ainda não está pronta para barrar ninguém. O exemplo é a regra 1 da Cajueiro.

| Campo | Preenchido |
|---|---|
| decisão que ela serve | conversar antes de ligar algo caro |
| o que lê | tipo e quantidade, no plano |
| o que não vê | uso, transferência de dados, desconto |
| limite, e de onde vem | 1.000, com conversa a 300, corte médio de 5%, seis meses |
| resposta quando falta dado | revisão, com resposta no mesmo dia |
| janela da soma | por time, por trimestre |
| força | aviso em teste; obrigatória com exceção em produção |
| exceção | motivo, dono e data; quem decide não é quem pede |
| emergência | passa com registro, revisão no dia seguinte |
| casos de teste | sem preço, sem dono, no limite exato, um centavo acima |
| medida | bloqueios que mudaram o pedido; horas parado |
| fim | três meses com menos de um bloqueio útil por mês |

## Quatro semanas até barrar
**Semana 1: escrever e testar.** Uma regra só, a do dono. Escreva os casos de teste antes. Rode sobre os planos do mês passado.

**Semana 2: rodar calada.** A conferência registra o que *teria* barrado. Leia cada caso com quem enviou o plano.

**Semana 3: avisar.** O comentário aparece no plano, com motivo e conserto. Nada é barrado. Conte quantas pessoas corrigem sem precisar.

**Semana 4: barrar o que não tem defesa.** Só a falta de dono. O valor continua em aviso por mais um mês.

Quantos planos olhar antes de barrar? Se 150 planos passaram pela regra calada e nenhum teria sido barrado por engano, a taxa verdadeira de engano fica abaixo de 2%, com 95% de confiança. A conta é $1 - 0{,}05^{1/150}$, e o atalho é três dividido pelo número de casos. Com 30 planos limpos, o que se sabe é que o engano é menor do que 10%. Isso é pouco para um bloqueio.

**Quando não usar.** Se menos da metade dos recursos nasce por plano, cuide primeiro do caminho. Se há menos de umas 35 mudanças por ano daquele tipo, converse. Se o custo depende quase todo de uso, a regra dará uma falsa tranquilidade: invista no aviso posterior.

## Seis meses na Cajueiro
O caso segue, com números inventados.

**Mês 1.** A regra do dono roda calada. Teria barrado 34 de 120 planos. Wanda lê os 34. Vinte e nove vinham do mesmo molde antigo. Ela conserta o molde e, na semana seguinte, sobram dois.
**Mês 2.** A regra do dono passa a barrar. A do valor começa a avisar. Túlio reclama que a mensagem não diz o que fazer. Ele escreve a nova versão.
**Mês 3.** A regra do valor barra em produção. Nove bloqueios: quatro mudam o pedido, cinco viram exceção com data. Média de espera, três horas.
**Mês 4.** A fatura sobe 11%, e nenhuma regra acusou nada. A causa é transferência de dados entre regiões, que o plano não mostra. A equipe acrescenta uma linha à mensagem: "este plano move dados entre regiões; o custo depende do volume". Não barra. Pergunta.
**Mês 5.** O comentário passa a mostrar a soma do trimestre. O time da loja descobre que quinze mudanças pequenas somam 1.900 por mês. Quatro delas eram testes que ninguém desligou.
**Mês 6.** Revisão do limite, com Túlio na mesa. A espera média é de três horas, e a fórmula dá um limite menor do que 1.000. Eles decidem não baixar. A razão fica escrita: quase todo pedido entre 600 e 1.000 passou sem mudança, e a conversa renderia menos do que os 5% supostos.

Repare no que deu mais resultado. No mês 1, foi o molde. No mês 5, a soma. O bloqueio, que era a ideia original, mudou quatro pedidos.

## Quatro recusas, da pior à melhor
| Mensagem | O que a pessoa faz |
|---|---|
| "Falhou: erro de política 1047." | procura alguém |
| "Custo acima do permitido." | pergunta quanto é o permitido |
| "2.400 por mês, limite de 1.000." | entende, e ainda não sabe como sair |
| "2.400 por mês, limite de 1.000. Dez médias custam 1.000. Se precisa desta, responda com motivo e data; decidimos hoje." | resolve ou pede, sem procurar ninguém |

## Cinco perguntas para um plano que passou
A regra respondeu "passa". Quem revisa ainda tem trabalho, e ele cabe em cinco minutos.

1. **O que deixa de existir?** Procure o que é apagado ou trocado, e não só o que nasce.
2. **O que cresce sozinho?** Escala automática, armazenamento, registros. Qual é o teto, e quem o escolheu?
3. **Que dado passa a viajar?** Entre regiões, para fora, para outra conta.
4. **Quando isto acaba?** Se é teste, a data está escrita?
5. **Quanto este time já somou no trimestre?** Leia o número em voz alta na revisão.

Nenhuma delas pede ferramenta. As perguntas 2 e 3 são as que a regra não consegue fazer, porque a resposta não está no texto. Se uma delas aparece em toda revisão com a mesma resposta, é candidata a virar regra. É assim que uma boa regra nasce: de uma pergunta que as pessoas já faziam bem e cansaram de repetir.

## Exercícios, do básico à qualificação
::: exercicio 1. Regra ou conversa?
Decida e justifique com a frequência e a semelhança dos casos. (a) Todo armazenamento precisa de prazo de descarte. (b) Escolher o banco de dados do novo sistema de pagamentos. (c) Nenhum recurso fora de duas regiões. (d) Usar capacidade que o fornecedor pode retirar a qualquer momento.
:::
::: solucao
(a) Regra, e de aviso: casos frequentes e parecidos, mas a dissertação de Groningen achou poucos acertos para ela. Melhor ainda no molde.
(b) Conversa: acontece uma vez e depende de tudo.
(c) Regra obrigatória, e no fornecedor: vale para todos e não exige interpretação. Confira se há exigência legal sobre onde o dado fica.
(d) Conversa que pode virar regra: para testes, um padrão no molde; para produção, depende de o trabalho aceitar interrupção.
:::

::: exercicio 2. Qual é o limite certo?
Pedir uma conversa custa 90. As conversas tiram 6% do pedido, em média. Os recursos vivem dez meses. (a) Calcule o limite. (b) A resposta passou de duas horas para três dias, e o custo da conversa subiu para 270. E agora? (c) A liderança quer limite de 100 para "educar". O que você responde?
:::
::: solucao
(a) $90/(0{,}06 \times 10) = 150$ por mês.
(b) $270/0{,}6 = 450$. Com a fila lenta, metade das conversas de antes dá prejuízo. O melhor conserto é a fila.
(c) A 100, cada conversa rende $100 \times 0{,}6 = 60$ e custa 90. São 30 de prejuízo por pedido, pagos em tempo de quem trabalha. Se o objetivo é educar, mostre o custo em todo plano, sem pedir nada. A informação custa quase zero.
:::

::: exercicio 3. A faixa e a resposta
Limite de 500. Diga a resposta da regra cuidadosa: (a) três máquinas de 120; (b) um serviço entre 200 e 700; (c) um tipo sem preço; (d) um tipo sem preço, com contrato que garante teto de 400; (e) estimativa de 450, com erro de até 20%.
:::
::: solucao
(a) 360: passa. (b) Revisa. (c) Faixa de zero a infinito: revisa. (d) Faixa de zero a 400: passa, e registre de onde veio o teto. (e) De 360 a 540: revisa.
O item (d) mostra que uma informação de fora pode resolver sem preço nenhum. O item (e) mostra que um número dentro do limite pode não bastar.
:::

::: exercicio 4. Prove o contraexemplo
Uma colega propõe: "barre se a média do custo por recurso passar de 300, e assim ninguém escapa dividindo". Mostre como escapar, e diga o que está errado na ideia.
:::
::: solucao
Um recurso de 2.400 sozinho tem média 2.400 e é barrado. Junte oito recursos inúteis de 10: a média é $(2.400 + 80)/9 = 275{,}6$, e passa. O custo subiu, e a regra ficou contente.
Uma regra de custo deve ser **monótona**: acrescentar gasto nunca pode transformar "barra" em "passa". A soma é monótona. A média não é. Use isso como teste para qualquer regra nova.
:::

::: exercicio 5. Onde gastar o próximo mês?
Hoje, 50% dos recursos nascem pelo caminho conferido, e a regra acha 80% dos problemas que passam por ele. Você tem um mês de trabalho e pode levar o caminho a 75% ou a regra a 98%. O que rende mais? Que fato inverteria a escolha?
:::
::: solucao
Hoje a regra impede $0{,}5 \times 0{,}8 = 40\%$. Melhorar a regra leva a $0{,}5 \times 0{,}98 = 49\%$. Ampliar o caminho leva a $0{,}75 \times 0{,}8 = 60\%$.
A conta supõe que os recursos de fora têm os mesmos problemas dos de dentro. Se o que nasce fora são experimentos de um dia, com pouco custo, ampliar rende menos do que parece. Olhe o valor, e não só a quantidade. Se for o contrário, e os recursos grandes nascem fora, rende mais.
:::

::: exercicio 6. Prova de qualificação: a editora Juçara
Caso fictício, com dados que brigam. Há seis meses, a Juçara barra no plano o que passa de 500 por mês. Foram 1.240 planos e 310 bloqueios. Desses, 262 terminaram em exceção aprovada, e 48 mudaram o pedido. A espera média por uma exceção é de 2,1 dias. O time de plataforma anuncia economia de 1,2 milhão por ano, somando o valor de tudo o que foi barrado. Um levantamento mostra que 22% dos recursos foram criados fora do caminho, e eram 9% antes da regra. A maior alta da fatura no semestre veio de transferência de dados. A segurança quer a regra sem exceção. Dois times querem o fim dela. Escreva a recomendação em uma página.
:::
::: solucao
**O que os números dizem.** Um em cada quatro planos para, e 85% das paradas terminam em "pode". A regra muda o pedido em 48 casos, 15% dos bloqueios. O resto pagou cerca de 550 dias de espera somados. O anúncio de 1,2 milhão conta como economia as 262 exceções aprovadas, que foram gastas. Só os 48 contam, e só pela diferença entre o que se pediu e o que se criou.

**O sinal mais grave** é a passagem de 9% para 22% fora do caminho. Não se prova que a regra causou isso, porque outras coisas mudaram. É o que se espera de uma barra baixa com uma estrada velha ao lado. E a maior alta da fatura está onde a regra não enxerga.

**Resposta defensável A: subir o limite e mostrar a soma.** Usar a fórmula com a espera real. Se cada bloqueio custa 600 em tempo parado, tira 5% e o recurso vive seis meses, o limite é 2.000. Abaixo dele, só o custo no comentário. Somar por time no trimestre. Responder exceções no mesmo dia, com plantão dividido.

**Resposta defensável B: voltar a avisar por um mês.** Se ninguém souber dizer por que os 262 passaram, faltam dados para escolher outro limite. O mês calado, com leitura dos casos, custa pouco. Vence se o registro das exceções não tiver motivo escrito.

**À segurança:** sem exceção, os 262 iriam para a estrada velha. Ofereça a força máxima para o que não tem defesa, como falta de dono, e no fornecedor, para valer em todos os caminhos. **Aos dois times:** a regra continua, com outro limite, e eles entram na revisão trimestral. **À diretoria:** a transferência de dados pede outro instrumento.

| Critério | Pontos |
|---|---|
| lê 85% de exceção como defeito da regra, e não das pessoas | 2 |
| desmonta a economia anunciada e diz como medir a verdadeira | 2 |
| trata o caminho alternativo como risco principal, sem afirmar causa | 2 |
| propõe limite com conta, e não outro número redondo | 1 |
| separa o que merece força máxima do que merece aviso | 1 |
| reconhece que a maior alta está fora do alcance da regra | 1 |
| diz que dado faria mudar de A para B | 1 |

Perde pontos quem decide só entre manter e acabar. Uma terceira resposta pode tirar nota inteira, se enfrentar os 22%.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Uma recusa com conserto sugerido reduz o tempo até o plano ser aceito e a chance de o recurso nascer por outro caminho?

**Método.** Sorteie por time: metade recebe a mensagem curta, metade a completa. A regra e o limite são os mesmos. Meça horas até o plano passar, pedidos de exceção e recursos criados fora do caminho nos 30 dias seguintes.

**A dificuldade.** Mensagens iguais dentro de um time tornam os casos parecidos entre si. Trinta planos de um time valem menos do que trinta planos de trinta times. Com 12 times por grupo, espere enxergar só diferenças grandes. Junte empresas, ou troque a mensagem de todos em datas sorteadas.

**Dado qualitativo.** Dez entrevistas curtas com quem foi barrado. A pergunta central vem da teoria: a regra ajudou você a fazer o trabalho ou atrapalhou?

**Ameaças.** Quem escreve a mensagem melhor pode também responder exceções mais depressa. Separe as duas coisas. Times que sabem do estudo podem caprichar.

**Ética.** O resultado sai por time e por regra. Ninguém recebe uma lista de quem mais foi barrado.

# lembrar
## O debate: barrar ou mostrar?
::: debate A favor de barrar
Aviso se ignora. No experimento dos hospitais, a resposta desejada foi de 13,5% para 57,2% quando o aviso virou bloqueio. O que não tem defesa, como um recurso sem dono, não deveria depender de boa vontade.
:::

::: debate A favor de mostrar
O mesmo experimento parou porque quatro pessoas esperaram o que não podia esperar. Bloqueio cria fuga, fila e pedido de licença. Mostrar o custo na hora da decisão respeita quem conhece o motivo.
:::

A posição desta aula: a pergunta tem uma variável escondida, o acerto da regra. Barre onde ela quase nunca erra e o conserto cabe em um minuto. Mostre em todo o resto, sempre com a soma. E promova uma regra de mostrar para barrar com dados, do mesmo jeito que se promove uma pessoa: depois de vê-la trabalhar.

## O que ainda não se sabe
::: aberto Uma regra de custo no plano reduz a fatura?
**Por que está aberto.** Os estudos que achamos medem se a regra encontra o problema em arquivos, e não o que acontece com o gasto depois. A dissertação que criou as regras registra que não conseguiu verificar quantos dos avisos em projetos ativos eram enganos [@bolhuis2024, p. 46].
**Como investigar.** Entrada escalonada: times recebem a regra em datas sorteadas. O resultado é o custo por unidade de serviço em seis meses, e não o número de bloqueios.
**Ameaça.** O caminho alternativo leva gasto para fora da medida. Inclua a fatura inteira.
**O que mudaria a conclusão.** Um efeito igual com e sem bloqueio diria que a informação faz o trabalho.
:::

::: aberto Quanto uso dá para prever a partir do desenho?
**Por que está aberto.** O método das restrições foi avaliado sem estimativas reais de uso, que são segredo de empresa [@qiao2024, p. 9].
**Como investigar.** Uma empresa compara, em cem mudanças, a faixa calculada no plano com o uso medido depois de 60 dias.
**Ameaça.** Uma faixa muito larga sempre acerta e nunca ajuda. Meça também a largura.
:::

::: aberto O que as recusas impedem de bom?
**Por que está aberto.** Nem o estudo da autorização prévia, com muito mais dados, conseguiu medir o efeito sobre a saúde de quem ficou sem o remédio [@brot2026, p. 33].
**Como investigar.** Perguntar, três meses depois, o que aconteceu com cada pedido que não voltou. Parte terá virado algo melhor. Parte terá sido uma ideia abandonada.
**Ameaça.** A lembrança favorece quem reclama. Procure todos, e não só quem escreveu.
:::

## Perguntas para a segunda-feira
1. Que fração dos nossos recursos nasce pelo caminho conferido?
2. O que a nossa regra responde quando falta um dado? Alguém já testou?
3. De cada dez bloqueios, quantos mudaram o pedido?
4. Quanto o meu time somou neste trimestre, em mudanças que passaram?
5. Às três da manhã, com o serviço fora do ar, como se passa pela regra?

Se você só puder fazer uma, faça a segunda. Ela leva dez minutos, e a resposta costuma surpreender.

## Quatro ideias para levar
**O momento vale mais do que a precisão.** Uma regra modesta na hora da mudança costuma vencer uma lista perfeita no fim do mês.

**Não sei é uma resposta.** Uma regra que só passa ou barra transforma ignorância em aprovação.

**Some.** O que passa em partes chega inteiro na fatura.

**A exceção mede a regra.** Muitas exceções iguais são um recado sobre o limite, e não sobre as pessoas.
