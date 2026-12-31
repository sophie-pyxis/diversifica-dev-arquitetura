# ideia
## "Crítico" é um prazo, e um prazo precisa de três informações
Na primeira passada, cada processo ganhou uma curva e a diretoria traçou uma linha em 100 mil. O ponto em que a curva cruza a linha virou o prazo. Antes de subir, convém dizer isso com precisão, porque quase toda briga sobre criticidade vem de uma informação que ficou subentendida.

::: definicao Prazo tolerável de um processo
Seja $D_p(t, s)$ o dano acumulado quando o processo $p$ fica parado por um tempo $t$ e a parada começa na situação $s$. A situação reúne o dia, a hora e o volume. O dano não diminui quando a parada se alonga. Seja $\tau$ a tolerância que a direção escolheu. O **prazo tolerável** na situação $s$ é o maior $t$ em que $D_p(t, s) \le \tau$. O prazo que vai para o plano é o menor deles entre as situações plausíveis:

$$ T_p = \min_{s \in S} \; \max\{\, t : D_p(t, s) \le \tau \,\} $$
:::

São três informações: a curva, a tolerância e o conjunto $S$ de situações que alguém aceitou considerar. Quem conhece a curva é quem vive o processo. Quem escolhe a tolerância é quem responde pela organização. O conjunto $S$ costuma não ter dono, e é nele que a média de Jonas se escondeu: ele trocou o mínimo por uma média, e o dia 29 desapareceu.

A fórmula também mostra o que **não** aparece. Não há probabilidade em lugar nenhum. A análise de impacto supõe que a parada aconteceu e pergunta o que ela faz. O regulador britânico escreve isso como regra para a tolerância: ela é fixada supondo a interrupção, sem olhar a causa nem a chance [@ss121, § 3.5]. A chance entra depois, quando se compara o preço de duas soluções.

## A curva medida em quatro pontos promete menos do que parece
A folha do Ipê-Roxo termina com "pagamentos voltam antes de 4 horas; salários, antes de 8". Na oitava hora, porém, a perda dos salários já é de 110 mil. Jonas ouviu de Marta que o prazo real fica entre 4 e 8. Qual número alguém pode **garantir** com as quatro medidas que existem?

::: teorema O que as medidas garantem
Suponha que o dano nunca diminui com o tempo e que ele foi medido nos tempos $t_1 < t_2 < \dots < t_n$. Se $D(t_i) \le \tau$ e $D(t_{i+1}) > \tau$, o maior prazo que cumpre a tolerância em **toda** curva compatível com as medidas é $t_i$.
:::

::: demonstracao
Como o dano não diminui, $D(t) \le D(t_i) \le \tau$ para todo $t \le t_i$. Logo $t_i$ é seguro. Agora escolha qualquer $t$ entre $t_i$ e $t_{i+1}$. A curva que vale $D(t_i)$ até $t_i$ e salta para $D(t_{i+1})$ logo depois combina com todas as medidas e já passou da tolerância em $t$. Portanto nenhum prazo maior que $t_i$ está garantido.
:::

| Processo | Última medida abaixo de 100 mil | Primeira acima | Prazo garantido | Se a linha entre os pontos fosse reta |
|---|---|---|---|---|
| Pagamentos | 30 mil em 1 hora | 120 mil em 4 horas | 1 hora | cerca de 3 h 20 min |
| Salários | 0 em 4 horas | 110 mil em 8 horas | 4 horas | cerca de 7 h 40 min |
| Extrato | 90 mil em 24 horas | não medida | 24 horas | não se sabe |

A diferença entre a quarta e a quinta coluna é o tamanho da ignorância. Para os salários, a linha reta é uma aposta ruim: Lia contou que existe um horário de corte, e um corte produz um degrau. O prazo da folha é, então, uma hipótese com data para ser conferida, e a seção "Linha a linha" mostra como estreitá-la com poucas perguntas.

```svg alt="Barra do tempo de 0 a 24 horas para três processos. Verde é o trecho garantido, amarelo é o trecho que ninguém mediu, vermelho é o trecho fora da tolerância" legenda="Leia da esquerda para a direita. O verde está provado pelas medidas. O amarelo é onde a curva cruza a linha sem que se saiba a hora. Prometer dentro do amarelo é uma aposta, e convém dizer isso na folha. As horas não estão em escala."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M152 40V196" stroke="#334155" stroke-width="2"/><text x="152" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">1 h</text><path d="M222 40V196" stroke="#334155" stroke-width="2"/><text x="222" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">4 h</text><path d="M292 40V196" stroke="#334155" stroke-width="2"/><text x="292" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">8 h</text><path d="M384 40V196" stroke="#334155" stroke-width="2"/><text x="378" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">24 h</text><text x="102" y="74" font-size="16" fill="#e6edf3" text-anchor="end">pagamentos</text><rect x="112" y="52" width="40" height="32" rx="4" fill="#34d399"/><rect x="152" y="52" width="70" height="32" fill="#facc15"/><text x="187.0" y="74" font-size="18" fill="#0b1220" text-anchor="middle" font-weight="700">?</text><rect x="222" y="52" width="162" height="32" rx="4" fill="#fb8b8b"/><text x="102" y="122" font-size="16" fill="#e6edf3" text-anchor="end">salários</text><rect x="112" y="100" width="110" height="32" rx="4" fill="#34d399"/><rect x="222" y="100" width="70" height="32" fill="#facc15"/><text x="257.0" y="122" font-size="18" fill="#0b1220" text-anchor="middle" font-weight="700">?</text><rect x="292" y="100" width="92" height="32" rx="4" fill="#fb8b8b"/><text x="102" y="170" font-size="16" fill="#e6edf3" text-anchor="end">extrato</text><rect x="112" y="148" width="272" height="32" rx="4" fill="#34d399"/><rect x="20" y="212" width="16" height="16" rx="3" fill="#34d399"/><text x="43" y="226" font-size="15" fill="#e6edf3" text-anchor="start">garantido</text><rect x="136" y="212" width="16" height="16" rx="3" fill="#facc15"/><text x="159" y="226" font-size="15" fill="#e6edf3" text-anchor="start">ninguém sabe</text><rect x="280" y="212" width="16" height="16" rx="3" fill="#fb8b8b"/><text x="303" y="226" font-size="15" fill="#e6edf3" text-anchor="start">passou</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M112 200H384"/></circle></svg>
```

## Quatro tradições chamam de BIA coisas diferentes
A sigla vem do inglês *business impact analysis*. Duas pessoas podem usá-la na mesma reunião e pensar em documentos diferentes, porque ela mudou de dono várias vezes.

**A tradição do mercado.** Depois de 11 de setembro de 2001, três autoridades dos Estados Unidos reuniram o que o próprio setor considerava boa prática. O texto pede que as organizações centrais de compensação voltem **no mesmo dia útil**, com a meta de duas horas depois do evento, e que as empresas de peso nos mercados críticos busquem quatro horas [@sound2003, p. 5-6]. O motivo não é a perda de cada casa. Se um grande participante não liquida, os outros ficam sem o dinheiro que esperavam. O dano que define o prazo está **fora** de quem parou.

**A tradição dos sistemas.** Em 2010, o NIST, instituto de padrões dos Estados Unidos, organizou a análise em três passos: determinar os processos e a criticidade da recuperação, identificar os recursos necessários e definir a ordem de recuperação dos recursos [@nist34, p. 15-16]. O foco é o sistema de informação. O tempo máximo tolerável é do processo; a meta de recuperação é da peça técnica. Essa diferença está em [aula:riscooper].

**A tradição do risco.** Em 2022, e de novo na versão de fevereiro de 2025, o mesmo NIST alargou a pergunta. A análise de impacto passa a olhar também sigilo e integridade, e não só disponibilidade, e pede cenários de perda **parcial**, em que o serviço continua, pior [@quinn2025, p. i e 11]. Ela vira a entrada do registro de riscos da empresa.

**A tradição do serviço.** O regulador britânico começa pelo lado de fora. Um serviço importante entrega um resultado a uma pessoa ou empresa que se consegue identificar. Áreas internas, como a folha de pagamento dos próprios funcionários, não entram sozinhas na lista: aparecem dentro da corrente do serviço que sustentam [@ss121, § 2.1 e 2.7].

| Pergunta | Mercado, 2003 | Sistema, 2010 | Risco, 2025 | Serviço, 2021 |
|---|---|---|---|---|
| O que para? | a liquidação | um sistema | qualquer ativo que sustenta a missão | um serviço que alguém de fora recebe |
| Quem sofre? | os outros participantes | o processo da casa | a organização | clientes, a firma e o sistema financeiro |
| Como se mede? | hora, com o fim do dia útil | tempo tolerável | perda de sigilo, integridade ou disponibilidade | tempo, e também volume ou valor |
| Ponto cego | quem é pequeno | o dano sem sistema | a ordem de recuperação | a área interna que ninguém lembrou |

A última linha é leitura da aula. Ela serve de antídoto: se a sua análise segue uma tradição, procure de propósito o ponto cego dela.

## O que a norma brasileira pede, e as duas palavras que ela não traz
Para bancos e outras instituições do seu alcance, a política de continuidade precisa estabelecer um processo de análise de impacto nos negócios. Ele inclui **identificar, classificar e documentar** os processos críticos e **avaliar os potenciais efeitos** da interrupção [@cmn4557, art. 20, I]. São cinco linhas. Repare em duas ausências.

A primeira é a palavra **tempo**. O inciso I não manda desenhar uma curva. Os prazos aparecem no inciso III, como "estimados", dentro dos planos. A curva desta aula é um método que liga um inciso ao outro: ela explica de onde veio a estimativa.

A segunda é a palavra **dinheiro**. O texto fala em efeitos. Uma análise que só soma reais escolheu uma leitura estreita e deveria dizer que a escolheu.

Quem intermedeia valores mobiliários tem uma lista mínima. A CVM exige que os planos cubram, no que couber, a recepção e a execução de ordens, a liquidação com as entidades de mercado, a liquidação com clientes e a conciliação das posições. Também fixa um teto para a revisão e os testes: um ano. O resultado vai à administração com os pontos a melhorar [@cvm35, art. 38]. Aqui a norma já classificou quatro processos por você. A análise interna pode acrescentar, e não retirar.

