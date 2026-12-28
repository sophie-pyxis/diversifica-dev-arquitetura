# ideia
## Uma alavanca é uma ação sobre a causa de um custo
A primeira passada disse que a alavanca baixa um custo que você sabe medir. Falta a segunda metade: em que ponto ela encosta. Um valor na fatura é o fim de uma cadeia. Antes dele houve um uso, antes do uso houve um pedido, e antes do pedido alguém escolheu como a coisa seria feita. Uma alavanca empurra um desses elos. O nome técnico do elo é **direcionador de custo**: aquilo que, quando muda, faz o custo mudar.

A contabilidade gerencial separa dois tipos. A distinção é atribuída a John Shank e Vijay Govindarajan, e Carsten Scheibye a reconstrói na tese de doutorado que defendeu na Copenhagen Business School. Os direcionadores **estruturais** nascem de escolhas de estrutura, como o tamanho da operação e quanto dela fica dentro de casa. Os de **execução** nascem do modo como o trabalho é feito, dada essa estrutura [@scheibye2015, p. 26-27].

Desligar um servidor parado é execução. Reescrever o sistema é estrutura. A diferença parece acadêmica até você perguntar quem decide, em quanto tempo e com que volta. A alavanca de execução cabe na agenda de Tainá. A estrutural muda contratos, papéis e o modo de trabalhar de outras áreas.

::: definicao Alavanca de custo, nesta aula
Uma ação com cinco informações: o **gasto** em que ela mexe, a **causa** que ela altera, a **economia** esperada por ano, o **custo e o tempo** para fazer e o **caminho de volta**. Sem a causa, é um desejo. Sem o caminho de volta, é uma aposta que ninguém avisou que estava fazendo.
:::

## Quatro perguntas acham quase todas as alavancas
Listas de alavancas costumam vir com quarenta itens. Elas cabem em quatro perguntas, da mais rasa à mais funda. A divisão em quatro é desta aula; as duas primeiras são o assunto de [aula:otimizar].

| Pergunta | O que muda | Na Raiz Forte | Quem precisa concordar |
|---|---|---|---|
| Dá para pagar menos pela mesma coisa? | O preço | Reservar capacidade | Finanças e fornecedor |
| Dá para fazer o mesmo usando menos? | A quantidade | Ajustar o tamanho | A equipe técnica |
| Dá para não fazer? | A demanda | Desligar o que está parado | Quem usava |
| Dá para fazer de outro jeito? | A estrutura | Reescrever o sistema | Quase todo mundo |

Leia a última coluna de cima para baixo. O que torna uma alavanca difícil raramente é a técnica: é o número de pessoas que precisam mudar de hábito para ela funcionar. A planilha da reunião tinha custo e risco. Ela não tinha essa coluna.

A terceira pergunta é a mais barata de responder e a menos feita. A parte "Preveja o resultado" mostra um experimento que ajuda a entender por quê.

## A ideia tem duas árvores genealógicas
**A primeira vem da fábrica.** O governo dos Estados Unidos mantém uma circular sobre engenharia de valor, também chamada de análise de valor. Ela conta que o método surgiu na indústria durante a Segunda Guerra Mundial e foi depois adotado pelos órgãos federais [@omb2013, p. 1]. A pergunta central é sobre a **função**: o que este item faz, e qual é o menor custo ao longo da vida inteira que entrega essa função com qualidade aceitável? [@omb2013, p. 1]

A pergunta muda a conversa. Diante de um servidor, a engenharia de valor não começa por "como pagar menos por ele". Começa por "que função ele cumpre?". Se ninguém sabe responder, a alavanca é a terceira da tabela. Se a função é importante e o jeito é caro, é a quarta. A própria circular admite que o melhor valor pode exigir gastar mais no começo [@omb2013, p. 1]. É o lugar de Bento na reunião.

**A segunda vem da energia.** Para decidir como reduzir emissões, governos e consultorias desenham uma escada: cada degrau é uma medida, a largura diz quanto ela reduz, a altura diz quanto custa por tonelada, e os degraus vão do mais barato ao mais caro. É a **curva de custo marginal de abatimento**. Adrien Vogt-Schilb e Stéphane Hallegatte contam que ela ganhou o grande público com os estudos da McKinsey, a partir de 2007, e que desenhos parecidos já serviram para energia, lixo e água [@vogtschilb2014, p. 3-4].

A folha de Otávio é parente próxima dessa escada, e a pesquisa sobre a curva é a melhor crítica disponível à arte de ordenar cortes. São vinte anos de gente descobrindo onde uma lista ordenada por custo engana. Esta aula empresta três dessas descobertas:

1. A ordem do mais barato ao mais caro pode começar tarde demais o que é lento.
2. Uma razão como "custo por tonelada" pode ordenar ao contrário quando o custo é negativo, ou seja, quando a medida dá lucro.
3. A lista esconde que uma medida muda o efeito da outra.

Outros autores acrescentam à lista a incerteza escondida atrás de um número só e os custos que ficam fora da curva: barreiras institucionais, custo de negociar e tudo o que não é dinheiro [@vogtschilb2014, p. 4]. Quem trabalha com custo de tecnologia vai reconhecer cada item.

## "Impacto" e "risco" escondem quatro números cada um
A aula promete ordenar por impacto e risco. As duas palavras são confortáveis porque cada pessoa ouve a sua versão.

**Impacto** pode ser a economia na planilha, a economia depois de descontar a sobreposição, a economia que aparece na fatura deste ano ou a que continua lá no ano que vem. A circular americana separa mais uma: **economia** é gastar menos do que o projetado, e **custo evitado** é uma ação de hoje que diminui um gasto futuro [@omb2013, p. 2]. As duas são boas. Só a primeira faz a conta cair. A diferença entre economia prometida e economia provada é o assunto de [aula:antifinops].

**Risco** pode ser a chance de não dar certo, o tamanho do estrago, o tempo até perceber o estrago ou o preço de voltar atrás. O risco 1, 2 ou 3 da folha juntou os quatro em um algarismo. A pergunta de Lúcia, "se der errado, como voltamos?", foi boa porque puxou um deles para fora.

::: exemplo O mesmo "risco 2", duas situações
**Reservar capacidade** tem chance pequena de falhar no primeiro mês. O estrago aparece devagar, se o uso cair, e não tem volta até o fim do contrato.

**Trocar o tamanho do banco de dados** pode falhar na primeira segunda-feira de movimento. O estrago aparece em minutos e se desfaz em uma hora.

Quem dá 2 às duas perde a informação que decide: a primeira pede medição antes, a segunda pede alguém de plantão.
:::

## O que fica com as vizinhas
O tempo de retorno, que desempata a fila, tem defeitos próprios, e eles estão em [aula:payback]. Quanto comprar de compromisso é [aula:compromisso]. O corte que não se deve fazer por preço nenhum é [aula:cortar]. A matriz de cores que transforma risco em algarismo está em [aula:matrizrisco]. Escolher entre investimentos grandes é [aula:investir]. Aqui a pergunta é uma só: **com várias ações boas na mesa e poucas mãos, em que ordem elas rendem mais?**

# imagine
## Onde a torneira ajuda e onde ela atrapalha
**Onde acerta.** A torneira que pinga tem as três qualidades de uma boa primeira ação: custa pouco, mostra resultado logo e tem volta. E ela ensina: quem fecha a torneira passa a olhar o relógio de água, e na semana seguinte sabe mais do que sabia.

**Onde engana.** A história sugere que a obra pode esperar para sempre. Se os canos têm data para romper, cada fim de semana gasto com torneiras é um fim de semana a menos de obra. A ordem "primeiro o fácil" é segura quando o difícil não tem prazo.

**O que esconde.** Nas casas de verdade, o conserto pequeno pode atrapalhar o grande. Um documento do sistema europeu de informação sobre cidades inteligentes dá o exemplo: quem troca as janelas sem pensar no isolamento que virá depois pode ficar com molduras do tamanho errado, porque o isolamento cobre parte do vão [@scis2020, p. 9]. A janela nova era boa. Ela tornou a obra seguinte mais cara. O texto chama isso de aprisionamento, e registra que a Agência Internacional de Energia dá um nome a quem só faz o raso: tirar a nata [@scis2020, p. 4].

Em tecnologia, a janela trocada cedo demais é o contrato de três anos assinado no sistema que você pretende aposentar em dois.

# preveja
## Quem está em cima da lista ganha uma vantagem que não mereceu
Você leu a folha da Raiz Forte de cima para baixo. Reescrever estava na primeira linha. Isso importa?

Suresh Muthulingam, Charles Corbett, Shlomo Benartzi e Bohdan Oppenheim responderam com um conjunto de dados raro. Um programa do governo dos Estados Unidos audita fábricas pequenas e médias e entrega a cada uma uma lista de recomendações para gastar menos energia. São mais de 100 mil recomendações, feitas a mais de 13 mil empresas. As que aparecem primeiro na lista são mais adotadas. Descer uma posição tem, em média, o mesmo efeito que encarecer a implantação em pelo menos 17% [@muthulingam2013].

O estudo encontrou também um uso bom para o efeito: listas que vão do melhor para o pior tempo de retorno levam a uma economia potencial maior com o dinheiro que as empresas decidem investir [@muthulingam2013]. É observação de decisões reais, com muitos casos. Como toda observação, ela depende de separar bem a posição da qualidade da ideia. Lemos o resumo, e não o método completo.

A consequência é imediata. **A ordem da folha já é uma recomendação, mesmo quando quem escreveu não quis recomendar nada.** Se a sua lista vem em ordem alfabética, por data de chegada ou por quem mandou primeiro, ela está empurrando alguém. Ordene pelo critério combinado, ou embaralhe e diga que embaralhou.

## Ninguém lembra de tirar
A terceira pergunta da tabela, "dá para não fazer?", costuma faltar nas reuniões. Uma pesquisa de 2021, de Gabrielle Adams e colegas, mostrou em oito experimentos que as pessoas propõem mudanças que acrescentam muito mais do que mudanças que retiram. A equipe francesa de Adrien Fillon repetiu três deles com 477 pessoas, com o plano registrado antes. O padrão voltou: 1.155 ideias de acrescentar, 297 de retirar [@fillon2025].

