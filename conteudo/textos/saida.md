# ideia
## Um plano de saída é uma afirmação que pode ser falsa
A primeira passada mostrou uma parede com cinco papéis e uma data que quase todos leram errado. Olhe agora para o que aqueles papéis dizem, juntos: "se for preciso, conseguimos ficar sem este fornecedor em 48 semanas, sem interromper a análise de fraude". É uma frase sobre o mundo. Ela pode ser verdadeira ou falsa, e ninguém descobre qual das duas olhando para o papel.

::: definicao Plano de saída, nesta aula
Um documento que afirma quatro coisas: **para onde** o serviço vai, **em quanto tempo**, **com que gente e dinheiro**, e **qual acontecimento** faz começar. O plano está testado quando pelo menos uma das quatro foi confrontada com um resultado que poderia tê-la desmentido.
:::

A definição é da aula. A última frase é a que faz diferença. Uma reunião em que todos leem o plano e concordam não poderia desmentir nada, a não ser por acaso. Exportar uma amostra e tentar usá-la em outro lugar pode. O teste vale pelo risco que o plano corre nele.

Os reguladores de banco chegaram a uma ideia parecida por outro caminho. O regulamento europeu de resiliência digital, conhecido como DORA, exige que as instituições financeiras tenham estratégias de saída para serviços de tecnologia que sustentam funções críticas, e que os planos sejam completos, documentados, revistos de tempos em tempos e **suficientemente testados** [@dora2022, art. 28, § 8º]. O Banco Central Europeu, ao explicar o que considera boa prática, pede que o plano seja verificado por alguém que não o escreveu [@ecb2025, p. 15]. Quem escreve o plano tem motivo para acreditar nele.

## Três palavras parecidas que pedem trabalhos diferentes
Boa parte dos planos ruins nasce de uma troca de palavras. Alguém pede um plano de saída e recebe um plano de continuidade, ou uma cláusula.

| Documento | Pergunta que responde | Prazo típico | Na Girassol |
|---|---|---|---|
| Plano de continuidade | Como seguimos **durante** uma falha? | Horas ou dias | Se o serviço cair hoje, três pessoas analisam as maiores compras à mão |
| Cláusula de saída | O que o outro lado **deve** fazer no fim? | Vale durante o contrato | Devolver os dados e apagá-los depois |
| Plano de saída | Como **deixamos** de depender? | Meses ou anos | As cinco tarefas da parede |

O Banco Central Europeu separa os dois planos pelo horizonte: as medidas de continuidade cuidam do curto prazo, e os planos de saída, do longo [@ecb2025, p. 14]. A cláusula é assunto de [aula:clausulas], e a medida de quanto você está preso é assunto de [aula:lockin]. Esta aula cuida do que vem depois: transformar o direito de sair em uma saída que acontece.

Um exemplo mostra por que os três são necessários. Imagine um contrato com a melhor cláusula possível, que obriga o fornecedor a entregar tudo em 30 dias. No trigésimo primeiro dia a Girassol recebe um arquivo com todos os dados. As 140 regras de fraude continuam escritas em uma linguagem que só o serviço antigo entende. O direito foi cumprido por inteiro, e a cooperativa ainda não analisa uma única compra.

## Há duas saídas, e o plano costuma descrever só a confortável
A autoridade prudencial do Reino Unido, que supervisiona bancos e seguradoras, pede que o plano trate separadamente de duas situações [@pra2026, p. 35].

A **saída planejada** acontece por preço, desempenho ou estratégia. Você escolhe a data. O fornecedor continua funcionando, atende o telefone e, com sorte, colabora. É a que está na parede da Girassol.

A **saída sob estresse** acontece porque o outro lado falhou: faliu, foi vendido, foi impedido de operar. Outra pessoa escolhe a data. O fornecedor pode não ter mais equipe. A mesma autoridade diz que essa é a parte que mais interessa a ela, e a descreve como último recurso, para quando as medidas de continuidade não dão conta [@pra2026, p. 36-37].

A diferença entre as duas cabe em uma desigualdade. Chame de $T_s$ o tempo de que você precisa para sair e de $T_c$ o tempo em que o serviço ainda estará disponível.

$$ T_s \le T_c $$

Na saída planejada, você controla $T_c$: comece mais cedo e ele cresce. Na saída sob estresse, $T_c$ vem de fora. Sobra mexer em $T_s$, e isso só dá para fazer antes.

```svg alt="Dois pares de barras. Na saída planejada, 48 semanas de trabalho cabem em um contrato que ainda dura 60. Na saída sob estresse, as mesmas 48 semanas encontram só 6 semanas de serviço" legenda="Compare as barras de cada par. O trabalho é o mesmo nas duas situações. Muda o tempo em que o serviço antigo continua de pé. Números inventados."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="20" y="30" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">saída planejada</text><rect x="20.0" y="42" width="336.0" height="30" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="30" y="62" font-size="15" fill="#e6edf3" text-anchor="start">o serviço dura 60 semanas</text><rect x="20.0" y="78" width="268.8" height="30" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="30" y="98" font-size="15" fill="#e6edf3" text-anchor="start">o trabalho pede 48</text><text x="376" y="98" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">cabe</text><text x="20" y="146" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">saída sob estresse</text><rect x="20.0" y="158" width="33.6" height="30" rx="5" fill="#3a1c1f" stroke="#fb8b8b" stroke-width="2"/><text x="63.599999999999994" y="178" font-size="15" fill="#e6edf3" text-anchor="start">o serviço dura 6</text><rect x="20.0" y="194" width="268.8" height="30" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="30" y="214" font-size="15" fill="#e6edf3" text-anchor="start">o trabalho pede 48</text><text x="376" y="214" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">não cabe</text></svg>
```

A consequência incomoda. Um plano de 48 semanas é uma boa resposta para a primeira situação e resposta nenhuma para a segunda. Para a segunda, a Girassol precisa de um **modo mínimo**: o pedaço do serviço que ela consegue manter com o que já tem em casa, mesmo pior, enquanto as 48 semanas correm. Volto a ele quando falarmos de uma empresa de nuvem que fechou.

## A ideia de sair é mais antiga que a tecnologia
Em 1970, o economista Albert Hirschman perguntou o que as pessoas fazem quando uma organização piora. Podem **sair**, isto é, trocar de loja, de emprego, de partido. Ou podem usar a **voz**: reclamar e tentar consertar por dentro. A **lealdade** ajuda a explicar por que alguém fica e fala em vez de ir embora. O quadro virou referência em várias áreas, e o livro original não foi lido para esta aula. Keith Dowding e colegas revisaram trinta anos dessa literatura e concluíram que o esquema é mais complicado do que parece: há tipos diferentes de saída, de voz e de lealdade, e é preciso separá-los para testar qualquer hipótese [@dowding2000].

Para quem compra tecnologia, a parte útil é a ligação entre as duas primeiras. Reclamar com um fornecedor sem poder sair é pedir um favor. A leitura é desta aula: **o plano de saída serve à voz**. A maior parte dos planos testados nunca será executada, e isso não faz deles desperdício. Eles mudam o tom da conversa de renovação.

O caso do fisco britânico, contado mais adiante, mostra o caminho inverso. Um órgão enorme vendeu, em troca de descontos, o próprio direito de tirar serviços do contrato. Anos depois teve de comprá-lo de volta.

## O que a pesquisa sabe sobre quem sai
"Trazer de volta" um serviço terceirizado tem nome na literatura: *backsourcing*. Jefferson Molléri, Casper Lassenius e Magne Jørgensen reviram o assunto de forma sistemática e encontraram pouco. Foram 17 artigos, com 26 casos, dos quais só seis tratavam de desenvolvimento de software [@molleri2021, p. 1]. Em um campo que discute terceirização há décadas, a volta quase não foi estudada.

Eles organizaram o trabalho em cinco frentes: conduzir a mudança, cuidar da relação com o fornecedor, formar competência, montar a organização e transferir a responsabilidade [@lassenius2025, p. 4-5]. Repare no que essa lista tem de estranho para quem pensou em cinco tarefas técnicas. Três das cinco frentes tratam de gente. Na parede da Girassol, não há um papel que diga "contratar" ou "ensinar".

A decisão de sair também foi examinada. Natalia Veltri estudou, em sua tese de doutorado, seis contratos de três empresas e concluiu que a perda de controle e a mudança no papel da tecnologia pesaram na decisão de voltar mesmo quando custo e qualidade apontavam para o outro lado; o poder e as crenças de quem dirige também contaram [@veltri2005]. Dwayne Whitten, Subrata Chakrabarty e Robin Wakefield, por questionário, encontraram que as empresas com custo de troca alto preferiam ficar e tinham a volta para dentro de casa como última escolha. A preferência por mudar para outro fornecedor dependia do tipo de custo [@whitten2010].

Os dois resultados parecem brigar e se completam. O custo de sair segura as pessoas no lugar. Quando elas saem, porém, a razão principal costuma ser outra que não o preço. Um plano de saída que só tem uma conta de custo prevê mal o dia em que alguém vai usá-lo.

::: limite O que esses estudos deixam de fora
Veltri olhou três empresas de perto, o que mostra mecanismos e não mede frequência. O estudo de Whitten e colegas veio de um questionário, que registra o que as pessoas dizem preferir. Os dois foram consultados aqui pelo resumo. Antes de usá-los para sustentar uma decisão, veja no original como mediram e quem respondeu.
:::

## O que sai pela porta, em oito linhas
"Exportar os dados" parece uma tarefa. São pelo menos oito coisas, e cada uma tem um jeito próprio de ficar para trás. A lista é da aula, montada a partir dos casos que você vai ler.

| O que precisa sair | Sinal de que ficou para trás |
|---|---|
| Os registros | A contagem não bate |
| O significado | A regra 007 virou 7 |
| As regras e configurações | Ninguém sabe por que esta compra é bloqueada |
| O histórico | Não dá para refazer uma decisão do ano passado |
| As chaves e senhas de cifra | O arquivo chegou e ninguém abre |
| Os nomes e endereços | Todos os sistemas vizinhos ainda chamam o antigo |
| O saber das pessoas | A pessoa que ajustava as regras não atende mais |
| As obrigações | O fornecedor ainda guarda cópia do que deveria apagar |

