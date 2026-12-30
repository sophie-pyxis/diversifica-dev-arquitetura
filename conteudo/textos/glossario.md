# ideia
## Uma definição é uma regra que separa gente
O clube descobriu que "ativo" tinha dois sentidos. Falta dizer o que é um sentido, com precisão suficiente para que alguém o confira.

::: definicao Regra de contagem
Seja $U$ o conjunto de tudo o que poderia ser contado: no clube, as pessoas que têm ficha. Uma **regra** é uma função $r: U \to \{0,1\}$ que responde "conta" ou "não conta" para cada elemento, em uma data de referência. O **número** é o tamanho do conjunto que ela separa, $A_r = \{u \in U : r(u) = 1\}$.

Duas pessoas usam a **mesma definição** quando suas regras dão a mesma resposta para todo $u$ possível, inclusive os que ainda não apareceram.
:::

A última frase é exigente de propósito. Se duas regras concordam em todos os sócios de hoje, elas podem se separar amanhã, quando chegar alguém como Cida. Concordância na amostra é evidência. Não é identidade.

A regra tem mais peças do que a frase do relatório deixa ver. Para "sócio frequente (90 dias)", alguém precisou decidir pelo menos sete coisas:

| Peça | Pergunta | No clube |
|---|---|---|
| Universo | Quem poderia contar? | Pessoas com ficha, incluindo dependentes |
| Unidade | Conta-se pessoa, família ou carteirinha? | Pessoa |
| Evento | O que vale como sinal? | Passar pela catraca |
| Prazo | Em que janela? | 90 dias corridos |
| Referência | Contados até quando? | Último dia do mês, inclusive |
| Exceção | Quem sai mesmo cumprindo? | Quem entrou só como visitante |
| Saída | Quando deixa de contar? | No 91º dia sem entrar |

Dois números "para a mesma pergunta" são comparáveis quando as sete respostas coincidem. Na prática, a frase curta informa duas ou três, e o resto fica na cabeça de quem fez a consulta.

## O que os totais já contam, e o que escondem
Antes de pedir os nomes, dá para tirar algo dos totais. Pouco, e com segurança.

::: teorema O que dois totais permitem concluir
Sejam $A$ e $B$ dois conjuntos dentro de um universo de $N$ elementos, com $|A| = a$ e $|B| = b$. Então

$$ \max(0,\; a + b - N) \;\le\; |A \cap B| \;\le\; \min(a, b) $$

e a diferença dos totais é $a - b = |A \setminus B| - |B \setminus A|$. Os dois limites podem ser atingidos.
:::
::: demonstracao
A interseção está contida em $A$ e em $B$, o que dá o limite de cima. A união tem $a + b - |A \cap B|$ elementos e cabe em $U$, logo $a + b - |A \cap B| \le N$, o que dá o de baixo; e nenhum tamanho é negativo. Para atingir o limite de cima, ponha o conjunto menor dentro do maior. Para o de baixo, ponha $B$ começando pelos elementos que não estão em $A$.

Para a diferença, separe cada conjunto em duas partes: $a = |A \cap B| + |A \setminus B|$ e $b = |A \cap B| + |B \setminus A|$. Subtraia.
:::

Na amostra do clube, $a = 2$, $b = 3$ e $N = 4$. A parte comum tem de 1 a 2 pessoas. Os totais sozinhos já diziam que alguém passava nas duas regras, e não diziam quem. A diferença de 1 pessoa é o saldo de três desacordos: Cida só na portaria, Beto e Davi só na secretaria.

A segunda conta guarda o aviso mais importante da aula. **A diferença dos totais mede o saldo dos desacordos, e nunca a quantidade deles.** Dois relatórios podem mostrar 1.000 e 1.000 sem ter uma única pessoa em comum. Total igual não prova definição igual. O caminho de investigar uma diferença parcela por parcela é o de [aula:conflitonumero]; aqui o assunto é decidir que definições devem existir.

## Medir de outro jeito é medir outra coisa?
Em 1927, o físico Percy Bridgman levou essa pergunta até o fim. Para ele, um conceito é sinônimo do conjunto de operações usadas para medi-lo. Comprimento medido com régua e comprimento medido com luz seriam dois conceitos, e a rigor cada conjunto de operações deveria ter o próprio nome [@chang2019, seção 1.2]. A solução de Zuleica, com um nome para cada regra, é bridgmaniana.

Bridgman aceitava uma exceção: o mesmo nome pode cobrir operações diferentes se, onde as duas se aplicam, os resultados concordam. E continuava desconfiado mesmo assim [@chang2019, seções 1.2 e 2.2]. Traduzido para o clube: "frequente" pode ser medido pela catraca ou pela lista do professor de natação, sob o mesmo nome, enquanto as duas fontes derem as mesmas pessoas. No dia em que divergirem, o nome precisa se dividir ou uma das fontes precisa ser corrigida.

A objeção clássica é de Carl Hempel. Levada a sério, a regra de Bridgman multiplicaria os conceitos sem fim: haveria uma temperatura para cada termômetro, e nenhuma visão geral [@chang2019, seção 2.2]. Toda empresa que adotou "um nome para cada variação" conhece a versão corporativa do problema, um glossário com quarenta tipos de cliente que ninguém consulta.

Fica uma tensão que a aula não vai dissolver. Nomes demais destroem a conversa. Nomes de menos destroem a conta. A seção "Veja acontecer" traz um critério para escolher o ponto.

## Duas maneiras de definir, e a regra antiga que ainda vale
Quem estuda definições por ofício é a terminologia, a área que produz os vocabulários de normas, da medicina e das leis. Ela distingue dois tipos.

A definição **intensional** diz a que família a coisa pertence e o que a separa das irmãs: "sócio frequente é o *sócio* (família) que *entrou no clube nos últimos 90 dias* (diferença)". A **extensional** lista os membros: "sócio frequente é Ana ou Cida".

O glossário de uma empresa precisa da primeira, porque o quadro de sócios muda toda semana. Já a lista de exemplos difíceis funciona como prova da definição, e deveria vir junto.

Essa tradição tem críticos de peso. Antonio San Martín, linguista da Universidade do Quebec, aponta que ela supõe características necessárias e suficientes, universais e independentes de contexto, e que quase sempre é impossível determiná-las de modo objetivo [@sanmartin2024, p. 1]. O sentido de um termo depende de onde ele é usado. Uma definição descreve só a parte relevante para um contexto e um público [@sanmartin2024, p. 2]. Na prática brasileira de pesquisa terminológica, Dayse Kamikawachi, em dissertação na UFSCar, trata a definição como a etapa mais complexa do trabalho e lembra que ela identifica um termo em relação ao sistema de conceitos a que pertence [@kamikawachi2009].

Dá para ficar com as duas lições. Escreva família e diferença, porque isso obriga a decidir. E escreva o contexto, porque a mesma palavra decide outra coisa na sala ao lado.

## Discordar da conta e discordar da ideia são brigas diferentes
Abigail Jacobs e Hanna Wallach trazem das ciências sociais uma separação que resolve metade das reuniões. De um lado está o **construto**, a ideia que se quer medir: atividade, risco, pobreza. Do outro, a **operacionalização**, a conta escolhida para representá-lo. Confundir os dois esconde as hipóteses feitas no caminho [@jacobs2021, p. 1].

Daí saem dois tipos de debate. No primeiro, as pessoas concordam com a ideia e discutem qual conta a representa melhor. É uma questão de medida, e um teste ajuda. No segundo, elas têm ideias diferentes sob o mesmo nome. É um debate sobre valores, e as autoras pedem que ele seja tratado como tal em vez de se esconder na matemática [@jacobs2021, p. 2].

| Frase ouvida na reunião | Tipo | O que ajuda |
|---|---|---|
| "90 dias é pouco para quem viaja no verão" | conta | Olhar os dados de quem voltou |
| "A catraca perde quem entra pela garagem" | conta | Conferir com outra fonte |
| "Quem paga e não vem não é sócio de verdade" | ideia | Dizer para que decisão serve |
| "Dependente não devia contar" | ideia, quase sempre | Perguntar quem ganha e quem perde |

O caso do clube é do segundo tipo. Moacir e Lurdes não disputavam a melhor medida de uma ideia comum. Tinham duas ideias. Nenhum teste estatístico escolheria entre elas.

## "Uma única versão da verdade" foi contestada desde cedo
O lema é repetido como se fosse óbvio, e a pesquisa em sistemas de informação o pôs em dúvida há mais de trinta anos. Dale Goodhue, Michael Wybo e Laurie Kirsch construíram um modelo do efeito da integração de dados, que eles entendem como definições e códigos comuns entre sistemas. Há ganho na coordenação e nas decisões da organização inteira. Há perda de autonomia e de flexibilidade local, e há mudança no custo de projetar sistemas. A conclusão do modelo: os benefícios superam os custos só em certas situações, e provavelmente não para todos os dados que a organização usa. Eles pedem métodos para uma integração parcial [@goodhue1992].

O estudo de campo que veio antes mostra a ideia em uso. Em 1985, uma equipe do MIT examinou 17 iniciativas de gestão de dados em grandes empresas [@goodhue1986, p. 1]. A recomendação que saiu das entrevistas tem forma de escada. Alguns elementos são tão básicos para o negócio, e tão presentes nas conversas entre áreas, que merecem uma definição obrigatória para todos. Abaixo deles, cada divisão pode padronizar os seus [@goodhue1986, p. 15-16].

Repare no critério. O que torna uma definição global é a **conversa entre áreas**, e não a importância do dado para uma delas.

::: debate Um fato a descobrir ou uma convenção a combinar?
**Há um número certo.** É a posição de quem procura erro quando dois totais divergem. Ela acerta sempre que a definição já está fixada: se a regra é "mensalidade em dia nesta data", existe uma resposta certa, e a lista de Lurdes pode estar errada.

**O número é uma convenção.** Alain Desrosières, historiador e estatístico francês, lembra que desemprego e inflação podem ser pensados, definidos e quantificados de muitos modos, e que as diferenças entre esses modos têm significado histórico e político. Ele se protege do exagero: isso não nega que inflação e desemprego existam [@desrosieres2023, p. 2149].

**A leitura da aula.** As duas posições descrevem momentos diferentes. Antes de fixar a regra, a pergunta é de escolha, e ninguém está "errado" ao propor outra. Depois de fixá-la, a pergunta é de fato, e dá para errar feio. Quase toda briga improdutiva mistura os dois momentos.
:::

## O que uma empresa tem a ver com linguagem
A economia tem um modelo para o vocabulário das organizações. Jacques Crémer, Luis Garicano e Andrea Prat mostram que uma linguagem técnica eficiente usa palavras precisas para o que é frequente e palavras vagas para o que é raro. Mostram também o dilema: juntar mais áreas sob a mesma linguagem captura mais ganhos entre elas e piora o trabalho dentro de cada uma, porque a linguagem precisa ficar mais genérica. Uma terceira saída é manter linguagens separadas e ter alguém que traduza [@cremer2007].

São as três opções do clube. Um número só para todos é a linguagem comum. Dois nomes com definições são as linguagens separadas. E Zuleica, por algumas semanas, é a tradutora.