O detalhe útil é o que mudou o resultado. Metade das pessoas leu um lembrete: você pode acrescentar **ou retirar** coisas. No pedido de melhorar algo, a parcela que propôs pelo menos uma retirada passou de 26,5% para 43,8% [@fillon2025]. Uma frase, e nada mais.

São adultos respondendo pela internet sobre tarefas inventadas, em um texto ainda sem publicação definitiva. A passagem para uma reunião de custos é desta aula. O remédio custa tão pouco que vale o teste: escreva no alto da folha "o que podemos deixar de fazer?" antes de pedir propostas.

## O gesto visível parece maior do que é
Shahzeen Attari e colegas perguntaram a 505 pessoas nos Estados Unidos qual era a coisa mais eficaz que elas podiam fazer para economizar energia. A maioria citou restrições, como apagar luzes. Especialistas recomendam sobretudo equipamentos mais eficientes. Em 15 atividades, as pessoas subestimaram o consumo e a economia em 2,8 vezes, em média. O erro tem forma: pequenos exageros nas atividades de pouco consumo e grandes subestimativas nas de muito [@attari2010].

Achatar assim a escala é perigoso para quem ordena alavancas. As pequenas parecem médias, as grandes também parecem médias, e tudo fica com cara de "vale a pena olhar". Otávio, com o dedo no 900, corrigia esse achatamento. Ele errou no critério e acertou em perguntar pelo tamanho. Antes de discutir qualquer proposta, divida a economia pela conta inteira. Uma ação que tira 0,3% da fatura pode ser certa, e não merece a primeira hora da reunião.

## O custo não desce sozinho quando o movimento cai
Uma previsão comum em orçamento é a simétrica: se a receita sobe 10% e os gastos sobem 6%, então, na queda de 10%, os gastos cairão 6%. Mark Anderson, Rajiv Banker e Surya Janakiraman testaram isso com 7.629 empresas, ao longo de vinte anos. Os gastos de venda, gerais e administrativos subiram em média 0,55% para cada 1% a mais de vendas, e caíram 0,35% para cada 1% a menos [@anderson2003]. Eles chamaram esse comportamento de **custo pegajoso**.

O modelo dos autores explica a diferença por decisão: o recurso não encolhe com a atividade, é a gestão que o ajusta deliberadamente [@anderson2003]. No Brasil, Stephan Bubeck e Micheli Lunardi estudaram 178 companhias abertas entre 2012 e 2021 e encontraram um ingrediente político. Quando a direção está muito protegida no cargo e tem experiência em finanças, os custos sobem mais depressa no crescimento e descem mais devagar na queda. A leitura que fazem é de construção de império [@bubeck2025].

Nenhuma das duas pesquisas fala de servidor. A ponte é desta aula: "quando a campanha acabar, a conta volta ao normal" é uma previsão, e a evidência joga contra ela. Se a queda precisa acontecer, alguém tem de ser a dona dela, com data. Uma alavanca é, no fundo, isto: a decisão que o custo pegajoso não toma sozinho.

# rodar
## A fila tem um preço, e ele se mede em espera
A regra da reunião foi risco primeiro, prazo no desempate. Ela é boa para dormir tranquila. Falta uma informação que nenhuma linha da folha trazia: **quanto tempo de Tainá cada ação consome**. Ela só toca bem duas coisas ao mesmo tempo. Enquanto uma ação espera, a economia dela não acontece.

Chame de $s_i$ a economia por ano da ação $i$ e de $C_i$ o momento em que ela fica pronta, em anos. O que se perde esperando é

$$ P = \sum_i s_i\, C_i $$

Com uma equipe que faz uma ação de cada vez, só a ordem muda o $C_i$. O problema tem nome na pesquisa operacional: sequenciar trabalhos em uma única máquina. A resposta é conhecida como regra de Smith, base de boa parte da área desde então [@hermelin2025, p. 1]. Ela cabe em uma linha.

::: teorema Economia por semana de trabalho
Com uma equipe, ações independentes e duração $t_i$ conhecida, a perda $P$ é a menor possível quando as ações são feitas em ordem decrescente de $s_i/t_i$.
:::

::: demonstracao
Pegue uma fila qualquer em que uma ação $a$ vem logo antes de $b$, e as duas começam no instante $T$. A contribuição das duas para a perda é $s_a(T+t_a) + s_b(T+t_a+t_b)$. Troque as duas de lugar. Nada muda para as outras, porque o par ocupa o mesmo intervalo. A nova contribuição é $s_b(T+t_b) + s_a(T+t_a+t_b)$. A diferença entre a primeira e a segunda é $s_b t_a - s_a t_b$. Ela é positiva, e trocar compensa, exatamente quando $s_b/t_b > s_a/t_a$. Portanto, em uma fila ótima não existe vizinho fora da ordem decrescente de $s/t$. Uma fila sem vizinhos fora de ordem está toda em ordem, e filas que só diferem em empates têm a mesma perda.
:::

A prova usa trocas de vizinhos, como quem arruma livros na estante. O resultado surpreende porque o **custo da ação não aparece**. Ele decide *se* a ação vale a pena. Quando já se decidiu fazer todas, quem manda na ordem é o tempo da equipe.

```svg alt="Dois gráficos de barras empilhadas no tempo. Em cima, a ação pequena vem primeiro e a grande espera oito semanas; embaixo, a grande vem primeiro e a pequena espera" legenda="Cada retângulo é economia parada: a altura é a economia por ano, a largura é a espera até a ação ficar pronta. As duas ações levam quatro semanas. Pôr a grande na frente encolhe a área total de 41,5 para 27,7."
<svg viewBox="0 0 400 376" font-family="system-ui"><rect width="400" height="376" fill="#0f1419"/><rect x="20" y="36" width="130" height="24" rx="0" fill="#facc15" /><text x="85.0" y="53.0" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">60</text><rect x="20" y="64" width="260" height="96" rx="0" fill="#6aaeff" /><text x="150.0" y="117.0" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">240</text><text x="294" y="98" font-size="20" text-anchor="start" fill="#e6edf3" font-weight="700">41,5</text><text x="294" y="118" font-size="15" text-anchor="start" fill="#a9b7c6">perdidos</text><path d="M20 164H292" stroke="#64748b" stroke-width="2"/><text x="150" y="182" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="280" y="182" font-size="15" text-anchor="middle" fill="#a9b7c6">8 semanas</text><rect x="20" y="216" width="130" height="96" rx="0" fill="#6aaeff" /><text x="85.0" y="269.0" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">240</text><rect x="20" y="316" width="260" height="24" rx="0" fill="#facc15" /><text x="150.0" y="333.0" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">60</text><text x="294" y="278" font-size="20" text-anchor="start" fill="#e6edf3" font-weight="700">27,7</text><text x="294" y="298" font-size="15" text-anchor="start" fill="#a9b7c6">perdidos</text><path d="M20 344H292" stroke="#64748b" stroke-width="2"/><text x="150" y="362" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="280" y="362" font-size="15" text-anchor="middle" fill="#a9b7c6">8 semanas</text><text x="20" y="24" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">a pequena primeiro</text><text x="20" y="204" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">a grande primeiro</text></svg>
```

## Quatro ações boas, vinte e quatro filas
O programa abaixo usa uma lista maior, também inventada. Ele compara três regras e depois testa todas as ordens possíveis.

```python rodar
from itertools import permutations

# economia por ano (mil), semanas de trabalho, custo (mil)
acoes = {
    "Licenças": (24, 1, 1),
    "Discos": (180, 6, 30),
    "Bancos": (300, 5, 75),
    "Contrato": (96, 2, 40),
}


def espera(ordem):
    semana = perdido = 0
    for nome in ordem:
        economia, semanas, _ = acoes[nome]
        semana += semanas
        perdido += economia * semana / 52
    return round(perdido, 1)


def fila(chave):
    return tuple(sorted(acoes, key=chave))


payback = fila(lambda n: acoes[n][2] / acoes[n][0])
maior = fila(lambda n: -acoes[n][0])
semana = fila(lambda n: -acoes[n][0] / acoes[n][1])
for nome, ordem in [
    ("menor payback", payback),
    ("maior economia", maior),
    ("por semana", semana),
]:
    print(f"{nome:15}{espera(ordem):7}", *ordem)
todas = [espera(o) for o in permutations(acoes)]
print("melhor e pior de", len(todas), "filas:", min(todas), max(todas))
```

Leia a coluna do número. Ordenar pelo payback mais curto deixa 119,8 mil na mesa, e a pior fila que existe deixa 122,1. A regra que parecia prudente ficou a um passo da última posição. O motivo é a primeira da fila: cancelar licenças se paga em meio mês e economiza 24 por ano. Ela segura por uma semana uma ação de 300.

A maior economia primeiro, a regra de Otávio, ficou perto da melhor. Isso não é uma lei. Mude a duração de "Bancos" de 5 para 20 semanas e rode de novo: a fila por economia desaba.

::: experimento Mexa em um número e tente derrubar a regra
1. Dobre as semanas de uma ação por vez. A ordem "por semana" sempre empata com a melhor?
2. Aumente o custo de "Bancos" de 75 para 750. A fila de payback muda? A de semanas muda? Qual das duas deveria mudar?
3. Acrescente uma quinta ação com 1 semana e economia de 5. Em que lugar ela entra em cada regra?
:::

A resposta da segunda pergunta ensina o limite do teorema. A fila por semana não muda, e mesmo assim gastar 750 para poupar 300 por ano pode não valer. **Primeiro escolha o que entra, com a conta de valor. Depois ordene, com a conta de tempo.** Misturar as duas em uma nota só é o que faz as reuniões girarem em círculo. A versão dessa conta para produtos, com urgência no lugar da economia, é [aula:wsjf].

