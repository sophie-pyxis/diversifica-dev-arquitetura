# ideia
## O registro é três coisas ao mesmo tempo, e elas brigam
A primeira passada pediu quatro campos: ação, pessoa, data e próxima revisão. Com eles, a lista vira algo que se cobra. Falta dizer o que um registro **é**, porque boa parte dos registros que ninguém usa nasceu de uma confusão sobre isso.

O governo dos Estados Unidos o define como um repositório de informação sobre riscos, que inclui o que se entende deles ao longo do tempo. O NIST, instituto de padrões do país, acrescenta que ele é também um meio formal de comunicação [@nist8286, p. 1]. A primeira metade descreve um **arquivo**. A segunda descreve uma **conversa**. A aula acrescenta uma terceira, que aparece sempre que há nome e data: uma **promessa**.

| Função | Pergunta que responde | Quem usa | O que a estraga |
|---|---|---|---|
| Memória | O que sabíamos, e quando? | Quem chega depois, quem investiga | Apagar o passado ao atualizar |
| Conversa | O que precisa de atenção agora? | Quem decide | Cem linhas na mesma tela |
| Promessa | Quem fará o quê, até quando? | Quem responde pela ação | Dono coletivo e verbo vago |

As três pedem formas opostas. A memória quer guardar tudo. A conversa quer mostrar pouco. A promessa quer mudar toda semana. Uma planilha única tenta as três e costuma terminar boa só na primeira: um arquivo completo que ninguém abre. Quando alguém reclama que "o registro não funciona", pergunte qual das três funções está faltando. O conserto é diferente em cada caso.

::: definicao Registro de riscos, nesta aula
Um conjunto de linhas, uma por risco, em que cada linha guarda o que se sabe, o que foi decidido e quem prometeu o quê, com data. O conjunto conserva a história de cada linha e oferece recortes curtos para quem precisa decidir.
:::

A primeira função tem um nome bonito em um documento da defesa britânica. O registro de perigos de um avião deveria oferecer uma **memória corporativa** dos perigos, dos riscos associados e do que se fez a respeito, para quem gerencia e, potencialmente, para quem opera [@nimrod2009, p. 178]. Guarde a palavra "opera". O caso real desta aula mostra o que acontece quando quem opera não fica sabendo que a memória existe.

## Os guias pedem campos, e os registros reais têm outros
O modelo do NIST tem doze campos: identificador, prioridade, descrição, categoria, chance, impacto, exposição, tipo de resposta, custo da resposta, descrição da resposta, dono e situação [@nist8286, p. 12-13]. O próprio documento avisa que cada organização pode usar mais ou menos.

Leia a lista com a primeira passada na mão. Há dono. Há resposta. **Não há prazo nem data de revisão.** Eles podem morar em outro sistema, e o guia admite isso. Quem copia o modelo sem perceber cria um registro que sabe quem e não sabe quando.

A pesquisa sobre registros de verdade é pequena. Juris Uzulāns, da Universidade da Letônia, procurou na internet, em 2013, registros de projetos abertos ao público. Analisou 30 e comparou os nomes das colunas com as definições de risco de dois manuais. Quase nada coincidiu, com duas exceções: probabilidade e impacto [@uzulans2016, p. 43-45]. As pessoas anotam a nota do risco e raramente dão nome de coluna ao resto que os manuais descrevem.

::: limite O que esse estudo permite dizer
O autor viu nomes de colunas, e não o conteúdo delas, e diz isso. A escolha veio dos primeiros resultados de uma busca, sem sorteio. Há também uma conta para refazer: o texto informa que 24 dos 30 registros tinham algo parecido com "impacto" e escreve 72%. Vinte e quatro em trinta são 80%. A conclusão qualitativa resiste. O número, não.
:::

## No Brasil, o dono é regra, e no trabalho o registro é obrigação
No Executivo federal, a instrução conjunta de 2016 vai além do que muitos guias pedem. Cada risco mapeado e avaliado deve estar associado a um **agente responsável formalmente identificado**. E esse agente deve ser o gestor com **alçada suficiente** para orientar e acompanhar as ações [@incgu2016, art. 20]. Duas exigências em uma frase: ter nome e ter poder.

A segunda é a que mais falta. Iara é dona do risco de dados expostos. A correção depende de um contrato que só a diretora assina. Iara responde por algo que não pode resolver. O registro parece completo e guarda uma injustiça.

Nas empresas, a norma de riscos ocupacionais obriga a ter um programa com, no mínimo, dois documentos: um **inventário de riscos** e um **plano de ação** [@nr1, item 1.5.7.1]. O inventário descreve perigos, possíveis lesões e grupos expostos. O plano tem cronograma, com responsáveis, formas de acompanhamento e aferição de resultados [@nr1, item 1.5.5.2.2]. O histórico das atualizações deve ser guardado por pelo menos 20 anos [@nr1, item 1.5.7.3.3.1]. Os documentos ficam disponíveis aos trabalhadores interessados e aos sindicatos.

Repare no desenho. A norma separou o que esta aula chamou de memória (o inventário, com vinte anos de história) do que chamou de promessa (o plano, com responsável e prazo). É uma boa ideia mesmo onde a lei não manda. Para saber o que se aplica à sua organização, procure a segurança do trabalho e o jurídico.

## Seis listas parecidas que não devem virar uma só
| Lista | O que guarda | Quando uma linha sai |
|---|---|---|
| Registro de riscos | O que pode acontecer | O risco mudou com evidência, passou ou foi aceito com prazo |
| Lista de problemas | O que já aconteceu | O conserto foi conferido |
| Lista de tarefas | O que alguém vai fazer | A tarefa foi feita |
| Registro de decisões | O que se escolheu e por quê | Nunca; uma decisão nova substitui a antiga |
| Lista de premissas | O que se supõe sem prova | A suposição foi confirmada ou caiu |
| Lista de controles | O que já protege todo dia | O controle foi retirado de propósito |

A fronteira com a lista de **tarefas** causa o estrago mais comum, o da parte sobre o que dá errado: a tarefa termina, e o risco é fechado junto. A fronteira com a lista de **controles** é menos conhecida. Quando uma ação termina bem, ela costuma virar um controle: o teste passa a rodar toda semana. Se ninguém o anota em algum lugar, em um ano ele para de rodar, e o risco volta sem fazer barulho. Decisões têm aula própria em [aula:adr], e o modo de escrever o risco em três partes está em [aula:risco].

## Uma ferramenta de projeto que virou prova de boa conduta
O registro de projeto é antigo e muito difundido. Fran Ackermann e colegas o descrevem, citando Terry Williams, como o instrumento administrativo mais comum para identificar riscos, avaliá-los e dar dono a eles [@ackermann2014, p. 3].

O uso mudou de sentido quando saiu do projeto. Michael Power mostra como o controle interno, antes um assunto privado e modesto das organizações, virou base de governança, de regulação e de prestação de contas a quem está de fora [@power2004, p. 3-4]. O registro foi junto. Ele nasceu para ajudar a equipe a agir. Passou a servir também para mostrar que a equipe agiu.

Os dois usos convivem mal na mesma folha. Quem escreve para agir anota dúvidas, erros e nomes de coisas que não funcionam. Quem escreve para ser auditado anota o que fica bem. O leitor imaginado muda a frase antes que ela chegue ao papel.

# imagine
## O que o bilhete da geladeira mostra e o que ele esconde
**Onde acerta.** "Alguém compre leite" não chama ninguém. "Davi, hoje, até as 18h" chama uma pessoa em um momento. O bilhete não dá mais informação sobre o leite. Dá informação sobre a promessa.

**Onde engana.** Na casa, quem lê o bilhete é quem mora nela, e todos passam pela geladeira. Em uma organização, o registro fica em uma pasta que ninguém atravessa no caminho do café. Um nome escrito onde o dono não olha é um nome sem dono. E Davi pode comprar leite com o dinheiro que tem no bolso. O dono de um risco, muitas vezes, precisa pedir verba, pessoa ou autorização.

**O que esconde.** O bilhete tem um item. Com quarenta bilhetes na porta, ninguém lê nenhum, e o do leite some no meio. A geladeira também não guarda o passado: quando o leite chega, o bilhete vai para o lixo, e na semana seguinte ninguém sabe que faltou leite três vezes no mês. A repetição era a informação mais importante.

# preveja
## Boa intenção não prevê ação tão bem quanto parece
Ao ler "Iara vai cuidar disso", quase todo mundo prevê que será feito. A psicologia mediu a distância entre intenção e ação. Peter Gollwitzer e Paschal Sheeran reúnem os números: em uma revisão sobre comportamentos de saúde, as pessoas transformaram boas intenções em ação em 53% das vezes. Quando experimentos conseguiram fortalecer a intenção, o comportamento mudou pouco, com efeito de pequeno a médio [@gollwitzer2008, p. 2-3].

O que ajuda é um tipo específico de plano: "se a situação X ocorrer, então farei Y". Ele liga a ação a um momento que a pessoa vai reconhecer. Na metanálise dos mesmos autores, com 94 testes independentes, o efeito sobre alcançar a meta foi de médio a grande, $d = 0{,}65$ [@gollwitzer2006]. Em palavras: escolha ao acaso uma pessoa com plano e uma sem. A primeira foi mais longe em cerca de 68% dos pares. A conversão é da aula e supõe curvas em forma de sino, com a mesma largura.

::: limite Do consultório para a reunião
Esses estudos tratam de pessoas com metas próprias, e muitos são de saúde. Uma ação de registro depende de outras pessoas, de verba e de prioridade. O efeito pode ser menor. Não encontramos, nesta busca, um estudo que o tenha medido em registros de risco.
:::

A aplicação cabe em uma mudança de frase:

| Como se escreve | Como o plano se-então escreveria |
|---|---|
| "Monitorar o fornecedor." | "Toda segunda, às 9h, se a entrega de sexta não chegou, Davi liga e registra o motivo." |
| "Avaliar plano B." | "Se o teste do dia 18 falhar, Iara propõe a abertura por bairro no mesmo dia." |
| "Escalar se necessário." | "Se a assinatura não sair até sexta, Davi leva o caso à diretora na segunda." |

O verbo "monitorar" merece desconfiança. Ele descreve um olhar e não diz o que o olhar muda.

## A medida fácil ganha da medida que funciona
Quem prevê o conteúdo de uma coluna de ações costuma imaginar consertos no sistema. Os estudos mostram outra coisa.

Annelieke Kok leu nove registros de obras públicas holandesas e codificou 251 medidas de resposta. A mais frequente foi melhorar a colaboração e a comunicação com as partes interessadas: 41 vezes, ou 16%. "Esperar e monitorar" apareceu 14 vezes [@kok2026, p. 67 e 72]. Kok perguntou o motivo a três profissionais que usam esses registros todos os dias. A resposta foi franca: são medidas padrão, pouco específicas, que se incluem sem esforço e se acompanham sem dificuldade [@kok2026, p. 44].

Na saúde, onde a falta de efeito mata, o padrão se repete e foi contado. Uma equipe revisou todas as investigações de eventos graves dos 43 hospitais e institutos públicos de Hong Kong em dois anos: 214 relatórios, 760 recomendações. Classificadas pela força, 2% eram fortes, 15% médias e 82% fracas. Treinamento e educação, sozinhos, foram 61% [@kwok2020]. No estado de Vitória, na Austrália, outra equipe examinou 227 investigações, com 1.137 recomendações: 8% fortes, 44% médias, 48% fracas. Em 72% das investigações não havia nenhuma recomendação forte [@hibbert2018].

O que é "forte"? As duas equipes usaram uma escala dos hospitais de veteranos dos Estados Unidos, que coloca no topo as ações que não dependem de alguém lembrar.

| Força | Exemplo na saúde | Exemplo na matrícula |
|---|---|---|
| Forte | Conector que não encaixa no lugar errado | A tela não aceita endereço fora do município |
| Média | Lista de conferência, reduzir distrações | Outra pessoa confere uma amostra |
| Fraca | Treinar, avisar, escrever nova regra | Cartaz: "confira o endereço" |

::: limite A escala mede a intenção da ação, e não o resultado
Ela é uma régua de especialistas. Os autores de Hong Kong dizem que olharam a força das recomendações, e não o andamento nem os efeitos delas [@kwok2020]. Uma ação "forte" pode ser mal feita. Uma "fraca" pode ser a única possível nesta semana. Use a escala para perguntar "não há nada mais acima?", e não para dar nota a quem escreveu.
:::

## Lista longa parece cuidado
Mostre a alguém dois registros do mesmo projeto, um com 12 linhas e outro com 90, e pergunte qual equipe é mais cuidadosa. A previsão natural é a segunda. Pode ser. Também pode ser a equipe que nunca fechou nada, que copiou a lista do projeto anterior ou que aprendeu que ninguém é cobrado por ter linhas demais.

O tamanho diz pouco, e o **movimento** diz muito. Pergunte quantas linhas entraram, quantas saíram e por qual motivo nos últimos três meses. Um registro de 90 linhas em que nada entra nem sai é uma fotografia antiga. Um de 12 que trocou metade das linhas está acompanhando o mundo.

Há uma exceção honesta. Um registro pode ficar parado porque o trabalho é estável, como o de um arquivo público. Aí o teste é outro: sorteie duas linhas e vá ver, com os próprios olhos, se os controles descritos existem.

## A cor verde engana mais que a vermelha
A terceira previsão errada é sobre o painel. Um painel com vinte linhas verdes e duas vermelhas leva todos os olhos para as duas. A história real da parte sobre o que dá errado começa com um risco catastrófico em uma pilha de itens que pareciam resolvidos.

Uma linha pode estar verde por quatro razões: foi tratada, nunca foi grave, ninguém a revisou ou alguém preferiu não discutir. O painel mostra a mesma cor para as quatro. A pergunta que separa os casos é curta: "o que você viu que a deixou verde?". Se a resposta for um fato, ótimo. Se for uma data de reunião, a cor está descrevendo a reunião.

# rodar
## Quatro perguntas que o registro responde sozinho
A equipe de Rio Manso gastava metade da reunião descobrindo **que linha** olhar. Decidiu que o registro faria isso antes. Cada linha passa por quatro testes, em ordem, e para no primeiro que der positivo.

1. Falta dono ou prazo?
2. O prazo da ação passou?
3. A revisão passou do ciclo combinado (7, 30 ou 90 dias)?
4. A nota está igual à da revisão anterior?

Este é o registro no dia 10 de março de 2027. A última coluna compara a nota da revisão anterior com a de agora.

| Linha | Risco | Nível | Dono | Prazo da ação | Vista em | Nota antes e agora |
|---|---|---|---|---|---|---|
| R1 | site lento | alto | Iara | 20 de março | 8 de março | 20 e 20 |
| R2 | endereço errado | médio | (ninguém) | em branco | 20 de fevereiro | 9 e 9 |
| R3 | carta atrasada | baixo | Davi | 1º de março | 5 de janeiro | 4 e 4 |
| R4 | dados expostos | alto | Iara | 10 de fevereiro | 8 de março | 15 e 15 |
| R5 | escola sem luz | médio | Iara | 12 de março | 20 de janeiro | 8 e 8 |
| R6 | sem intérprete | médio | Noa | 30 de março | 1º de março | 12 e 6 |

Antes de seguir, cubra a tabela de baixo e aplique os quatro testes a cada linha, com um lápis.

| Linha | O que os testes encontram | Pergunta |
|---|---|---|
| R1 | Prazo no futuro, vista há 2 dias de um ciclo de 7, nota igual | nada mudou |
| R2 | Falta dono e falta prazo | incompleta |
| R3 | O prazo passou há 9 dias | ação vencida |
| R4 | O prazo passou há 28 dias | ação vencida |
| R5 | Prazo no futuro, vista há 49 dias de um ciclo de 30 | revisão vencida |
| R6 | Prazo no futuro, vista há 9 dias de um ciclo de 30, nota menor | andando |

Leia as seis respostas.

- **R2, incompleta.** Não há com quem falar. É a primeira a ser resolvida, porque as outras perguntas nem se aplicam.
- **R3 e R4, ação vencida.** A de R4 venceu há um mês, é de nível alto, e a linha foi vista anteontem. Alguém olhou, viu o prazo vencido e seguiu em frente. A data de revisão sozinha teria dito "em dia".
- **R5, revisão vencida.** Ninguém olha há 49 dias um risco que se revê a cada 30.
- **R1, nada mudou.** Está tudo em ordem, e a nota é a mesma de antes. Pode ser normal: o teste ainda não ocorreu. Se aparecer assim por três revisões, a ação não está mexendo no risco.
- **R6, andando.** Noa conseguiu intérprete para duas escolas, e a nota caiu de 12 para 6. É a única linha que mostra um risco diminuindo.

Repare no nome da última coluna. A conferência devolve uma **pergunta**, e não uma nota para a pessoa. "Ação vencida" abre uma conversa sobre o que travou. A mesma tabela, chamada de "atrasados por responsável", ensina a mentir na data.

Repare também em Iara: três das seis linhas são dela, incluindo as duas de nível alto. O registro não mostra isso na leitura linha por linha. Mostra quando se agrupa por dono. Quem sempre aceita acaba com tudo, e a prefeitura ganha um risco que não está escrito: Iara adoecer em março.

## A reunião tem uma capacidade, e a lista precisa caber nela
Um registro com 40 linhas parece modesto. Conte o trabalho que ele pede, com a cadência da primeira passada: 6 riscos altos vistos a cada semana, 14 médios a cada 30 dias e 20 baixos a cada 90.

$$ 6 + 14 \times \frac{7}{30} + 20 \times \frac{7}{90} \approx 10{,}8 \text{ revisões por semana} $$

Com quatro minutos por revisão, são 43 minutos por semana, só para olhar. Se a reunião tem 20 minutos, cabem 5. Faltam quase 6 revisões toda semana, e a dívida cresce. Em dois meses, o ciclo combinado é ficção.

::: teorema O que não cabe na reunião não é revisado, seja qual for a regra
Se a lista pede $D$ revisões por semana e a reunião comporta $C < D$, o número de revisões atrasadas cresce pelo menos $D - C$ por semana, em média, enquanto a lista e a reunião não mudarem.
:::

::: demonstracao
Em $n$ semanas, vencem $nD$ revisões, e são feitas no máximo $nC$. As atrasadas somam pelo menos $nD - nC = n(D - C)$. Como $D > C$, o número cresce sem limite.
:::

A regra não pune a equipe preguiçosa. Vale para a mais dedicada. Há quatro saídas honestas: menos linhas, menos minutos por linha, mais reunião ou um ciclo maior. A saída desonesta é a mais comum: marcar "revisto" sem olhar.

