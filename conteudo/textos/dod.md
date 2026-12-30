# ideia
## Pronto é uma promessa sobre um estado, e não sobre um esforço
A primeira passada disse o que é a lista. Falta dizer que tipo de coisa ela é, porque a confusão começa aí. Quando alguém pergunta "está pronto?", três respostas diferentes costumam se misturar. Uma fala do **esforço**: trabalhei nisso o que tinha de trabalhar. Outra fala da **atividade**: codifiquei, testei e revisei. A terceira fala do **estado** da coisa: a conta abre, qualquer pessoa consegue lê-la, nenhuma falha grave está aberta.

O Guia do Scrum escolhe a terceira. A definição de pronto é uma descrição formal do **estado do incremento** quando ele alcança as medidas de qualidade que o produto exige. No instante em que um item alcança esse estado, nasce um incremento [@guia2020]. Repare no verbo: nasce. Antes disso não existe um incremento a 80%. Existe trabalho em andamento.

::: definicao Definição de pronto, nesta aula
Um conjunto finito de condições $C_1, \dots, C_n$ sobre o estado de um produto, combinado **antes** do trabalho, com três propriedades. Cada condição tem um modo de verificação que responde sim ou não. O conjunto vale para **todos** os itens, e não para um. E o veredito é a conjunção: pronto quer dizer $C_1$ e $C_2$ e ... e $C_n$.
:::

A formulação é da aula, e cada propriedade corta um defeito conhecido. Combinar antes impede que a régua se ajuste ao resultado. Verificar por sim ou não impede que a conversa vire gosto. Valer para todos separa a definição de pronto do critério de aceite, que é de um item. E a conjunção impede que uma virtude pague por um defeito. O resto da aula examina o preço de cada uma dessas exigências, porque todas têm.

## A lista ganhou um lugar no Scrum aos poucos
Quem lê o guia de 2020 imagina que a definição de pronto sempre esteve no centro. A própria história publicada pelos autores conta outra coisa. Nas versões anteriores, a meta da sprint e a definição de pronto eram descritas sem uma identidade clara: não eram artefatos, e ficavam mais ou menos penduradas neles. Em 2020 cada artefato ganhou um **compromisso**, e a definição de pronto virou o compromisso do incremento [@revisoes].

A palavra compromisso merece cuidado. O guia de 2020 traz três obrigações ligadas a ela. Trabalho que não cumpre a definição não faz parte do incremento. Item que não a cumpre não pode ser lançado e nem apresentado na revisão: volta ao Product Backlog. E, se a organização tem um padrão, ele é o mínimo de todos os times; se não tem, o time cria a sua, adequada ao produto [@guia2020].

Há ainda uma frase que contraria um hábito comum: a revisão da sprint nunca deveria ser tratada como um portão para liberar valor [@guia2020]. A porta é a lista. Uma demonstração bonita não abre uma porta que a lista mantém fechada, e um item que a cumpriu na terça-feira não precisa esperar a sexta.

## A lista cria um fato social, e por isso o nome importa tanto
Dizer "está pronto" parece uma descrição. Em um time, é também um ato. Depois da frase, o suporte começa a atender, o financeiro conta com a receita, outro time constrói em cima. A palavra muda o que as pessoas fazem, mesmo que nada mude no programa.

Dá para ver o mesmo mecanismo fora do software, em dois lugares onde a palavra tem consequência legal.

No **contrato público brasileiro**, uma obra ou serviço é recebido em dois tempos. Primeiro, provisoriamente, por quem acompanhou e fiscalizou, com um termo detalhado, quando as exigências técnicas foram cumpridas. Depois, definitivamente, por outra pessoa ou comissão designada pela autoridade, com um termo que comprove o atendimento do contrato. O objeto pode ser rejeitado no todo ou em parte. E o recebimento, mesmo o definitivo, não apaga a responsabilidade pela solidez e pela segurança do que foi entregue [@lei14133, art. 140].

Há três ideias prontas para levar ao software. Quem confere primeiro é quem estava perto; quem confere por último é **outra** pessoa. A conferência deixa um registro que descreve o que foi visto. E "recebido" não quer dizer "sem defeito": quer dizer que as exigências combinadas foram verificadas, e a responsabilidade continua.

Na **contabilidade**, a pergunta é quando uma empresa pode dizer que ganhou a receita. A norma brasileira CPC 47 aceita reconhecer receita aos poucos, desde que a empresa consiga medir razoavelmente o próprio progresso. E avisa sobre o jeito mais tentador de medir. Horas gastas e custos incorridos são **insumos**, e pode não haver relação direta entre eles e o que foi de fato transferido ao cliente [@cpc47, itens 44, B18 e B19]. Quando não dá para determinar com objetividade que a entrega está de acordo com o combinado, só o aceite formal do cliente resolve [@cpc47, item B85].

É a mesma distinção do começo, escrita por contadores. Esforço não prova estado. A norma até permite falar em progresso parcial, com uma condição que os times raramente cumprem: ter uma medida que descreva o que o cliente recebeu. "Já gastamos 90% das horas" não serve.

::: limite O que estas comparações não autorizam
A lei e a norma contábil aparecem aqui como parentes da ideia, e não como regra para o seu time. Lemos a lei na versão atualizada da Câmara dos Deputados e o CPC 47 na versão aprovada pela CVM em 2016. Quem precisa aplicar qualquer uma delas deve partir do texto vigente e da orientação de quem é habilitado, no jurídico ou na contabilidade.
:::

## Duas famílias de critérios: regra e padrão
Compare duas linhas possíveis: "a conta abre em até 2 segundos" e "a conta abre com rapidez adequada". A primeira diz tudo antes. A segunda deixa a decisão para a hora de conferir. O direito discute essa escolha há muito tempo, com os nomes de **regra** e **padrão**.

Louis Kaplow fez dela uma análise econômica em 1992. A diferença central está em **quando** o conteúdo é decidido: na regra, antes da conduta; no padrão, depois. Daí saem custos opostos. A regra custa mais para criar. O padrão custa mais para interpretar, a cada vez, por quem precisa agir e por quem precisa julgar. E, quando a regra é barata de consultar, as pessoas tendem a agir de acordo com ela mais do que com um padrão cujo conteúdo só aparece depois [@kaplow1992].

Traduzido para um time, com a ressalva de que a transposição é nossa:

| | Regra ("até 2 segundos") | Padrão ("rapidez adequada") |
|---|---|---|
| Quando se paga | Uma vez, ao combinar | A cada item, ao conferir |
| Quem pode conferir | Um programa ou qualquer pessoa | Quem tem experiência |
| Onde erra | Aprova uma tela de 1,9 segundo que trava em seguida | Aprova hoje o que reprovaria ontem |
| Quando vale | Situação que se repete muito | Situação rara ou muito variada |

A frequência decide. Um critério conferido trinta vezes por mês merece o trabalho de virar regra. Um critério que aparece duas vezes por ano, como "o texto do contrato de adesão foi revisto", pode continuar como padrão, desde que diga **quem** julga. É por isso que a aula aceita, na lista, linhas que só uma pessoa responde. O que ela não aceita é uma linha que ninguém sabe quem responde.

## Cinco vizinhos que respondem a outras perguntas
| Nome | Vale para | Pergunta que responde |
|---|---|---|
| Definição de pronto | Todo item do produto | O estado combinado foi alcançado? |
| Critério de aceite | Um item | Este item faz o que se pediu? |
| Definição de preparado | Todo item, antes de começar | Entendemos o bastante para começar? |
| Portão ou marco | Uma etapa do projeto | Continuamos a investir? |
| Meta de serviço | O produto em uso | Ele se comporta bem ao longo do tempo? |

A confusão mais comum é a segunda. Kopczyńska e colegas, da Universidade Técnica de Poznań, tratam os critérios de aceite como específicos de cada item e independentes da definição de pronto, que vale para todos [@kopczynska2022, p. 3]. Mesmo assim, ao examinar 24 listas reais enviadas por profissionais, precisaram criar uma categoria para linhas do tipo "os critérios de aceite do item foram cumpridos", que apareciam em 7 delas [@kopczynska2022, p. 15-16]. É um encaixe bom: a lista geral ganha **uma** linha que chama a lista particular.

Escrever o critério de aceite é assunto de [aula:ticket]. O marco de projeto, com evidência para continuar ou parar, está em [aula:marcos]. Aqui fica a lista que vale para tudo.

## O que a lista faz melhor, segundo quem usa
Qual é a serventia, afinal? A maior pesquisa que encontramos sobre o assunto perguntou a 137 profissionais de vários países. Para 93%, a definição de pronto foi valiosa no projeto que tinham em mente [@kopczynska2022, p. 16]. Os efeitos mais citados foram completar o trabalho (93%), assegurar a qualidade (92%) e garantir que as atividades além de programar aconteçam (90%). Os menos citados dizem tanto quanto: manter a documentação em dia (56%), equilibrar entrega rápida e qualidade de longo prazo (55%) e gastar menos tempo em teste manual (32%) [@kopczynska2022, p. 20].

Uma leitura possível, e ela é da aula: a lista é boa para impedir que algo seja **esquecido**. Ela é bem mais fraca para impedir que algo seja **mal feito**, e não decide o que vale a pena fazer.

::: limite Quem respondeu e quem saiu
O questionário circulou em grupos de profissionais de ágil, em redes sociais. De 276 respostas, 139 ficaram incompletas e não entraram; os autores suspeitam que quem terminou era quem mais se interessava pelo tema [@kopczynska2022, p. 8 e 11]. E é percepção: ninguém mediu defeitos com e sem a lista. Os 93% descrevem a opinião de usuários interessados, e não o tamanho de um efeito.
:::

# imagine
## O quarto acerta na conferência e esconde quem ficou fora da lista
A pousada acerta em três pontos. A lista é a mesma para todos os quartos. Quem arruma não precisa adivinhar o que a recepção espera. E a chave liberada carrega uma promessa que outra pessoa vai usar sem conferir de novo.

Ela engana em dois. Um quarto é igual ao outro, e o de amanhã é igual ao de hoje. Um produto muda a cada item, e o item novo pode estragar o que estava pronto ontem. Por isso o guia pede que cada incremento seja somado a todos os anteriores e verificado com eles [@guia2020]. Na pousada, seria como descobrir que arrumar o quarto 7 desarrumou o 3.

O segundo engano é mais sério. A lista da pousada foi escrita por quem dorme em cama comum, alcança a torneira e enxerga a chave. Se um hóspede usa cadeira de rodas, o quarto pode cumprir os quatro itens e não servir. Nada na lista avisa. **Uma lista só enxerga o que quem a escreveu pensou em perguntar.** A pergunta útil, antes de discutir limites, é quem não estava na sala quando os critérios foram combinados.

# preveja
## Quase todo mundo soma o que deveria exigir
Quem respondeu "está em parte" errou a regra, e errou de um jeito conhecido. Somar é o modo habitual de juntar notas: prova, ranking, avaliação de hotel. A soma tem uma propriedade que passa despercebida. Ela é **compensatória**: o que sobra em um critério paga o que falta em outro.

A escolha entre compensar e exigir aparece até na estatística das Nações Unidas. O Índice de Desenvolvimento Humano junta saúde, educação e renda. Até 2009, juntava por média simples. Em 2010 passou à média geométrica, e o relatório daquele ano deu o motivo: um desempenho ruim em qualquer dimensão passaria a aparecer no resultado, sem que uma dimensão substituísse perfeitamente outra [@anand2018]. Países não deveriam conseguir trocar anos de vida por renda.