::: limite O que foi lido, e quando
A Resolução CMN 4.557 foi lida no texto compilado do Banco Central em 30 de dezembro de 2026. As alterações mais recentes citadas na página tratam de outros artigos. A Resolução CVM 35 foi lida na versão consolidada no site da CVM, na mesma data, com as mudanças trazidas pela Resolução CVM 179, de 2023. O artigo 38 não mudou em relação ao original. Nada aqui é aconselhamento jurídico.
:::

## Cinco vizinhos com que a análise de impacto é confundida
- **A análise de risco** pergunta com que chance e por que causa algo para. A de impacto supõe que parou. Misturar as duas produz a frase "isso nunca cai, então não é crítico", que responde a outra pergunta.
- **O tempo de recuperação** é uma meta da equipe técnica e um número medido em ensaio. Ele responde a "em quanto tempo voltamos?". A análise responde a "em quanto tempo **precisamos** voltar?". O confronto é de [aula:riscooper].
- **O mapa de calor de capacidades** mostra onde investir para melhorar. Um processo pode funcionar muito bem, estar verde no [aula:mapacap] e ser o primeiro da fila da recuperação.
- **O critério de crise** diz quando a decisão muda de mãos durante o incidente. Ele usa os prazos daqui, e mora em [aula:crisecyber].
- **O valor do processo.** O Ipê-Roxo pode ganhar mais dinheiro com crédito do que com salários. Isso não põe o crédito na frente da fila: a fila se ordena pelo que estraga antes.

O último item é o mais difícil de dizer em voz alta. "O seu processo pode esperar" soa como "o seu trabalho vale menos". São frases diferentes, e quem conduz a análise precisa separá-las antes da primeira entrevista. A parte "Quebre de propósito" volta a isso, com a teoria e com uma cena.

# imagine
## A geladeira acerta na pressa e engana sobre o que está ligado a quê
**Onde a comparação acerta.** O que estraga antes vem antes, e o preço do objeto não entra na conta. Ela também mostra que esperar zero horas e esperar um dia são respostas honestas. Ninguém se ofende em nome do livro.

**Onde ela engana.** Na cozinha, cada alimento estraga sozinho. Em uma empresa, o sorvete é a senha de acesso ao feijão. O livro na estante pode ser o caderno com o telefone da eletricista. Se você pergunta só "isto estraga?", o caderno fica por último, e é ele que resolve a noite. A parte "Veja acontecer" calcula esse prazo herdado.

**O que ela esconde.** A luz pode cair em uma tarde de julho ou em um meio-dia de janeiro, e o sorvete não dura o mesmo. Alguém pode guardar ali um remédio que precisa de frio e ter vergonha de contar à visita que faz a lista. A pergunta "o que mais tem nessa geladeira, e de quem é?" vale mais que uma segunda conferência da prateleira de cima.

**Um teste para a sua comparação.** Complete a frase: "se faltar luz por mais tempo do que hoje imaginamos, a ordem muda porque…". Se não houver resposta, você descreveu uma hora da noite, e não a noite inteira.

# preveja
## Cinco apostas que a análise de impacto costuma perder
A previsão da primeira passada opunha o processo barulhento ao silencioso. As cinco abaixo têm evidência de fora do banco. Escreva o seu palpite antes de ler cada resposta.

**"Quem reclama mais é quem mais sofre."** Zhi Liu, Uma Bhandaram e Nikhil Garg estudaram os pedidos que moradores fazem à prefeitura sobre árvores caídas e buracos. O problema deles é o de Marta: quem não ligou não teve o problema, ou não ligou? Eles usaram os avisos **repetidos** sobre o mesmo caso para separar as duas coisas. Em mais de 100 mil avisos de Nova York e 900 mil de Chicago, alguns bairros avisam três vezes mais depressa que outros, para casos parecidos. Em Nova York, renda, diploma e proporção de moradores brancos andam junto com avisar mais [@liu2023, p. 1 e 8]. O telefone do extrato mede o dano **e** a facilidade de ligar. Quem recebe salário por meio de uma empresa parada talvez nem saiba para que banco reclamar.

**"Cada hora parada custa mais ou menos o mesmo."** O laboratório Lawrence Berkeley juntou 34 conjuntos de dados de pesquisas com consumidores de energia dos Estados Unidos, feitas entre 1989 e 2012, com mais de 105 mil respostas [@sullivan2015, p. 16]. Para um pequeno comércio, uma interrupção de até cinco minutos custa em média 412 dólares, e uma de uma hora, 647 [@sullivan2015, p. xii]. Quase dois terços do custo da primeira hora chegam nos primeiros minutos: o equipamento desliga, a venda se perde, tudo precisa religar. A curva começa com um **salto**. Uma folha que mede a partir de 1 hora não o enxerga.

**"A pessoa que conhece o processo sabe dizer o mínimo e o máximo."** Jack Soll e Joshua Klayman pediram intervalos a pessoas, com um grau de certeza declarado. A resposta certa caía fora deles bem mais vezes do que as pessoas previam. Em alguns casos, o intervalo tinha 40% da largura que seria necessária. O tamanho do erro mudava conforme o modo de perguntar [@soll2004]. As perguntas eram de conhecimento geral, e não de operação bancária. A direção interessa: "entre 80 e 120 mil", dito com segurança, pede uma segunda pergunta, do tipo "o que teria de acontecer para passar de 300?".

**"Quem se preparou se recuperou."** Christy Corey e Elizabeth Deitch ouviram gestores de 183 organizações da região de Nova Orleans, de seis a oito meses depois do furacão Katrina. Ter plano de emergência, preparar-se para a tempestade e comunicar-se bem com a equipe **não** tiveram efeito real no desempenho. O que pesou foram os danos e, mais que tudo, a perda de clientes e de pessoal [@corey2011]. Vale ler devagar. Só organizações sobreviventes responderam, o desempenho foi avaliado por quem gere, e a preparação era para uma tempestade, e não para meses sem moradores. Mesmo assim, o estudo tira de circulação a promessa fácil. A seção "Quebre de propósito" volta a ele.

**"Uma hora sem energia vale o mesmo para todo mundo."** No Brasil, um estudo da agência de energia estimou o custo da energia que deixa de ser entregue, por tipo de consumidor. Para interrupção não programada, o valor nacional é de 19,70 reais por quilowatt-hora na casa comum e de 4,40 na casa de baixa renda, segundo a dissertação de Maitê Nobre na Universidade Federal de Itajubá [@nobre2017, p. 61]. Leia de novo. A família pobre aparece com 22% do dano da outra. O método parte de curvas de consumo e do valor do lazer perdido. Ele mede o que o dinheiro mede. Se a sua curva só tem reais, ela carrega a mesma escolha.

## O que as cinco têm em comum
Em cada uma, alguém trocou o dano por um **sinal** do dano: o telefone, a média por hora, a segurança na voz, a existência do plano, o preço. Sinais são úteis e baratos. Eles erram sempre para o mesmo lado, contra quem tem menos voz, menos renda ou menos prática de reclamar.

# rodar
## A fila de Marta minimiza o pior dano, e dá para provar
Na primeira passada, a equipe única recuperou três processos em duas ordens. A ordem do prazo venceu. Foi sorte dos números? Existe um resultado antigo de pesquisa operacional que responde, e ele usa exatamente o que a folha de Marta tem: uma curva por processo, que nunca diminui.

Em 1973, Eugene Lawler mostrou como sequenciar tarefas em uma máquina só para que o **maior** custo seja o menor possível, com qualquer função de custo que não diminua e com regras do tipo "isto só depois daquilo" [@lawler1973]. A receita anda de trás para a frente [@graham1979, p. 292]. Some a duração de tudo. Entre as tarefas que podem ficar por último, ponha no fim a que custa **menos** naquele instante. Tire-a da lista e repita.

::: teorema A regra do último lugar
Uma equipe recupera $n$ processos, um depois do outro, sem pausas. O dano de cada um depende só da hora em que ele volta, e nunca diminui. Seja $P$ a soma das durações e $k$ o processo com o menor dano na hora $P$, entre os que não precisam vir antes de outro. Existe uma ordem ótima, no sentido do menor dano máximo, em que $k$ é o último.
:::

::: demonstracao
Tome uma ordem ótima qualquer, cujo último processo é $j \ne k$. Mova $k$ para o fim. Os processos que estavam depois de $k$ passam a voltar **mais cedo**, e o dano deles não aumenta. Os que estavam antes não mudam. O próprio $k$ passa a voltar na hora $P$, com dano menor ou igual ao que $j$ tinha nessa mesma hora, por escolha de $k$. Logo o dano máximo não aumentou. A troca respeita as dependências, porque nada precisava vir depois de $k$. Retirado $k$, o problema é o mesmo com um processo a menos.
:::

Quando o dano é o atraso em relação a um prazo, a regra vira a ordem do prazo mais curto primeiro, conhecida como regra de Jackson [@graham1979, p. 292]. Foi a que Marta usou. O programa aplica a regra às curvas da folha e depois confere com todas as ordens possíveis. Entre duas medidas, ele supõe uma linha reta, e essa suposição é da aula.

```python rodar
from itertools import permutations

HORAS = [0, 1, 4, 8, 24]
CURVA = {
    "pagamentos": [0, 30, 120, 300, 900],
    "salarios": [0, 0, 0, 110, 800],
    "extrato": [0, 1, 5, 40, 90],
}
DURA = {"pagamentos": 2, "salarios": 3, "extrato": 4}


def dano(p, t):
    y = CURVA[p]
    i = max(k for k in range(4) if HORAS[k] < t)
    passo = (t - HORAS[i]) / (HORAS[i + 1] - HORAS[i])
    return y[i] + (y[i + 1] - y[i]) * passo


def fila_de_lawler():
    falta, ordem = set(DURA), []
    while falta:
        fim = sum(DURA[p] for p in falta)
        ultimo = min(sorted(falta), key=lambda p: dano(p, fim))
        ordem.insert(0, ultimo)
        falta.remove(ultimo)
    return ordem


def avaliar(ordem):
    hora, danos = 0, []
    for p in ordem:
        hora += DURA[p]
        danos.append(dano(p, hora))
    return round(max(danos)), round(sum(danos))


print("regra:", fila_de_lawler())
for ordem in sorted(permutations(DURA), key=avaliar):
    print(*avaliar(ordem), " > ".join(ordem))
```