A quinta linha merece um aviso. Se as chaves de cifra moram dentro do serviço do fornecedor, exportar os dados cifrados é exportar um cofre sem a combinação. Pergunte onde a chave fica **antes** de precisar dela.

A sexta costuma ser a mais demorada, e é a que menos aparece em proposta comercial. O serviço de fraude tem um endereço, e onze sistemas da cooperativa talvez saibam esse endereço de cor. Uma camada própria no meio, com um nome que pertence à Girassol, transforma onze mudanças em uma. Ela tem preço, discutido em [aula:lockin].

# imagine
## O que a mudança de casa mostra, e as três coisas que ela esconde
**Onde acerta.** A data que está no papel é a da entrega da chave. O trabalho começa muito antes, e quem manda no calendário é a tinta que precisa secar, e não a caixa que precisa fechar.

**O que esconde primeiro: o dono do apartamento pode sumir.** Na história da família, o prédio continua de pé até o dia 30. Em um contrato de tecnologia, o prédio pode ser interditado na quinta-feira.

**O que esconde depois: a casa nova pode não estar pronta, e a data continua valendo.** A família dorme na casa da tia por uma semana. Um milhão e setecentos mil aposentados e servidores não têm essa tia. O caso está na parte "Quebre de propósito".

**O que esconde por último: a mobília muda de forma.** Um sofá carregado de uma sala para outra continua sendo um sofá. Uma regra de fraude levada de um sistema para outro precisa ser escrita de novo, e pode virar uma regra parecida. A família confere a mudança contando caixas. A Girassol precisa abrir as caixas.

# preveja
## Quem planeja em paralelo costuma ser otimista, mesmo sem querer
A resposta da previsão era 48, porque a exportação cabe no tempo da reconstrução. A conta está certa **se cada tarefa durar o que está escrito**. Se as durações podem variar, o número 48 é bom demais, e dá para provar.

O método que a parede usa tem nome e data. James Kelley publicou em 1961 a base matemática do método do caminho crítico, um modelo que junta sequência, duração e custo de cada parte de um projeto [@kelley1961]. Ele trabalha com uma duração por tarefa. Três anos depois, Kenneth MacCrimmon e Charles Ryavec examinaram as hipóteses de um método irmão, o PERT, que admite durações incertas, e se perguntaram de que tamanho e em que direção eram os erros dessas contas [@maccrimmon1964].

A direção do erro, em um ponto de encontro, sai de uma demonstração curta.

::: teorema Onde duas tarefas se encontram, a média engana para baixo
Sejam $X$ e $Y$ as durações, incertas, de duas tarefas que começam juntas, e suponha que a seguinte espere as duas. Então a espera média é pelo menos a maior das médias:
$$ E[\max(X,Y)] \ge \max(E[X], E[Y]) $$
:::

::: demonstracao
Em qualquer situação possível, $\max(X,Y) \ge X$. Tirando a média dos dois lados, $E[\max(X,Y)] \ge E[X]$. O mesmo vale para $Y$. Como a média do máximo é maior ou igual às duas médias, ela é maior ou igual à maior delas. A igualdade só acontece quando a mesma tarefa é sempre a mais demorada.
:::

Em palavras: um atraso em qualquer uma das duas atrasa o encontro, e um adiantamento em uma só não adianta nada. Há mais jeitos de perder do que de ganhar.

O efeito cresce com o número de tarefas lado a lado. Se cada uma tem 80% de chance de terminar no prazo e elas não se influenciam, a chance de todas terminarem é 80% com uma, 64% com duas, 51% com três e 33% com cinco. Uma equipe que põe cinco frentes em paralelo, cada uma "bem provável", montou um plano que falha duas vezes em cada três.

## Três previsões que costumam sair erradas
**"O aviso é de 13 semanas, então temos tempo."** É o erro da primeira passada. A data jurídica mede a carta. Existe uma variação dele: o contrato que se renova sozinho se ninguém avisar. Nesse caso, a data que importa vem ainda antes, e perdê-la compra um ano inteiro sem que ninguém tenha decidido nada.

**"O fornecedor vai ajudar, está no contrato."** O contrato consegue obrigar a entrega de um arquivo. Consegue menos com a boa vontade. Em um dos casos da revisão de Molléri e colegas, a relação já estava rompida e o contrato não tinha condições de saída. A empresa passou dois meses negociando só o acordo de devolução, antes de começar a trabalhar [@molleri2021, p. 12].

**"O difícil é levar os dados."** Isomi Miake-Lye e colegas revisaram o que se sabe sobre trocas de sistema em um setor inteiro, o da saúde. Juntaram 40 publicações sobre hospitais e clínicas que trocaram um prontuário eletrônico por outro. Oito tratavam de migração de dados. Um dos trabalhos incluídos notou que não havia dois lugares usando o mesmo método para migrar [@miakelye2023]. O resto da revisão fala de outra coisa: pessoas mais lentas, alertas demais, consultas que não voltaram ao número de antes.

## O dia da virada quase nunca é o dia em que melhora
A mesma revisão ajuda a corrigir a previsão mais cara de todas, a de que o trabalho acaba quando o novo liga. Os quatro estudos que mediram tempo de atendimento encontraram queda de produtividade logo depois da troca. Em um estudo com quatro hospitais e 39 clínicas, comparados com unidades do mesmo grupo que ainda não tinham trocado, a espera na emergência subiu e levou cerca de um ano para voltar ao que era. Consultas de pacientes novos e pedidos de exame caíram e **não tinham voltado** quando o estudo acabou [@miakelye2023].

Há também boa notícia, e ela pertence à mesma página. Um estudo com 17 hospitais que trocaram de prontuário não encontrou ligação entre a troca e a mortalidade em 30 dias, nem com as reinternações [@miakelye2023]. Trocar foi penoso e, naquele conjunto, não apareceu como perigoso.

Leve disso uma linha para a parede. Depois de "virar para o sistema novo", falta um papel: "voltar ao ritmo de antes". Ele não tem duração conhecida. Nos estudos com medida ao longo do tempo, ficou entre três meses e mais de um ano.

::: limite Hospital não é cooperativa de crédito
A maior parte das publicações descreve um lugar só, em geral grande e com equipe de pesquisa, saindo de um sistema próprio para um comercial [@miakelye2023]. O prazo de recuperação da Girassol pode ser bem diferente. O que se transporta é a forma da curva, uma queda seguida de subida lenta, e a pergunta que ela obriga a fazer.
:::

# rodar
## A parede da Girassol, com as incertezas à vista
Hélio volta à parede com uma caneta vermelha. Ao lado de cada tarefa, a equipe escreve um segundo número: quanto levaria se desse trabalho. E uma chance para cada um. Os números são inventados, e o jeito de juntá-los não é.

O programa abaixo percorre todas as combinações possíveis e soma as chances. Não há sorteio.

```python rodar
from itertools import product

# semanas possíveis de cada tarefa e a chance de cada uma
casos = {
    "mapear": [(4, 0.6), (6, 0.4)],
    "exportar": [(6, 0.6), (10, 0.4)],
    "regras": [(16, 0.6), (22, 0.4)],
    "juntos": [(26, 1.0)],
    "virar": [(2, 0.8), (4, 0.2)],
}


def prazos():
    chance = {}
    for m, e, r, j, v in product(*casos.values()):
        fim = m[0] + max(e[0], r[0]) + j[0] + v[0]
        p = m[1] * e[1] * r[1] * j[1] * v[1]
        chance[fim] = chance.get(fim, 0) + p
    return sorted(chance.items())


ate_aqui = 0
media = 0
for semanas, p in prazos():
    ate_aqui += p
    media += semanas * p
    print(f"{semanas} semanas: até aqui {ate_aqui:.0%}")
print(f"média: {media:.1f} semanas")
```

Compare a primeira linha com a resposta da primeira passada. O número 48 continua lá, e tem 29% de chance. A média é de quase 52 semanas. Para ter mais de nove chances em dez, a equipe precisa de 56.

```svg alt="Escada que sobe da esquerda para a direita: 29% de chance de terminar em 48 semanas, 55% em 50, 60% em 52, 79% em 54, 97% em 56 e 100% em 58" legenda="Leia a altura de cada degrau como a chance de já ter terminado naquela semana. O plano da parede está no primeiro degrau. O amarelo marca o prazo que a equipe decidiu prometer."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M36 206H392" stroke="#a9b7c6" stroke-width="2"/><rect x="46.0" y="159.6" width="50.0" height="46.400000000000006" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="71" y="152.6" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">29%</text><text x="71" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">48</text><rect x="103.0" y="118.0" width="50.0" height="88.0" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="128" y="111.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">55%</text><text x="128" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">50</text><rect x="160.0" y="110.0" width="50.0" height="96.0" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="185" y="103.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">60%</text><text x="185" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">52</text><rect x="217.0" y="79.6" width="50.0" height="126.4" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="242" y="72.6" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">79%</text><text x="242" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">54</text><rect x="274.0" y="50.79999999999998" width="50.0" height="155.20000000000002" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="299" y="43.79999999999998" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">97%</text><text x="299" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">56</text><rect x="331.0" y="46.0" width="50.0" height="160.0" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="356" y="39.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">100%</text><text x="356" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">58</text><text x="214" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">semanas desde o começo</text></svg>
```

Que número levar à diretoria? Os três são honestos, e respondem a perguntas diferentes. "Qual é o prazo se tudo correr como escrito?" é 48. "Quanto em média?" é 52. "A partir de quando prometo sem medo?" é 56. O erro é dizer o primeiro e deixar que ouçam o terceiro.

::: experimento Mude um número e olhe a fila
Troque a chance de "regras" para `[(16, 0.9), (22, 0.1)]`, como se a equipe já tivesse reconstruído uma parte e aprendido o ritmo. Rode de novo. Depois desfaça e faça o mesmo com "exportar". Só uma das duas mudanças mexe no resultado. É a tarefa sem folga, e é nela que um teste compra mais.
:::

A hipótese escondida do programa é que os atrasos não se influenciam. Na vida, costumam andar juntos: a pessoa que falta para mapear é a mesma que falta para as regras. Quando isso acontece, as pontas ficam mais prováveis, tanto a boa quanto a ruim, e 56 deixa de ser tão seguro.