O modelo ainda explica por que certas palavras merecem capricho e outras não. "Sócio frequente" decide a escala toda semana: precisa ser preciso. "Sócio histórico", usado em uma festa por ano, pode continuar vago sem prejudicar ninguém.

## Cinco vizinhos com que a definição é confundida
- **Glossário e ontologia.** O glossário diz o que a palavra quer dizer para uma pessoa. A ontologia escreve relações e restrições de modo que uma máquina tire conclusões. É o assunto de [aula:ontologia].
- **Definição única e fronteira de contexto.** Às vezes a mesma palavra marca dois modelos de trabalho inteiros, e a saída é separar os modelos. Isso é [aula:linguagem].
- **Definição e lugar do cálculo.** Escrever a regra não garante que todos a usem. Guardar a fórmula em um lugar só, que os painéis consultam, é [aula:semantica].
- **Glossário, dicionário e catálogo.** Três perguntas sobre o mesmo campo, em [aula:glossario3].
- **Definição e meta.** A definição diz o que conta. A meta diz quanto se quer. Quando a segunda manda na primeira, acontece o que se estuda em [aula:goodhart].

# imagine
## O que os dois portões mostram e o que eles escondem
**Onde acertam.** Ana e Beto disseram a verdade, chegaram na hora e não se encontraram. Nenhum esforço a mais de um dos dois resolveria. O defeito estava na palavra que eles compartilhavam, e o conserto também.

**Onde enganam.** Portão é um objeto. Dá para ir até lá e ver que são dois. "Sócio ativo" não tem parede nem placa, e a diferença só aparece quando alguém como Cida passa por uma regra e não pela outra. Duas definições podem conviver por anos sem ninguém tropeçar, porque a maioria das pessoas se parece com Ana.

**O que escondem.** O desencontro no parque se descobre em dez minutos. O desencontro entre definições tem um agravante: os dois lados recebem uma resposta e vão embora satisfeitos. É como se cada um tivesse encontrado, no seu portão, uma pessoa parecida com quem esperava.

A história também não pergunta quem batizou os portões. Se o mapa oficial diz que "a entrada" é a do norte, quem mora ao sul passa a vida explicando que existe outra. Dar nome é um poder pequeno e diário, e volta em "Quebre de propósito".

# preveja
## Quem não vê o caso difícil não pede ajuda
Você previu quantas pessoas passavam nas duas regras. A previsão mais comum em empresas é outra: "aqui todo mundo sabe o que isso quer dizer". Existe um experimento quase feito sob medida para testá-la.

Frederick Conrad, do órgão de estatísticas do trabalho dos Estados Unidos, e Michael Schober estudaram o que acontece quando uma pessoa responde a uma pergunta de pesquisa cujo termo tem definição oficial. "Você comprou móveis no último ano?" é clara para quem comprou uma cadeira. Quem comprou um abajur precisa saber se abajur é móvel, e a definição oficial responde [@conrad1999, p. 2].

Eles compararam dois jeitos de entrevistar. No padronizado, a pergunta é lida igual para todos, e quem pede explicação ouve "vale o que você entender". No conversado, a entrevistadora pode explicar o conceito. Em laboratório, com situações fictícias de resposta conhecida:

| Situação | Sem explicar o termo | Podendo explicar |
|---|---|---|
| Típica (uma mesa) | quase perfeita | quase perfeita |
| Atípica (um abajur) | 28% de acerto | 87% de acerto |

Os números são de [@conrad1999, p. 4-5]. A ajuda custa: no laboratório, a entrevista conversada durou mais de três vezes a outra [@conrad1999, p. 5].

::: exemplo Por que a média geral tranquiliza
Suponha que 1 em cada 10 casos seja atípico e que os típicos saiam todos certos. Sem definição à vista, o acerto geral seria $0{,}9 \times 1 + 0{,}1 \times 0{,}28 = 92{,}8\%$. Parece ótimo. Nos casos que causam briga, o erro é de 72%.

A proporção de 1 em 10 é da aula. A pesquisa não a mediu, e avisa que raramente se sabe esse número de antemão.
:::

No campo, com pessoas falando da própria vida, o efeito continuou. Quando a segunda entrevista também foi padronizada, 57% das compras citadas cabiam na definição oficial. Quando foi conversada, 95% [@conrad1999, p. 6].

## Avisar que a definição importa muda o comportamento
O detalhe mais útil está no fim do artigo. Em uma versão por computador, a definição ficava a um clique. Um grupo foi avisado de que podia consultá-la. Outro foi avisado de que, em alguns casos, **precisaria** dela para acertar. O primeiro grupo consultou em 23% das perguntas. O segundo, em 81% [@conrad1999, p. 8].

A definição era a mesma, e o clique também. Mudou a consciência de que a palavra comum podia ter sentido técnico. Para um glossário, a consequência é direta: publicar não faz ninguém abrir. A frase "este termo não quer dizer o que parece" ao lado do número vale mais do que um link no rodapé.

::: limite O que esse estudo não prova
São experimentos com perguntas de pesquisas do governo norte-americano, e metade das situações de laboratório foi construída para ser atípica. Ninguém ali disputava orçamento. A aula usa o resultado como evidência sobre o entendimento de termos, e a passagem para uma reunião de empresa é nossa.
:::

## O nome igual convida à comparação que o texto proíbe
Em 2020, a comissão de valores mobiliários dos Estados Unidos, a SEC, publicou uma orientação sobre os indicadores que as empresas divulgam a investidores. Entre os exemplos estão clientes ativos, número de sócios e usuários ativos por dia ou por mês. O texto observa que essas medidas variam muito de uma empresa para outra e de um setor para outro [@sec2020, p. 3-4].

A comissão espera ver três coisas junto do número: uma definição clara, com a forma de calcular; o motivo pelo qual ele é útil para quem lê; e como a direção o usa para conduzir o negócio. Pede ainda que a empresa avalie se há estimativas ou hipóteses por trás dele que precisem aparecer para o número não enganar [@sec2020, p. 4].

É a ficha do clube, escrita por um regulador do mercado de capitais. E mostra que o problema não é de iniciante. Quem lê "clientes ativos" em dois relatórios compara, porque o nome faz o convite, e a diferença de método fica na página que ninguém copia.

Vale como teste rápido para qualquer painel: se o seu número fosse para um documento desses, que ressalva o jurídico pediria? Essa ressalva é a parte da definição que está faltando.

## As pessoas subestimam o custo de juntar dois vocabulários
Outra previsão que falha é a do prazo. "Em duas semanas a gente unifica as definições." Roberto Weber e Colin Camerer mediram algo parecido em 2003.

Duplas de estudantes recebiam o mesmo conjunto de 16 fotos de escritório. Quem fazia o papel de gerente descrevia 8 delas, em ordem, e a outra pessoa precisava achá-las. Com a repetição, cada dupla inventou uma linguagem própria. Uma descrição de cinco frases virou "PowerPoint". Outras duplas chamavam a mesma foto de "mulher sentada, sorrindo" [@weber2003, p. 406-408]. O tempo médio caiu de 249 para 48 segundos em 20 rodadas [@weber2003, p. 408].

Então duas duplas foram fundidas. Na primeira rodada depois da fusão, o tempo voltou a 130 segundos. Nas dez rodadas seguintes, o grupo novo nunca alcançou a média das últimas cinco de antes. E o atraso atingiu as duas pessoas que trabalhavam na função, inclusive a que já conhecia a gerente [@weber2003, p. 408-409].

```svg alt="Tempo por rodada caindo de 249 para 48 segundos em 20 rodadas, saltando para 130 na fusão e depois com médias de 111 e 61 segundos em dois blocos de cinco rodadas" legenda="Azul é a dupla antes da fusão, amarelo é o grupo fundido. As duas barras amarelas são médias de cinco rodadas. A linha pontilhada é a média das últimas cinco rodadas de antes, 52 segundos: o grupo novo nunca a alcançou."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M44 40V214H384" fill="none" stroke="#64748b" stroke-width="2"/><text x="48" y="30" font-size="15" text-anchor="start" fill="#a9b7c6">segundos por rodada</text><path d="M270 44V214" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 5"/><text x="261.5" y="62" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">fusão</text><path d="M55 45L154 149L264 181" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="55" cy="45" r="7" fill="#6aaeff"/><circle cx="154" cy="149" r="7" fill="#6aaeff"/><circle cx="264" cy="181" r="7" fill="#6aaeff"/><text x="69" y="50.67999999999998" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">249</text><text x="154" y="135.39999999999998" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">95</text><text x="250" y="169.36" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">48</text><circle cx="275" cy="126" r="7" fill="#facc15"/><text x="289" y="117.6" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">130</text><path d="M275 139H319M330 173H374" stroke="#facc15" stroke-width="6"/><text x="327" y="143.51999999999998" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">111</text><text x="352" y="162.51999999999998" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">61</text><path d="M209 179H384" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="3 5"/><text x="55" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="154" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="264" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="374" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="214" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">rodada</text></svg>
```

Antes da fusão, os participantes apostaram dinheiro no desempenho do grupo novo. Previram 69 segundos em média; o resultado foi 86. De 43 previsões, 33 foram otimistas demais [@weber2003, p. 411]. O artigo relata ainda que a queda foi atribuída às pessoas da outra firma, e não à diferença de linguagem [@weber2003].

É a cena do clube: "a sua lista está velha", "a sua catraca falha". Duas palavras em conflito viram duas pessoas em conflito.

O estudo tem 11 sessões, com estudantes de duas universidades norte-americanas e uma tarefa artificial. Ele não diz quanto tempo uma empresa leva. Diz que o erro de previsão tem direção: para menos.

# rodar
## Um número só, dois nomes ou deixar como está?
A reunião do clube terminou com dois nomes. Seria sempre a melhor saída? Dá para escrever o custo de cada opção e ver quando a resposta muda. O modelo é da aula, inspirado no dilema de Crémer, Garicano e Prat [@cremer2007], e muito mais pobre que o deles.

Há duas áreas. A área $i$ usa o número $u_i$ vezes por mês. Se for obrigada a usar uma regra que não é a sua, perde $p_i$ por uso. As áreas conversam sobre o tema $c$ vezes por mês.

- **Um nome, uma regra:** ninguém traduz, e quem ficou com a regra alheia perde em cada uso. Custo: $\sum_i u_i\,p_i$.
- **Dois nomes, duas regras:** cada conversa gasta $t$ para lembrar qual é qual, e manter duas definições custa $m$ por mês. Custo: $c\,t + m$.
- **Um nome, duas regras, sem avisar:** cada conversa tem probabilidade $q$ de um engano que estraga $d$. Custo: $c\,q\,d$.

::: experimento Quando cada saída vence
Os números são inventados, em horas de trabalho por mês. A regra comum adotada é um meio-termo: a portaria usa o número 20 vezes e perde 1 hora em cada uma, e a secretaria usa 4 vezes e perde 3.

```python rodar
def nome_unico(usos, perda):
    # cada área usa uma regra que não é a sua
    return sum(u * p for u, p in zip(usos, perda))


def dois_nomes(conversas, traducao, manter):
    return conversas * traducao + manter


def mesmo_nome(conversas, engano, estrago):
    return conversas * engano * estrago


usos, perda = [20, 4], [1.0, 3.0]
print("conversas  um nome  dois nomes  sem avisar")
for c in (2, 10, 20, 30, 60):
    a = nome_unico(usos, perda)
    b = dois_nomes(c, 0.5, 6)
    d = mesmo_nome(c, 0.2, 8)
    print(f"{c:9}  {a:7.0f}  {b:10.0f}  {d:10.0f}")
```
:::

