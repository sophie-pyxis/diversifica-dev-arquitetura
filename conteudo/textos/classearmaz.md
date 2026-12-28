# ideia
## Uma classe é um contrato com vários preços
A primeira passada mostrou dois preços: guardar e ler. A definição completa tem cinco peças, e a página de cada provedor as espalha por abas diferentes.

::: definicao Classe de armazenamento, nesta aula
Uma **classe** é um conjunto de regras de cobrança e de promessa aplicado a cada objeto guardado. As regras são cinco: preço de guarda por GB e por mês, preço de leitura por GB, preço por operação, tempo mínimo cobrado e tamanho mínimo cobrado. A promessa tem duas partes: em quanto tempo o dado volta e com que frequência ele está disponível.
:::

A definição é da aula. O Google descreve a classe de um jeito mais seco e revelador: um metadado, que cada objeto carrega e que afeta a disponibilidade e o modelo de preço [@gcpclasses]. Repare no que isso quer dizer. Mudar de classe pode não mover o arquivo de lugar nenhum. Muda a etiqueta que diz como ele será cobrado.

Os três maiores provedores usam a mesma forma com números diferentes. Li as páginas em 28 de dezembro de 2026.

| Regra | AWS | Azure | Google |
|---|---|---|---|
| tempo mínimo das classes frias | 30, 90 e 180 dias | 30, 90 e 180 dias | 30, 90 e 365 dias |
| tamanho mínimo cobrado | 128 KB em três classes | a página de camadas não cita nenhum | nenhum |
| a mais fria responde | em horas | em até 15 horas | em baixa latência |
| ler a classe fria | cobrado por GB | cobrado por GB | cobrado por GB |

As fontes são a lista de preços e a documentação da AWS [@s3precos; @s3ciclo], a visão geral de camadas da Azure [@azurecamadas] e a página de classes do Google [@gcpclasses]. Três nomes parecidos escondem três contratos. A classe mais fria do Google responde sem espera e prende por um ano. A mais fria da Azure prende por meio ano e pode levar 15 horas para devolver o arquivo. Uma regra copiada de uma nuvem para outra muda de sentido no caminho.

## O preço por gigabyte é uma escolha de quem vende
Por que existe uma classe barata? Há duas respostas, e as duas são verdadeiras em parte.

**A resposta da engenharia: ela custa menos para manter.** Guardar um dado que ninguém lê pede disco, e quase não pede braço de disco, rede nem processador. A pesquisa mostra dois modos de aproveitar isso.

O primeiro é **repetir menos**. O Facebook guardava cada foto no equivalente a 3,6 cópias: três réplicas, cada uma com uma proteção extra de 1,2. Para o conteúdo que já esfriou, a equipe construiu outro sistema. Ele divide o dado em dez blocos, soma quatro de proteção e combina centros de dados diferentes. O gasto caiu para 2,8 e depois para 2,1 cópias equivalentes, sem abrir mão de resistir à queda de um centro de dados [@muralidhar2014, p. 383-384, 387]. Confira: $3{,}6 = 3 \times 1{,}2$, e $2{,}1 = 14/10 \times 1{,}5$. São 42% menos disco para a mesma foto.

O segundo é **ligar menos**. A Microsoft Research montou um armário com 1.152 discos em que só 8% podem girar ao mesmo tempo. Energia, refrigeração e rede foram dimensionadas para isso [@balakrishnan2014, p. 351]. O armário fica mais barato porque *não consegue* atender muita gente de uma vez.

```svg alt="Duas fileiras de discos para guardar uma foto: em cima 3,6 discos para o conteúdo quente; embaixo 2,1 discos para o conteúdo que esfriou" legenda="Cada quadrado cheio é um disco inteiro de dado por disco de foto. O desenho de baixo guarda com a mesma tolerância a quedas e suporta menos leituras."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="24" y="30" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">quente: muita leitura</text><rect x="24" y="42" width="54.0" height="54" rx="4" fill="#fb8b8b"/><rect x="24" y="42" width="54" height="54" rx="4" fill="none" stroke="#fb8b8b" stroke-width="2"/><rect x="86" y="42" width="54.0" height="54" rx="4" fill="#fb8b8b"/><rect x="86" y="42" width="54" height="54" rx="4" fill="none" stroke="#fb8b8b" stroke-width="2"/><rect x="148" y="42" width="54.0" height="54" rx="4" fill="#fb8b8b"/><rect x="148" y="42" width="54" height="54" rx="4" fill="none" stroke="#fb8b8b" stroke-width="2"/><rect x="210" y="42" width="32.4" height="54" rx="4" fill="#fb8b8b"/><rect x="210" y="42" width="54" height="54" rx="4" fill="none" stroke="#fb8b8b" stroke-width="2"/><text x="290" y="66" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">3,6 discos</text><text x="290" y="88" font-size="15" text-anchor="start" fill="#a9b7c6">para 1 de dado</text><text x="24" y="142" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">já esfriou: pouca leitura</text><rect x="24" y="154" width="54.0" height="54" rx="4" fill="#6aaeff"/><rect x="24" y="154" width="54" height="54" rx="4" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="86" y="154" width="54.0" height="54" rx="4" fill="#6aaeff"/><rect x="86" y="154" width="54" height="54" rx="4" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="148" y="154" width="5.4" height="54" rx="4" fill="#6aaeff"/><rect x="148" y="154" width="54" height="54" rx="4" fill="none" stroke="#6aaeff" stroke-width="2"/><text x="290" y="178" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">2,1 discos</text><text x="290" y="200" font-size="15" text-anchor="start" fill="#a9b7c6">para 1 de dado</text></svg>
```

O preço de leitura, nessa resposta, é a sombra de um limite físico. A classe fria tem pouco braço, e a taxa afasta quem precisaria de muito.

**A resposta da economia: ela separa clientes.** Quem vende não sabe quem lê muito e quem lê pouco. Se oferecer um preço só, perde os clientes de arquivo ou deixa dinheiro na mesa com os outros. Uma saída antiga é publicar um cardápio e deixar cada um se escolher. Deneckere e McAfee estudaram o caso extremo: fabricantes que estragam de propósito uma parte da produção para vender mais barato a quem paga menos. Segundo o resumo do artigo, isso acontece muito, e pode terminar melhor para todos [@deneckere1996].

Um exemplo com números inventados mostra a engrenagem. Há dois clientes, cada um com mil GB. O arquivo lê 100 GB por mês e aceita pagar até 60. A produtora lê 2.000 GB e aceita pagar até 110.

| O que o provedor oferece | O arquivo paga | A produtora paga | Receita |
|---|---|---|---|
| um preço só, 110 | nada, vai embora | 110 | 110 |
| um preço só, 60 | 60 | 60 | 120 |
| padrão a 100, ou fria a 50 mais 0,04 por GB lido | 54, na fria | 100, na padrão | 154 |

O cardápio rende mais e ainda atende os dois. Tire a taxa de leitura e ele desmonta: a produtora iria para a classe de 50. **A taxa de leitura é a cerca que mantém cada cliente na sua classe.** Ela pode existir mesmo que ler não custe nada a mais a quem vende.

A classe fria é um produto estragado de propósito? A documentação pública não permite saber. Há um indício em cada direção. O Google afirma que todas as suas classes têm a mesma durabilidade e a mesma resposta rápida [@gcpclasses], o que sugere que a diferença está mais na tarifa do que na máquina. O armário dos 8% mostra que existe máquina diferente. Esta leitura é da aula, e nenhum provedor publica o custo interno.

A dúvida tem uso prático. Se a taxa de leitura cobre um limite físico, ela tende a ficar. Se ela separa clientes, pode ser **negociada** em contrato grande. Vale perguntar.

## A ideia nasceu com um relógio, em 1987
A conta da Ipê tem uma antepassada famosa. Em 1987, Jim Gray e Franco Putzolu perguntaram quando compensa manter uma página de dados na memória, cara, em vez de buscá-la no disco, barato e lento. A resposta virou lema: cinco minutos. Dez anos depois, Gray e Goetz Graefe refizeram a conta em uma fórmula de uma linha [@gray1997, p. 2]:

$$ T = \frac{\text{páginas por MB}}{\text{leituras por segundo por disco}} \times \frac{\text{preço do disco}}{\text{preço do MB de memória}} $$

Com os números de 1997, 128 páginas por MB, 64 leituras por segundo, 2.000 dólares o disco e 15 o MB de memória, $T = 2 \times 133 = 266$ segundos. Dado relido antes disso merece memória. Depois disso, disco.

Leia a fórmula com calma, porque ela explica esta aula. O primeiro fator é de tecnologia, e o segundo, de preço. Em dez anos os dois mudaram dez vezes, em sentidos opostos, e o resultado quase não saiu do lugar [@gray1997, p. 3]. O número ficou famoso, e a parte útil é o método: **a fronteira entre duas camadas é um intervalo entre leituras, e ele se recalcula quando os preços mudam**.

Vire a conta da Ipê do avesso e ela tem a mesma forma. O empate em 1,25 leitura por mês é o mesmo que uma leitura a cada 24 dias. A Ipê tem a sua regra dos 24 dias. Com os preços públicos da AWS na Virgínia, de 14 de dezembro de 2026, a fronteira entre a classe padrão e a de acesso pouco frequente fica em 29 dias. Em São Paulo, com outros preços, fica em 16 [@s3precos].

Uma equipe de empresas de memória e de Stanford refez a conta de Gray para as máquinas de inteligência artificial de hoje e avisa que o intervalo entre memória e flash caiu de minutos para poucos segundos [@zhang2025, p. 1]. A regra famosa envelheceu, e a conta continua de pé.

## Mover arquivos frios é um trabalho de quarenta anos
Em 1981, Alan Jay Smith publicou um estudo com 13 meses de uso real de arquivos em disco. Queria saber quais mandar para a fita. A conclusão do resumo cabe na sua regra de ciclo de vida: funcionam bem os critérios que juntam **o tamanho do arquivo e o tempo desde o último uso**. Um deles é aceitável e quase não exige conta: multiplique os dois e mova o maior produto [@smith1981].