```svg alt="Barra de cima com 6 revisões de riscos altos, 3,3 de médios e 1,6 de baixos; barra de baixo mostra que cabem 5 e que quase 6 ficam de fora" legenda="A barra de cima é o que o ciclo combinado pede. A de baixo é o que cabe em vinte minutos. O pedaço tracejado não desaparece: soma-se ao da semana seguinte."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">revisões por semana</text><rect x="14" y="68" width="201" height="46" rx="6" fill="#fb8b8b" fill-opacity=".28" stroke="#fb8b8b" stroke-width="2"/><text x="114.5" y="96" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><text x="114.5" y="58" font-size="15" text-anchor="middle" fill="#fb8b8b">altos</text><rect x="218" y="68" width="108" height="46" rx="6" fill="#facc15" fill-opacity=".28" stroke="#facc15" stroke-width="2"/><text x="272.09000000000003" y="96" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">3,3</text><text x="272.09000000000003" y="58" font-size="15" text-anchor="middle" fill="#facc15">médios</text><rect x="329" y="68" width="50" height="46" rx="6" fill="#34d399" fill-opacity=".28" stroke="#34d399" stroke-width="2"/><text x="354.2" y="96" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1,6</text><text x="354.2" y="58" font-size="15" text-anchor="middle" fill="#34d399">baixos</text><rect x="14" y="150" width="167" height="46" rx="6" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="99" y="178" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">cabem 5</text><rect x="184" y="150" width="195" height="46" rx="6" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="281" y="178" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">sobram quase 6</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M20 132H376"/></circle><text x="200" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">o que a lista pede e o que a reunião aguenta</text><text x="200" y="252" font-size="15" text-anchor="middle" fill="#e6edf3">A sobra cresce toda semana.</text></svg>
```

## Quanto tempo vive uma linha
Existe uma conta que revela a saúde do registro sem abrir linha nenhuma. Ela vem da teoria das filas e tem aula própria em [aula:little]: em um sistema estável, o número de itens dentro dele é a taxa de chegada multiplicada pelo tempo médio de permanência.

Rio Manso tem 40 linhas abertas e acrescenta 2 por semana, em média. Então cada linha vive, em média, $40 / 2 = 20$ semanas. A matrícula inteira dura 12. **O registro guarda riscos por mais tempo do que o projeto existe.** Ou há muitas linhas que já passaram e ninguém fechou, ou os riscos não são deste projeto.

O caminho inverso ajuda a planejar. Se a equipe quer que um risco seja resolvido, aceito ou encerrado em 6 semanas, e surgem 2 por semana, o registro deveria ter perto de 12 linhas abertas. Doze cabem na reunião. A meta de tamanho sai da conta, e não do gosto.

A lei supõe estabilidade: chegadas e saídas parecidas em um período longo. No começo de um projeto, quando tudo chega e nada sai, ela ainda não vale.

## De quanto em quanto tempo vale a pena olhar?
Os números 7, 30 e 90 são um combinado. Dá para fazer melhor que copiar os de outra equipe. Olhar custa. Não olhar também custa: se algo muda no dia seguinte à revisão, ninguém percebe até a próxima.

Chame de $c$ o custo de uma revisão, de $\lambda$ o número médio de mudanças importantes por semana e de $L$ o custo de cada semana de demora em perceber. Com um intervalo de $T$ semanas, a mudança cai, em média, no meio do intervalo, e a demora média é $T/2$.

$$ \text{custo por semana} = \frac{c}{T} + \lambda L \, \frac{T}{2} $$

::: teorema O melhor intervalo cresce com a raiz do custo de olhar
O custo por semana é mínimo em $T^* = \sqrt{\dfrac{2c}{\lambda L}}$.
:::

::: demonstracao
A derivada em $T$ é $-c/T^2 + \lambda L/2$. Ela é zero quando $T^2 = 2c/(\lambda L)$. Antes desse ponto é negativa, e o custo cai; depois é positiva, e o custo sobe. Portanto é um mínimo, e é o único com $T > 0$.
:::

Um exemplo inventado. Quatro pessoas olham um risco por quinze minutos: 1 hora de trabalho. Algo importante muda uma vez a cada dez semanas ($\lambda = 0{,}1$). Cada semana de demora custa 5 horas de conserto. Então $T^* = \sqrt{2/0{,}5} = 2$ semanas, ao custo de 1 hora por semana. Olhar toda semana ou a cada quatro custa 1,25. Olhar a cada oito custa 2,1.

Duas conclusões sobrevivem à imprecisão das entradas.

**A raiz perdoa.** Dobrar ou reduzir à metade o intervalo certo encarece só 25%. Não gaste uma reunião discutindo se é 14 ou 21 dias.

**A raiz modera.** Um risco cuja demora custa cem vezes mais pede olhar dez vezes mais frequente, e não cem.

O que o modelo ignora também importa. Alguns riscos avisam. Se existe um sinal automático, como a fila do site passando de mil pessoas, a revisão marcada pode ser rara, porque o sinal chama. O melhor investimento em um risco grave costuma ser trocar a agenda por um alarme.

## A reunião de vinte minutos, com o papel de cada um
Com os quatro testes prontos, a equipe refez o encontro. Os tempos são sugestão da aula.

1. **Véspera.** Os quatro testes passam por todas as linhas, à mão ou em uma planilha. Cada dono recebe só as suas linhas, com a pergunta. Quem consegue responder por escrito responde.
2. **Minutos 0 a 2.** Alguém lê em voz alta o que mudou no mundo desde a última vez: uma escola fechou, o contrato foi assinado. Vem antes das linhas, porque pode mudar várias.
3. **Minutos 2 a 12.** Só as linhas com pergunta aberta. O dono fala primeiro, em três frases: o que fiz, o que descobri, do que preciso.
4. **Minutos 12 a 16.** O que precisa subir. Para cada pedido: a quem, até quando e quem leva.
5. **Minutos 16 a 19.** "O que não está aqui?" Todos escrevem em silêncio por um minuto. O que surgir entra como rascunho.
6. **Minuto 20.** Quem escreveu na tela lê as mudanças do dia. Quem discordar corrige na hora.

Dois cuidados. Quem conduz não é dono da maioria das linhas, para não cobrar a si mesmo. E uma vez por trimestre a reunião troca de pergunta: em vez de percorrer as linhas, escolhe três riscos fechados e verifica se continuam fechados.

## Um registro que cabe em uma folha
Este é o registro de Rio Manso depois da mudança, com duas das seis linhas. É fictício e serve de modelo para copiar.

| Campo | R1 | R4 |
|---|---|---|
| Risco | Como o site não foi feito para muita gente ao mesmo tempo, ele pode parar na abertura, e famílias perderiam a vaga perto de casa | Como o comprovante mostra o tipo de deficiência, outra pessoa pode ler esse dado, e a criança seria exposta |
| Quem é atingido | Famílias, mais as que só têm celular | Crianças com deficiência e suas famílias |
| Responde | Iara | Iara |
| Destrava | Diretora (abrir por bairro) | Diretora (contrato da tela nova) |
| Ação | Abrir por bairro, em três dias | Tirar o campo do comprovante |
| Prazo | 22 de março | 12 de março |
| O que já se viu | Teste de 18 de março: cai com 3 mil | Três comprovantes abertos: o dado aparece |
| Sinal | Fila acima de mil pessoas | Qualquer reclamação |
| Se o sinal vier | Site mostra a fila; telefone e balcão abrem | Tirar o comprovante do ar no mesmo dia |
| Depende de | Verba de março; Iara; provedor | Assinatura da diretora; Iara |
| Fecha quando | Teste com 6 mil passar, ou a matrícula encerrar | Dez comprovantes novos conferidos |

Três escolhas aparecem no modelo. A linha **quem é atingido** lembra que a consequência tem rosto e que ele muda a prioridade: R4 atinge menos gente e é mais grave. A linha **destrava** separa quem responde de quem pode. E **depende de** mostra Iara nas duas colunas. O registro acabou de contar um terceiro risco.

# linhas
## Cada campo existe para impedir uma frase
Um campo de registro ganha o lugar quando impede uma desculpa conhecida. Se nenhum mal acontece ao apagá-lo, apague.

| Campo | Frase que ele impede | Bem preenchido | Mal preenchido |
|---|---|---|---|
| Identificador | "Aquele risco do site, qual deles?" | R1, para sempre | Número que muda ao ordenar |
| Risco em três partes | "Cada um entendeu uma coisa" | Causa, evento, consequência | "Site" |
| Dono | "Achei que era com você" | Iara | "TI", "equipe", "Iara e Davi" |
| Ação | "Estamos cuidando" | Teste com 5 mil acessos | "Monitorar" |
| Prazo da ação | "Ainda não deu" | 20 de março | "Contínuo" |
| O que a ação mostrou | "Está feito" | O site cai em 2.800 | "OK" |
| Risco atual | "Continua alto" | 12, era 20; veja o teste | Nota sem data |
| Gatilho | "Ninguém avisou" | Fila acima de mil pessoas | "Se piorar" |
| Próxima revisão | "Esquecemos" | 17 de março | "Periódica" |
| Condição de fechamento | "Pode fechar?" | Novo teste passar | Em branco |

São dez. Cada um a mais custa alguns segundos por linha, por semana, para sempre, e disputa atenção com os que importam. Antes de acrescentar "categoria", "subcategoria" e "alinhamento estratégico", pergunte quem vai ler e que decisão muda.

Um campo costuma faltar em quase todo modelo: **o que a ação mostrou**. Foi ele que faltou no caso da linha que fechou cedo.

## Dono é quem responde, e precisa poder
A palavra "dono" junta três papéis que convém separar.

- **Quem responde pelo risco.** Conta como ele está e decide a resposta, dentro do limite que tem.
- **Quem executa a ação.** Pode ser outra pessoa, ou várias.
- **Quem aceita o que sobra.** Quase sempre alguém com mais poder, assunto de [aula:alcada].

O NIST faz uma separação parecida: o dono é quem presta contas de que o risco siga as exigências da organização, e pode trabalhar com um gestor que acompanha a resposta escolhida [@nist8286, p. 13].

Por que não dois donos? Suponha que cada um de dois donos se lembre de agir em 80% das vezes. Se um não contasse com o outro, a chance de ninguém agir seria $0{,}2 \times 0{,}2 = 4\%$. O problema é que eles contam. Se cada um baixa o próprio cuidado para 50% porque "o outro também está vendo", a chance de ninguém agir vai a 25%, pior que os 20% de um dono só. Os números são inventados. A conclusão é geral: **dividir responsabilidade só ajuda se ninguém relaxar por causa disso.**