## Quando duas ações quase empatam, a briga custa mais que o erro
As semanas são estimativas, e estimativas erram. Quanto a de "Bancos" precisa errar para a fila mudar? Ela rende 60 por semana, e a segunda colocada, "Contrato", rende 48. As duas empatam quando 300 dividido pelas semanas dá 48, ou seja, em 6,25 semanas. Um atraso de 25% inverte as duas primeiras posições.

Parece frágil. Agora calcule o preço de errar. A prova do teorema já trouxe a fórmula: trocar dois vizinhos muda a perda em $s_b t_a - s_a t_b$. Aqui, $(300 \times 2 - 96 \times 5)/52 \approx 2{,}3$. São 2,3 mil reais no programa inteiro. **Perto do empate, a ordem é instável e o custo do erro é minúsculo.** As duas coisas vêm da mesma conta: o empate é o ponto em que a diferença se anula.

Isso dá um critério para encerrar discussão. Se duas ações vizinhas têm índices parecidos, sorteie, ou ponha antes a que ensina mais. Guarde a energia da sala para o par em que o índice de uma é o triplo do da outra.

## Fazer duas ao mesmo tempo não é o mesmo que ter duas pessoas
Tainá "só consegue tocar bem duas ao mesmo tempo". Essa frase da reunião pode querer dizer duas coisas, e elas têm contas opostas.

**Uma pessoa alternando entre duas ações.** Se A e B levam 4 semanas cada, em sequência elas terminam nas semanas 4 e 8. Alternando semana a semana, terminam na 7 e na 8. A segunda não ganhou nada, e a primeira atrasou três. Isso vale sempre: pegue qualquer agenda com interrupções, junte o trabalho de cada ação encostado no momento em que ela terminava, e nenhuma ação termina mais tarde. Interromper nunca ajuda quando tudo já está disponível. O custo humano de alternar, que piora essa conta, está em [aula:multitarefa].

**Duas pessoas, cada uma com a sua fila.** Aí o problema muda de natureza. Danny Hermelin e colegas lembram que a regra de Smith resolve o caso de uma máquina com uma ordenação, e que com duas máquinas idênticas o problema já é NP-difícil: não se conhece método rápido que garanta o ótimo em todos os casos [@hermelin2025, p. 1-2].

A boa notícia é que a regra simples quase não perde. Ordene por economia por semana e entregue a próxima ação a quem ficar livre primeiro. Tsuyoshi Kawaguchi e Seiki Kyan provaram que o resultado é no máximo $(1+\sqrt{2})/2$ vezes o melhor possível, cerca de 21% pior, e que esse teto não pode ser reduzido [@kawaguchi1986]. É o pior caso que alguém consegue inventar. Nas quatro ações do programa, com duas pessoas, a regra simples empata com a melhor: 63,0.

Para a mesa de Lúcia, a tradução é curta. Ninguém precisa de um otimizador. Precisa da lista ordenada, de saber quem está livre, e de não dar três ações à mesma pessoa.

## Voltando à Raiz Forte: o que a precedência muda
Dê durações às quatro ações, inventadas: desligar leva 2 semanas, ajustar leva 6, reservar leva 1 e reescrever leva 96.

| Ação | Economia por ano | Semanas | Economia por semana de trabalho |
|---|---|---|---|
| Reservar | 300 | 1 | 300 |
| Desligar | 240 | 2 | 120 |
| Ajustar | 360 | 6 | 60 |
| Reescrever | 900 | 96 | 9,4 |

Pela regra, reservar viria primeiro. Otávio tinha um argumento melhor do que ele próprio sabia. O que o derruba é a palavra **independentes** no enunciado. A reserva depende do tamanho que o ajuste vai revelar. Uma ação que muda o valor da outra cria precedência, e aí a regra não se aplica ação por ação. Jeffrey Sidney mostrou em 1975 como decompor o problema com precedências gerais e provou quais filas são ótimas [@sidney1975].

Para quatro ou cinco alavancas, ninguém precisa do algoritmo. O caminho prático tem três passos: desenhe uma seta de cada ação para a que depende dela; trate um grupo ligado por setas como um bloco, com a economia somada e o tempo somado; ordene os blocos por economia por semana. Ajustar e reservar viram um bloco de 660 em 7 semanas, ou 94 por semana. Desligar tem 120. A fila fica desligar, ajustar, reservar, reescrever.

É a fila da reunião. Duas regras diferentes chegaram ao mesmo lugar, e isso dá mais confiança do que uma só. Guarde a diferença entre elas: a regra do risco protege contra erro, a da semana protege contra demora. Quando discordarem, a discordância é o assunto da reunião.

## Quando o caixa é curto, a fila se paga sozinha
Existe um mundo em que o payback curto merece ir na frente. É aquele em que não há dinheiro para começar. Suponha que a diretoria libere **10 mil**, e nada mais, e que cada economia volte para o programa. As economias mensais já descontam a sobreposição: 20 por mês ao desligar, 24 ao ajustar e 14 ao reservar.

| Mês | Em caixa | O que dá para pagar | Economia por mês depois disso |
|---|---|---|---|
| 0 | 10 | Desligar, por 10 | 20 |
| 3 | 60 | Ajustar, por 60 | 44 |
| 4 | 44 | Reservar, por 25 | 58 |

Em quatro meses, 10 mil puseram em marcha 95 mil em ações. Nenhuma outra ordem conseguiria começar. É o argumento mais forte a favor de colher primeiro o que está à mão, e ele depende de uma condição verificável: a economia precisa **voltar** para o programa. Se Finanças recolhe cada real poupado, a escada perde o segundo degrau. Combine isso antes, por escrito, com valor e prazo.

[aula:payback] mostra que o giro do dinheiro não justifica o prazo curto no longo prazo. As duas afirmações convivem. Lá, os projetos competem por uma verba que se renova para sempre. Aqui, são quatro ações, uma vez, e o problema é dar a partida.

## O argumento que não está na planilha
Karl Weick, psicólogo das organizações, propôs em 1984 uma razão diferente para começar pequeno. Problemas descritos em escala enorme paralisam. Uma sequência de resultados concretos, completos e de importância moderada atrai aliados e desencoraja quem se opõe [@weick1984].

É uma tese sobre pessoas, com exemplos, e não um experimento sobre custo. Ela explica por que muita gente experiente começa por uma ação que as contas deixariam para depois. Desligar um servidor esquecido em duas semanas ensina o processo de aprovação, revela quem reclama e dá a Lúcia algo para mostrar.

Use o argumento com honestidade. Diga "esta vai primeiro porque precisamos aprender e mostrar que funciona, e isso custa tantos mil de espera". A conta desta seção dá o número. O que não se sustenta é apresentar uma escolha política como se fosse a de maior retorno.

# linhas
## Linha 1: o lento precisa começar cedo, ou não chega
"Reescrever: economiza 900, custa 1.800, risco 3." A reunião tirou essa linha da lista de cortes. A decisão foi boa. Ela traz um perigo: tirar da lista e, sem querer, tirar também do calendário.

Vogt-Schilb e Hallegatte construíram o modelo mais simples que mostra o problema. São duas medidas para reduzir emissões. A barata custa 30 dólares por tonelada, reduz até 1,5 bilhão de toneladas por ano e se instala em 25 anos. A profunda custa 60, reduz até 3,5 bilhões e leva 70 anos [@vogtschilb2014, p. 7]. A meta é cortar 75% das emissões até 2050. A intuição diz: esgote a barata, depois comece a cara. O ótimo do modelo faz o contrário. A cara começa em 2006, e a barata só em 2026 [@vogtschilb2014, p. 10].

A razão cabe em uma conta de chegada. A meta pede 3,75 por ano, e a barata chega no máximo a 1,5. Faltam 2,25. A profunda avança 0,05 por ano, então precisa de $2{,}25/0{,}05 = 45$ anos. Quem começa tarde não chega, por mais dinheiro que tenha.

::: teorema A data em que a ação lenta deixa de ser opcional
Uma meta $E$ de economia por ano precisa estar de pé na data $T$. As ações rápidas somam no máximo $R < E$. A ação lenta avança no máximo $v$ de economia por unidade de tempo. Então ela precisa começar até

$$ T - \frac{E-R}{v} $$
:::

::: demonstracao
Na data $T$, a ação lenta precisa entregar pelo menos $E - R$, porque as rápidas não passam de $R$. Começando em $t_0$, ela entrega no máximo $v\,(T-t_0)$. Logo $v\,(T-t_0) \ge E-R$, e daí $t_0 \le T - (E-R)/v$.
:::

Se a ação lenta só rende quando fica pronta, como quase toda reescrita, a conta é ainda mais dura: ela começa até $T$ menos a duração inteira.

Traga para a Raiz Forte, com números inventados. Daqui a 30 meses acaba o contrato do sistema antigo, e a diretoria quer 1.500 mil de economia por ano a partir dali. As três ações rápidas, com a sobreposição descontada, dão 696. Suponha que os 900 de reescrever venham de outros gastos. As rápidas nunca chegam a 1.500, com nenhuma ordem. Reescrever leva 24 meses. A última data para começar é o **mês 6**.

Isso muda o que Lúcia escreve na ata. "Bento apresenta cenários" precisa de uma data, e a data não é "quando der". É cedo o suficiente para a decisão sair antes do mês 6. O caso de investimento pode terminar em "não". O que ele não pode é terminar em "não" por falta de calendário.