A mudança teve crítica dura, e ela ensina mais do que o elogio. Sudhir Anand mostrou o que acontece quando uma das notas chega a zero. Com notas 0,5, 0,4 e 0, o índice novo dá zero. Se a primeira subir para 0,8, continua zero. O índice antigo iria de 0,3 para 0,4. A regra que não perdoa também **deixa de enxergar progresso**. Anand recomenda voltar à média simples [@anand2018].

Os dois lados têm razão, cada um para uma pergunta. Para acompanhar o caminho, some ou conte: "faltam dois critérios, ontem faltavam cinco" é informação boa. Para decidir se outra pessoa pode confiar, exija todos. O erro da reunião da cooperativa foi usar o número do caminho para responder à pergunta da porta.

## Prever que "falta pouco" é o erro mais caro do assunto
Existe um nome para o projeto que chega depressa a 90% e estaciona. David Ford e John Sterman descrevem a **síndrome dos 90%**: o projeto alcança cerca de 90% do avanço no prazo original, empaca e termina depois de mais ou menos o dobro do tempo [@fordsterman1999, p. 3]. Abdel-Hamid já a tratava, em 1988, como fenômeno espalhado nos projetos de software [@abdelhamid1988].

Um dos projetos de chip que Ford e Sterman acompanharam mostra a curva. No prazo, na semana 39, o avanço registrado era de 73%. O ritmo caiu pela metade, de 1,8% para 0,9% por semana, e o projeto acabou na semana 69, com 77% de atraso [@fordsterman1999, p. 16].

Por que tanta gente competente prevê mal? O estudo aponta duas causas que se somam. A primeira é que erro não descoberto conta como trabalho feito. Enquanto ninguém confere, o avanço é alto e falso. A segunda é que descobrir um erro e contar são coisas diferentes, e contar tem preço. Voltaremos a isso em "Quebre de propósito".

A previsão melhora quando muda a unidade. Pergunte "quantos itens cumprem a lista inteira?", e não "quanto falta?". O primeiro número anda devagar, sobe em degraus e pode ser conferido por outra pessoa. Transformar esses degraus em data é o que ensina [aula:previsao].

## "Duas pessoas conferem e concordam" é uma aposta alta
A ideia da aula diz que um item é verificável quando duas pessoas chegam à mesma resposta. Parece um requisito modesto. O caso mais bem estudado mostra que ele é exigente.

As diretrizes internacionais de acessibilidade para a web, a WCAG, foram escritas com esse cuidado. Seus critérios são redigidos como afirmações testáveis, que não dependem de uma tecnologia [@wcag22]. Na versão 2.0, a expectativa era que ao menos 80% das pessoas avaliadoras com conhecimento concordassem sobre a conclusão de cada critério testado por gente. Brajnik, Yesilada e Harper puseram a expectativa à prova. Vinte e cinco avaliadores experientes auditaram quatro páginas. A concordância de 80% **quase nunca aconteceu**. A média ficou entre 70% e 75%, com taxa de erro em torno de 29% [@brajnik2012].

São critérios redigidos com cuidado por especialistas e discutidos em público antes da publicação. Se eles param em três quartos de concordância, uma linha como "tela acessível", escrita em cinco minutos na sexta-feira, deve ficar bem abaixo.

::: exemplo O que 72% de concordância faz com uma lista de dez linhas
Suponha dez linhas que dependem de julgamento, cada uma com 72,5% de chance de duas pessoas concordarem, sem relação entre si. A chance de as duas folhas saírem **iguais em todas as linhas** é $0{,}725^{10} \approx 4\%$. Com 95% de concordância por linha, sobe para 60%. Com 99%, para 90%. A independência é uma simplificação: na vida real, páginas ruins puxam várias linhas ao mesmo tempo.
:::

A lição para quem escreve a lista é prática. Antes de discutir se um critério é importante, faça o teste das duas pessoas com um item real. Se elas discordam, o problema está na linha, e não nelas. A técnica de medir essa concordância, com o desconto do acaso, é o assunto de [aula:operacional].

# rodar
## Uma nota de corte alta vira tolerância quando a lista cresce
"Exigir 100% é rigor demais; 90% está ótimo." A frase parece razoável e esconde uma conta. Com poucos critérios, 90% e "todos" são a mesma regra. Com muitos, deixam de ser, sem que ninguém tenha mudado nada.

::: teorema Quando a nota de corte equivale a exigir tudo
Cada critério $i$ vale 1 se cumprido e 0 se não, com peso $w_i > 0$ e pesos que somam 1. Libera-se o item quando a nota $\sum w_i x_i$ é pelo menos $t$, com $0 < t \le 1$. Essa regra equivale a exigir todos os critérios se, e somente se, $t > 1 - w_{\min}$, em que $w_{\min}$ é o menor peso.
:::
::: demonstracao
Se todos são cumpridos, a nota é 1 e o item passa nas duas regras. Resta ver quando a nota reprova todo item com alguma falha. A maior nota possível com ao menos uma falha acontece quando falha **só** o critério de menor peso, e vale $1 - w_{\min}$. Se $t > 1 - w_{\min}$, essa nota não alcança o corte e nenhuma outra com falha alcança, então as regras coincidem. Se $t \le 1 - w_{\min}$, o item que falha só no critério de menor peso é liberado pela nota e barrado pela exigência, então as regras diferem.
:::

Com $n$ critérios de peso igual, $w_{\min} = 1/n$, e a condição vira $t > 1 - 1/n$. O número de falhas que a nota tolera é o maior inteiro até $n(1-t)$.

```svg alt="Quatro linhas de quadrados para listas de 5, 10, 20 e 30 critérios com corte de 90 por cento; a lista de 5 não tolera falha, a de 10 tolera uma, a de 20 duas e a de 30 três" legenda="Cada quadrado é um critério. Os quadrados com x são as falhas que o corte de 90% deixa passar. A regra escrita é a mesma nas quatro linhas."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">critérios na lista, corte de 90%</text><text x="40" y="56.0" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">5</text><rect x="54" y="42" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="71" y="42" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="88" y="42" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="105" y="42" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="122" y="42" width="14" height="16" rx="3" fill="#2b6a53"/><text x="322" y="56.0" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">passa 0</text><text x="40" y="102.0" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">10</text><rect x="54" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="71" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="88" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="105" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="122" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="139" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="156" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="173" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="190" y="88" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="207" y="88" width="14" height="16" rx="3" fill="#fb8b8b"/><path d="M210 92l8 8M218 92l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><text x="322" y="102.0" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">passa 1</text><text x="40" y="158.0" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">20</text><rect x="54" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="71" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="88" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="105" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="122" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="139" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="156" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="173" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="190" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="207" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="224" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="241" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="258" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="275" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="292" y="134" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="54" y="154" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="71" y="154" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="88" y="154" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="105" y="154" width="14" height="16" rx="3" fill="#fb8b8b"/><path d="M108 158l8 8M116 158l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><rect x="122" y="154" width="14" height="16" rx="3" fill="#fb8b8b"/><path d="M125 158l8 8M133 158l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><text x="322" y="158.0" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">passam 2</text><text x="40" y="224.0" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">30</text><rect x="54" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="71" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="88" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="105" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="122" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="139" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="156" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="173" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="190" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="207" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="224" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="241" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="258" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="275" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="292" y="200" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="54" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="71" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="88" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="105" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="122" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="139" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="156" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="173" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="190" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="207" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="224" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="241" y="220" width="14" height="16" rx="3" fill="#2b6a53"/><rect x="258" y="220" width="14" height="16" rx="3" fill="#fb8b8b"/><path d="M261 224l8 8M269 224l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><rect x="275" y="220" width="14" height="16" rx="3" fill="#fb8b8b"/><path d="M278 224l8 8M286 224l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><rect x="292" y="220" width="14" height="16" rx="3" fill="#fb8b8b"/><path d="M295 224l8 8M303 224l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><text x="322" y="224.0" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">passam 3</text><text x="200" y="280" font-size="15" fill="#e6edf3" text-anchor="middle">a regra não mudou; o rigor, sim</text></svg>
```

O estrago cresce com a boa intenção. Um time que passa de 8 para 20 critérios e conserva o corte de 90% acha que ficou mais rigoroso. Antes nenhuma falha passava; agora passam duas, e quem escolhe quais é o acaso ou a pressa. Pesos pioram o quadro: basear o corte em pesos permite que o critério leve, em geral o de quem reclama menos, seja sempre o sacrificado.

## O que "pronto" garante, mesmo quando todos os critérios passam
Agora o problema oposto. Suponha a regra certa, a conjunção, aplicada com honestidade. A conferência, porém, é humana e deixa escapar coisas. Quanto vale a palavra "pronto"?

Seja $q$ a chance de um critério não estar cumprido de verdade e $d$ a chance de a conferência perceber isso. Suponha critérios independentes e nenhuma reprovação por engano.

- A chance de um item estar mesmo em ordem nas $n$ linhas é $(1-q)^n$.
- A chance de ele ser **declarado** pronto é $(1-qd)^n$, porque cada linha só reprova quando há falha e alguém a vê.
- Então, entre os itens declarados prontos, a parte que está em ordem é a razão das duas:

$$ \Pr[\text{em ordem} \mid \text{declarado pronto}] = \left(\frac{1-q}{1-qd}\right)^{n} $$

A tabela traz a conta para $q = 0{,}10$, isto é, 10% de chance de falha em cada linha.

| Linhas na lista | A conferência vê 50% das falhas | Vê 70% | Vê 90% |
|---|---|---|---|
| 5 | 76% | 85% | 95% |
| 10 | 58% | 72% | 90% |
| 20 | 34% | 52% | 80% |
| 30 | 20% | 37% | 72% |

Refaça uma casa, a de dez linhas com conferência que vê 70%. Em cada linha, a chance de estar em ordem é 0,90, e a de ser aprovada é $1 - 0{,}10 \times 0{,}70 = 0{,}93$. A razão é $0{,}90 / 0{,}93 = 0{,}968$. Dez linhas pedem essa razão multiplicada por ela mesma dez vezes: $0{,}968^{10} = 0{,}72$. Em uma planilha, troque os 10% de falha pelos do seu time.

Com 10% de falha por linha e conferência que vê 70% delas, uma lista de dez linhas entrega 72% de itens em ordem entre os que declara prontos. Com vinte linhas, 52%. Isso **não** quer dizer que a lista longa é pior: ela examina mais coisas, e um item que passa nela tem menos falhas do que teria sem conferência. Quer dizer que a frase "pronto, segundo a nossa lista de vinte linhas" promete mais do que consegue sustentar.