Três testes para um dono:

1. **Ele sabe?** Pergunte sem avisar: "que riscos são seus?". Quem não sabe citar não é dono. Está em um campo.
2. **Ele pode?** Tem verba, tempo e autoridade para a ação? Se não, o registro precisa de um segundo nome, o de quem destrava.
3. **Ele aceitou?** Um nome escrito na ausência da pessoa é uma armadilha para ela e um conforto falso para os outros.

::: debate Quem é o dono: quem sabe ou quem sofre?
**Quem sabe e pode agir.** É a posição da norma federal brasileira: o gestor com alçada para orientar e acompanhar [@incgu2016, art. 20].

**Quem usa e corre o risco.** Um memorando militar britânico de 2001, citado na revisão do caso Nimrod, separou as duas coisas. A área técnica **guarda** a informação sobre o perigo e avalia os riscos, e não é dona deles. Decidir se um risco é aceitável caberia a quem compra e a quem opera o avião [@nimrod2009, p. 546].

**Como conciliar.** Use dois campos. "Responde" é quem age. "Aceita" é quem fala por quem fica exposto. Quando os dois são a mesma pessoa, e ela não está exposta, o registro perdeu uma voz. No R4, dos dados das crianças, uma representante das famílias deveria ler a linha antes de alguém escrever "aceito".
:::

## Uma linha tem história, e apagar a história apaga a informação
A maioria das planilhas guarda só o estado atual. Quando a nota muda de 20 para 12, o 20 some. Com ele, somem respostas que só a sequência dá.

Veja três linhas que hoje mostram a mesma nota, 12.

| Linha | Nota nas últimas seis revisões | O que a história diz |
|---|---|---|
| A | 20, 20, 16, 16, 12, 12 | A ação funciona |
| B | 4, 6, 6, 9, 9, 12 | Está piorando devagar, e ninguém reagiu |
| C | 12, 12, 12, 12, 12, 12 | Ou nada mudou, ou ninguém olhou |

O painel de hoje trata as três igual. A linha B é a mais perigosa e a menos visível, porque nenhuma revisão isolada trouxe susto.

A regra cabe em uma frase: **nunca corrija a linha; acrescente uma versão.** Cada mudança guarda data, autor, valor antigo, valor novo e motivo. Em banco de dados, é uma segunda tabela. Em planilha, uma aba onde só se acrescenta. Em arquivos de texto, o histórico do repositório faz isso sem esforço. O identificador nunca é reaproveitado, nem depois que a linha fecha: R7 é aquele risco, e não a sétima linha.

A versão também protege pessoas. Depois de um incidente, alguém perguntará quem sabia do quê e quando. Um registro com história mostra que Davi avisou em 2 de março. Um registro sem história mostra a versão que alguém arrumou depois.

## Fechar uma linha exige mais que abrir
A primeira passada mostrou uma linha fechada porque a ação terminou. Existem cinco finais legítimos, e cada um pede uma prova diferente.

| Final | Prova | Exemplo |
|---|---|---|
| Tratado | Uma medida nova do risco, depois da ação | O segundo teste aguentou 6 mil acessos |
| Passou | O que ele ameaçava já terminou | A matrícula encerrou em 5 de abril |
| Aconteceu | Vira problema, com link entre as duas listas | O site caiu no dia 25 |
| Aceito | Nome com alçada, motivo e data para rever | A diretora aceita até 30 de abril |
| Juntado | Aponta para a linha que ficou | R9 faz parte de R1 |

Falta na tabela o final que mais aparece: **sumiu**. A linha existia em fevereiro e não existe em março. Ninguém decidiu nada. Para descobrir se isso acontece com você, compare os identificadores de hoje com os de seis meses atrás. Cada R que falta deve ter um dos cinco finais.

"Aceito" não é bem um final. É uma pausa com data. O mundo muda, e um aceite sem validade continua valendo para um risco que já é outro.

## Dez linhas de 10% podem ser uma só notícia ruim
O registro lista riscos um embaixo do outro, e a lista sugere que são separados. Ackermann e colegas apontam essa suposição de independência como o limite central da ferramenta [@ackermann2014, p. 3 e 15]. Quanto ela esconde? Dá para calcular.

Imagine dez riscos, cada um com 10% de chance. Compare dois mundos:

- **Separados.** Cada um depende da sua própria causa.
- **Juntos.** Uma vez em dez, o ano é ruim, com corte de verba no meio do caminho, e cada risco sobe para 55%. Nos outros anos, cada um tem 5%.

Nos dois mundos, cada linha do registro diz "10%": $0{,}1 \times 0{,}55 + 0{,}9 \times 0{,}05 = 0{,}10$. Qual é a chance de ocorrerem ao menos 1, 4 ou 6 riscos no mesmo ano?

Comece pelo caso de ao menos 1, que cabe em uma linha: é tudo menos a chance de nenhum ocorrer. No mundo separado, $1 - 0{,}9^{10} = 65{,}13\%$. No mundo junto, faça a conta para cada tipo de ano e pese pela frequência. No ano ruim, $1 - 0{,}45^{10} = 99{,}97\%$. No ano bom, $1 - 0{,}95^{10} = 40{,}13\%$. O resultado é $0{,}1 \times 99{,}97\% + 0{,}9 \times 40{,}13\% = 46{,}11\%$.

Para 4 ou mais e 6 ou mais, some as chances de cada quantidade exata. A de ocorrerem exatamente $i$ entre dez, com chance $p$ cada um, é

$$ \binom{10}{i} \, p^{i} (1 - p)^{10 - i} $$

Uma planilha traz essa conta pronta, com o nome de distribuição binomial. Os resultados:

| No mesmo ano | Separados | Ano ruim (55%) | Ano bom (5%) | Juntos |
|---|---|---|---|---|
| 1 ou mais | 65,13% | 99,97% | 40,13% | 46,11% |
| 4 ou mais | 1,28% | 89,80% | 0,10% | 9,07% |
| 6 ou mais | 0,01% | 50,44% | menos de 0,01% | 5,04% |
| Média de riscos | 1 | 5,5 | 0,5 | 1 |

A última coluna é sempre um décimo do ano ruim mais nove décimos do ano bom.

A média é a mesma, um risco por ano. A chance de o ano passar limpo até **melhora** no mundo em que andam juntos. E a chance de quatro ou mais no mesmo ano sobe de 1,3% para 9,1%, sete vezes mais. De seis ou mais, de 0,01% para 5%.

A pessoa que lê linha por linha não tem como ver isso. Cada linha está certa. Falta uma coluna que nenhum modelo costuma ter: **o que também derrubaria outras linhas?** Um jeito barato de preenchê-la é marcar, em cada risco, as coisas de que ele depende: a verba de março, a assinatura da diretora, a Iara, o provedor de nuvem. Depois conte. O que aparecer em cinco linhas merece uma linha própria.

Ackermann e colegas foram mais longe. Em oficinas com cerca de cinco horas, juntaram gente de áreas diferentes para escrever riscos e ligá-los com setas, em um mapa. Em uma delas, 63 frases de risco surgiram em 11 minutos. O gerente do projeto disse ter visto ligações que o método habitual não mostraria. Os autores são diretos sobre o limite: foram três oficinas, e quem não participou achou os mapas difíceis de ler e pediu listas [@ackermann2014, p. 15-17]. Mapa para pensar, lista para cobrar.

## Duas listas separadas contam o que falta nas duas
Quantos riscos ninguém escreveu? A pergunta parece não ter resposta, e a biologia tem uma. Para estimar quantos peixes há em um lago, captura-se um grupo, marca-se e solta-se. Depois captura-se outro. Se quase todos os da segunda rede têm marca, o lago tem pouco peixe. Se quase nenhum tem, falta muito.

O método foi levado a inspeções de software, com duas pessoas procurando defeitos no mesmo texto sem conversar [@elemam1999, p. 4]. Serve também para riscos. A equipe do site e a equipe das escolas escrevem as suas listas em salas diferentes. Números inventados: 18 riscos em uma, 15 na outra, 9 nas duas.

::: teorema Estimativa pela sobreposição
Se as duas equipes trabalham de modo independente e cada risco tem a mesma chance de ser visto por uma dada equipe, o total $N$ satisfaz, em média, $m = n_1 n_2 / N$. A estimativa é $\hat{N} = n_1 n_2 / m$.
:::

::: demonstracao
Seja $p_1$ a chance de a primeira equipe ver um risco qualquer e $p_2$ a da segunda. Em média, $n_1 = N p_1$, $n_2 = N p_2$ e, pela independência, $m = N p_1 p_2$. Então $n_1 n_2 / m = N^2 p_1 p_2 / (N p_1 p_2) = N$.
:::

Aqui, $18 \times 15 / 9 = 30$. As equipes juntas escreveram $18 + 15 - 9 = 24$. Faltam cerca de 6. Khaled El-Emam e Oliver Laitenberger compararam em simulações seis variantes desse método para duas pessoas e recomendam a correção de Chapman, $(n_1+1)(n_2+1)/(m+1) - 1$, que aqui dá 29,4 [@elemam1999, p. 1]. O resultado quase não muda.

As hipóteses falham de um jeito previsível. Riscos óbvios são vistos por todos, e colegas pensam parecido. Isso aumenta a sobreposição e **diminui** a estimativa. Leia o 6 como "faltam pelo menos alguns", e não como contagem. O caso extremo é o mais útil: se duas equipes diferentes têm só 2 linhas em comum entre 18 e 15, a conta aponta para mais de cem. O número não é confiável. O aviso é: ainda não é hora de fechar a lista.