```svg alt="Linha do tempo de 30 meses. Uma barra longa vermelha, reescrever, vai do mês 6 ao 30. Três barras curtas verdes, desligar, ajustar e reservar, cabem em qualquer ponto" legenda="As barras curtas têm folga para andar. A comprida não tem: se começar depois do mês 6, passa da data. É por isso que ela se decide primeiro, mesmo sendo a última a terminar."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><rect x="97.80000000000001" y="52" width="271.2" height="38" rx="6" fill="#4a2027" stroke="#fb8b8b" stroke-width="2" /><text x="233.4" y="76" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">reescrever: 24 meses</text><rect x="30.0" y="108" width="14" height="22" rx="4" fill="#34d399" /><text x="51.3" y="125" font-size="15" text-anchor="start" fill="#e6edf3">desligar</text><rect x="63.900000000000006" y="140" width="22.6" height="22" rx="4" fill="#34d399" /><text x="96.5" y="157" font-size="15" text-anchor="start" fill="#e6edf3">ajustar</text><rect x="131.7" y="172" width="16.950000000000003" height="22" rx="4" fill="#34d399" /><text x="158.65" y="189" font-size="15" text-anchor="start" fill="#e6edf3">reservar</text><path d="M30 212H369" stroke="#94a3b8" stroke-width="2"/><path d="M30.0 207V217" stroke="#94a3b8" stroke-width="2"/><text x="30.0" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><path d="M97.80000000000001 207V217" stroke="#94a3b8" stroke-width="2"/><text x="97.80000000000001" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><path d="M165.60000000000002 207V217" stroke="#94a3b8" stroke-width="2"/><text x="165.60000000000002" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><path d="M233.4 207V217" stroke="#94a3b8" stroke-width="2"/><text x="233.4" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">18</text><path d="M301.20000000000005 207V217" stroke="#94a3b8" stroke-width="2"/><text x="301.20000000000005" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><path d="M369.0 207V217" stroke="#94a3b8" stroke-width="2"/><text x="369.0" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><path d="M97.80000000000001 36V98" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><text x="101.80000000000001" y="30" font-size="15" text-anchor="start" fill="#facc15">último mês para começar</text><path d="M369.0 46V212" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">meses</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M97.80000000000001 90H369.0"/></circle></svg>
```

O modelo original tem limites que os autores declaram: sem dados confiáveis sobre a velocidade das medidas, eles a supuseram, e os exemplos são ilustrativos [@vogtschilb2014, p. 7, 15]. O que se leva para casa é a estrutura do argumento. Custo e tamanho não ordenam sozinhos: falta a **velocidade**. É a coluna que os dois pedem para acrescentar aos relatórios [@vogtschilb2014, p. 2-3].

Em 2018, os mesmos dois autores e Guy Meunier generalizaram a ideia para investimentos que se espalham no tempo. Mesmo sem data única, o melhor plano não esgota o barato antes de tocar no caro. Ele gasta **mais** por tonelada onde o equipamento é caro ou onde há muito a reduzir. No exemplo deles, uma ação de 25 dólares na indústria pode ser preferível a uma de 15 em prédios [@vogtschilb2018, p. 2, 13]. O motivo é que instalar depressa custa mais do que instalar aos poucos: mão de obra boa é escassa, e a correria encarece. Quem deixa a parte grande para o fim é obrigado a fazê-la correndo. A conclusão sobre a coluna mais popular das planilhas é seca: a razão entre custo e benefício é um indicador ruim de onde concentrar o investimento [@vogtschilb2018, p. 13].

Para Bento, isso sugere um caminho que a reunião não considerou. Entre reescrever tudo e não reescrever existe reescrever **devagar**, uma parte por trimestre, com uma equipe pequena e constante. É a estratégia de [aula:strangler]. Ela compra calendário sem comprar o projeto inteiro.

## Linha 2: a pressa da reserva tem meia razão
A solução do desafio mostrou que reservar 100 unidades hoje custa mais que nunca reservar, e que reservar 56 depois é o melhor dos três caminhos. A regra "reserve depois de reduzir" saiu dali. Ela está certa para as opções que a mesa considerou. Há uma quarta.

O programa conta doze meses. A necessidade é de 100 unidades no primeiro mês, 80 no segundo, depois de desligar, e 56 do terceiro em diante. Reservar custa 0,75 por unidade, usada ou não. O que passar da reserva custa 1.

```python rodar
# necessidade de capacidade, mês a mês, durante um ano
preciso = [100, 80] + [56] * 10


def conta(reserva, inicio):
    total = 0
    for mes, uso in enumerate(preciso, 1):
        if mes < inicio:
            total += uso
        else:
            total += 0.75 * reserva + max(0, uso - reserva)
    return round(total)


for nome, reserva, inicio in [
    ("100 desde já", 100, 1),
    ("nunca", 0, 1),
    ("56 no mês 4", 56, 4),
    ("40 desde já", 40, 1),
    ("56 desde já", 56, 1),
]:
    print(f"{nome:14}{conta(reserva, inicio):5}")
```

Esperar a medição e reservar 56 no quarto mês custa 614. Reservar **56 desde o primeiro dia** custa 572. Os 42 de diferença são o preço de três meses de espera pelo desconto. E reservar só 40, um palpite cauteloso, dá 620, quase o mesmo que esperar.

::: teorema O piso não precisa esperar
Se a necessidade nunca fica abaixo de $m$ durante o contrato, cada unidade reservada até $m$ economiza $d$ por mês, em que $d$ é o desconto. Para essas unidades, começar antes é sempre melhor.
:::

::: demonstracao
Uma unidade dentro do piso é usada em todos os meses. Sem reserva, custa 1 por mês. Com reserva, custa $1-d$. A economia é $d$ em cada mês coberto, sem exceção. Cobrir mais um mês acrescenta $d > 0$.
:::

Então a pergunta certa para Tainá não é "podemos assinar hoje?". É **"abaixo de quanto temos certeza de que nunca vamos ficar?"**. Se ela responder "de 40, eu garanto", 40 podem ser reservadas amanhã, e a medição decide o resto. Se responder "não faço ideia", Otávio espera. A regra da ordem existe porque a segunda resposta é a mais comum. Quanto reservar quando o piso é incerto é o tema de [aula:compromisso].

## Medir também é uma alavanca, e tem preço de tabela
"Medir por 30 dias" soa como atraso. Dá para calcular quanto essa espera vale. Suponha que ninguém saiba a necessidade final: pode ser 40, 56 ou 80 unidades, com a mesma chance. Os dois primeiros meses são iguais, 100 e 80, e no quarto mês a medição revela o número. Os valores são o custo de doze meses.

| Plano | Se for 40 | Se for 56 | Se for 80 | Média |
|---|---|---|---|---|
| Reservar 80 já | 740 | 740 | 740 | 740 |
| Reservar 40 já e nunca rever | 460 | 620 | 860 | 647 |
| Esperar e reservar o número certo | 490 | 614 | 800 | 635 |
| Reservar 56 já e completar depois | 572 | 572 | 758 | 634 |
| **Reservar 40 já e completar depois** | 460 | 584 | 770 | **605** |
| Saber tudo hoje | 460 | 572 | 740 | 591 |

O melhor plano possível para quem não sabe combina as duas metades: garante o piso hoje e decide o resto com o número na mão. Ele fica a 14 de quem adivinha o futuro. A diferença entre rever e nunca rever, 647 contra 605, é o valor da medição: 42 por ano. Se medir custar menos que isso em horas de Tainá, medir é uma alavanca, com lugar próprio na fila.

A tabela também explica por que a primeira ação costuma valer mais do que a economia dela. Desligar o que está parado não revela só dinheiro. Revela o tamanho verdadeiro do que sobrou, e todas as decisões seguintes ficam mais baratas de acertar. O preço de esperar para saber, dito com rigor, é o assunto de [aula:opcoes].

## A mesma linha promete que o uso ficará parado
"Reservar economiza 300" traz outra suposição escondida: a cooperativa usará a mesma quantidade depois que o preço cair. Quando algo fica mais barato, as pessoas usam mais. A economia chama isso de **efeito rebote**, e a ideia vem do século XIX, das discussões de William Stanley Jevons sobre o carvão.

Se o preço cai uma fração $d$ e o uso responde com elasticidade $\varepsilon$, o gasto passa de $G$ para

$$ G' = G\,(1-d)^{\,1-\varepsilon} $$

A elasticidade diz quanto o uso sobe, em porcentagem, para cada 1% de queda no preço. Com desconto de 25% sobre 1.000:

| Resposta do uso, $\varepsilon$ | Gasto depois | Da economia de 250, sobra |
|---|---|---|
| 0, ninguém muda | 750 | tudo |
| 0,3 | 818 | 73% |
| 0,6 | 891 | 44% |
| 1 | 1.000 | nada |
| 1,5 | 1.155 | o gasto sobe |

A maior revisão que lemos sobre isso, coordenada por Steve Sorrell no Centro de Pesquisa em Energia do Reino Unido, trata de energia doméstica. Para aquecer, resfriar e andar de carro em países ricos, o rebote direto fica provavelmente abaixo de 30%. A mesma revisão avisa que a evidência para empresas é muito mais fraca [@sorrell2007, p. vi, 87]. Não encontramos, nesta busca, uma medida para computação em nuvem, onde pedir mais custa um clique. Trate o seu $\varepsilon$ como desconhecido e meça.

O rebote não é um mal por natureza. Se o uso novo vale mais do que custa, a cooperativa ganhou. O erro é prometer a queda da conta e o crescimento do uso na mesma apresentação. A pergunta para Tainá: "quando ficar mais barato, quem vai querer mais?".

## Linhas 3 e 4: quando a ordem muda o total, e quando só muda o mérito
Desligar 20% e ajustar 30% dá o mesmo resultado em qualquer ordem: $1.200 \times 0{,}8 \times 0{,}7 = 1.200 \times 0{,}7 \times 0{,}8$. A prova geral dessa conta, e o que ela faz com a disputa pelo mérito, está em [aula:antifinops]. Aqui interessa o contrário: que tipo de alavanca **quebra** essa indiferença?

Pense em cada ação como uma máquina que recebe a conta atual e devolve a nova. Duas máquinas comutam quando a ordem não importa. Porcentagens comutam entre si. Uma parte fixa e uma porcentagem, não. Se um contrato cobra 200 por mês aconteça o que acontecer, e outra ação tira 30% do uso, então os 30% não alcançam os 200.