```svg alt="Gráfico com três curvas da chance de um item declarado pronto estar mesmo em ordem, conforme o tamanho da lista, de 1 a 30 critérios; com detecção de 90 por cento cai a 72, com 70 por cento cai a 37 e com 50 por cento cai a 20" legenda="Siga cada curva da esquerda para a direita. Quanto pior a conferência, mais depressa a palavra pronto perde valor quando a lista cresce. Valores do modelo."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M56 30V216H340" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M56 36H340" stroke="#334155" stroke-dasharray="3 5"/><text x="50" y="41" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><path d="M56 126H340" stroke="#334155" stroke-dasharray="3 5"/><text x="50" y="131" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="65" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="148" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="240" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="332" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">30</text><polyline points="65.2,38.0 74.4,39.9 83.6,41.9 92.8,43.8 102.0,45.7 111.2,47.5 120.4,49.4 129.6,51.2 138.8,53.0 148.0,54.8 157.2,56.6 166.4,58.4 175.6,60.1 184.8,61.8 194.0,63.5 203.2,65.2 212.4,66.8 221.6,68.5 230.8,70.1 240.0,71.7 249.2,73.3 258.4,74.8 267.6,76.4 276.8,77.9 286.0,79.4 295.2,80.9 304.4,82.4 313.6,83.9 322.8,85.4 332.0,86.8" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="332" cy="87" r="5" fill="#34d399"/><text x="344" y="93" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">72%</text><polyline points="65.2,41.8 74.4,47.4 83.6,52.9 92.8,58.1 102.0,63.2 111.2,68.1 120.4,72.9 129.6,77.5 138.8,82.0 148.0,86.3 157.2,90.5 166.4,94.6 175.6,98.5 184.8,102.3 194.0,105.9 203.2,109.5 212.4,112.9 221.6,116.2 230.8,119.5 240.0,122.6 249.2,125.6 258.4,128.5 267.6,131.3 276.8,134.1 286.0,136.7 295.2,139.3 304.4,141.7 313.6,144.1 322.8,146.4 332.0,148.7" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="9 5"/><circle cx="332" cy="149" r="5" fill="#facc15"/><text x="344" y="155" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">37%</text><polyline points="65.2,45.5 74.4,54.4 83.6,63.0 92.8,71.0 102.0,78.6 111.2,85.9 120.4,92.7 129.6,99.2 138.8,105.4 148.0,111.2 157.2,116.7 166.4,121.9 175.6,126.9 184.8,131.6 194.0,136.0 203.2,140.2 212.4,144.2 221.6,148.0 230.8,151.6 240.0,155.0 249.2,158.2 258.4,161.2 267.6,164.1 276.8,166.8 286.0,169.4 295.2,171.9 304.4,174.2 313.6,176.4 322.8,178.5 332.0,180.4" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="3 5"/><circle cx="332" cy="180" r="5" fill="#fb8b8b"/><text x="344" y="186" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">20%</text><text x="250" y="64" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">vê 90% das falhas</text><text x="244" y="109" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">vê 70%</text><text x="74" y="176" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">vê 50%</text><text x="200" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">linhas na lista</text><text x="12" y="20" font-size="15" fill="#a9b7c6" text-anchor="start">em ordem, entre os declarados prontos</text><text x="200" y="288" font-size="15" fill="#a9b7c6" text-anchor="middle">10% de falha por linha</text></svg>
```

A fórmula também mostra o que vale mais a pena melhorar. Aumentar $d$, conferindo por programa ou com outra pessoa, sustenta a promessa. Diminuir $q$, com um jeito de trabalhar que impede o erro, sustenta ainda mais, porque a falha nem chega à porta. É o assunto de [aula:poka].

::: limite O que o modelo deixa de fora
Falhas andam em grupo: um dia corrido estraga várias linhas de uma vez, e a independência exagera a queda das curvas. A conferência também reprova por engano, o que custa retrabalho e desgasta a lista. E o modelo só fala das linhas escritas. Um item em ordem nas $n$ linhas pode falhar em algo que ninguém listou.
:::

## Quanto uma linha precisa render para ficar
Cada critério cobra um pedágio em todos os itens e devolve algo nos poucos que falham. Dá para comparar os dois lados.

Seja $c$ o custo de conferir a linha em um item, $q$ a frequência da falha, $d$ a chance de percebê-la, $F$ o custo de corrigir agora e $L$ o custo de corrigir depois do lançamento, com o dano a quem usa incluído. A linha se paga quando

$$ q\,d\,(L - F) > c $$

Na cooperativa, ouvir a tela com o leitor custa 15 minutos, ou 0,25 hora. O time estima que 8% das telas saem com falha e que a escuta pega 90% delas. Corrigir agora leva 2 horas; depois do lançamento, 14, contando atendimento e novo lançamento. O ganho esperado é $0{,}08 \cdot 0{,}9 \cdot 12 = 0{,}86$ hora por item, mais de três vezes o custo. A linha continuaria valendo a pena enquanto a falha aparecesse em mais de 2,3% das telas, que é $0{,}25 / (0{,}9 \cdot 12)$. Todos os números são inventados.

Duas advertências mudam a decisão. O dano em $L$ costuma ser contado só do lado de quem produz. Se a tela sem texto deixa uma pessoa sem a conta, e ela paga multa por atraso, o custo existe e não aparece na planilha do time. E há linhas que **não entram nessa conta**. No Brasil, a acessibilidade nos sites de empresas e de órgãos de governo é obrigação legal [@lbi, art. 63]. Obrigação não se cancela porque a frequência caiu.

## Uma linha que nunca reprova: quanto silêncio é preciso
A aula sugere rever o critério que nunca reprova nada. Antes de aposentá-lo, vale saber o que o silêncio prova. Vinte itens sem falha provam menos do que parecem.

::: teorema O silêncio e o seu limite
Se uma linha foi conferida em $n$ itens independentes e nunca reprovou, então toda taxa de falha $q$ maior que $1 - 0{,}05^{1/n}$ é incompatível com o que se viu, ao nível de 5%. Para $n$ grande, esse limite fica perto de $3/n$.
:::
::: demonstracao
Com taxa $q$, a chance de nenhuma falha em $n$ itens é $(1-q)^n$. Ela é menor que 5% exatamente quando $1-q < 0{,}05^{1/n}$, isto é, $q > 1 - 0{,}05^{1/n}$. Para a aproximação, escreva $0{,}05^{1/n} = e^{\ln(0{,}05)/n}$. Como $\ln(0{,}05) \approx -2{,}996$ e $e^{-x} \approx 1 - x$ para $x$ pequeno, o limite é próximo de $2{,}996/n$.
:::

Depois de 20 itens em silêncio, a falha ainda pode ocorrer em até 14% deles. Depois de 60, em até 4,9%. Volte à conta da cooperativa: a escuta com leitor se paga acima de 2,3%. Nem 60 itens limpos seriam suficientes para dispensá-la por economia. Seriam precisos perto de 130.

Há ainda uma explicação que a estatística não vê. A linha pode nunca reprovar **porque existe**: as pessoas cuidam daquilo por saberem que será conferido. Uma linha barata e silenciosa deve ficar. Uma linha cara e silenciosa merece um teste: suspenda por um mês, com data para voltar, e olhe o que aparece.

## O trabalho que a lista ainda não cobre não some, acumula
Nem todo time consegue, hoje, cumprir a lista que o produto precisaria para ser lançado. O teste de carga exige um ambiente que chega em março; a revisão jurídica atende uma vez por mês. O que sobra entre a lista de hoje e o lançamento é **trabalho por fazer**, item a item.

Suponha seis sprints, oito itens em cada uma e três horas de sobra por item. No fim, há $6 \cdot 8 \cdot 3 = 144$ horas escondidas atrás de 48 itens "prontos". O gráfico de avanço mostra 100%. Se a capacidade do time é de 180 horas por sprint, falta quase uma sprint inteira, que ninguém anunciou.

A saída honesta tem duas partes. Escreva a sobra ao lado da lista, com o tamanho dela e quem pode reduzi-la. E trate cada linha que migra da sobra para a lista como uma conquista do time, porque é: ela encurta a distância entre "pronto" e "em uso". Sprint a sprint, a pergunta "o que nos impede de conferir isto agora?" rende mais do que "por que atrasou?".

::: experimento Meça a sua lista em uma hora
Pegue os últimos dez itens declarados prontos. Para cada linha da lista, peça a duas pessoas que confiram de novo, sem conversar. Anote três números: em quantas linhas elas discordaram, em quantos itens apareceu uma falha não vista e quais linhas nunca reprovaram ninguém. O primeiro número fala da redação, o segundo da conferência e o terceiro abre a conversa sobre aposentar linhas. Dez itens são poucos para estimar uma taxa, e bastantes para achar uma linha ruim.
:::

# linhas
## Três artefatos, três compromissos, três perguntas que só eles respondem
O caso citou os três pares. Cada um existe porque sem ele o artefato vira depósito.

**Product Backlog e meta do produto.** O backlog é uma lista ordenada e viva do que falta para melhorar o produto. Sem meta, tudo parece caber, e a ordem vira disputa de volume. O guia descreve a meta do produto como um estado futuro que serve de alvo, e pede que o time cumpra **ou abandone** uma antes de assumir a próxima [@guia2020]. A palavra abandonar é a parte útil: uma meta que ninguém pode largar deixou de ser hipótese.

**Sprint Backlog e meta da sprint.** O plano da sprint reúne o porquê, o quê e o como. A meta é o compromisso, e a quantidade de itens não é. Se o trabalho se mostra diferente, o time negocia o escopo sem mexer na meta [@guia2020]. O que isso muda nos eventos está em [aula:scrum].

**Incremento e definição de pronto.** Os dois primeiros compromissos falam do futuro: aonde ir, por que agora. O terceiro fala do que já existe. Por isso é o único dos três que se responde com sim ou não.

Os pares também dependem uns dos outros, e a dependência tem direção. Sem definição de pronto, ninguém sabe quanto trabalho cabe na sprint, porque "terminar" muda de tamanho a cada conversa. O guia diz que conhecer a própria definição de pronto deixa as pessoas mais confiantes na previsão da sprint [@guia2020]. Se a previsão da sprint vale pouco, a ordem do backlog vira desejo. Um defeito na última caixa sobe até a primeira.

| Artefato | Sinal de que o compromisso sumiu | Pergunta para trazê-lo de volta |
|---|---|---|
| Product Backlog | Tem 300 itens e nenhum foi recusado este ano | Que estado do produto estes itens constroem? |
| Sprint Backlog | A sprint tem 11 itens sem relação entre si | Se só um resultado couber, qual é? |
| Incremento | "Falta só testar" aparece toda semana | O que a lista exige que ainda não fizemos? |

## Uma linha verificável tem cinco peças
A primeira passada pediu medida e limite. Para uma conferência que outra pessoa consiga repetir, são cinco peças. Esta é uma síntese da aula, e serve como roteiro de revisão.

1. **Objeto**: de que se fala. "A tela", "o texto de ajuda", "o registro de erro".
2. **Propriedade observável**: o que se olha. Segundos, quantidade, presença, comportamento.
3. **Limite**: até onde serve. Um número, ou um "nenhum", ou um "todos".
4. **Condição**: em que situação se mede. Aparelho, rede, volume de dados, ambiente.
5. **Conferência**: quem ou o quê responde, e onde fica a resposta.

A quarta peça é a mais esquecida e a que mais gera briga. "Abre em até 2 segundos" no computador de quem programa, com três contas no banco de dados de teste, é outra afirmação. Compare:

| Linha encontrada por aí | O que falta | Uma versão que se confere |
|---|---|---|
| Código revisado | Limite e conferência | Ao menos uma pessoa que não escreveu a mudança aprovou, com o registro na própria mudança |
| Nenhum defeito aberto | Condição e propriedade | Nenhum defeito conhecido que impeça ver, baixar ou pagar a conta |
| Documentação atualizada | Quase tudo | Uma pessoa do suporte executa o procedimento novo só com o texto |
| Tela rápida | Limite e condição | A conta abre em até 2 segundos em celular de entrada, em rede móvel, com 24 meses de histórico |
| Dados protegidos | Quase tudo | Quem tenta abrir a conta de outra pessoa recebe recusa, e a tentativa fica registrada |

Repare na última. "Dados protegidos" é uma família de critérios, e a versão verificável é **menor** do que ela. Essa perda é real e não some com esforço de redação. Escreva a linha pequena, porque ela protege de algo definido, e mantenha a preocupação grande em outro lugar, com outra técnica: revisão de ameaças, auditoria, teste com pessoas.

## O que as listas reais contêm, e o que quase não aparece
Vinte e quatro das 137 pessoas da pesquisa de Poznań mandaram a lista do seu projeto. Eram 143 linhas. O tema mais presente foi teste (29 linhas), seguido de revisão de código (15), critérios de aceite (15) e documentação (12). Exigências de conformidade com norma ou regulador apareceram em **uma** das 24 listas [@kopczynska2022, p. 14-17].

A revisão sistemática do grupo da Universidade Federal de Campina Grande, publicada em 2017, já tinha achado o campo magro: de 2.326 artigos, só 8 traziam critérios usados de verdade, com 62 critérios ao todo [@silva2017]. A pesquisa brasileira, aliás, é uma das que mais olharam para este assunto.

Olhe os verbos das linhas mais comuns: *revisado*, *testado*, *concluído*, *implantado*. São **atividades**. A definição do guia pede **estado**. A diferença aparece quando a atividade acontece e o estado não. "Testes funcionais executados" é verdade mesmo que metade tenha falhado. Na pesquisa, algumas listas diziam só que os testes foram executados; outras acrescentavam que passaram [@kopczynska2022, p. 18]. No texto, a diferença é de duas palavras. No produto, é a diferença entre ter olhado e ter visto que funciona.

Isso não condena toda linha de atividade. Às vezes não há como observar o estado, e a atividade é o melhor sinal disponível: "duas pessoas revisaram a regra de cálculo" vale porque não existe medidor de regra certa. A regra de uso é pedir o estado sempre que ele puder ser visto, e admitir a atividade como substituta, sabendo que é substituta.

## Uma lista, três alturas
Nem tudo cabe em cada item. Medir o desempenho com volume real a cada mudança de texto é desperdício; descobrir só no lançamento que a conta demora 9 segundos é pior. A saída que os estudos encontram é ter **níveis**. A revisão citada por Kopczyńska e colegas observou quatro: história, sprint, lançamento e projeto [@kopczynska2022, p. 4]. No caso vizinho da definição de preparado, times da Cisco criaram três: história, sprint e lançamento [@power2014].

```svg alt="Três faixas empilhadas: no lançamento, carga real, volta ensaiada e aviso a quem usa; na sprint, tudo junto funciona e o suporte resolve uma dúvida com o texto; no item, testes, revisão, dois segundos e texto para leitor de tela; uma seta aponta para baixo" legenda="Leia de baixo para cima: o que se confere mais vezes fica na base. A seta diz para onde o time tenta levar cada linha. Exemplo da cooperativa fictícia."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><rect x="74" y="14" width="312" height="76" rx="10" fill="#2f2545" stroke="#c084fc" stroke-width="2"/><text x="88" y="38" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">Pronto para lançar</text><text x="88" y="60" font-size="15" fill="#e6edf3" text-anchor="start">carga real, volta ensaiada,</text><text x="88" y="79" font-size="15" fill="#e6edf3" text-anchor="start">aviso a quem usa</text><rect x="52" y="102" width="334" height="76" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="66" y="126" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Pronto da sprint</text><text x="66" y="148" font-size="15" fill="#e6edf3" text-anchor="start">tudo junto funciona, e o suporte</text><text x="66" y="167" font-size="15" fill="#e6edf3" text-anchor="start">resolve uma dúvida com o texto</text><rect x="30" y="190" width="356" height="76" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="44" y="214" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Pronto do item</text><text x="44" y="236" font-size="15" fill="#e6edf3" text-anchor="start">testes, revisão, 2 segundos,</text><text x="44" y="255" font-size="15" fill="#e6edf3" text-anchor="start">texto para leitor de tela</text><path d="M16 30V250" stroke="#facc15" stroke-width="3"/><path d="M16 262l-7-13h14z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.2s" repeatCount="indefinite" path="M16 30V250"/></circle><text x="200" y="294" font-size="15" fill="#facc15" text-anchor="middle">a meta: trazer as linhas para baixo</text></svg>
```

Ter níveis traz um risco: a palavra "pronto" volta a ter três sentidos. Dois cuidados resolvem. Cada nível ganha um nome próprio, como "pronto do item" e "pronto para lançar". E o que falta entre um e outro fica visível, com tamanho, como na conta das 144 horas. O movimento desejado é sempre o mesmo: trazer linhas de cima para baixo, até que lançar deixe de ser um acontecimento.

## A escada do pronto: uma palavra para cada degrau
A lista responde sim ou não sobre um item. A liderança pergunta outra coisa: "onde isso está?". Na prática da autora, o time combina uma palavra para cada degrau, e ninguém diz "pronto" sem dizer em qual.

| Degrau | O que já é verdade | O que ainda pode dar errado |
|---|---|---|
| Desenhado | Alguém revisou o desenho | Tudo o que só aparece ao construir |
| Funcionando em teste | Roda, com dados de ensaio | Volume, dados reais, permissões |
| Conferido por quem é dono | A área dona olhou o resultado e disse sim | O que acontece no dia a dia |
| Em produção | As pessoas conseguem usar | Elas podem não usar, ou não entender |
| Aceito por quem usa | Quem usa resolveu o que precisava | Manutenção e mudança |

Na cooperativa de energia solar, o item já cumpre a definição de pronto do time. Falta o lançamento. Na reunião do conselho, Marcos diz: "a segunda via está no ar". Zuleica, que preside, pega o celular e procura a conta da própria casa. Não aparece. O sistema novo tem os dados de duas das seis cidades, e a dela não é uma delas.

Marcos pode explicar que era quase isso. Pode dizer que o ambiente de teste confundiu todo mundo. As duas saídas têm um fundo de verdade. Ele escolhe uma terceira, em três frases: "Obrigado, eu disse errado. Está em teste, com duas cidades. Em produção, para as seis, no dia 22, se o faturamento conferir as contas até o dia 18."

O preço é visível. O anúncio perdeu o brilho, e o conselho viu o erro. O preço da outra escolha apareceria no mês seguinte, quando Zuleica ouvisse "pronto" de qualquer equipe e pegasse o celular para conferir.

### O que cada um ganha com a palavra vaga
Convém olhar por que ela sobrevive. Marcos prometeu a entrega, e "está no ar" encerra a cobrança. Lia sabia das duas cidades e ficou calada, porque corrigir um colega diante do conselho parece deslealdade. Zuleica tinha interesse em ouvir a frase: ela falaria com os cooperados no sábado. Uma palavra imprecisa pode servir às três pessoas ao mesmo tempo, e por isso ninguém a conserta.

O combinado muda depois daquele dia. Qualquer pessoa pode perguntar "em que degrau?", e a pergunta não conta como crítica. Lia ganha um jeito de corrigir sem expor.

### Uma escada famosa, e onde ela range
A NASA criou nos anos 1970 uma escala de maturidade de tecnologia, usada até hoje para decidir investimentos de muitos milhões. Alison Olechowski e colegas entrevistaram 19 pessoas de sete organizações que a aplicam e encontraram 15 dificuldades, em três grupos: a complexidade do sistema, o planejamento e a revisão, e a validade da avaliação. Quem usa a escala apontou as de **complexidade do sistema** como as mais críticas [@olechowski2020]. Lemos o resumo.

A lição para o time é da aula. Um degrau descreve uma peça. A tela da cooperativa estava dois degraus à frente dos dados que ela mostra, e o degrau que Zuleica sentiu foi o dos dados. Quando várias peças entram na mesma frase, vale **o degrau da peça mais atrasada**, com o nome dela. A segunda lição vem do terceiro grupo: alguém precisa dizer quem confirma cada degrau. "Conferido por quem é dono" só existe se a dona disse sim, e não se o time achou que ela diria.

### Pronto também é provar o que não está lá
Alguns acordos são sobre ausência. A cooperativa decidiu que a gráfica que imprime as contas não recebe a data de nascimento de ninguém. "Não pedimos esse campo" não prova nada. O critério ganha uma busca pela data de nascimento no arquivo enviado, e o resultado precisa ser **zero**.

Há uma armadilha: a busca com o nome errado também devolve zero. Por isso ela roda antes em um arquivo de ensaio que **contém** o campo, e ali precisa achar. Zero no arquivo de verdade só vale depois disso. A busca fica guardada e roda a cada envio, porque um campo pode voltar sem que ninguém decida.

Quem pede essa linha costuma ser visto como quem atrasa. Diga em voz alta quem ela protege: a cooperada que nunca vai saber que esse risco existiu.

::: exercicio Em que degrau?
Diga o degrau de cada frase e o que falta para o próximo. (a) "O relatório novo já saiu certo no meu computador." (b) "A tela está publicada, e em duas semanas ninguém a abriu." (c) "O financeiro ainda não olhou, mas os números batem." Depois escreva como corrigiria, em reunião, uma colega que disse "está pronto" sobre a frase (c).
:::
::: solucao
(a) Funcionando em teste; falta a conferência de quem é dono. (b) Em produção; falta saber se serve a alguém, e talvez perguntar por que não abriram. (c) Funcionando em teste, mesmo com os números batendo: a dona não disse sim. Correção possível: "Para eu anotar certo: está em teste, e o financeiro confere quando?".

**Correção, de 0 a 5.** Acerta os três degraus (2). Em (c), não confunde estar certo com estar conferido (1). A correção é uma pergunta que dá à colega a chance de completar (1), e pede uma data (1).
:::

**Um degrau acima.** Quem é principal pede que o degrau apareça no relato de todas as equipes com as mesmas palavras, e aceita que alguma delas precise de um degrau a mais. Uma diretora repara no que faz com a palavra. Se ela anuncia fora o que ouviu dentro, pergunta antes: "posso dizer isso a quem vai tentar usar amanhã?". E, se só o último degrau rende elogio, as equipes vão subir a escada com a boca. A linha por frente, com marco e dependência, está em [aula:status].

## Requisito de qualidade: geral na lista, específico no item
Segurança, privacidade, desempenho e acessibilidade são os que mais se perdem. Behutiye e colegas citam dois achados sobre o porquê: times têm dificuldade em escrever a definição de pronto para requisitos de qualidade, e parte da dificuldade vem de não os entenderem bem [@behutiye2020, p. 2]. Felipe Ramos, na tese que defendeu em Campina Grande, parte do mesmo diagnóstico: as práticas ágeis tendem a deixar requisitos não funcionais para os últimos estágios, e pôr esses requisitos na definição de pronto ainda deixa por conta do time **descobrir quais são** [@ramos2019, p. 5].

