# ideia
## O risco é do módulo, e a pessoa é quem mais paga por ele
Na primeira passada, Sônia trocou uma pergunta por outra. "Quem é indispensável?" fala de gente. "Que parte fica sem ninguém?" fala do trabalho. A troca parece gentileza. Ela muda o que se pode fazer na segunda-feira.

Se o problema é Noemi, as saídas são ruins: vigiá-la, prendê-la com um aumento, substituí-la. Se o problema é que agenda e exames têm um nome só, a saída é óbvia: um segundo nome. O mesmo fato, descrito de dois jeitos, leva a duas reuniões diferentes.

Há outra razão para falar do módulo. Quem carrega a concentração costuma ser a primeira pessoa prejudicada. Noemi consertou os exames do aeroporto. A clínica perdeu algumas horas. Ela perdeu as férias.

::: definicao Concentração de conhecimento, nesta aula
Situação em que um trabalho necessário só pode ser feito, no prazo em que é preciso, por poucas pessoas. Ela é uma propriedade da **relação** entre três coisas: o trabalho, as pessoas disponíveis e o tempo que o serviço aguenta esperar. **Pessoa-chave** é um modo curto de dizer "a pessoa em quem o desenho do trabalho se apoiou". Não é um elogio nem uma acusação.
:::

O terceiro elemento é o mais esquecido. Se os exames pudessem esperar vinte dias, um nome só não seria risco. Se a cobrança precisasse voltar em dez minutos, dois nomes que dormem à noite talvez não dessem conta. Antes de contar nomes, pergunte: **quanto tempo esta parte aguenta?**

Esta aula fica com medir e reduzir essa concentração. Achar esse risco no meio dos outros é assunto de [aula:riscoarq]. Trocar o hábito de premiar quem apaga incêndios é [aula:heroi]. A carga que adoece é [aula:burnout].

## Uma conta com nome de acidente, e duas definições que discordam
Equipes de software chamam de *truck factor* ou *bus factor* o menor número de pessoas que precisariam sair para o projeto parar. A imagem é a de um atropelamento. Ela pegou porque choca, e tem dois defeitos. Faz piada com a morte de colegas. E sugere que a saída é sempre súbita, total e definitiva, quando a mais comum são as férias. Aqui a conta se chama **quantas pessoas podem sair**.

A ideia parece ter um só sentido. Sebastiano Piccolo e colegas, de universidades italianas, mostraram em 2026 que há dois, e que a literatura os mistura [@piccolo2026, p. 1-2].

- **Criticidade:** qual é o **menor** grupo cuja saída compromete o trabalho?
- **Redundância:** qual é o **maior** grupo que pode sair sem comprometer?

O primeiro número mede o pior caso. O segundo mede a folga. Uma equipe pode ter muita folga, com várias pessoas que podem viajar, e ainda assim parar se uma determinada sair.

Falta ainda dizer o que é "parar". Quase todos os métodos usam um corte: o projeto para quando mais da metade das partes fica sem ninguém. Aplique à clínica.

| Quem sai | Partes sem ninguém | Metade ou mais? | Mais da metade? |
|---|---|---|---|
| Noemi | agenda e exames: 2 de 4 | sim | não |
| Tadeu | nenhuma | não | não |
| Lia | nenhuma | não | não |
| Noemi e Tadeu | agenda, exames e cobrança: 3 de 4 | sim | sim |

Se parar é perder "metade ou mais", o número da clínica é um. Se é perder "mais da metade", é dois. Ninguém aprendeu nem esqueceu nada entre as duas linhas. Um painel que mostra "2" em verde pode estar mostrando uma escolha de palavra.

```svg alt="A mesma clínica medida de dois modos: com o corte em metade ou mais, uma pessoa; com o corte em mais da metade, duas pessoas. Os exames continuam com um nome só nos dois" legenda="A equipe é a mesma nos dois lados. Muda só a definição de parar. Leia embaixo o que nenhuma das duas mostra."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="12" y="12" width="182" height="164" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="103" y="42" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">metade ou mais</text><text x="103" y="104" font-size="48" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><text x="103" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">saída, e a conta</text><text x="103" y="158" font-size="15" fill="#e6edf3" text-anchor="middle">diz que parou</text><rect x="206" y="12" width="182" height="164" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="297" y="42" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">mais da metade</text><text x="297" y="104" font-size="48" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><text x="297" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">saídas, e a conta</text><text x="297" y="158" font-size="15" fill="#e6edf3" text-anchor="middle">diz que parou</text><rect x="12" y="190" width="376" height="66" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="217" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">nos dois casos:</text><text x="200" y="241" font-size="15" fill="#e6edf3" text-anchor="middle">exames e agenda têm um nome só</text></svg>
```

## Um número por projeto esconde a parte que importa
A tabela mostra um defeito maior que o do corte. Para a Sônia, perder os exames já é grave, mesmo que sejam 25% das partes.

::: teorema Uma folga grande não protege uma parte crítica
Para qualquer número $k$, existe uma equipe em que são precisas mais de $k$ saídas para derrubar metade das partes e em que uma só saída derruba a parte mais importante.
:::

::: demonstracao
Tome quatro partes. A primeira tem um nome só, o de Ana. Cada uma das outras três é conhecida pelas mesmas $k + 1$ pessoas, e Ana não está entre elas. Para derrubar duas partes, metade das quatro, é preciso derrubar ao menos uma das três últimas, o que exige a saída das $k+1$ pessoas. O número da equipe é, portanto, maior que $k$. E a saída de Ana, sozinha, deixa a primeira parte sem ninguém. Chame essa parte de "a mais importante", e está provado.
:::

A consequência é direta: **conte nomes por módulo, e não por projeto**. A folha da clínica, com quatro linhas, informa mais que qualquer índice. O número único serve para comparar centenas de projetos em uma pesquisa. Para cuidar de uma equipe, ele resume demais.

Há também um limite de cálculo. Piccolo e colegas provaram que achar o número exato, nas duas versões, é NP-difícil: não se conhece método rápido para o caso geral [@piccolo2026, p. 1, 7-9]. Para uma equipe de dez pessoas isso não atrapalha, porque há 1.024 combinações e qualquer computador testa todas. Para um projeto com mil contribuidores, o que se publica é aproximação.

## Concentrar conhecimento também é uma boa ideia
Seria cômodo tratar a concentração como erro. A economia explica por que ela aparece em toda parte. Gary Becker e Kevin Murphy lembraram, em 1992, que dividir o trabalho aumenta a produção: quem se dedica a poucas tarefas fica melhor nelas. E propuseram que o limite dessa divisão costuma vir do custo de **coordenar** especialistas e do conhecimento geral disponível [@becker1992].

Lida assim, Noemi não é um acidente. Foi ela que ficou boa nos exames, e por isso cada novo exame foi para ela. Cada passo foi sensato. A soma deixou a clínica sem segunda chave.

Então a meta não pode ser "todo mundo sabe tudo". Isso joga fora o ganho de quem se aprofunda e cansa quem precisa saber de tudo. A meta é mais modesta: que alguém mais consiga manter o serviço de pé, talvez mais devagar, até a especialista voltar. **A segunda pessoa não precisa ser outra Noemi.** Precisa abrir o teatro.

## Saber quem sabe também é conhecimento
Uma equipe guarda duas coisas. Uma é o que cada pessoa sabe. A outra é o **mapa** de quem sabe o quê. A segunda parece óbvia até alguém novo chegar e perguntar "com quem eu falo sobre isto?".

A pesquisa sobre equipes leva esse mapa a sério. Leslie DeChurch e Jessica Mesmer-Magnus juntaram 65 estudos sobre o que se chama de cognição de equipe, o conhecimento organizado em comum. Equipes com mais dele coordenavam melhor o trabalho, tinham mais motivação e tinham melhor desempenho, mesmo depois de descontar o efeito do comportamento e da motivação [@dechurch2010]. São correlações, lidas por nós no resumo, e o estudo cobre mais do que o mapa de quem sabe o quê.

Para a clínica, a consequência é que Noemi concentra duas coisas. Ela sabe consertar os exames. E sabe que o defeito das sextas-feiras se resolve ligando para uma pessoa do laboratório. O segundo saber cabe em uma linha e quase nunca é pedido. Quando uma pessoa sai, o que assusta primeiro costuma ser isto: ninguém sabe nem a quem perguntar.

Por isso a folha de nomes ajuda mesmo antes de qualquer dupla. Ela publica o mapa. Tadeu achava que não podia mexer na agenda, e Noemi achava que ninguém queria. Os dois erros eram sobre o mapa, e não sobre o sistema.

## O mercado de fundos escreve isto em contrato
Fora do software, há quem trate o assunto por escrito. Investidores que entregam dinheiro a uma gestora de fundos por dez anos querem saber quem vai decidir. A associação internacional desses investidores, a ILPA, recomenda que o contrato nomeie as pessoas que de fato decidem os resultados, e não só quem fundou a empresa. Se uma delas sai, os investidores são avisados imediatamente e podem rever o compromisso [@ilpa2019, p. 19].

Três hábitos valem para uma clínica. **Nomear pelo papel real**, e não pelo cargo. **Combinar antes** o que acontece na ausência, quando ninguém está assustado. E **preparar a sucessão com transparência**, dizendo quem está sendo preparado. O mesmo texto pede que as gestoras cuidem das transições planejadas e das não planejadas.

O que não se deve copiar é o tom. No fundo, a cláusula protege o investidor. Na clínica, o combinado protege também Noemi.

# imagine
## A chave copiada abre a porta e não ensina a cantar
**Onde acerta.** Trinta pessoas na calçada por causa de uma chave é a forma exata do problema. O talento estava lá. Faltava acesso. Em muitas equipes a dependência é desse tipo: uma senha, uma permissão, um contato. Antes de planejar meses de ensino, veja se o que falta é uma cópia.