## Um ponto só não faz uma reta
No exercício da primeira passada, 5% dos dados saíram em 3 dias, e a conta levou a 60 dias para o total. A conta supõe que tudo cresce na mesma proporção. Às vezes o tempo tem duas partes: uma **fixa**, para pedir acesso, configurar e abrir a primeira conexão, e uma que **cresce** com o volume.

$$ T(v) = a + b \, v $$

Com um teste só, há infinitas retas possíveis. Com dois, sobra uma. Suponha que a equipe repita com 10% dos dados e leve 4 dias. O segundo pedaço de 5% custou um dia, e não três. Então $b = 0{,}2$ dia por ponto percentual, $a = 2$ dias, e o total dá $2 + 0{,}2 \times 100 = 22$ dias.

```svg alt="Gráfico com dois testes, em 5% e 10% dos dados. A reta que sai do zero e passa pelo primeiro chega a 60 dias. A reta que passa pelos dois chega a 22 dias" legenda="Os dois pontos são testes. A linha tracejada usa só o primeiro e supõe que não há preparo. A cheia usa os dois. A diferença, no fim, é de 38 dias."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M50 24V210H372" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M50 210.0L350 42" stroke="#f472b6" stroke-width="3" stroke-dasharray="7 6" fill="none"/><path d="M50 204.4L350 148.4" stroke="#34d399" stroke-width="3.5" fill="none"/><circle cx="65" cy="201.6" r="6" fill="#facc15"/><circle cx="80" cy="198.8" r="6" fill="#facc15"/><text x="340" y="36.0" font-size="16" fill="#f472b6" text-anchor="end" font-weight="700">60 dias</text><text x="366" y="136.4" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">22 dias</text><text x="150" y="60" font-size="15" fill="#f472b6" text-anchor="middle">só o primeiro teste</text><text x="250" y="192" font-size="15" fill="#34d399" text-anchor="middle">com os dois testes</text><text x="50" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="350" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="200" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">dados exportados</text></svg>
```

O erro também acontece para o outro lado. Muitos serviços limitam a velocidade de quem baixa muito, e então o segundo pedaço demora **mais** que o primeiro. Se 10% levassem 8 dias, a reta passaria a dar 98 dias, e nem reta seria mais. O ponto que interessa é este: um teste parcial precisa de dois tamanhos. O custo do segundo é pequeno, porque o preparo já foi pago.

## Zero erros na amostra não quer dizer zero erros
A conferência da primeira passada comparou duas regras. Quantas é preciso comparar? A resposta vem da medicina, que tem o mesmo problema: um tratamento foi usado em $n$ pessoas e ninguém passou mal. O que isso prova?

Ernst Eypasch e colegas, cirurgiões em Colônia, lembraram em 1995 uma conta que cabe em um guardanapo: se nenhum evento ruim apareceu em $n$ casos, com $n$ maior que 30, o limite superior do intervalo de confiança de 95% para a taxa é cerca de $3/n$ [@eypasch1995].

::: demonstracao De onde vem o três
Se a taxa real de erro fosse $p$, a chance de não ver nenhum erro em $n$ registros sorteados seria $(1-p)^n$. Procure o maior $p$ para o qual não ver nada ainda seria razoavelmente possível, digamos 5%:
$$ (1-p)^n = 0{,}05 \;\Rightarrow\; n \ln(1-p) = \ln 0{,}05 \approx -3 $$
Para $p$ pequeno, $\ln(1-p) \approx -p$. Logo $p \approx 3/n$.
:::

| Registros conferidos, todos certos | O que você pode afirmar | Em 2 milhões de registros |
|---|---|---|
| 100 | Erro de até 3% | Até 60 mil errados |
| 300 | Erro de até 1% | Até 20 mil errados |
| 3.000 | Erro de até 0,1% | Até 2 mil errados |

A tabela serve para os dois lados. Protege de quem confere vinte linhas e declara vitória. E mostra que ninguém precisa conferir dois milhões à mão.

Duas condições sustentam a conta. A amostra precisa ser **sorteada**: as primeiras 300 linhas do arquivo costumam ser as mais antigas e as mais parecidas. E os erros de migração vêm em blocos. Se todas as regras criadas antes de 2019 perderam os zeros, o sorteio geral pode não pegar nenhuma quando elas forem raras. A saída é sortear **dentro de cada grupo**: por ano, por tipo, por quem criou, e incluir de propósito os casos esquisitos, como o nome com acento, o valor negativo, o campo vazio e a data de 29 de fevereiro.

## Conferir em quatro alturas
Sorteio não substitui as contas que podem ser feitas sobre tudo. Uma conferência completa sobe quatro degraus, e cada um pega um defeito que o anterior deixa passar.

1. **Contar.** Mesmo número de registros, por tabela e por ano. Pega arquivo cortado. Foi o que a equipe fez na primeira vez.
2. **Somar.** O total em dinheiro, a menor e a maior data, a quantidade de vazios em cada campo. Pega coluna trocada e valor arredondado.
3. **Comparar.** Registro a registro, por amostra em cada grupo, ou por inteiro se a máquina der conta. Pega 007 que virou 7.
4. **Usar.** Passar as compras de um mês antigo pelo sistema novo e ver se as decisões batem com as de então. Pega o que está certo no arquivo e errado na regra.

O quarto degrau é o único que testa o **significado**. Também é o único que o fornecedor antigo não consegue fazer por você. Se a cooperativa parar no terceiro, terá provado que possui os dados. Ainda não terá provado que possui a análise de fraude.

A norma brasileira para instituições financeiras põe essa conferência em uma posição interessante. O contrato de serviço relevante precisa prever que a empresa substituída só exclua os dados **depois** da transferência e da confirmação de que o que foi recebido está íntegro e disponível [@cmn4893, art. 17, IV, b]. A ordem importa: sem a sua confirmação, ninguém apaga. Quem confirma depressa demais, só contando linhas, abre mão da única cópia boa.

## Quatro degraus de teste, do mais barato ao mais verdadeiro
Testar uma saída por inteiro seria sair. O instituto de padrões dos Estados Unidos, o NIST, separa três coisas que a conversa mistura. No **exercício de mesa**, as pessoas se reúnem e discutem o que fariam. No **exercício funcional**, elas executam o próprio papel em um ambiente simulado. No **teste**, um sistema ou componente é medido com números, o mais perto possível da operação real [@nist80084, p. ES-1, ES-2]. O texto trata de planos de contingência; a escada para saída é adaptação desta aula.

```svg alt="Escada de quatro degraus: conversar sobre o plano, percorrer cada tarefa com quem vai fazê-la, mover uma amostra e viver um dia sem o fornecedor" legenda="Suba da esquerda para a direita. Cada degrau custa mais e pode desmentir mais coisas do plano. Embaixo, o que cada um revela."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="12.0" y="152" width="90.0" height="44" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="57" y="179" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">Conversar</text><text x="57" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">papel</text><text x="57" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">sem dono</text><rect x="107.0" y="116" width="90.0" height="80" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="152" y="143" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">Percorrer</text><text x="152" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">senha que</text><text x="152" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">ninguém tem</text><rect x="202.0" y="80" width="90.0" height="116" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="247" y="107" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Mover</text><text x="247" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">prazo e</text><text x="247" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">formato</text><rect x="297.0" y="44" width="90.0" height="152" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="342" y="71" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Viver sem</text><text x="342" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">o que se</text><text x="342" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">esqueceu</text><text x="12" y="34" font-size="15" fill="#a9b7c6" text-anchor="start">custa mais, prova mais</text></svg>
```

- **Conversar.** Duas horas, uma história e perguntas. "O fornecedor avisou que fecha em seis semanas. Quem liga para quem?" Revela papel sem dono e telefone errado.
- **Percorrer.** Quem vai fazer cada tarefa explica como, com a tela aberta. O Banco Central Europeu recomenda esse passeio para verificar se as pessoas disponíveis conseguem fazer o que o plano diz [@ecb2025, p. 15]. Revela a senha que ninguém tem.
- **Mover uma amostra.** Exportar, carregar em outro lugar, refazer uma regra. Revela prazo e formato.
- **Viver um dia sem.** Desligar o acesso em um ambiente de ensaio e trabalhar no modo mínimo. Revela o que o plano esqueceu.

O que se sabe sobre o efeito desses exercícios vem quase todo da saúde. Elena Skryabina e colegas revisaram 86 estudos sobre exercícios de emergência. O ganho mais relatado para as organizações foi **encontrar falhas nos planos**, e as pessoas saíam sabendo mais e mais confiantes. Se isso dura e melhora a resposta em uma emergência de verdade, os autores dizem que não está claro [@skryabina2017]. Uma revisão mais nova, com parte da mesma equipe, comparou exercícios caros, com ambulância na rua, e exercícios sobre quadros e peças: os baratos ensinaram coisas parecidas [@ratwatte2025].

Dois conselhos saem daí, com a força que a evidência permite. Comece pelo barato, porque ele já acha falhas. E desconfie da sensação boa no fim da sala: confiança é um resultado medido com frequência, e capacidade, quase nunca.

## O último papel da parede: voltar ao ritmo
Os hospitais ensinaram que a virada abre uma curva, e não um ponto final. Dá para acompanhá-la com três números, medidos **antes**, por pelo menos dois meses, e depois toda semana.

- **Quanto se faz.** Análises de fraude concluídas por dia.
- **Quanto espera.** A idade do caso mais antigo na fila. O tamanho da fila engana, porque casos fáceis entram e saem enquanto o difícil envelhece.
- **Quanto se erra.** Compras boas bloqueadas e golpes que passaram.

Escreva na parede o que significa ter voltado: "duas semanas seguidas com os três números iguais ou melhores que os de antes". Sem essa frase, a volta é decretada em uma reunião, no dia em que o assunto cansa.

Escreva também o limite do outro lado: "se a idade do caso mais antigo passar de dez dias, paramos de trazer trabalho novo". Um grupo de quatro hospitais teve consultas que não voltaram ao número anterior enquanto o estudo durou [@miakelye2023]. Quem mediu antes pôde dizer isso. Quem não mede antes discute lembranças.