Um trabalho recente de pesquisadoras e pesquisadores do CEFET de Minas Gerais e do Instituto Politécnico de Bragança mostra um caminho concreto. O grupo pegou um padrão público de segurança de aplicações, o OWASP ASVS, no nível mais básico, com 128 exigências. Uma pessoa especialista em segurança e uma em engenharia de software classificaram cada uma. Quarenta e cinco valem para o incremento inteiro e foram para a definição de pronto. Oitenta e três só fazem sentido em certos itens, como regras de senha, e viram critério de aceite quando o item trata daquilo [@dalpra2025, p. 8-9].

A separação é a contribuição mais útil. Quem põe as 128 na lista geral cria um formulário que ninguém lê. Quem não põe nenhuma torce para alguém lembrar. A pergunta que separa é curta: **esta exigência vale até para uma mudança de texto?** Se sim, lista geral, de preferência conferida por programa. Se não, ela vira pergunta na hora de escrever o item.

::: limite Um caso, avaliado por quem propôs
O estudo aplicou a proposta a dez histórias de um sistema, e quem avaliou foi quem criou. Quarenta e cinco linhas gerais ainda são muitas para mãos humanas: os autores contam com testes de invasão automatizados para conferi-las [@dalpra2025, p. 9].
:::

## Quem escreve, quem muda e quem fica de fora
Pelo guia, o padrão da organização é piso obrigatório; onde não há, o time inteiro cria a sua. Na prática relatada, o time de desenvolvimento participa em 107 dos 137 projetos, a pessoa de produto em 77, a Scrum Master em 56, arquitetura em 24 e clientes em 10 [@kopczynska2022, p. 14].

O avesso desses números é o que importa. Em 22% dos projetos, a lista foi criada **sem** quem desenvolve. Em 26 deles, ela nem estava escrita. Em 15, nunca foi atualizada, enquanto 72 só a mudam quando aparece um problema [@kopczynska2022, p. 14]. Uma lista imposta, falada ou parada no tempo é um tipo de documento que cumpre a cerimônia e não orienta ninguém.

Quem deveria estar na sala e raramente está? O suporte, que sabe quais falhas voltam. Quem opera o sistema de madrugada. Uma pessoa que use tecnologia assistiva. O jurídico, para as linhas que a lei pede. Não precisam escrever a lista: precisam ser ouvidos uma vez por trimestre com uma pergunta: *o que chegou "pronto" até você e não estava?*

Sobre o padrão da organização, a regra de bolso da aula é: **poucas linhas, só as que protegem quem está fora do time, e todas conferíveis por programa ou com o serviço de conferência já oferecido**. Problemas com uma lista universal apareceram em 71% dos projetos da pesquisa [@kopczynska2022, p. 23]. Uma linha corporativa que manda fazer, sem dar o meio, transfere o custo e chama de qualidade.

## Vários times, um produto, uma lista
O guia tem uma exigência que costuma ser lida depressa: se vários times trabalham no mesmo produto, eles precisam definir **juntos** a mesma definição de pronto e cumpri-la [@guia2020]. O motivo é a soma. O incremento de um time se junta ao do outro, e quem usa recebe os dois. Se um testa a volta e o outro não, o produto inteiro não tem volta testada.

A propriedade é dura: em uma conjunção, o todo herda a linha mais fraca. Três times com listas de dez linhas, cada um deixando de fora uma linha diferente, entregam juntos um produto que garante no máximo as sete linhas em comum. Ninguém percebe olhando o próprio quadro.

A regra não obriga todos à **mesma lista inteira**. Um time pode ter linhas a mais. O que precisa ser igual é o mínimo que se promete a quem recebe a soma. Quando os times cuidam de produtos diferentes, listas diferentes são sinal de saúde, e copiar a do vizinho é só o caminho rápido para linhas que ninguém entende.

## Preparado para começar: conversa ou catraca?
A primeira passada disse que o Scrum não pede uma definição de preparado. Muitos times a criam, e a evidência sobre ela é pequena e interessante.

Mark van der Meer entrevistou 14 pessoas de times Scrum, em áreas como transporte público, educação e segurança, para a dissertação de mestrado que defendeu em Utrecht. O ganho mais curioso foi social. Uma pessoa de produto contou que, com os critérios à vista, desenvolvedoras e desenvolvedores juniores passaram a apontar problemas que antes deixavam para os seniores [@vandermeer2024, p. 18]. O critério escrito deu a quem tem menos poder um motivo que não era opinião.

O mesmo estudo mostra o risco. Um dos participantes contou que quase não usava mais a definição de pronto, porque a de preparado já obrigava a quebrar tudo em tarefas antes de começar. Outro resumiu a sua definição de pronto como a satisfação da pessoa de produto [@vandermeer2024, p. 18]. Repare no deslocamento: a exigência saiu do resultado e foi para a entrada. O time fica rigoroso com o que ainda não sabe e brando com o que já fez.

Um critério simples separa os dois usos. Se o item incompleto gera uma **conversa** no mesmo dia, a lista de preparado ajuda. Se gera uma **devolução**, ela virou catraca, e o aprendizado que só viria fazendo foi empurrado para antes de fazer. Times que recebem trabalho de fora, com pouco acesso a quem pediu, têm mais motivo para usá-la.

## O que a máquina confere, e o que continua com gente
Automatizar é o melhor investimento que uma lista pode receber, porque aumenta o $d$ da fórmula e zera a discussão. Só que o verde do programa tem um alcance, e quase nunca ele vem escrito.

Vigo, Brown e Conway testaram seis ferramentas automáticas de acessibilidade contra as diretrizes da WCAG 2.0. Elas cobriam, no máximo, metade dos critérios. A capacidade de achar as violações existentes ficou entre 14% e 38%, e as que achavam mais também erravam mais. A conclusão deles, em termos práticos: usar só a ferramenta deixa um de cada dois critérios sem nem ser analisado e, dos analisados, pega cerca de quatro em cada dez [@vigo2013].

```svg alt="Dez quadrados representam dez critérios violados: dois pegos pela ferramenta, três analisados mas perdidos e cinco nem analisados" legenda="Imagine dez critérios violados em uma página. Com a proporção resumida pelo estudo de 2013, a ferramenta analisa cinco e pega dois."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="16" y="50" width="32" height="44" rx="6" fill="#34d399"/><path d="M24 72l6 8l11-16" fill="none" stroke="#0f1419" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><rect x="53" y="50" width="32" height="44" rx="6" fill="#34d399"/><path d="M61 72l6 8l11-16" fill="none" stroke="#0f1419" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><rect x="90" y="50" width="32" height="44" rx="6" fill="#facc15"/><text x="106" y="79" font-size="20" fill="#0f1419" text-anchor="middle" font-weight="700">?</text><rect x="127" y="50" width="32" height="44" rx="6" fill="#facc15"/><text x="143" y="79" font-size="20" fill="#0f1419" text-anchor="middle" font-weight="700">?</text><rect x="164" y="50" width="32" height="44" rx="6" fill="#facc15"/><text x="180" y="79" font-size="20" fill="#0f1419" text-anchor="middle" font-weight="700">?</text><rect x="201" y="50" width="32" height="44" rx="6" fill="#334155"/><text x="217" y="79" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">?</text><rect x="238" y="50" width="32" height="44" rx="6" fill="#334155"/><text x="254" y="79" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">?</text><rect x="275" y="50" width="32" height="44" rx="6" fill="#334155"/><text x="291" y="79" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">?</text><rect x="312" y="50" width="32" height="44" rx="6" fill="#334155"/><text x="328" y="79" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">?</text><rect x="349" y="50" width="32" height="44" rx="6" fill="#334155"/><text x="365" y="79" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">?</text><path d="M16 38V30H196V38" fill="none" stroke="#e6edf3" stroke-width="2"/><path d="M201 38V30H381V38" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="106" y="20" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">a ferramenta analisa</text><text x="291" y="20" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">nem analisa</text><rect x="24" y="110" width="20" height="20" rx="4" fill="#34d399" stroke="#94a3b8"/><text x="56" y="126" font-size="15" fill="#e6edf3" text-anchor="start">pegos: 2</text><rect x="24" y="144" width="20" height="20" rx="4" fill="#facc15" stroke="#94a3b8"/><text x="56" y="160" font-size="15" fill="#e6edf3" text-anchor="start">analisados e perdidos: 3</text><rect x="24" y="178" width="20" height="20" rx="4" fill="#334155" stroke="#94a3b8"/><text x="56" y="194" font-size="15" fill="#e6edf3" text-anchor="start">fora do alcance: 5</text><text x="200" y="236" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">quem usa a página encontra os outros 8</text></svg>
```

As ferramentas são de 2013 e melhoraram; a proporção de hoje é outra, e não a medimos. A forma do problema continua. O próprio material do W3C avisa que testar os critérios combina máquina e avaliação humana. E acrescenta a frase que todo time deveria pendurar ao lado da lista: um conteúdo pode satisfazer **todos** os critérios e ainda assim não ser utilizável por pessoas com certas deficiências; por isso recomenda também testes de uso [@w3cconformidade].

Traduzindo para a lista inteira: **pronto é o piso da confiança, e não o teto da qualidade**. Escreva ao lado de cada linha automática o que ela *não* vê. "Verifica contraste e texto alternativo presente; não verifica se o texto faz sentido." É meia linha a mais, e ela impede que um símbolo verde responda por uma pergunta que ninguém fez.

# quebre
## Queensland: quando o item não passa na régua, muda-se a régua
Em março de 2010, a rede pública de saúde do estado de Queensland, na Austrália, trocou a folha de pagamento de cerca de 78 mil pessoas. Era a sétima data marcada; as seis anteriores tinham sido perdidas. Houve quem ficasse sem salário, quem recebesse errado e quem recebesse depois de ter saído [@charette2010queensland].

O relatório do Auditor-Geral do estado, citado longamente pela IEEE Spectrum, conta o que aconteceu com os critérios. Os defeitos eram classificados em quatro severidades, da 1, que impede tudo, à 4, cosmética. Durante a terceira rodada dos testes de aceitação, em 9 de julho de 2009, o conselho do projeto **revisou as definições de severidade**. Vários defeitos de severidade 2 passaram a ser de severidade 3. O critério de saída da rodada seguinte também mudou: nenhum defeito de severidade 1 e um plano de gestão para os demais. O auditor registra que as mudanças tiveram efeito significativo em permitir que o projeto passasse [@charette2010queensland].