Cada linha traz o pior dano, a soma dos danos e a ordem. A regra devolve pagamentos, salários, extrato, com pior dano de 60 mil. A ordem de chegada, que começava pelo extrato, deixa 210 mil nos pagamentos. A pior de todas passa de 337 mil.

O ganho de saber o teorema é político, tanto quanto técnico. Marta não precisa defender que os salários importam mais que o extrato. Ela mostra que qualquer outra fila piora o pior caso, com as curvas que **eles mesmos** deram. Quem discorda tem um lugar para discordar: a própria curva.

## O prazo diz o que é permitido; o dano total escolhe entre as permitidas
Há uma sutileza que a regra do prazo esconde. Suponha dois processos inventados. O primeiro leva 1 hora para voltar, aguenta 10 e perde 40 mil por hora. O segundo leva 4 horas, aguenta 6 e perde 10 mil por hora.

| Fila | Quando voltam | Dentro do prazo? | Dano somado |
|---|---|---|---|
| Prazo mais curto primeiro | o segundo na hora 4, o primeiro na hora 5 | os dois | $40 + 200 = 240$ mil |
| O outro primeiro | o primeiro na hora 1, o segundo na hora 5 | os dois | $40 + 50 = 90$ mil |

As duas filas cumprem tudo. Uma custa quase o triplo da outra. A ordem do prazo garante que, se existe um jeito de ninguém atrasar, ela o encontra. Não garante que seja o mais barato.

Para o dano somado, quando cada processo perde um valor fixo por hora, a ordem ótima é a da razão entre a perda por hora e a duração, da maior para a menor. É a regra de Smith, de 1956 [@graham1979, p. 292]. Ela atende primeiro o que alivia muito e termina logo.

Agora encurte o prazo do segundo processo para 4 horas e meia. A fila barata passa a estourar esse prazo em meia hora. Nenhuma regra resolve isso, porque virou uma pergunta sobre valores: meia hora de atraso no segundo vale 150 mil no primeiro? Se o prazo veio de uma lei ou da vida de alguém, a resposta é não. Se veio de um palpite arredondado, talvez a resposta seja rever o prazo. A conta não decide, mas mostra o preço da decisão antes da noite ruim.

Com várias equipes, prazos, dependências e curvas quaisquer, achar a fila perfeita deixa de ter receita rápida conhecida. Mesmo com uma equipe só, minimizar a soma ponderada dos atrasos já está entre os problemas mais difíceis da área [@graham1979, p. 293]. Na prática, com dez processos, use a ordem do prazo, verifique se cabe e melhore à mão.

## Cabe na equipe? Um teste de somas responde antes do desastre
Davi pediu à diretoria um prazo curto para o extrato, de 8 horas. A segunda opção da primeira passada dizia que a equipe ficaria disputada. Dá para dizer mais que isso.

::: teorema Quando uma equipe só cumpre todos os prazos
Ordene os processos do prazo mais curto ao mais longo. Existe uma fila sem nenhum atraso se, e somente se, para cada processo a soma das durações até ele, incluindo a dele, não passa do prazo dele.
:::

::: demonstracao
Se as somas cabem, a própria ordem do prazo é uma fila sem atraso. Agora suponha que alguma soma não caiba: as durações dos processos $1$ a $m$ somam mais que o prazo $T_m$. Em qualquer fila, o último desses $m$ a voltar volta depois da soma de todos. O prazo dele é no máximo $T_m$, porque a lista está ordenada. Logo ele atrasa, seja qual for a fila.
:::

| Processo | Dura | Prazo | Soma até aqui | Cabe? |
|---|---|---|---|---|
| Pagamentos | 2 h | 4 h | 2 h | sim |
| Salários | 3 h | 8 h | 5 h | sim |
| Extrato, com o prazo que Davi pediu | 4 h | 8 h | 9 h | **não** |

Com uma equipe e essas durações, a promessa a Davi é falsa em **todas** as filas. Falta uma hora. A conversa muda de lugar. Em vez de "o extrato é crítico?", ela passa a ser "de onde sai uma hora?". Há quatro respostas: encurtar alguma recuperação, dar mais prazo a alguém, criar um jeito de trabalhar sem o sistema ou ter mais gente treinada.

Dividir a equipe de quatro em duas duplas parece resolver. Uma dupla faz pagamentos e salários, e a outra, o extrato. Se cada dupla for tão rápida quanto o grupo inteiro, tudo volta em 5 horas. Se cada dupla levar o dobro do tempo, os salários voltam em 10 horas e estouram. O ponto de virada está em 60% a mais: $5 \times 1{,}6 = 8$. Antes de prometer, alguém precisa medir uma dupla trabalhando. É um ótimo assunto para o próximo exercício.

```svg alt="Três blocos em fila: pagamentos de 0 a 2 horas, salários de 2 a 5, extrato de 5 a 9. O prazo de 8 horas corta o bloco do extrato" legenda="A largura de cada bloco é a duração. A linha vermelha é o prazo pedido para o extrato. O trecho escuro, de uma hora, não cabe em nenhuma ordem. A bolinha percorre o tempo da equipe."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><rect x="25" y="64" width="74" height="50" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="62.0" y="94" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700"></text><rect x="101" y="64" width="112" height="50" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="157.0" y="94" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">salários</text><rect x="215" y="64" width="150" height="50" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="271.0" y="94" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">extrato</text><text x="62" y="94" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">2 h</text><text x="48" y="52" font-size="15" fill="#fb8b8b" text-anchor="start">pagamentos</text><rect x="328" y="65" width="36" height="48" fill="#5b2229"/><path d="M328 44V136" stroke="#fb8b8b" stroke-width="4"/><text x="322" y="40" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">prazo: hora 8</text><text x="24" y="156" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="100" y="156" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="214" y="156" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="328" y="156" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="366" y="156" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="200" y="186" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">2 + 3 + 4 = 9 horas de trabalho</text><text x="200" y="210" font-size="16" fill="#fb8b8b" text-anchor="middle">uma hora não cabe em nenhuma ordem</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M24 128H366"/></circle></svg>
```

## O prazo se herda pela seta, e quem o herda costuma ser quem ninguém entrevistou
O Ipê-Roxo entrevistou os donos de doze processos. Ninguém entrevistou o serviço de senhas. Ele não perde dinheiro quando para: quem perde são os outros. Pela curva própria, poderia ficar por último.

::: definicao Prazo herdado
Se o processo $c$ precisa do recurso $r$ e ainda gasta um tempo $w_c$ depois que $r$ volta, o recurso precisa voltar até $T_c - w_c$. O prazo herdado de $r$ é o menor desses valores entre todos os que dependem dele, e o prazo final é o menor entre o herdado e o próprio.
:::

| Quem usa o serviço de senhas | Prazo | Trabalho depois da senha | A senha precisa voltar até |
|---|---|---|---|
| Pagamentos | 4 h | 1 h | 3 h |
| Salários | 8 h | 2 h | 6 h |
| Extrato | 24 h | 1 h | 23 h |

O prazo herdado é de 3 horas, mais curto que o de qualquer processo da lista. A conta se repete seta por seta: o serviço de nomes da rede, de que a senha depende, herda menos ainda. É por isso que uma análise que lista só processos de negócio produz uma fila impossível. Ela põe no topo os pagamentos e esquece a chave da porta.

Se o grafo não tem voltas, a conta termina e existe uma ordem de partida. Se há um ciclo, não existe.

::: teorema Sem ciclo há ordem, com ciclo não há
Existe uma ordem em que todo recurso volta depois daqueles de que precisa se, e somente se, o grafo de dependências não tem ciclo.
:::

::: demonstracao
Se existe a ordem, siga as setas de um ciclo: cada recurso voltaria depois do seguinte, e o primeiro voltaria depois de si mesmo, o que é impossível. Se não há ciclo, algum recurso não depende de nenhum outro ainda parado; do contrário, seguir as setas em um conjunto finito acabaria repetindo um nome, e isso seria um ciclo. Religue esse recurso, retire-o e repita.
:::

O ciclo mais comum é discreto. Para entrar no painel que religa o serviço de senhas, a pessoa digita uma senha. O plano precisa de uma saída escrita: uma conta de emergência guardada fora do sistema, testada, com registro de quem a usou. Na parte "Quebre de propósito", dois casos reais mostram o que acontece quando ninguém desenhou o ciclo.

```svg alt="Rede de dependências: nomes da rede liga ao serviço de senhas, que liga a pagamentos, salários e extrato. Os prazos são 2, 3, 4, 8 e 24 horas" legenda="Os prazos à direita vieram das entrevistas. Os da esquerda foram calculados, andando contra as setas. A bolinha mostra a ordem da volta. A caixa sem dono é a que tem o prazo mais curto."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="70" y="26" font-size="15" fill="#facc15" text-anchor="middle">calculado</text><text x="318" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">entrevistado</text><rect x="12" y="96" width="104" height="68" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="64" y="120" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">nomes</text><text x="64" y="150" font-size="20" fill="#facc15" text-anchor="middle" font-weight="700">2 h</text><rect x="146" y="96" width="96" height="68" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="194" y="120" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">senhas</text><text x="194" y="150" font-size="20" fill="#facc15" text-anchor="middle" font-weight="700">3 h</text><path d="M116 130L143 130" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M143 130L135.1 125.7L135.1 134.3z" fill="#facc15"/><rect x="284" y="42" width="106" height="54" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="337" y="64" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">pagamentos</text><text x="337" y="86" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">4 h</text><path d="M242 130L281 69" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M281 69L273.1 73.3L280.4 78.0z" fill="#fb8b8b"/><rect x="284" y="108" width="106" height="54" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="337" y="130" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">salários</text><text x="337" y="152" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">8 h</text><path d="M242 130L281 135" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M281 135L273.7 129.7L272.6 138.3z" fill="#34d399"/><rect x="284" y="174" width="106" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="337" y="196" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">extrato</text><text x="337" y="218" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">24 h</text><path d="M242 130L281 201" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M281 201L281.0 192.0L273.4 196.2z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M116 130H242L281 69"/></circle><text x="130" y="196" font-size="16" fill="#facc15" text-anchor="middle">sem dono,</text><text x="130" y="216" font-size="16" fill="#facc15" text-anchor="middle">prazo mais curto</text></svg>
```