Repare no que as regras de hoje costumam esquecer. Elas perguntam a idade e deixam o tamanho de fora. Smith já sabia que mover um arquivo grande e parado rende mais do que mover mil pequenos.

Em 1993, Ethan Miller e Randy Katz olharam dois anos de um centro de pesquisa do clima nos Estados Unidos, com mais de 900 mil arquivos. Metade deles nunca foi lida no período, e outros 25% foram lidos uma vez só. E 44% tinham sido escritos uma vez e nunca lidos [@miller1993, p. 429]. O estudo traz uma frase para guardar: as leituras oscilavam muito mais que as escritas, porque quem lê é gente, e quem escreve é máquina [@miller1993, p. 421].

Trinta anos depois, o arquivo morto da Microsoft repetiu o retrato em outra escala: para cada MB lido, 47 foram escritos [@silica2023, p. 3]. A humanidade guarda muito mais do que relê. A novidade da nuvem é que o preço dessa sobra aparece todo mês.

## Os arquivos de papel já tinham três classes
Quem cuida de documentos conhece isso há mais tempo que a computação. Em 1940, Philip Brooks propôs olhar o documento como algo que tem uma vida, em uma reunião de arquivistas em Washington [@costafilho2016, p. 43]. Dali saiu a prática de levar o papel menos usado para depósitos afastados e baratos, e de decidir depois se ele seria destruído ou guardado para sempre.

A lei brasileira de arquivos fixou três nomes. O documento **corrente** está em curso ou é consultado com frequência. O **intermediário** já não é de uso corrente e espera a hora de ser eliminado ou recolhido. O **permanente** tem valor histórico, de prova ou de informação e deve ser preservado [@lei8159, art. 8]. A definição de corrente usa a mesma medida desta aula: a frequência da consulta.

A semelhança é grande, e a diferença ensina mais.

| | Classe na nuvem | Idade do documento |
|---|---|---|
| o que define | preço de guardar e de ler | uso e valor |
| quem decide | quem paga a conta | uma comissão, com regra escrita |
| o que pergunta | quantas vezes será lido? | para que serve, e a quem? |
| como termina | não diz | eliminação ou guarda permanente |

A última linha é a lacuna que a nuvem deixa aberta. Uma regra de classe diz para onde o arquivo vai aos 60 dias. Ela não diz se ele deveria existir aos 60 anos.

E a arquivologia já criticou o próprio modelo. Cássio Costa Filho, em dissertação na UnB, conclui que o ciclo vital é uma base real da área e que ele fica estreito para documentos digitais: as fases são demarcadas demais, e o caminho é linear [@costafilho2016, p. 8]. Um documento digital pode ser corrente para uma pessoa e histórico para outra na mesma tarde. A escola australiana responde com um modelo contínuo, sem portas entre as fases. Guarde a crítica: ela volta quando perguntarmos **frio para quem**.

## As bibliotecas fizeram a mesma conta com livros
Bibliotecas universitárias também ficaram sem prateleira, e também construíram um depósito afastado. Paul Courant e Matthew Nielsen calcularam quanto custa manter um livro para sempre, em valor de hoje, nos dois lugares [@courant2010, p. 91]:

| Em dólares de 2009, por livro | Estante aberta | Depósito denso |
|---|---|---|
| prédio, manutenção, limpeza, energia e equipe | 137,31 | 19,32 |
| circulação | 4,58 | 9,45 |
| total | 141,89 | 28,77 |

A primeira linha é a guarda e a segunda, a leitura. A estrutura é a da classe fria: guardar cai para um sétimo, e buscar encarece. Encarece mais do que a tabela mostra, porque os dois lugares têm usos diferentes. Os autores supõem que 13% dos livros da estante e 2% dos do depósito circulam por ano [@courant2010, p. 95]. Por empréstimo, o depósito custa umas 13 vezes mais.

Dá para achar o empate, que o texto não calcula. Um empréstimo por ano, para sempre, custa $4{,}58/0{,}13 = 35$ na estante e $9{,}45/0{,}02 = 473$ no depósito. A guarda poupa 118. Divida 118 por 438 e chegue a 0,27: um empréstimo a cada quatro anos, mais ou menos. Os livros lidos menos que isso custam menos no depósito.

O livro ensina algo que o arquivo digital esconde. Quando a Universidade de Chicago discutiu seu depósito, uma comissão de docentes defendeu mantê-lo **dentro** do campus, para que a pesquisa tivesse acesso imediato a coleções integradas [@courant2010, p. 25]. O custo por livro não mudou de fórmula. Mudou quem estava sentado à mesa quando ela foi usada.

## Quatro vizinhas que não são a mesma coisa
**Cópia de segurança** protege contra perda. Uma classe fria não é uma cópia: apagou, sumiu nas duas.

**Retenção** diz até quando guardar. A classe diz como cobrar enquanto se guarda. O prazo do dado é assunto de [aula:custodados].

**Cache** faz uma segunda cópia perto de quem lê, e a original continua onde estava. A classe muda a original.

**Compressão** reduz os gigabytes, e a conta de qualquer classe cai junto. Ela costuma vir antes da troca de classe, porque ajuda na guarda *e* na leitura.

# imagine
## O que o depósito acerta
O depósito acerta no principal: aluguel e visita são cobranças separadas, e quem decide precisa das duas. Acerta também no mês mínimo, que castiga quem entra e sai depressa.

E acerta em algo que a primeira passada não disse. O depósito é longe **por escolha de quem aluga barato**. O terreno afastado é o que permite o preço. A distância é um custo e é a causa do desconto.

## O que ele esconde
**No depósito, você vê a caixa antes de viajar.** Na nuvem, um programa lê por você. Uma busca, um antivírus ou um relatório novo podem abrir o acervo inteiro em uma noite, e ninguém sente a viagem.

**A visita ao depósito tem um preço por ida.** A leitura na nuvem é cobrada por peso. Trazer o acervo todo custa o acervo todo, mesmo em um clique.

**O depósito cobra por espaço, e uma caixa pequena é barata.** Na classe fria com tamanho mínimo, mil envelopes pagam como mil caixas.

**Quem paga a viagem é quem guardou.** Em uma empresa, quem escolhe a classe quase nunca é quem precisa ler. Na história, Fábio move, e Inês pensa duas vezes. A imagem do armário tem uma pessoa só, e o problema real tem duas.

# preveja
## Dois erros opostos convivem na mesma equipe
Quem vê a tabela da Ipê costuma apostar na classe fria, porque compara o único número que está impresso em negrito. É um erro de atenção: o preço de guarda é um número da página, e o volume de leitura precisa ser procurado em casa.

Existe o erro contrário, e ele foi medido fora da computação. Stefano DellaVigna e Ulrike Malmendier acompanharam 7.752 pessoas em três academias dos Estados Unidos, por três anos. Dava para pagar por mês, com uso livre, ou por visita. Quem escolheu a mensalidade de mais de 70 dólares foi, em média, 4,3 vezes por mês e pagou mais de 17 dólares por visita. O passe avulso saía por 10 [@dellavigna2006, p. 694]. Oito em cada dez mensalistas teriam gasto menos pagando por visita [@dellavigna2006, p. 695].

A explicação que os autores preferem é excesso de confiança. Quem se matriculava previa 9,5 visitas por mês e fazia 4,2 [@dellavigna2006, p. 695].

A classe padrão é a mensalidade: paga-se mais para não pagar por uso. A classe fria é o passe avulso. A tradução para a nuvem é desta aula, e o mecanismo combina com o que se ouve em reunião: "deixa na padrão, a gente vai precisar". Precisar é uma previsão, e previsões sobre o próprio uso futuro costumam vir altas.

| Erro | Frase típica | O que falta | Quem paga |
|---|---|---|---|
| olhar só a guarda | "metade do preço, move tudo" | o volume lido | quem lê |
| superestimar o uso | "deixa, vamos precisar" | a data da última leitura | quem paga a fatura |

Os dois se corrigem com o mesmo dado, o registro de acesso. É por isso que a quinta linha da folha decide.

## Por que quase ninguém propõe apagar
Na conversa da Ipê, as três opções eram mover tudo, mover parte e deixar como está. Faltou a quarta. Ninguém perguntou se as gravações de um cliente que saiu em 2021 deveriam existir.

A psicologia tem estudado esse silêncio. Nick Neave, Pam Briggs, Kerry McKellar e Elizabeth Sillence criaram um questionário sobre acúmulo digital no trabalho e o aplicaram a 424 pessoas e, depois, a outras 203. Acumular foi comum nas duas amostras. Dois fatores apareceram: a dificuldade de apagar, ligada a sentimento, e o acúmulo, visto como a saída prática e de menor esforço [@neave2019, p. 16].

O achado que mais interessa aqui é outro. Quem tinha **responsabilidade por proteção de dados** guardava mais. Essas pessoas também concordavam mais com duas frases: tenho medo de apagar algo importante sem querer, e sinto uma responsabilidade profissional por estes arquivos [@neave2019, p. 14]. Quem deveria apagar é quem mais tem a perder se apagar errado.

São respostas a questionário, de gente recrutada por uma empresa de pesquisa, e o estudo mostra associação, e não causa. A leitura desta aula: a classe fria é atraente **porque** adia a decisão difícil. Ela transforma "devemos ter isto?" em "quanto custa manter isto?", e a segunda pergunta não põe ninguém em risco. Uma boa política tira o peso da pessoa: prazo escrito, uma dona do dado que assina e um período em que o apagado ainda pode voltar.

## Quanto custa errar a previsão
Suponha que você erre. Acha que um conjunto será lido 0,5 vez por mês, manda para a classe fria, e ele é lido 1,5. Quão grave é?