::: exemplo Como descobrir se duas alavancas comutam
Faça a conta nas duas ordens, no papel, antes da reunião. **Mesmo total:** a ordem é livre, e a regra da semana de trabalho manda. **Totais diferentes:** uma delas criou uma parte fixa. Procure a palavra "mínimo", "franquia" ou "compromisso" no contrato. A ação que cria a parte fixa vai por último, ou só até o piso.
:::

O mesmo teste serve fora da nuvem. Renegociar o aluguel antes de devolver dois andares pode prender a empresa aos andares. Contratar um serviço por número de usuários antes de limpar os cadastros parados fixa um número que ninguém conferiu.

## O algarismo do risco esconde uma chance mínima
"Risco 3" e "risco 1" são rótulos. Dá para trocá-los por uma pergunta que as pessoas sabem responder: **qual a menor chance de sucesso com que esta ação ainda vale a pena?**

Se der certo, a ação rende $s$. Se der errado, ela causa um prejuízo $r$. Nos dois casos, custa $c$ para fazer. Com chance $p$ de sucesso, o ganho esperado é $p\,s - (1-p)\,r - c$. Ele é positivo quando

$$ p > p^{*} = \frac{c + r}{s + r} $$

Os prejuízos abaixo são inventados. Desligar e ajustar contam cinco anos de economia. A reserva conta um ano de contrato; se a necessidade cair para 56%, a cooperativa paga 900 por algo que valeria 672, um prejuízo de 228. Reescrever conta três anos de economia dentro dos cinco, sem reaproveitar nada se fracassar.

| Ação | $s$ | $c$ | $r$ | Chance mínima $p^{*}$ |
|---|---|---|---|---|
| Desligar | 1.200 | 10 | 20 | 2,5% |
| Ajustar | 1.800 | 60 | 40 | 5,4% |
| Reservar já o tamanho atual | 300 | 25 | 228 | 47,9% |
| Reescrever | 2.700 | 1.800 | 0 | 66,7% |

```svg alt="Quatro barras horizontais com a chance mínima de sucesso: desligar 2,5 por cento, ajustar 5,4, reservar 47,9 e reescrever 66,7" legenda="Quanto mais comprida a barra, mais certeza a ação exige antes de começar. Desligar vale a pena mesmo se falhar em 97 de cada 100 vezes. Reescrever precisa dar certo em duas de cada três."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="16" y="42" font-size="16" text-anchor="start" fill="#e6edf3">Desligar</text><rect x="126" y="24" width="205" height="28" rx="4" fill="#17202c" /><rect x="126" y="24" width="5.1" height="28" rx="4" fill="#34d399" /><text x="340" y="44" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">2,5%</text><text x="16" y="94" font-size="16" text-anchor="start" fill="#e6edf3">Ajustar</text><rect x="126" y="76" width="205" height="28" rx="4" fill="#17202c" /><rect x="126" y="76" width="11.1" height="28" rx="4" fill="#34d399" /><text x="340" y="96" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">5,4%</text><text x="16" y="146" font-size="16" text-anchor="start" fill="#e6edf3">Reservar já</text><rect x="126" y="128" width="205" height="28" rx="4" fill="#17202c" /><rect x="126" y="128" width="98.2" height="28" rx="4" fill="#facc15" /><text x="340" y="148" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">47,9%</text><text x="16" y="198" font-size="16" text-anchor="start" fill="#e6edf3">Reescrever</text><rect x="126" y="180" width="205" height="28" rx="4" fill="#17202c" /><rect x="126" y="180" width="136.7" height="28" rx="4" fill="#fb8b8b" /><text x="340" y="200" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">66,7%</text><text x="126" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="331" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><path d="M228.5 18V228" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 5"/><text x="228" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text></svg>
```

A tabela conta uma história que o 1, 2, 3 apagava. Entre desligar e reservar não há "um ponto" de distância: há quase vinte vezes. A pergunta para a sala também muda. Em vez de "quem acha que o risco é 2?", fica "alguém aqui apostaria que esta reescrita tem mais de dois terços de chance de terminar?". Quem responde precisa dizer por quê.

O modelo é grosseiro de propósito. Ele tem dois desfechos, e o mundo tem muitos. Ele ignora o valor do dinheiro no tempo, que [aula:vpl] trata. E ele supõe que a perda cabe no bolso: se $r$ é grande o bastante para fechar a cooperativa, a média deixa de servir, e a pergunta passa a ser a de [aula:cortar]. Use a chance mínima para comparar ações comuns, e não para decidir as que podem ser fatais.

## Linha 5: uma razão bonita pode ordenar ao contrário
A regra combinada desempatava pelo prazo, que é uma razão: custo dividido por economia. Razões são queridas porque resumem duas colunas em uma. Uma família delas tem um defeito que vale conhecer antes que apareça em um painel.

Suponha que a cooperativa queira também gastar menos energia, e que alguém monte a coluna "custo líquido por tonelada de carbono evitada". As duas ações abaixo dão lucro, então o custo líquido é negativo.

| Ação | Custo líquido por ano | Toneladas evitadas | Custo por tonelada |
|---|---|---|---|
| Desligar o que está parado | −230 | 100 | −2,3 |
| Trocar um equipamento | −230 | 10 | −23 |

Pela coluna da direita, o menor número vence, e trocar o equipamento fica na frente. Olhe as outras colunas: as duas dão o mesmo dinheiro, e desligar evita dez vezes mais carbono. A coluna premiou quem evita **menos**.

::: teorema A razão com numerador negativo castiga o benefício
Ordene ações pelo valor $-b/q$, do menor para o maior, com $b > 0$ de lucro e $q > 0$ de benefício. Aumentar $q$, sem mexer em $b$, piora a posição da ação.
:::

::: demonstracao
Quando $q$ cresce, $b/q$ diminui, e $-b/q$ aumenta. O número maior vai para o fim da lista. Uma ação que melhora em um critério e empata no outro perde lugar.
:::

Simon Taylor, da Universidade de Loughborough, mostrou em 2012 que isso atinge as curvas publicadas, inclusive as de órgãos do governo britânico, e foi além: nenhuma outra fórmula de custo-efetividade conserta a ordenação das medidas de custo negativo com exigências razoáveis. A saída que ele propõe é uma ordem parcial, por dominância [@taylor2012]. Dito em linguagem de reunião: se uma ação é melhor ou igual em tudo, ela vem antes; se cada uma ganha em uma coluna, a conta não decide, e alguém precisa escolher.

O payback escapa desse defeito, porque custo e economia são positivos. Ele tem outro: some com o tamanho. Uma ação de 1 mil que poupa 24 mil parece melhor que uma de 75 mil que poupa 300. A regra prática para qualquer razão em um painel tem duas partes: mostre sempre as duas colunas que a formaram, e desconfie quando o numerador puder trocar de sinal.

# quebre
## A alavanca grande que custou mais do que devolveu
Em 2004, uma revisão recomendou ao governo britânico juntar em centros comuns o trabalho de pessoal, finanças, compras e folha. É a quarta pergunta da nossa tabela: fazer de outro jeito. O setor privado dizia poupar mais de 20% com isso, e recuperar o investimento em menos de cinco anos. O National Audit Office, o órgão que audita as contas do governo, foi olhar cinco dos oito centros em 2012 [@nao2012, p. 5].

| O que se esperava | O que se achou |
|---|---|
| Custar 0,9 bilhão de libras | Custou mais de 1,4 bilhão |
| Poupar 159 milhões até 2010-11 | Os dois centros que ainda mediam somavam um custo líquido de 255 milhões |
| Todos recuperarem o investimento | Um conseguiu demonstrar isso |

As causas ensinam mais que os números [@nao2012, p. 6-7]. Cada órgão pediu o serviço do seu jeito, e o centro comum passou a manter vários sistemas e processos em paralelo. A participação era voluntária, e três centros não atraíram os clientes que esperavam. Dois tinham capacidade para o dobro do movimento. A economia vinha da padronização, e a padronização foi a primeira coisa negociada.

Houve uma segunda tentativa. Em 2016, o mesmo auditor contou 90 milhões de economia em dois anos e meio, contra uma previsão de cerca de 128 milhões **por ano**, e 94 milhões de investimento. Dos 26 órgãos que deveriam migrar para uma plataforma única, dois tinham migrado. O atraso médio das migrações era de 14 meses [@nao2016, p. 4, 8].

A lição para a sua lista: a economia de uma alavanca estrutural não depende da técnica, e sim do **último que adere**. Escreva ao lado dela quantas áreas precisam mudar e quantas já disseram sim. Se a economia só aparece com todas dentro, a chance de sucesso é a chance de todas toparem. Com oito áreas independentes e 90% de chance cada uma, sobra $0{,}9^8 \approx 43\%$. A conta é ilustrativa, e a independência é uma suposição: quando uma grande sai, outras costumam sair atrás.

::: limite O que esses relatórios não provam
Eles não provam que centros compartilhados fracassam. O próprio auditor cita o desempenho do setor privado, com base em um estudo de consultoria. E um dos centros britânicos chegou ao ponto de equilíbrio antes do previsto e poupava 33 milhões por ano. Depois disso, **parou de medir**, e o auditor não pôde incluir o ganho na análise [@nao2012, p. 25]. O sucesso mais claro da lista sumiu da conta por falta de registro.
:::

## Voltar atrás também tem preço
A pergunta de Lúcia, "como voltamos?", tem uma resposta numérica em outro caso do mesmo tipo. O estado da Austrália Ocidental abriu um centro compartilhado em 2005. Esperava poupar cerca de 55 milhões de dólares australianos por ano. Em 2011, o órgão regulador da economia do estado concluiu que não tinha havido economia líquida, e recomendou devolver o trabalho às áreas. Desfazer custou quase 90 milhões, contando a remontagem das equipes, e 374 servidores efetivos precisaram de novo lugar [@waustralia2013].

A fonte é um comunicado do governo que fechou o centro, escrito para culpar o partido que o abriu. Os números de custo total que ele traz pedem essa cautela. A conclusão do regulador, que era independente, é a parte mais sólida.