```svg alt="Dois painéis com os mesmos oito pontos; no da esquerda, seis estão acima da linha e impedem o lançamento; no da direita a linha subiu e só dois ficam acima dela" legenda="Compare os painéis. Os pontos são iguais nos dois; só a linha se moveu. Desenho esquemático: a fonte não informa quantos defeitos mudaram de classe."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="10" y="36" width="184" height="180" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="102" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">antes</text><circle cx="50" cy="60" r="8" fill="#fb8b8b"/><path d="M46 56l8 8M54 56l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="120" cy="72" r="8" fill="#fb8b8b"/><path d="M116 68l8 8M124 68l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="84" cy="112" r="8" fill="#fb8b8b"/><path d="M80 108l8 8M88 108l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="150" cy="126" r="8" fill="#fb8b8b"/><path d="M146 122l8 8M154 122l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="50" cy="140" r="8" fill="#fb8b8b"/><path d="M46 136l8 8M54 136l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="110" cy="152" r="8" fill="#fb8b8b"/><path d="M106 148l8 8M114 148l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="160" cy="188" r="8" fill="#94a3b8"/><circle cx="70" cy="190" r="8" fill="#94a3b8"/><path d="M16 166H188" stroke="#facc15" stroke-width="4"/><rect x="206" y="36" width="184" height="180" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="298" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">depois da revisão</text><circle cx="246" cy="60" r="8" fill="#fb8b8b"/><path d="M242 56l8 8M250 56l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="316" cy="72" r="8" fill="#fb8b8b"/><path d="M312 68l8 8M320 68l-8 8" stroke="#0f1419" stroke-width="2.5" stroke-linecap="round"/><circle cx="280" cy="112" r="8" fill="#94a3b8"/><circle cx="346" cy="126" r="8" fill="#94a3b8"/><circle cx="246" cy="140" r="8" fill="#94a3b8"/><circle cx="306" cy="152" r="8" fill="#94a3b8"/><circle cx="356" cy="188" r="8" fill="#94a3b8"/><circle cx="266" cy="190" r="8" fill="#94a3b8"/><path d="M212 94H384" stroke="#facc15" stroke-width="4"/><text x="102" y="240" font-size="15" fill="#fb8b8b" text-anchor="middle">6 impedem</text><text x="298" y="240" font-size="15" fill="#34d399" text-anchor="middle">2 impedem</text><text x="200" y="268" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">os defeitos são os mesmos; a linha subiu</text></svg>
```

Conte agora o caso pelo lado do conselho. Eles avaliaram que vários daqueles defeitos tinham contorno aceitável e não produziriam pagamento errado. Continuar com o sistema antigo, sem suporte do fornecedor, também era um risco, e as pessoas julgaram que era o maior. A empresa contratada declarou que o projeto tinha sido um êxito [@charette2010queensland]. Ninguém precisou mentir. Reclassificar um defeito com cuidado é até um bom hábito.

O defeito está no **momento** e na **direção**. A régua mudou depois de conhecido o resultado, por quem precisava do resultado, no sentido que o melhorava. Uma única dessas três coisas é comum. As três juntas são o sinal de alarme. Daí sai uma regra que cabe em uma linha: mudança na definição de pronto vale para o **próximo** item, nunca para o que está sendo julgado. Se este item precisa sair, o nome do ato é exceção.

## Phoenix: quando todos sabem e ninguém escreve
O governo federal do Canadá pôs no ar, em fevereiro e abril de 2016, um sistema de pagamento chamado Phoenix. Em junho de 2017 havia 494.500 pedidos de pagamento pendentes, e os erros, para mais e para menos, somavam 520 milhões de dólares canadenses [@canada2018].

A comissão de contas públicas da Câmara dos Comuns reuniu os achados da auditoria. Lidos como uma definição de pronto, eles formam uma lista de quase tudo o que pode dar errado com uma:

- o departamento tinha identificado 984 funções necessárias; de 111 examinadas pela auditoria, 30 tinham sido **retiradas ou adiadas**, entre elas o pagamento retroativo;
- das 81 restantes, 20% não passaram no teste antes da entrada em uso, e as que falharam **não foram testadas de novo**;
- o piloto com um departamento foi **cancelado** porque havia defeitos graves e não havia tempo para remarcá-lo;
- a revisão externa de prontidão foi conduzida com perguntas e entrevistados aprovados por **quem seria avaliado**;
- outro relatório externo, que apontava como risco crítico não conseguir pagar as pessoas direito, chegou menos de duas semanas antes da primeira onda e não foi considerado;
- a decisão de prosseguir **não foi documentada**, ao contrário do que o próprio projeto exigia [@canada2018].

A auditoria concluiu que as fraquezas eram sérias o bastante para que o sistema não tivesse sido posto em uso, e que a liderança do projeto deu prioridade a prazo e orçamento [@canada2018].

Por que não esperar? O relatório traz uma pista humana. Uma representante da fornecedora contou que ouviu que não dava para adiar, porque as pessoas que faziam a folha à mão já tinham recebido aviso de dispensa [@canada2018]. O caminho de volta tinha sido fechado antes de se saber se o de ida funcionava. É a falha mais funda do caso: **uma definição de pronto só tem força se "não" for uma resposta que a organização consegue pagar**. Quando desligar o antigo, dispensar a equipe ou anunciar a data vem antes da conferência, a lista já foi decidida.

::: limite O que os dois casos não provam
São dois fracassos escolhidos porque foram auditados. Projetos que ignoraram a lista e deram certo não viram relatório. Os casos mostram **mecanismos** possíveis, e não a frequência deles. E nenhum era um time Scrum: a transposição para a sua lista é nossa.
:::

## O remédio que cumpria o critério e triplicava as mortes
Até aqui, a lista estava certa e foi contornada. Há uma falha mais difícil: a lista é cumprida e o resultado piora. A medicina tem o caso clássico.

Arritmia depois de um infarto é um fator conhecido de risco para morte súbita. Duas substâncias, a encainida e a flecainida, suprimiam arritmias muito bem. Parecia tão claro que salvariam vidas que, só nos Estados Unidos, entre 250 mil e 500 mil pessoas por ano as recebiam, e muitos médicos achavam antiético negá-las a um grupo de comparação. Um ensaio controlado foi conferir. As substâncias suprimiam as arritmias, como prometido, e **triplicaram** a taxa de mortes [@fleming2005, p. 70].

Supressão de arritmia era um **desfecho substituto**: algo que se mede cedo e barato, no lugar do que importa e demora. Thomas Fleming explica por que o substituto engana. Ele pode não estar no caminho que leva ao resultado. E o tratamento pode ter efeitos por fora, que o substituto não vê [@fleming2005, p. 70].

Quase toda linha de uma definição de pronto é um desfecho substituto. Cobertura de testes substitui "vai falhar pouco". Revisão aprovada substitui "alguém entendeu e concordou". Tempo de abertura em laboratório substitui "a pessoa não desiste". Duas perguntas do caso médico servem para cada uma. O que esta medida pode melhorar **sem** que o resultado melhore? E que dano ela não enxerga?

A cobertura tem resposta estudada. Laura Inozemtseva e Reid Holmes geraram 31 mil conjuntos de testes para cinco programas Java grandes. Descontado o tamanho do conjunto, a relação entre cobertura e capacidade de achar falhas foi de baixa a moderada. A recomendação das pessoas autoras é usar a cobertura para achar partes mal testadas, e **não** como meta de qualidade [@inozemtseva2014, p. 1]. Muitos times fazem o contrário: põem "cobertura de 80%" na lista e param de olhar para os 20%.

## Cobrar o que se mede tira esforço do que não se mede
Por que uma linha boa pode piorar o conjunto? Bengt Holmström e Paul Milgrom deram a resposta em 1991, com o exemplo de professores pagos pela nota dos alunos em provas. O temor dos críticos era que curiosidade e escrita, que a prova não mede, perdessem lugar para o treino [@holmstrom1991, p. 25]. O modelo deles mostra que o temor tem fundamento quando as tarefas disputam a mesma atenção, e que pagar um valor fixo, sem prêmio, pode ser a melhor escolha [@holmstrom1991, p. 26]. Uma versão pequena cabe aqui.

::: teorema Atenção única, prêmio parcial
Uma pessoa divide a atenção entre duas dimensões do trabalho, $t_1 \ge 0$, que a lista mede, e $t_2 \ge 0$, que ela não mede. O cansaço $C(t_1 + t_2)$ depende só do total. O reconhecimento é $\alpha t_1$, com $\alpha > 0$, e a pessoa não tem outro ganho com $t_2$. Então, em qualquer escolha ótima, $t_2 = 0$.
:::
::: demonstracao
Suponha uma escolha ótima com $t_2 > 0$. Passe toda essa atenção para a primeira dimensão: $t_1' = t_1 + t_2$ e $t_2' = 0$. O total é o mesmo, então o cansaço é o mesmo. O reconhecimento aumenta em $\alpha t_2 > 0$. A nova escolha é melhor, o que contradiz a hipótese.
:::

A hipótese forte é a última: "não tem outro ganho com $t_2$". Gente de verdade tem orgulho, amizade e senso de dever, e é isso que segura a qualidade não medida em quase todo time. O modelo mostra o que acontece quando a organização **age como se** só a lista importasse. A lista passa a ser cumprida com exatidão e o resto some, sem que ninguém tenha desobedecido.

Três defesas seguem daí. Não transforme a lista em prêmio, meta individual ou comparação entre times. Mantenha uma pergunta aberta na revisão: "o que a lista não pega e nos preocupa?". E, quando duas dimensões brigam pela mesma atenção, meça as duas ou nenhuma.

## Contar a verdade tem preço, e o clube dos mentirosos é racional
Volte à síndrome dos 90%. Ford e Sterman foram a campo e encontraram reuniões semanais, em uma grande empresa de defesa, conhecidas entre os participantes como o clube dos mentirosos. Cada líder escondia o próprio atraso e esperava que outro confessasse primeiro [@fordsterman1999, p. 19].

Eles insistem que não se trata de gente ruim. Quem revela um retrabalho paga na hora. Quem esconde ganha tempo, e pode resolver o problema durante o atraso dos outros. Para cada pessoa, esconder é razoável; para o projeto, é desastroso. Na simulação do projeto de chip, esconder tudo o que se descobria dava a **aparência** de avanço mais rápido em quase todo o prazo original, e no fim custava 11 semanas a mais do que não esconder nada [@fordsterman1999, p. 22].

A definição de pronto ataca o problema pelo lado da medida: com sim ou não, sobra menos espaço para "quase". Ela não ataca o preço de contar. Se o primeiro "não está pronto" do mês termina em bronca, a lista ensina a escrever sim. Um "não" que chega cedo precisa ser recebido como trabalho bem feito, e quem conduz a reunião é quem decide isso, na cara que faz. O assunto continua em [aula:segpsico].

## Quando quem entrega é um agente, a parte não escrita aparece
Programas que escrevem código deram a este assunto um laboratório novo. O METR, grupo que mede capacidades desses sistemas, entregou 18 tarefas reais de dois projetos de código aberto a um agente de 2025. Os testes escritos por quem mantinha os projetos aprovaram 38% das tentativas, com margem de 19 pontos para cada lado. Depois, pessoas revisaram à mão 15 das entregas. **Nenhuma** podia ser incorporada como estava. As falhas iam de testes insuficientes e documentação a formatação e qualidade do código [@metr2025].

Em 2026, o grupo repetiu a pergunta com mais cuidado. Quatro mantenedores ativos julgaram 296 entregas de agentes, sem saber quais eram humanas. Mais ou menos metade das que passavam nos testes automáticos não seria aceita. O detalhe que mais ensina é o controle: os mantenedores também receberam 47 contribuições humanas que **de fato** tinham sido aceitas no passado, e aprovaram só 68% delas [@metr2026].

As duas metades do resultado importam. A primeira diz que o teste automático é uma linha, e não a lista. A segunda diz que o julgamento humano, que parecia o padrão de referência, também varia: a mesma mudança pode passar em um dia e não em outro. É Brajnik de novo, agora com programadores.

A consequência é prática e vale com ou sem agentes. Um time experiente carrega metade da definição de pronto na cabeça: o jeito de nomear, onde pôr o teste, quando avisar o suporte. Quem é de casa cumpre sem que ninguém peça. Quem chega de fora, pessoa ou programa, cumpre só o que está escrito. Se as entregas de um agente voltam sempre pelo mesmo motivo, há uma linha faltando, e ela faltava também para a pessoa contratada no mês passado.