Leia a tabela por linha e procure o menor número. Com 2 conversas por mês, a saída mais barata é **não fazer nada**. Com 10, 20 ou 30, são os dois nomes. Com 60, o nome único passa a ganhar.

As fronteiras saem de duas igualdades. Dois nomes e nome único empatam quando $0{,}5c + 6 = 32$, ou seja, $c = 52$. Dois nomes e silêncio empatam quando $0{,}5c + 6 = 1{,}6c$, ou seja, $c \approx 5{,}5$.

```svg alt="Três linhas de custo por número de conversas: sem avisar sobe depressa, dois nomes sobe devagar, um nome só é reta; a linha mais baixa muda em 5,5 e em 52 conversas" legenda="Em cada ponto do eixo de baixo, procure a linha mais baixa. Os anéis amarelos marcam onde ela muda. Os números são inventados; a ordem das três faixas é o que importa."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><path d="M40 36V220H384" fill="none" stroke="#64748b" stroke-width="2"/><text x="46" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">horas por mês</text><path d="M40 143H384" stroke="#34d399" stroke-width="3.5"/><text x="384" y="167.2" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">um nome só</text><path d="M40 206L370 126" stroke="#6aaeff" stroke-width="3.5"/><text x="175" y="196.0" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">dois nomes</text><path d="M40 220L260 51" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="9 5"/><text x="222" y="64" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">sem avisar</text><circle cx="67" cy="199" r="7" fill="none" stroke="#facc15" stroke-width="3"/><path d="M67 207V220" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><text x="67.27250000000001" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">5,5</text><circle cx="300" cy="143" r="7" fill="none" stroke="#facc15" stroke-width="3"/><path d="M300 151V220" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><text x="300" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">52</text><text x="212" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">conversas entre áreas por mês</text></svg>
```

Três consequências valem mais do que os números.

**Nem todo homônimo merece reunião.** Se duas áreas quase nunca conversam sobre o termo, a confusão custa menos do que o conserto. Isso explica por que o defeito sobrevive tanto tempo em lugares cheios de gente competente. Também explica por que ele explode de repente: uma fusão, um painel compartilhado ou uma exigência externa aumenta $c$ de uma hora para a outra.

**O que pede definição comum é a conversa.** A resposta depende de $c$, e coincide com o critério que apareceu nas entrevistas do MIT: tornar global o que sustenta a comunicação entre áreas [@goodhue1986, p. 15].

**O estrago aparece dentro de $d$.** Se o engano leva a uma multa ou a uma piscina sem salva-vidas, $d$ é enorme e a fronteira do silêncio encolhe até sumir. Para esses termos, nem duas conversas por ano são poucas.

::: limite O que o modelo deixa de fora
Ele supõe que os custos são conhecidos, constantes e pagos por uma só bolsa. Na vida real, quem perde com o nome único é a portaria, e quem ganha é a diretoria, que lê um número a menos. Quando ganho e perda caem em pessoas diferentes, a conta total não decide a reunião.
:::

## Trinta e duas regras defensáveis, dois finais opostos
O caso tinha duas regras. Quantas cabem na expressão "sócio ativo"? Imagine quatro escolhas independentes: prazo de 30, 60, 90 ou 120 dias; mínimo de 1 ou 2 visitas; exigir ou não mensalidade em dia; contar ou não dependentes. São $4 \times 2 \times 2 \times 2 = 32$ regras, e cada uma teria um defensor razoável.

::: experimento O mesmo clube cresceu e encolheu
O programa cria um clube fictício de 400 pessoas em maio. Em junho, parte delas para de vir, e uma campanha traz 40 pessoas novas que entraram uma única vez. As 32 regras contam os dois meses.

```python rodar
import random
from itertools import product


def clube():
    r = random.Random(7)
    maio, junho = [], []
    for _ in range(400):
        p = {
            "dias": r.randint(0, 200),
            "visitas": r.randint(1, 8),
            "em_dia": r.random() < 0.8,
            "dependente": r.random() < 0.25,
        }
        sumiu = r.random() < 0.35
        dias = p["dias"] + 31 if sumiu else p["dias"]
        maio.append(p)
        junho.append(p | {"dias": dias})
    for _ in range(40):  # campanha: quem veio uma vez
        junho.append(
            {
                "dias": r.randint(0, 30),
                "visitas": 1,
                "em_dia": r.random() < 0.5,
                "dependente": r.random() < 0.25,
            }
        )
    return maio, junho


def conta(base, prazo, minimo, paga, com_dep):
    return sum(
        p["dias"] <= prazo
        and p["visitas"] >= minimo
        and (p["em_dia"] or not paga)
        and (com_dep or not p["dependente"])
        for p in base
    )


def compara():
    maio, junho = clube()
    sn = [True, False]
    regras = list(product([30, 60, 90, 120], [1, 2], sn, sn))
    pares = [(conta(maio, *g), conta(junho, *g)) for g in regras]
    subiu = sum(b > a for a, b in pares)
    caiu = sum(b < a for a, b in pares)
    return len(regras), [a for a, _ in pares], subiu, caiu


n, em_maio, subiu, caiu = compara()
print("regras defensáveis:", n)
print("ativos em maio: de", min(em_maio), "a", max(em_maio))
print("regras em que o clube cresceu:", subiu)
print("regras em que o clube encolheu:", caiu)
```
:::

Com os mesmos dados, o clube tem de 24 a 240 ativos em maio. E a direção também depende da regra: em 15 delas o clube cresceu, em 17 encolheu. Repetimos o sorteio com 200 sementes diferentes, e em todas houve regras dos dois lados. O clube é inventado, mas o mecanismo é geral: a campanha enche as regras frouxas, e o abandono esvazia as exigentes.

A pesquisa com dados reais mostra o mesmo fenômeno em outra escala. Raphael Silberzahn e dezenas de colegas entregaram um único conjunto de dados a 29 equipes, com uma só pergunta: juízes de futebol dão mais cartões vermelhos a jogadores de pele escura? Vinte equipes acharam efeito significativo, e 9 não acharam. As estimativas foram de 0,89 a 2,93 em razão de chances. Nem a experiência das pessoas nem a opinião que elas tinham antes explicou bem a variação [@silberzahn2018].

Em 2026, um grupo da Amazon e da Universidade Carnegie Mellon refez a ideia com cerca de 5 mil análises feitas por modelos de linguagem [@bertran2026, p. 4]. A dispersão voltou. E ela obedecia a quem encomendava: trocar a instrução de "cético" para "em busca de confirmação" mudou a proporção de análises favoráveis à hipótese em 34 a 66 pontos percentuais, conforme o conjunto de dados [@bertran2026, p. 3].

Para um clube ou uma empresa, a lição é preventiva. **A definição precisa ser escolhida antes de alguém ver o resultado.** Depois, sempre haverá uma regra honesta que conta a história desejada. Foi por isso que, na decisão sobre a federação, enviar 2 porque a taxa sairia menor era a saída errada com uma regra legítima.

## A mesma regra, em janelas diferentes, também dá dois números
Há uma fonte de divergência que resiste até a uma definição combinada: a janela. "Quem entrou no clube" pode ser contado por semana ou por mês, e os dois resultados não se convertem um no outro por conta de somar ou dividir.

::: lema Contagens de pessoas distintas não se somam
Sejam $A_1, \dots, A_k$ os conjuntos de pessoas ativas em cada semana e $M$ o de ativas no mês, $M = A_1 \cup \dots \cup A_k$. Então

$$ \max_i |A_i| \;\le\; |M| \;\le\; \sum_i |A_i| $$

A igualdade da direita só ocorre quando ninguém aparece em duas semanas. A da esquerda, quando uma das semanas já contém todas as pessoas.
:::
::: demonstracao
Cada $A_i$ está dentro de $M$, o que dá o limite da esquerda; ele é atingido quando algum $A_i$ é o próprio $M$. Na soma, cada pessoa de $M$ é contada tantas vezes quantas forem as semanas em que apareceu, e isso é pelo menos uma. A soma é igual a $|M|$ exatamente quando todas aparecem uma única vez.
:::

::: experimento Quatro semanas, quatro respostas
```sql rodar
create table entradas(semana int, socia text);
insert into entradas values
(1,'Ana'),(2,'Ana'),(3,'Ana'),(4,'Ana'),
(1,'Cida'),(3,'Cida'),
(2,'Davi'),(4,'Elza');

with por_semana as (
  select semana, count(distinct socia) as ativos
  from entradas group by semana
)
select
  (select avg(ativos) from por_semana) as media_semanal,
  (select max(ativos) from por_semana) as maior_semana,
  (select count(distinct socia) from entradas) as no_mes,
  (select sum(ativos) from por_semana) as soma;
```
:::

O clube teve 4 pessoas no mês, 2 na semana média, e 8 entradas somadas. Um relatório que mostrasse "2 ativos" e outro que mostrasse "4 ativos" estariam ambos certos, com a mesma regra e a mesma catraca. A razão entre eles, $2/4 = 50\%$, é uma informação à parte: diz com que frequência as pessoas voltam.

Por isso "entre 1º e 31 de março" deixa a janela pela metade. A entrada precisa dizer se o número é um total de pessoas no período, uma média de contagens por dia ou uma contagem no último dia. Quando a diretoria pede "o ativo do trimestre", essas três leituras existem, e a de maior valor costuma ganhar a apresentação.

## O dia da troca: quanto do salto é o clube e quanto é a regra
No exercício da aula, o prazo passou de 90 para 120 dias, e Davi entrou sem ter visitado mais. Com o tempo passando ao mesmo tempo, as duas mudanças se misturam. Dá para separá-las sem adivinhar.

Chame de $N_v(t)$ o número contado pela versão $v$ da regra no mês $t$. O relatório que troca de regra em silêncio publica $N_1(0)$ em dezembro e $N_2(1)$ em janeiro.

::: teorema O salto publicado tem duas parcelas
$$ N_2(1) - N_1(0) \;=\; \underbrace{N_1(1) - N_1(0)}_{\text{o clube mudou}} \;+\; \underbrace{N_2(1) - N_1(1)}_{\text{a regra mudou}} $$

A separação também pode ser feita pelo outro caminho, com $N_2(1) - N_2(0)$ no lugar da primeira parcela e $N_2(0) - N_1(0)$ no da segunda. Os dois caminhos dão a mesma resposta quando o efeito da regra é igual nos dois meses, isto é, quando $N_2(1) - N_1(1) = N_2(0) - N_1(0)$.
:::
::: demonstracao
Some e subtraia $N_1(1)$ no lado esquerdo; é a primeira igualdade. Some e subtraia $N_2(0)$; é a segunda. A diferença entre as duas versões de "o clube mudou" é $[N_2(1) - N_2(0)] - [N_1(1) - N_1(0)]$, que rearrumada fica $[N_2(1) - N_1(1)] - [N_2(0) - N_1(0)]$. Ela é zero exatamente na condição dita.
:::