Repare na ordem de grandeza. A volta custou mais do que um ano e meio da economia prometida. Em uma alavanca estrutural, o $r$ da fórmula da chance mínima não é zero nem é detalhe: é um segundo projeto, com as pessoas já cansadas do primeiro.

## Seis bilhões de economia e 4.500 prédios que saíram da lista
Desde 2010, o governo dos Estados Unidos fecha centros de processamento de dados repetidos ou antigos. É a terceira pergunta, "dá para não fazer?", em escala federal. Os 24 órgãos participantes declararam 6,6 bilhões de dólares em economia e custo evitado entre 2012 e 2021 [@gao2023].

É um dos programas de alavancas mais acompanhados do mundo, com um relatório de auditoria por ano exigido em lei. Mesmo assim, há duas ressalvas de tamanho. A primeira: o auditor avisa que não validou por conta própria os valores declarados [@gao2021, p. 3]. A segunda é mais curiosa. Em 2019, a definição de centro de dados foi estreitada, e cerca de **4.500 instalações** saíram dos inventários. Elas não fecharam. Deixaram de contar. O auditor havia alertado que cada uma era um ponto de acesso possível para um ataque, e pediu que continuassem visíveis. A recomendação não tinha sido atendida [@gao2021].

Um programa de cortes mexe em duas coisas ao mesmo tempo: no gasto e na régua. Quando a régua muda no meio, a lista fica menor sem que nada tenha sido desligado. Congele o inventário inicial, com data, e guarde uma cópia. Toda saída dele precisa de um destes três motivos: desligado, transferido para alguém com nome, ou reclassificado.

```svg alt="Um inventário com três setas de saída: desligado, em verde; transferido, em amarelo; reclassificado, em vermelho" legenda="Um item pode sair da lista por três portas. Só a primeira reduz o gasto da organização. O programa que mostra uma única contagem de saídas mistura as três."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="14" y="60" width="118" height="150" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="73" y="48" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">inventário</text><rect x="28" y="74" width="24" height="20" rx="3" fill="#24364d" stroke="#6aaeff" stroke-width="2" /><rect x="60" y="74" width="24" height="20" rx="3" fill="#24364d" stroke="#6aaeff" stroke-width="2" /><rect x="92" y="74" width="24" height="20" rx="3" fill="#24364d" stroke="#6aaeff" stroke-width="2" /><rect x="28" y="106" width="24" height="20" rx="3" fill="#24364d" stroke="#6aaeff" stroke-width="2" /><rect x="60" y="106" width="24" height="20" rx="3" fill="#24364d" stroke="#6aaeff" stroke-width="2" /><rect x="92" y="106" width="24" height="20" rx="3" fill="#24364d" stroke="#6aaeff" stroke-width="2" /><rect x="28" y="138" width="24" height="20" rx="3" fill="#24364d" stroke="#6aaeff" stroke-width="2" /><rect x="60" y="138" width="24" height="20" rx="3" fill="#24364d" stroke="#6aaeff" stroke-width="2" /><rect x="92" y="138" width="24" height="20" rx="3" fill="#24364d" stroke="#6aaeff" stroke-width="2" /><rect x="28" y="170" width="24" height="20" rx="3" fill="#24364d" stroke="#6aaeff" stroke-width="2" /><rect x="60" y="170" width="24" height="20" rx="3" fill="#24364d" stroke="#6aaeff" stroke-width="2" /><rect x="92" y="170" width="24" height="20" rx="3" fill="#24364d" stroke="#6aaeff" stroke-width="2" /><path d="M136 135C176 135 176 48 206 48" fill="none" stroke="#34d399" stroke-width="3"/><path d="M216 48l-11 -6v12z" fill="#34d399"/><rect x="220" y="20" width="168" height="56" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="304" y="44" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">desligado</text><text x="304" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">o gasto some</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" repeatCount="indefinite" path="M136 135C176 135 176 48 206 48"/></circle><path d="M136 135C176 135 176 135 206 135" fill="none" stroke="#facc15" stroke-width="3"/><path d="M216 135l-11 -6v12z" fill="#facc15"/><rect x="220" y="107" width="168" height="56" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="304" y="131" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">transferido</text><text x="304" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">outro paga</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M136 135C176 135 176 135 206 135"/></circle><path d="M136 135C176 135 176 222 206 222" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M216 222l-11 -6v12z" fill="#fb8b8b"/><rect x="220" y="194" width="168" height="56" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" /><text x="304" y="218" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">reclassificado</text><text x="304" y="239" font-size="15" text-anchor="middle" fill="#e6edf3">nada mudou</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" repeatCount="indefinite" path="M136 135C176 135 176 222 206 222"/></circle></svg>
```

## Uma alavanca brasileira que acertou a ordem
Até 2016, cada ministério em Brasília transportava servidores com carro próprio ou alugado. Como a frota era dimensionada pelo pico, os carros ficavam parados no resto do dia [@taxigov2018, p. 182]. O gasto só com esse grupo de viagens era de 32 milhões de reais por ano [@taxigov2018, p. 183]. A resposta foi o TáxiGov: uma licitação única, um aplicativo, e pagar apenas pela corrida feita.

Em termos da nossa tabela, o projeto puxou três perguntas de uma vez. Trocou posse por uso, eliminou a sobra e comprou junto. O relato oficial fala de 24 unidades atendidas em um ano, 81 mil corridas, custo médio de 3,45 reais por quilômetro e redução de 60,3%, ou mais de 3 milhões de reais [@taxigov2018, p. 190].

O que merece ser copiado é a **fila**. Cada órgão migrou quando o contrato antigo terminava, e quem tinha frota própria, no momento oportuno [@taxigov2018, p. 189]. Ninguém pagou multa para poupar. Começou por um piloto na própria casa. A ordem não foi por tamanho nem por facilidade: foi pela data em que cada porta se abria.

Agora leia como auditora. Três perguntas ficam em aberto, e elas são desta aula. O relato foi escrito pelo ministério que fez o projeto. A economia compara o custo por quilômetro com o do modelo antigo, o que supõe que as mesmas viagens teriam sido feitas; um aplicativo que chega em oito minutos pode ter criado viagens novas. E mais de duzentos veículos foram cedidos ou alocados em outras atividades: eles saíram da conta do transporte de servidores, e o texto não diz se saíram da conta do governo. Nada disso desmente o resultado. Mostra que número falta para confirmá-lo.

## Comprar junto funciona, e não pelo motivo que se imagina
A primeira pergunta da tabela, pagar menos pela mesma coisa, tem evidência brasileira recente. Mônica Acendino comparou, em dissertação de mestrado no IDP, os preços de um consórcio de municípios catarinenses com os de compras isoladas, tiradas de uma base do tribunal de contas de Mato Grosso, em 2023 e 2024. Depois de parear compras parecidas, os preços do consórcio eram em média 46,56% menores. A diferença ia de 49,63% em medicamentos a 16,61% em alimentos [@acendino2025, p. 7, 9].

O achado mais útil contraria a intuição. O **volume** explica só uma pequena parte da variação. Os ganhos vêm de especificação padronizada, disputa entre fornecedores e competência de quem compra [@acendino2025, p. 77]. Para quem negocia nuvem ou licenças, isso muda a primeira frase da conversa. "Somos grandes" pesa menos do que "sabemos exatamente o que queremos, e três empresas atendem".

A autora avisa que o estudo é observacional e que os municípios dos dois grupos diferem em renda e tamanho, o que pode explicar parte da diferença [@acendino2025, p. 77].

## A economia que existe na ata e não no caixa
Uma segunda dissertação brasileira mostra onde a economia de comprar junto costuma parar. Andréa Saba Ferreira, da Universidade de Brasília, reuniu as licitações da central de compras do governo federal entre 2014 e agosto de 2022. O valor estimado era de 6,6 bilhões de reais, e o contratado na disputa, 4,5 bilhões. A diferença, perto de um terço, chama-se **economia potencial**, e a palavra é da própria autora: ela só acontece quando o órgão assina a compra [@ferreira2022, p. 48-49]. Do que os órgãos participantes planejaram comprar por essas atas, cerca de um quarto foi executado [@ferreira2022, p. 54].

Há ainda a pergunta sobre o ponto de partida. A economia é medida contra o valor **estimado** antes da licitação. Se a estimativa vem alta, a economia nasce grande sem que ninguém tenha pago menos. Um ano mostra 2% de economia e outro, 65% [@ferreira2022, p. 49]; uma variação dessas diz tanto sobre o que foi estimado quanto sobre o que foi negociado. Esta última leitura é da aula.

Na sua folha, separe três datas para cada alavanca: quando o preço foi conquistado, quando a primeira unidade foi comprada por ele e quando a fatura mostrou. Otávio já pedia a terceira.

## A conta que esquece o custo de coordenar
Scheibye acompanhou empresas dinamarquesas que mandaram produção para fora, quase sempre para reduzir custo, e depois trouxeram a produção de volta. As decisões tinham sido deliberadas, com cálculo. O cálculo estava incompleto. Faltavam custos de qualidade, de controle, de coordenação, de estoque maior e de capacidade ociosa no resto da cadeia [@scheibye2015, p. 287-288].

A explicação dele fecha o círculo com a primeira parte desta aula. Quem decidiu olhou para um direcionador estrutural, onde produzir, e ignorou que ele mexia nos de execução. E houve um agravante social: as empresas com menos experiência no assunto eram as mais coladas ao discurso da época, que elogiava a terceirização [@scheibye2015, p. 288]. É um estudo qualitativo, de casos escolhidos por terem voltado atrás. Ele explica como a conta falha, e não com que frequência.

Para a sua folha, o teste é uma linha a mais: **"que trabalho novo esta economia cria, e para quem?"**. Reservar capacidade cria a tarefa de acompanhar a cobertura. Ajustar o tamanho cria a de vigiar o pico. Desligar cria a de responder a quem reclamar. Se ninguém tem hora na agenda para o trabalho novo, a economia está incompleta.