::: teorema O preço de um erro de classe
Sejam duas classes com guardas $g_q > g_f$, leitura gratuita na primeira e a $\ell$ por GB na segunda, e seja $r^* = (g_q - g_f)/\ell$ o empate. Se o conjunto é lido $r$ vezes por mês e está na classe errada, a perda por GB e por mês é exatamente $\ell\,\lvert r - r^*\rvert$.
:::

::: demonstracao
O custo na quente é $g_q$ e na fria é $g_f + \ell r$. A diferença é $g_f + \ell r - g_q = \ell r - \ell r^* = \ell\,(r - r^*)$. Se $r > r^*$, a fria é a errada e custa $\ell(r - r^*)$ a mais. Se $r < r^*$, a errada é a quente, e o excesso é $\ell(r^* - r)$.
:::

No exemplo, a perda é $0{,}04 \times (1{,}5 - 1{,}25) = 0{,}01$ por GB. Em mil GB, 10 por mês. A previsão errou por três vezes, e o prejuízo foi de 10 sobre 100.

A fórmula diz onde gastar esforço. **Perto do empate, errar quase não custa.** Longe dele, custa muito e é difícil errar, porque a diferença salta aos olhos. Quem pede um modelo caro para decidir os casos duvidosos está comprando precisão bem onde ela vale menos.

Um experimento chega ao mesmo lugar. Andrzej Jackowski, em tese de doutorado na Universidade de Varsóvia, construiu um sistema de cópias de segurança que escolhe entre classe quente e fria para cada pedaço de dado, a partir da frequência esperada de leitura. Depois estragou a previsão de propósito, dez vezes para cima e dez vezes para baixo. O custo ficou perto do que se obtém com a previsão perfeita [@jackowski2023, p. 76]. Na média dos seus testes, usar só a classe quente saía 61% mais caro que misturar, e só a fria, 30% [@jackowski2023, p. 76]. São cargas sintéticas de cópias de segurança. A direção do resultado é a do teorema: separar importa muito, e acertar a casa decimal, pouco.

# rodar
## Com três classes, o melhor preço é uma linha quebrada
A conversa da Ipê comparou duas classes. Os provedores vendem cinco ou mais. A regra se generaliza sem perder a forma: cada classe é uma reta, e você quer estar sempre na mais baixa.

Acrescente uma terceira classe inventada, a **gelada**: 0,01 para guardar e 0,12 por GB lido. A conta de mil GB, conforme a leitura:

| Leituras do acervo por mês | Padrão | Fria | Gelada | Melhor |
|---|---|---|---|---|
| 0 | 100 | 50 | 10 | gelada |
| 0,25 | 100 | 60 | 40 | gelada |
| 0,5 | 100 | 70 | 70 | empate |
| 0,75 | 100 | 80 | 100 | fria |
| 1,25 | 100 | 100 | 160 | empate |
| 2 | 100 | 130 | 250 | padrão |

```svg alt="Três retas: padrão, horizontal em 100; fria, que sobe de 50; gelada, que sobe de 10 mais inclinada. Uma linha grossa segue sempre a mais baixa e muda de reta em 0,5 e em 1,25 leitura" legenda="Siga a linha grossa da esquerda para a direita. Ela troca de reta duas vezes. Cada classe só vale no trecho em que é a mais baixa."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M56 24V236H386" fill="none" stroke="#64748b" stroke-width="2"/><path d="M56 136L384 136" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 5"/><path d="M56 186L384 104" fill="none" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 5"/><path d="M56 226L312 34" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><path d="M56 226L136 166" fill="none" stroke="#34d399" stroke-width="6"/><path d="M136 166L256 136" fill="none" stroke="#c084fc" stroke-width="6"/><path d="M256 136L384 136" fill="none" stroke="#6aaeff" stroke-width="6"/><circle cx="136" cy="166" r="8" fill="#facc15"/><circle cx="256" cy="136" r="8" fill="#facc15"/><text x="140.0" y="194.0" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">0,5</text><text x="256.0" y="166.0" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">1,25</text><text x="350" y="158.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">padrão</text><text x="362" y="98.0" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">fria</text><text x="219.2" y="86.0" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">gelada</text><text x="56" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="216" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="376" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="48" y="191.0" font-size="15" text-anchor="end" fill="#a9b7c6">50</text><text x="48" y="141.0" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><text x="48" y="91.0" font-size="15" text-anchor="end" fill="#a9b7c6">150</text><text x="220" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">leituras do acervo por mês</text></svg>
```

O programa abaixo faz a mesma escolha. Mude os preços para os da sua nuvem e veja onde as trocas acontecem.

```python rodar
classes = {
    "padrão": (0.10, 0.00),
    "fria": (0.05, 0.04),
    "gelada": (0.01, 0.12),
}


def conta(classe, leituras):
    guarda, leitura = classes[classe]
    return guarda + leitura * leituras


for leituras in [0, 0.25, 0.4, 0.75, 1.2, 2]:
    melhor = min(classes, key=lambda c: conta(c, leituras))
    valor = conta(melhor, leituras) * 1000
    print(f"{leituras:5.2f} leituras: {melhor:7} {valor:6.1f}")
```

A linha grossa tem uma propriedade que decide muita coisa, e ela merece prova.

::: teorema A conta ótima é côncava
Seja $m(r)$ o menor custo, entre todas as classes, de guardar um GB lido $r$ vezes por mês. Se cada classe $i$ custa $g_i + \ell_i r$, então $m$ é côncava: para $0 \le \alpha \le 1$,
$$ m(\alpha r_1 + (1-\alpha) r_2) \ge \alpha\, m(r_1) + (1-\alpha)\, m(r_2) $$
:::

::: demonstracao
Seja $i$ a classe mais barata no ponto médio $\alpha r_1 + (1-\alpha) r_2$. Como a reta é reta, o custo de $i$ ali é $\alpha(g_i + \ell_i r_1) + (1-\alpha)(g_i + \ell_i r_2)$. Cada parêntese é o custo de uma classe em $r_1$ ou em $r_2$, e por isso é pelo menos $m(r_1)$ ou $m(r_2)$. Substitua e a desigualdade aparece.
:::

Traduza. $m$ no ponto médio é o que você paga quando trata dois conjuntos como um só, com a leitura média. A soma da direita é o que paga quando separa. **Separar conjuntos com leituras diferentes nunca piora a conta de guarda e leitura.** Pode empatar, quando os dois cairiam na mesma classe.

É por isso que a segunda opção da Ipê ganhou. A média do acervo é de 2 leituras, e a classe certa para 2 é a padrão: 100. Separado, o acervo antigo tem 0,5 leitura e o novo tem 4,25. A conta desce para 82. Os 18 são o valor de saber a diferença entre os dois.

A distribuição real das leituras é muito desigual. Em um grande acervo corporativo, a equipe da Adobe viu poucos conjuntos concentrarem os acessos e a maioria receber quase nenhum [@mukherjee2023, p. 1]. Quanto mais desigual, maior o valor de separar. A média é o pior resumo possível de um acervo assim.

## O cardápio pesa mais do que a previsão
A mesma equipe da Adobe publicou uma tabela que merece ser lida linha por linha. Para uma conta com cerca de 700 TB em 760 conjuntos de dados, ela comparou modos de escolher a classe. O número é a economia em relação a deixar tudo na quente [@mukherjee2023, p. 6].

| Como se escolhe | Meses | Economia |
|---|---|---|
| quente, se foi lido nos últimos dois meses | 4 | 2,7% |
| quente, se foi lido no último mês | 4 | 3,3% |
| repetir a melhor classe do mês anterior | 2 | 5,1% |
| duas classes, leitura **prevista** por modelo | 4 | 13,58% |
| duas classes, leitura **conhecida** de antemão | 4 | 13,62% |
| duas classes, leitura conhecida | 6 | 15,4% |
| três classes, com a de arquivo, leitura conhecida | 6 | 43,8% |

Três recados. **Foi lido há pouco** é uma pista fraca: a regra que toda ferramenta oferece rende um quinto do que rende o modelo. **Adivinhar melhor não ajuda mais**: entre prever e saber o futuro há 0,04 ponto. **Uma classe a mais** quase triplica o ganho. Quem discute que modelo usar, com duas classes na mesa, está na conversa errada.

Os limites. É uma conta, de uma empresa, e os números de seis meses são projeções. A regra simples perde em parte porque olha a última leitura e esquece o tamanho. E a classe de arquivo demora horas, o que nem todo conjunto aceita.

No Brasil, a tese de doutorado de Flávio Motta, defendida em janeiro de 2026 na Universidade Federal de Viçosa, comparou 13 algoritmos com registros reais do Dropbox. O resumo relata até 37% de economia com duas classes e até 40% com três [@motta2026]. Ali, a terceira classe acrescentou pouco. As duas pesquisas usam preços, dados e bases de comparação diferentes, e por isso os percentuais não se comparam. O que se leva é a pergunta: quanto do ganho vem da previsão, e quanto do cardápio?

## Quanto separar: a etiqueta também tem preço
Se separar nunca piora, por que não decidir arquivo por arquivo? Porque o teorema só fala de guarda e leitura. Acompanhar cada objeto custa.

A AWS e o Google vendem esse serviço pronto. O programa vigia a última leitura de cada objeto e o muda de camada sozinho. O preço publicado nos dois é igual: 0,0025 dólar por mês para cada mil objetos [@s3precos; @gcpprecos]. Em troca, a leitura das camadas automáticas de resposta rápida não tem taxa por GB na AWS.

Quando compensa? Na Virgínia, descer da camada frequente para a pouco frequente poupa 0,0105 por GB. A vigia custa 0,0000025 por objeto. Divida: o objeto precisa ter pelo menos 238 KB para a vigia se pagar, parado, nessa primeira descida. Na camada seguinte, a poupança sobe para 0,019, e o limite cai para 132 KB. É uma conta desta aula, e ela ajuda a entender por que os dois provedores deixam os objetos de menos de 128 KB fora da vigia, e fora da taxa.