## O reforço certo cabe em dois dias, e a conta diz quando ele se paga
Jonas quase tirou os salários da lista com uma média. O conserto pôs prontidão reforçada nos dias 29 e 30. Quanto isso vale? Os números são inventados. Uma noite de reforço custa 6 mil. Com reforço, 80% da perda de um dia parado é evitada.

O reforço de um dia se paga quando a chance de parada naquele dia, vezes a perda evitada, passa de 6 mil. No dia 29, a perda evitada é de $0{,}8 \times 800 = 640$ mil, e a chance mínima é $6 / 640$, perto de 0,9%. No dia 30, é $6 / 560$, perto de 1,1%. Nos outros 28 dias a perda é zero, e o reforço nunca se paga.

Reforçar o mês inteiro custaria 180 mil. Reforçar dois dias custa 12 mil e protege o mesmo. A média de Jonas errava para menos e tirava os salários da lista. O medo de errar levaria ao extremo oposto e gastaria quinze vezes mais. O calendário evita os dois erros.

::: limite O que a conta supõe
Que a chance de parar é a mesma todos os dias. Pode não ser. No fechamento do mês há mais volume e mais pressa, e as mudanças que ficaram para a última hora entram juntas. Se a chance sobe justamente no dia 29, o reforço vale mais que o calculado. Confira no registro de incidentes da casa em que dias do mês as paradas caíram, antes de supor que são todos iguais.
:::

# linhas
## A anotação da dona dos salários muda a natureza do prazo
A quinta linha da folha diz que há um horário de corte no fim do dia. Ela é mais que uma explicação do salto. Ela mostra que o dano dos salários obedece a um **relógio de parede**, e não a um cronômetro.

Suponha que o corte seja às 17h. Lia pensou em uma parada de manhã. Troque a hora em que a parada começa.

| A parada começa às | Tempo até o corte | O que a curva de Lia dizia para esse tempo |
|---|---|---|
| 9h | 8 horas | já passou da tolerância |
| 13h | 4 horas | perda zero |
| 15h | 2 horas | perda zero |
| 16h30 | meia hora | perda zero |

A curva da folha foi desenhada para as 9 horas da manhã, sem que ninguém tenha escrito isso. Para uma parada às 16h30, ela diz que há 4 horas de sossego. Há 30 minutos.

::: teorema Prazo de parede não cabe em um número de horas
Suponha que o dano só apareça se o processo estiver parado no instante $H$. Para uma parada que começa em $s < H$, o prazo tolerável é $H - s$. O menor deles, entre todos os começos possíveis antes de $H$, chega tão perto de zero quanto se queira.
:::

::: demonstracao
Se a parada acaba antes de $H$, não há dano; se atravessa $H$, há. Logo o maior tempo sem dano é $H - s$. Quando $s$ se aproxima de $H$, essa diferença se aproxima de zero.
:::

A consequência é forte. Nenhuma meta de recuperação em horas protege os salários de uma parada às 16h30. O remédio está em outro lugar: **sair de perto do relógio**. Enviar o lote às 11h, e não às 16h, dá seis horas de folga em qualquer dia, sem comprar nenhum equipamento. Quando a análise acha um prazo de parede, a primeira pergunta é se o trabalho pode terminar antes, e só a segunda é quanto custa voltar depressa.

O regulador britânico aceita as duas formas. A tolerância pode ser um período, como 24 horas, ou um **ponto no tempo**, como o fim do dia [@ss121, § 3.12]. E lembra que ela vale para os horários de pico, e não só para os dias normais [@ss121, § 3.9].

```svg alt="Relógio de um dia com o corte às 17 horas. Três paradas, começando às 9, às 13 e às 16h30, têm 8 horas, 4 horas e meia hora até o corte. Um lote enviado às 11 horas escapa das duas últimas" legenda="Cada barra é o tempo que sobra até o corte. A mesma equipe e o mesmo sistema têm oito horas ou trinta minutos, conforme a hora da falha. A marca verde é o lote enviado cedo: depois dela, o corte deixa de ameaçar."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M20 38V44" stroke="#475569" stroke-width="2"/><text x="56" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">9h</text><path d="M56 38V44" stroke="#475569" stroke-width="2"/><path d="M92 38V44" stroke="#475569" stroke-width="2"/><text x="128" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">11h</text><path d="M128 38V44" stroke="#475569" stroke-width="2"/><path d="M164 38V44" stroke="#475569" stroke-width="2"/><text x="200" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">13h</text><path d="M200 38V44" stroke="#475569" stroke-width="2"/><path d="M236 38V44" stroke="#475569" stroke-width="2"/><path d="M272 38V44" stroke="#475569" stroke-width="2"/><path d="M308 38V44" stroke="#475569" stroke-width="2"/><text x="344" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">17h</text><path d="M344 38V44" stroke="#475569" stroke-width="2"/><path d="M380 38V44" stroke="#475569" stroke-width="2"/><path d="M20 44H380" stroke="#475569" stroke-width="2"/><rect x="56" y="62" width="288" height="28" rx="4" fill="#34d399"/><text x="254.0" y="82" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">8 h</text><rect x="200" y="106" width="144" height="28" rx="4" fill="#facc15"/><text x="272.0" y="126" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">4 h</text><rect x="326.0" y="150" width="18.0" height="28" rx="4" fill="#fb8b8b"/><text x="318.0" y="170" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">30 min</text><path d="M344 36V204" stroke="#fb8b8b" stroke-width="4"/><text x="344" y="222" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">corte</text><path d="M128 50V204" stroke="#34d399" stroke-width="3" stroke-dasharray="6 4"/><text x="128" y="222" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">lote enviado cedo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M20 44H344"/></circle></svg>
```

## A entrevista é uma busca, e cada pergunta corta o intervalo ao meio
Marta mediu 1, 4, 8 e 24 horas. Para os pagamentos, sobrou um intervalo de três horas entre o que se sabe seguro e o que já estourou. Quantas perguntas faltam?

::: teorema Perguntas para chegar à precisão desejada
Se o dano nunca diminui e o prazo está em um intervalo de largura $L$, perguntar sempre pelo meio reduz a incerteza a $L / 2^k$ depois de $k$ perguntas. Para chegar a uma precisão $\epsilon$, servem $k = \lceil \log_2 (L / \epsilon) \rceil$ perguntas.
:::

::: demonstracao
Pergunte se o dano no ponto médio passa da tolerância. Se passa, o prazo está na primeira metade; se não, na segunda, porque a curva não diminui. A largura cai à metade a cada resposta. Queremos $L / 2^k \le \epsilon$, que equivale a $k \ge \log_2 (L / \epsilon)$.
:::

Para os pagamentos, $L = 3$ horas. Com três perguntas a incerteza cai para pouco mais de 20 minutos. Com quatro, para 11. Quem monta uma planilha com 24 colunas pede à entrevistada 24 números e recebe cansaço. Quem pergunta pelo meio pede três comparações.

A pergunta também muda de forma. "Quanto se perde em duas horas e meia?" pede um cálculo. "Com duas horas e meia, já passou do que a diretoria aceita, ou ainda não?" pede uma comparação, que a memória responde melhor. Depois dela vem a que vale mais: **"o que acontece nessa hora que não acontecia na anterior?"**. Se a resposta for um fato, como um corte, uma multa, uma troca de turno ou um estoque que acaba, você achou um degrau. Se for "vai piorando", você tem uma rampa, e a precisão importa menos.

Um roteiro de quarenta minutos, com uma pessoa que faz o trabalho e uma que responde por ele:

1. **Conte o último dia em que isso parou.** Data, hora, quanto durou, quem ligou primeiro, o que você fez com papel e telefone.
2. **Quem está do outro lado?** Que pessoa fica sem quê. Se a resposta for o nome de um sistema, pergunte de novo.
3. **Qual é o pior dia e a pior hora para parar?** Só depois disso desenhe a curva, para essa hora.
4. **Bissecção**, até a precisão que muda alguma decisão.
5. **O que você precisa para voltar?** Senha, arquivo, pessoa, fornecedor. Cada resposta é uma seta.
6. **Como se vive sem o sistema por enquanto?** Existe um jeito manual? Por quantas horas, com quanta gente?
7. **O que não estou perguntando?**

A sexta pergunta muda a curva. Se a agência consegue pagar à mão por três horas, o prazo do sistema cresce três horas, e o preço passa a ser treinar gente e conferir depois. Muitas análises registram o prazo sem o jeito manual e compram tecnologia para cobrir o que uma pasta impressa resolvia.

## Avisar antes também encurta a curva
A primeira opção da primeira passada era manter as 24 horas do extrato e preparar um aviso. Parecia um prêmio de consolação. O setor elétrico tem um número que faz pensar.

No estudo brasileiro sobre o custo da energia que falta, a interrupção **programada** vale uma fração da não programada. A casa comum passa de 19,70 para 2,60 reais por quilowatt-hora. A dissertação explica que a nota técnica da agência fixou essa relação em 13% [@nobre2017, p. 61-62]. É um parâmetro adotado, e não uma medida feita família por família. A ideia por trás dele é conhecida de qualquer pessoa: quem sabe que a luz acaba às 14h lava a roupa de manhã.

Em uma parada de sistema, ninguém avisa na véspera. Mas o aviso no **primeiro minuto**, com uma hora provável de volta, dá à dona do mercadinho a chance de fechar o caixa de outro jeito. O dano por hora depende do que as pessoas conseguem fazer enquanto esperam, e isso depende do que elas sabem. Por isso a curva deveria ser desenhada duas vezes: com aviso honesto e sem aviso. A diferença entre as duas é o valor da mensagem, e costuma sair mais barata que um servidor.