## Um estado ordenou a saúde por uma fórmula e refez a lista à mão
Uma das tentativas mais conhecidas de pôr escolhas públicas em uma única fila aconteceu na saúde. O estado do Oregon, nos Estados Unidos, ordena **tratamentos** do seu programa público em uma lista de prioridades, cuja primeira versão é de 1990. É a folha de Otávio, com vidas nas linhas.

Tammy Tengs e colegas compararam depois quatro versões da lista com os dados de custo-efetividade. A de 1990 seguia quase perfeitamente os números do próprio estado, com correlação de postos de 0,99. Com as estimativas publicadas na literatura científica, a correlação era de −0,08, ou seja, nenhuma. Nas três versões seguintes, a relação com a conta do estado desapareceu, com valores entre −0,05 e 0,06. A de 1993 seguia sobretudo a sobrevida em cinco anos e o julgamento de pessoas [@tengs1996].

Leia os dois números de 1990 juntos. **A fila obedecia à fórmula, e a fórmula obedecia a dados que mais ninguém reproduzia.** Ordenar bem não corrige uma coluna errada. E a fila que obedecia à conta foi trocada já no ano seguinte.

O método que o estado passou a usar em 2008 conversa com esta aula por outro lado. Primeiro vem a categoria do cuidado, depois uma nota com vários critérios, e o menor custo líquido **só desempata**. A comissão ainda mexe em linhas à mão quando o resultado não faz sentido: em menos de 5% delas, contra mais de 70% no método anterior [@oregon2013].

Esse par de números é um teste que você pode copiar. Depois de aplicar a regra combinada, conte quantas posições a sala quis trocar. Se foram duas em quarenta, a regra captura o que vocês valorizam, e as duas exceções merecem uma frase cada. Se foram vinte e oito, vocês não têm uma regra: têm uma opinião coletiva com uma planilha na frente. Conserte o critério, e não a lista.

O paralelo tem limite. Uma cooperativa que adia uma alavanca perde dinheiro. Um estado que põe um tratamento abaixo da linha deixa alguém sem ele. Quanto mais a linha de baixo tem rosto, menos uma razão entre duas colunas pode decidir sozinha.

## Quem paga pela fila bem ordenada
Uma fila por economia por semana de trabalho tem um efeito humano que não está na fórmula. Ela é feita sob medida para a capacidade de uma equipe, e a equipe tem nome. Tainá aparece nas quatro ações. Um programa que cabe em 100% da agenda dela supõe que nada mais vai acontecer: nenhum incidente, ninguém de férias, nenhum filho doente.

Há ainda a pergunta sobre quem recebe a conta. Preço menor pode significar fornecedor pequeno espremido. Escopo menor pode significar que outra área volta a fazer planilha à mão. Quando uma alavanca move trabalho em vez de eliminá-lo, o gasto muda de bolso, e em geral vai para quem tem menos voz na reunião.

E existe o uso político da lista. Bento queria reescrever o sistema havia dois anos. Uma folha que só aceita cortes rápidos pode virar a maneira educada de dizer "nunca" a tudo o que é estrutural. A defesa está na data: um "não agora" com mês marcado é uma decisão; sem mês, é um recado.

::: debate Colher o que está à mão ou começar pelo difícil?
**A favor do que está à mão:** financia o resto, ensina, cria aliados [@weick1984] e, com pouco caixa, é a única porta aberta.

**A favor do difícil:** o que é lento tem data para começar, e as ações rasas podem encarecer as profundas [@vogtschilb2014, p. 13; @scis2020, p. 9].

**Onde cada um tem razão:** se não há prazo no horizonte e o caixa é curto, colha. Se existe uma data que só a ação lenta alcança, comece por ela, em paralelo com uma ou duas rápidas. O próprio modelo que defende o difícil conclui que, com meta exigente e muita inércia, o ótimo é começar ao mesmo tempo ações de custos bem diferentes [@vogtschilb2014, p. 14].
:::

# agora
## Uma ficha por alavanca, preenchida
Antes de ordenar, escreva uma ficha para cada ação. Esta é a de "Ajustar o tamanho dos servidores", do caso fictício. Ela cabe em meia página, e os campos em negrito são os que a folha original não tinha.

| Campo | Resposta |
|---|---|
| Gasto em que mexe | Servidores, 1.200 mil por ano, conta de 12/2026 |
| **Causa** | Tamanho escolhido em 2023 para um pico que não voltou |
| Economia por ano | 288 mil, depois de desligar; 360 mil sozinha |
| Custo para fazer | 60 mil |
| **Semanas da equipe** | 6, de Tainá e mais uma pessoa |
| **Depende de** | Desligar antes; medir 30 dias depois |
| **Muda o valor de** | Reservar capacidade |
| Se der errado | Lentidão no fechamento do mês; volta em 1 hora |
| **Chance mínima** | 5,4% |
| **Trabalho novo que cria** | Olhar o pico no quinto dia útil; Tainá |
| Quem precisa dizer sim | Contabilidade, pelo fechamento |
| Prova | Fatura do segundo mês, contra a de dezembro |

## A conversa com quem quer o maior número
**Otávio:** "Temos um 900 na folha. Vocês me trazem 240."

**Lúcia:** "Os 240 ficam prontos em duas semanas. Cada mês de espera por eles custa 20 mil."

**Otávio:** "E o 900?"

**Lúcia:** "O 900 tem uma data. Se quisermos chegar a 1.500 quando o contrato acabar, ele precisa ser decidido até o mês 6. Eu quero a decisão no mês 4. Bento apresenta três cenários, um deles é não fazer."

**Otávio:** "E se der errado?"

**Lúcia:** "Ele só compensa se tiver mais de dois terços de chance de terminar. É essa a pergunta que eu quero que você faça a ele."

Repare no que ela fez. Não disse que o 900 era ruim. Trocou "qual é o maior?" por "o que fica pronto quando, e com que certeza?".

## Sete perguntas para a segunda-feira
1. Que gasto cada ação toca, e duas delas tocam o mesmo?
2. Quantas semanas de quem?
3. Alguma ação cria uma parte fixa na conta? Ela está no fim da fila?
4. Existe uma data que só a ação lenta alcança? Qual é o último mês para começar?
5. O que podemos deixar de fazer?
6. O inventário de hoje está guardado, com data?
7. Quantas posições da fila nós trocamos à mão depois de aplicar a regra?

**Quando não usar nada disto.** Com duas ações pequenas e reversíveis, faça as duas nesta semana. A reunião para ordená-las custa mais do que a ordem errada.

## Um trimestre, semana a semana
A fila vira trabalho quando ganha calendário. Este é o da Raiz Forte, fictício, com uma coluna que os planos de corte costumam esquecer: o que faz parar.

| Semanas | O que acontece | Quem | Pare se |
|---|---|---|---|
| 0 | Guardar o inventário e as três últimas faturas; combinar para onde vai a economia | Lúcia e Otávio | Ninguém souber dizer de quem é metade da lista |
| 1 e 2 | Avisar, desligar sem apagar, anotar quem reclamou | Tainá | Uma reclamação vier de atendimento ao público |
| 2 | Perguntar o piso: "abaixo de quanto nunca ficamos?" | Tainá | A resposta for um palpite |
| 3 a 8 | Ajustar o tamanho, um grupo de servidores por vez | Tainá e mais uma pessoa | O fechamento do mês passar do horário |
| 9 a 12 | Medir, sem mexer em mais nada | Tainá | |
| 10 | Bento apresenta três cenários, um deles é não fazer | Bento | Faltar o custo de voltar atrás |
| 13 | Reservar acima do piso; ler a fatura; decidir se há segundo trimestre | Todos | A fatura não tiver caído |

Três escolhas merecem explicação. A semana 0 não economiza nada, e sem ela nenhuma das outras prova que economizou. As semanas de medição proíbem mudanças novas, porque duas mudanças ao mesmo tempo produzem um número que ninguém sabe de quem é. E a reunião de Bento cai no meio do trimestre, e não no fim: a data dela saiu da conta do último mês para começar, e não da sobra da agenda.

A última linha tem a pergunta que encerra programas com dignidade. Depois das primeiras ações, o que resta rende menos por semana. Quando a próxima da fila render menos do que o trabalho normal da equipe, o programa acabou, e é uma boa notícia.

## Exercícios, do reconhecimento à qualificação

::: exercicio 1. Que pergunta esta ação responde?
Classifique em preço, quantidade, demanda ou estrutura: (a) trocar a licença de cada pessoa por uma licença por uso; (b) deixar de imprimir o extrato mensal; (c) pedir proposta a três fornecedores de telefonia; (d) apagar cópias repetidas de arquivos; (e) passar o atendimento noturno para uma cooperativa vizinha, em revezamento.
:::

::: solucao
(a) Preço, e com cuidado: se poucas pessoas usam, também revela demanda que não existia. (b) Demanda. (c) Preço. (d) Quantidade. (e) Estrutura, porque muda quem faz e depende de outra organização dizer sim. Em (a), a resposta "estrutura" também se defende, porque muda a unidade de cobrança. O que não serve é responder sem dizer o que muda.
:::

::: exercicio 2. Três ações, uma pessoa
A economiza 120 por ano e leva 3 semanas. B economiza 200 e leva 10. C economiza 30 e leva meia semana. Uma pessoa faz uma ação por vez. Ache a melhor ordem e quanto ela poupa em relação a começar pela maior.
:::

::: solucao
Economia por semana: A = 40, B = 20, C = 60. Ordem: C, A, B. A perda é $(30 \times 0{,}5 + 120 \times 3{,}5 + 200 \times 13{,}5)/52 = 3.135/52 \approx 60{,}3$. Começando pela maior, B, A, C: $(200 \times 10 + 120 \times 13 + 30 \times 13{,}5)/52 = 3.965/52 = 76{,}25$. A diferença é de cerca de 16 mil, sem gastar nada a mais.
:::