A medida anterior tem um segundo valor. Ela serve de defesa para o sistema novo, que costuma ser culpado por problemas que já existiam. Uma fila de 90 mil casos no dia da virada é uma informação; a mesma fila descoberta três meses depois é uma acusação.

# linhas
## Mapear: a lista que ninguém tem no dia da pressa
A primeira linha da parede é a menos vistosa. Um caso britânico mostra o preço de não tê-la pronta. Em julho de 2017 a Carillion, que construía e cuidava de prédios para o governo, anunciou uma perda enorme. O gabinete do governo quis saber quais contratos públicos existiam com ela. Não havia lista completa: o banco de dados principal não trazia prefeituras, ferrovias, escolas nem hospitais. Foi preciso perguntar **à própria Carillion**, e a lista de trabalho só ficou pronta no fim de agosto [@naocarillion2018, p. 30]. No dia da liquidação, em janeiro, ainda se buscavam informações sobre escolas e prefeituras [@naocarillion2018, p. 7].

Quem depende do fornecedor para saber o quanto depende dele começou tarde. Para a Girassol, a versão pequena desse problema é perguntar ao serviço de fraude quais sistemas o consultam.

Um mapa útil responde a cinco perguntas por dependência: o que passa por ali, quem é a dona do nosso lado, o que para se parar, por quanto tempo dá para ficar sem e quando alguém conferiu a resposta. A última envelhece mais depressa que as outras.

## Exportar: a cópia, o dicionário e a chave
O direito de levar os dados melhorou muito no papel. O regulamento europeu de dados trata da troca entre serviços de processamento em nuvem e obriga o contrato a prever, entre outras coisas: aviso de no máximo dois meses para iniciar a troca; transição de até 30 dias corridos, com ajuda do fornecedor e o serviço funcionando; pelo menos 30 dias depois disso para buscar os dados; e apagamento ao final. Se 30 dias forem tecnicamente inviáveis, o fornecedor precisa justificar e propor outro prazo, de até sete meses [@dataact2023, art. 25]. A partir de 12 de janeiro de 2027, ele também não pode cobrar pela troca [@dataact2023, art. 29]. O que "grátis" cobre foi discutido em [aula:egresscusto].

Ponha esses prazos ao lado da parede. Dois meses mais trinta dias dá cerca de 13 semanas, o número da carta de Lúcia. A Girassol precisa de 48. A lei europeia encurtou a parte do fornecedor. A parte da casa continua do mesmo tamanho, e agora é ela que manda. (A cooperativa é brasileira, e o regulamento entra aqui como comparação.)

O mesmo artigo pede uma lista completa das categorias de dados que podem ser levadas e das que ficam de fora por revelarem o funcionamento interno do serviço [@dataact2023, art. 25, § 2º, alíneas e, f]. É uma boa pergunta para qualquer contrato, em qualquer país: **o que não vou poder levar?** Em um serviço de fraude, a resposta provável é a mais valiosa: os pesos do modelo que aprendeu com as suas compras.

## Reconstruir: o que está na cabeça não vem no arquivo
Dezesseis semanas para refazer as regras supõem que alguém sabe por que cada uma existe. Quatro estudos olharam de perto para essa passagem.

**No Brasil.** Emilie de Morais e colegas, da Universidade de Brasília, acompanharam um ministério durante a troca do fornecedor de software, entre dezembro de 2016 e fevereiro de 2017. A equipe do órgão naquela coordenação tinha três pessoas. No contrato que terminava, o plano de transição era opcional, e não houve período em que o antigo e o novo trabalhassem juntos. O contrato novo tornou o plano obrigatório e previu a sobreposição [@morais2017, p. 428-431]. No primeiro projeto, que cumpriu todo o treinamento previsto, a parte pronta por ciclo foi de 40% para 83% e depois 100%. No segundo, que cumpriu metade, foi de 75% para 71% e também chegou a 100%. Dois projetos não bastam para dizer que o treinamento fez a diferença. O que travou foi outra coisa: a verificação dos produtos levou 30 dias em um projeto e 18 no outro, porque o fornecedor novo não conhecia os guias de qualidade do órgão. Ninguém tinha contado que eles existiam [@morais2017, p. 431-432].

**Na Europa.** Erik Beulen, Vinay Tiwari e Eric van Heck seguiram uma empresa de energia que passou o cuidado de seus sistemas a uma equipe distante, com 25 entrevistas antes, durante e depois. As sessões para passar conhecimento, planejadas em duas etapas de um mês, foram encurtadas porque pessoas importantes estavam indo embora. Parte de quem sabia ia ser substituída por quem estava aprendendo, e houve resistência [@beulen2011, p. 211-216]. O responsável pela transição pediu que os dois lados assinassem um papel a cada assunto passado, um dizendo que ensinou e o outro, que aprendeu. Ele mesmo reconheceu o limite: o básico passa, e o que alguém juntou em anos de trabalho não sai em quatro semanas [@beulen2011, p. 216].

**Na Noruega.** O órgão de trabalho e previdência, NAV, trouxe para dentro o desenvolvimento de mais de cem sistemas em cerca de três anos. A passagem formal de conhecimento levou de dois a seis meses por área, e algumas pessoas disseram que se leva até dois anos para produzir por inteiro [@lassenius2025, p. 28]. O arquivo ajudou menos do que sentar junto: pessoas dos dois lados trabalharam nas mesmas equipes, resolvendo problemas em dupla.

**Em Alagoas.** Tárcio Bezerra, em tese de doutorado, simulou a relação entre a capacidade própria de dois órgãos públicos e a dos seus fornecedores, para que gestores enxergassem efeitos que demoram a aparecer. O estudo parte da ideia de que se terceiriza muito sem entender como as duas capacidades se alimentam ao longo do tempo [@bezerra2015].

Juntos, eles sugerem uma troca na ordem da parede. "Aprender as regras" não deveria começar quando o plano começa. É trabalho de contrato em andamento. Uma pessoa da cooperativa que reescreva uma regra por mês, com o motivo dela, chega ao dia da saída com parte do caminho crítico pronta. A inferência é da aula.

::: exemplo O cartão de uma regra
**Regra 012.** Avisar quando houver três compras em cidades diferentes em uma hora. **Por quê:** golpe do cartão clonado de março, 41 associados. **Exceção:** motoristas de caminhão cadastrados, pedido da agência de estrada. **Quem sabe mais:** Davi. **Como testar:** compras de 14 de março. **Se sumir:** o golpe passa, e ninguém nota na hora.

Leva dez minutos para escrever e dias para redescobrir. O caso é fictício.
:::

## Manter os dois juntos: a tarefa que não cabe nesta aula inteira
Vinte e seis semanas são mais da metade do caminho. Quanto isso custa, quando parar de comparar e por que o antigo teima em ficar são assunto de [aula:dualrun]. Para o plano de saída, interessa um detalhe: essa é a única tarefa da parede que precisa do fornecedor **de bom humor e de pé**. Na saída sob estresse, ela desaparece. O plano perde a rede de segurança justamente quando mais precisa dela.

## Virar: um pedaço de cada vez
Na NAV, a passagem foi por sistema, e não de uma vez. Nenhum contrato foi rompido antes do fim. A organização começou bem antes do vencimento, avisou os fornecedores cedo e usou os anos opcionais do contrato em três áreas que precisaram de mais tempo. As multas por erro grave foram suspensas durante a passagem, para que os funcionários pudessem mexer no código antes do encerramento formal [@lassenius2025, p. 29-32].

Esse último ponto vale uma leitura lenta. Enquanto o contrato punia o fornecedor por qualquer falha, ele tinha todo motivo para não deixar ninguém encostar no sistema. A saída exigiu **afrouxar** uma cláusula que protegia o cliente. Um plano de saída que só endurece o contrato pode trancar a porta por dentro.

A empresa de energia europeia chegou à mesma escolha por ter se machucado antes. Em uma transição anterior, com outro fornecedor, tentou passar tudo de uma vez. Na seguinte, exigiu etapas com critério de entrada e de saída em cada uma [@beulen2011, p. 213-214].

## Avisar: quanto custa chegar sem folga
Na situação da primeira passada, faltavam 8 semanas e o fornecedor sabia. Qual é o maior preço que ele consegue cobrar? Quem negocia sem tempo aceita pagar até o custo da alternativa menos ruim que lhe resta.

A extensão justa sai por 0,55 milhão. A alternativa ao alcance da cooperativa era renovar por um ano, a 3,6 milhões. Entre 0,55 e 3,6 há espaço para o fornecedor pedir quase tudo, e ele não precisa de má-fé: precisa saber fazer conta. Se a equipe tivesse começado na hora certa, a diferença a preencher seria zero, e não haveria o que cobrar.

$$ \text{poder de quem fica} \approx \min(\text{custo de renovar},\ \text{custo de parar}) - \text{preço justo} $$

A fórmula é uma ajuda para pensar, e não uma lei. Ela aponta para onde está a proteção: nas alternativas, e não na habilidade de negociar. Preparar a alternativa é a lição de [aula:batna].

Há uma medida barata que muda essa conta e precisa ser pedida **na assinatura**: uma opção de extensão curta, por exemplo de três em três meses, pelo preço vigente. Na contratação, o fornecedor cede isso quase de graça. Na semana 35, vale ouro.

## O que a regra pede de verdade
Vale ler as normas uma ao lado da outra, porque a palavra "teste" aparece nelas com forças diferentes. Lidas em 28 de dezembro de 2026.

| Norma | O que diz sobre sair | O que não diz |
|---|---|---|
| Resolução CMN 4.893, arts. 17 e 19 a 21 | Contrato com devolução e exclusão dos dados; cenários que considerem **substituir** a empresa; controles com testes | Não usa a expressão "plano de saída" nem fixa um teste de saída |
| DORA, art. 28, § 8º | Estratégia de saída para funções críticas, com planos testados | Não diz com que frequência nem com que profundidade |
| Guia do Banco Central Europeu | Marcos, tarefas, habilidades, tempo e custo; revisão de mesa como mínimo; conferência por outra pessoa | É boa prática, e não obrigação nova |
| Supervisão britânica, SS2/21 | Separar saída planejada e sob estresse; definir antes o que é sucesso | Não prescreve a forma de sair |
| IN SGD 94, art. 35 | No fim: gente e recursos para continuar, versões finais, conhecimento transferido, acessos revogados | Vale para órgãos federais, e não para empresas |