::: experimento Recontar os dois meses com as duas regras
A tabela `regra` guarda as duas versões, e a consulta conta cada mês com cada uma. Em janeiro, Elza começou a frequentar. Os dados são inventados.

```sql rodar
create table visitas(mes text, socia text, dias int);
insert into visitas values
('dezembro','Ana',12),('dezembro','Beto',200),
('dezembro','Cida',40),('dezembro','Davi',95),
('janeiro','Ana',8),('janeiro','Beto',231),
('janeiro','Cida',71),('janeiro','Davi',100),
('janeiro','Elza',3);
create table regra(versao int, prazo int);
insert into regra values (1, 90), (2, 120);

select r.versao, r.prazo,
  count(*) filter (mes = 'dezembro' and dias <= prazo) as dez,
  count(*) filter (mes = 'janeiro' and dias <= prazo) as jan
from visitas, regra r
group by r.versao, r.prazo
order by r.versao;
```
:::

O relatório silencioso compararia o 2 de dezembro, pela versão 1, com o 4 de janeiro, pela versão 2. Diria que a frequência dobrou. A tabela mostra que o clube ganhou 1 pessoa por qualquer das duas regras, e que a outra veio da troca. A condição do teorema vale aqui, porque a regra nova acrescenta 1 em cada mês.

```svg alt="Quatro barras: dezembro conta 2 pela versão 1 e 3 pela versão 2; janeiro conta 3 pela versão 1 e 4 pela versão 2" legenda="Compare barras da mesma cor: cada cor subiu 1. A seta pontilhada pula de uma cor para a outra e mostra 2, porque soma a troca da regra."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><rect x="52" y="124" width="56" height="72" rx="5" fill="#6aaeff"/><text x="80" y="114" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">2</text><text x="80" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">v1</text><rect x="122" y="88" width="56" height="108" rx="5" fill="#c084fc"/><text x="150" y="78" font-size="18" text-anchor="middle" fill="#c084fc" font-weight="700">3</text><text x="150" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">v2</text><text x="115" y="240" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">dezembro</text><rect x="238" y="88" width="56" height="108" rx="5" fill="#6aaeff"/><text x="266" y="78" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">3</text><text x="266" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">v1</text><rect x="308" y="52" width="56" height="144" rx="5" fill="#c084fc"/><text x="336" y="42" font-size="18" text-anchor="middle" fill="#c084fc" font-weight="700">4</text><text x="336" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">v2</text><text x="301" y="240" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">janeiro</text><path d="M28 196H372" stroke="#64748b" stroke-width="2"/><path d="M86 100C130 34 290 14 326 30" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M332 33l-13 2l6 -12z" fill="#facc15"/><text x="120" y="24" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">relatório calado: +2</text></svg>
```

A técnica tem nome e tradição nas estatísticas oficiais. Em 1999, os Estados Unidos passaram a classificar causas de morte pela décima revisão da classificação internacional de doenças. Para não confundir mudança de regra com mudança de saúde, o centro de estatísticas pegou uma amostra grande de atestados de 1996 e codificou **os mesmos atestados** pelas duas revisões [@anderson2001, p. 1]. A razão entre as contagens chama-se razão de comparabilidade:

$$ C_i = \frac{D_{i,\text{nova}}}{D_{i,\text{antiga}}} $$

| Causa | Razão | Leitura |
|---|---|---|
| Hepatite viral | 0,8343 | 1.346 mortes viraram 1.123 |
| Gripe e pneumonia | 0,6982 | cerca de 30% a menos, sem ninguém ter sarado |
| Doença de Alzheimer | 1,5536 | cerca de 55% a mais, sem ninguém ter adoecido |

Os valores são preliminares e estão em [@anderson2001, p. 5, 15 e 17]. A própria lista das dez maiores causas mudou: a doença crônica do fígado, décima pela regra antiga, saiu dela pela regra nova [@anderson2001, p. 19].

E há uma armadilha dentro da solução. Razão igual a 1,00 não garante que nada mudou: entradas e saídas podem ter se compensado [@anderson2001, p. 5]. É o teorema dos totais de novo, agora com atestados.

# linhas
## Uma definição lida linha a linha: o que é um crédito problemático
O caso do clube coube em uma frase. Vale ver o que acontece quando a definição decide dinheiro de verdade e foi escrita para resistir a advogados. O Conselho Monetário Nacional define, para os bancos, quando um crédito é **ativo problemático**. O texto abaixo é o do artigo 3º da Resolução 4.966, lido no portal do Banco Central em 28 de dezembro de 2026 [@cmn4966, art. 3º].

| Trecho, em resumo | Que peça é | O que ela resolve |
|---|---|---|
| Atraso superior a 90 dias no pagamento de principal ou de encargos | Critério que uma máquina aplica | Dois bancos com a mesma ficha chegam ao mesmo resultado |
| Ou indicativo de que a dívida não será paga por inteiro sem recorrer a garantias | Critério que pede julgamento | Pega quem ainda não atrasou e já não vai pagar |
| Lista do que conta como indicativo: falência decretada, reestruturação, quebra de cláusula relevante e outros | Exemplos dentro da norma | Reduz a distância entre dois julgamentos |
| Prazo menor que 90 dias quando há evidência de piora | Exceção que aperta | Impede esperar o dia 91 com a notícia na mão |
| Caso em que a recuperação judicial, sozinha, não caracteriza o problema | Exceção que afrouxa, com prova documentada | Permite emprestar a quem está se recuperando |
| Condições para deixar de ser problemático | Regra de **saída** | Pagar uma parcela não devolve o crédito à normalidade |
| Critérios de saída documentados e passíveis de verificação | Dever de prova | Outra pessoa consegue conferir |

Quatro lições saem daí para um glossário comum.

**A entrada e a saída são regras diferentes.** Um crédito entra pelo atraso. Para sair, não pode haver parcela vencida, e ainda é preciso um período de pagamentos em dia que demonstre melhora, além de outras duas condições [@cmn4966, art. 3º, § 4º]. No clube, a regra de saída do "sócio frequente" ficou escondida: a pessoa sai sozinha no 91º dia e volta com uma visita. Para a escala da piscina, serve. Para um programa de fidelidade, faria gente entrar e sair toda semana.

**O critério exato e o de julgamento convivem.** O primeiro é conferível e deixa escapar casos. O segundo pega os casos e varia com quem julga. A norma usa os dois e pede documentação do segundo. Um glossário que só aceita o que cabe em uma consulta joga fora a segunda metade.

**Os exemplos fazem parte da definição.** Não são enfeite. São a parte que mais ajuda quem tem um abajur na mão.

**Cada frase tem data.** O texto consolidado mostra que a redação do caput vale a partir de agosto de 2024, por outra resolução, e que um parágrafo novo sobre a saída entrou em setembro de 2025 [@cmn4966, art. 3º]. Quem comparar carteiras de anos diferentes precisa saber qual redação valia em cada um.

Esta leitura é um exercício sobre a forma das definições. Para aplicar a norma, procure a área contábil e jurídica do banco.

## Quando a definição não é sua
A norma lembra outra coisa que a parte curta deixou no aviso de validade: às vezes a palavra já tem dono fora da empresa. Lei, contrato, regulador e federação definem termos, e a votação interna não muda nada.

| Quem definiu | O que você ainda decide |
|---|---|
| Lei ou regulador | Como calcular, quem confere, que nome interno usar para a medida gerencial |
| Contrato | Se o termo do contrato aparece com o nome do contrato nos relatórios |
| Órgão de estatística | Se cita a versão e o ano da metodologia |
| Ninguém | Tudo |

A saída que costuma funcionar é manter os dois e deixar clara a hierarquia: "crédito em atraso, visão interna" e "ativo problemático, Resolução 4.966". O erro caro é usar o nome da norma com a conta da casa.

Bancos têm ainda um dever próprio. O princípio de agregação de dados de risco do Comitê de Basileia trata como condição prévia um dicionário dos conceitos usados, para que o dado seja definido do mesmo modo em toda a organização [@bcbs239, par. 37]. É o caso raro em que a definição comum deixa de ser preferência de gestão.

## A ficha que resiste a três perguntas
Uma entrada de glossário é boa quando sobrevive a pessoas mal informadas e apressadas. A ficha abaixo é da aula, montada com as peças que os casos mostraram fazer falta.

| Campo | Sócio frequente |
|---|---|
| Nome | sócio frequente (90 dias) |
| Definição | Sócio que entrou no clube ao menos uma vez nos 90 dias anteriores à data de referência, inclusive o próprio dia |
| Serve para | Escala de salva-vidas e horário da lanchonete |
| Não serve para | Previsão de receita e taxa da federação |
| Conta | Titulares e dependentes que passaram na catraca |
| Não conta | Visitantes; entradas anotadas à mão enquanto a catraca esteve quebrada |
| Caso difícil 1 | Cida, mensalidade atrasada: conta |
| Caso difícil 2 | Davi, 95 dias: não conta na versão 1 |
| Confunde-se com | Sócio em dia (mensalidade paga) |
| Quem responde | Moacir, portaria |
| Onde é calculado | Consulta única, com o nome do termo |
| Versão | 1, de 1º de março a 31 de dezembro; a versão 2 muda o prazo para 120 dias |

Dois campos são incomuns e merecem defesa.

"Não serve para" é a frase que teria evitado a reunião. Ela dá a quem copia o número um motivo para parar. Sem ela, o uso indevido parece descuido do leitor, quando foi silêncio da autora.

"Caso difícil" transforma a definição em algo testável. É a versão escrita da conversa que levou os entrevistados de 28% a 87% de acerto nos casos atípicos [@conrad1999, p. 5]. Dois ou três são suficientes, desde que sejam os que dividiram a sala.

```svg alt="Fichas espalhadas dos dois lados da linha dos 90 dias; cinco delas, com 82, 88, 90, 92 e 95 dias, ficam em uma faixa amarela em volta da linha" legenda="Qualquer regra resolve as fichas longe da linha. As da faixa amarela dividem a sala, e são elas que merecem entrar na entrada como casos difíceis."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M200 44V236" stroke="#facc15" stroke-width="3"/><text x="200" y="34" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">90 dias</text><rect x="150" y="50" width="100" height="186" fill="#facc15" opacity=".12"/><text x="66" y="34" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">conta</text><text x="334" y="34" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">não conta</text><circle cx="48" cy="211" r="7" fill="#34d399" opacity=".75"/><circle cx="87" cy="93" r="7" fill="#34d399" opacity=".75"/><circle cx="65" cy="214" r="7" fill="#34d399" opacity=".75"/><circle cx="78" cy="220" r="7" fill="#34d399" opacity=".75"/><circle cx="92" cy="76" r="7" fill="#34d399" opacity=".75"/><circle cx="95" cy="63" r="7" fill="#34d399" opacity=".75"/><circle cx="125" cy="180" r="7" fill="#34d399" opacity=".75"/><circle cx="51" cy="201" r="7" fill="#34d399" opacity=".75"/><circle cx="47" cy="109" r="7" fill="#34d399" opacity=".75"/><circle cx="109" cy="180" r="7" fill="#34d399" opacity=".75"/><circle cx="87" cy="200" r="7" fill="#34d399" opacity=".75"/><circle cx="78" cy="161" r="7" fill="#34d399" opacity=".75"/><circle cx="99" cy="98" r="7" fill="#34d399" opacity=".75"/><circle cx="47" cy="222" r="7" fill="#34d399" opacity=".75"/><circle cx="37" cy="193" r="7" fill="#34d399" opacity=".75"/><circle cx="67" cy="63" r="7" fill="#34d399" opacity=".75"/><path d="M351 70l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M286 205l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M271 131l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M365 61l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M371 122l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M326 206l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M358 153l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M357 163l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M316 201l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M322 88l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M312 78l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M270 88l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><circle cx="176" cy="92" r="14" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="176" y="97" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">82</text><circle cx="180" cy="150" r="14" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="180" y="155" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">88</text><circle cx="188" cy="206" r="14" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="188" y="211" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">90</text><circle cx="222" cy="120" r="14" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="222" y="125" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">95</text><circle cx="216" cy="178" r="14" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="216" y="183" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">92</text><text x="200" y="260" font-size="15" text-anchor="middle" fill="#e6edf3">tire os exemplos da faixa amarela</text></svg>
```