## O que se perde quando o risco sobe de nível
Uma escola tem um registro. A secretaria junta os das 60 escolas. A prefeitura junta os das secretarias. O NIST desenha exatamente essa subida, do sistema para a organização e dela para a empresa inteira, e diz que os registros precisam ser agregados e **normalizados** no caminho [@nist8286, p. 10 e 13]. Normalizar é necessário, porque o "alto" de uma escola não é o "alto" da prefeitura. É também o ponto em que a informação morre.

Veja três jeitos de juntar o risco "falta de energia", que é alto em 3 escolas e baixo em 57.

- **Pela média.** Vira "baixo". As três escolas somem.
- **Pelo pior.** Vira "alto". A prefeitura acha que o problema é geral e compra 60 geradores.
- **Pela contagem com nome.** "Alto em 3 de 60: Horizonte, Ipê e Morro Azul." Ocupa mais espaço e é o único que serve para agir.

A regra que decorre daí: ao subir, leve a **frase** e a **contagem**, e deixe a nota para trás. Quem está em cima precisa saber quantas, quais e do que elas precisam. A nota foi feita para comparar linhas dentro de uma escola.

Existe também o caminho de volta, que quase nunca é desenhado. Se a prefeitura decide aceitar o risco de energia até julho, a escola Horizonte precisa saber hoje, porque é ela que vai guardar as vacinas da campanha na geladeira. Um registro que só sobe informa quem decide e abandona quem está exposto.

## Quem pode ler cada linha
Um registro aberto a todos ajuda quem está exposto e pode ajudar também quem quer causar dano. "A porta dos fundos da escola Ipê não tranca" não deveria estar em uma página pública. Um registro fechado protege o segredo e deixa as pessoas sem saber do perigo que correm.

Não existe um ponto certo para todas as linhas. Uma separação em três níveis costuma resolver:

1. **Todos os afetados leem** o risco, quem responde por ele e o que fazer se o sinal aparecer.
2. **Quem trabalha na resposta lê** também a causa técnica, o detalhe da falha e os contratos.
3. **Poucas pessoas leem** o que daria a alguém um roteiro para atacar, ou o que identifica uma pessoa.

A lei às vezes já decidiu. No trabalho, o programa de riscos precisa estar disponível aos trabalhadores interessados, aos sindicatos e à inspeção [@nr1, item 1.5.7.2.1]. Dados pessoais no registro seguem a lei de proteção de dados, e a pergunta "precisamos do nome da criança nesta linha?" quase sempre tem resposta negativa.

Quando em dúvida, comece pelo lado de quem corre o risco: escreva a linha que você gostaria de ter lido se fosse com você. Depois retire o que ajudaria um ataque.

## Em um time de software, a linha pode morar perto do sistema
Um registro em uma planilha do escritório fica longe de quem percebe o risco primeiro, que é quem mexe no sistema. Times que guardam decisões e documentos no repositório podem guardar ali também os riscos técnicos: um arquivo por risco, com os mesmos campos. Ganham três coisas de graça: o histórico de versões, com autor e data; a revisão por outra pessoa antes de mudar uma situação; e a ligação direta com a tarefa, o teste e o incidente.

Há um preço. Quem não usa o repositório não lê: a diretora, a escola, a família. Então o arquivo é a memória, e alguém precisa publicar o recorte para os outros. Riscos que não são técnicos, como a falta de intérprete, não deveriam ir para lá.

Seja onde for, uma regra vale mais que o formato: **todo incidente aponta para uma linha, ou cria uma.** Se aponta, a linha é reaberta, e as suposições dela são relidas. Se cria, a equipe pergunta por que ninguém a tinha escrito. Depois de um ano, a proporção entre os dois casos diz quanto o registro enxerga do mundo.

## Poucas linhas em cima, todas embaixo
Barry Boehm recomendava, já em 1991, levar a cada reunião de projeto uma lista dos dez maiores riscos, destacada a cada semana, mês ou marco, com reavaliação ou correção quando preciso [@boehm1991, p. 34-35]. É a solução clássica para o conflito entre memória e conversa: o registro guarda tudo, e a reunião vê um recorte.

O exemplo dele traz três colunas que quase ninguém copiou: a posição **deste** mês, a posição do mês **passado** e há **quantos meses** o item está na lista [@boehm1991, p. 39]. Com elas, a página mostra movimento. Um item em terceiro lugar há sete meses conta uma história que o terceiro lugar sozinho esconde.

O recorte cria um risco próprio. Quem está em décimo primeiro lugar deixa de existir. Três defesas:

- **Rodízio.** A cada reunião, uma linha sorteada de fora do topo entra na pauta.
- **Gatilho.** Uma linha de baixo sobe sozinha quando o sinal dela dispara, sem esperar a votação.
- **Dois critérios de entrada.** Entram os de maior nota **e** os de pior caso insuportável, mesmo com nota baixa. A razão está em [aula:matrizrisco]: a nota pode pôr o risco pequeno na frente do enorme.

# quebre
## Nimrod: o risco que matou estava no registro
Em 2 de setembro de 2006, um avião militar britânico Nimrod, de matrícula XV230, pegou fogo em voo sobre o Afeganistão. Morreram as 14 pessoas a bordo [@nimrod2009, p. 9]. A revisão independente encomendada pelo governo, publicada em 2009, examinou como a segurança do avião havia sido documentada. É um dos estudos mais detalhados que existem sobre o que acontece por dentro de um registro. Os nomes das pessoas estão no documento original e não são necessários aqui.

Entre 2002 e 2005, a frota passou por uma análise formal de segurança. No centro dela havia um registro de perigos, guardado em um software. O registro tinha uma regra clara: se houvesse prova de que o perigo estava controlado, a situação era "gerenciado". Se não houvesse, ficava "aberto", com uma recomendação [@nimrod2009, p. 211].

**A linha existia.** O perigo H73 descrevia o risco de combustível e fluido hidráulico vazarem sobre dutos muito quentes em um compartimento do avião. A revisão conclui que foi provavelmente ali que o fogo começou. A linha recebeu uma avaliação provisória de "improvável", baseada em erros de fato: dizia, por exemplo, que o duto só ficava pressurizado na partida dos motores [@nimrod2009, p. 190, 191 e 228].

**A entrega escondeu o tamanho do que faltava.** A empresa contratada terminou o prazo com mais de 40% dos perigos em "aberto" e mais de 30% sem classificação. Todos tinham potencial catastrófico [@nimrod2009, p. 190]. Na reunião de aceitação, ninguém disse esses números. A revisão concluiu que a omissão foi deliberada, porque revelar seria constrangedor e poria em dúvida o pagamento. Uma testemunha disse que o cliente quereria algo como um semáforo: quais fechados, quais a examinar, quais a refazer. Esse quadro nunca foi mostrado [@nimrod2009, p. 235].

**Quem estranhou, calou ou foi vaiado.** Pessoas em cargos mais baixos na empresa sabiam que faltava muito e ficaram em silêncio, à espera de que ninguém perguntasse. O representante do consultor independente disse que não podia validar o que não havia lido. Segundo o relato dele, foi vaiado na sala [@nimrod2009, p. 237-238]. A ata registrou consenso.

**Um aviso entrou e não mexeu em nada.** Em 2004, outro avião da mesma frota, o XV227, teve um incidente na mesma região. O fato foi anotado no registro, ligado ao H73, com a frase "nenhuma ação adicional". A revisão não achou sinal de que alguém tivesse voltado às suposições de probabilidade [@nimrod2009, p. 547].

**O peso do papel convenceu.** Os relatórios chegaram com vários centímetros de altura e um resumo que declarava todos os perigos "identificados, avaliados e tratados". A revisão fala no efeito do baque sobre a mesa [@nimrod2009, p. 241].

**As linhas abertas foram fechadas por uma pessoa, em um anexo.** Meses depois, a equipe do governo descobriu que 43 dos 105 perigos continuavam abertos, inclusive o H73. O responsável pela segurança preparou um anexo com a situação de 33 deles. Em 21, o texto era idêntico. O chefe aprovou por confiança: disse ter aceitado o que lhe informaram pelo valor de face [@nimrod2009, p. 191, 248-249]. O H73 virou "tolerável".

```svg alt="Quatro caixas em sequência mostram a linha H73: aberta, sem dizer; 43 abertas de 105; fechadas com texto igual em 21 linhas; tolerável; e abaixo o avião perdido em 2006" legenda="Leia de cima para baixo. O perigo nunca saiu do registro. O que mudou foi a palavra ao lado dele, sem nenhuma prova nova sobre o avião."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="60" y="12" width="280" height="50" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="200" y="33" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">H73: aberto</text><text x="200" y="53" font-size="15" text-anchor="middle" fill="#b9c5d2">ninguém conta ao cliente</text><path d="M200 62V79" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 88l-6 -11h12z" fill="#94a3b8"/><rect x="60" y="88" width="280" height="50" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="200" y="109" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">43 de 105 abertos</text><text x="200" y="129" font-size="15" text-anchor="middle" fill="#b9c5d2">descoberto meses depois</text><path d="M200 138V155" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 164l-6 -11h12z" fill="#94a3b8"/><rect x="60" y="164" width="280" height="50" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="185" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">um anexo fecha as linhas</text><text x="200" y="205" font-size="15" text-anchor="middle" fill="#b9c5d2">21 com o mesmo texto</text><path d="M200 214V231" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 240l-6 -11h12z" fill="#94a3b8"/><rect x="60" y="240" width="280" height="50" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="200" y="261" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">H73: tolerável</text><text x="200" y="281" font-size="15" text-anchor="middle" fill="#b9c5d2">março de 2005</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M46 37V265"/></circle><text x="200" y="317" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">setembro de 2006: 14 mortes</text></svg>
```