**Onde engana.** Uma chave se copia em dez minutos e a cópia é igual. Saber consertar os exames não se copia. Aprende-se, leva tempo e se perde sem uso. Quem trata conhecimento como chave escreve um manual em uma tarde e acha que terminou.

**O que esconde.** A história não diz por que só Noemi tinha a chave. Talvez ninguém quisesse a tarefa. Talvez ela tenha pedido uma cópia três vezes. Talvez abrir o teatro fosse o único momento em que o coral a agradecia. O motivo muda o conserto, e só se descobre conversando.

# preveja
## A previsão mais comum é "se precisar, a gente se vira"
Elgun Jabrayilzade e colegas perguntaram a 269 pessoas que trabalham com software. No último ano, 63% tinham trabalhado em ao menos um projeto em que sentiam risco alto de ficar sem ninguém que o entendesse. Só 19% já tinham estado em um projeto em que esse número lhes foi comunicado [@jabrayilzade2022, p. 7]. O risco era sentido e não era dito.

A mesma pesquisa separou dois problemas que costumam andar juntos. Um é a perda definitiva. O outro é o trabalho que para quando poucas pessoas ficam doentes ou tiram férias. O segundo foi apontado como mais frequente que o primeiro [@jabrayilzade2022, p. 6-7]. É o caso da clínica. Quem planeja só para a demissão deixa de fora o que acontece todo agosto.

Antes do questionário, o grupo entrevistou doze profissionais. Quem se virou contou o preço: em um caso, foram até seis meses de trabalho de uma pessoa para pôr o projeto de volta no rumo; em dois, partes do sistema precisaram ser reescritas do zero [@jabrayilzade2022, p. 6]. "A gente se vira" costuma ser verdade. O que falta na frase é a conta.

A amostra foi recrutada em parte em redes sociais e dentro de uma empresa de ferramentas, e as respostas são percepção. Ela mostra que o assunto é comum. Não mede quantos projetos param de fato.

## "Eu vi fazer, então sei"
Lia desconfiou do manual com uma frase boa: consertando, ela descobre o que não entendeu. Michael Kardas e Ed O'Brien testaram uma ideia próxima em seis experimentos, com 2.225 participantes. Quanto mais as pessoas assistiam a alguém fazer algo, mais acreditavam que conseguiriam fazer. A habilidade não melhorou: nem nos dardos, nem no passo de dança, nem no jogo. Uma provinha da tarefa, como segurar os malabares, já diminuía a ilusão [@kardas2018].

As tarefas eram físicas e de poucos minutos, e conhecemos o estudo pelo resumo. Levar isso para o conserto de um sistema é inferência desta aula. O conselho que sai daí custa pouco: na passagem de conhecimento, **quem aprende fica com as mãos no teclado desde a primeira tarde**. Uma sessão gravada, com Noemi explicando e Lia assentindo, produz confiança nas duas e pouca coisa mais.

Uma pessoa entrevistada por Martin Robillard, em estudo com 27 profissionais de três empresas, contou o mesmo com outras palavras: na explicação, parece que se entendeu tudo; quando chega o problema de um cliente, a história é outra [@robillard2021, p. 1298].

## "Quem já mexeu ali sabe"
A conta otimista da primeira passada somou nomes no histórico. O erro contrário também existe: contar **pouca** gente. Fahimeh Hajari e colegas mediram cinco projetos grandes de código aberto. Olhando só para quem escreveu os arquivos, em média 80% deles tinham no máximo uma pessoa ativa que os conhecia. Contando também quem revisou, a parte em risco caiu para 33% [@hajari2023, p. 7].

O histórico, portanto, erra para os dois lados. Uma vírgula conta como conhecimento, e uma revisão cuidadosa não conta. Por isso a folha de Sônia começou por uma pergunta feita às pessoas. O histórico serve para descobrir **a quem perguntar**.

## "A máquina escreveu, e o nome é meu"
Há um erro de previsão novo. Otávio Cury e Guilherme Avelino, da Universidade Federal do Piauí, perguntaram o que acontece com essas contas quando parte do código vem de um assistente de IA. O histórico registra a autora. Ela pode não ter entendido o que aceitou. Os dois simularam vários graus dessa situação, e a maioria dos cenários mudou o resultado do cálculo de pessoas-chave [@cury2025, p. 1].

É simulação sobre projetos públicos, e o tamanho do efeito depende de quanto se supõe que a pessoa deixou de aprender. A direção preocupa: o número pode dizer "duas pessoas conhecem" quando ninguém conhece. A pergunta da folha continua valendo e ganha uma palavra: quem consertaria isto hoje, sem ajuda **e explicando o que fez**?

# rodar
## O que a segunda pessoa compra, em números
A folha da clínica trata "ter dois nomes" como bom e "ter um" como ruim. Quanto melhor? Um modelo pequeno responde. Suponha que, em um dia qualquer, cada pessoa esteja fora com chance $a$, por férias, doença, curso ou outro trabalho. E suponha, por enquanto, que as ausências não tenham relação entre si. Uma parte com $n$ nomes fica descoberta quando todos faltam:

$$ \Pr[\text{sem ninguém}] = a^n $$

Com $a = 15\%$, valor inventado para a aula, um nome deixa a parte descoberta em 15% dos dias. Dois nomes, em 2,25%. Três, em 0,34%.

::: teorema Cada nome a mais vale menos que o anterior
O ganho de passar de $n$ para $n+1$ nomes é $a^n(1-a)$, e diminui a cada nome.
:::

::: demonstracao
O ganho é $a^n - a^{n+1} = a^n(1-a)$. O ganho seguinte é $a^{n+1}(1-a)$, igual ao anterior multiplicado por $a$. Como $a < 1$, ele é menor.
:::

O segundo nome tira quase 13 pontos. O terceiro tira menos de 2. É essa a razão numérica para a meta de "dois por módulo" antes de qualquer terceiro, e ela tem uma condição, que a próxima seção mostra.

## A próxima dupla vai para onde a ausência dói mais
A clínica tem tempo para uma dupla. Nem todos os módulos pesam igual. Use o número de falhas por mês como peso $w$. O dano esperado de um módulo com $n$ nomes é $w\,a^n$, e o ganho de ensinar mais uma pessoa é $w\,a^n(1-a)$.

| Módulo | Falhas por mês | Nomes hoje | Ganho de mais um nome |
|---|---|---|---|
| Exames | 4 | 1 | 0,51 |
| Agenda | 1 | 1 | 0,13 |
| Cobrança | 2 | 2 | 0,04 |
| Estoque | 1 | 2 | 0,02 |

O ganho está em falhas por mês que deixariam de encontrar a sala vazia. As falhas de exames e agenda são as do caso; as outras duas foram inventadas para completar a conta. A ordem é clara: exames, agenda e, só bem depois, o resto. Repare que cobrança falha mais que agenda e fica atrás, porque já tem duas pessoas.

::: teorema Escolher sempre o maior ganho é o melhor plano
Se cada dupla custa o mesmo e acrescenta um nome a um módulo, dar cada nova dupla ao módulo de maior ganho $w\,a^n(1-a)$ minimiza o dano total para qualquer número de duplas.
:::

::: demonstracao
Com $k$ duplas, um plano escolhe $k$ ganhos, e em cada módulo precisa colher os ganhos na ordem, do primeiro ao último. Dentro de um módulo eles diminuem, pelo teorema anterior. Então os $k$ maiores ganhos de toda a clínica sempre podem ser colhidos sem furar a ordem: se um deles entra na lista, os que vêm antes dele no mesmo módulo são maiores e também entram. Escolher sempre o maior ganho disponível colhe exatamente esses $k$. Nenhum outro plano soma mais.
:::

Na primeira passada, a dupla recomendada foi Lia na agenda. Aqui os exames vêm primeiro. As duas contas estão certas, porque respondem a perguntas diferentes. A primeira contava **módulos com um nome só**, e as opções oferecidas não incluíam exames. A segunda conta **falhas sem atendimento**. Antes de discutir o plano, combine qual das duas a clínica quer reduzir.

## As três escolhas da primeira passada, postas na mesma conta
Volte aos vinte dias de férias. Os exames falham quatro vezes por mês, e a agenda, uma. Em vinte dias, espere 2,7 falhas de exames e 0,7 de agenda. Falta um número que o caso não dá: a chance $q$ de a pessoa preparada resolver sozinha. Suponha 80% para Tadeu, que passou três semanas só nos exames, e 60% para alguém de fora que tentou aprender dois módulos no mesmo tempo.

| Plano | Falhas sem atendimento nas férias | Nomes nos exames depois | Quem paga |
|---|---|---|---|
| Nenhum | 3,3 | 1 | A clínica e os animais |
| Plantão nos exames | 0,7 | 1 | Noemi, com o descanso |
| Dupla só nos exames | 1,2 | 2 | A direção, com entregas adiadas |
| Pessoa de fora | 1,3 | 1 | A direção, em dinheiro; Noemi, ensinando |

Olhando só a segunda coluna, o plantão ganha. É assim que ele se perpetua: no curto prazo, chamar quem já sabe é sempre o melhor. A terceira coluna mostra que ele deixa tudo igual para as próximas férias. A quarta mostra de onde saiu o bom resultado.

E a dupla se paga? Nove tardes de duas pessoas são cerca de 72 horas. Suponha que cada falha sem atendimento custe 12 horas de trabalho e retrabalho. A dupla precisa evitar seis. Só nas férias evita umas duas; depois, a 0,51 por mês, leva quase oito meses para completar, supondo que Tadeu, com a prática, já resolva todas. A conta inclui apenas as horas da clínica. O sono de Noemi e o animal que esperou o resultado não entraram na conta, e deveriam estar escritos ao lado dela.