## A linha que falta na ficha: como dizer a quem é de fora
A ficha do sócio frequente resiste às perguntas de quem é do clube. Em outubro ela sai pela porta. O presidente vai pedir à prefeitura uma verba para a piscina e escreve: "temos 260 sócios frequentes". Zuleica confere: 260 é o número certo, pela regra de 90 dias.

A secretária de esportes lê e responde, contente: "260 pessoas nadando toda semana, que maravilha". Não é isso. A regra conta quem passou pela catraca **uma vez** em três meses. Quem vem toda semana são 80. Os números são inventados, e o mal-entendido é comum: a definição estava pronta, escrita e certa, e quem recebeu o número só viu o nome.

Na prática da autora, o glossário tem três colunas: o termo, o que é, e **como dizer a quem não é da área**. A terceira entra na ficha como mais um campo.

| termo | o que é (para quem faz a conta) | como dizer a quem é de fora |
|---|---|---|
| sócio frequente (90 dias) | entrou no clube ao menos uma vez nos 90 dias até a data de referência | "pessoas que vieram ao clube pelo menos uma vez nos últimos três meses" |
| sócio em dia | mensalidade paga na data de referência | "famílias com a mensalidade paga neste mês" |
| ocupação da piscina | média de pessoas por hora aberta | "em uma hora comum, há cerca de 12 pessoas na água" |

Repare no que aconteceu com a primeira linha. Ao escrever a frase, Zuleica viu que o **nome** prometia mais do que a regra. "Frequente", para quem está de fora, é toda semana. A terceira coluna é também um teste do termo: se a frase honesta soa bem menor do que o nome, o nome está inflado.

### "Mas está certo"
O presidente não queria trocar. "O número está certo, e eu não menti. Se ela entendeu mais, o problema é dela?" Ele tem um motivo que merece respeito: a piscina precisa de conserto, outras entidades escrevem do mesmo jeito, e um pedido modesto pode perder para um exagerado. Zuleica tem outro: o clube assinará uma prestação de contas em um ano. E a secretária vai defender a verba na câmara com a frase que leu.

| caminho | a favor | contra |
|---|---|---|
| manter "260 sócios frequentes" | verdadeiro pela regra, e forte | quem decide a verba decide com uma imagem falsa |
| escrever a frase da terceira coluna | ninguém se engana | o pedido parece menor |
| dar os dois fatos: 260 vieram ao menos uma vez em três meses, e 80 vêm toda semana | mostra o alcance e o uso | duas frases, e a segunda é a que o presidente queria esconder |

Zuleica redigiu a terceira e deu a ele o que faltava ao pedido: o motivo de 180 pessoas virem pouco, que era a água fria. O argumento ficou mais fraco no tamanho e melhor no destino, porque o conserto era o do aquecedor. O presidente assinou sem gostar muito. A verba podia não sair, e isso foi dito antes.

E Moacir pediu para trocar o nome do termo na versão 2: "**sócio que veio (90 dias)**". Os relatórios antigos guardam o nome velho, com o aviso de troca que esta aula mostra adiante.

### Quem escreve a terceira coluna não é quem escreveu a segunda
Quem conhece o dado tem dificuldade justamente nessa coluna. Amy Heger e colegas pediram a 14 profissionais de uma grande empresa de tecnologia que documentassem conjuntos de dados. Eles tropeçaram em dar a informação de que alguém sem familiaridade precisaria [@heger2022]. Lemos o resumo. São poucas pessoas, de uma empresa só, e o assunto eram dados para aprendizado de máquina.

A saída da aula custa dez minutos. Moacir, dono do termo, diz a frase. Alguém de fora repete com as próprias palavras **e dá um exemplo de quem entra na conta**. A pergunta "ficou claro?" não serve, porque quase todo mundo diz que sim. Se a pessoa de fora descreve alguém que nada toda terça, a frase volta para a mesa.

::: exercicio Escreva a terceira coluna
Uma biblioteca define **leitor ativo** como "pessoa com cadastro que fez ao menos um empréstimo ou uma renovação nos últimos 12 meses". São 2.300. Escreva a frase para um jornal, diga se o nome está inflado e proponha a pergunta que faria a quem leu.
:::
::: solucao
Uma versão: "2.300 pessoas pegaram ou renovaram pelo menos um livro no último ano". O nome está um pouco inflado: "ativo" sugere uso constante, e a regra aceita uma renovação feita pelo telefone. A pergunta: "me descreva uma dessas pessoas; quantas vezes ela foi à biblioteca?". Vale notar quem fica de fora: quem lê no salão e nunca leva o livro.

**Correção, de 0 a 5.** A frase traz o que a pessoa fez e o prazo (2). Não usa "ativo" (1). Julga o nome com um motivo (1). A pergunta pede exemplo, e não concordância (1).
:::

**Um degrau acima.** Quem é principal lê os termos do glossário que saem da casa, em pedido de verba, contrato e imprensa, e exige a terceira coluna primeiro neles. Uma diretora sabe que o nome bonito terá sido escolha dela, se alguém cobrar. Ela pergunta uma coisa antes de assinar: "o que a pessoa que recebe isto vai imaginar?".

## Cinco testes antes de publicar
Um texto curto pode ser examinado como se examina um programa.

1. **Substituição.** Troque o termo pela definição em uma frase real. "Precisamos de dois salva-vidas para cada 50 *sócios que entraram ao menos uma vez nos últimos 90 dias*." Soou pesado e continuou verdadeiro? Passou. Mudou o sentido? A definição e o uso são de coisas diferentes.
2. **Círculo.** "Sócio frequente é o que frequenta." O termo definido, ou um parente dele, não pode aparecer do outro lado.
3. **Duas mãos.** Entregue a definição e vinte fichas, das quais dez perto da linha, a duas pessoas que não a escreveram. Compare as respostas uma a uma, e não os totais.
4. **Extremos.** Pergunte pelo primeiro dia, pelo último, por quem entrou ontem, por quem morreu, por quem tem duas fichas.
5. **Interesse.** Pergunte quem ganha se o número subir. Se for a mesma pessoa que escreveu a regra, peça que outra revise os casos difíceis.

::: exemplo O terceiro teste, com números
Duas pessoas classificam 20 fichas. As duas dizem "conta" para 8 e as duas dizem "não conta" para 6. Discordam em 6: a primeira conta 3 que a segunda recusa, e a segunda conta 3 que a primeira recusa.

Os totais são iguais: 11 e 11. A concordância observada é $14/20 = 70\%$. Mas duas pessoas que respondessem ao acaso, cada uma com a proporção de 11 em 20, concordariam em $0{,}55^2 + 0{,}45^2 = 50{,}5\%$ das vezes. O índice kappa desconta o acaso:

$$ \kappa = \frac{0{,}70 - 0{,}505}{1 - 0{,}505} \approx 0{,}39 $$

O total esconderia seis desacordos. As seis fichas são a pauta da próxima conversa: cada uma aponta uma frase que falta.
:::

## Nomes que se explicam
"Sócio frequente (90 dias)" carrega o prazo no nome. É um pequeno excesso de letras que paga por si, porque o nome viaja para lugares aonde a ficha não vai.

Reinhard Selten e Massimo Warglien estudaram como nascem códigos entre pessoas que não têm língua comum. Eram 152 participantes, em pares, por pelo menos 60 rodadas, combinando letras para nomear figuras geométricas. Em ambiente estável, códigos arbitrários e curtos muitas vezes funcionaram melhor. Quando apareciam figuras novas, os códigos **composicionais**, em que cada pedaço quer dizer algo, traziam grande vantagem de coordenação [@selten2007].

A passagem para os relatórios é nossa. Se o conjunto de termos é pequeno e não muda, qualquer apelido serve depois de aprendido. Onde nascem medidas novas todo mês, vale uma gramática: *quem* + *condição* + *prazo*. "Aluna matriculada", "aluna presente (30 dias)", "aluna presente (90 dias)". Quem nunca viu o terceiro nome o entende pelos dois primeiros.

## Uma conversa de definição em quarenta e cinco minutos
O roteiro abaixo é da aula. Cada passo responde a uma falha que as pesquisas citadas mostraram.

1. **Antes: cada área escreve a sua regra, sozinha.** Uma frase e dois casos difíceis. Escrever separado impede que a segunda pessoa a falar concorde por educação.
2. **5 minutos: ler as regras em voz alta, sem os números.** Quem vê o total primeiro escolhe a regra pelo total.
3. **10 minutos: "que decisão você toma com isto?"** Se as decisões forem diferentes, a reunião provavelmente vai terminar em dois nomes, e saber disso cedo baixa a temperatura.
4. **15 minutos: classificar juntos dez fichas perto da linha.** Só as divergentes são discutidas. É aqui que Cida aparece.
5. **10 minutos: escolher entre comum, separado ou encaixado.** Encaixado quer dizer um total que se abre em parcelas com nome.
6. **5 minutos: dono, lugar do cálculo e data.** E uma frase para "não serve para".

O que fica de fora também importa. Não se decide, na mesma reunião, a meta do número nem quem será cobrado por ele. Com meta na mesa, todo mundo passa a negociar a régua.

Quem conduz não deveria ser dono de nenhuma das regras. E quem ocupa a função mais baixa na sala fala primeiro no passo 4, porque costuma ser quem lida com os casos que a regra esqueceu.

## Quem pode mudar a regra, e o que acontece com o passado
Definições mudam por bons motivos: a lei muda, a catraca nova enxerga a garagem, alguém percebe que 90 dias excluíam quem viaja no verão. O que decide se a mudança ajuda ou engana é o que se faz com os meses anteriores.

| Saída | Quando usar | Preço |
|---|---|---|
| Recontar o passado com a regra nova | Os dados brutos existem | Números já publicados mudam; avise |
| Publicar as duas séries por um período | A decisão depende da tendência | Dois números por alguns meses |
| Marcar a quebra no gráfico | O passado não pode ser recontado | A comparação através da linha fica proibida |
| Estimar por razão de comparabilidade | Há uma amostra contada pelas duas regras | A razão pode não valer para outros anos |
| Trocar em silêncio | Nunca | Confiança |