[@cmn4893, art. 17, 19, 20 e 21; @dora2022, art. 28; @ecb2025, p. 13-15; @pra2026, p. 35-39; @in942022, art. 35]

A versão britânica lida é a de março de 2026, que passa a valer em 18 de março de 2027. A resolução brasileira foi alterada em dezembro de 2025 em outros artigos; os que tratam do fim do contrato seguem como na tabela.

Um trecho da resolução passa despercebido e trata da situação inversa. Se for a **instituição financeira** que entrar em regime de resolução, o fornecedor precisa avisar com pelo menos 30 dias antes de cortar o serviço e aceitar um pedido de mais 30 [@cmn4893, art. 17, parágrafo único]. O regulador pensou no banco que quebra. Para o fornecedor que quebra, ele pede que você tenha cenários.

Para as repartições federais, a norma de contratação também manda pensar na porta antes de entrar: o estudo preliminar deve avaliar ações que permitam trocar a solução no futuro, e o contrato de nuvem precisa assegurar a portabilidade de dados e programas [@in942022, anexo, itens 1.4.1 e 4.2.2]. A ideia já estava na regra anterior, de 2010, que exigia um "plano de sustentação" com transferência de conhecimento e transição contratual, como mostra a dissertação de Graziela Guarda [@guarda2011, p. 5]. Regra existe há mais de quinze anos. O ministério estudado em 2017 ainda tinha um contrato em que o plano era opcional.

## Quanto vale um teste antes de fazê-lo
O teste da Girassol custa quatro semanas de trabalho de uma pessoa por ano. Diga que isso sai por 40 mil. Vale?

Suponha que o teste possa revelar, a tempo, que a reconstrução leva 8 semanas a mais. Descoberto cedo, o atraso custa pouco: começa-se antes. Descoberto tarde, custa a extensão, 0,55 milhão. Chame de $q$ a chance de esse atraso existir **e** de a saída acontecer. O teste se paga quando

$$ q \times 550 \ge 40 \quad\Rightarrow\quad q \ge 0{,}073 $$

Cerca de 7%. A conta tem uma premissa frágil, a de que o teste sempre acha o problema. Se ele acha metade das vezes, a exigência dobra, para perto de 15%.

Agora repare no que a conta diz sobre os outros serviços. Uma ferramenta de enquetes que se troca em uma tarde não paga teste nenhum. O regulador concorda com o espírito: a palavra que aparece nas normas é proporcionalidade [@ecb2025, p. 15]. Plano testado para tudo é um jeito caro de não testar o que importa.

## O modo mínimo se desenha antes, com uma pergunta por função
Na saída sob estresse, o que segura a casa é o pedaço que você consegue fazer sozinha. Ele não nasce na hora. A supervisão britânica pede que se pensem medidas temporárias capazes de manter o serviço, mesmo que não sirvam para o longo prazo [@pra2026, p. 38].

Para cada função do serviço, pergunte: o que acontece se ela for feita **pior**, **mais devagar**, **para menos gente** ou **não for feita** por dois meses? A Girassol preencheu assim:

| Função | No modo mínimo | O que se aceita perder |
|---|---|---|
| Bloquear compra suspeita | Dez regras das 140, em uma planilha que o sistema de cartões lê | Golpes raros passam |
| Avisar a pessoa | Mensagem comum, sem resposta automática | Mais ligações |
| Aprender golpes novos | Reunião de Davi e Marina às segundas | Dias de atraso |
| Relatório mensal | Suspenso | Nada urgente |

As dez regras não foram escolhidas por opinião. A equipe contou quantas fraudes cada uma tinha pegado no último ano, e dez delas respondiam pela maior parte do dinheiro. Os números são inventados; a prática de contar antes de escolher vale para qualquer serviço.

O modo mínimo tem um uso escondido. Ele é o primeiro rascunho do destino. Se dez regras em uma planilha seguram dois meses, talvez a cooperativa não precise das 140, e a tarefa de 16 semanas encolha. Preparar-se para o pior dia às vezes barateia o dia comum.

## O que dispara a saída
Falta a quarta afirmação do plano: qual acontecimento faz começar. Sem ela, a saída sob estresse vira um debate sobre se já é grave o bastante.

A supervisão britânica sugere definir antes os indicadores que, rompidos, podem acionar a saída [@pra2026, p. 38]. Para a Girassol, uma primeira lista: dois trimestres seguidos abaixo do nível combinado; venda da empresa; notícia pública de dificuldade financeira; mudança de preço acima de um limite; fim de uma função de que ela depende. Cada um pede uma ação pequena, e não a saída inteira. "Notícia de dificuldade financeira" dispara: exportar tudo hoje, conferir, guardar fora.

Essa ação pequena é a mais barata de todas e merece ser feita sem gatilho nenhum. Uma cópia completa, atual, fora do fornecedor, com o dicionário e a chave, encurta a saída sob estresse mais do que qualquer cláusula.

# quebre
## O órgão que vendeu a porta e depois comprou de volta
O contrato de tecnologia do fisco britânico, a HMRC, chamava-se Aspire. Assinado em 2004 com a Capgemini, foi o maior do governo. O auditor nacional estimou, em 2014, que chegaria a 10,4 bilhões de libras, contra 4,1 bilhões usados na avaliação da proposta [@naoaspire2014, p. 7].

Os sistemas funcionavam. O problema estava em outro lugar. Entre 2007 e 2009, pressionada por cortes de orçamento, a HMRC renegociou o contrato em busca de economia imediata. Em 2007, perdeu o direito de **retirar serviços**. Em 2009, deu exclusividade ao fornecedor, suspendeu a comparação de preços com o mercado até 2011 e se comprometeu com um gasto mínimo [@naoaspire2016, p. 31]. O auditor resumiu: para achar economia, o órgão trocou parte do poder de negociar [@naoaspire2014, p. 8].

Em linguagem desta aula, a HMRC vendeu a saída para fechar o ano. A economia apareceu no relatório. O que foi vendido não aparecia em relatório nenhum.

```svg alt="Linha do tempo: em 2007 o fisco perde o direito de retirar serviços; em 2012 começa a negociar a saída; em 2015 assume dois subcontratos; em 2017 o contrato deveria acabar; em 2020 está prevista a última fase" legenda="Leia da esquerda para a direita. A faixa amarela vai do primeiro acordo de saída até a última fase planejada: oito anos. O ponto rosa é o ano em que a porta foi vendida."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><path d="M34.0 120H367" stroke="#a9b7c6" stroke-width="3"/><path d="M200 120H367" stroke="#facc15" stroke-width="9" stroke-linecap="round"/><circle cx="34" cy="120" r="7" fill="#a9b7c6"/><text x="42" y="56" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">2004</text><text x="42" y="76" font-size="15" fill="#e6edf3" text-anchor="middle">contrato</text><text x="42" y="94" font-size="15" fill="#e6edf3" text-anchor="middle">assinado</text><circle cx="96" cy="120" r="7" fill="#f472b6"/><text x="96.4" y="158" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">2007</text><text x="96.4" y="178" font-size="15" fill="#e6edf3" text-anchor="middle">direito de</text><text x="96.4" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">sair vendido</text><circle cx="200" cy="120" r="7" fill="#facc15"/><text x="200.4" y="56" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">2012</text><text x="200.4" y="76" font-size="15" fill="#e6edf3" text-anchor="middle">1º acordo</text><text x="200.4" y="94" font-size="15" fill="#e6edf3" text-anchor="middle">de saída</text><circle cx="263" cy="120" r="7" fill="#facc15"/><text x="262.8" y="158" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">2015</text><text x="262.8" y="178" font-size="15" fill="#e6edf3" text-anchor="middle">assume os</text><text x="262.8" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">subcontratos</text><circle cx="304" cy="120" r="7" fill="#a9b7c6"/><text x="304.40000000000003" y="56" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">2017</text><text x="304.40000000000003" y="76" font-size="15" fill="#e6edf3" text-anchor="middle">fim</text><text x="304.40000000000003" y="94" font-size="15" fill="#e6edf3" text-anchor="middle">previsto</text><circle cx="367" cy="120" r="7" fill="#facc15"/><text x="362" y="158" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">2020</text><text x="362" y="178" font-size="15" fill="#e6edf3" text-anchor="middle">última</text><text x="362" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">fase</text></svg>
```

A volta foi longa. O primeiro acordo para assumir os subcontratos é de janeiro de 2012 e não obrigava ninguém. Só virou contrato em janeiro de 2015, depois de uma audiência no Parlamento [@naoaspire2016, p. 13]. O plano inicial era sair de tudo até junho de 2017. Em dezembro de 2014 houve um entendimento nesse sentido, também sem força obrigatória. Dois meses depois, outro ministério anunciou que ia **estender** o próprio contrato de tecnologia, e a Capgemini passou a exigir extensões. Alegou que o governo tinha mudado de posição [@naoaspire2016, p. 12].

Pare nesse detalhe. O plano de saída da HMRC piorou por causa de uma decisão tomada em outro prédio. O fornecedor lê os jornais. Uma organização com vários contratos grandes sai de todos ao mesmo tempo, mesmo quando pensa que está saindo de um.

O fim planejado: cinco serviços continuariam com os fornecedores até 2020, e oito viriam para dentro antes de junho de 2017 [@naoaspire2016, p. 10]. O valor presente da opção escolhida ficou entre 30% e 60% abaixo da estimativa mais recente da opção preferida em maio de 2015. O órgão aceitou, por considerá-la menos arriscada [@naoaspire2016, p. 24]. Abrir mão de dinheiro para reduzir risco pode ter sido uma boa escolha. O documento não julga, e diz isso: é um retrato para o Parlamento, com material comercial omitido a pedido da própria HMRC [@naoaspire2016, p. 6].

## O antigo saiu na data. O novo não chegou
O caso mais instrutivo ainda está aberto. O regime de aposentadoria dos servidores civis britânicos tem 1,7 milhão de participantes. A administração era da empresa MyCSP. Em novembro de 2023, o governo contratou a Capita por 239 milhões de libras e prorrogou o contrato antigo até dezembro de 2025, para dar **dois anos** de transição [@naopensao2025, p. 7]. Havia plano de saída combinado com a MyCSP, marcos com a Capita e uma reunião a cada quinze dias com as três partes [@naopensao2025, p. 30]. Pela maioria dos roteiros, estava tudo no lugar.