Os valores de $q$ e de custo são inventados. Refaça com os seus e veja se a ordem muda. Se Tadeu tiver só 20% de chance de resolver, a dupla quase não ajuda durante as férias (2,8 falhas sem atendimento, contra 3,3), e ainda assim é a única que muda a terceira coluna.

## Dois nomes que somem juntos contam como um
A suposição de ausências sem relação é a mais frágil. Tadeu e Lia podem pegar a mesma gripe. Podem ir ao mesmo casamento, sair para a mesma empresa ou ser cortados na mesma reorganização. Chame de $c$ a chance de um acontecimento que leve todos de uma vez.

$$ \Pr[\text{sem ninguém}] = c + (1-c)\,a^n \ge c $$

Com $c = 2\%$ e $a = 15\%$, um nome dá 16,7%; dois, 4,2%; três, 2,3%; e dez nomes, 2,0%. A partir do terceiro, quase nada muda.

```svg alt="Barras com a chance de um módulo ficar sem ninguém: 16,7 por cento com um nome, 4,2 com dois, 2,3 com três e 2,0 com dez. Uma linha marca o piso de 2 por cento" legenda="O segundo nome compra quase tudo. Depois do terceiro, o que sobra é o piso amarelo: os acontecimentos que levam todos juntos. Números inventados, conta da aula."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">chance de ficar sem ninguém</text><path d="M20 206H384" stroke="#94a3b8" stroke-width="2"/><rect x="34" y="49.02000000000001" width="56" height="156.98" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="62" y="40.02000000000001" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">16,7%</text><text x="62" y="229" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><rect x="128" y="166.51999999999998" width="56" height="39.480000000000004" rx="3" fill="#facc15" stroke="none" stroke-width="2"/><text x="156" y="157.51999999999998" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">4,2%</text><text x="156" y="229" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><rect x="222" y="184.38" width="56" height="21.619999999999997" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="250" y="175.38" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">2,3%</text><text x="250" y="229" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">3</text><rect x="316" y="187.2" width="56" height="18.8" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="344" y="178.2" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">2,0%</text><text x="344" y="229" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">10</text><path d="M20 187.2H384" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="384" y="130" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">piso: 2%</text><path d="M352 138V163.2" stroke="#facc15" stroke-width="0"/><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">nomes no módulo</text></svg>
```

O piso não baixa com mais gente do mesmo grupo. Baixa com gente **diferente**: outra equipe, outra cidade, outro turno, uma prestadora com contrato, um registro que alguém de fora consiga seguir. É o caso em que documentação ganha da dupla. Se todos saírem na mesma sexta-feira, só o que está escrito fica.

## A segunda chave enferruja
Falta o tempo. Tadeu aprende os exames em julho. Em dezembro, ninguém o chamou mais. Ele ainda sabe?

Corey Tatel e Phillip Ackerman reuniram 457 relatos de estudos sobre habilidades que se perdem sem uso. Metade do que se tinha ganhado no treino se perdia em cerca de 6,5 meses quando se media a exatidão, e em 13 quando se media a rapidez [@tatel2025]. São habilidades de procedimento com parte motora, e lemos o resumo. Já na pesquisa de Jabrayilzade, 76% das pessoas achavam que o conhecimento de um arquivo se perde com o tempo; a mediana das estimativas para perder metade foi de quatro meses, com pouca concordância [@jabrayilzade2022, p. 7]. A primeira é medida em outra coisa. A segunda é opinião sobre a coisa certa. As duas apontam para **meses**, e não para anos.

Há um caso real, contado a Robillard. Uma equipe de quatro pessoas em tempo integral passou, de um dia para o outro, a dedicar oito horas por mês ao mesmo sistema. Ninguém saiu. Os quatro nomes continuaram na folha. Tempos depois, a chefia percebeu que a equipe tinha esquecido informações que nunca chegou a escrever, porque ninguém imaginava precisar [@robillard2021, p. 1297]. É um relato só, sem medida. Ele mostra uma perda que nenhuma conta de saídas registra: **a pessoa ficou, e o conhecimento foi embora**.

Use uma meia-vida $h$, em meses, como rascunho. Depois de $t$ meses sem praticar, sobra a fração $2^{-t/h}$. Para nunca cair abaixo de um nível $\theta$, o intervalo entre práticas precisa obedecer a

$$ t \le h \log_2 \frac{1}{\theta} $$

Com $h = 6{,}5$ e $\theta = 80\%$, dá cerca de dois meses. Com $h = 4$, pouco mais de um.

```svg alt="Duas curvas ao longo de doze meses. A que não pratica desce de 100 para 28 por cento. A que pratica a cada dois meses fica entre 81 e 100 por cento" legenda="Tracejado: Tadeu aprendeu e nunca mais foi chamado. Linha cheia: ele conserta uma falha a cada dois meses. Desenho de um modelo simples, com meia-vida de 6,5 meses; não é medida de nenhuma equipe."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M50 30V200H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50.0 40.0L56.9 44.2L63.8 48.3L70.6 52.3L77.5 56.2L84.4 60.0L91.2 63.7L98.1 67.2L105.0 70.7L105.0 40.0L111.9 44.2L118.8 48.3L125.6 52.3L132.5 56.2L139.4 60.0L146.2 63.7L153.1 67.2L160.0 70.7L160.0 40.0L166.9 44.2L173.8 48.3L180.6 52.3L187.5 56.2L194.4 60.0L201.2 63.7L208.1 67.2L215.0 70.7L215.0 40.0L221.9 44.2L228.8 48.3L235.6 52.3L242.5 56.2L249.4 60.0L256.2 63.7L263.1 67.2L270.0 70.7L270.0 40.0L276.9 44.2L283.8 48.3L290.6 52.3L297.5 56.2L304.4 60.0L311.2 63.7L318.1 67.2L325.0 70.7L325.0 40.0L331.9 44.2L338.8 48.3L345.6 52.3L352.5 56.2L359.4 60.0L366.2 63.7L373.1 67.2L380.0 70.7" fill="none" stroke="#34d399" stroke-width="3.5"/><path d="M50.0 40.0L56.9 44.2L63.8 48.3L70.6 52.3L77.5 56.2L84.4 60.0L91.2 63.7L98.1 67.2L105.0 70.7L111.9 74.1L118.8 77.4L125.6 80.7L132.5 83.8L139.4 86.9L146.2 89.8L153.1 92.7L160.0 95.6L166.9 98.3L173.8 101.0L180.6 103.6L187.5 106.1L194.4 108.6L201.2 111.0L208.1 113.3L215.0 115.6L221.9 117.8L228.8 120.0L235.6 122.1L242.5 124.2L249.4 126.1L256.2 128.1L263.1 130.0L270.0 131.8L276.9 133.6L283.8 135.4L290.6 137.1L297.5 138.7L304.4 140.3L311.2 141.9L318.1 143.4L325.0 144.9L331.9 146.4L338.8 147.8L345.6 149.2L352.5 150.5L359.4 151.8L366.2 153.1L373.1 154.3L380.0 155.5" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="8 5"/><text x="44" y="45" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="216" y="24" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">pratica a cada 2 meses</text><text x="150" y="172" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">não pratica</text><text x="372" y="178" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">28%</text><text x="50.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">0</text><text x="105.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><text x="160.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><text x="215.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><text x="270.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><text x="325.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">10</text><text x="380.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">12</text><text x="216" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">meses</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M50.0 40.0L56.9 44.2L63.8 48.3L70.6 52.3L77.5 56.2L84.4 60.0L91.2 63.7L98.1 67.2L105.0 70.7L105.0 40.0L111.9 44.2L118.8 48.3L125.6 52.3L132.5 56.2L139.4 60.0L146.2 63.7L153.1 67.2L160.0 70.7L160.0 40.0L166.9 44.2L173.8 48.3L180.6 52.3L187.5 56.2L194.4 60.0L201.2 63.7L208.1 67.2L215.0 70.7L215.0 40.0L221.9 44.2L228.8 48.3L235.6 52.3L242.5 56.2L249.4 60.0L256.2 63.7L263.1 67.2L270.0 70.7L270.0 40.0L276.9 44.2L283.8 48.3L290.6 52.3L297.5 56.2L304.4 60.0L311.2 63.7L318.1 67.2L325.0 70.7L325.0 40.0L331.9 44.2L338.8 48.3L345.6 52.3L352.5 56.2L359.4 60.0L366.2 63.7L373.1 67.2L380.0 70.7"/></circle></svg>
```

Agora ligue isso à frequência das falhas. Os exames falham quatro vezes por mês: revezar mantém os dois afiados, de graça. A agenda falha uma vez por mês: revezar dá uma prática a cada dois meses, bem no limite. E um módulo que falha uma vez por ano deixa **as duas** pessoas enferrujadas. Ali não adianta revezar. É preciso ensaio: provocar a falha em um ambiente de teste e pedir a cada uma que resolva.

A regra que fica: **um nome na folha tem data de validade**. Escreva ao lado de cada um quando foi a última vez que consertou sem ajuda.

## O ensaio de uma falha rara, em uma tarde
Ensaio parece coisa de avião. Uma clínica faz o seu com um computador de teste e duas horas. O roteiro é proposta da aula.

1. **Escolha uma falha que já aconteceu.** Inventar desastre rende conversa e ensina pouco. Pegue a última que Noemi resolveu.
2. **Reproduza longe do serviço real.** Uma cópia do sistema, com dados fictícios. Se não houver cópia, esse é o primeiro achado do ensaio.
3. **A segunda pessoa trabalha, e quem sabe fica calada por quinze minutos.** É a regra mais difícil de cumprir. O silêncio mostra o que o registro não diz.
4. **Anote onde ela parou, e não quanto demorou.** O cronômetro transforma o ensaio em prova, e gente em prova esconde dúvida.
5. **Conserte uma coisa no mesmo dia:** uma linha do registro, uma permissão que faltava, um telefone velho.
6. **Escreva a data ao lado do nome.** É ela que renova a validade.