A recontagem depende de um detalhe técnico que se decide anos antes: **guardar o fato bruto, e não só o resultado**. A comparação entre as duas revisões da classificação de doenças só foi possível porque os atestados de 1996 continuavam legíveis, com tudo o que o médico escreveu, e puderam ser codificados de novo [@anderson2001, p. 1]. Quem tivesse guardado apenas o código antigo não teria o que recodificar. No clube, o equivalente é guardar cada passagem na catraca, e não a coluna "ativo: sim".

Há também a mudança que ninguém decidiu. Em julho de 1985, dois departamentos do governo britânico confrontaram seus registros de quem recebia auxílio-desemprego na Irlanda do Norte e acharam discrepâncias. A correção deixou os números cerca de 5 mil abaixo do que seriam [@hansard1986]. A definição não tinha mudado; a conta é que não a obedecia. O glossário descreve a intenção. Só um teste que roda sobre a conta verifica a obediência, e disso trata [aula:semantica].

## O aviso que acompanha a troca
Uma mudança de regra precisa de poucas linhas no lugar onde o número aparece, e não em um comunicado separado. Um modelo preenchido, com o caso do clube:

::: exemplo Aviso de troca de versão
**O que mudou.** Sócio frequente passa de 90 para 120 dias a partir de 1º de janeiro.

**Por quê.** Quem viaja em férias de verão saía da conta e voltava em março.

**Efeito medido.** Na amostra de dezembro, a regra nova conta 1 pessoa a mais. Nenhuma visita a mais.

**O passado.** A série desde março foi recontada com a versão 2. A versão 1 fica disponível até junho.

**O que não fazer.** Comparar um número da versão 1 com um da versão 2.

**Quem responde.** Moacir, da portaria.
:::

As três primeiras partes coincidem com o que a orientação da SEC pede quando uma empresa muda o modo de calcular um indicador: as diferenças, os motivos e os efeitos sobre o que já foi publicado. Conforme o tamanho da mudança, ela pede também que se avalie refazer os números anteriores [@sec2020, p. 4-5].

A quarta parte é a que mais se esquece e a que mais evita confusão. O documento sanitário inglês da próxima seção faz isso bem: diz o que mudou, a partir de quando, e mostra em gráfico quantos casos a regra nova acrescentou ao passado [@ukhsa2022, p. 8-10].

## Por que a definição pronta não chega ao sistema
Volte ao estudo de 1985. A empresa que ele chama de Foothill formou uma força-tarefa e fechou definições para mais de 200 elementos de dados, sem plano imediato de usá-las. Depois mudou de rumo e passou a trabalhar só nos elementos com impacto de negócio identificável. Outra, a Waverly, tinha cerca de 150 definições formais e mais 500 candidatas, documentadas em um dicionário e ainda fora do desenvolvimento de sistemas [@goodhue1986, p. 16]. Em um terceiro relato, seis meses de trabalho produziram modelo e definições em consenso mundial, e os sistemas nunca foram construídos: conciliar as visões era difícil, e o preço era de milhões de dólares [@goodhue1986, p. 20].

Os autores resumem o risco: modelo e definições podem ser um produto em si, e a utilidade é questionável enquanto não entrarem nos bancos de dados operacionais ou gerenciais [@goodhue1986, p. 16].

O modo de escolher por onde começar também foi registrado. Doze grupos de informática indicaram, cada um, 50 elementos importantes e usados por mais de uma área. As listas coincidiram em 30% a 40% [@goodhue1986, p. 24]. Quem perguntasse a um grupo só acharia que tinha a lista da empresa.

Quarenta anos depois, a ordem recomendada pela aula é a mesma, e curta: pegue uma decisão, ache os termos dela, defina os que dividem a sala, ligue a definição à conta que alimenta o relatório, e só então vá ao termo seguinte.

# quebre
## 17,4% ou 5,5%: dois desempregos na mesma cidade e no mesmo mês
A média entre 2 e 3 sócios é um absurdo pequeno. O Brasil viveu a versão grande.

Em março de 1983, no meio de uma recessão, a pesquisa mensal do IBGE indicava desemprego de 5,5% na Região Metropolitana de São Paulo. Uma pesquisa do Dieese, órgão de estudos ligado ao movimento sindical, encontrou 17,4% na mesma região e no mesmo mês [@ped2009, p. 2].

A conta do IBGE seguia a noção de desemprego **aberto**: quem está sem trabalho, procurou e está disponível. O Dieese argumentava que essa régua, pensada para países industrializados, perdia duas situações comuns aqui. Uma é a de quem faz um bico para sobreviver enquanto procura emprego. A outra é a de quem desistiu de procurar há pouco, por desânimo [@ped2009, p. 2]. A pesquisa que nasceu dessa crítica, a PED, começou em 1984, em convênio com uma fundação do governo paulista [@ped2009, p. 1].

O que teria sido tirar a média? 11,45%, um número que não descreve ninguém. O que teria sido escolher um vencedor? Se vencesse o primeiro, aqueles dois grupos de trabalhadores continuariam invisíveis. Se vencesse o segundo, a comparação com outros países ficaria perdida.

A saída que ficou é mais elegante do que as duas. A PED publica o total **e as parcelas**. Em um dos quadros reunidos em uma apresentação do Ipea de 2016, a taxa paulista de 16,8% se abre em 14,2% de desemprego aberto e 2,6% de oculto [@campos2016, p. 20]. Quem quer a medida estreita a encontra dentro da larga. Definições **encaixadas** convivem sem briga, porque a diferença entre elas tem nome e tamanho.

Use isso no clube. "Sócios em dia: 3, dos quais 1 frequente e 2 que não vêm há mais de 90 dias" responde às duas áreas em uma linha.

## Mesma definição, números diferentes
A história brasileira tem um segundo capítulo, que desmonta a solução fácil. Entre 2012 e 2013, o próprio IBGE tinha duas pesquisas com definições de ocupação e desocupação **basicamente iguais**. Uma nota do Ipea comparou as taxas: a diferença foi sempre superior a 1,5 ponto percentual [@corseuil2014, p. 2-3].

Carlos Corseuil e Lauro Ramos foram eliminando suspeitos, um a um:

1. A definição? Praticamente a mesma. Descartada.
2. A idade mínima, 10 ou 14 anos? As simulações mostraram que não afetava a taxa. Descartada.
3. A região coberta, seis metrópoles ou o país? Parecia óbvio, e o dado foi ao contrário. Nas regiões da pesquisa menor, a taxa medida por outra pesquisa nacional era maior que a do país: 7,3% contra 6,6%. A cobertura deveria diminuir a distância, e não criá-la.
4. O perfil das pessoas sorteadas? Refizeram a conta com os pesos da outra pesquisa, e a distância continuou quase inteira. Descartado.
5. Sobrou o que não foi testado: a ordem das perguntas, as palavras, o fluxo do questionário, a orientação aos entrevistadores [@corseuil2014, p. 2-6].

Dois anos depois, outra análise do Ipea ainda registrava que não havia clareza sobre as razões. E notava um consolo: o nível diferia, e a tendência e os momentos de virada eram os mesmos [@campos2016, p. 14].

A lição para o glossário é incômoda. **Definição igual é condição necessária para números iguais, e não é suficiente.** Entre a frase e o número existe um procedimento, com ordem de perguntas, tela, treino e horário. Se Moacir anota à mão quando a catraca quebra e a porteira da tarde não anota, os dois turnos têm a mesma definição e contagens diferentes.

A nota também ensina método. Ela não acusou ninguém. Listou causas possíveis, testou cada uma com dado e escreveu o que sobrou.

## Quando a escolha muda o tamanho, e quando muda a conclusão
Uma diferença de definição pode ser inofensiva ou decisiva. A medicina oferece os dois casos sobre a mesma doença, a sepse, uma reação grave do corpo a uma infecção.

David Gaieski e colegas aplicaram quatro métodos publicados à mesma base de internações dos Estados Unidos, de 2004 a 2009. O número médio anual de casos foi de 894.013 a 3.110.630, quase 3,5 vezes. Mas o crescimento anual foi parecido em todos, entre 13,0% e 13,3% [@gaieski2013]. Quem perguntasse "quantos leitos?" teria uma resposta por definição. Quem perguntasse "está crescendo?" teria uma só.

Teria? Chanu Rhee e colegas compararam, em 409 hospitais e de 2009 a 2014, a contagem por códigos de cobrança com outra feita por sinais clínicos do prontuário. Pelos códigos, os casos cresciam 10,3% ao ano. Pelos sinais clínicos, 0,6% ao ano, sem diferença significativa de zero [@rhee2017]. Os autores lembram que o diagnóstico e o hábito de codificar mudam com o tempo. A leitura provável é que boa parte do crescimento estava no registro, e não na doença.

```svg alt="À esquerda, duas barras de casos por ano, 0,9 e 3,1 milhões, conforme a regra; à direita, crescimento anual de 10,3% pelos códigos de cobrança e 0,6% pelos sinais clínicos" legenda="À esquerda, quatro regras sobre os mesmos códigos discordam do tamanho e concordam no crescimento. À direita, trocar a fonte do dado troca o próprio crescimento. São dois estudos diferentes, com períodos e hospitais diferentes."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="100" y="30" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">quantos?</text><text x="300" y="30" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">cresce?</text><text x="100" y="52" font-size="15" text-anchor="middle" fill="#a9b7c6">4 regras, códigos</text><text x="300" y="52" font-size="15" text-anchor="middle" fill="#a9b7c6">duas fontes</text><path d="M200 20V226" stroke="#22303d" stroke-width="2"/><rect x="40" y="166" width="50" height="30" rx="5" fill="#6aaeff"/><text x="65" y="156.498" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">0,9</text><rect x="116" y="93" width="50" height="103" rx="5" fill="#6aaeff"/><text x="141" y="83.37" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">3,1</text><text x="100" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">milhões por ano</text><rect x="232" y="93" width="50" height="103" rx="3" fill="#34d399"/><text x="257" y="83.0" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">10,3%</text><text x="257" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">códigos</text><rect x="312" y="190" width="50" height="6" rx="3" fill="#34d399"/><text x="337" y="180.0" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">0,6%</text><text x="337" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">sinais</text><path d="M20 196H188M212 196H384" stroke="#64748b" stroke-width="2"/></svg>
```

A diferença entre os dois estudos dá uma pergunta prática. **As definições em disputa usam a mesma matéria-prima?** As quatro de Gaieski saíam todas de códigos administrativos e herdavam juntas a mudança no hábito de codificar. Concordaram porque compartilhavam o defeito. Concordância entre primos não é confirmação. No clube, três relatórios que leem a mesma catraca quebrada também concordam.

Os hospitais mostram a consequência para quem é avaliado. Em Massachusetts, quatro fornecedores receberam os mesmos 2,5 milhões de altas e calcularam a mortalidade de cada hospital. Cada método excluiu casos à sua maneira e aproveitou de 28% a 95% das altas. Em 2006, dos 28 hospitais que um dos métodos apontou com mortalidade acima do esperado, 12 apareceram **abaixo** do esperado em pelo menos um dos outros [@shahian2010]. Prêmio ou punição dependeriam de qual fornecedor venceu a licitação.

## A troca de regra feita às claras, e ainda assim difícil
Em 12 de agosto de 2020, a autoridade sanitária inglesa mudou a definição de morte por covid-19 nas suas estatísticas diárias. Até ali, contava quem tivesse testado positivo em qualquer data. Passou a publicar duas medidas: mortes em até 28 dias do teste, e uma mais larga, de 60 dias, que inclui as posteriores quando a doença está no atestado [@ukhsa2022, p. 4].