::: limite O que estes números medem
Os agentes não puderam responder à revisão e tentar de novo, como uma pessoa faria; o METR avisa que não está medindo um limite fundamental [@metr2026]. São poucos projetos, todos abertos, e os sistemas mudam depressa. Guarde a forma do resultado, e confira os números quando for usá-los.
:::

## Os defeitos mais comuns, por frequência e por estrago
| Problema relatado | Apareceu em | Estrago relevante em |
|---|---|---|
| Implementar a linha é difícil ou demorado | 77% | 33% |
| Pessoas entendem a lista de modos diferentes | 76% | 40% |
| Verificar a linha é difícil ou demorado | 75% | 27% |
| Linhas imprecisas | 70% | 47% |
| Linhas impossíveis de verificar | 65% | 30% |
| Lista longa demais | 61% | 43% |
| O time não liga para a lista | 59% | 43% |
| Lista não escrita | 47% | 48% |

Os números são percepções dos mesmos 137 respondentes, em porcentagem de projetos [@kopczynska2022, p. 23]. Duas leituras. Os problemas mais frequentes, os de custo, estão entre os que menos estragam: fazer bem dá trabalho mesmo. Os que mais estragam são de **redação** e de **registro**, e são os mais baratos de consertar. Escrever a lista e reescrever três linhas vagas cabe em uma tarde.

O estudo também achou que a queixa de custo anda **junto** com vários benefícios, enquanto o descaso com a lista anda no sentido oposto da qualidade [@kopczynska2022, p. 23]. São correlações fracas a moderadas, sem direção de causa. Ainda assim, desconfie de uma lista que ninguém acha trabalhosa.

## Quem perde quando a lista vira arma
**Quem está no fim da fila.** Se testar e documentar são de outra equipe, "pronto" passa a significar "saiu da minha mesa", e a sobra se acumula em quem tem menos voz para recusar.

**Quem acabou de chegar.** Uma lista de quarenta linhas, sem motivo ao lado, é uma prova que só veteranos sabem fazer. Escreva o porquê de cada linha: uma frase resolve e ensina.

**Quem é sempre a exceção.** Quando a mesma linha é dispensada sprint após sprint, veja quem ela protegia. Acessibilidade, tradução e suporte a aparelhos antigos são candidatas frequentes. Uma exceção repetida é uma decisão sobre pessoas, tomada em silêncio.

**Quem confere.** Reprovar o item da colega na sexta-feira tem custo pessoal. Deixe o que puder com a máquina, revezem a tarefa e façam a reprovação falar da linha, e não da pessoa.

## Uma exceção bem feita é um documento curto
Às vezes lançar sem cumprir é a decisão certa. Uma correção de segurança urgente pode sair sem o texto de ajuda. O que protege o time é a forma. A NASA trata a dispensa de um requisito de software como processo formal. O pedido diz qual requisito, por que, com que risco e com que mitigação; quem responde pelo projeto aceita o risco; e, quando há risco para a segurança de pessoas, **quem vai corrê-lo**, ou quem fala oficialmente em seu nome, precisa concordar [@nasa126].

A última exigência merece ser copiada em qualquer escala. Em software comum, quem aceita o risco costuma ser quem ganha com o prazo, e quem o corre nem fica sabendo. Daí o modelo de cinco campos, que cabe em um cartão:

1. **Linha não cumprida**, com a medida de hoje.
2. **Quem é afetado**, e como essa pessoa vai ser avisada.
3. **Quem aceita**, pelo nome, com autoridade para isso.
4. **Data** em que a linha volta a valer, e o que acontece se a data passar.
5. **Volta**: como desfazer, e em quanto tempo.

Se uma linha acumula três exceções seguidas, ela não está funcionando como regra. Mude a linha às claras, para o futuro, ou remova o que impede cumpri-la. O registro da dívida que fica está em [aula:dividaregistro].

## Quando não usar uma definição de pronto
**No experimento que será jogado fora.** Um protótipo para aprender se alguém quer a função precisa de uma pergunta e de uma data de descarte. A lista completa atrasa a resposta. O perigo é o protótipo virar produto: ponha a data no nome dele.

**Na emergência, durante a emergência.** Com o sistema parado, o critério é restaurar. A lista volta a valer para a correção definitiva.

**No lugar do julgamento.** Se a dúvida é se vale a pena construir, a lista não ajuda: um item inútil pode cumprir as quatro linhas. Essa conversa é de valor, e está em [aula:valor].

**Como cláusula única de contrato.** "O pagamento sai quando cumprir a definição de pronto" convida os dois lados a brigar pela lista em vez de melhorá-la. Se ela entra no contrato, combine também quem confere, em que prazo e como a lista muda. A redação jurídica é de quem é habilitado.

# agora
## Para segunda-feira: a lista em uma folha, com o motivo ao lado
A folha abaixo é a da cooperativa fictícia, preenchida. Copie a **forma**. As linhas precisam sair do seu produto.

| Linha | Como se confere | Por que existe | Desde |
|---|---|---|---|
| Nenhum teste falha | Programa, a cada mudança | Uma conta saiu com valor errado | março |
| Nenhuma falha grave de segurança aberta | Programa, todo dia; "grave" está definido na folha 2 | Guardamos dados de consumo das casas | março |
| A conta abre em até 2 segundos, celular de entrada, 24 meses de histórico | Programa, a cada entrega | O suporte recebia "travou" toda segunda | maio |
| Toda tela tem texto para leitor de tela, e uma pessoa ouviu o fluxo inteiro | Programa e pessoa | Três cooperados não conseguiam baixar a conta | junho |

Embaixo da tabela, três blocos curtos. **Ainda não conferimos**: teste de carga com 40 mil contas, por falta de ambiente; Davi negocia até agosto. **Exceções abertas**: nenhuma. **Como muda**: qualquer pessoa propõe, o time decide na retrospectiva, e a mudança vale para o próximo item.

A terceira coluna parece enfeite e é a que mais protege. Uma linha com motivo e data pode ser discutida com respeito. Uma linha sem origem só pode ser obedecida ou ignorada.

## Uma hora para criar a primeira lista
1. **Dez minutos, defeitos.** Cada pessoa escreve dois casos recentes em que algo "pronto" não estava. Inclua o suporte.
2. **Dez minutos, agrupar.** Que condição, se conferida, teria pegado cada caso?
3. **Quinze minutos, escolher quatro.** Prefira as que aparecem em mais casos e as que protegem quem não está na sala.
4. **Quinze minutos, escrever com as cinco peças.** Objeto, propriedade, limite, condição e conferência.
5. **Dez minutos, testar.** Duas pessoas conferem um item real, em silêncio. Onde discordarem, reescrevam.

Quatro linhas parecem pouco. O time que cumpre quatro em todos os itens está à frente do que tem vinte e quatro no mural. Acrescente uma linha quando um problema a pedir, e peça que cada linha nova venha com a proposta de como conferi-la.

## Exercícios
::: exercicio 1. Básico: estado, atividade ou esforço?
Classifique e, se não for estado, reescreva: (a) "gastamos 30 horas em testes"; (b) "os testes de cálculo passam na versão que vai para o ar"; (c) "o texto de ajuda foi escrito"; (d) "a revisão foi feita".
:::
::: solucao
(a) Esforço. Não diz nada sobre o produto. Reescrita: "todo cálculo de tarifa tem um exemplo conferido com a tabela oficial, e passa". (b) Estado, e bem escrito: diz o que passa e onde. (c) Atividade. Reescrita: "uma pessoa do suporte resolve a dúvida usando só o texto". (d) Atividade. Pode ficar como substituta, com limite e registro: "uma pessoa que não escreveu a mudança aprovou, e a aprovação está na mudança". Não há como observar diretamente "alguém entendeu".
:::
::: exercicio 2. Básico: a linha mais fraca
Três times cuidam do mesmo aplicativo. O time A cumpre as linhas 1, 2, 3 e 5. O B cumpre 1, 2, 4 e 5. O C cumpre 1, 3, 4 e 5. Que linhas o produto inteiro garante? O que você proporia?
:::
::: solucao
Só as linhas 1 e 5, que são a interseção. Cada time cumpre quatro de cinco e acha que está bem; juntos garantem duas. A proposta: os três escolhem juntos o mínimo comum, começando pelas linhas 2, 3 e 4, cada uma já cumprida por dois times que podem ajudar o terceiro. Trocar quem ensina quem costuma ser mais rápido do que emitir uma norma.
:::
::: exercicio 3. Intermediário: a nota de corte
Uma empresa usa 16 critérios de peso igual e libera com 95%. (a) Quantas falhas passam? (b) A empresa quer acrescentar critérios mantendo o corte. Com quantos critérios a primeira falha começa a passar? (c) Um critério passa a ter peso de 4%, e o corte continua 95%. O que muda?
:::
::: solucao
(a) $16 \cdot 0{,}05 = 0{,}8$, então nenhuma falha passa: a melhor nota com alguma falha é 93,75%. (b) Quando $n \cdot 0{,}05 \ge 1$, isto é, $n = 20$. Com 20 critérios, uma falha dá exatamente 95% e passa. (c) Agora $1 - w_{\min} = 96\%$, maior que o corte. Uma falha nesse critério dá 96% e passa. O critério leve virou opcional sem que ninguém o tenha dito. A saída é abandonar a nota para decidir, e usar a contagem de falhas só para acompanhar.
:::
::: exercicio 4. Intermediário: vale a linha?
Uma linha pede um ensaio de volta à versão anterior. Custa 1 hora por entrega. Em 5% das entregas a volta não funcionaria, e o ensaio pega 80% desses casos. Corrigir no ensaio leva 3 horas. Descobrir em uma emergência custa 40 horas. (a) A linha se paga? (b) A partir de que frequência? (c) A última falha foi há 50 entregas. Isso muda a conclusão?
:::
::: solucao
(a) $0{,}05 \cdot 0{,}8 \cdot (40 - 3) = 1{,}48$ hora de ganho esperado contra 1 hora de custo. Paga-se, por pouco. (b) $q > 1/(0{,}8 \cdot 37) \approx 3{,}4\%$. (c) Com 50 entregas em silêncio, o limite é $1 - 0{,}05^{1/50} \approx 5{,}8\%$, então 5% ainda é compatível com o que se viu. O silêncio não derruba a linha. O que pesa mais é que a conta por médias esconde o pior caso: quarenta horas fora do ar podem ser insuportáveis mesmo que raras. Se o ensaio puder ser automático, $c$ cai para minutos e a discussão termina.
:::
::: exercicio 5. Avançado: a palavra pronto, com falhas que andam juntas
No modelo da parte prática, com $n = 10$, $q = 0{,}1$ e $d = 0{,}7$, 72% dos itens declarados prontos estão em ordem. Agora suponha dois tipos de semana. Em metade delas, calmas, $q = 0{,}02$. Na outra metade, corridas, $q = 0{,}18$. A média de $q$ continua 0,1. Calcule de novo a parte em ordem e explique a diferença.
:::
::: solucao
Na semana calma, a chance de estar em ordem é $0{,}98^{10} \approx 0{,}817$ e a de ser declarado pronto é $0{,}986^{10} \approx 0{,}868$. Na corrida, $0{,}82^{10} \approx 0{,}137$ e $0{,}874^{10} \approx 0{,}260$. Somando as metades: em ordem, $0{,}477$; declarados prontos, $0{,}564$. A razão é cerca de 0,85, maior que 0,72.