O ensaio falhar é o melhor resultado possível em maio. A mesma falha em agosto teria um animal esperando.

## Seis semanas de passagem, do convite à prova
O roteiro abaixo serve para um módulo e duas pessoas. A ordem importa mais que as durações, que são sugestão da aula.

1. **Conversa com quem sabe, antes de qualquer anúncio.** "O que nesta parte pesa para você? O que gostaria de continuar fazendo? O que ficaria feliz em largar?" O plano muda conforme a resposta.
2. **Acordo com a direção.** Que entrega fica para depois? Sem isso, o ensino vira trabalho extra para quem já tem demais.
3. **Primeira tarde: o mapa.** Quem aprende desenha o que entendeu, e quem sabe corrige. O contrário, quem sabe desenhar e a outra assentir, engana as duas.
4. **Falhas reais, mãos de quem aprende.** Quem sabe fica ao lado e responde a perguntas. Só toca no teclado se o serviço correr perigo.
5. **Cada surpresa vira registro.** Um teste, se for regra. Duas linhas, se for história: "este campo aceita zero porque o laboratório antigo mandava assim".
6. **Uma falha sem ajuda.** Quem sabe só é avisada depois.
7. **Uma ausência de verdade.** Três dias, depois uma semana, sem telefone. O que der errado entra na lista, sem procurar culpada.
8. **Data para praticar de novo.** Pela conta acima, em até dois meses.

O passo 7 tem um precedente curioso. O banco central dos Estados Unidos considera um princípio básico de controle que pessoas em posições sensíveis de um banco fiquem ao menos **duas semanas seguidas** longe das suas tarefas, inclusive do acesso eletrônico, com o trabalho feito por outra pessoa [@sr9637]. O motivo é fraude: muitas dependem da presença contínua de quem frauda. O efeito colateral interessa aqui. Um banco que cumpre isso descobre, todo ano, em condições seguras, o que só uma pessoa sabe fazer.

Use o mecanismo, e não o motivo. Férias sem telefone são o teste mais honesto que existe da segunda chave. Quem as apresenta como suspeita estraga as duas coisas.

# linhas
## Fazer a pergunta de um jeito que dê para responder
"Quem consegue corrigir uma falha aqui sem ajuda?" é uma pergunta boa e delicada. Feita em público, produz duas distorções. Quem é tímido se tira da lista. Quem tem medo de parecer dispensável se põe em tudo.

Três fontes, comparadas, corrigem boa parte disso.

1. **A própria pessoa, em particular.** "Se isto parasse hoje e você estivesse sozinha, o que faria primeiro?" A resposta concreta vale mais que um sim.
2. **Quem trabalha ao lado.** "Se Noemi não atendesse, quem você chamaria?" Quando três pessoas dizem o mesmo segundo nome, ele provavelmente existe.
3. **O histórico, como lembrança.** "Vi que você mexeu nos exames em março. O que foi?" Às vezes foi uma vírgula. Às vezes foi o conserto mais difícil do ano.

O histórico sozinho acerta bastante sobre **quem** e menos sobre **o que aconteceria**. No estudo de Avelino e colegas, 84% das respostas válidas concordaram, ao menos em parte, com as pessoas apontadas como autoras principais. Só 53% concordaram, ao menos em parte, que o projeto teria problemas sem elas [@avelino2016, p. 1]. As equipes contavam com comunidade ativa, documentação e gente pronta para assumir, coisas que o histórico não vê.

Quando as fontes discordarem, não faça média. A discordância é o achado. Se Tadeu diz que sabe a cobrança e ninguém o chamaria, há um conhecimento escondido ou uma confiança a mais, e uma tarde de prática resolve a dúvida.

## A chefia também é uma parte com um nome só
Sônia começou a pergunta pelo próprio nome, e a sala riu. Era a melhor pergunta do dia. Que parte da clínica fica sem ninguém se **ela** sair?

Quem dirige costuma concentrar um tipo de coisa que não aparece em sistema nenhum: aprovar um gasto, falar com o fornecedor, decidir se fecha mais cedo. São decisões, e decisão parada também é serviço parado. A linha da folha fica assim: "Autorizar compra urgente: Sônia. Aguenta esperar: um dia."

A segunda chave, aqui, é uma delegação escrita: quem decide na ausência, até que valor, e o que precisa ser contado depois. Além de proteger o serviço, ela muda o tom da conversa. Uma folha que começa pela direção não parece caça a ninguém. O modo de passar autonomia aos poucos é o assunto de [aula:delegar].

## Sair tem mais de um formato, e cada um pede um preparo
Robillard analisou 41 situações de perda contadas por profissionais e notou que a imagem do atropelamento só descreve um canto do quadro. Ele separa três perguntas [@robillard2021, p. 1295-1297].

- A saída é **súbita ou prevista**? Uma demissão com duas semanas de aviso pode ser súbita para quem fica.
- É **definitiva ou temporária**? Férias e licenças causam efeitos parecidos com os de uma saída.
- É **completa ou parcial**? Quem se aposentou pode atender o telefone. Quem mudou de equipe, dentro da mesma empresa, pode já ter esquecido tudo.

A última observação derruba uma suposição comum. "Ela só trocou de área, está logo ali" não é um plano. O estudo também registra o constrangimento de quem fica: há quem evite procurar uma ex-colega, mesmo podendo.

| Situação | O que funciona | O que não dá tempo |
|---|---|---|
| Férias marcadas | Dupla antes, ensaio de três dias | Nada: há tempo para tudo |
| Licença inesperada | Segunda pessoa já em dia, registro de como manter de pé | Passagem de conhecimento |
| Aposentadoria | Meses de trabalho junto, histórias escritas, visita combinada depois | Recuperar o que ninguém perguntou |
| Troca de equipe | Horas reservadas na nova função, com data para acabar | Contar com a boa vontade |
| Saída em poucos dias | Lista do que só ela faz, com os três itens mais urgentes | Ensinar tudo; escolha |

A tabela é da aula. A licença inesperada merece um cuidado: planeje para "alguém ausente por três meses", sem nunca perguntar ou supor quem, nem por quê. Gravidez, doença e cuidado com a família não entram em planilha de risco. A folha tem nomes em módulos. Não tem motivos.

## A primeira manhã de uma ausência que ninguém esperava
Toda preparação deixa um buraco, e um dia ele aparece às oito da manhã. A pressa empurra para a pior saída, que é ligar para quem está doente. Um roteiro escrito antes ajuda a resistir.

1. **Declare o que fica parado.** "Exames não saem hoje. Voltamos a avisar às onze." Quem espera decide melhor com uma má notícia do que com silêncio.
2. **Reduza ao que não pode esperar.** Três exames urgentes, por telefone e papel. O resto entra na fila.
3. **Procure nesta ordem:** o registro, a segunda pessoa, quem consertou algo parecido, o fornecedor.
4. **Mexa só no que dá para desfazer.** Copie antes. Sem saber por que está assim, não melhore nada.
5. **Se um contato com a pessoa ausente for mesmo inevitável,** ele é decidido por uma só pessoa da direção, com uma única pergunta e a liberdade de não responder. Em licença de saúde, não se liga.
6. **No fim do dia, escreva o que faltou.** Essa lista é o melhor plano de ensino que a clínica vai ter.

O item 5 é o que mais se quebra. Quando dez colegas mandam "só uma dúvida rápida", ninguém sente que incomodou, e a pessoa trabalhou o dia todo.

## O que se perde não é tudo do mesmo tipo
Quando alguém diz "ela sabe tudo", vale perguntar o que há nesse tudo. Cada tipo passa adiante de um jeito.

| O que ela sabe | Exemplo na clínica | Como passa | Custo |
|---|---|---|---|
| Onde está | A senha do laboratório fica no cofre | Cópia, com controle de acesso | Minutos |
| Com quem falar | A pessoa do laboratório que resolve | Apresentar, em uma ligação a três | Uma conversa |
| Como se faz | Reenviar um exame travado | Fazer junto, depois só | Tardes |
| Por que é assim | O campo aceita zero por causa do sistema antigo | Contar a história e escrever duas linhas | Uma conversa, se feita a tempo |
| Quando desconfiar | "Esse erro some sozinho; aquele, nunca" | Muitos casos, com alguém comentando | Meses |

As três primeiras linhas são o que a maioria dos planos cobre. A quarta é a mais barata e a mais esquecida. Entre os relatos de Robillard, um tema inteiro é o de pessoas tentando adivinhar a intenção de quem escreveu o código [@robillard2021, p. 1297-1298]. A quinta não cabe em documento. O aviso não é novo: a distinção entre o que se consegue escrever e o que só se aprende fazendo organiza boa parte dos estudos de gestão do conhecimento, e Robillard a usa como base [@robillard2021, p. 1293].

Comece pelas linhas de cima. Elas resolvem em um dia uma parte da dependência que parecia enorme.

## O registro vale quando alguém de fora o segue
A primeira passada recusou o manual como único plano. Isso não quer dizer que ele não sirva. No estudo de Avelino e colegas, as próprias equipes apontaram a documentação como a prática que mais ajudaria a enfrentar a saída de quem é principal [@avelino2016, p. 8]. No de Robillard, ela aparece quase sempre pelos defeitos: não existe, ninguém acha, está velha, está no formato errado, é geral demais [@robillard2021, p. 1298].

As duas coisas cabem juntas. As pessoas acreditam na documentação boa e convivem com a ruim. Três testes separam uma da outra:

1. **O teste da pessoa de fora.** Entregue o texto a alguém que nunca consertou aquilo e fique em silêncio. Onde ela parar, falta uma linha.
2. **O teste da pergunta.** Pegue as três últimas falhas. O texto responderia a alguma?
3. **O teste da data.** Quem mudou o sistema na semana passada mudou o texto?