## Reais, pessoas e lei não se somam; cada um tem a sua linha
O texto da norma fala em efeitos. O NIST sugere categorias próprias da organização, com escalas que descrevam a gravidade [@nist34, p. 17]. A tentação seguinte é dar nota de 1 a 5 a cada categoria, somar e ordenar pela soma. Parece justo. O resultado depende de como a escala foi escrita.

| Processo | Dinheiro | Pessoas | Soma | Soma se a nota 5 de pessoas virar 7 |
|---|---|---|---|---|
| Crédito a empresas | 5 | 2 | **7** | 7 |
| Pagamento de benefícios | 1 | 5 | 6 | **8** |

A palavra que descreve a nota máxima não mudou. Só o número colado nela mudou, e a fila se inverteu. Notas assim dizem ordem, e não distância; [aula:matrizrisco] desmonta o problema com calma.

A saída desta aula é não somar. Cada efeito ganha a sua própria tolerância, com palavras: até 100 mil reais; nenhuma pessoa sem o dinheiro do mês; nenhum prazo legal perdido. O prazo do processo é o **menor** entre os prazos de cada efeito.

$$ T_p = \min\{\, T_p^{\text{dinheiro}},\; T_p^{\text{pessoas}},\; T_p^{\text{lei}} \,\} $$

::: teorema O mínimo não liga para a escala
Se cada efeito é medido por uma escala própria e a tolerância é escrita na mesma escala, trocar a escala por outra que preserve a ordem não muda nenhum prazo, nem o mínimo entre eles.
:::

::: demonstracao
Seja $g$ uma função que preserva a ordem de forma estrita. Então $D(t) \le \tau$ vale exatamente quando $g(D(t)) \le g(\tau)$. O conjunto dos tempos aceitáveis é o mesmo, e o maior deles também.
:::

O preço do mínimo é que ele não faz trocas. Um processo com um efeito grave e quatro leves fica na mesma linha que outro com cinco graves. Para o prazo, isso é correto: um único efeito fora do limite já causa o dano. Para decidir **onde gastar** quando não dá para proteger os dois, as outras linhas voltam a importar, e a escolha é de quem responde por ela.

## A curva média esconde quem estoura primeiro
A mesma parada dura o mesmo tempo para todo mundo e machuca de modos diferentes. Amir Esmalian e colegas estudaram famílias da região de Houston depois do furacão Harvey, em 2017. Eles usam a ideia de **zona de tolerância**: por quanto tempo a casa aguenta sem o serviço. Ela depende da necessidade, do preparo, da existência de substituto, da rede de apoio e da experiência anterior, e varia entre grupos sociais [@esmalian2021].

Leve isso ao Ipê-Roxo. O extrato aguenta 24 horas em média. Para quem tem três contas em bancos diferentes, talvez aguente uma semana. Para a dona de um mercadinho que fecha o caixa pelo extrato e paga o fornecedor à noite, aguenta até as 19h. A curva única somou as duas e deu 90 mil, dez abaixo da linha.

O conserto cabe em uma coluna a mais na folha: **"quem estoura antes de todos, e quando?"**. Ela não obriga a acelerar o processo inteiro. Muitas vezes uma saída para aquele grupo resolve, como um saldo por telefone. A terceira opção da primeira passada, refazer a curva com efeitos além do dinheiro, era o começo disso. Repare no que ela exige: ouvir gente que não estava na reunião.

O número da energia, na parte "Preveja", é o alerta. Se a análise mede só a perda em reais, a pessoa que tem pouco perde pouco. O método não tem intenção de ofender. Ele só repete, na fila da recuperação, a desigualdade que já existia na renda.

## O ponto em que as curvas se cruzam não é o mais barato
O guia do NIST traz um gráfico que virou padrão em apresentações. Uma curva desce: quanto mais tempo se aceita ficar parado, mais barata é a solução. Outra sobe: quanto mais tempo parado, maior o dano. O texto indica o cruzamento das duas como o ponto de equilíbrio [@nist34, p. 18]. O desenho ensina bem a ideia da troca. A leitura literal está errada.

::: teorema O melhor ponto é onde as inclinações se compensam
Se o gasto total é $G(t) = C(t) + D(t)$, com $C$ e $D$ deriváveis, em um mínimo interior vale $C'(t) = -D'(t)$. O cruzamento $C(t) = D(t)$ é outra condição.
:::

::: demonstracao
No mínimo interior, $G'(t) = C'(t) + D'(t) = 0$. Nada nessa igualdade obriga os dois valores a serem iguais. Um exemplo separa os dois: com $C(t) = 64/t^2$ e $D(t) = t$, o cruzamento está em $t = 4$, com gasto total 8. A derivada se anula em $t^3 = 128$, perto de $t = 5{,}04$, com gasto total perto de 7,56.
:::

Por que o gráfico engana tão bem? Porque, com $C(t) = a/t$ e $D(t) = bt$, os dois pontos coincidem: ambos ficam em $\sqrt{a/b}$. É o desenho que quase todo mundo rabisca. Com um degrau, como o dos salários, nem o cruzamento nem a derivada servem: o melhor ponto costuma ser um passo antes do degrau, e a pergunta volta a ser onde ele está.

## A folha do processo, preenchida
Cada processo do Ipê-Roxo termina a análise com uma folha. Esta é a dos salários. Os números são inventados.

| Campo | O que está escrito |
|---|---|
| O que é, para quem | crédito do salário na conta de quem trabalha nas empresas clientes |
| Quem respondeu | Lia, dona do processo, e Tomé, que opera o lote; 14 de dezembro |
| Pior situação plausível | dia 29, com o lote ainda não enviado |
| Tipo de prazo | de parede: 17h |
| Efeito que manda | pessoas sem o salário no dia; em reais, 110 mil na oitava hora de uma parada que começa às 9h |
| O que está garantido e o que é palpite | garantido até 4 horas para parada às 9h; entre 4 e 8, palpite |
| Jeito manual | nenhum hoje |
| Precisa de quê para voltar | senhas, rede, arquivo da empresa cliente, uma pessoa que saiba reenviar |
| Quem estoura antes de todos | quem recebe por dia trabalhado e paga aluguel no dia 30 |
| Mudança proposta | lote enviado às 11h, a partir de fevereiro |
| Prova que falta | reenvio de um lote de teste, cronometrado, no exercício de março |
| O que obriga a refazer | novo horário de corte, cliente com mais de 20% do volume, exercício que desminta a folha |

As duas últimas linhas dão vida ao documento. O exercício entra **antes** de a folha ser aprovada como verdade, e tem o direito de derrubá-la. O modo de medir o exercício, e o que um teste isolado não prova, estão em [aula:riscooper].

Sobre a frequência, a norma do CMN diz "adequada" e a da CVM, no máximo um ano. O gatilho por evento costuma pegar mais que o calendário. Se o processo muda três vezes por ano e a folha é revista em janeiro, ela descreve um processo que já não existe durante boa parte do ano. A data de revisão é um piso.

# quebre
## No Texas, desligaram o gás para economizar luz, e a luz vinha do gás
A média de Jonas errou a conta. Existe um erro anterior a qualquer conta: o recurso que ninguém pôs na lista. Este caso é real e foi investigado por duas autoridades de energia dos Estados Unidos [@ferc2021].

Em fevereiro de 2021, uma onda de frio derrubou usinas no Texas. Faltou energia, e a operadora da rede precisou cortar bairros inteiros para o sistema não cair. Os planos de corte protegiam os consumidores críticos: hospital, polícia, bombeiros, água. Muitas das usinas queimam gás. E os poços, os compressores e as fábricas que tratam o gás usam eletricidade.

A maioria das instalações de gás que a investigação consultou **não estava identificada como carga crítica** nem protegida de outra forma. A operadora não previu que os próprios cortes parariam a produção de gás e, com ela, mais usinas [@ferc2021, p. 155]. A falta de energia, somando a do frio e a dos cortes, respondeu por 23,5% da queda na produção de gás no episódio. O relatório avisa que não consegue separar uma causa da outra [@ferc2021, p. 175].

Onde estava a lista? Em um cadastro que dependia de o próprio interessado avisar à distribuidora [@ferc2021, p. 43]. O presidente de uma delas contou que começou o evento com 35 instalações de gás na lista de "não desligar" e acrescentou outras 168 até o fim [@utexas2021, p. 32]. A análise foi feita durante a crise, uma ligação de cada vez.

Há um detalhe que parece piada e é um incentivo. Pelo menos cinco locais que se declararam infraestrutura crítica de gás participavam de um programa que **paga** para desligar quando falta energia. Eles só se declararam críticos depois de terem sido desligados [@utexas2021, p. 56]. Quem preencheu um formulário buscava uma receita; quem deveria preencher o outro talvez nem soubesse que ele existia.

E ninguém podia dizer que era novidade. O mesmo relatório lembra que, depois de outra onda de frio, em 2011, já se recomendara rever quais cargas da produção e do transporte de gás eram críticas [@ferc2021, p. 48]. Dez anos separam a recomendação do apagão.

| O que faltou na análise | A pergunta que teria achado |
|---|---|
| O ciclo: luz precisa de gás, gás precisa de luz | "Do que você precisa para voltar? E esse, do que precisa?" |
| Um dono para a lista | "Quem **procura** os críticos que não se inscreveram?" |
| O contrato que dizia o contrário | "Em que outro papel esse mesmo lugar aparece?" |

```svg alt="Ciclo entre usina, rede, compressor de gás e gás. O corte de energia atinge o compressor, que reduz o gás da usina. Uma etiqueta mostra que o compressor não estava na lista crítica" legenda="Siga a bolinha. Cada volta do ciclo piora a seguinte. O corte foi feito para aliviar a rede e atingiu quem alimentava as usinas. A caixa tracejada é o que faltava na lista."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="134" y="16" width="132" height="58" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="40" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">usina</text><text x="200" y="62" font-size="15" fill="#a9b7c6" text-anchor="middle">queima gás</text><rect x="262" y="106" width="126" height="58" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="325" y="130" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">rede</text><text x="325" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">falta energia</text><rect x="126" y="196" width="148" height="58" rx="8" fill="#3a1c22" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><text x="200" y="220" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">compressor</text><text x="200" y="242" font-size="15" fill="#fb8b8b" text-anchor="middle">fora da lista</text><rect x="12" y="106" width="126" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="75" y="130" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">gás</text><text x="75" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">diminui</text><path d="M266 58L318 103" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M318 103L314.9 94.6L309.2 101.1z" fill="#6aaeff"/><path d="M318 164L276 206" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M276 206L284.6 203.5L278.5 197.4z" fill="#fb8b8b"/><path d="M126 214L82 167" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M82 167L84.2 175.7L90.5 169.8z" fill="#34d399"/><path d="M82 106L132 58" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M132 58L123.3 60.4L129.3 66.6z" fill="#34d399"/><text x="352" y="204" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">corte</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M266 58L325 106V164L274 208H126L75 164V106L134 58Z"/></circle></svg>
```