::: exercicio 3. Assinar hoje?
Uma escola usa 90 unidades por mês e, a partir do terceiro mês, usará 60. O desconto da reserva é de 30%, por 12 meses. Compare: reservar 90 já; nunca reservar; reservar 60 no terceiro mês; reservar 60 já.
:::

::: solucao
Reservar 90 já: $0{,}7 \times 90 \times 12 = 756$. Nunca: $90 \times 2 + 60 \times 10 = 780$. Reservar 60 no terceiro mês: $180 + 0{,}7 \times 60 \times 10 = 600$. Reservar 60 já: $0{,}7 \times 60 \times 12 + 30 \times 2 = 564$.

Com desconto de 30%, reservar tudo ganha de nunca reservar, ao contrário do caso da Raiz Forte. O sinal da comparação depende dos números. A vantagem de reservar o piso já não depende. A resposta completa diz de onde vem a certeza sobre os 60: um contrato assinado, uma turma que se forma, ou a esperança de alguém?
:::

::: exercicio 4. Quando o benefício tem peso
A equipe faz uma ação por vez e quer minimizar $\sum_i w_i C_i$, em que $w_i$ soma a economia por ano e um valor atribuído à redução de incidentes. A prova da regra muda?
:::

::: solucao
Não. A demonstração usa só o fato de que a perda de cada ação cresce em linha reta com a espera. Troque $s_i$ por $w_i$, e a ordem é a decrescente de $w_i/t_i$. A prova quebra se o custo da espera **não for reto**: uma multa que só existe depois de uma data, por exemplo. Aí a troca de vizinhos pode ajudar um par e fazer uma terceira ação perder o prazo.

O ponto frágil saiu da matemática e foi para o $w_i$. Quem atribuiu valor aos incidentes, e com que dado?
:::

::: exercicio 5. Uma ação falha com chance conhecida
Se cada ação dá certo com chance $p_i$, conhecida, e o tempo é gasto de qualquer modo, qual é a ordem que minimiza a perda esperada? E se a falha for descoberta na metade do tempo?
:::

::: solucao
A esperança de uma soma é a soma das esperanças, então $E[P] = \sum_i p_i s_i C_i$ e a ordem é a decrescente de $p_i s_i/t_i$. Se a falha aparece na metade, a duração vira aleatória, com média $\tau_i = p_i t_i + (1-p_i)\,t_i/2$. Com durações independentes e uma fila decidida no início, a mesma troca de vizinhos leva a $p_i s_i/\tau_i$. O detalhe que vale nota: ao trocar o par, a ação que vem depois espera a duração média da outra, e a economia da própria ação só conta quando ela dá certo, com a duração cheia; esse termo é igual nas duas ordens e some na diferença.

Consequência prática: descobrir cedo que não vai dar certo aumenta a prioridade de uma ação arriscada. Uma prova de conceito curta faz exatamente isso.
:::

## Um caso de qualificação: a Viação Aurora
::: exercicio 6. Cinco alavancas, um conselho com pressa
A Viação Aurora, empresa de ônibus fictícia, gasta 2.000 mil por ano com tecnologia. O conselho quer **400 mil a menos neste ano**. Uma pessoa, Celina, executa as ações, uma por vez. Os valores estão em milhares.

| Ação | Economia por ano | Custo | Semanas |
|---|---|---|---|
| Renegociar o contrato de telefonia | 180 | 5 | 3 |
| Parar relatórios sem leitor | 60 | 2 | 1 |
| Reduzir servidores | 240 | 30 | 6 |
| Comprar combustível e rádio com outras três empresas | 200 | 20 | 10 |
| Trocar o sistema de escala de motoristas | 500 | 700 | 40 |

**Fatos.** O contrato de telefonia renova sozinho por 24 meses daqui a 5 semanas. O gerente de infraestrutura diz que os servidores trabalham a 35% em média; a chefe da garagem diz que às cinco da manhã eles chegam a 90%. Das três empresas parceiras, uma confirmou. A economia do sistema de escala vem de uma carta do fornecedor, e o sindicato dos motoristas soube do projeto pelo jornal.

Escreva a recomendação em uma página: a fila, o número que você promete ao conselho, o que falta saber e o que você se recusa a prometer.
:::

::: solucao Uma resposta defensável, comentada
**A fila.** Economia por semana: telefonia 60, relatórios 60, servidores 40, compra conjunta 20, escala 12,5. O empate do topo se resolve pela data: telefonia primeiro, porque a porta fecha na quinta semana. Relatórios em seguida. Servidores na semana 5, **depois** de olhar as cinco da manhã. Compra conjunta por último.

**O número.** A economia deste ano conta só o que resta do ano depois de cada ação pronta.

| Ação | Pronta na semana | Economia neste ano | Acumulado |
|---|---|---|---|
| Telefonia | 3 | 170 | 170 |
| Relatórios | 4 | 55 | 225 |
| Servidores | 10 | 194 | 419 |
| Compra conjunta | 20 | 123 | 542 |

Os 419 parecem cumprir a meta, e são a armadilha do caso. Eles dependem dos servidores, onde há dois testemunhos que não se contradizem: 35% de média e 90% de pico podem ser verdade no mesmo dia. Se o pico for real, a economia pode ser perto de zero, ou exigir máquinas que cresçam só de madrugada. Descontados os custos das três primeiras ações, 37, sobram 382.

Uma promessa honesta: "**225 mil são quase certos. Até 542 são possíveis, se os servidores aguentarem o pico e as parceiras confirmarem. Volto em quatro semanas com a medição.**" A economia anual, com o ano cheio, é maior, e deve ser dita em outra linha.

**A escala de motoristas.** Não entra na meta. Ela não fica pronta neste ano, custa 700 e apoia-se na palavra de quem vende. E mexe na jornada de pessoas que não foram ouvidas. O próximo passo é uma conversa com o sindicato e uma visita a uma empresa que usa o sistema.

**Outra resposta também se sustenta:** começar pela medição dos servidores em paralelo, porque medir não ocupa Celina, e pôr a compra conjunta antes se a segunda parceira assinar. Já prometer 542 ou 1.180, a soma da coluna, não se sustenta.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Fila | Pela maior economia | Por semana de trabalho | Usa a data da telefonia para desempatar e explica |
| Meta | Promete a soma | Conta o resto do ano | Dá faixa, separa ano corrente de ano cheio e desconta os custos |
| Conflito de dados | Escolhe um lado | Pede medição | Mostra que média e pico podem ser ambos verdadeiros |
| Pessoas | Não aparecem | Cita o sindicato | Trata a jornada como condição, e não como risco de comunicação |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em programas públicos de redução de gasto, a ordem de execução segue a economia, a facilidade ou a data dos contratos?

**Método.** Estudo documental. Escolha de 5 a 8 programas brasileiros com plano e relatórios publicados. Para cada ação, registre economia prevista, custo, data prevista e data real. Compare a ordem real com as três ordens hipotéticas, por correlação de postos.

**Dado.** Planos de contratação, relatórios de gestão e acórdãos de tribunais de contas. Os contratos têm data de término no portal de compras.

**Ameaças à validade.** Só se publicam programas que duraram. A economia prevista pode ter sido escrita depois. Facilidade não tem medida pronta: peça a duas pessoas que a avaliem sem ver a ordem real.

**O que surpreenderia.** Se a data do contrato explicar melhor que a economia, a recomendação para gestoras muda: o calendário de vencimentos seria a primeira página do programa, e não um anexo.

# lembrar
## O que está firme, o que é aposta
| Afirmação | Que apoio tem |
|---|---|
| Para uma equipe e ações independentes, a ordem por economia por semana minimiza a espera | Prova, dadas as hipóteses |
| Metas com data podem exigir começar pelo caro e lento | Prova simples aqui; modelo com números ilustrativos [@vogtschilb2014] |
| A posição na lista muda o que é adotado | Observação de mais de 13 mil empresas [@muthulingam2013] |
| Reservar o piso conhecido não precisa esperar | Prova, se o piso for mesmo um piso |
| Alavancas estruturais dependem da adesão | Auditorias de um país; forte como aviso, fraco como frequência [@nao2012; @nao2016] |
| Pequenas vitórias criam apoio | Argumento de psicologia, sem medida em programas de custo [@weick1984] |

## O que ainda não se sabe
::: aberto As ações rasas atrapalham mesmo as profundas em tecnologia?
**Por que está aberta:** em prédios, o aprisionamento é descrito com exemplos e tratado como risco [@scis2020, p. 7, 9]. Não encontramos, nesta busca, um estudo que o meça em sistemas de informação.
**Método:** acompanhar por três anos organizações que ajustaram e reservaram capacidade antes de uma migração, e outras que migraram direto.
**Dado:** data prevista e real da migração, multas e contratos ainda vigentes no dia da troca.
**Ameaça:** quem adia a migração pode adiar por outros motivos.
**O que mudaria a conclusão:** se os contratos longos não atrasarem ninguém, a preocupação desta aula com a janela trocada cedo demais era exagerada.
:::

::: aberto O efeito da posição na lista vale para diretorias?
**Por que está aberta:** o estudo trata de empresas pequenas e médias que recebem uma lista de fora [@muthulingam2013]. Uma diretoria discute a lista em grupo e tem interesses nela.
**Método:** experimento com o mesmo conjunto de alavancas em ordens sorteadas, em grupos de gestoras e gestores.
**Dado:** ações escolhidas e tempo de fala dedicado a cada uma.
**Ameaça:** em laboratório, ninguém perde orçamento.
**O que mudaria a conclusão:** se a discussão em grupo apagar o efeito, a ordem da folha importa menos do que quem fala primeiro.
:::

## Se você guardar quatro frases
1. A conta de valor decide o que entra; o tempo da equipe decide a ordem.
2. O que é lento e tem data se decide primeiro, mesmo que termine por último.
3. A ação que cria uma parte fixa na conta vai por último, ou só até o piso.
4. Risco é uma chance mínima com nome, e não um algarismo de 1 a 3.