Esse serviço tem um parente conhecido: o **seguro**. Você paga uma quantia pequena e certa para não precisar prever. Vale quando ninguém sabe como o dado será lido. Perde quando a resposta é óbvia: um registro que a lei manda guardar e ninguém abre não precisa de vigia.

## O mês ruim tem data desconhecida e tamanho conhecido
A opção vencedora da Ipê custa 82 em um mês comum. A folha avisa que um mês com releitura do acervo passa de 100. Quanto isso pesa?

A parte antiga custa 30 de guarda e 12 de leitura. Reler os 600 GB acrescenta 24. Suponha, com número inventado, que em cada mês haja 5% de chance de alguém pedir o acervo inteiro. O custo médio esperado sobe $0{,}05 \times 24 = 1{,}2$ por mês. É quase nada, e a decisão continua a mesma.

O orçamento, porém, não vive de médias. A chance de haver **pelo menos um** mês ruim em doze é $1 - 0{,}95^{12} = 46\%$. Quase um cara ou coroa. Se ninguém avisou, esse mês vira uma reunião sobre "o erro da classe fria", e alguém devolve tudo para a padrão.

Daí sai uma regra de convivência: a **escolha** usa a média, e o **aviso** usa o pior mês. Escreva os dois números na mesma linha. "Custa 82, e em um ano há perto de metade de chance de um mês de 106."

## Não saber o futuro custa no máximo o dobro
Falta o caso mais comum. O arquivo está parado há dez dias na classe quente. Ele será lido amanhã, ou nunca mais. Move agora ou espera?

O problema é famoso na teoria dos algoritmos com o nome de **aluguel de esquis**. Quem está de férias na neve não sabe quantos dias vai esquiar. Alugar custa um pouco por dia, e comprar custa muito de uma vez. A regra conhecida é alugar até o gasto igualar o preço da compra, e então comprar. Ela nunca gasta mais que o dobro de quem adivinha o futuro, e nenhuma regra fixa faz melhor [@kumar2018, p. 2].

Na Ipê, cada mês parado na classe quente desperdiça $\delta = 0{,}05$ por GB. Mudar para a fria e depois precisar ler uma vez custa $K = 0{,}04$. A regra manda esperar $K/\delta = 0{,}8$ mês, ou 24 dias parado.

::: teorema Espere o que custaria errar
Um arquivo fica parado por um tempo $X$ que ninguém conhece. Esperar na classe quente custa $\delta$ por mês. Mover custa $K$, uma vez. A regra "mova depois de $T = K/\delta$ sem leitura" gasta no máximo o dobro do que gastaria quem soubesse $X$.
:::

::: demonstracao
Quem sabe $X$ gasta o menor entre $\delta X$, se espera sempre, e $K$, se move logo. Dois casos.
Se $X \le T$, a regra nunca move e gasta $\delta X$. Como $\delta X \le \delta T = K$, isso é o melhor possível.
Se $X > T$, a regra espera e move: gasta $\delta T + K = 2K$. O melhor possível é $K$, porque $\delta X > K$. A razão é 2.
:::

A mesma conta avalia qualquer outra espera. Se a regra for mover aos 60 dias, e o arquivo nunca mais for lido, ela gasta $0{,}05 \times 2 + 0{,}04 = 0{,}14$, contra 0,04 de quem soubesse: 3,5 vezes. Isso parece condenar os 60 dias da Ipê, e não condena. O teorema protege contra o pior caso, para quem **não sabe nada**. A Ipê sabe algo: olhou os registros e viu a leitura cair naquela idade.

E existe um meio-termo entre não saber nada e confiar na previsão. Ravi Kumar, Manish Purohit e Zoya Svitkina mostraram como usar uma previsão no aluguel de esquis sem ficar refém dela. Um botão $\lambda$, entre 0 e 1, regula a confiança. Se a previsão acertar, o gasto fica em até $1 + \lambda$ vezes o ideal. Se ela for péssima, não passa de $1 + 1/\lambda$ [@kumar2018, p. 2]. Com $\lambda = 0{,}5$, o melhor caso é 1,5 e o pior é 3. Confiança tem preço, e aqui ele está escrito.

Para arquivos de usuários, Mingyu Liu, Li Pan e Shijun Liu propuseram uma regra sorteada, com garantia calculada, e a testaram em uma simulação com registros reais de acesso a vídeos [@liu2021]. O sorteio ajuda porque impede que o pior caso seja sempre o mesmo.

# linhas
## Linha 2: "ler não é cobrado" vale até a porta
A classe padrão da folha não cobra leitura. Nas nuvens reais, ela não cobra *recuperação* por GB. Ainda há o preço por requisição e, se o dado sair da região ou da nuvem, o preço do transporte. Os dois contam a mais em qualquer classe. O transporte é o assunto de [aula:egresscusto], a próxima aula deste bloco.

A requisição quase sempre é pequena, com uma exceção que derruba projetos: muitos arquivos minúsculos. Em um serviço comercial de arquivo morto da Microsoft, 58,7% das leituras eram de arquivos de até 4 MB, e juntas elas somavam 1,2% dos bytes lidos [@silica2023, p. 3]. Quem cobra por GB quase não vê essas leituras. Quem cobra por operação só vê elas.

## Linha 3: o segundo preço muda de lugar com a região
Uma empresa brasileira lê um guia escrito nos Estados Unidos e copia a regra. A tabela mostra o que ela copia. Preços da lista pública da AWS de 14 de dezembro de 2026, primeira faixa, em dólar por GB [@s3precos].

| Classe do S3 | Virgínia, guarda | São Paulo, guarda | Leitura, nas duas |
|---|---|---|---|
| Standard | 0,0230 | 0,0405 | 0 |
| Standard-IA | 0,0125 | 0,0221 | 0,01 |
| Glacier Instant Retrieval | 0,0040 | 0,0083 | 0,03 |

Guardar custa de 76% a 108% mais em São Paulo. Ler custa o mesmo. Isso empurra os empates para a direita:

| Fronteira | Virgínia | São Paulo |
|---|---|---|
| Standard e Standard-IA | 1,05 leitura por mês | 1,84 |
| Standard-IA e Glacier Instant | 0,43 | 0,69 |

Confira a primeira: $(0{,}0405 - 0{,}0221) \div 0{,}01 = 1{,}84$. Um conjunto lido 1,5 vez por mês pertence à classe padrão na Virgínia e à pouco frequente em São Paulo. **Em região cara, esfriar compensa mais cedo.** A regra copiada deixa dinheiro na mesa, e a culpa não é da regra: é de quem levou o número sem levar a conta.

## Linha 4: o tamanho mínimo tem um empate próprio
"Há cobrança por tempo mínimo e por tamanho mínimo." A segunda metade tem uma fórmula curta. Se a classe fria cobra pelo menos $s_{min}$ por arquivo, um arquivo de tamanho $s$ custa menos na fria quando $g_f\,s_{min} < g_q\,s$, isto é, quando

$$ s > s_{min}\,\frac{g_f}{g_q} $$

Na Ipê, $128 \times 0{,}05/0{,}10 = 64$ KB. Um arquivo de 100 KB paga como 128 e ainda assim sai mais barato na fria. O tamanho mínimo não é o empate; é o empate multiplicado pela razão dos preços.

Com os preços reais da Virgínia, o empate é de 70 KB para a Standard-IA e de 22 KB para a Glacier Instant Retrieval. O segundo combina com o que a empresa de design Canva publicou sobre o próprio acervo: por volta de 20 KB, a classe padrão volta a ganhar [@canva2023]. O texto atribui esse ponto às duas classes frias, e pela tabela ele só serve para a mais barata delas.

As classes que respondem em horas cobram diferente. Cada objeto arquivado ganha 32 KB de índice, no preço da classe fria, e 8 KB de nome e metadados, no preço da classe padrão [@s3ciclo]. Um milhão de fotos pequenas leva 40 GB de papelada junto.

## O tempo mínimo cobra mais de quem não sabe quando vai apagar
A primeira passada achou o empate de 15 dias para um arquivo com vida **conhecida**. Arquivos temporários raramente têm hora marcada para morrer. O que muda?

Seja $m$ o tempo mínimo cobrado e $L$ a vida do arquivo, que varia. Na classe quente, o custo médio é $g_q\,\mathbb{E}[L]$. Na fria, cada arquivo paga o maior entre a sua vida e o mínimo: $g_f\,\mathbb{E}[\max(L, m)]$. Como o maior de dois números nunca é menor que nenhum deles, $\mathbb{E}[\max(L,m)] \ge \max(\mathbb{E}[L], m)$. A incerteza só pode encarecer a fria.

Dois lotes mostram o efeito, com a tabela da Ipê e o mínimo de um mês. No primeiro, todo arquivo vive exatamente um mês. No segundo, metade vive um dia e metade vive 59 dias. A média é igual, 30 dias.

| Lote de mil GB | Padrão | Fria |
|---|---|---|
| todos vivem 30 dias | 100 | 50 |
| metade vive 1 dia, metade vive 59 | 100 | $500 \times 0{,}05 \times (1 + 59/30) = 74$ |

A fria ainda ganha, e a vantagem caiu pela metade. O pedaço que vive um dia foi cobrado por trinta. A saída é a de sempre: separe. Os arquivos de um dia têm nome, pasta ou origem que os denuncia, e deixá-los na padrão baixa a conta do segundo lote para $1{,}7 + 49{,}2 = 51$.

A mesma cobrança pega um caso menos óbvio: **reescrever**. Trocar o conteúdo de um objeto conta como apagar o antigo. Nas três nuvens, sobrescrever antes do prazo paga o resto do mínimo [@s3precos; @azurecamadas; @gcpprecos]. Uma tabela que se atualiza toda noite, posta em uma classe de 90 dias, paga por 90 versões ao mesmo tempo.