## O que o caso ensina sobre qualquer registro
A revisão resume o trabalho como papelada, um exercício de marcar quadradinhos, e aponta a crença que o corroeu: o avião voava havia trinta anos, então era seguro, e o trabalho era só documentar o que já se sabia [@nimrod2009, p. 190]. Cinco lições passam para uma prefeitura ou um time de software.

**A situação de uma linha não é prova sobre o mundo.** Entre "aberto" e "tolerável", nada mudou no compartimento do avião. Mudou uma palavra em um banco de dados.

**Texto copiado é um alarme.** Vinte e uma justificativas iguais para vinte e um perigos diferentes dizem que ninguém olhou vinte e uma vezes. Procurar frases repetidas no seu registro leva dois minutos.

**A pergunta que faltou era de contar.** Quantos? Quantos abertos? Quantos sem avaliação? Qual é o pior deles? Quem recebe um relatório tem o dever de fazê-las, mesmo que pareça falta de confiança.

**A ferramenta não era o problema.** Houve discussão sobre qual software usar, e a revisão não achou evidência de que a escolha tivesse afetado a qualidade [@nimrod2009, p. 200]. O acesso, sim: o registro completo só podia ser consultado em um terminal, na sede da empresa, e quem operava o avião não o via [@nimrod2009, p. 187 e 240].

**Um incidente precisa abrir a linha de novo.** O caso do XV227 pede uma regra que quase nenhum registro tem: quando algo acontece perto de um risco, a primeira pergunta é "o que supúnhamos aqui, e ainda vale?". Só depois vem "precisa de ação?".

A revisão não recomendou acabar com esse tipo de documento. Recomendou trocar o nome, de "caso de segurança" para "caso de risco", para lembrar que se trata de gerir risco e não de supor segurança. E deu seis princípios para o que vier depois: conciso, feito em casa, acessível, proporcional, claro para quem lê e com pouco papel [@nimrod2009, p. 544]. Para um avião antigo, imaginou meia dúzia de pessoas que o conhecem, trabalhando a maior parte do tempo **ao lado dele**, e um relatório curto no final [@nimrod2009, p. 545]. Troque "avião" por "sistema" e a recomendação serve: abra o sistema na tela, com quem o opera, e escreva o registro olhando para ele.

::: limite O que não se pode concluir
A análise de segurança mal feita não causou o vazamento nem o calor. As falhas de projeto vinham de décadas antes [@nimrod2009, p. 9]. A revisão diz que ali se perdeu a melhor oportunidade de percebê-las. Um registro impecável poderia ter falhado também. E a revisão foi escrita por quem já sabia o final, com poder de atribuir culpa e sem a defesa que um tribunal daria.
:::

## No papel, 93%; na prática, 1%
O segundo caso é brasileiro, tem cem processos e nenhuma tragédia. Por isso se parece mais com o seu.

Darlan Venturelli, em dissertação na Universidade Católica de Brasília, avaliou como dez órgãos federais geriam riscos ao comprar tecnologia. A norma da época exigia um mapa de riscos no planejamento, depois da escolha do fornecedor e durante o contrato, com atualizações. Ele leu cem processos [@venturelli2021, p. 48-52].

| Momento | O que a norma pedia | Processos que fizeram |
|---|---|---|
| Planejar a compra | Mapa de riscos | 93% |
| Escolher o fornecedor | Mapa revisto | 7% |
| Gerir o contrato | Mapa reavaliado ao menos uma vez | 21% |
| Gerir o contrato | Evidência de todos os controles previstos | 1% |

Dos cem, 68 já tinham mais de um ano de contrato, e só 8 haviam atualizado o mapa todo ano. Nenhum órgão avaliou se os controles implantados funcionavam. Um único órgão tinha declaração de apetite a risco, e nenhum processo dele a mencionava.

```svg alt="Quatro barras: 93 por cento fizeram o mapa no planejamento, 7 por cento o reviram ao escolher o fornecedor, 21 por cento durante o contrato e 1 por cento tinha todos os controles" legenda="Cada barra é uma etapa da compra, de cima para baixo. Dados de Venturelli (2021), com cem processos de dez órgãos federais."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">cem processos de compra</text><text x="14" y="60" font-size="15" text-anchor="start" fill="#b9c5d2">planejar: fez o mapa</text><rect x="14" y="66" width="300" height="18" rx="4" fill="#17202c"/><rect x="14" y="66" width="279" height="18" rx="4" fill="#34d399"/><text x="388" y="81" font-size="17" text-anchor="end" fill="#34d399" font-weight="700">93%</text><text x="14" y="112" font-size="15" text-anchor="start" fill="#b9c5d2">escolher: reviu o mapa</text><rect x="14" y="118" width="300" height="18" rx="4" fill="#17202c"/><rect x="14" y="118" width="21" height="18" rx="4" fill="#fb8b8b"/><text x="388" y="133" font-size="17" text-anchor="end" fill="#fb8b8b" font-weight="700">7%</text><text x="14" y="164" font-size="15" text-anchor="start" fill="#b9c5d2">contrato: reviu ao menos uma vez</text><rect x="14" y="170" width="300" height="18" rx="4" fill="#17202c"/><rect x="14" y="170" width="63" height="18" rx="4" fill="#facc15"/><text x="388" y="185" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">21%</text><text x="14" y="216" font-size="15" text-anchor="start" fill="#b9c5d2">contrato: todos os controles</text><rect x="14" y="222" width="300" height="18" rx="4" fill="#17202c"/><rect x="14" y="222" width="3" height="18" rx="4" fill="#fb8b8b"/><text x="388" y="237" font-size="17" text-anchor="end" fill="#fb8b8b" font-weight="700">1%</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M326 75V231"/></circle><text x="200" y="282" font-size="15" text-anchor="middle" fill="#e6edf3">O registro foi feito onde alguém conferia.</text></svg>
```

O número alto e o número baixo têm a mesma explicação. O mapa do planejamento é condição para a compra andar: sem ele, alguém devolve o processo. O mapa do contrato não trava nada. **As pessoas fazem o registro que alguém confere.** Quem quer um registro vivo precisa ligá-lo a uma decisão que ele possa parar.

O autor nota que as boas práticas apareciam por empenho de equipes específicas, e não por maturidade do órgão [@venturelli2021, p. 74-75]. Os limites também são dele: dez órgãos, os que aceitaram abrir os processos, e uma avaliação feita por um único instrumento.

Não é um caso isolado. No levantamento de 2024 do Tribunal de Contas da União, com 387 organizações federais, 39% tinham baixa maturidade em gestão de riscos, segundo as próprias respostas delas [@tcu2024, p. 15]. E Bruno Rocha, em dissertação na Universidade de Brasília, ouviu doze pessoas do Departamento Penitenciário Nacional. Entre os fatores que travavam a gestão de riscos estavam a falta de pessoal, de capacitação e de informação aos servidores, a resistência a mudar a rotina e a troca da alta gestão [@rocha2022, p. vii e 107]. Um registro é trabalho. Onde falta gente para o trabalho principal, ele vira formulário.

## O risco pode morar no registro errado
A aula vizinha, [aula:risco], conta o rompimento da barragem de Brumadinho em 2019 pelo caminho do cálculo. O mesmo relatório oficial mostra uma falha de **registro**. A mina tinha um programa de gerenciamento de riscos, exigido por norma. Ele tratava de eletricidade, queda de altura e veículos. Não mencionava a barragem, embora houvesse obras nela. A comissão interna de prevenção de acidentes se reuniu ao longo de cinco gestões. Em 25 atas, nenhuma manifestação sobre a barragem. A equipe de segurança do trabalho disse não ter acesso às discussões técnicas [@brumadinho2019, p. 203-204 e 234].

O risco estava escrito, em detalhe, em outro lugar: nos documentos da área geotécnica. Havia dois registros, duas equipes e nenhuma linha em comum. Quem almoçava embaixo da barragem era atendido pelo registro que não a citava.

A pergunta que sai daí vale para toda organização com mais de uma lista: segurança, privacidade, projeto, fornecedores. **Quem está exposto a este risco sabe em que lista ele está?** Um exercício rápido: peça a cada área os seus três maiores riscos e veja quais aparecem em uma lista só. Depois pergunte quem mais seria atingido.

## Quando a lista pune, ela aprende a mentir
Imagine duas gerentes. Uma escreve doze riscos, três vermelhos. A outra escreve quatro, todos verdes. Se a diretoria convoca a primeira para se explicar e elogia a segunda, a mensagem chega a todos em uma semana. No trimestre seguinte, haverá menos vermelhos, e o mundo será o mesmo.

O mecanismo não exige má-fé. Cada pessoa arredonda um pouco: um 16 vira 15, porque 16 pede reunião. O prazo vencido é "replanejado". O risco difícil de explicar fica para a conversa de corredor. Quem agrega recebe a soma de cem arredondamentos na mesma direção.

Três práticas reduzem o incentivo, e são sugestões desta aula:

- **Perguntar primeiro ao verde.** "O que o deixou verde?" antes de "por que está vermelho?".
- **Agradecer a linha nova em público.** Principalmente a que veio tarde. A alternativa é não vir.
- **Separar o registro da avaliação de pessoas.** Se a nota do risco entra no bônus, ela deixa de ser sobre o risco. O tema está em [aula:goodhart], e o silêncio, em [aula:mamensageiro].

## Mais conversa nem sempre melhora a nota
Se o problema é silêncio, a solução parece ser discutir mais. Clemens Harten testou isso em sua tese na Universidade de Hamburgo, com oficinas de risco simuladas em computador: agentes com pedaços de informação conversam em rodadas, com atenção limitada, até avaliar um risco cuja resposta certa o pesquisador conhece.