Seis meses antes da virada, o auditor nacional publicou o que via. Três dos seis marcos vencidos tinham sido perdidos. Funcionários da MyCSP iam embora, sem saber se teriam emprego. O volume de dados a passar preocupava. A solução inicial seria reduzida, e as funções completas ficariam para março. O governo dizia preparar um plano de contingência, e em maio nada estava acertado [@naopensao2025, p. 30-31].

A troca aconteceu na data, 1º de dezembro de 2025. A Capita recebeu uma fila de cerca de 90 mil casos. Em 30 de junho de 2026, havia 111,7 mil trabalhos dentro do regime, quando o normal seria perto de 55 mil [@csw2026]. Pessoas que se aposentaram ficaram sem receber. O governo criou empréstimos de apoio: 22,1 milhões de libras para mais de 3.900 participantes até agosto [@naocapita2026].

```svg alt="Três barras horizontais: 55 mil trabalhos é o normal, 90 mil foram herdados na virada, e 111,7 mil estavam em aberto sete meses depois" legenda="Trabalhos em aberto no regime de aposentadoria, em milhares. A fila já era grande no dia da virada e cresceu depois. Trabalho parado também se muda de casa."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="20" y="32" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">o normal</text><rect x="20.0" y="40" width="126.5" height="28" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="156.5" y="60" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">55 mil</text><text x="20" y="102" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">herdada na virada, 1/12/2025</text><rect x="20.0" y="110" width="207.0" height="28" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="236.99999999999997" y="130" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">90 mil</text><text x="20" y="172" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">em 30/6/2026</text><rect x="20.0" y="180" width="256.9" height="28" rx="5" fill="#3a1c1f" stroke="#fb8b8b" stroke-width="2"/><text x="286.90999999999997" y="200" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">111,7 mil</text></svg>
```

::: limite A história ainda não foi escrita
O auditor nacional anunciou uma investigação sobre a transferência, prevista para o inverno de 2026 a 2027 [@naocapita2026]. Até 28 de dezembro de 2026, ela não tinha saído. As causas acima são as que aparecem no relatório anterior à virada e em depoimentos ao Parlamento, em que cada parte defende o próprio lado. A Capita e o governo discutem até quais números usar para as multas [@csw2026].
:::

Mesmo com essa cautela, quatro lições já podem ser levadas para a parede. São inferências da aula.

**A data de sair e a de chegar são duas decisões.** Os sinais de atraso estavam visíveis em junho. Faltava uma regra, escrita antes, que dissesse: "com três marcos perdidos, a virada não acontece". Sem ela, a data virou promessa.

**Quem fica até o fim precisa de um motivo.** A formalização da transferência dos funcionários só começou em maio de 2025, depois de um longo período de incerteza [@naopensao2025, p. 31]. O serviço que termina depende de pessoas que estão procurando emprego.

**A fila antiga viaja junto.** Um plano de saída precisa dizer o que acontece com o trabalho pela metade. Limpar antes, dividir ou levar são três respostas possíveis. O silêncio é a quarta, e é a que costuma ganhar.

**O dano cai em quem não assinou nada.** O contrato prevê multa para o fornecedor e retenção de pagamento. A viúva que espera a pensão não é parte dele.

## A nuvem que fechou em uma terça-feira
A UKCloud hospedava sistemas do setor público britânico. Em 25 de outubro de 2022, a Justiça decretou sua liquidação e nomeou um liquidante oficial [@insolvency2022]. Os clientes logo receberam uma carta: os preços subiriam cerca de 620%, com efeito desde 1º de novembro. O liquidante não podia operar no prejuízo, e a conta passou aos clientes. O governo falava em algum apoio por perto de seis semanas [@csw2022].

Uma pequena empresa que fornecia software para o sistema de saúde deu à imprensa um dado precioso. Meses **antes** da quebra, ela tinha feito um estudo sobre como sair da UKCloud. A conclusão: contar com três meses [@csw2022].

Volte à desigualdade. $T_s$ era de uns três meses. $T_c$ era de umas seis semanas com algum dinheiro do governo. O preço antigo tinha durado uma semana: dali em diante, ficar custava sete vezes mais. O plano existia, era realista e não cabia. Ele não foi inútil: a empresa sabia, no primeiro dia, o tamanho do problema, e pôde tentar encurtá-lo. Só que um plano de saída planejada tinha sido chamado para uma saída sob estresse.

Em fevereiro de 2023, os serviços da empresa tinham sido encerrados, e os antigos clientes, migrados [@insolvency2022]. O governo contou 17,5 milhões de libras de custo até maio de 2024 [@csw2024].

O que teria mudado a conta? Uma cópia atual dos dados fora dali. Um modo mínimo. E uma informação que estava disponível: a empresa tinha publicado prejuízo de 16,5 milhões de libras sobre receita de 38,2 milhões no ano encerrado em março de 2020 [@csw2022]. Ler o balanço do fornecedor uma vez por ano é parte do plano de saída, e a leitura é ensinada em [aula:duedil].

## Falar em sair pode derrubar quem já está caindo
A Carillion traz um problema que os outros casos não têm. Depois de mais um alerta de prejuízo, em novembro de 2017, o governo propôs classificá-la na categoria mais alta de risco. A empresa respondeu que a classificação poderia precipitar a quebra. O governo aceitou o argumento [@naocarillion2018, p. 7]. O planejamento seguiu em segredo, para não influenciar credores e mercado [@naocarillion2018, p. 30].

Um plano de saída sob estresse é uma informação perigosa. Se vazar, pode causar o que prevê. Isso dá um motivo real para sigilo, e também uma desculpa perfeita para não planejar. A saída é planejar **sempre**, para todo fornecedor importante, em dias comuns. Quando todo mundo tem plano, ter plano não é notícia.

Dos 26 órgãos que enviaram planos de contingência, 16 não trouxeram o custo da opção preferida, embora isso tivesse sido pedido. Os planos dos hospitais, por outro lado, davam instruções dia a dia [@naocarillion2018, p. 7, 32]. A própria Carillion disse que não conseguiu planejar a sua quebra, por ser complexa demais e por falta de dinheiro [@naocarillion2018, p. 32]. Não conte com o fornecedor para escrever o plano da morte dele.

A empresa entrou em liquidação em 15 de janeiro de 2018 e o serviço continuou em quase toda parte, porque o governo pôs 150 milhões de libras para que continuasse. Alguns clientes pagaram 20% a mais [@naocarillion2018, p. 8-9]. A continuidade foi comprada. Pergunte quem a compraria no seu caso.

## Duas regiões, uma empresa e uma ordem de fora
Em junho de 2026, o Tribunal de Contas da União deu às estatais Serpro e Dataprev até 180 dias para apresentar um plano de redundância geográfica na Nuvem de Governo: cada fornecedor usado deve oferecer pelo menos dois centros de dados distantes entre si. No mesmo acórdão, de número 1380/2026, recomendou ao Serpro mudar uma cláusula do contrato com a AWS, para excluir a divulgação de dados por ordem de autoridade estrangeira ou limitá-la a autoridades brasileiras. O relato aqui é o da imprensa especializada; o texto do acórdão não foi lido [@tcu2026].

O caso é bom porque junta, em uma folha, dois riscos que os planos confundem. Dois centros de dados do **mesmo** fornecedor protegem contra enchente, incêndio e falha de energia. Contra uma ordem que chega à empresa, eles não protegem: a ordem vale para os dois. A segunda medida tenta tratar isso por contrato, e um contrato pode bem não impedir uma empresa de obedecer à lei do país dela. A frase final é inferência da aula, e o alcance de leis estrangeiras é assunto para o jurídico.

Para o seu plano, sobra uma pergunta que cabe na lista de gatilhos: que decisão, tomada por quem não conhecemos, faria este serviço parar para nós?

## O sucesso que não economizou
A NAV, na Noruega, é o caso de sucesso mais bem descrito. O motivo principal da volta foi cortar custo. Três anos depois, mais de cem sistemas estavam em casa, as entregas passaram de trimestrais a contínuas e as pessoas relataram mais motivação. E o gasto total com tecnologia **não caiu** de forma significativa [@lassenius2025, p. 38-40].

O dinheiro comprou mais trabalho: de 1.400 para cerca de 1.750 pessoas-ano de esforço entre 2014 e 2021, com despesa parecida [@lassenius2025, p. 40]. Pode ser um ótimo negócio. Só não é o negócio que foi prometido. Quem defende uma saída com a frase "vamos economizar" deveria dizer o que fará se a resposta for "vamos fazer mais com o mesmo".

O caso também teve perdas. Pessoas cujo papel deixou de existir ficaram frustradas, e várias foram embora com conhecimento difícil de repor [@lassenius2025, p. 27, 35-36]. A área de tecnologia contratava enquanto as áreas de negócio encolhiam, e isso criou ressentimento [@lassenius2025, p. 37].

::: limite Como ler um caso de sucesso
Foram 57 entrevistas com 61 pessoas, dos dois lados, mais documentos e registros de produção. Uma das autoras trabalhava na organização, o que abriu portas e pode ter deixado o retrato mais gentil. A ideia de sucesso usada é a de a responsabilidade ter voltado e a casa dar conta do trabalho [@lassenius2025, p. 6, 12-13]. Na revisão anterior, só um caso de fracasso apareceu em toda a literatura. Os próprios autores suspeitam que fracassos não sejam publicados [@lassenius2025, p. 4].
:::

## Seis jeitos de ter um plano de saída sem poder sair
Esta lista é da aula, tirada dos casos e das normas acima.

1. **O plano herdado.** Foi escrito na contratação, e o serviço ganhou nove usos depois.
2. **O plano que muda de sala.** "Se cair, vamos para outra região do mesmo fornecedor." Boa resposta para outra pergunta.
3. **O plano com destino imaginário.** Cita um concorrente que ninguém ligou para perguntar se aceita, em quanto tempo e por quanto.
4. **O plano sem gente.** Tem servidores, prazos e setas, e nenhum nome.
5. **O plano que só o fornecedor consegue executar.** Todas as tarefas começam com "a contratada deverá".
6. **O plano de auditoria.** Existe para ser mostrado. O sinal é a data de revisão atualizada com o texto igual.