## O painel de avisos dependia do serviço que tinha caído
O segundo caso é menor e mais perto de quem trabalha com sistemas. Em 28 de fevereiro de 2017, uma pessoa da equipe da Amazon Web Services executou um comando para retirar alguns servidores do serviço de armazenamento S3 em uma região. Um valor digitado errado retirou mais do que devia, e dois subsistemas precisaram ser religados por completo. Isso não era feito, nas regiões maiores, havia muitos anos, e levou mais tempo que o esperado [@aws2017].

Durante quase duas horas, a empresa não conseguiu atualizar a situação dos serviços no painel público de avisos. O console do painel dependia do próprio S3. Os avisos saíram por uma rede social e por um texto no topo da página [@aws2017].

Leia com o método desta aula. "Avisar os clientes" é um processo. Perde pouco dinheiro por hora e raramente aparece em uma lista de críticos. Só que o prazo dele **encolhe** quando qualquer outro processo para: o momento em que ele mais importa é quando tudo caiu. A norma brasileira põe as ações de comunicação dentro do plano [@cmn4557, art. 20, III]. Trate o aviso como um processo com folha própria, e faça a ele a pergunta que faltou: do que você precisa para funcionar **no dia em que nós não funcionamos**?

O relato é da própria empresa. Ele conta o que ela quis contar, e serve bem para a dependência, que ela admite e diz ter corrigido.

## A lista de críticos que ninguém sabia justificar
Ilse van Beulen estudou por dentro a continuidade de um grande grupo financeiro sul-africano. [aula:riscooper] conta os ensaios. Aqui interessa a lista. As aplicações críticas estavam lá, e as pessoas sabiam explicar **de boca** por que cada uma era crítica. Para os sistemas antigos, não havia análise nenhuma escrita que sustentasse a presença deles na relação [@beulen2010, p. 65].

A equipe criou então um formulário. Pediu a análise para a substituição do correio eletrônico. A resposta de um executivo de tecnologia foi que aquilo era burocracia, perda de tempo, e que ele não participaria. A do arquiteto foi igualmente negativa. A coordenadora escreveu o que sentia: sem justificar por que uma aplicação é crítica, não dá para justificar por que a continuidade existe. E se os executivos acham perda de tempo, como convencer quem está abaixo deles? [@beulen2010, p. 72]

Seria cômodo pôr a culpa na má vontade. Olhe o pedido pelo lado de quem o recebeu. O formulário chegou no meio de um projeto com data. Pedia o que ele já sabia, para uso de outra área. Não dizia o que mudaria para ele. Mais abaixo, a teoria do poder ajuda a entender por que tanta gente inteligente responde assim.

É o estudo de uma empresa, feito por alguém de dentro, com as falas que ela escolheu. Vale como descrição de um mecanismo, e não como estatística.

## Há quem defenda rasgar a análise de impacto
Uma corrente de profissionais, chamada continuidade adaptativa, propõe **eliminar** a análise de impacto. Vale conhecer o argumento inteiro, porque ele acerta em pontos que esta aula também defende [@lindstedt2015].

O dano depende de fatores demais, dizem, e do momento exato. Forçar um número único para o prazo é quase sempre impossível e impreciso; a resposta honesta a "em quanto tempo isso precisa voltar?" é "depende". A liderança já sabe o que é crítico, pela experiência. A sequência da recuperação só pode ser decidida no dia, porque cada desastre é diferente. O esforço deveria ir para treinar pessoas e melhorar a capacidade de resposta, e não para produzir papel. Só valem limites de tempo precisos e conhecidos, como ameaça à vida, lei e contrato.

::: debate A análise de impacto ajuda ou atrapalha?
**Contra.** Os números da folha são frágeis. A pesquisa sobre intervalos dá razão a essa corrente: as pessoas têm certeza demais [@soll2004]. O estudo do Katrina também a ajuda, porque o plano escrito não fez diferença no desempenho [@corey2011]. E muita análise real termina em uma pasta que ninguém abre.

**A favor.** "A liderança já sabe" foi o que aconteceu no Texas, onde quem operava a rede não sabia o que não sabia. Lia, dona do processo, errou o próprio prazo até ver as quatro medidas. A sequência do dia será outra, e ainda assim a **dependência** entre senha e pagamento não muda com o tipo de desastre.

**Onde as duas se encontram.** O valor está menos no número e mais no que a entrevista descobre: o corte das 17h, a seta que faltava, quem estoura primeiro. Um número com a etiqueta "palpite" é honesto. O mesmo número sem etiqueta é o que a corrente adaptativa tem razão de combater.
:::

A própria corrente mede pouco o que promete. Um artigo de um dos seus autores calcula que a abordagem entrega valor ao menos onze vezes mais depressa. O cálculo usa uma organização hipotética e horas estimadas por ele, e o resumo avisa que a margem de erro pode ser grande [@lindstedt2020]. As duas escolas pedem confiança com pouca prova. Quem escolher uma deveria combinar, no mesmo dia, o que contaria como sinal de que errou.

## Preparar-se não adianta? O que o Katrina deixa dizer
O resultado de Corey e Deitch merece uma segunda leitura, porque será usado contra o seu orçamento. O plano, a preparação e a comunicação não tiveram efeito real no desempenho, de seis a oito meses depois [@corey2011]. Três explicações cabem nos dados que o resumo descreve:

1. **O plano não cobria o que aconteceu.** Ele tratava da tempestade. O dano veio da cidade vazia, sem clientes e sem funcionários.
2. **Os casos em que o plano faltou não estão na amostra.** Só responderam organizações que sobreviveram. Se algumas fecharam por falta de plano, o estudo não as vê.
3. **O plano não serve mesmo.** É possível, e os dados não a excluem.

A primeira explicação é uma lição para a folha. O dano de uma parada longa muda de natureza. O relatório sobre energia faz o mesmo aviso: as estimativas dele valem para interrupções curtas, de até 24 horas, e não devem ser usadas para planejar paradas de dias, porque os efeitos indiretos sobre a economia em volta ficam de fora [@sullivan2015, p. xiv]. No Ipê-Roxo, ninguém mediu o extrato depois de um dia. A frase de Marta, "vale até 24 horas, e só até ali", é a mais importante da reunião.

## Medir quanto a sua falta dói é medir quanto poder você tem
Por que a conversa sobre criticidade esquenta tanto? Uma teoria de 1971 responde de um modo que assusta quem conduz a análise.

David Hickson e colegas propuseram que o poder de uma área, dentro de uma organização, vem de três coisas: lidar com a incerteza dos outros, ser difícil de substituir e ser central no fluxo de trabalho [@hickson1971]. Na segunda parte do estudo, com sete organizações de quatro áreas cada, a centralidade foi separada em duas: quantas áreas dependem de você, e **com que rapidez** a sua parada atinge o resultado final [@hinings1974]. Releia essa última. É a definição do prazo tolerável.

A análise de impacto é, sem dizer, um instrumento que mede uma das fontes do poder e publica o resultado em uma tabela. Quem está no topo ganha um argumento para o orçamento do ano. Quem está no fim lê que pode faltar. Não é surpresa que as pessoas negociem a curva.

O orçamento, aliás, já foi estudado por esse ângulo. Jeffrey Pfeffer e Gerald Salancik mediram o poder dos departamentos de uma universidade dos Estados Unidos. Os mais poderosos recebiam uma fatia maior do dinheiro, mesmo descontados a carga de trabalho, o prestígio nacional e o tamanho. Quanto mais poderoso o departamento, menos a verba acompanhava o trabalho dele [@pfeffer1974]. É uma universidade, com medidas de associação. Serve para uma pergunta que Marta pode fazer em silêncio: se eu ordenasse os doze processos pelo cargo de quem os defende, a fila seria parecida com esta?

Michael Jensen descreve o outro lado. Quando a recompensa depende de um alvo negociado, quem negocia o alvo tem motivo para mentir, e quem o recebe também, e a organização perde a informação de que precisava para coordenar as áreas. Ele mesmo reconhece que a evidência do custo disso não é extensa [@jensen2003]. Troque "alvo" por "nível de criticidade" e o mecanismo fica igual.

## A dona que pediu para não ser crítica
Todo mundo se prepara para quem infla o próprio processo. O caso mais perigoso é o contrário.

Célia cuida do fechamento do dia no Ipê-Roxo. O fechamento roda de madrugada e produz o saldo com que o banco abre. Na folha dela está escrito: "Pode esperar 24 horas". Marta segue as setas e encontra outra coisa. Sem o fechamento até as 6h, os pagamentos não abrem.

Marta passa na mesa de Célia no fim da tarde.

"Você sabia da seta?"

"Sabia. Você perguntou do **meu** processo. O meu espera." Célia fecha a porta. "Vou ser franca. Em 2023 a minha outra área virou crítica. Ganhei dois exercícios por semestre, uma auditoria e plantão de domingo. Não ganhei ninguém. Tenho três pessoas. Uma já me disse que, com plantão, vai embora. Se ela for, o seu fechamento crítico para de verdade."

No corredor, Jonas pede outra coisa. "Deixa a Célia quieta. Com mais um prazo curto, a minha equipe não fecha a soma, e o relatório vai mostrar isso." E Davi continua querendo o extrato no topo, por um motivo que ninguém tinha contado a Marta: no banco, só processo crítico entra na verba de renovação, e o sistema dele tem catorze anos.