## O preço da mudança decide em quantos meses ela se paga
A folha não trouxe a taxa de mudança. Ela é cobrada **por objeto**, e a economia vem **por gigabyte**. Seja $k$ a taxa por objeto, $s$ o tamanho em GB e $\Delta$ a diferença de guarda por GB e por mês. A mudança se paga em

$$ M = \frac{k}{\Delta\, s} \text{ meses} $$

Passar um objeto para a Glacier Instant Retrieval custa 0,02 dólar por mil [@s3precos]. Os meses até empatar, sem leitura nenhuma:

| Tamanho do objeto | Vindo da Standard | Vindo da Standard-IA |
|---|---|---|
| 128 KB | 8,2 | 18,4 |
| 400 KB | 2,6 | 5,9 |
| 1 MB | 1,1 | 2,4 |
| 10 MB | 0,1 | 0,2 |

A Canva fez essa conta antes de mexer em 230 petabytes. Mover tudo, mais de 300 bilhões de objetos, custaria acima de 6 milhões de dólares. A equipe escolheu primeiro os conjuntos com objetos de 400 KB ou mais, que se pagariam em até seis meses [@canva2023]. A última coluna da tabela dá 5,9 para esse tamanho. As duas contas se encontram.

## Uma fórmula só para tamanho, prazo e leitura
As linhas 3 e 4 e a taxa de mudança parecem três contas separadas. Elas cabem em uma. Espalhe a taxa $k$ pelos $H$ meses em que o objeto ainda vai existir. A classe fria ganha quando a leitura mensal fica abaixo de

$$ r^*(s, H) = \frac{1}{\ell}\left(\Delta - \frac{k}{s\,H}\right) $$

Com os preços da Virgínia, da Standard para a Glacier Instant Retrieval, o limite de leituras por mês fica assim:

| Tamanho | Mais 3 meses de vida | Mais 12 meses | Mais 36 meses |
|---|---|---|---|
| 128 KB | nunca | 0,20 | 0,49 |
| 1 MB | 0,41 | 0,58 | 0,62 |
| 10 MB | 0,61 | 0,63 | 0,63 |

Leia a tabela na diagonal. Um objeto pequeno que vai morrer cedo não deve mudar, por menos que seja lido. Um objeto grande quase não sente o prazo. O 0,63 do canto é o empate sem taxa, $0{,}019 \div 0{,}03$.

A mesma fórmula mostra o efeito de um **desconto negociado**. Suponha 20% a menos na guarda e nada na leitura, que é onde muita negociação para. A diferença $\Delta$ encolhe 20% e o empate também: de 0,63 para 0,51. Conjuntos que estavam certos na classe fria passam a estar errados, sem que ninguém tenha mexido neles. Quem assina o contrato precisa avisar quem escreveu a regra. Como negociar é assunto de [aula:compromisso].

## Linha 5: por que a idade costuma funcionar, e quando ela engana
"A edição leu 2.000 GB." O número junta gravações de ontem e de dois anos atrás. A Ipê separou por idade. Isso é um palpite ou tem fundamento?

Tem medida. A equipe do Facebook acompanhou nove tipos de conteúdo por duas semanas, com uma amostra de um em cada mil acessos. Em todos, o conteúdo com menos de um dia recebia mais de cem vezes os pedidos do conteúdo de um ano. Em oito dos nove, a taxa caía dez vezes em menos de uma semana [@muralidhar2014, p. 385]. A equipe fixou a mudança em **um mês** para quase tudo. As fotos esperaram três meses. As fotos de perfil nunca foram movidas, porque continuavam sendo vistas [@muralidhar2014, p. 386].

Um mesmo produto, a mesma empresa, e três respostas. A idade é uma testemunha da leitura, e ela depende do tipo de coisa guardada.

Dá para dizer com exatidão o que a idade precisa fazer para servir de regra.

::: teorema A idade serve se a leitura cai com ela
Seja $\lambda(t)$ o número esperado de leituras por mês de um arquivo com idade $t$, e $r^*$ o empate entre as duas classes. Despreze a taxa de mudança.
(a) Se $\lambda$ nunca cresce, o melhor plano é ficar na quente até a idade em que $\lambda(t)$ chega a $r^*$ e então mudar uma vez só.
(b) Se $\lambda$ é constante, a idade não informa nada: ou o arquivo deve nascer na fria, ou nunca deve ir para ela.
:::

::: demonstracao
No instante $t$, a quente custa $g_q$ por mês e a fria custa $g_f + \ell\lambda(t)$. Sem taxa de mudança, o melhor plano escolhe, a cada instante, a menor das duas. A fria é a menor quando $\lambda(t) < (g_q - g_f)/\ell = r^*$.
(a) Se $\lambda$ nunca cresce, uma vez abaixo de $r^*$ ela fica abaixo. A escolha troca no máximo uma vez, da quente para a fria.
(b) Se $\lambda$ é constante, a comparação dá a mesma resposta em toda idade. Não existe idade em que mudar.
:::

O item (b) é o mais esquecido. Regras do tipo "30 dias sem uso, move" são aplicadas a conjuntos lidos de modo parelho o ano inteiro. Ali, a regra não ganha nada: apenas atrasa por 30 dias uma decisão que já podia estar tomada.

```svg alt="Duas curvas de leituras por mês contra a idade. A verde cai e cruza a linha do empate perto de dois meses e meio. A rosa fica plana abaixo do empate e dispara perto do décimo primeiro mês. Uma linha tracejada marca o empate em 1,25" legenda="Onde a curva verde cruza a tracejada está a idade certa de mudar. A rosa volta a subir todo ano: nela, a idade engana, e a regra precisa do calendário."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M50 24V220H384" fill="none" stroke="#64748b" stroke-width="2"/><path d="M50 165.0H384" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><path d="M71.6 49.5L77.0 83.6L82.4 106.3L87.8 122.6L93.2 134.8L98.6 144.2L104.0 151.8L109.4 158.0L114.8 163.2L120.2 167.5L125.6 171.3L131.0 174.5L136.4 177.4L141.8 179.9L147.2 182.1L152.6 184.1L158.0 185.9L163.4 187.5L168.8 189.0L174.2 190.3L179.6 191.6L185.0 192.7L190.4 193.8L195.8 194.7L201.2 195.6L206.6 196.5L212.0 197.3L217.4 198.0L222.8 198.7L228.2 199.3L233.6 199.9L239.0 200.5L244.4 201.1L249.8 201.6L255.2 202.1L260.6 202.5L266.0 202.9L271.4 203.4L276.8 203.8L282.2 204.1L287.6 204.5L293.0 204.8L298.4 205.2L303.8 205.5L309.2 205.8L314.6 206.1L320.0 206.4L325.4 206.6L330.8 206.9L336.2 207.1L341.6 207.4L347.0 207.6L352.4 207.8L357.8 208.0L363.2 208.2L368.6 208.4L374.0 208.6" fill="none" stroke="#34d399" stroke-width="4"/><path d="M50.0 200.2L293.0 200.2L320.0 193.6L338.9 61.6L357.8 193.6L374.0 200.2" fill="none" stroke="#f472b6" stroke-width="4"/><circle cx="117" cy="165" r="8" fill="#facc15"/><text x="128" y="58" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">cai com a idade</text><text x="306" y="42" font-size="16" text-anchor="middle" fill="#f472b6" font-weight="700">fechamento</text><text x="200" y="155.0" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">empate: 1,25</text><text x="50" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="131" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="212" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="293" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="374" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="216" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">idade em meses</text><text x="56" y="18" font-size="15" text-anchor="start" fill="#a9b7c6">leituras por mês</text></svg>
```

E há o terceiro caso, em que $\lambda$ **volta a subir**. A equipe da Adobe mostra conjuntos com leitura em queda, constante e periódica, e avisa que mover por tantos dias de inatividade falha quando existe análise de um ano contra o outro [@mukherjee2023, p. 1-2]. O fechamento anual relê janeiro em dezembro. Uma auditoria relê cinco anos em uma semana. Um filme antigo ganha um prêmio.

| Forma da leitura | Exemplo | Regra que serve |
|---|---|---|
| cai com a idade | vídeo, foto, mensagem | mover por idade |
| parelha | tabela de referência | decidir no nascimento |
| volta em ciclo | fechamento, declaração anual | mover pelo calendário |
| volta por sorteio | processo judicial, prêmio | mover, e reservar dinheiro para o mês ruim |

## O dia em que o acervo acorda
O caso mais caro de $\lambda$ que volta a subir tem nome novo: alguém quer treinar um modelo com o arquivo morto. Cada passada de treino lê tudo, e são várias.

Tome um acervo de 1.000 TB na Glacier Instant Retrieval, na Virgínia, com preços de primeira faixa. Ele poupa 19 mil dólares por mês em relação à classe padrão. Uma leitura completa custa 30 mil. Dez passadas direto da classe fria custam 300 mil, ou 16 meses de economia.

Ler uma vez, deixar uma cópia na classe padrão e treinar sobre ela custa 30 mil mais 23 mil por mês de cópia. Em dois meses, 76 mil. A regra geral é a do início da aula, com outro relógio: **mais de uma leitura completa prevista, traga uma vez e leia de perto**. Depois apague a cópia, com data marcada, ou ela vira a próxima linha esquecida da fatura.

Quem planeja o projeto costuma somar máquinas e gente. A linha da leitura precisa entrar no pedido, porque é ela que aparece primeiro.

## O que conta como leitura
O número que decide tem uma armadilha de definição. No serviço automático da Azure, baixar ou gravar um objeto conta como acesso e reinicia o relógio. Consultar propriedades, metadados ou etiquetas não conta [@azuresmart]. Um programa de segurança que abre cada arquivo para examiná-lo mantém o acervo inteiro quente, e ninguém da empresa leu nada.