O sexto merece compreensão antes de crítica. Quando a cobrança é por documento, documento é o que se produz. Se a auditoria perguntar "qual foi o último teste, e o que mudou no plano por causa dele?", o plano muda de natureza. A segunda metade da pergunta é a que pega. Um teste que nunca mudou nada não testou nada.

## Quem perde quando a saída vira arma
O plano de saída dá poder, e poder se usa contra alguém. Uma empresa grande pode manter um pequeno fornecedor com medo permanente, pedindo desconto a cada trimestre com a porta aberta. O fornecedor pequeno responde cortando onde pode, que costuma ser em gente. O cliente fica com um serviço pior e com uma saída mais provável.

Do outro lado, a compradora pequena quase não tem voz. Um consultório que usa um sistema de agenda não negocia cláusula nenhuma. Para ele, o plano de saída inteiro talvez seja: exportar a agenda toda sexta-feira para uma planilha e saber abri-la. É modesto e funciona. A regra europeia de dados foi feita em parte por isso, para que a possibilidade de trocar não dependa do tamanho de quem compra.

E há as pessoas que trabalham no serviço que vai acabar. Elas leem o aviso de encerramento como aviso de demissão, muitas vezes antes de alguém falar com elas. Avisar cedo, dizer o que se sabe e o que não se sabe e pagar pelo trabalho de ensinar é decente. Também é o que mais protege o prazo.

## Quando não fazer um plano
Um plano custa atenção, e atenção é o recurso mais curto da equipe. Três situações dispensam o plano completo: o serviço pode parar por um mês sem machucar ninguém; a troca cabe em uma semana com o que já existe em casa; ou o serviço vai acabar por decisão já tomada, e o que se precisa é de um projeto, e não de uma hipótese.

Há também o caso em que ninguém consegue sair, e é honesto dizê-lo. Se só existe um fornecedor no mundo, ou se sair levaria cinco anos, o plano de saída vira ficção bem formatada. O documento útil, então, é outro: uma aceitação de risco com dono e data, uma cópia dos dados em casa e um modo mínimo ensaiado. [aula:alcada] mostra quem pode assinar isso.

# agora
## O plano da Girassol em uma página
O modelo abaixo cabe em uma folha e está preenchido com o caso fictício. A coluna da direita é a que costuma faltar: de onde veio cada número.

| Campo | O que está escrito | Como sabemos |
|---|---|---|
| Serviço e dona | Análise de fraude. Marina | |
| Para onde vai | Serviço da Ipê, ou regras próprias em modo mínimo | Conversa com a Ipê em outubro, com preço |
| Quanto tempo | 48 semanas escritas, 56 prometidas | Exportação medida; reconstrução **estimada** |
| Com quem | Davi, Hélio, duas pessoas a contratar | Davi confirmou; as outras duas não existem ainda |
| Quanto custa | 3,0 milhões e meio ano dos dois sistemas | Orçamento de outubro |
| O que dispara | Dois trimestres ruins; venda; balanço no vermelho; aviso de fim | Revisto pelo jurídico |
| Se for de repente | Três pessoas olham compras acima de um valor; o resto passa com limite menor | Ensaiado em uma tarde |
| Cópia fora | Semanal, com dicionário e chave | Aberta pela última vez em 3 de dezembro |
| O que não sai | O modelo que o fornecedor treinou | Resposta escrita do fornecedor |
| Último teste e o que mudou | Exportação foi de 6 para 9 semanas | Teste de novembro |
| Próximo teste | Reconstruir cinco regras | Março, com Davi |

Três células confessam uma fraqueza: a reconstrução é estimada, duas pessoas não existem, e o modelo fica para trás. Um plano que não confessa nada foi escrito para agradar.

## Um ensaio de mesa em noventa minutos
Serve para um serviço importante e um grupo de cinco a oito pessoas. Chame quem faz o trabalho, e não só quem o chefia. Uma pessoa conduz e outra anota. Quem conduz não responde nada.

1. **Leia a história (5 min).** "É terça-feira, 9h. O fornecedor de fraude entrou em liquidação. O liquidante escreve que o serviço continua por seis semanas, com preço sete vezes maior."
2. **Pergunte as primeiras duas horas (20 min).** Quem fica sabendo primeiro? Quem decide pagar? Quem fala com os associados?
3. **Pergunte os dados (15 min).** Onde está a última cópia? Quem consegue abri-la, agora, desta sala? Peça que abra.
4. **Pergunte a semana dois (20 min).** O modo mínimo começou. O que ele deixa passar? Quem está trabalhando à noite?
5. **Vire a história (15 min).** "O jornal publicou que vocês estão saindo. Um segundo fornecedor avisou que também quer rever o preço."
6. **Escreva as falhas (15 min).** Para cada uma: o que descobrimos, quem cuida, até quando. No máximo cinco.

O item 3 é o melhor de todos. Uma sala inteira pode concordar que existe cópia, e o silêncio que vem depois de "abra, por favor" ensina mais do que a reunião.

Uma semana depois, confira se as cinco falhas têm dona. Um ensaio sem consequência treina as pessoas a ignorar ensaios.

## Uma conversa com quem não vê motivo
Cena fictícia. Marina cuida de fraude; Renato é o gerente da conta no fornecedor e está há anos na relação.

**Renato:** "Vocês pediram uma exportação completa. Está acontecendo alguma coisa?"

**Marina:** "Está acontecendo o que acontece todo ano. Testamos a saída de cada serviço importante. O de pagamentos foi em agosto."

**Renato:** "Meu diretor vai achar que vocês estão negociando com alguém."

**Marina:** "Pode mostrar a ele a cláusula. E eu tenho um pedido: no teste passado, o número da regra chegou sem os zeros. Vocês conseguem mandar o tipo de cada campo?"

**Renato:** "Isso ajuda até outros clientes. Eu consigo."

**Marina:** "Obrigada. Se um dia a gente sair, vai ser por um motivo que você já conhece, porque eu vou ter contado antes."

O teste anual tirou o drama do pedido. Marina também deu a Renato uma frase para levar ao diretor. E prometeu a única coisa que podia: que a saída não será surpresa.

## Cinco perguntas para a segunda-feira
Escolha o fornecedor que mais atrapalharia se sumisse. Só um.

1. Se ele fechasse hoje, o que ainda funcionaria amanhã?
2. Quando foi a última vez que alguém **abriu** uma cópia dos nossos dados fora dele?
3. Qual tarefa da saída não tem folga, e quem sabe fazê-la?
4. O contrato se renova sozinho? Em que data?
5. O que mudou no plano depois do último teste?

Se a resposta à segunda for "nunca", comece por ela. É um trabalho de dias, ajuda nas duas saídas e não pede licença a ninguém de fora, na maior parte dos casos.

## Exercícios

::: exercicio 1. A data e a folga
Uma escola de idiomas fictícia vai trocar o sistema de matrículas. Mapear leva 2 semanas. Depois, exportar (3 semanas) e treinar a secretaria (5 semanas) andam juntos. Depois dos dois, 8 semanas com os dois sistemas e 1 para virar. O contrato pede aviso de 6 semanas e acaba em 31 de dezembro.

(a) Quantas semanas antes o trabalho começa? (b) Qual é a folga da exportação? (c) Se a exportação levar 6 semanas, o que muda?
:::
::: solucao
(a) $2 + 5 + 8 + 1 = 16$ semanas. (b) $5 - 3 = 2$ semanas. (c) A exportação passa a mandar: $2 + 6 + 8 + 1 = 17$. O atraso foi de 3 semanas, e o fim andou 1, porque 2 foram absorvidas pela folga. O caminho crítico mudou de lugar: agora é a secretaria que tem folga, de 1 semana.
:::

::: exercicio 2. Quantas linhas conferir
A equipe migrou 800 mil cadastros e sorteou 600. Todos estavam certos. (a) Que taxa de erro ainda é plausível, com 95% de confiança? (b) Quantos cadastros errados isso permite? (c) Os cadastros antigos, de antes de 2015, são 1% do total. Quantos se espera que tenham caído na amostra, e o que isso ensina?
:::
::: solucao
(a) $3/600 = 0{,}5\%$. (b) $0{,}005 \times 800\,000 = 4\,000$. (c) Cerca de 6. Com 6 cadastros, mesmo todos certos, quase nada se pode dizer sobre aquele grupo: um erro que atingisse um terço deles ainda teria $(2/3)^6 \approx 9\%$ de chance de não aparecer. Sorteie os antigos em separado, por exemplo 300 só deles.
:::

::: exercicio 3. Dois testes discordam
Em um serviço, 5% dos dados saíram em 4 dias e 20% saíram em 7 dias. (a) Ache a parte fixa e a que cresce. (b) Estime o total. (c) Diga duas coisas que fariam a estimativa errar para menos.
:::
::: solucao
(a) $b = (7-4)/(20-5) = 0{,}2$ dia por ponto; $a = 4 - 0{,}2 \times 5 = 3$ dias. (b) $3 + 0{,}2 \times 100 = 23$ dias. (c) Limite de velocidade depois de certo volume; dados maiores ou mais antigos no resto do acervo, como imagens; o fornecedor aceitar o teste e pôr a exportação completa no fim da fila. Vale qualquer par bem explicado.
:::

::: exercicio 4. O plano que muda de sala
Uma seguradora escreveu: "Em caso de falência do provedor de nuvem, ativaremos a segunda região, já testada duas vezes por ano". Responda ao autor em até cinco frases, sem humilhar.
:::
::: solucao Uma resposta possível
"O teste da segunda região é bom, e quero que ele continue. Ele nos protege quando um lugar falha. Se a **empresa** falhar, as duas regiões param juntas, porque o contrato e a conta são os mesmos. Para esse caso, precisamos saber quanto tempo levaria para rodar o essencial fora dela. Podemos começar por abrir, em outro lugar, a cópia da semana passada?"

A boa resposta reconhece o que o teste prova, diz qual hipótese ele não toca e propõe um passo pequeno.
:::