A medicina tem uma evidência forte de que o **formato** da passagem importa. Em nove hospitais, residentes de pediatria passaram a usar um roteiro fixo na troca de turno, com treino, observação e apoio para manter o hábito. Em 10.740 internações, os erros médicos caíram 23%, e os danos evitáveis, 30%. A conversa não ficou mais longa: 2,4 minutos por paciente antes, 2,5 depois [@starmer2014]. O estudo compara antes e depois, sem sorteio, e três dos nove hospitais não tiveram queda significativa.

O roteiro sozinho não foi o que se testou. Foi o roteiro com treino e acompanhamento. Um modelo de documento enviado por mensagem não é a mesma intervenção.

## A revisão espalha conhecimento sem marcar reunião
Existe um meio de criar segundas pessoas dentro do trabalho normal: escolher quem revisa cada mudança. O costume é mandar a revisão para a maior especialista. É a escolha que melhor acha defeitos hoje, e a que concentra ainda mais.

Hajari e colegas simularam outra regra em cinco projetos. Quando os arquivos já são conhecidos por mais de uma pessoa, a revisão vai para uma especialista com pouca carga. Quando só uma pessoa os conhece, a revisão vai para **outra**, para que ela aprenda. O resultado simulado: 28% menos arquivos em risco, carga 12% menos concentrada e conhecimento na revisão 3% maior [@hajari2023, p. 1].

É simulação sobre o passado de projetos abertos: supõe que quem revisa aprende, o que depende de como se revisa. A regra é barata para testar na clínica. **Se o módulo tem um nome só, quem revisa é a segunda pessoa, e não a primeira.**

Peter Rigby e colegas estudaram a mesma questão em um navegador e em um projeto da empresa Avaya. Conseguiram indicar a sucessora certa de 34% a 48% das vezes, e ter sucessoras reduziu a perda esperada em até 15% [@rigby2016]. O número é modesto. Serve de freio para quem promete eliminar o risco com uma ferramenta.

## Copiar a chave sem deixar a porta aberta
Há um conflito que o plano de duplas costuma esconder. A segurança quer **menos** gente com acesso. A continuidade quer **mais** gente capaz. Uma senha compartilhada em um papel atende à continuidade e estraga a segurança: ninguém sabe quem entrou, e quem sai leva a senha na memória.

Quatro combinados, proposta da aula, atendem às duas.

- **Acesso com nome próprio.** Tadeu entra como Tadeu. O registro mostra quem fez o quê, e o acesso acaba quando ele muda de função.
- **Permissão no tamanho da tarefa.** Consertar um exame travado não exige poder apagar o cadastro.
- **Um caminho de emergência lacrado.** Uma credencial guardada, que duas pessoas sabem onde está, com aviso automático quando é usada e troca logo depois.
- **Teste do acesso junto com o do conhecimento.** A falha sem ajuda começa pela tela de entrada.

A segunda chave também serve de proteção contra o contrário do esquecimento. Um trabalho que só uma pessoa vê é um trabalho que ninguém confere. A maior parte dos erros é honesta, e uma segunda leitura os pega cedo.

## Escrever regras protege, e onde não protege
Zeynep Ton e Robert Huckman acompanharam 48 meses de entradas e saídas nas lojas de uma grande rede dos Estados Unidos. Em média, mais saídas vinham com margem e atendimento piores. Só que o efeito dependia do modo de gerir. Nas lojas que seguiam com disciplina os procedimentos padronizados, o aumento das saídas não teve efeito negativo. Nas outras, o efeito foi forte [@ton2008].

A conclusão das autorias é cuidadosa: vale para trabalhos que repetem tarefas conhecidas. É um estudo de associação, lido por nós no resumo. Ele ajuda a dividir a clínica em duas. Reenviar um exame travado se repete toda semana, e uma boa página resolve. Descobrir por que os exames travam é trabalho de investigação, e nenhuma página o contém. Padronize o primeiro para liberar gente para o segundo.

Há um preço que a planilha não mostra. O mesmo procedimento que protege a loja da saída de uma pessoa torna essa pessoa mais fácil de trocar. Quem escreve a página sabe disso. A parte sobre o que dá errado volta ao assunto.

## Férias são direito, e isso muda o plano da clínica
O caso começou com um pedido de vinte dias. No Brasil, a lei trata férias como descanso de fato, com remuneração, e permite dividir em até três períodos, um deles com pelo menos catorze dias seguidos, se a pessoa concordar. Férias dadas fora do prazo são pagas em dobro [@clt, art. 129, 134, 137].

E se a pessoa for chamada no meio? Dois casos mostram que depende da prova.

- Em 2018, um tribunal regional condenou uma empresa a pagar em dobro as férias de um ex-empregado. Havia aviso e recibo de férias, e os registros de ponto mostravam que ele tinha trabalhado [@trt6].
- Em 2023, o Tribunal Superior do Trabalho manteve a negativa a uma analista que respondeu dúvidas da substituta por mensagem durante as férias. O tribunal regional tinha entendido que a ajuda era espontânea, sem obrigação, e a corte superior não reexamina provas [@tst2023, p. 2].

O segundo caso é quase o de Noemi. A primeira instância tinha decidido a favor da analista. Leia a situação dela sem pensar em quem ganhou: uma pessoa de férias respondendo dúvidas, uma substituta sem preparo e anos de processo. A segunda chave teria custado menos que tudo isso.

O plano de "plantão pago" da primeira passada, portanto, não é um acerto que a clínica possa fazer sozinha. Antes de combinar qualquer trabalho durante as férias, procure quem cuida do trabalho na área jurídica. Esta aula não é aconselhamento. O assunto continua em [aula:trabalhobr].

# quebre
## Um país esqueceu como se fazia uma peça que já tinha feito
Em 2000, o governo dos Estados Unidos planejou reformar ogivas antigas de submarinos. Uma das peças usava um material de nome público e composição secreta, o Fogbank. Ele tinha sido fabricado nos anos 1980. O órgão de auditoria do Congresso contou, em 2009, o que houve quando foi preciso fabricá-lo outra vez [@gao2009].

O conhecimento tinha se perdido por dois caminhos ao mesmo tempo. Havia poucos registros do processo. E quase todas as pessoas que entendiam da produção tinham se aposentado ou saído. A fábrica também tinha sido desmontada, com exceção de uma instalação-piloto.

O órgão responsável sabia. O risco estava entre os maiores do programa, com um plano de três partes: construir a nova fábrica cedo, praticar na instalação-piloto enquanto isso e pesquisar um material substituto. As três falharam. A fábrica abriu cerca de um ano atrasada. A instalação-piloto perdeu o dinheiro para outros programas, voltou a recebê-lo em 2004 e praticou menos do que o previsto. O substituto só foi levado a sério em 2007. O resultado foram 69 milhões de dólares gastos com o problema e ao menos um ano de atraso [@gao2009].

Três lições cabem em uma clínica.

- **"Já fizemos antes" não quer dizer "sabemos fazer".** Uma avaliação interna de um programa anterior já avisava que essa frase costuma estar errada, segundo a auditoria. O órgão tinha descartado o substituto em 2000, em parte, por confiar nela.
- **O plano existia no papel.** Faltou proteger o tempo de praticar. É o que acontece com a tarde de dupla que some na primeira semana apertada.
- **Quem gerenciava o programa não mandava na obra.** Avisou para cima, e nada mudou. Um risco de conhecimento com dono sem poder continua sem dono.

::: limite O que este caso permite dizer
É um material secreto, com documentos que o público não vê, contado por quem fiscaliza. Parte do atraso veio da obra e de regras de segurança, e não do esquecimento. E há uma questão que o relatório não discute: o mundo ganha ou perde quando se esquece como fazer armas nucleares? Usamos o caso pela mecânica da perda, que é a mesma em um laboratório de exames.
:::

## Quando a perda é estudada em milhares de empresas
Quanto custa ficar sem alguém? A pergunta é difícil, porque pessoas saem de empresas que já vão mal, e aí não se sabe o que causou o quê. Simon Jäger e Jörg Heining usaram o acontecimento que ninguém escolhe. Com registros da Alemanha, compararam cerca de 34 mil empresas pequenas em que uma pessoa morreu de repente com outras parecidas em que isso não aconteceu [@jager2022, p. 1].

É um estudo sobre famílias em luto, e o texto científico não esconde isso. O que ele mostra ajuda quem fica.

As empresas não conseguiram repor a pessoa com uma contratação simples. Passaram a pagar um pouco mais a quem ficou, cerca de 0,6% no ano seguinte, e a segurar mais essas pessoas. O efeito foi positivo para colegas da **mesma** ocupação. Quando quem morreu tinha função especializada ou de chefia, colegas de **outras** ocupações chegaram a perder salário [@jager2022, p. 2]. Pelo modelo dos autores, o custo de repor alguém fica em torno de dois salários anuais, maior onde há pouca gente da mesma profissão na região [@jager2022, p. 2-3].

Duas leituras. A primeira é a que Tadeu precisa ouvir: em uma equipe especializada, o trabalho de cada um depende da presença dos outros, e não só o da pessoa mais visível. A segunda é para a direção: a tarde semanal de dupla parece cara até ser posta ao lado de dois anos de salário. O custo é estimado por um modelo, para empresas pequenas de um país. Use como ordem de grandeza.

## Dois estudos do mesmo assunto, e números que parecem brigar
O que acontece com um projeto quando todas as pessoas principais saem? Guilherme Avelino e colegas olharam 1.932 projetos populares do GitHub. Em 16% isso aconteceu, e 41% desses se recuperaram. Na maioria das recuperações, 86%, uma só pessoa nova assumiu [@avelino2019, p. 1, 5-6]. O estudo faz parte da tese dele na Universidade Federal de Minas Gerais [@avelino2018].