Pare e olhe os três. A mesma palavra **paga** Davi e **cobra** de Célia. Um infla, a outra esconde, e nenhum dos dois mentiu em um número. Célia respondeu ao pé da letra uma pergunta malfeita, e a pergunta era de Marta.

Marta vê três caminhos.

**Escrever 6h na folha, por conta própria.** O dado fica certo hoje. Célia aprende que conversa franca vira ata, e a próxima pessoa responderá ao pé da letra com mais cuidado ainda.

**Aceitar as 24 horas com uma nota de rodapé.** A relação fica inteira. Quem lê a tabela às 3h da manhã não lê rodapé. O documento segue para a administração com um prazo que duas pessoas sabem que está errado.

**Separar o prazo da conta.** A folha sai hoje com "6h, prazo herdado de pagamentos", assinada por Marta e lida antes por Célia. Ao lado, uma coluna nova: "coberto?". A resposta é **não**. E Marta leva à diretoria, junto da folha, o preço de cobrir: plantão pago e em rodízio, com uma pessoa dos pagamentos treinada no fechamento, e o exercício de Célia feito no mesmo dia do de pagamentos, em vez de mais dois. Sem isso, a coluna continua dizendo não, com data.

Marta escolhe o terceiro, e ele custa caro. A tabela chega à administração com um buraco à mostra, sob o nome da diretora que patrocina o trabalho dela. Jonas fica irritado, porque a soma da equipe dele também aparece. Célia ganha uma promessa, e não uma pessoa. Se em trinta dias a diretoria não responder, a coluna fica vermelha por escrito, e quem trouxe a notícia ruim foi Marta.

Há um limite que não é de relação. Se alguém pedisse para apagar a seta do documento que vai ao regulador, já não seria negociação de palavras. Seria informação falsa. O caminho passa a ser a área de conformidade, no mesmo dia.

::: exercicio Responda a Célia
Escreva o que você diria a ela na manhã seguinte, em até oito linhas, **antes** de publicar a folha. Ela precisa sair sabendo o que vai estar escrito, o que você está pedindo por ela e o que você não pode prometer.
:::

::: solucao Como corrigir, de 0 a 5
**Um ponto para cada item.** (1) Assume a pergunta malfeita como sua. (2) Diz o prazo que será publicado, com a seta, sem pedir licença para o fato. (3) Repete o medo dela com as palavras dela, sem contar à diretoria quem ameaçou sair. (4) Traz um pedido concreto em nome dela, com data. (5) Diz o que não controla.

**Uma resposta possível.** "Célia, a pergunta que fiz ontem estava errada, e a sua resposta estava certa para ela. O prazo que vai para a folha é 6h, porque os pagamentos esperam o fechamento. Você vai ler antes de todos, hoje às 11h. Na mesma página entra que isso não está coberto, e o que falta: rodízio pago, uma pessoa dos pagamentos treinada com vocês e um exercício só, junto com o deles. Não vou dizer que alguém pode sair. Vou dizer que três pessoas não sustentam plantão. A diretoria responde até dia 30. Não posso prometer que será sim. Posso prometer que, se for não, estará escrito quem decidiu."

**Perde ponto** quem começa por elogio e esconde o prazo no fim, quem promete a vaga, ou quem escreve "todos vamos ter de colaborar".
:::

**Um degrau acima.** Quem é principal nota que o defeito está na etiqueta. Uma palavra só carrega três coisas: o prazo, a verba e a carga de exercícios. Ela propõe separá-las, e cada uma passa a ter o seu critério: a verba segue a **distância** entre o prazo e o tempo medido, e não o título de crítico. Com isso, inflar deixa de render e esconder deixa de proteger. Quem é diretora lê a cena como resultado das próprias regras. Foi ela quem criou a verba "só para críticos" e, no ano seguinte, a auditoria "só para críticos", cada uma por um bom motivo. A pergunta que cabe a ela é curta: que preço cobramos de quem nos diz a verdade sobre um risco, e quem está pagando?

## Quando o método não serve
- **Risco à vida.** Se a parada pode ferir alguém, não desenhe uma curva em reais para achar a hora aceitável. O prazo vem da medicina, da engenharia ou da lei.
- **Organização muito pequena.** Seis pessoas em uma sala respondem às sete perguntas da entrevista em uma manhã. Fique com as setas e o pior dia, e dispense a tabela.
- **Negócio que muda toda semana.** A curva envelhece antes da reunião. Guarde as dependências e revise os prazos por gatilho.
- **Dano que não vem da parada.** Saldo errado, dado vazado e fraude acontecem com o sistema no ar. A versão mais nova do NIST pede para incluí-los [@quinn2025, p. 11], e o tempo parado é uma régua ruim para eles.
- **Decisão já tomada.** Se a verba do extrato já foi assinada, a análise vira cerimônia. Diga isso, e economize as entrevistas.

# agora
## Exercícios para o papel
::: exercicio 1. Leia o intervalo
Um processo perde 10 mil em 1 hora, 60 mil em 3 horas e 140 mil em 6. A tolerância é de 100 mil. Qual prazo você pode garantir hoje? Quantas perguntas pelo meio são precisas para deixar a incerteza em 45 minutos ou menos?
:::

::: solucao
Garantido: 3 horas, a última medida abaixo da linha. A curva cruza em algum ponto entre 3 e 6, um intervalo de 3 horas. Uma pergunta deixa 1 h 30 min; duas deixam 45 minutos. Pela fórmula, $\log_2(3 / 0{,}75) = 2$. Quem respondeu "por volta de 4 h 30 min" traçou uma reta entre os pontos e precisa dizer que é um palpite.
:::

::: exercicio 2. Cabe?
Uma equipe só. Processo A: dura 2 horas, prazo 3. B: dura 3, prazo 6. C: dura 2, prazo 6. D: dura 1, prazo 10. Existe uma fila sem atraso? Se não, qual é a menor mudança que resolve?
:::

::: solucao
Em ordem de prazo, as somas são 2, 5, 7 e 8. A terceira passa de 6, então **nenhuma** fila cumpre tudo. Falta uma hora. Resolve quem tirar uma hora da duração de A, de B ou de C, ou der a B ou a C um prazo de 7. Mexer em D não ajuda, porque ele já estava depois do aperto. Repare que B e C têm o mesmo prazo: um deles pode ceder, e a conversa é sobre qual.
:::

::: exercicio 3. O relógio de parede
O corte é às 17h, e recuperar leva 3 horas. Se a parada tem a mesma chance de começar em qualquer minuto entre 8h e 20h, em que fatia dos casos não dá tempo, mesmo com a equipe perfeita? O que muda se o lote passar a ser enviado às 11h?
:::

::: solucao
Dá tempo se a parada começa até as 14h. Entre 14h e 17h, não dá: são 3 das 12 horas, 25%. Depois das 17h, o lote do dia já saiu. Com envio às 11h, o trecho perigoso vai das 8h às 11h, porque o que começa ali só volta depois do envio. Só que agora existe tempo para reenviar até as 17h: uma parada às 10h59 termina às 13h59. A fatia sem saída cai a zero, com a mesma equipe. A suposição de chance igual em cada minuto é do exercício. Confira a sua no registro de incidentes.
:::

::: exercicio 4. A herança e o ciclo
Pagamentos têm prazo de 4 horas e meia hora de trabalho depois da senha. Salários têm 8 e 2 horas. Extrato tem 24 e 1 hora. Qual é o prazo do serviço de senhas? Para religá-lo, a equipe entra em um painel que pede senha. O que escrever no plano?
:::

::: solucao
Os limites são 3,5, 6 e 23 horas. O prazo é de 3 horas e meia. O painel fecha um ciclo, e com ciclo não há ordem de partida. O plano precisa de uma entrada que não passe pelo serviço: uma conta de emergência, guardada fora dele, com duas pessoas autorizadas, testada no exercício e com registro de uso. Quem só escreveu "religar as senhas primeiro" descreveu o desejo, e não o caminho.
:::

::: exercicio 5. Prazo e dano
Uma equipe. X dura 2 horas, tem prazo 9 e perde 30 mil por hora. Y dura 3, tem prazo 5 e perde 12 mil. Z dura 1, tem prazo 9 e perde 5 mil. Qual fila tem o menor dano entre as que não atrasam ninguém? Quanto custa respeitar o prazo de Y?
:::

::: solucao
Pela razão entre perda e duração, X tem 15, Z tem 5 e Y tem 4. A fila X, Z, Y soma $60 + 15 + 72 = 147$ mil, e Y volta na hora 6, fora do prazo. Entre as que cumprem tudo, a melhor é X, Y, Z: $60 + 60 + 30 = 150$ mil. A ordem do prazo puro, com Y na frente e X em seguida, soma $36 + 150 + 30 = 216$ mil. Respeitar o prazo de Y custa 3 mil. Seguir a regra do prazo sem pensar custaria 69 mil.
:::

::: exercicio 6. Uma frase que parece óbvia
Prove ou refute: "se dois processos têm o mesmo prazo, tanto faz a ordem entre eles".
:::

::: solucao
Para saber **se** todos cumprem o prazo, é verdade: a soma até o segundo é a mesma nas duas ordens, e o primeiro volta antes dela. Para o **dano**, é falso. No exercício 2, troque os rótulos: com perda de 10 mil por hora em B e 40 mil em C, e as durações 3 e 2 a partir da hora 2, a ordem B, C dá $50 + 280 = 330$ mil, e a ordem C, B dá $160 + 70 = 230$ mil. A frase mistura duas perguntas.
:::

## Caso de qualificação: o leite não espera a planilha
Este é um caso fictício, com todos os números inventados. Reserve noventa minutos. Há mais de uma boa resposta.

A cooperativa Serra Clara recolhe leite de 400 famílias produtoras. Um ataque parou os sistemas às 18h do dia 14. Há **uma** equipe, de três pessoas. Cinco processos esperam:

| Processo | Duração da recuperação | O que se sabe |
|---|---|---|
| Documento de transporte | 3 h | sem ele, nenhum caminhão sai |
| Rota da coleta | 5 h | precisa do documento; depois dela, o caminhão ainda leva 3 h para chegar |
| Análise na plataforma | 4 h | caminhões podem esperar na porta até 12 h depois da falha |
| Pagamento às famílias | 2 h | sai no dia 15, às 10h |
| Portal da família produtora | 1 h | mostra a hora da coleta; prazo declarado de 72 h |