::: exercicio 5. Demonstre
Mostre que, se $k$ tarefas independentes começam juntas e cada uma termina no prazo com chance $p$, a chance de todas terminarem é $p^k$. Depois diga o que acontece com essa chance se todas dependem da **mesma** pessoa, no caso extremo em que ou todas terminam ou nenhuma termina. O que isso ensina sobre "diversificar" tarefas?
:::
::: solucao
Para eventos independentes, a chance de todos ocorrerem é o produto das chances: $p \cdot p \cdots p = p^k$. No caso extremo, os $k$ eventos são o mesmo evento, e a chance é $p$, que é maior que $p^k$ quando $k > 1$ e $p < 1$.

O resultado surpreende: a dependência total **aumenta** a chance de tudo dar certo. Ela também aumenta a de tudo dar errado junto, de $(1-p)^k$ para $1-p$. Para o encontro de tarefas, em que uma atrasada já segura o resto, o que machuca é ter muitas frentes separadas. Para a sobrevivência do serviço, em que uma frente viva já ajuda, é o contrário. Antes de falar em diversificar, diga se o sistema precisa de **todas** ou de **alguma**.
:::

::: exercicio 6. Caso de qualificação: o hospital e o prontuário
Um hospital filantrópico fictício, com 180 leitos, usa um prontuário eletrônico alugado. O contrato acaba em 14 meses. Os fatos:

- O fornecedor foi comprado por um grupo estrangeiro e avisou que o produto terá "suporte garantido por 24 meses".
- O preço subiu 18% na última renovação.
- A equipe de tecnologia estima 11 meses para trocar. O teste do ano passado exportou 10% dos prontuários em 9 dias; o plano dizia 4.
- A diretora de enfermagem lembra que, na troca anterior, a emergência ficou lenta por meses.
- O inverno, período de maior lotação, começa daqui a 9 meses.
- O diretor financeiro propõe assinar já por mais três anos, com 12% de desconto. O contrato novo retira a opção de extensão curta.
- Um grupo de cinco hospitais da região usa o mesmo sistema.

Escreva uma recomendação de até uma página para o conselho.
:::
::: solucao Uma resposta defensável, comentada
**Recomendação.** Não assinar por três anos agora. Pedir uma extensão de 12 meses, com opção de mais dois períodos de três meses, pelo preço atual. Começar já o mapa e a exportação completa. Decidir a troca em 90 dias, com três informações que hoje faltam: o ritmo de exportação medido com dois tamanhos, uma proposta firme de outro fornecedor e a resposta escrita sobre o fim do produto.

**Por quê.** Onze meses estimados, com um teste que levou mais que o dobro do previsto, não cabem com segurança em 14. Virar no caminho natural cairia em pleno inverno ou logo depois. A extensão compra a escolha da estação, e não só tempo. O desconto de 12% custa a única alavanca que resta: sem extensão curta, a próxima conversa começa com o hospital sem saída. "Suporte garantido por 24 meses" termina antes dos três anos propostos, e isso sozinho pede explicação.

**O que se aceita perder.** O desconto, e um ano com um produto que pode não evoluir.

**O que faria mudar de ideia.** Uma garantia contratual do produto por 36 meses, com devolução de dados e extensão curta mantidas. Ou a exportação completa em poucas semanas, o que tornaria a troca antes do inverno possível.

**Outra resposta defensável.** Assinar os três anos **se** a extensão curta, a exportação anual e a saída sem multa em caso de fim do produto entrarem no texto. Preserva a emergência de uma troca apressada e usa o desconto para pagar os testes. Perde força se o novo dono recusar qualquer uma das três.

**Uma terceira.** Procurar os outros quatro hospitais e negociar juntos, inclusive um plano de contingência comum. A supervisão britânica de seguros viu esse tipo de cooperação entre clientes do mesmo fornecedor e a registrou como boa prática [@pra2026, p. 39]. Consome tempo, e por isso anda ao lado de uma das anteriores.

**Critérios de correção.** Vale mais quem: percebe a contradição entre 24 e 36 meses; usa o resultado do teste, e não a estimativa; trata o inverno como restrição; separa a data de sair da data de chegar; diz o que perde; e inclui quem trabalha na emergência entre as pessoas que decidem a data. Vale menos quem escolhe pelo desconto, promete os 11 meses ou recomenda "avaliar melhor" sem dizer o quê, com quem e até quando.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Planos de saída que passaram por um teste parcial têm prazos diferentes dos que só foram escritos?

**Método.** Peça a dez ou quinze organizações o plano de um serviço importante e a data do último teste. Para cada plano, registre o prazo de cada tarefa e a origem do número: medido, estimado ou não informado. Compare o prazo da mesma tarefa antes e depois do teste, dentro de cada organização.

**Dado.** Os documentos, e uma entrevista curta sobre o que mudou. Órgãos públicos federais publicam parte dos estudos preliminares de contratação, e isso permite uma amostra sem depender de favores.

**Ameaças.** Quem aceita participar costuma ser quem tem plano. Quem testa pode ser mais cuidadoso em tudo, e a diferença viria do cuidado e não do teste. A comparação dentro da mesma organização reduz esse problema e não o elimina. Com quinze casos, publique as mudanças uma a uma e evite médias.

# lembrar
## O que está firme, o que é indício e o que é opinião
**Provado.** Em um encontro de tarefas incertas, o prazo médio é maior ou igual ao que a conta com médias indica. Zero erros em $n$ registros sorteados ainda permite cerca de $3/n$ de erro.

**Bem documentado, em casos.** Saídas grandes levam anos e terminam em fases. A data jurídica chega antes de o novo estar pronto. O conhecimento passa melhor por trabalho conjunto do que por arquivo. Os casos são poucos, quase todos de órgãos públicos ricos, e quem escreve sobre o próprio sucesso escolhe o que contar.

**Indício.** Exercícios acham falhas em planos. Se melhoram a resposta real, na saúde, ainda não está claro [@skryabina2017]. Para planos de saída de tecnologia, não encontramos nesta busca nenhum estudo que tenha medido isso.

**Opinião de especialista.** Quase tudo o que os guias de supervisão recomendam sobre frequência e profundidade de teste. São pessoas experientes, com acesso a muitos bancos por dentro, e a recomendação não vem acompanhada de medida.

## Vale ter dois fornecedores sempre ligados?
É o debate mais vivo do assunto, e a primeira passada já recusou a opção para a Girassol, por preço. Há argumento sério dos dois lados.

**A favor.** Só a redundância resolve a saída sob estresse em horas. A supervisão britânica inclui "vários fornecedores ou um de reserva" entre as opções possíveis de resiliência na nuvem [@pra2026, p. 36]. O plano fica testado todos os dias, porque o segundo está em uso.

**Contra.** Dois fornecedores custam dois contratos, duas equipes e uma camada para uni-los, que passa a ser o ponto único de falha. Para caber nos dois, você usa só o que ambos têm. A mesma supervisão avisa que não existe hierarquia nem combinação que sirva para todos [@pra2026, p. 36].

A condição que decide é o tempo que se pode ficar sem. Se a resposta for minutos, redundância. Se for semanas, um modo mínimo e uma cópia aberta há pouco tempo fazem o trabalho por uma fração do preço. A maioria dos serviços de uma empresa comum está no segundo grupo, e muita gente responde como se estivesse no primeiro. Meça antes: a pergunta custa uma conversa com quem usa.

## Lei resolve?
A Europa aposta que sim: prazo máximo, ajuda obrigatória, fim da taxa de troca. O regulamento de dados tira um obstáculo real. A conta da parede sugere o limite dele. Das 48 semanas da Girassol, a exportação ocupa 6 e tem 10 de folga. Encurtar a parte do fornecedor não move o fim.

A lei ajuda mais quem tem o caminho crítico **do lado de fora**: serviços em que o dado é quase tudo e a regra é pouca, como guarda de arquivos. Ajuda menos quem deixou a lógica do negócio dentro do serviço alheio. É uma previsão desta aula, e ela pode ser testada a partir de 2027, comparando o tempo de troca de serviços de infraestrutura e de software pronto antes e depois da regra.

## Problemas em aberto, e como investigar
**Quanto dura, de fato, uma saída?** Os casos publicados dão prazos planejados e poucos prazos realizados. Molléri e colegas notam a falta de estudos detalhados, e Lassenius e colegas dizem que a duração não é claramente informada na literatura [@molleri2021, p. 1; @lassenius2025, p. 6]. *Método:* registro prospectivo, com o prazo escrito no dia zero e conferido no fim. *Ameaça:* projetos cancelados somem da contagem, e são os que mais ensinam.

**Por que os fracassos não aparecem?** Só um caso de volta fracassada foi achado na revisão. *Método:* partir de contratos públicos encerrados, e não de artigos, e seguir o que aconteceu com cada serviço. *Dado:* portais de compras. *Ameaça:* o contrato registra o que foi assinado, e o fracasso costuma ser rebatizado de nova fase.

**O que acontece com as pessoas?** Quase todos os estudos ouvem quem dirige. Quem ensinou o próprio substituto aparece em uma frase. *Método:* entrevistas um ano depois, com quem ficou e com quem saiu. *Ameaça:* quem saiu magoado é difícil de encontrar, e quem ficou tem motivo para ser gentil.

## O que faria esta aula mudar de ideia
Se um estudo com muitos serviços mostrasse que planos nunca testados acertam o prazo tanto quanto os testados, o teste anual perderia sua razão. Se a investigação do auditor britânico concluir que o regime de aposentadoria falhou por um motivo que nenhum marco poderia ter mostrado, a lição sobre a regra de parada ficará mais fraca. E se fornecedores passarem a entregar, junto com os dados, as regras em formato que outro sistema executa, o caminho crítico mudará de lugar, e metade desta parede terá de ser refeita.

## Para quem está começando
Se você acabou de chegar a uma equipe, dificilmente vão pedir a você um plano de saída. Você pode fazer algo melhor. Escolha um serviço que usa todo dia e descubra como baixar o que é seu. Abra o arquivo. Tente responder a uma pergunta real só com ele.

Você vai achar um campo sem explicação, um código que ninguém lembra ou uma data em formato estranho. Anote e conte. Foi assim, com uma regra 007 que virou 7, que a equipe da Girassol descobriu que o plano dela era só um papel.