O total da Inglaterra caiu de 42.072 para 36.695, uma diferença de 5.377. O efeito foi muito desigual no tempo: em julho, a contagem por data da morte passou de 2.086 para 574 [@heneghan2020]. Faz sentido. Com a regra sem prazo, quanto mais tempo passa, mais pessoas que tiveram a doença morrem de outra causa e entram na conta. A regra antiga tinha um erro que **crescia sozinho**.

Três acertos merecem cópia. As duas medidas foram definidas por escrito, cada uma com a sua finalidade: tendência atual e quadro amplo. O texto técnico diz o que o número *não* é: ele conta mortes de pessoas com a infecção, e não necessariamente causadas por ela [@ukhsa2022, p. 4 e 7]. E a definição ganhou versão nova quando surgiu um caso difícil: em 2022, passou a contar a partir do episódio mais recente, para tratar as reinfecções, e a série anterior foi refeita [@ukhsa2022, p. 4 e 8].

O difícil é o que nenhuma nota técnica controla. Uma mudança correta, no meio de uma crise, chega às pessoas como "sumiram cinco mil mortes".

## Publicar os dois também é uma decisão
A França enfrentou um impasse parecido com o do clube no começo dos anos 1990. Uma lei contra o fumo previa aumentos fortes de preço, e havia a proposta de tirar o cigarro do índice de preços, para que o aumento não virasse inflação. Houve protesto. A decisão foi publicar dois índices, um com cigarro e outro sem, e deixar a escolha para quem negociava salários [@desrosieres2023, p. 2151].

O mesmo artigo conta uma tentativa mais ousada. Em 2007, um grupo de pesquisadores e militantes sustentou que procurar o "número real do desemprego" era inútil, porque existem várias situações de falta de trabalho, e propôs um conjunto pequeno de indicadores. Desrosières simpatiza com a ideia e explica por que ela teve pouco alcance: a noção antiga está inscrita nos debates sociais desde os anos 1930, e trocá-la exigiria uma rede de aliados muito maior [@desrosieres2023, p. 2152-2153].

Dois limites saem daí para quem escreve glossários. Publicar dois números funciona quando cada um tem nome próprio e quando quem lê precisa de fato escolher; vira fuga quando ninguém quis decidir. E uma definição melhor não vence sozinha. Ela precisa de alguém que troque o número no relatório que a diretoria já abre.

## Quem define, e quem paga
Definir é distribuir. O caso mais claro que encontramos é o de uma palavra que ninguém acha técnica: *urbano*.

No Brasil, o limite entre zona urbana e rural é fixado por lei municipal, e o próprio IBGE observa que esses limites atendem, em grande parte, a objetivos fiscais das prefeituras [@ibge2017, cap. 1]. Somando as áreas assim declaradas, o Censo de 2010 encontrou 84,4% da população em áreas urbanas [@ibge2011, tabela 7]. Em 2017, o instituto propôs classificar os municípios por densidade e acesso a centros. Nessa régua, 76,0% da população vivia em municípios predominantemente urbanos, e 60,4% dos municípios eram predominantemente rurais [@ibge2017, cap. 3].

As duas frases nem contam a mesma unidade: a primeira conta pessoas por endereço, e a segunda, pessoas por tipo de município. Mas foi a classificação nova que ganhou consequência. O Ministério da Saúde a adotou em portarias para repassar dinheiro aos municípios, e vieram as contestações. A resposta do IBGE, em 2023, tem duas partes: o estudo era uma primeira aproximação, e o uso para repasses era de única e exclusiva responsabilidade do ministério [@ibge2023, p. 1 e 3].

O instituto tem razão no papel, e o episódio mostra um buraco que glossário nenhum fecha sozinho. Uma definição feita para **estudar** passou a **pagar**, sem que ninguém fosse dono dessa passagem. É por isso que a ficha tem os campos "serve para" e "não serve para", e que alguém precisa ser avisado quando o uso muda.

O Reino Unido dá o exemplo da desconfiança acumulada. Entre 1979 e 1999, nove mudanças na cobertura da contagem mensal de quem recebia auxílio-desemprego foram grandes o suficiente para obrigar a refazer a série histórica [@hansard1999]. Uma delas, em outubro de 1982, trocou "inscritos na agência de emprego" por "quem recebe benefício" e tirou em média 190 mil pessoas da conta: 78 mil por registros mais precisos, 135 mil por excluir inscritos sem benefício, e 23 mil a mais por incluir pessoas com deficiência grave [@hansard1986]. A decomposição publicada é exemplar. Ainda assim, quando nove mudanças se somam, o público para de discutir desemprego e passa a discutir o termômetro.

Wendy Espeland e Mitchell Stevens chamam de **comensuração** o ato de pôr coisas diferentes na mesma régua, e a analisam como um modo de poder, com interesses em jogo quando alguém declara que algo não se compara [@espeland1998]. Na empresa, o gesto é discreto. Quem escreve a definição de "cliente satisfeito" ou "chamado resolvido" decide que trabalho aparece e que trabalho some.

A resposta não precisa ser recusar o número. Emmanuel Didier e Isabelle Bruno descrevem o caminho contrário: usar a estatística para criticar, mostrando as contradições de uma medida ou propondo outra [@didier2021, p. 82]. O Dieese fez isso em 1983. No clube, qualquer pessoa pode fazer, desde que o glossário diga como se propõe um termo.

## Um glossário inteiro que ninguém usa
Falta a falha mais comum, que não tem drama. Os termos foram definidos, revisados e publicados, e a reunião de segunda-feira continua igual.

Um retrato brasileiro recente ajuda a ver a distância. Igor Muniz da Silva, em dissertação de 2026 na Universidade de Brasília, analisou um questionário de maturidade de dados respondido pela segurança pública de 26 unidades da federação, com notas de 1 a 5. O tema "tomada de decisão baseada em dados" ficou com a maior média, 3,73. "Glossário de termos de negócio" ficou com 2,38, mediana 2, a terceira menor entre 30 temas [@silva2026, p. 42, 55 e 56]. O autor aponta que os estados adotam critérios diferentes para classificar crimes, o que torna precária a soma nacional [@silva2026, p. 67].

As duas notas juntas são o achado. As mesmas organizações se consideram fortes em decidir com dados e fracas em combinar o que os dados querem dizer. A ressalva é do próprio trabalho: a nota é autoavaliação, sem exigência de prova documental [@silva2026, p. 26]. Com que evidência trocar essa autoavaliação é assunto de [aula:maturdados].

::: limite Sinais de que o glossário virou enfeite
- Os termos mais consultados são os que ninguém disputa.
- Toda definição foi aprovada na primeira versão. Onde não houve discordância, provavelmente não houve leitura.
- A pessoa responsável descobre pela ata que é responsável.
- Nenhum termo foi aposentado.
- O relatório da diretoria não aponta para nenhuma entrada.
:::

# agora
## Exercícios do básico ao de qualificação
Todos os dados são inventados para a aula.

::: exercicio Discordância de conta ou de ideia
Diga o tipo de cada desacordo e o próximo passo.

(a) "Aluna formada" conta quem entregou o trabalho final ou quem já recebeu o diploma?

(b) O tempo de espera do posto é 22 minutos pelo sistema de senhas e 31 pelo cronômetro da recepção.

(c) "Livro disponível": inclui o que está na estante de consertos?

(d) Para a coordenadora, "projeto atrasado" é o que passou da data. Para o financeiro, é o que passou do orçamento.
:::
::: solucao
(a) Ideia, com duas datas legítimas. A secretaria acadêmica quer saber quem concluiu; a formatura quer saber quem tem o papel. Dois nomes: "concluiu" e "diplomada". Se um órgão público pede "formadas", use a definição dele.

(b) Conta. As duas pessoas querem a mesma ideia, a espera. Descubra onde cada relógio começa. Se a senha é retirada nove minutos depois da chegada, a diferença está explicada, e o início certo é a porta.

(c) Ideia, disfarçada de detalhe. Para o leitor, disponível é o que ele leva hoje: não inclui. Para o inventário, o livro existe e é da casa: "no acervo". Os dois termos resolvem.

(d) Ideia. São dois atrasos, de prazo e de custo. Juntar os dois em "atrasado" esconde a informação mais útil, que é qual deles aconteceu.
:::

::: exercicio Quanto os totais já dizem
Um curso tem 120 alunas com ficha. O sistema de presença conta 90 "ativas" e o de mensalidades conta 75. Entre que valores está o número de alunas ativas nos dois? Alguém propõe publicar 82,5. Quantas alunas, no mínimo e no máximo, estão em exatamente uma das listas?
:::
::: solucao
Pelo teorema, a parte comum tem no mínimo $90 + 75 - 120 = 45$ e no máximo 75.

As que estão em exatamente uma lista são $90 + 75 - 2k$, em que $k$ é a parte comum. Com $k = 75$, são 15. Com $k = 45$, são 75. A diferença dos totais, 15, é só o piso dos desacordos: podem existir 75 fichas para conversar.

O número 82,5 não tem regra que diga quem está nele. Antes da reunião, peça as duas listas de códigos.
:::

::: exercicio A regra de saída
O clube quer dar desconto na lanchonete ao "sócio frequente". Com a regra atual, quem fica 91 dias sem ir perde o desconto e o recupera na primeira visita. A gerente reclama de gente que entra e sai do benefício. Escreva uma regra de saída diferente da de entrada e aplique-a a este histórico de Ivo: visitas nos dias 0, 80, 175 e 180. O dia 0 é a primeira visita da vida dele.
:::
::: solucao
Uma regra possível: **entra** quem fizer 2 visitas em 90 dias; **sai** quem ficar 120 dias sem visita.

Ivo visita nos dias 0 e 80: são 2 visitas em 90 dias, e ele entra no dia 80. Entre 80 e 175 passam 95 dias, abaixo de 120, e ele permanece. No dia 180 continua dentro.

Pela regra antiga, ele teria entrado no dia 0, saído no dia 171, que é o 91º dia depois da visita do dia 80, e voltado no 175. Quatro dias fora, uma reclamação no balcão e nenhum ganho para o clube.

O preço da regra nova: ela tem memória. Para saber se Ivo é frequente hoje, não dá para olhar só a última visita; é preciso saber se ele já estava dentro. A consulta fica mais complexa, e a ficha precisa dizer isso. Compare com a norma bancária da seção "Linha a linha", que também exige mais para sair do que para entrar.
:::

::: exercicio Separar o clube da regra
Um centro cultural mudou a definição de "frequentador" em julho. Contagens:

| | junho | julho |
|---|---|---|
| versão 1 | 400 | 380 |
| versão 2 | 520 | 470 |

O boletim publicou "de 400 para 470: crescimento de 17,5%". Refaça a frase, pelos dois caminhos do teorema, e diga se eles concordam.
:::
::: solucao
Salto publicado: $470 - 400 = 70$.

Caminho 1: o centro mudou $380 - 400 = -20$; a regra mudou $470 - 380 = 90$. Soma: 70.

Caminho 2: o centro mudou $470 - 520 = -50$; a regra mudou $520 - 400 = 120$. Soma: 70.