Olivier Nourry e colegas fizeram conta parecida em mais de 36 mil projetos. Acharam 89% com ao menos uma perda completa, e só 27% de recuperação [@nourry2024, p. 1].

```svg alt="Barras de dois estudos. Entre 1.932 projetos populares, 16 por cento perderam as pessoas principais e 41 por cento desses se recuperaram. Entre mais de 36 mil projetos, 89 por cento perderam e 27 por cento se recuperaram" legenda="Azul: perdeu todas as pessoas principais ao menos uma vez. Verde: dos que perderam, quantos se recuperaram. A diferença vem de quem entrou na amostra. Avelino e colegas (2019); Nourry e colegas (2024)."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M20 206H384" stroke="#94a3b8" stroke-width="2"/><rect x="40" y="178.0" width="56" height="28.0" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="68" y="170.0" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">16%</text><rect x="112" y="134.25" width="56" height="71.75" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="140" y="126.25" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">41%</text><rect x="230" y="50.25" width="56" height="155.75" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="258" y="42.25" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">89%</text><rect x="302" y="158.75" width="56" height="47.25" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="330" y="150.75" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">27%</text><text x="104" y="230" font-size="15" fill="#e6edf3" text-anchor="middle">1.932 projetos</text><text x="104" y="250" font-size="15" fill="#e6edf3" text-anchor="middle">populares</text><text x="294" y="230" font-size="15" fill="#e6edf3" text-anchor="middle">mais de 36 mil</text><text x="294" y="250" font-size="15" fill="#e6edf3" text-anchor="middle">projetos</text><rect x="20" y="14" width="14" height="14" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="42" y="26" font-size="15" fill="#6aaeff" text-anchor="start">perdeu</text><rect x="20" y="38" width="14" height="14" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="42" y="50" font-size="15" fill="#34d399" text-anchor="start">recuperou</text></svg>
```

Dezesseis ou oitenta e nove? Os dois podem estar certos. O primeiro escolheu projetos **populares**, que já provaram interessar a alguém. O segundo abriu a porta para uma multidão de projetos, e a maioria deles depende de uma pessoa só. Projetos que perderam gente cedo pareciam ter menos chance de sobreviver [@nourry2024, p. 1].

A lição serve para qualquer número que chegar à mesa de Sônia. "Sessenta e cinco por cento dos projetos dependem de duas pessoas ou menos" é verdade para 133 projetos populares de código aberto, com o corte de metade dos arquivos [@avelino2016, p. 1]. Nenhum desses estudos é sobre clínicas, nem sobre equipes pagas com horário e contrato.

O segundo dado mais útil é o da recuperação. Quase sempre bastou **uma** pessoa. Entre os motivos de quem assumiu, o mais citado foi precisar do projeto [@avelino2019, p. 7]. Quem usa o módulo todo dia tem uma razão para aprendê-lo que nenhuma meta cria.

## Um projeto enorme que ficou menos dependente de quem o criou
Os casos anteriores são de perda. Existe também o caminho inverso, medido ao longo de onze anos. Na tese dele, Avelino acompanhou 56 versões do núcleo do Linux, de 2005 a 2016. Na primeira, uma só pessoa, a que criou o projeto, era autora principal de 45% dos arquivos. Na última, de 10% [@avelino2018, p. 16, 18].

Seria fácil explicar isso pelo crescimento: o projeto ficou maior, e a fatia, menor. A tese confere e descarta essa explicação sozinha. O número absoluto de arquivos daquela pessoa também caiu, em 40%. Outras passaram a cuidar do que era dela, e ela passou a gastar mais tempo conferindo e juntando o trabalho alheio que escrevendo [@avelino2018, p. 16]. A desigualdade continuou grande: o índice de Gini foi de 0,88 para 0,78, em uma escala em que 1 é tudo nas mãos de uma pessoa só [@avelino2018, p. 18].

Quatro coisas nesse caso servem para a clínica.

- **Demorou.** Onze anos, e a concentração ainda é alta. Dois meses de tardes em dupla não desfazem uma década.
- **Quem concentrava mudou de função, e não de importância.** Passou a revisar. Noemi pode gostar mais de ensinar e revisar do que de atender chamado, ou pode odiar a ideia. Pergunte.
- **Os arquivos mudaram de mão, um a um.** Não houve um dia da passagem.
- **O projeto não parou no meio.** A segunda pessoa foi aparecendo enquanto a primeira ainda estava lá, que é o melhor momento para aparecer.

O que não se transporta: aquele projeto tem milhares de contribuidores e empresas pagando muitos deles. A clínica tem três pessoas. E autoria de arquivo, como vimos, é só um rastro de conhecimento.

## O remédio que cansa
Se concentrar é arriscado, por que não girar todo mundo o tempo todo? Porque girar também custa às pessoas.

Ronnie Santos e colegas, da Universidade Federal de Pernambuco e de fora, reuniram respostas de 126 profissionais de 40 empresas. Quanto mais intenso o rodízio entre projetos, **menor** a satisfação e **maior** o esgotamento relatado. Também diminuía a sensação de fazer um trabalho com começo, meio e fim [@santos2019, p. 142-143]. Estudos anteriores do mesmo grupo tinham encontrado ganhos, como variedade e aprendizado, ao lado dos custos [@santos2019, p. 141].

É uma pesquisa de um momento só, com correlação e sem causa. Pode ser que lugares desorganizados girem mais e cansem mais. A leitura prudente é não tratar rodízio como cura. Entre "só Noemi" e "todos em tudo", há um meio que a pesquisa não condena: **uma segunda pessoa por módulo, estável, que pratica de tempos em tempos**.

O custo do ensino também recai sobre alguém. Se Noemi passa três tardes por semana ensinando e continua responsável por tudo, o plano de alívio virou mais uma tarefa. Antes da primeira dupla, a direção precisa responder: o que ela **deixa** de fazer?

## Quando saber sozinha é a única proteção que a pessoa tem
Um relato do estudo de Robillard fala de equipes que protegem o que sabem, porque é o seu ganha-pão [@robillard2021, p. 1295, 1299]. É tentador chamar isso de egoísmo. Vale olhar o que está em jogo.

Emanuele Fossatti e Anelise Mozzato ouviram 32 pessoas em uma universidade do Rio Grande do Sul, entre gente que se aposentava ou já tinha se aposentado, jovens e gestores. Encontraram gosto em ensinar e a percepção, entre jovens, de que saber que o trabalho continua tranquiliza quem sai. Encontraram também resistência dos dois lados: gente que não se abria ao que ouvia e, segundo uma pessoa jovem, veteranos que não passavam adiante por medo de deixar de ser necessários [@fossatti2023, p. 9]. O estudo aponta ainda o preconceito contra a idade e lembra que o aprendizado corre nas duas direções [@fossatti2023, p. 5, 9].

O medo é, às vezes, uma leitura correta. Há empresas que pedem a passagem de conhecimento e demitem em seguida. Quem já viu isso não vai se convencer com um discurso sobre time.

::: debate É justo pedir que alguém ensine o que a torna indispensável?
**Sim.** O serviço atende pessoas que não têm culpa. Um exame parado prejudica um animal e quem cuida dele. Quem é pago para manter o serviço é pago também para que ele não dependa de um corpo só.

**Não assim.** Conhecimento raro é o que permite negociar salário, recusar abuso e ser ouvida. Pedir que alguém o entregue, sem nada em troca, aumenta o poder de quem já manda.

**Onde a aula fica.** O pedido é justo quando vem com três coisas, ditas antes: o que a pessoa ganha (tempo, alívio, nova função, reconhecimento na avaliação e no salário), o que ela pode parar de fazer e a garantia, por escrito, de que o plano não é preparação para dispensá-la. Se a direção não puder escrever a terceira, a pessoa tem o direito de saber por quê.
:::

O reconhecimento não pode ficar para depois. Muitas avaliações premiam quem resolveu, e não quem ensinou outra pessoa a resolver. Se ensinar não conta, a concentração é o que a empresa está pagando para ter.

## Quando a folha de nomes vira arma
A folha de Sônia tem quatro linhas e mora na parede da sala. Imagine a mesma ideia em um sistema que atualiza sozinho, com foto, percentual de alterações e uma cor por pessoa. Cada passo parece uma melhoria. No fim, há um placar de gente.

A pesquisa deixa esse caminho aberto: na consulta de Jabrayilzade, 61% disseram querer que a ferramenta mostrasse os nomes de quem é principal [@jabrayilzade2022, p. 7]. Para saber quem ensinar, o nome é necessário. Para outros fins, faz estrago.

- **Com nome "demais" em vermelho,** a pessoa parece um problema a eliminar.
- **Com nome de menos,** alguém parece dispensável. Quem testa, atende e revisa quase não aparece no histórico.
- **Na hora de um corte,** a folha responde a uma pergunta que ninguém prometeu fazer.
- **Em uma licença,** a coluna vazia vira cobrança.

Três limites, para combinar antes de escrever o primeiro nome: a folha é da equipe, que decide quem a vê; ela não entra em avaliação nem em decisão de dispensa; e nela não se escreve motivo de ausência. São nomes de pessoas em um registro de trabalho, e as regras de [aula:dadospessoastime] valem aqui. O cuidado geral com medidas de gente está em [aula:metricaspessoas].

## Quando a pessoa-chave trabalha para outra empresa
Às vezes o único nome da linha nem está na folha de pagamento. É a prestadora que instalou o sistema, ou o técnico que "sempre atende". O risco é o mesmo, com uma diferença: a clínica não pode reservar a tarde dele.

Em uma contratação federal de tecnologia examinada por Soares Netto, a lista original de riscos tinha seis itens. Com um roteiro de perguntas, a mesma equipe acrescentou outros, e entre eles estavam a perda do domínio do conhecimento do negócio e a perda de controle da informação quando profissionais são trocados [@soares2013, p. 118]. Os dois são sobre gente, e ninguém os tinha citado de memória.