Prolongar a conversa melhorou o acerto geral. Esperar dez rodadas estáveis em vez de cinco levou os acertos por consenso de 39,6% para 59,8% [@harten2025, p. 70]. Mas o tempo cresceu mais que o acerto, e a melhora não foi igual para todos os riscos. Com mais rodadas, os riscos altos foram mais bem avaliados, e os baixos, pior: a sala passou de subestimar a superestimar. E houve casos em que nenhuma quantidade de conversa chegou à resposta, porque a informação não passava de uma pessoa a outra [@harten2025, p. 73-75].

São agentes de programa, e não pessoas com carreira e medo. A tese repetiu as simulações com outra cultura: agentes que tratam o número como apoio ao raciocínio, e não como retrato da realidade. Nela, a conversa longa ajudou nos riscos altos e nos baixos, e uma informação nova podia virar a sala inteira de repente, mesmo depois de um período calmo [@harten2025, p. 82-83]. O silêncio, portanto, não é sinal seguro de que a discussão terminou. O que ela oferece à prática é uma dúvida útil: **a sala concordar não prova que acertou.** Antes de encerrar, pergunte se alguém sabe algo que ainda não disse.

## Os disfarces mais comuns de um registro parado
Os casos acima têm sinais que se repetem em escala menor. Nenhum prova má-fé. Cada um pede uma pergunta.

| Disfarce | O que se vê | Pergunta que abre |
|---|---|---|
| A linha eterna | "Em andamento" há um ano | O que teria de acontecer para ela fechar? |
| O prazo que anda | A data muda na véspera, toda vez | Quantas vezes mudou, e o que faltou em cada uma? |
| O dono ausente | A pessoa saiu ou trocou de área | Ela sabe que ainda é dona? |
| A resposta igual ao risco | Risco: atraso. Ação: evitar atraso | O que será diferente amanhã? |
| O risco sem adversário | Só riscos que não incomodam ninguém | Que assunto todos evitaram na oficina? |
| O registro do dia da auditoria | Vinte mudanças na mesma tarde | O que mudou no mundo naquela tarde? |

O quinto é o mais difícil de ver, porque é uma ausência. Em toda organização há um assunto que as pessoas comentam no café e não escrevem: a obra do vereador, a chefe que não aceita más notícias, o fornecedor que é parente. Um registro sem nenhum desses temas não mostra que eles não existem. Mostra que a lista tem um leitor de quem as pessoas têm medo.

## Quem usa a ferramenta precisa ter ajudado a fazê-la
Matthew Hall, Anette Mikes e Yuval Millo acompanharam por cinco anos as áreas de risco de dois bancos britânicos, que chamaram de Saxon e Anglo. Os dois tinham diretores de risco com posição parecida. Só em um deles a área se tornou influente.

No Saxon, a equipe de risco encurtou os relatórios, simplificou os dados e incorporou indicadores sugeridos pelas áreas de negócio. O relatório passou a trazer uma previsão de como cada risco estaria em doze meses. Gestores reconheciam as próprias ideias nele e o usavam nas decisões. No Anglo, um grupo trouxe um método pronto, apoiado na regulação, e tratou os dados das áreas como de má qualidade. A ferramenta servia ao regulador e parecia abstrata para quem dirigia o banco [@hall2015, p. 20 e 29-31].

São dois casos, escolhidos porque diferiam, e os autores avisam que o público principal do segundo grupo era mesmo o regulador. A lição para Rio Manso é concreta. Se o modelo do registro chegou pronto de uma norma, a equipe o preencherá para a norma. Se Tomás pediu a coluna "de que dependemos" e ela apareceu na semana seguinte, o registro também é dele.

# agora
## Exercícios, da linha à carteira

::: exercicio 1. Conserte cinco linhas
Diga o que falta e reescreva. (a) "Fornecedor pode falhar. Ação: monitorar. Dono: Compras." (b) "Vazamento de dados. Ação: treinamento. Dono: Bia. Prazo: contínuo." (c) "Servidor antigo. Ação: trocar. Dono: Caio e Rui. Prazo: 30 de junho. Situação: aceito." (d) "Atraso na obra. Ação concluída. Risco fechado." (e) "Falta de energia no posto. Ação: comprar gerador. Dono: Lia. Prazo: 15 de maio. Orçamento: a definir."
:::

::: solucao
(a) Falta uma pessoa e uma ação com fim. "Rui liga toda segunda às 9h; se duas entregas seguidas atrasarem, abre a compra com o segundo fornecedor em até três dias."

(b) Treinamento é medida fraca, e "contínuo" não vence nunca. Pergunte se há algo acima: "Bia retira o acesso de quem não usa o sistema há 60 dias, até 10 de abril". O treinamento pode ficar, com data e turma.

(c) Duas contradições. Dois donos: escolha quem responde. E "aceito" com ação de troca: ou se aceita **até** 30 de junho, com o nome de quem aceitou, ou está em tratamento.

(d) A ação e o risco foram confundidos. O que a ação mostrou? A obra está no prazo por qual medida? Sem isso, reabra.

(e) Lia é dona sem poder. A linha precisa de um segundo nome, quem aprova a verba, e de uma data **para a decisão da verba**, anterior a 15 de maio. Hoje a ação já está atrasada, e o registro não mostra.
:::

::: exercicio 2. A agenda que não fecha
Um registro tem 10 riscos altos (a cada 7 dias), 24 médios (a cada 30) e 36 baixos (a cada 90). A reunião semanal tem 30 minutos, e cada revisão leva 3. Quantas revisões cabem? Quantas são pedidas? Em 8 semanas, qual é a dívida mínima? Proponha uma mudança e refaça.
:::

::: solucao
Pedidas: $10 + 24 \times 7/30 + 36 \times 7/90 = 10 + 5{,}6 + 2{,}8 = 18{,}4$ por semana. Cabem 10. A dívida cresce 8,4 por semana: pelo menos 67 em 8 semanas.

Uma mudança possível: os donos respondem por escrito na véspera, e só linhas com pergunta aberta vão à reunião. Se um terço tiver pergunta, são cerca de 6 por semana, e cabem. O custo não sumiu: os 3 minutos passaram para o dono, sozinho, e é preciso conferir uma amostra para saber se as respostas são verdadeiras.

Outra: 10 riscos altos em 70 linhas talvez sejam 4. Rever o critério de "alto" reduz mais que qualquer ferramenta. Reduzir a nota para caber na agenda, porém, é trapaça. A ordem importa: primeiro o critério, depois a contagem.
:::

::: exercicio 3. O intervalo certo
Rever um risco custa 2 horas de trabalho. Uma mudança importante ocorre, em média, a cada 25 semanas. Cada semana de demora em perceber custa 9 horas. Qual é o melhor intervalo? E se for possível instalar um alarme, por 40 horas, que avisa na hora de 90% das mudanças?
:::

::: solucao
$\lambda = 1/25 = 0{,}04$; $L = 9$; $c = 2$. Então $T^* = \sqrt{2 \times 2/(0{,}04 \times 9)} = \sqrt{11{,}1} \approx 3{,}3$ semanas. Custo por semana: $2/3{,}33 + 0{,}04 \times 9 \times 3{,}33/2 = 0{,}6 + 0{,}6 = 1{,}2$ hora. No ponto ótimo, as duas parcelas são sempre iguais, o que serve para conferir a conta.

Com o alarme, só 10% das mudanças dependem da revisão: $\lambda = 0{,}004$. Novo intervalo: $\sqrt{4/0{,}036} \approx 10{,}5$ semanas, com custo de 0,38 hora. A economia é de 0,82 hora por semana, e o alarme se paga em cerca de 49 semanas. Vale se o risco durar mais que um ano e se alguém cuidar do alarme. Um alarme quebrado é pior que nenhum, porque o intervalo já foi alargado.
:::

::: exercicio 4. A mesma causa em cinco linhas
Uma cooperativa de saúde tem 30 riscos. Cinco deles citam, em textos diferentes, a mesma médica: só ela aprova protocolos, só ela fala com o laboratório, e assim por diante. Cada um está como "médio". O que o registro deveria mostrar, e que ação você proporia?
:::

::: solucao
Uma linha nova, de nível mais alto: "como cinco atividades dependem de uma pessoa, uma ausência dela pode parar as cinco na mesma semana". As cinco linhas apontam para ela e continuam existindo, porque cada uma tem consequência própria.

A ação mais forte não é cinco planos B. É reduzir a dependência na origem: uma segunda pessoa com poder de aprovar, treinada em casos reais, com data para a primeira aprovação sozinha. O assunto tem aula própria em [aula:pessoachave]. Cuidado com a redação: o risco é a organização ter posto tudo em uma pessoa, e não a pessoa.
:::

## Quatro semanas para reanimar um registro parado
Recomeçar do zero costuma ser um erro: joga fora a memória e repete o mesmo caminho. Este roteiro parte do registro que existe. Os tempos são sugestão da aula; o motivo de cada passo está nas partes anteriores.

**Semana 1: contar, sem consertar.** Uma pessoa faz as contagens: linhas, sem dono, vencidas, textos repetidos, linhas sumidas. O resultado cabe em cinco números e vai para quem decide. Ninguém é cobrado por eles. O objetivo é mostrar o tamanho do vazio antes que alguém o preencha com pressa.

**Semana 2: fechar.** Cada dono recebe as suas linhas e escolhe um dos cinco finais ou diz por que ela continua. Fechar vem antes de acrescentar, porque libera a agenda. Espere surpresas: linhas cujo dono não sabia que era dono e linhas que já viraram problema.

**Semana 3: abrir de novo.** Duas equipes que não trabalham juntas escrevem listas separadas, em meia hora, sem ver o registro. Compare as três. O que aparecer nas duas novas e faltar na antiga é a melhor notícia da semana.