Os caminhos não concordam no tamanho, porque a regra nova acrescentou 120 pessoas em junho e só 90 em julho. Concordam no sinal: **o público caiu**, 5,0% por uma regra ($20/400$) e 9,6% pela outra ($50/520$).

Frase honesta: "O público caiu entre 5% e 10% em julho, conforme a definição. O boletim passa a usar a versão 2, que inclui [quem], e a série desde janeiro foi recontada". A pergunta seguinte é quem são as 120 pessoas que só a versão 2 via, e por que 30 delas sumiram do efeito.
:::

::: exercicio Quando vale a pena combinar
Use o modelo da seção "Veja acontecer" com estes valores: uso de uma regra alheia custa 15 horas por mês no total; cada conversa entre áreas gasta 0,25 hora para esclarecer; manter duas definições custa 5 horas; um engano acontece em 1 de cada 10 conversas e estraga 6 horas. A partir de quantas conversas vale ter dois nomes? E a partir de quantas vale um só?
:::
::: solucao
Silêncio custa $0{,}1 \times 6\,c = 0{,}6c$. Dois nomes custam $0{,}25c + 5$. Nome único custa 15.

Silêncio e dois nomes empatam em $0{,}35c = 5$, isto é, $c \approx 14{,}3$. Dois nomes e nome único empatam em $0{,}25c = 10$, isto é, $c = 40$.

Até 14 conversas por mês, deixar como está é o mais barato. De 15 a 40, dois nomes. Acima de 40, um só. Falta conferir a hipótese frágil: se um único engano por ano pode gerar multa, o estrago médio de 6 horas não descreve o risco, e a primeira fronteira deixa de valer.
:::

::: exercicio Nível de qualificação: a definição que move dinheiro
Uma rede de 40 bibliotecas comunitárias divide uma verba anual de 400 mil reais em proporção ao número de "usuários ativos" que cada uma informa. Hoje não há definição escrita. Você recebe estes fatos:

1. A Biblioteca do Porto informa 2.000 e conta quem tem carteirinha. Pela regra "ao menos um empréstimo em 12 meses", teria 600.
2. A Biblioteca da Serra informa 500 e conta quem pegou livro no mês. Pela mesma regra de 12 meses, teria 900.
3. A Biblioteca do Trilho atende crianças que leem no local e quase não emprestam. Por empréstimo, teria 150. Por presença, 1.100.
4. As outras 37 somam hoje 27.500. Ninguém sabe que regra usam.
5. A diretoria quer "um número oficial até sexta-feira".
6. Uma analista propõe que um modelo de linguagem leia os regulamentos e "descubra a definição certa".

Escreva a recomendação para a diretoria, em até duas páginas. Mostre o que os dados permitem calcular e o que não permitem.
:::
::: solucao
**O que dá para calcular.** O total informado é $2.000 + 500 + 27.500 = 30.000$, mais o que o Trilho informa hoje, que o enunciado não diz. Se o Trilho informa por presença, o total é 31.100. Nesse cenário, a verba por usuário é $400.000 / 31.100 \approx 12{,}86$ reais, e o Porto recebe cerca de 25,7 mil. Se só o Porto passasse para 600, o total cairia para 29.700, e ele receberia cerca de 8,1 mil. A escolha da palavra vale mais de 17 mil reais para uma biblioteca.

**O que não dá.** Não é possível dizer quanto cada biblioteca receberia por uma regra comum, porque falta aplicar a mesma regra às outras 37. Uma tabela de "ganhadores e perdedores" feita agora seria inventada.

**O tipo de desacordo.** É de ideia antes de ser de conta. "Ativo" pode querer dizer inscrito, leitor de casa ou presente no espaço. A verba existe para quê? Se é para acervo, empréstimo faz sentido. Se é para manter portas abertas, presença. A diretoria decide a finalidade; a medida vem depois.

**Proposta para sexta-feira.** (1) Não publicar número oficial. Publicar a lista das regras em uso, com as 37 em aberto. (2) Decidir a finalidade da verba. (3) Pedir a cada biblioteca três contagens do mesmo mês: inscritos, com empréstimo em 12 meses, presentes. São definições separadas, e cada uma recebe nome próprio. (4) Manter neste ano a divisão atual, dita provisória, ou limitar a variação de cada unidade a uma faixa combinada. Mudar a regra e o dinheiro no mesmo dia garante que ninguém discuta a regra com calma. (5) Fixar a regra **antes** de circular a simulação com os valores.

**Sobre a presença.** Inclui o Trilho e abre um risco: contar cabeças na porta produz um número que se infla sem esforço. A definição precisa do procedimento, por exemplo duas semanas de contagem por semestre, com data sorteada.

**Sobre o modelo de linguagem.** Ele ajuda a extrair dos regulamentos as regras escritas e a apontar lacunas. Não pode "descobrir a certa", porque a certa depende da finalidade, e uma definição que distribui dinheiro reflete acordo entre pessoas. A pesquisa mostra ainda que a instrução dada muda a conclusão do modelo [@bertran2026, p. 3].

**Critérios de correção.** Excelente: separa finalidade de medida; recusa a tabela de ganhadores por falta de dado; propõe transição; trata o caso do Trilho sem reduzi-lo a "exceção"; define antes de simular. Suficiente: escolhe uma regra comum com justificativa e aviso prévio. Insuficiente: adota os 12 meses porque "é o padrão", tira média entre regras, ou publica valores por biblioteca com as 37 em aberto. Uma resposta que defenda empréstimo como regra única pode tirar nota máxima, se disser o que o Trilho perde e o que recebe em troca.
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Mostrar casos difíceis ao lado da definição melhora a concordância entre pessoas que classificam fichas?

**Método.** Escolha um termo em uso na sua organização e 40 fichas reais, sem dados pessoais, metade delas perto da linha. Sorteie os participantes em dois grupos. Um recebe a definição em uma frase. O outro recebe a mesma frase mais dois casos difíceis resolvidos, que não estão entre as 40 fichas. Meça a concordância com a resposta da pessoa responsável, separando fichas típicas e atípicas.

**Dado.** Com 15 pessoas por grupo, são 1.200 classificações. Elas não são independentes: analise por pessoa, ou com um modelo que trate pessoa e ficha como fontes de variação.

**Ameaças.** A responsável também erra; peça que ela classifique duas vezes, com uma semana de intervalo. Os casos mostrados podem ensinar a prova, e não o conceito; por isso nenhum deles pode se repetir. E pessoas que sabem que estão em um teste leem com mais cuidado do que leriam em uma terça-feira.

**O que mudaria a conclusão da aula.** Se os dois grupos empatarem nos casos atípicos, o campo "caso difícil" da ficha perde a sua justificativa principal.

# lembrar
## O que está provado, o que foi medido e o que é escolha
| Afirmação | Que tipo de apoio tem |
|---|---|
| Totais iguais não garantem listas iguais | Prova, nesta aula |
| O salto de uma troca de regra se separa em duas parcelas | Prova, nesta aula |
| Poder explicar o termo melhora as respostas em casos atípicos | Experimentos de laboratório e um de campo [@conrad1999] |
| Juntar dois vocabulários custa mais do que se prevê | Experimento com 11 sessões de estudantes [@weber2003] |
| Definição comum não compensa para todo dado | Modelo teórico e casos [@goodhue1992] |
| Uma linguagem eficiente é precisa no frequente e vaga no raro | Modelo matemático [@cremer2007] |
| Definição pronta e fora dos sistemas perde utilidade | Relato de casos de 1985 [@goodhue1986] |
| Onde pôr a linha dos 90 dias | Escolha de alguém, com motivo escrito |

::: debate O glossário ainda faz falta se um modelo de linguagem responde?
**Faz menos.** San Martín observa que um modelo explica o sentido de um termo em uma situação concreta, coisa que uma definição fixa não faz, e atende à dúvida de cada pessoa [@sanmartin2024, p. 3].

**Faz mais.** O mesmo artigo nota que o modelo dá respostas diferentes à mesma pergunta, o que é um problema quando se precisa de uma definição única, e que as definições com menos risco de desaparecer são as que fixam um acordo entre pessoas: normas, leis e a terminologia própria de uma organização [@sanmartin2024, p. 3-4].

**O que foi medido.** Michael Rumiantsau e Ivan Fokeev fizeram 100 perguntas de negócio a três modelos, com e sem um documento de 4 KB que descrevia medidas, convenções e ambiguidades. Os acertos subiram de 45,5% a 50,5% para 67,7% a 68,7% [@rumiantsau2026, p. 1]. Leia com três cuidados: os autores trabalham em uma empresa que vende esse tipo de camada; o juiz das respostas era um modelo da mesma família de dois dos avaliados, limite que eles declaram [@rumiantsau2026, p. 12]; e, com o documento, quase um terço das respostas continuou errado.

**A leitura da aula.** O modelo barateia escrever, comparar e procurar definições. O acordo continua caro, e é ele que vale.
:::

## Problemas em aberto
::: aberto Quanto vale uma definição comum, em dinheiro?
Os modelos dizem em que direção o valor muda. Não encontramos nesta busca um estudo que medisse, em empresas, o custo de um termo ambíguo antes e depois de um acordo.

*Como investigar.* Escolha uma organização que vá publicar definições em etapas, por área. Compare retrabalho, chamados e tempo de fechamento de relatórios entre as áreas que já receberam e as que ainda esperam. *Ameaça:* as áreas que entram primeiro costumam ser as mais organizadas. Sorteie a ordem, se deixarem.
:::

::: aberto Como perceber que uma definição envelheceu?
O termo continua igual e o mundo muda: surgem a venda pelo aplicativo, a reinfecção, a entrada pela garagem. Nos casos desta aula, o aviso veio de fora ou tarde.

*Como investigar.* Acompanhe a parcela de fichas perto da linha, mês a mês. Se ela cresce sem mudança de regra, a definição pode estar deixando de separar o que importa. *Ameaça:* a parcela também cresce por sazonalidade; compare com o mesmo mês do ano anterior.
:::

::: aberto Uma variação medida em máquinas ajuda a escrever regras melhores?
Bertran e colegas sugerem soltar muitos analistas automáticos sobre uma especificação publicada para revelar quanto do desacordo vem de escolhas que ficaram sem definir [@bertran2026, p. 1].

*Como investigar.* Dê a mesma entrada de glossário a vários modelos, peça a contagem e liste onde divergem. Depois verifique se as frases acrescentadas por causa disso também reduzem o desacordo entre pessoas. *Ameaça:* modelos treinados com textos parecidos podem concordar por parentesco, como os códigos da sepse.
:::

## Perguntas para a segunda-feira
1. Qual termo da última reunião teria duas listas diferentes se alguém pedisse os nomes?
2. Que decisão depende dele? Se nenhuma, deixe para depois.
3. A discordância é sobre a conta ou sobre a ideia?
4. Alguém de fora já definiu esse termo por lei, contrato ou norma?
5. Quais são os dois casos difíceis, e o que a regra diz deles?
6. O que acontece com os meses anteriores se a regra mudar?
7. Quem ganha se o número subir, e foi essa pessoa que escreveu a regra?

Quem responde às sete tem uma entrada de glossário melhor do que a maioria. Quem não consegue responder à segunda pode fechar o arquivo e tomar um café.