O preparo entra no contrato, antes da assinatura: quem da casa acompanha cada conserto, em que formato o registro é entregue, quantas horas de passagem existem na saída e quem confere. Pagar para alguém consertar e não aprender nada com isso é uma escolha, e tem preço no dia da troca. As cláusulas estão em [aula:clausulas], e a saída, em [aula:saida].

A mesma lógica vale para quem chega. Contratar uma pessoa nova é a primeira ideia de muita direção, e a primeira passada a recusou por um motivo que vale repetir: quem ensinaria a nova pessoa é a própria Noemi. Durante alguns meses, a contratação **aumenta** a carga de quem já tem demais. Ela funciona quando vem depois de um registro mínimo e com tarefas que a nova pessoa possa fazer sozinha desde a primeira semana.

## Dois jeitos de falhar fazendo tudo certo
**Dois nomes que são um.** Tadeu "ajudou" nos exames nove tardes. Em cada dúvida, perguntou a Noemi, e ela respondeu na hora. A folha ganhou o nome dele. Na primeira falha sem ela, ele descobre que aprendeu a perguntar. O teste da falha sem ajuda existe para isso.

**A segunda chave que ninguém pode usar.** Lia sabe consertar a agenda e não tem permissão no sistema, ou não tem autonomia para decidir às dez da noite. O conhecimento foi copiado, e o poder, não. Peça à segunda pessoa que faça tudo sozinha uma vez, incluindo entrar no sistema e avisar os clientes.

## Quando não usar
- **O módulo vai ser desligado.** Escreva o necessário para operar até lá.
- **O serviço aguenta esperar.** Se o relatório pode atrasar um mês, um nome só é uma escolha razoável. Anote que foi escolha.
- **A equipe tem duas pessoas.** Dois nomes em tudo esgota as duas. Procure fora: outra equipe, uma prestadora, um serviço pronto.
- **O problema é outro.** Se todos querem sair, a segunda chave dura pouco. Comece por [aula:burnout].
- **A atividade exige habilitação.** Quem assina um laudo precisa poder assinar. Ensinar a tarefa não transfere a responsabilidade legal.

# agora
## Exercícios, da folha ao caso

::: exercicio 1. Conte de dois modos
Uma biblioteca tem cinco partes. Catálogo: Ivo. Empréstimo: Ivo e Rosa. Site: Rosa e Davi. Multas: Davi. Acervo raro: Celeste. (i) Quantas partes têm um nome só? (ii) Qual é o menor grupo cuja saída deixa mais da metade sem ninguém? (iii) O que o número de (ii) esconde?
:::

::: solucao
(i) Três: catálogo, multas e acervo raro. (ii) Mais da metade de cinco são três partes. Nenhuma pessoa sozinha derruba mais de uma. Duas pessoas: Ivo e Rosa derrubam catálogo e empréstimo, duas partes; Rosa e Davi, site e multas; Ivo e Davi, catálogo e multas. Com Celeste, some uma: Ivo e Celeste, duas. Nenhuma dupla chega a três. Com três pessoas, Ivo, Davi e Celeste derrubam catálogo, multas e acervo raro. O número é três.

(iii) "Três pessoas podem sair" parece tranquilo, e três partes dependem de uma pessoa cada. O índice olha o conjunto. A biblioteca precisa das linhas.
:::

::: exercicio 2. A próxima dupla
Use $w\,a^n(1-a)$ com $a = 0{,}2$. Módulo A: 6 falhas por mês e duas pessoas. Módulo B: 2 falhas e uma pessoa. Módulo C: 1 falha e uma pessoa. (i) Qual recebe a primeira dupla? (ii) E a segunda? (iii) O que mudaria se A atendesse emergências?
:::

::: solucao
(i) A: $6 \times 0{,}04 \times 0{,}8 = 0{,}192$. B: $2 \times 0{,}2 \times 0{,}8 = 0{,}32$. C: $0{,}16$. A primeira vai para B. (ii) B passa a ter duas pessoas, e o ganho seguinte cai para $2 \times 0{,}04 \times 0{,}8 = 0{,}064$. O maior agora é A, com 0,192. (iii) O peso deixa de ser a contagem de falhas e passa a incluir o dano de cada uma. Se uma falha em A valer dez das outras, o ganho dela vira 1,92, e A passa na frente. A fórmula não decide o peso. Quem decide é quem conhece a consequência.
:::

::: exercicio 3. O piso
Uma equipe de quatro pessoas divide o mesmo escritório. A chance de todas faltarem juntas, por falta de energia ou transporte, é de 3%. Cada uma falta 10% dos dias por conta própria. Calcule a chance de um módulo conhecido por duas e por quatro delas ficar sem ninguém. O que você faria depois da segunda?
:::

::: solucao
Duas: $0{,}03 + 0{,}97 \times 0{,}01 = 0{,}0397$, perto de 4%. Quatro: $0{,}03 + 0{,}97 \times 0{,}0001 \approx 0{,}0301$. Dobrar as pessoas tirou menos de um ponto. Depois da segunda, o melhor gasto é quebrar o que elas têm em comum: acesso de fora do escritório, uma terceira pessoa em outro lugar, ou um registro que outra equipe consiga seguir.
:::

::: exercicio 4. A validade do nome
Com meia-vida de quatro meses e a meta de manter pelo menos 70% do que se aprendeu, de quanto em quanto tempo a segunda pessoa precisa praticar? O módulo falha a cada três meses. Revezar resolve?
:::

::: solucao
$t \le 4 \times \log_2(1/0{,}7) \approx 4 \times 0{,}515 = 2{,}06$ meses. Com uma falha a cada três meses, revezar daria a cada pessoa uma prática a cada seis. Nem uma pessoa sozinha, atendendo todas, ficaria dentro da meta. É preciso ensaio a cada dois meses, com uma falha provocada em ambiente de teste. Guarde o aviso: a meia-vida é um palpite. Se no ensaio a pessoa resolver com folga, alongue o intervalo.
:::

::: exercicio 5. Que tipo de saída?
Para cada caso, diga se é súbita ou prevista, definitiva ou temporária, completa ou parcial, e o que ainda dá tempo de fazer: (a) férias em seis semanas; (b) transferência para outra área na segunda-feira; (c) aposentadoria em um ano; (d) licença que começou hoje.
:::

::: solucao
(a) Prevista, temporária e, se houver respeito, completa. Dá tempo de dupla e ensaio. (b) Súbita, definitiva e parcial no papel. Combine horas por semana, com data para acabar, antes que a nova área ocupe tudo. (c) Prevista, definitiva, talvez parcial depois. Dá tempo de tudo, e por isso costuma ser adiada: marque a primeira tarde agora. (d) Súbita, temporária, completa. Não há passagem a fazer. Não ligue. Use o que existe, reduza o serviço ao essencial e anote o que faltou para a próxima vez.
:::

::: exercicio 6. Reescreva o e-mail
"Pessoal, dependemos demais da Noemi e isso é um risco. Noemi, documente tudo até sexta." Escreva outra versão, com no máximo seis frases.
:::

::: solucao
Uma versão possível: "Agenda e exames têm uma pessoa só, porque nunca combinamos uma segunda. Isso é falha nossa, da direção. Conversei com a Noemi, e ela prefere começar pelos exames. A partir de terça, Tadeu conserta, com ela ao lado, três tardes por semana. A entrega do relatório novo passa para setembro para abrir esse tempo. Em agosto, a Noemi viaja sem telefone."

O que mudou: a causa saiu da pessoa; ela foi ouvida antes; o tempo tem de onde sair; há um resultado que se pode conferir. "Documente tudo até sexta" pede o impossível a quem já tem demais.
:::

::: exercicio 7. O texto passou no teste?
Um registro diz: "Se o exame travar, reiniciar o serviço e verificar." Aponte três coisas que uma pessoa de fora perguntaria e reescreva em até quatro linhas.
:::

::: solucao
Que serviço, e onde? Verificar o quê? E se travar de novo? Uma versão: "Sinal: o exame fica em 'enviando' por mais de dez minutos. No servidor da recepção, reinicie 'envio-lab' (senha no cofre, item 12). Confira se o próximo exame sai em até um minuto. Se travar de novo, não reinicie outra vez: ligue para o laboratório, ramal 4, porque o arquivo pode estar duplicado." Os nomes são inventados. A última frase é a que vale mais, porque guarda o que só a experiência ensinou.
:::

## Um caso de qualificação: o transplante e a planilha
::: exercicio 8. O caso
Um hospital público fictício usa um sistema próprio para avisar as equipes quando surge um órgão para transplante. O aviso precisa sair em até 15 minutos, a qualquer hora. Três documentos chegaram à diretora.

**O painel da informática:** "Quantas pessoas podem sair: 3. Verde." A conta usou o histórico de alterações, com corte em metade dos arquivos.

**Uma carta de Aline,** que mantém o sistema há 14 anos. Ela vai se aposentar em sete meses. Diz que o módulo de aviso é só dela; que tentou ensinar duas pessoas, e as duas foram remanejadas; que atende chamados nas férias desde 2019; e que "não quer virar o problema de ninguém".

**Uma proposta de consultoria:** seis semanas de gravações com Aline, um manual e um assistente de IA treinado no código. A frase final: "a dependência será eliminada".

Fatos adicionais. O módulo de aviso falhou duas vezes nos últimos doze meses; nas duas, Aline resolveu de casa, em menos de dez minutos. Há dois profissionais disponíveis, Bento e Joana, com meio período cada. O sindicato perguntou se a folha de nomes será usada na próxima avaliação. Não há dinheiro para contratar antes do ano que vem.