Antes de usar o registro, separe as leituras em três pilhas: de pessoas, de sistemas que servem pessoas e de rotinas da própria infraestrutura. A terceira pilha pode ser mudada. Um exame que lê tudo toda semana pode passar a ler só o que é novo, e o acervo esfria sem que ninguém perca acesso. Às vezes a melhor troca de classe começa por desligar uma tarefa.

## A espera é um sexto preço
As classes mais baratas demoram horas para responder. A tabela de preços não põe valor nisso. Você precisa pôr.

Compare duas classes reais da Virgínia para 1.000 GB que ninguém deve ler: a que responde na hora, por 4,00 dólares ao mês, e a que responde em horas, por 0,99 [@s3precos]. A diferença é de 3,01 por mês. Suponha que uma leitura urgente, com doze horas de espera, cause um prejuízo de 500. Quantas urgências cancelam a economia? $3{,}01 \div 500 = 0{,}6\%$ de chance por mês, ou uma vez a cada 14 anos.

Um exame de imagem pedido no meio de uma cirurgia acontece mais do que isso. Um registro contábil de 2019 talvez não. Esse 500 não está em nenhuma página de provedor. Quem sabe o valor dele é quem espera.

# quebre
## Juntar arquivos resolve o tamanho e cria três perguntas
Fábio juntou as miniaturas em pacotes. A conta caiu para 4. O pacote cobra em outro lugar.

**Quem acha?** Dez milhões de miniaturas viraram pacotes por projeto. Sem um índice que diga em qual pacote está cada imagem, o acervo existe e ninguém encontra nada. O índice precisa morar na classe padrão.

**Quem abre?** Para ver uma imagem de 8 KB, abre-se o pacote. Se ele tem 1 GB, a leitura cobrada pode ser de 1 GB. Formatos que permitem ler um trecho evitam isso, e o programa precisa saber usá-los.

**Quem apaga?** Uma cliente pede a exclusão das próprias imagens. Elas estão no meio de um pacote com as de outras 900 pessoas. É preciso trazer, reescrever e guardar de novo, e a reescrita conta como apagar antes do prazo mínimo. Antes de juntar dados de pessoas, junte por pessoa ou por data de exclusão.

A tese de Varsóvia mediu o segundo problema por dentro. Com blocos de 1 MB na classe fria, só o custo de gravar chegou a 40% da conta. O melhor tamanho médio ficou em 16 MB: menor do que isso, paga-se por operação; maior, fica caro reescrever quando parte do conteúdo morre [@jackowski2023, p. 74]. São preços da AWS de 2023 e dados de cópia de segurança. O formato da resposta, um vale no meio, deve sobreviver à mudança dos preços.

## A armadilha era tão comum que virou padrão de fábrica
Até setembro de 2024, uma regra de ciclo de vida no Amazon S3 podia arquivar objetos minúsculos nas classes mais frias sem avisar. Desde então, o comportamento padrão deixa de fora de qualquer transição os objetos com menos de 128 KB. A documentação explica o motivo: a taxa por objeto pode passar da economia [@s3ciclo].

Leia a letra miúda. Regras criadas **antes** daquela data continuam com o comportamento antigo até alguém as editar [@s3ciclo]. Uma empresa com regras de 2021 pode estar pagando por uma armadilha que o fornecedor já desarmou para os outros. É uma verificação de dez minutos.

A mesma página guarda outra pegada: a mudança para a classe mais funda do S3 tem mão única. Para voltar, é preciso restaurar uma cópia temporária e gravar o objeto de novo [@s3ciclo]. Uma regra errada nessa direção não se desfaz apagando a regra.

## O medo da leitura também erra
Depois de tanto aviso sobre leitura, alguém conclui que classe fria é cilada. Niklas Krumm e Noah Hoffman, da medicina laboratorial da Universidade de Washington, fizeram a conta para exames genéticos e chegaram ao contrário.

O caso deles: mil exames por ano, 6 GB cada um, dez anos de guarda. Deixar tudo na classe padrão da AWS custava 12,39 dólares por exame. Três meses na padrão e o resto na mais fria custava 0,88 [@krumm2020]. E a leitura? Mesmo relendo 10% dos casos, ela ficava entre 1% e 5% do custo por exame. Os autores dizem com todas as letras que a leitura, temida como custo escondido, raramente pesa em um laboratório clínico [@krumm2020].

Por que a Ipê e o laboratório discordam? Use o empate. A Ipê lê o acervo duas vezes por mês. O laboratório relê um décimo dele, em anos. Estão nos dois lados da mesma fronteira.

Três limites do estudo. Os preços são de maio de 2020. O cálculo não inclui as operações por objeto nem a saída antecipada, como o próprio texto avisa. E ele mede o custo de guardar, sem medir o que acontece com uma paciente enquanto o arquivo leva horas para voltar.

## Uma história de sucesso, lida devagar
O caso da Canva é o mais citado do assunto: 1,6 milhão de dólares para mover cerca de 80 bilhões de objetos, e 300 mil dólares poupados por mês [@canva2023]. Dividindo, a mudança se paga em 5,3 meses. A conta fecha com o preço de tabela: 80 bilhões a 0,02 por mil dão 1,6 milhão.

Agora faça uma segunda conta. O texto diz que 130 petabytes estão na classe nova. Se tudo tivesse vindo da Standard-IA, a preço de tabela, a guarda cairia 1,1 milhão por mês. O texto declara 300 mil. Sobra uma diferença grande, e ele não a explica. Pode ser desconto negociado, que encolhe a economia junto com o preço. Pode ser a leitura mais cara. Pode ser dado novo, que já nasceu ali. Não dá para saber.

Isso não acusa ninguém. Mostra o que perguntar a qualquer relato assim: qual era a base, que preço foi usado, a leitura entrou e quem conta a história. Aqui, quem conta é a cliente, no blog do fornecedor.

Duas lições passam pela peneira. Eles olharam os registros **antes**: em um dos conjuntos, a classe padrão tinha 10% dos dados e recebia de 60% a 70% dos acessos. E desistiram de mover tudo.

## Economia de quantos por cento, contra o quê?
Os números desta aula vão de 30% a 90%, e quase todos são verdadeiros. O que muda é a base.

| Relato | Base da comparação |
|---|---|
| Adobe, 43,8% | tudo na classe quente |
| Varsóvia, 61% | tudo na quente, contra a mistura |
| Varsóvia, 30% | tudo na fria, contra a mistura |
| laboratório, 93% | tudo na quente por dez anos |

O último é a conta desta aula sobre 12,39 e 0,88. A base "tudo na quente" é a mais usada e a mais generosa, porque quase toda empresa já tem alguma regra. Quem hoje move por idade não vai ganhar 43,8%. Vai ganhar a diferença entre a regra que tem e a que terá, e na tabela da Adobe a regra simples já valia 3%.

Pergunte sempre: **este percentual é contra o que eu faço hoje?** Se a proposta não souber responder, peça que rodem a regra atual e a nova sobre o mesmo mês de registros. É barato, e nenhum arquivo precisa sair do lugar.

## Vinte anos não cabem na tabela de hoje
Um prontuário no Brasil precisa ser guardado por pelo menos vinte anos depois do último registro [@lei13787, art. 6]. Faça a conta de 1 TB por vinte anos, com os preços da Virgínia, sem leitura e sem descontar o tempo:

| Plano | Total em 20 anos, em dólares |
|---|---|
| tudo na Standard | 5.520 |
| tudo na Glacier Instant Retrieval | 960 |
| 2 anos na Standard, 18 na Deep Archive | 766 |

A tabela supõe que o preço de hoje dure vinte anos. O hábito é supor o contrário: que armazenamento sempre barateia. David Rosenthal e colegas atacaram essa crença em 2012. O preço do disco tinha caído pelo menos 30% ao ano por décadas, e o preço das nuvens que eles compararam caía no máximo 3% ao ano [@rosenthal2012, p. 6]. O benefício não chegava a quem alugava.

Dá para atualizar o ponto. A primeira faixa da classe padrão da AWS custava 2,3 centavos por GB em maio de 2020 [@krumm2020] e custa 2,3 centavos na lista de dezembro de 2026 [@s3precos]. Em mais de seis anos, o preço de tabela não se mexeu. O que apareceu foram classes novas. **O barateamento da nuvem passou a exigir uma decisão sua.** Quem não troca de classe não recebe a queda.

O mesmo grupo mostra por que isso importa para arquivos de longa vida. Com queda rápida de preço, o dinheiro necessário para guardar por cem anos é pequeno e previsível. Com queda lenta, ele cresce e fica muito sensível à taxa exata [@rosenthal2012, p. 5]. Um plano de vinte anos precisa de revisão com data, e não de uma tabela bonita.

## Apagar também tem rito
A quarta opção, apagar, não é livre. Em arquivos públicos brasileiros, a eliminação de documentos depende de autorização da instituição arquivística pública da sua esfera, e os documentos de valor permanente não podem ser vendidos nem perdem a proteção com o tempo [@lei8159, arts. 9 e 10]. No prontuário, a lei pede que a eliminação resguarde a intimidade do paciente e fique registrada, e abre uma alternativa pouco lembrada: devolver o prontuário à pessoa [@lei13787, art. 6].

Isso muda o desenho da regra automática. Uma linha de configuração que apaga aos sete anos executa, sozinha, uma decisão que em alguns casos exige comissão e registro. O caminho prudente tem três tempos: a máquina **marca** o que venceu, uma pessoa com alçada **aprova** o lote, e a máquina **apaga** e guarda o comprovante. A classe fria serve bem de sala de espera entre o primeiro e o terceiro.

A aula descreve a lei e não substitui a sua área jurídica. Dado de pessoa tem ainda as regras de proteção de dados, que podem exigir apagar *antes*.