**Semana 4: ligar a uma decisão.** Escolha um ponto em que o registro possa parar algo: a entrega que não sai com risco alto sem dono, o contrato que não renova sem revisão. Um ponto só. O estudo dos cem processos sugere que é isso, e não o treinamento, que mantém um registro em dia.

Depois da quarta semana, marque no calendário a leitura de três linhas verdes, dali a três meses. É o teste de que ele continua vivo.

## Um caso de qualificação: o painel verde de Rio Manso
::: exercicio 5. Três dias antes da matrícula
Esta é uma história alternativa: a equipe não mudou o registro, e a numeração dos riscos é outra. Você chega para substituir a coordenadora, em licença. Tem três dias e o material abaixo, todo fictício.

- **Painel:** 14 riscos verdes, 3 amarelos, 0 vermelhos.
- **Registro:** 17 linhas. Oito têm a justificativa "medidas em andamento conforme planejado".
- **Versão de janeiro:** 21 linhas. R4, R7, R12 e R15 não existem mais. Não há anotação.
- **R1, site lento:** verde. "Teste realizado em 18 de março."
- **Relatório do teste**, em outra pasta: parou de responder com 3 mil acessos; "recomenda-se novo teste após ajuste".
- **E-mail de 19 de março**, de Iara à coordenadora: "R7 (dados de crianças com deficiência visíveis no comprovante) continua. Posso reabrir?" Sem resposta.
- **A diretora** apresentou o painel ao prefeito ontem e recebeu elogios.
- **O fornecedor** diz que "o ajuste foi aplicado". Não há segundo teste.

Escreva: (1) o que você conclui sobre cada pista e com que certeza; (2) as três primeiras ações, com nome e hora; (3) o que dizer à diretora, em até cinco frases; (4) uma mudança no registro que teria evitado isso; (5) o que você **não** sabe.
:::

::: solucao
**(1)** *Oito textos iguais:* indício forte de linhas não revisadas, sem dizer quais são graves. *Quatro linhas sumidas:* fato. O motivo é desconhecido. *R1:* o verde descreve a ação, e não o risco. O único teste reprovou. *R7:* a pista mais grave. Uma pessoa diz que o risco continua, e ele não está no registro. Envolve dados sensíveis de crianças. *"Ajuste aplicado":* afirmação sem prova.

**(2)** *Hoje, primeira hora:* falar com Iara sobre o R7 e abrir um comprovante para ver. Se os dados aparecem, é problema, e não risco: tirar a informação da tela antes da abertura e chamar a pessoa encarregada de proteção de dados, com o jurídico. *Hoje à tarde:* marcar o segundo teste para amanhã cedo, com alguém da equipe presente. *Hoje até o fim do dia:* escrever o plano para o caso de o teste falhar: abrir por bairro, em três dias, com telefone e balcão para quem não consegue usar o site.

**(3)** "O painel que apresentamos mostrava ações feitas, e não riscos resolvidos. Há dois pontos que podem mudar a abertura: os dados das crianças no comprovante e um teste do site que reprovou. Amanhã às 11h teremos a resposta do segundo teste. Peço sua autorização para abrir por bairro se ele falhar. Sugiro avisar o prefeito hoje, antes que a notícia chegue por outro caminho."

**(4)** Entre as boas respostas: exigir o campo "o que a ação mostrou" para mudar a cor; impedir que uma linha suma sem um dos cinco finais; dar a qualquer pessoa o poder de reabrir uma linha, com o caso subindo sozinho após um dia sem resposta. A última teria trazido o R7 de volta sem depender de quem estava de saída.

**(5)** Por que as linhas sumiram. Se a coordenadora leu o e-mail. O que há em R4, R12 e R15. Se o ajuste funcionou. Escreva a lista e não preencha os vazios com suposições sobre pessoas: a licença pode explicar o silêncio inteiro.

**Como corrigir.** *Insuficiente:* começa refazendo a planilha, ou procurando culpada. *Suficiente:* trata R1 e R7 antes do resto e dá nome e hora às ações. *Muito bom:* separa o que é fato do que é indício, percebe que R7 pode já ser um problema e escreve à diretora com um pedido claro. *Excelente:* recupera as quatro linhas pela versão de janeiro antes de falar com a diretora, confere se há mais testes reprovados fora do registro e propõe agradecer a Iara em público.
:::

## Um projeto de pesquisa que cabe em um semestre
::: aberto O que faz uma linha andar?
**Pergunta.** Em um registro real, que características de uma linha, no dia em que ela nasce, preveem que o risco terá mudado seis meses depois?

**Dado.** Registros públicos com versões, de projetos ou órgãos que os publicam, ou o histórico interno de uma organização, com autorização e sem nomes. Meta: 300 linhas com pelo menos quatro versões.

**Método.** Duas pessoas codificam a primeira versão, sem ver o futuro: dono é pessoa ou área; ação é forte, média ou fraca; há prazo; há gatilho. Mede-se a concordância entre as duas. O resultado é o tempo até a primeira mudança de nota **com** evidência escrita. Linhas que não mudaram até o fim entram como tempo incompleto, em análise de sobrevivência.

**Ameaças.** Riscos mais graves recebem campos melhores **e** mais atenção, o que cria uma ligação falsa. Compare linhas de gravidade parecida. A nota pode mudar sem que o mundo mude. Quem publica o registro escreve para o público.

**O que derrubaria a ideia.** Se dono e prazo não previrem nada depois de descontada a gravidade, a recomendação central desta aula seria costume, e não efeito.
:::

# lembrar
## O que ainda se discute
::: debate Vale a pena ter um registro?
**Contra.** Ele troca o pensamento pela planilha, dá sensação de controle e registra o que fica bem. Nimrod é o exemplo extremo: a linha certa, no lugar certo, e nenhuma proteção [@nimrod2009]. A crítica de Power acrescenta que os sistemas de controle interno podem projetar uma ideia de controle sem justificativa [@power2004, p. 4].

**A favor.** Sem ele, cada pessoa carrega uma lista na cabeça, e a organização esquece quando ela sai. A mesma revisão do caso Nimrod não propõe acabar com o registro. Recomenda uma análise mais curta, feita perto do avião por quem o conhece, com um relatório que destaque os principais perigos e todos eles lançados no registro [@nimrod2009, p. 545-546].

**Onde cada lado tem razão.** O registro não produz atenção. Ele conserva a que existe. Onde há conversa, ele a prolonga no tempo. Onde não há, ele a imita. A escolha desta aula é mantê-lo pequeno, ligado a decisões que ele possa parar, e desconfiar dele uma vez por trimestre.
:::

## Perguntas sem resposta firme
**Um registro bem feito reduz perdas?** Não encontramos, nesta busca, um estudo que compare organizações com e sem registro e meça danos. Os que achamos examinam colunas [@uzulans2016], medidas escritas [@kok2026] ou cumprimento da norma [@venturelli2021]. *Desenho possível:* introduzir o registro em unidades sorteadas, em momentos diferentes, e comparar antes e depois. *Ameaça:* unidades com registro passam a **relatar** mais incidentes, e a melhora pareceria piora.

**Recomendação forte vira resultado melhor?** A escala de força das ações é aceita na saúde e se apoia em princípios de projeto. As equipes de Hong Kong e de Vitória mediram a força do que foi escrito [@kwok2020; @hibbert2018]. *Dado que falta:* a mesma recomendação, um ano depois, com o tipo de incidente que ela queria evitar. *Ameaça:* eventos raros, com poucos casos para comparar.

**Quanto uma ferramenta deve ser moldada por quem a usa?** Hall e colegas associam a influência à abertura para mudar a ferramenta [@hall2015, p. 29]. Uma ferramenta que cada área molda deixa de ser comparável entre áreas. Onde fica o equilíbrio é uma pergunta em aberto, parecida com a de centralizar ou federar dados, em [aula:federar].

**Um assistente de IA deve escrever as linhas?** Ele escreve causa, evento e consequência com fluência. Pode sugerir riscos que a equipe esqueceu. Também produz, sem esforço, vinte e uma justificativas bem escritas e vazias, o defeito do Nimrod em escala. Não encontramos avaliação disso em registros reais. Uma regra provisória, que é opinião da aula: a máquina pode propor a linha; o que a ação mostrou precisa ser escrito por quem viu.

## Para a segunda-feira
Abra o seu registro e faça oito verificações. Nenhuma precisa de ferramenta nova.

1. **Conte.** Quantas linhas, quantas abertas, quantas sem dono, quantas vencidas? Diga os números em voz alta no começo da reunião.
2. **Procure texto repetido.** Ordene pela justificativa. Frases iguais em riscos diferentes são linhas que ninguém olhou.
3. **Compare com seis meses atrás.** Que linhas sumiram? Cada uma teve um final?
4. **Agrupe por dono.** Alguém tem um terço da lista? Esse é um risco novo.
5. **Escolha três verdes.** Pergunte o que foi visto que os deixou verdes.
6. **Leia a coluna de ações.** Quantas começam com monitorar, treinar ou alinhar? Existe algo mais forte para as duas mais graves?
7. **Pergunte a três donos,** sem avisar, quais riscos são deles.
8. **Faça a conta da agenda.** As revisões pedidas cabem no tempo que existe? Se não, corte linhas ou mude o ciclo, com o motivo escrito.

## Quando não usar um registro
- **Equipe de três pessoas, projeto de duas semanas.** Uma lista na parede e uma conversa diária fazem o mesmo trabalho.
- **Risco que se elimina hoje.** Elimine. Escrever levaria mais tempo.
- **Assunto que não pode ser escrito para todos.** Denúncia de assédio, investigação em curso ou falha de segurança ainda aberta pedem canal próprio e acesso restrito. O registro geral pode citar que existe um caso, com quem falar, e nada mais.
- **Ninguém com poder vai ler.** Nesse caso o registro só transfere culpa para quem escreveu. Resolva primeiro quem decide.