Escreva a resposta à diretora, em até duas páginas: (1) o que o verde significa; (2) o tamanho do risco; (3) o que há de bom e de ruim na proposta; (4) um plano de sete meses, com provas; (5) o que dizer a Aline e ao sindicato; (6) o que faria você mudar de plano.
:::

::: solucao Uma resposta defensável, comentada
**(1) O verde.** Diz que seria preciso perder três pessoas para metade dos arquivos ficar sem autora. Não diz nada sobre o módulo de aviso, que tem um nome. Troco o painel por uma folha com uma linha por módulo, o tempo que cada um aguenta esperar e a data do último conserto de cada pessoa.

**(2) O risco.** O serviço aguenta 15 minutos. A segunda pessoa precisa estar pronta, e não "disponível para aprender". Duas falhas por ano parecem pouco, e aqui o peso é uma vida que espera. Há também um risco presente: Aline atende nas férias desde 2019. Isso para agora, com escala combinada, e a área jurídica precisa olhar o que passou.

**(3) A proposta.** As gravações guardam histórias, e isso tem valor antes da saída. O defeito é o formato: assistir dá confiança, e pouca habilidade [@kardas2018]. O assistente de IA pode ajudar a achar um trecho; ninguém mostrou que ele conserta às três da manhã. "Eliminada" é promessa que nenhum estudo sustenta. Aceito duas semanas de conversas gravadas, conduzidas por quem vai aprender, e recuso o resto.

**(4) O plano.** *Mês 1:* Aline, Bento e Joana desenham o módulo; acessos conferidos; ela para de atender sozinha. *Meses 2 e 3:* uma falha provocada por semana em ambiente de teste, com as mãos de Bento ou Joana. Duas falhas reais por ano não ensinam ninguém. *Mês 4:* Aline tira duas semanas, sem telefone, com o fornecedor do hospital em alerta; é a primeira prova. *Mês 5:* conserto do que falhou na prova, e um caminho manual, no papel, para avisar as equipes se o sistema cair. *Meses 6 e 7:* Bento e Joana atendem; Aline só observa. *Depois:* ensaio a cada dois meses, sem data para acabar. O preço: nenhuma função nova no sistema por sete meses. Digo isso na primeira página.

**(5) As conversas.** A Aline: obrigado, com nome e em público; o pedido de ajuda dela foi feito duas vezes e perdido por nós; o que ela gostaria de deixar feito? Se quiser continuar como consultora, isso se combina com contrato e com regra de serviço público, conferida por quem entende. Ao sindicato: a folha é da equipe, não entra em avaliação, e isso será escrito e assinado antes do primeiro nome.

**(6) O que mudaria o plano.** Se, no fim do mês 3, nenhuma das duas pessoas resolver sozinha, o caminho manual sobe para prioridade um e procuro ajuda de outro hospital. Se Bento ou Joana forem remanejados, volto à diretora no mesmo dia, porque isso já aconteceu duas vezes.

**Critérios de correção.** Excelente: vê que o índice esconde o módulo; percebe que falhas raras exigem ensaio; faz do caminho manual uma rede para o caso em que todos faltem; trata Aline como parte da decisão; protege as pessoas do uso da folha; nomeia o preço. Bom: monta duplas com prova e interrompe os chamados nas férias. Insuficiente: aceita o painel; aceita o manual como solução; ou pede que Aline adie a aposentadoria. Uma resposta que recomende trocar o sistema por um pronto também é defensável, se explicar como o hospital atravessa os sete meses.
:::

## Uma folha para começar amanhã
| Parte | Aguenta esperar | Quem conserta sem ajuda | Último conserto | Próximo passo |
|---|---|---|---|---|
| Exames | 2 horas | Noemi | 12 de maio | Tadeu conserta a próxima, Noemi ao lado |
| Agenda | 1 dia | Noemi | 3 de abril | Lia conserta a próxima |
| Cobrança | 3 dias | Noemi e Tadeu | 20 de maio; 8 de janeiro | Tadeu pratica em junho |
| Estoque | 1 semana | Tadeu e Lia | 2 de março; 15 de maio | Nada por agora |

Cinco colunas, uma folha. Repare em Tadeu na cobrança: o nome está lá, e o último conserto dele foi em janeiro. O caso é fictício.

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Entre quem recebe uma explicação gravada e quem conserta com ajuda, quem consegue resolver a falha sozinho duas semanas depois?

**Método.** Quarenta estudantes, sorteados em dois grupos, com o mesmo sistema pequeno e a mesma hora de estudo. Um grupo assiste a uma gravação de alguém consertando três falhas e pode repetir. O outro conserta as três, com alguém ao lado. Antes de sair, cada pessoa diz a chance que dá a si de resolver sozinha. Duas semanas depois, todos recebem uma falha nova do mesmo tipo.

**Medida.** Resolveu ou não, em quanto tempo, e a distância entre a confiança declarada e o resultado.

**Ameaças.** O grupo da prática recebe atenção de uma pessoa, e o da gravação, não: parte do efeito pode ser companhia. Duas semanas são curtas para um conhecimento que precisa durar meses. Estudantes não têm a pressão de um serviço parado. Com 20 por grupo, só uma diferença grande aparece.

**O que seria uma surpresa.** Se a gravação empatar em resultado e custar metade do tempo, o conselho principal desta aula perde força para tarefas curtas, e valeria testar em tarefas longas antes de insistir.

# lembrar
## O que está firme, o que é razoável e o que falta medir
- **Firme, dentro do modelo:** o segundo nome vale muito mais que o terceiro; ausências em comum criam um piso; o número único por projeto pode esconder a parte crítica.
- **Medido, em contextos específicos:** muitos projetos abertos dependem de uma ou duas pessoas; repor alguém especializado custa caro em pequenas empresas alemãs; passagem de turno com roteiro, treino e acompanhamento veio junto com menos erros em hospitais.
- **Razoável, por analogia:** habilidade sem uso se perde em meses; assistir dá mais confiança que capacidade.
- **Inferência desta aula:** registrar a data do último conserto ao lado do nome; ensaiar falhas raras; tratar férias como a melhor prova.
- **Não encontrado nesta busca:** um experimento, em equipes pagas, que compare planos de segunda pessoa e meça se o serviço parou menos.

## O debate de fundo: pessoas insubstituíveis existem?
**Existem, e fingir que não custa caro.** O estudo alemão mostra que empresas não trocam uma pessoa especializada como se troca uma peça. Quem trata gente como intercambiável paga depois, em dinheiro e em confiança.

**Ninguém deveria ser, no trabalho.** Um serviço que para porque alguém adoeceu foi mal desenhado. E ser insubstituível pesa: não se tira férias, não se muda de função, não se envelhece em paz.

**As duas frases cabem juntas.** A pessoa é insubstituível. A **tarefa** não deveria ser. Quando Noemi viaja, a clínica continua, e ela faz falta do jeito certo: na conversa do café, na ideia que só ela teria, e não na tela travada.

## Três perguntas abertas
::: aberto Quanto conhecimento sobra quando a máquina escreve o código?
Cury e Avelino mostraram que as contas de autoria mudam sob várias suposições e avisam que essas medidas podem ficar menos confiáveis [@cury2025, p. 1]. Falta medir a perda em pessoas, e não supô-la. **Pergunta:** quem aceitou código gerado consegue consertá-lo sem ajuda um mês depois? **Método:** pares de tarefas, uma escrita e uma gerada, pela mesma pessoa, com falha plantada. **Ameaça:** quem gera mais também entrega mais, e o tempo economizado pode ser gasto entendendo ou não.
:::

::: aberto Qual das contas acerta quem é principal?
Mívian Ferreira, em dissertação na UFMG, comparou três algoritmos com as respostas de equipes de 35 projetos abertos. O melhor deles apontou as pessoas certas em 68% dos sistemas, e ela sugeriu levar em conta a importância de cada parte [@ferreira2017, p. 61-62]. Uma ressalva: o algoritmo vencedor nasceu no mesmo grupo de pesquisa. Dez anos de propostas não produziram uma medida aceita por todos, e Piccolo e colegas ainda precisaram separar os dois sentidos da ideia [@piccolo2026, p. 1]. **Pergunta:** alguma dessas medidas prevê atrasos melhor que perguntar à equipe? **Dado:** férias marcadas, que são ausências com data conhecida, em empresas que aceitem participar. **Ameaça:** equipes que se preparam para as férias escondem o efeito, e isso já seria uma boa notícia.
:::

::: aberto Qual é a troca justa para quem ensina?
Fossatti e Mozzato encontraram gosto em ensinar e medo na mesma universidade [@fossatti2023]. **Pergunta:** o que muda a disposição de ensinar: tempo reservado, reconhecimento, segurança de continuar? **Método:** acompanhar equipes que mudem uma dessas três coisas de cada vez. **Ameaça ética:** quem participa não pode ficar pior por ter contado o que teme.
:::

## O que faria esta aula mudar de conselho
- Um estudo com equipes pagas mostrando que documentação testada, sozinha, segura o serviço tão bem quanto a dupla.
- Evidência de que manter segundas pessoas custa, em cansaço ou qualidade, mais do que as paradas que evita.
- Uma medida confiável de "consegue consertar sem ajuda" que dispense a prova real.

## Para a segunda-feira
1. Escolha a parte que menos aguenta esperar. Pergunte à equipe quem a conserta hoje, sem ajuda, e quando foi a última vez.
2. Se houver um nome só, converse com essa pessoa **antes** de qualquer plano. Comece por "o que pesa para você aqui?".
3. Na próxima falha, troque as mãos: quem não sabe conserta, quem sabe olha.
4. Mande a próxima revisão dessa parte para a segunda pessoa.
5. Marque uma ausência curta e de verdade. Três dias, sem telefone.
6. Quando der certo, agradeça às duas em voz alta: a quem aprendeu e a quem ensinou.