## Frio não quer dizer verde
É tentador dizer que a classe fria gasta menos energia. A pesquisa pede cuidado. Uma equipe da Carnegie Mellon e da Microsoft mediu que o armazenamento responde por 33% das emissões de operação e 61% das de fabricação na nuvem de uso geral da Azure [@mcallister2024, p. 1]. O gasto de energia desses equipamentos quase não muda com o uso: em uma semana, os acessos variaram muito, e a potência variou 3% [@mcallister2024, p. 4]. Um disco gasta para girar, com ou sem leitura.

Então ler menos não economiza energia de modo visível. O que muda a pegada é o *equipamento*: um armário de memória flash carrega cerca de dez vezes mais emissão de fabricação por TB que um de discos [@mcallister2024, p. 3]. Se a classe fria mora em discos e a quente em flash, a mudança ajuda. Se as duas moram no mesmo armário, muda a fatura e o planeta não percebe. Nenhum dos três provedores informa isso na página da classe.

Apagar o que ninguém precisa reduz as duas coisas com certeza. É a opção que a tabela de classes nunca mostra.

## Frio para quem?
O acervo da Ipê tem 600 GB "quase nunca abertos". Quase nunca, por quem? A medida é uma soma, e a soma apaga pessoas.

Pense em um arquivo público. O processo de uma família removida de um bairro em 1978 é lido uma vez em vinte anos. Pela frequência, é o dado mais frio do prédio. Para a neta que o procura, é o único que importa. A lei brasileira garante a qualquer pessoa receber informações de seu interesse contidas em documentos de órgãos públicos, no prazo legal [@lei8159, art. 4]. Uma classe que devolve em horas cabe nesse prazo. Uma taxa de leitura repassada a quem pede, talvez não caiba no direito.

O mecanismo é o mesmo dentro da empresa. Quando a leitura passa a ser cobrada, a conta costuma cair no orçamento de quem lê, e a economia no de quem guarda. A pessoa que pesquisa, revisa ou audita aprende a ler menos. Ninguém proibiu. **A classe fria é também uma decisão sobre quem vai desistir de perguntar.**

```svg alt="Uma decisão se divide em dois quadros: quem guarda paga 30 a menos; quem lê paga 12 a mais" legenda="Siga o ponto amarelo. A economia cai em um orçamento e a taxa em outro. Os números são os do acervo antigo da Ipê."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><rect x="20" y="70" width="160" height="104" rx="12" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="100" y="98" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">quem guarda</text><text x="100" y="128" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">30 a menos</text><text x="100" y="154" font-size="15" text-anchor="middle" fill="#a9b7c6">paga menos</text><rect x="220" y="70" width="160" height="104" rx="12" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="300" y="98" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">quem lê</text><text x="300" y="128" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">12 a mais</text><text x="300" y="154" font-size="15" text-anchor="middle" fill="#a9b7c6">paga por GB</text><text x="200" y="30" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">uma decisão, dois orçamentos</text><path d="M200 42V56M100 70V56H300V70" fill="none" stroke="#94a3b8" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M200 42V56H300V70"/></circle><text x="200" y="206" font-size="15" text-anchor="middle" fill="#fb8b8b">só o da direita aprende a perguntar menos</text></svg>
```

Rosenthal e colegas viram a forma extrema do problema em 2012: com cada acesso custando perto de um mês de guarda, uma instituição poderia ter dinheiro para manter os dados e não ter para abri-los [@rosenthal2012, p. 4].

Três proteções cabem em qualquer regra. Pergunte a quem lê pouco, e não só a quem lê muito. Deixe a taxa de leitura no orçamento de quem escolheu a classe. E mantenha na classe padrão o catálogo que diz o que existe, porque dado frio que ninguém sabe que existe já está perdido.

## O que a evidência sustenta
| Afirmação | O que existe | Confiança |
|---|---|---|
| a leitura cai com a idade | medição em uma rede social, com nove tipos de conteúdo; acervo corporativo | alta para conteúdo de usuários; não se transporta para dado de referência |
| separar quente de frio reduz a conta | prova, tese com simulação e relatos | alta |
| prever com precisão reduz muito mais | um experimento com erro de dez vezes quase não mudou o custo | baixa, e contra a intuição |
| a taxa de leitura arruína projetos | depende do lado do empate; em laboratório clínico, não | depende |
| classe fria emite menos | os provedores não publicam o dado | nenhuma |

# agora
## Uma ficha por conjunto de dados
A regra de classe nasce de uma ficha, e cada linha dela tem um dono. O exemplo é o acervo antigo da Ipê.

| Campo | Preenchido | Quem sabe |
|---|---|---|
| conjunto | gravações com mais de 60 dias | Dora |
| volume e número de arquivos | 600 GB, 1.200 arquivos | Fábio |
| tamanho típico | 500 MB; nenhum abaixo de 1 MB | Fábio |
| leituras por mês | 300 GB, ou 0,5 do conjunto | registro de acesso |
| forma da leitura | cai com a idade, sem ciclo anual | registro de 13 meses |
| espera aceitável | nenhuma; a edição precisa na hora | Inês |
| empate | 1,25 leitura por mês | conta, com data do preço |
| pior mês | reler tudo: 24 a mais | conta |
| até quando guardar | cinco anos após o contrato | Dora, com o jurídico |
| quem lê pouco e seria prejudicado | clientes que pedem cópia | Inês |

Repare na linha "treze meses". Com menos de um ano de registro, um ciclo anual é invisível. Se só houver três meses, escreva isso na ficha e ponha a revisão para depois do fechamento.

**Quando não fazer a ficha.** Um conjunto de 50 GB na Virgínia custa pouco mais de um dólar por mês na classe padrão. Uma hora de reunião com quatro pessoas costuma custar mais que um ano dele.

## Três conjuntos em São Paulo, com preço de verdade
Uma loja fictícia tem três conjuntos na região de São Paulo. Os usos são inventados, e os preços são os da lista de dezembro de 2026. Valores em dólar por mês, sem contar requisições.

| Conjunto | Volume | Leituras por mês | Standard | Standard-IA | Glacier Instant |
|---|---|---|---|---|---|
| registros de sistema, arquivos de 10 MB | 2.000 GB | 0,2 | 81,00 | 48,20 | **28,60** |
| fotos de produto, arquivos de 300 KB | 500 GB | 6 | **20,25** | 41,05 | 94,15 |
| fechamentos do mês | 100 GB | 1 | 4,05 | **3,21** | 3,83 |

Confira uma casa: registros na Glacier Instant são $2.000 \times (0{,}0083 + 0{,}2 \times 0{,}03) = 28{,}60$.

O primeiro conjunto muda. Ele tem 200 mil arquivos, a mudança custa 4 dólares e se paga em três dias. O segundo fica. O terceiro tem uma classe melhor, que poupa 84 centavos por mês, e também **fica**: a regra custaria mais para explicar do que rende. A conta cai de 105,30 para 52,90, e quase todo o ganho vem de uma linha.

Procure sempre essa linha. Um projeto de classes que trata trinta conjuntos com o mesmo cuidado gasta vinte e nove cuidados à toa.

## Pôr a regra em produção sem susto
A regra age sozinha, todo dia, sobre milhões de arquivos. Trate-a como um programa que mexe em produção.

1. **Escreva em uma frase.** "Gravações com mais de 60 dias e mais de 1 MB vão para a classe fria; as de projeto em andamento ficam."
2. **Conte antes de mover.** Quantos arquivos, quantos GB, quanto custa a mudança, em quantos meses ela se paga.
3. **Avise quem lê.** Diga o que muda: nada na velocidade, e uma taxa que cai no orçamento de tecnologia.
4. **Comece por um conjunto.** Um projeto encerrado, com dona que aceitou.
5. **Espere uma fatura inteira.** A guarda cai no primeiro dia. A leitura aparece depois.
6. **Compare com o que seria.** Quanto custaria este mês com a regra antiga? O método está em [aula:antifinops].
7. **Marque a revisão.** Uma data, e três gatilhos: mudou o preço, mudou o uso, chegou um projeto novo.

O passo que mais se pula é o terceiro. Uma busca automática criada por alguém que não foi avisado pode reler o acervo toda noite, e a taxa vai mostrar isso um mês mais tarde. Um limite que avisa cedo é assunto de [aula:operarcusto].

## Como dizer isso em cada mesa
**Para finanças.** "A guarda cai 30 por mês e a leitura sobe 12. No mês em que alguém reler tudo, a conta passa de hoje. Peço para deixar 24 reservados."
**Para quem edita.** "Seus vídeos novos continuam onde estão. Os antigos abrem com a mesma velocidade. A taxa é nossa. Abram o que precisarem."
**Para o jurídico.** "A classe não muda o prazo de guarda. Preciso que vocês confirmem quando cada contrato permite apagar."
**Para a direção.** "Poupamos 18 por mês agora, e mais a cada mês em que o acervo antigo crescer. O preço é uma regra para manter e um mês ruim possível."

## Exercícios, do básico à qualificação
::: exercicio 1. O empate de outra tabela
Uma nuvem cobra 0,08 por GB na padrão. A fria custa 0,03 e cobra 0,10 por GB lido. Qual é o empate em leituras por mês, e em dias entre leituras? Um conjunto lido inteiro a cada seis semanas vai para onde?
:::
::: solucao
Empate: $(0{,}08 - 0{,}03) \div 0{,}10 = 0{,}5$ leitura por mês, ou uma a cada 60 dias.
Seis semanas são 42 dias, e a leitura por mês é $30/42 = 0{,}71$. Fica acima do empate: classe padrão. A diferença é $0{,}10 \times (0{,}71 - 0{,}5) = 0{,}021$ por GB. Em 100 GB, são 2 por mês. Se der trabalho, deixe como está.
:::