O tanque de cada propriedade guarda o leite. Nas 280 propriedades pequenas, que entregam 20% do volume, ele aguenta mais 12 horas a partir da falha. Nas 120 grandes, mais 48 horas. O gerente de logística escreveu na folha: "Prazo da coleta: 40 horas, em média". A diretora comercial pede o portal em primeiro lugar, porque "o telefone não para". O último ensaio da rota, feito há dois anos, levou 6 horas.

**Tarefas.** (a) De onde veio o 40, e que número você usaria? (b) Monte a fila e diga se cabe. (c) Refaça com 6 horas de rota. (d) Proponha três saídas que não dependam de contratar ninguém hoje. (e) Escreva, em até dez linhas, o que a presidente deve ouvir às 19h, inclusive o que você não sabe.

::: solucao Uma solução comentada
**(a)** É a média ponderada pelo volume: $0{,}2 \times 12 + 0{,}8 \times 48 = 40{,}8$. Pela contagem de famílias seria $0{,}7 \times 12 + 0{,}3 \times 48 = 22{,}8$. Nenhuma das duas serve de prazo. Com 40 horas, 280 famílias jogam o leite fora. O prazo é o de quem estoura primeiro: 12 horas, menos 3 de estrada, dá **9 horas** para a rota. O documento herda o prazo da rota: se ela leva 5, ele precisa estar pronto na hora 4.

**(b)** O pagamento é de parede: das 18h às 10h são 16 horas. Fila: documento (3), rota (8), análise (12), pagamento (14), portal (15). Os prazos são 4, 9, 12, 16 e 72. Cabe, com folga **zero** na análise.

**(c)** Com 6 horas, a rota volta na hora 9, no limite, e o documento precisa sair na hora 3, também no limite. A análise volta na hora 13 e estoura. Pelo teste das somas, $3 + 6 + 4 = 13 > 12$: nenhuma fila resolve. O ensaio é o número que vale, e já é velho.

**(d)** Coletar primeiro das pequenas, com a rota do mês passado impressa, o que tira a rota do caminho crítico. Combinar com as grandes a coleta no dia seguinte, já que aguentam 48 horas. Emprestar análise de outra cooperativa ou guardar amostra e segregar a carga, se a regra sanitária permitir, o que precisa da responsável técnica. Fazer o pagamento do dia 15 repetindo o valor do mês anterior, com acerto depois, se o contrato permitir.

**(e)** Uma resposta possível: "Paramos às 18h. O que estraga primeiro é o leite de 280 famílias pequenas, às 6h. Em papel, a fila cabe sem nenhuma folga. O último ensaio diz que não cabe, por uma hora. Peço duas decisões até as 19h30: sair com a rota impressa e avisar as 120 grandes de que a coleta muda para amanhã. O telefone toca porque ninguém sabe a hora da coleta. Vamos avisar por mensagem às 20h, e o portal fica por último. Não sabemos ainda se os dados estão íntegros nem se o pagamento das 10h sai. Volto às 21h."
:::

::: solucao Critérios de correção, de 0 a 10
**2 pontos**: recusa a média e chega a 9 horas para a rota. **2**: herda o prazo do documento. **2**: aplica o teste das somas e conclui que com 6 horas nenhuma fila serve. **2**: as saídas mexem no prazo ou no trabalho, e não só na ordem; cada uma diz quem precisa autorizar. **1**: trata o pedido da diretora comercial com respeito e separa a dor do telefone da prioridade do portal. **1**: diz o que não sabe.

**Desconte** de quem manda descartar o leite das famílias pequenas "porque são 20% do volume" sem dizer em voz alta que está fazendo essa escolha. Ela pode até ser defendida. Escondida em uma média, não.
:::

## Para a segunda-feira: uma manhã, um processo
Escolha **um** processo, de preferência um que ninguém considera crítico. Uma pessoa pergunta, outra escreve.

1. Escreva a tolerância em palavras, com três efeitos: dinheiro, pessoas, lei. Se ninguém tiver autoridade para dizer o número, anote quem teria.
2. Pergunte pelo último dia em que parou.
3. Ache o pior dia e a pior hora. Decida se o prazo é de cronômetro ou de parede.
4. Faça três perguntas pelo meio.
5. Desenhe as setas até chegar a algo que não depende de nada. Achou um ciclo? Pare e escreva a entrada de emergência.
6. Some as durações em ordem de prazo e veja onde deixa de caber.
7. Marque cada número: **medido**, **contado por alguém** ou **palpite**.
8. Leia a folha para quem respondeu, antes de mostrar a qualquer outra pessoa.

## Uma pesquisa que cabe em um semestre
**Pergunta.** Donos de processo acertam mais o prazo tolerável quando respondem por comparação, pelo meio, do que quando preenchem a perda em cada hora?

**Método.** Em uma organização com registro de incidentes, escolha vinte processos que já pararam. Sorteie metade para cada tipo de entrevista. Compare o prazo declarado com a hora em que apareceram os primeiros efeitos registrados: reembolso, multa, reclamação formal, trabalho manual.

**Medida.** A distância entre o prazo declarado e o primeiro efeito, e a largura do intervalo que a pessoa deu.

**Ameaças à validade.** Vinte processos são poucos, e o resultado será uma indicação. A pessoa pode se lembrar do incidente: pergunte se lembra e analise em separado. O registro só guarda efeitos que alguém registrou, e volta o problema dos bairros que não ligam. Quem entrevista sabe qual método está usando: use um roteiro lido.

**O que mudaria a prática.** Se as duas formas errarem igual, fique com a mais curta. Se as duas errarem muito, a corrente que quer abandonar os números ganha um argumento medido.

# lembrar
## O que está firme e o que é aposta
**Demonstrado aqui, com premissas à vista.** O prazo garantido é a última medida abaixo da linha. A regra do último lugar dá o menor dano máximo para uma equipe só. As somas em ordem de prazo dizem se cabe. Prazo de parede não vira número de horas. Sem ciclo há ordem de partida. São teoremas sobre um modelo: durações conhecidas, uma equipe, dano que não diminui. O mundo descumpre as três.

**Medido, com limites.** Quem avisa mais não é quem sofre mais, em duas cidades dos Estados Unidos. O custo de uma interrupção de energia começa com um salto e muda com a hora e a estação. Intervalos declarados por pessoas são estreitos demais. Organizações sobreviventes do Katrina não se saíram melhor por terem plano.

**Observado em casos.** A lista de cargas críticas do Texas, o painel de avisos da AWS e a lista sem justificativa do grupo sul-africano mostram **como** falha. Não dizem com que frequência.

**Leitura desta aula.** Que a análise de impacto mede uma fonte de poder, que a etiqueta única produz exagero e silêncio ao mesmo tempo, e que a coluna "coberto?" melhora a conversa. São propostas para testar na sua casa.

**Até onde lemos.** Das 25 obras desta aula, 9 foram lidas só no resumo: Lawler; Corey e Deitch; Hickson e colegas; Hinings e colegas; Pfeffer e Salancik; Jensen; Soll e Klayman; Esmalian e colegas; e o artigo de Lindstedt, de 2020. A regra de Lawler foi conferida em uma revisão aberta de 1979. As normas técnicas da ISO sobre continuidade e análise de impacto são pagas, não foram lidas, e por isso a aula não diz o que elas pedem.

## O que está em disputa
**Número ou conversa?** Uma corrente quer prazos escritos e auditáveis. Outra quer abandoná-los e treinar gente [@lindstedt2015]. Reguladores precisam do número para comparar. O regulador britânico ficou no meio: exige a métrica de tempo, e reclama que as firmas trazem a tolerância com pouca explicação de **quando** o dano deixa de ser aceitável [@fca2024]. Ele está pedindo a entrevista por trás do número.

**Processo da casa ou serviço para fora?** A norma brasileira fala em processos críticos. A britânica fala em serviços importantes para alguém de fora. A primeira enxerga o fechamento de Célia. A segunda enxerga quem recebe o salário. Quem tem as duas listas e nenhuma ponte entre elas deveria começar pela ponte.

**Somar ou separar os efeitos?** Somar permite trocar um dano por outro, o que a gestão precisa fazer. Separar impede que dinheiro compre pessoas. Esta aula separa para fixar o prazo e só depois compara para gastar. Há quem ache isso rígido demais.

## Perguntas abertas, e como começar por cada uma
Não encontramos, nesta busca, estudos que respondam a estas três. Isso não prova que não existam.

| Pergunta | Método possível | Dado | O que pode enganar |
|---|---|---|---|
| Prazos declarados preveem o dano observado? | comparar folhas com incidentes, em várias organizações | registro de incidentes e ressarcimentos | só se registra o que alguém reclamou |
| Separar etiqueta, verba e exercícios reduz o exagero e o silêncio? | mudança em etapas, área por área | níveis declarados antes e depois | as áreas conversam entre si |
| Uma coluna sobre quem estoura primeiro muda alguma decisão? | sortear folhas com e sem a coluna, para a mesma diretoria | decisões e justificativas | a diretoria aprende o que se espera dela |

## O que faria esta aula mudar de conselho
Se comparações sérias mostrassem que organizações sem análise de impacto se recuperam tão bem quanto as que a fazem, com o mesmo gasto em treino, a folha deveria encolher até as setas e o pior dia. Se mostrassem que a coluna "coberto?" leva as áreas a esconder mais, ela deveria sair. E, se a norma fixar prazos para os bancos, parte da escolha descrita aqui deixa de ser da casa.

## Oito perguntas para levar
1. Este prazo é de cronômetro ou de parede?
2. Em que dia e hora a curva foi desenhada?
3. Qual é a última medida abaixo da linha, e qual a primeira acima?
4. De que isto precisa para voltar, e isso, de quê?
5. Somando na ordem do prazo, onde deixa de caber?
6. Quem estoura antes da média?
7. Neste papel, o que foi medido e o que é palpite?
8. O que acontece com quem diz que o seu processo é crítico, e com quem diz que não é?