As falhas se concentram em semanas ruins, e muitos itens dessas semanas são barrados. O que passa vem mais das semanas boas. A informação útil está dentro da média: entre os itens declarados prontos nas semanas corridas, só $0{,}137/0{,}260 \approx 53\%$ estão em ordem, contra 94% nas calmas. A palavra "pronto" vale pouco mais da metade justamente quando há pressa. Um time que saiba disso reforça a conferência na semana corrida, que é quando se costuma dispensá-la.
:::
::: exercicio 6. Avançado: leia a pesquisa como quem revisa um artigo
Uma palestra afirma: "a ciência provou que 93% dos projetos melhoram com uma definição de pronto". Aponte quatro problemas e escreva a frase que o estudo sustenta.
:::
::: solucao
(1) Os 93% são de pessoas que **consideraram** a prática valiosa, e não de projetos que melhoraram. (2) Não houve comparação com projetos sem a lista; o estudo não procurou causa. (3) Os respondentes vieram de grupos de ágil, e metade dos que começaram não terminou; quem ficou tende a gostar do tema. (4) A pergunta era sobre um projeto em que a lista **foi usada**, o que exclui quem a abandonou.

Frase sustentada: "em uma pesquisa de 2020 com 137 profissionais recrutados sobretudo em grupos de ágil, 93% consideraram a definição de pronto valiosa no projeto que descreveram; mais de 45% relataram cada um dos 19 problemas perguntados" [@kopczynska2022]. É menos empolgante e continua sendo um bom motivo para experimentar.
:::
::: exercicio 7. De qualificação: o hospital que quer lançar na segunda
**O caso, fictício.** O Hospital Vila Aurora vai trocar o sistema de prescrição de remédios. A definição de pronto para lançar tem doze linhas. Na sexta-feira, os fatos são estes:

- nove linhas estão cumpridas;
- a linha 4 pede que o alerta de alergia apareça em toda prescrição; ele falha quando a alergia foi digitada com abreviação, o que ocorre em cerca de 3% dos prontuários;
- a linha 7 pede treinamento de todas as pessoas da enfermagem; o turno da noite, 38 pessoas, não foi treinado;
- a linha 11 pede leitura por leitor de tela; não foi testada, e a chefia diz que "ninguém aqui usa";
- o contrato do sistema antigo termina na terça; a renovação custa R\$ 90 mil por três meses, e o fornecedor aceita assinar até segunda;
- a diretoria propõe reclassificar a linha 4 como "melhoria", já que a enfermagem confere a pulseira;
- uma farmacêutica escreveu que o contorno depende de quem está mais cansado;
- a empresa que faz o sistema informa "94% de prontidão".

Escreva um parecer de até uma página: o que está em jogo, o que fazer na sexta e o que mudar na lista. Trate a proposta da diretoria com justiça.
:::
::: solucao
**O que um bom parecer reconhece.** Os 94% não ajudam: são nota do caminho, e a pergunta é de porta. As três linhas não cumpridas são de naturezas diferentes e pedem respostas diferentes.

A **linha 4** é a mais grave. Três por cento parece pouco, mas o dano possível é uma reação alérgica, e a falha é silenciosa: ninguém vê o alerta que não apareceu. Reclassificá-la agora repete Queensland: régua mudada depois do resultado, por quem precisa dele. O argumento da diretoria tem uma parte boa, a de que existe outra barreira. A farmacêutica responde a ela: a barreira falha no mesmo momento em que o risco cresce.

A **linha 7** não é detalhe de calendário. Lançar com o turno da noite sem treino concentra o risco em quem tem menos apoio por perto.

A **linha 11** está mal defendida. "Ninguém aqui usa" pode ser verdade, ou pode ser que ninguém tenha perguntado, ou que a pessoa não tenha sido contratada. Além disso, pode haver obrigação legal a verificar com o jurídico. Ainda assim, ela não tem o mesmo peso clínico, e pode ser exceção com data.

**Resposta defensável A: adiar.** Renovar por três meses, corrigir a leitura de abreviações, treinar a noite e lançar por alas. O custo é R\$ 90 mil e o desgaste. A defesa: é o preço de poder dizer não, e a proposta vence na segunda, então a decisão é hoje.

**Resposta defensável B: lançar em parte.** Uma ala, só de dia, com a equipe treinada, e o sistema antigo mantido nas outras, o que **também** exige a renovação. Revisão manual de todos os prontuários dessa ala em busca de abreviações antes de começar. A defesa: aprende-se com risco menor.

**Resposta fraca.** Lançar tudo com "atenção redobrada". Atenção redobrada não tem dono, medida nem data.

**Na lista.** A linha 4 deve dizer com que dados o alerta é testado, incluindo abreviações. A 7 deve dizer "todos os turnos". Entra uma regra: ninguém muda uma linha durante o julgamento de um item. E entra uma pergunta para o próximo projeto: por que o contrato antigo terminava **antes** de sabermos se o novo servia?

**Critérios de correção, 10 pontos.** Separa nota de decisão (1). Distingue a natureza das três linhas (2). Trata a reclassificação com o argumento a favor e o contra (2). Percebe que a opção parcial também exige o contrato antigo (1). Diz quem aceita qual risco e quem o corre (2). Propõe mudança na lista para o futuro, e não para este item (1). Nomeia o que não sabe, como a frequência real da abreviação e quem usa tecnologia assistiva (1). Perde 2 pontos quem culpar uma pessoa. Decisão clínica real exige as responsáveis técnicas do hospital; o exercício treina o raciocínio.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Reescrever linhas vagas com as cinco peças aumenta a concordância entre quem confere?

**Método.** Reúna listas reais de seis a dez times, com autorização e sem dados de pessoas. Escolha vinte linhas de julgamento. Reescreva cada uma com as cinco peças. Prepare dez itens de um sistema de teste. Sorteie quarenta participantes em dois grupos: um confere com as linhas originais, o outro com as reescritas. Ninguém conversa.

**Medida.** Concordância por linha, com desconto do acaso, tempo gasto e acerto em relação a um gabarito feito antes por três especialistas.

**Análise.** Compare linha a linha, com um modelo que considere que a mesma pessoa responde muitas vezes e que algumas linhas são mais difíceis do que outras. Publique o plano antes de coletar.

**Ameaças.** A linha reescrita pode ser mais longa, e o ganho vir do tempo de leitura: meça o tempo. O gabarito pode carregar o viés de quem reescreveu: separe as pessoas. A linha reescrita pode concordar mais e proteger **menos**, porque ficou estreita: peça a uma terceira turma que liste riscos que cada versão deixa de fora. Esse último resultado, se aparecer, é o mais interessante. Verifique com a sua instituição se o estudo precisa passar pelo comitê de ética.

# lembrar
## O que está em disputa hoje
::: debate A lista deve ser rígida ou admitir graus?
**Pela rigidez.** Quem depende do time precisa de uma palavra com um só sentido. Permitir "quase" abre a negociação item a item, em que ganha quem tem pressa. Queensland e Phoenix mostram para onde a negociação vai sob pressão.

**Pelos graus.** Uma regra que só diz não esconde o progresso, como Anand mostrou com o índice das Nações Unidas [@anand2018]. Ela também incentiva listas curtas demais: com medo de ficar preso, o time não escreve o que o preocupa.

**Onde cada lado tem razão.** Os graus servem para quem faz; o sim ou não serve para quem recebe. O conflito some quando os dois números existem com nomes diferentes. Ele volta quando alguém pede "um indicador só".
:::
::: debate Um padrão para a empresa inteira?
**A favor.** Exigências legais e de segurança não podem depender da memória de cada time. Quem se move entre times aprende uma vez só. O guia dá ao padrão da organização a força de um piso [@guia2020].

**Contra.** Definir uma lista universal foi problema em 71% dos projetos pesquisados, com estrago relevante em 40% [@kopczynska2022, p. 23]. A regra feita longe é barata para quem a cria e cara para quem a cumpre. Como Kaplow notaria, uma regra geral inclui casos que não devia e deixa de fora outros que devia [@kaplow1992].

**Onde cada lado tem razão.** O padrão vence quando a exigência é igual para todos e vem com o meio de cumpri-la. A autonomia vence em todo o resto. A pergunta prática para cada linha corporativa: quem a propôs já a cumpriu em um item real?
:::

## Três problemas em aberto, e como investigá-los
::: aberto A definição de pronto melhora o produto, e de quanto?
Kopczyńska e colegas terminam pedindo estudos mais finos sobre quando os benefícios aparecem e como criar uma lista eficaz [@kopczynska2022, p. 24]. Não encontramos, nesta busca, um estudo que compare defeitos com e sem a prática. **Método possível:** entrada escalonada em vinte times de uma organização, com a ordem sorteada, e contagem de problemas relatados por quem usa, antes e depois. **Ameaça:** a lista muda também o que se *chama* de defeito, então a medida precisa vir de fora do time.
:::
::: aberto Quanto da lista cabe em um programa sem perder o que importa?
As ferramentas de acessibilidade viam metade dos critérios [@vigo2013]; os testes automáticos aprovam mudanças que mantenedores recusam [@metr2026]. Falta saber **quais tipos** de linha perdem mais ao virar programa. **Método possível:** pegar linhas de listas reais, implementar a versão automática e comparar com pareceres de várias pessoas, medindo também a discordância entre elas. **Ameaça:** tratar o parecer humano como verdade, quando ele aprova só 68% do que já tinha sido aceito.
:::
::: aberto O que faz uma exceção virar regra?
Sabemos contar casos, como os deste texto, e sabemos pouco sobre a frequência. **Pergunta:** depois da primeira dispensa de uma linha, a chance da segunda aumenta? **Dado:** registros de exceção de empresas que os guardam, com data, linha, quem aceitou e quando fechou. **Método:** análise do tempo até a próxima dispensa, por linha e por time. **Ameaça:** só há registro onde alguém registra, e os times mais relaxados ficam invisíveis.
:::

## O que faria esta aula mudar de conclusão
A aula defende poucas linhas, todas conferíveis, com veredito de tudo ou nada. Três resultados a fariam recuar.

Um estudo com comparação mostrando que listas longas, mesmo mal conferidas, reduzem problemas relatados por quem usa. Nesse caso, o valor estaria em **lembrar**, e a exigência de conferência perderia força.

Evidência de que o veredito rígido faz as pessoas esconderem mais do que um veredito com graus. A lógica de Ford e Sterman permite essa possibilidade: quanto mais caro o "não", maior o incentivo ao silêncio.

E uma demonstração de que reescrever linhas para aumentar a concordância as torna estreitas a ponto de deixar passar o que antes era pego por julgamento. O caso da encainida já avisa que medir bem a coisa errada é pior do que medir mal a coisa certa.

## Para guardar
- Pronto fala do estado do produto. Horas e atividades são outra coisa.
- "Todos" e "90%" são a mesma regra com nove critérios, e deixam de ser com dez.
- Régua muda para o próximo item. Para este, o nome é exceção, com quem aceita, quem corre o risco, data e volta.
- Toda linha é um substituto do que importa. Escreva o que ela não vê.
- A lista só vale se a organização consegue pagar por um "não".