::: exercicio 2. O arquivo de 90 KB
A classe fria cobra no mínimo 128 KB por arquivo e custa 60% do preço da padrão. A equipe propõe a regra "só mover arquivos acima de 128 KB". Ela está certa?
:::
::: solucao
O empate de guarda é $128 \times 0{,}6 = 76{,}8$ KB. O arquivo de 90 KB sai mais barato na fria: paga como 128, e $128 \times 0{,}6 = 76{,}8$ é menos que 90.
A regra da equipe é cautelosa demais só na guarda. Falta a taxa de mudança, cobrada por objeto. Com objetos tão pequenos, ela pode levar meses para se pagar. Se a taxa existir, a regra de 128 KB volta a ser razoável, por outro motivo. O número estava certo, e a explicação, errada.
:::

::: exercicio 3. Quanto vale separar?
Um acervo tem mil GB e 1,5 leitura por mês em média. Use os preços da Ipê. (a) Qual é a melhor classe única, e quanto custa? (b) Descobre-se que metade é lida 3 vezes e metade, nenhuma. Quanto custa separar? (c) E se as duas metades fossem lidas 1,3 e 1,7 vez?
:::
::: solucao
(a) $1{,}5 > 1{,}25$: padrão, 100.
(b) Metade na padrão, 50. Metade na fria, sem leitura, 25. Total 75, e separar vale 25.
(c) As duas ficam acima do empate. Tudo na padrão, 100. Separar vale zero.
A média é igual nos três casos. O valor da separação depende de haver gente dos dois lados do empate.
:::

::: exercicio 4. Prove o limite de baixo
Mostre que nenhuma regra fixa do tipo "mova depois de $T$ meses parado" garante menos que o dobro do ideal, com custo de espera $\delta$ e custo de mudança $K$.
:::
::: solucao
Escolha o arquivo que atrapalha: o que volta a ser lido logo depois de mudar, isto é, $X$ um instante maior que $T$. A regra gasta $\delta T + K$. O ideal é o menor entre $\delta T$, no limite, e $K$.
Se $\delta T \le K$, a razão é $(\delta T + K)/(\delta T) = 1 + K/(\delta T) \ge 2$.
Se $\delta T > K$, a razão é $(\delta T + K)/K = 1 + \delta T/K > 2$.
O mínimo das duas é 2, atingido em $T = K/\delta$. Só um sorteio, ou informação sobre o futuro, escapa desse limite.
:::

::: exercicio 5. Prova de qualificação: a rede de clínicas Buriti
Caso fictício, com dados que brigam. A rede guarda exames de imagem: 200 TB, 40 milhões de arquivos, média de 5 MB. Metade dos arquivos tem menos de 128 KB e soma 1 TB. Tudo está na classe padrão, na região de São Paulo. O painel diz que 92% dos bytes não são lidos há mais de seis meses. O registro de acesso só existe há cinco meses. A diretora clínica conta que exames antigos são comparados com novos em consultas de retorno, "o tempo todo". Uma consultoria propõe mover tudo com mais de 90 dias para a classe de arquivo profundo e promete 90% de economia. A lei exige pelo menos vinte anos de guarda. Um grupo de pesquisa quer reler dez anos de mamografias no ano que vem. Escreva a recomendação em uma página, com os preços da tabela da aula.
:::
::: solucao
**O dado que não fecha.** O registro tem cinco meses e o painel fala em seis. Ou o painel usa a data de criação, e não a de leitura, ou inventa um mês. Antes de decidir, descubra o que "não lido" quer dizer.

**A conta de hoje.** $200.000 \times 0{,}0405 = 8.100$ dólares por mês, usando o preço da primeira faixa. O preço real fica um pouco abaixo, porque as faixas seguintes são mais baratas.

**A classe que responde na hora.** Mover os 92%, ou 184 TB, para a Glacier Instant Retrieval poupa $184.000 \times (0{,}0405 - 0{,}0083) = 5.925$ por mês, antes da leitura. Cada mil GB relidos custam 30. A leitura anula a economia se passar de 197 TB por mês, mais de uma volta inteira no acervo.

**Os arquivos pequenos.** São 20 milhões e somam 1 TB. Na classe fria pagariam como $20 \times 128 = 2.560$ GB: $2.560 \times 0{,}0083 = 21$, contra 41 hoje. Parece bom. A mudança custa $20.000.000 \times 0{,}02/1.000 = 400$, para poupar 20 por mês. Leva vinte meses. Fora, por enquanto.

**A classe profunda.** Ela é mais barata e responde em horas. A frase da diretora clínica decide: exame de retorno não espera doze horas. O "o tempo todo" dela e os 92% do painel podem ser verdade juntos, se as comparações usarem poucos exames. Peça a lista das consultas de retorno do último mês e conte.

**Resposta defensável A.** Mover os exames grandes com mais de seis meses para a classe instantânea. Manter os pequenos. Rever quando houver treze meses de registro. Tratar a pesquisa como projeto, com orçamento próprio: reler 30 TB custa 900.
**Resposta defensável B.** Esperar oito meses para completar um ano de registro. Custa até 47 mil em economia adiada. Só vence se houver suspeita séria de que o painel está errado, e um teste em um conjunto pequeno resolve isso em semanas.

**O que reprova.** Aceitar os 90% sem perguntar pela espera. Tratar vinte anos como argumento para a classe mais funda: o prazo diz até quando guardar, e nada sobre a pressa de quem lê.

| Critério | Pontos |
|---|---|
| nota a contradição entre cinco meses de registro e seis de inatividade | 2 |
| calcula a economia e o volume de leitura que a anularia | 2 |
| separa os arquivos pequenos e calcula a mudança | 2 |
| põe a espera clínica na decisão | 2 |
| separa prazo legal de classe | 1 |
| dá orçamento e data ao projeto de pesquisa | 1 |

A tabela de temporalidade e as normas do conselho profissional podem exigir mais que a lei. Quem confirma é o jurídico, com a comissão de prontuários.
:::

## Um projeto de pesquisa viável
**Pergunta.** Cobrar a leitura de quem lê reduz leituras úteis, ou só as inúteis?

**Método.** Uma empresa com dezenas de conjuntos em classe fria sorteia metade. Nela, a taxa de leitura aparece no painel do time que lê. Na outra, no painel de tecnologia. Dura seis meses.

**Dado.** Leituras por conjunto, separadas em automáticas e feitas por pessoas. A cada mês, uma pergunta curta a quem trabalha com os dados: "você deixou de abrir algo por causa do custo? O quê?".

**Ameaças.** Os times conversam, e o tratamento vaza de um grupo para o outro. Leitura útil é um juízo, e precisa de duas pessoas avaliando sem saber o grupo. Seis meses não pegam o ciclo anual.

**O que se aprende em qualquer caso.** Se só as leituras automáticas caírem, a cobrança na ponta é um bom freio. Se caírem as de pessoas, há um custo que nenhuma fatura mostra.

# lembrar
## O debate: regra simples, vigia automática ou previsão?
::: debate A favor da regra por idade
Cabe em uma frase, e qualquer pessoa confere. A queda da leitura com a idade foi medida em grande escala [@muralidhar2014]. Falha em conjuntos de ciclo anual, e esses são poucos e conhecidos.
:::

::: debate A favor da vigia automática
Não exige saber nada e se corrige sozinha quando o uso volta. Cobra por objeto e não chega sozinha às classes que demoram horas. É um seguro, com o preço de um seguro.
:::

::: debate A favor da previsão por modelo
Em dados reais, rendeu várias vezes mais que a regra da última leitura [@mukherjee2023, p. 6]. Exige registro longo, gente para manter e uma explicação para quem perguntar por que aquele arquivo foi parar ali.
:::

A posição desta aula: comece pelo **cardápio e pela separação**, que dão a maior parte do ganho. Use a idade onde a leitura cai com ela. Use a vigia onde ninguém sabe. Deixe o modelo para acervos grandes, em que um ponto percentual paga a equipe.

## O que ainda não se sabe
::: aberto Quem lê menos quando a leitura é cobrada?
**Por que está aberto.** Os estudos desta aula medem dinheiro e tempo de resposta. Não encontramos nesta busca nenhum que medisse as perguntas que deixaram de ser feitas.
**Como investigar.** O sorteio proposto na parte anterior.
**O que mudaria a conclusão.** Se a leitura humana não cair, a preocupação ética desta aula perde força dentro das empresas e continua valendo para arquivos públicos.
:::

::: aberto Como garantir pouco arrependimento com muitas classes?
**Por que está aberto.** A garantia do dobro vale para duas opções. Com cinco classes, prazos mínimos e taxa por objeto, a equipe da Adobe prova que otimizar tudo junto é um problema intratável no caso geral [@mukherjee2023, p. 2]. Liu e colegas dão garantia para duas camadas e um tipo de dado [@liu2021].
**Como investigar.** Provar uma garantia para classes em escada, com previsão de confiança regulável, e testá-la em registros públicos.
**Ameaça.** Registros públicos de acesso são poucos e vêm de empresas grandes.
:::

::: aberto Uma classe fria emite menos?
**Por que está aberto.** A equipe que mediu as emissões de armazenamento pede pesquisa por falta de dados e de ferramentas [@mcallister2024]. Os provedores não dizem em que equipamento cada classe mora.
**Como investigar.** Pedir esse dado por contrato, ou estimar por engenharia reversa do tempo de resposta.
**Ameaça.** O provedor pode mudar o equipamento sem mudar o nome da classe.
:::

## Cinco perguntas para a segunda-feira
1. Quantas vezes por mês este conjunto é lido, e de onde veio esse número?
2. O registro cobre um ano inteiro?
3. Quem espera, se a resposta demorar horas?
4. Quem paga a leitura é quem escolheu a classe?
5. Este dado deveria existir?

## Quatro ideias para levar
**O empate é seu.** Ele sai dos seus preços, da sua região e do seu uso. O número do guia é de outra empresa.

**Separe antes de prever.** A média de um acervo desigual esconde quase todo o ganho.

**Conte os objetos.** A economia vem por gigabyte, e a mudança é cobrada por arquivo.

**A quinta pergunta vem primeiro.** Apagar o que não deveria existir ganha de qualquer classe.
