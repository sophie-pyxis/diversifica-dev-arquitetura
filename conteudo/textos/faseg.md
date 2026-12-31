# ideia
## Conforme com quê, segundo quem, até quando?
A primeira passada ligou quatro peças: um requisito, uma versão, uma evidência e um resultado. Falta uma quinta, que quase nunca aparece na folha: **quem julgou**. "O sistema é conforme" parece uma propriedade do sistema, como o peso ou a cor. É uma relação. A mesma tela pode ser conforme com o requisito de setembro e não com o de novembro, na leitura de uma pessoa e não na de outra, na versão 2.4 e não na 2.5.

::: definicao Conformidade, nesta aula
Uma afirmação de conformidade tem cinco lugares: o **objeto** (qual versão, de qual sistema), a **regra** (com data e texto), a **evidência** (o que foi observado), o **juízo** (quem concluiu e por qual critério) e a **validade** (o que faria a conclusão cair). Se um lugar está vazio, a frase ainda não pode ser conferida.
:::

```svg alt="Cinco linhas: objeto, regra e evidência preenchidos; juízo e validade vazios, com contorno tracejado" legenda="A frase “está conforme” esconde quais lugares têm conteúdo. Aqui faltam dois: quem concluiu e o que derrubaria a conclusão."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Uma afirmação com cinco lugares</text><rect x="24" y="48" width="352" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="40" y="70" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">objeto</text><text x="362" y="70" font-size="15" text-anchor="end" fill="#e6edf3">versão 2.4</text><rect x="24" y="90" width="352" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="40" y="112" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">regra</text><text x="362" y="112" font-size="15" text-anchor="end" fill="#e6edf3">de 3 de setembro</text><rect x="24" y="132" width="352" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="40" y="154" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">evidência</text><text x="362" y="154" font-size="15" text-anchor="end" fill="#e6edf3">60 aberturas, 0 antes</text><rect x="24" y="174" width="352" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="40" y="196" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">juízo</text><text x="362" y="196" font-size="15" text-anchor="end" fill="#fb8b8b">vazio</text><rect x="24" y="216" width="352" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="40" y="238" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">validade</text><text x="362" y="238" font-size="15" text-anchor="end" fill="#fb8b8b">vazio</text></svg>
```

A definição é da aula. Ela serve para uma tarefa prática. Quando alguém disser "estamos conformes", procure o lugar vazio. Em geral é o quarto ou o quinto.

O TOGAF reserva uma das fases do seu método para acompanhar a construção e comparar o que se faz com o que foi desenhado. O texto dessa fase pede cadastro no The Open Group. Tentamos abrir as páginas em 29 de dezembro de 2026, e elas levaram à tela de entrada. Por isso esta aula não resume o capítulo nem repete seus termos: usa a página pública, que mostra a estrutura do padrão [@c220], e pesquisas de quem o leu e o testou. O que se segue é a pergunta da fase, e não a redação dela.

## Quatro perguntas onde a folha costuma fazer uma
A folha da véspera pergunta "o requisito foi atendido?". Ralph Foorthuis passou anos estudando projetos que precisavam seguir uma arquitetura corporativa, primeiro no instituto de estatística dos Países Baixos. Em sua tese, na Universidade de Utrecht, ele separou essa pergunta em quatro [@foorthuis2012, p. 101-102].

| Verificação | Pergunta | O que ela pega e as outras deixam passar |
|---|---|---|
| Correção | A regra foi aplicada como foi pensada? | A equipe seguiu a letra e contrariou a intenção |
| Justificativa | Fazia sentido aplicá-la aqui? E deixar de aplicar? | Obediência cega, que gasta sem proteger |
| Consistência | As regras que andam juntas foram aplicadas juntas? | Metade de um par: o dado tem dono, mas ninguém o consulta |
| Completude | Todas as obrigatórias foram consideradas? | A equipe escolheu as cômodas e calou sobre o resto |

A segunda linha é a mais surpreendente. Nela, aplicar uma regra onde ela não cabe também é falha [@foorthuis2012, p. 112]. Quem só mede obediência nunca descobre esse caso, porque ele aparece verde.

Leve as quatro ao Banco Alameda. "Reenviar o pedido não cria conta em dobro" passou no teste. *Correção*: o teste reenviou com o mesmo número de pedido, e a intenção era proteger quem aperta o botão duas vezes, situação em que o aplicativo talvez gere outro número. *Justificativa*: a regra cabe, porque há dinheiro. *Consistência*: ela anda com outra, a de avisar a pessoa que o primeiro pedido valeu. *Completude*: a folha tem quatro linhas, e o contrato da arquitetura tinha quantas? Um único "passou" escondia quatro conversas.

## A evidência responde a uma afirmação, e alguém pode tentar derrubá-la
Engenheiras e engenheiros de sistemas perigosos, como aviões e usinas, chegaram a uma forma de organizar isso. Em vez de juntar documentos, escrevem um argumento: no alto, a **afirmação**; embaixo, as razões; na base, as **evidências** que sustentam cada razão. John Rushby, do SRI International, revisou essa prática em 2015. Sua recomendação mais útil para nós é procurar **derrotadores**: razões plausíveis para duvidar de cada passo, do mesmo jeito que se procuram perigos em um projeto [@rushby2015, p. 96].

A diferença entre pilha e argumento aparece com um exemplo.

- **Pilha:** relatório de teste, ata de reunião, captura de tela, planilha com 212 linhas verdes.
- **Argumento:** "Nenhum pedido reenviado cria segunda conta, *porque* o sistema central recusa número repetido, *e* o aplicativo mantém o número ao reenviar. A primeira parte foi testada com 200 reenvios. A segunda foi lida no código e ainda não foi testada com queda de rede."

A pilha impressiona. O argumento mostra o buraco. [aula:respostaseguranca] trata da qualidade de cada prova e de como a auditoria a classifica; aqui interessa a ligação entre a prova e o que se afirma.

Uma tradição vizinha separa ainda dois botões. O instituto de padrões dos Estados Unidos, o NIST, descreve três maneiras de avaliar um controle, que são examinar, entrevistar e testar. Cada uma tem **profundidade**, o rigor com que se olha, e **cobertura**, a quantidade de coisas olhadas [@nist80053a, p. 11-12]. Os dois se confundem na reunião. "Testamos bastante" pode ser um caso levado ao fundo ou duzentos casos rasos, e as duas coisas protegem de falhas diferentes.

## Três ofícios inventaram a mesma conferência
**O da fábrica.** Em 1929, Harold Dodge e Harry Romig, da Bell, publicaram um método para aceitar ou recusar lotes de peças olhando uma parte delas. O método dava a quem compra uma proteção definida e tratava a inspeção como um gasto a reduzir [@dodge1929]. É a origem da pergunta "quantas verificações bastam?".

**O da contabilidade.** A auditoria não olha tudo, precisa sustentar uma opinião assinada e responde por ela depois. Dali vem uma distinção que a tecnologia ainda mistura. **Suficiência** é quantidade; **adequação** é qualidade, ou seja, relevância e confiabilidade. E a norma americana avisa: juntar mais evidência do mesmo tipo não compensa a baixa qualidade dela [@pcaob1105, § .05-.06]. Vinte capturas de tela da própria equipe continuam sendo a palavra da equipe, vinte vezes.

**O da obra.** Quem recebe um prédio não pergunta a quem construiu se ficou bom. A lei brasileira de licitações escreve isso em duas etapas, e a parte "Linha a linha" lê o artigo.

Os três concordam em um ponto: confere quem não fez. Foorthuis repete a regra para a arquitetura, com uma consequência incômoda. Se a arquiteta participou do projeto, ela não deve ser a avaliadora dele [@foorthuis2012, p. 97]. Só que a mesma pesquisa mostra que a ajuda da arquitetura dentro do projeto faz diferença. As duas funções são boas e não cabem na mesma pessoa, no mesmo projeto.

## Conferir é uma de quatro maneiras de fazer uma regra valer
Thomas Hobbes já via o problema no século XVII: um acordo pode ser bom para o grupo, e até para quem o assina, e ainda assim não ser do interesse de cada um cumpri-lo depois [@foorthuis2012, p. 154]. Uma empresa vive isso toda semana. Reutilizar o cadastro comum é bom para o banco. Para a equipe com prazo na sexta, copiar a tabela é melhor.

Foorthuis revisou 134 publicações de áreas diferentes, do direito à sociologia, e achou 45 táticas para obter conformidade dentro de uma organização. Ele as distribuiu em quatro famílias [@foorthuis2012, p. 153, 167-168].

| Família | Aposta sobre as pessoas | Exemplo no Alameda |
|---|---|---|
| Incentivo | Cumprem quando ganham com isso | O banco paga a hospedagem de quem usa o serviço comum |
| Sanção | Cumprem para evitar perda | A versão não sobe sem a prova |
| Avaliação | Cumprem quando alguém olha e conta o que viu | A folha da véspera |
| Cooperação | Cumprem quando entendem, conseguem e concordam | Iara passa duas tardes com a equipe antes do desenho |

As duas primeiras tratam a pessoa como quem calcula. A última a trata como quem quer fazer certo e precisa de ajuda. A avaliação fica no meio, e pode servir às duas: a mesma folha é ameaça em uma mão e espelho na outra.

A psicologia da segurança da informação testou parte dessa disputa. Uma reunião de 25 estudos sobre políticas de segurança encontrou ligação relativamente fraca entre cumprimento e recompensa ou punição, e destacou atitudes, normas e crenças das pessoas [@cram2017]. São respostas a questionários, sobre um assunto vizinho. A pista é boa mesmo assim: quem só tem a sanção na caixa de ferramentas trabalha com a peça que menos aparece nos dados.

## O que fica com as aulas vizinhas
Como transformar regra em verificação automática está em [aula:fitness], e a escolha entre os tipos de verificação, em [aula:tiposfitness]. Quem pode aceitar um risco, até que valor, é assunto de [aula:alcada]. A exceção vista como parte do apetite a risco, com o caso da aviação contado em detalhe, está em [aula:apetite]. O critério para aumentar a exposição durante uma migração é de [aula:gateonda]. Quem governa e quem gere está em [aula:cobit]. Esta aula cuida do intervalo entre "está pronto" e "alguém de fora concorda", e a seguinte, [aula:faseh], do que fazer quando o combinado envelhece.

# imagine
## O extintor é avaliado por uma pessoa treinada, com uma régua que não muda
**Onde a etiqueta acerta.** Ela pertence a um objeto, tem data e é posta por quem não vende o prédio. A do corredor de baixo não vale para o de cima, como a prova da versão 2.3 não vale para a 2.4.

**Onde engana.** O ponteiro do extintor tem uma faixa verde pintada na fábrica. Duas pessoas olham e concordam. As regras de arquitetura raramente têm faixa pintada. "O dado deve ser reutilizado ao máximo" depende de quem lê, e a próxima parte mostra um teste em que duas pessoas preparadas concordaram menos do que o sorteio previa.

**O que esconde.** O extintor não muda entre uma inspeção e outra. Um sistema que recebe versão toda semana é outro objeto toda semana. E a etiqueta prova que alguém olhou o cilindro, nunca que o prédio está protegido. Um corredor inteiro etiquetado pode ter a saída de emergência trancada. Etiqueta em dia e segurança são duas afirmações, e a segunda é bem maior.

# preveja
## Duas pessoas competentes discordaram mais do que o acaso
Quase todo mundo prevê que, com a mesma regra e o mesmo documento, duas especialistas chegam ao mesmo veredito. Foorthuis testou. Ele e outro pesquisador, os dois da casa, avaliaram separadamente um projeto real do instituto de estatística contra os princípios da arquitetura. Antes, conversaram sobre cada princípio, justamente para alinhar a leitura.

De 21 notas, **três** coincidiram. Pelo cálculo da própria tese, o acaso daria pouco mais de cinco. Em seis casos, um escreveu "passou" onde o outro escreveu "falhou" [@foorthuis2012, p. 105].

Eles então reescreveram as regras de um jeito que se pudesse conferir e avaliaram um segundo projeto. As notas iguais subiram para 14 de 21, sem nenhum choque extremo. O coeficiente que desconta a concordância por sorte, o *kappa* de Cohen, foi de −0,086 para 0,520. A tese chama esse resultado de concordância moderada [@foorthuis2012, p. 105-106].

::: exemplo O que o kappa desconta
Se duas pessoas distribuem notas ao acaso, algumas coincidem mesmo assim. O kappa mede quanto a concordância $p_o$ passa da esperada por sorte $p_e$:

$$ \kappa = \frac{p_o - p_e}{1 - p_e} $$

No segundo teste, $p_o = 14/21 \approx 0{,}667$ e $\kappa = 0{,}520$. Resolvendo para a sorte, $p_e = (0{,}667 - 0{,}520)/(1 - 0{,}520) \approx 0{,}31$. Ou seja, umas 6 ou 7 das 21 notas coincidiriam por acaso, e a melhora verdadeira está no que passa disso. A conta inversa é da aula.
:::

O estudo tem limites: dois avaliadores, dois projetos, uma organização, e os avaliadores eram os autores do método. O segundo projeto era outro, e parte da melhora pode ser dele. Mesmo assim, ele muda a pergunta da reunião. Antes de discutir se a equipe cumpriu, vale saber se **a regra permite dizer que alguém cumpriu**.

## Procuramos o que confirma, e a folha ajuda
Peça a alguém para verificar se a suspensão de novas entradas funciona. A pessoa aperta o botão, vê as entradas pararem e escreve "passou". Ela testou o caso em que espera sucesso. Joshua Klayman e Young-Won Ha chamaram isso de **estratégia do teste positivo**: examinamos de preferência os casos em que a hipótese prevê que algo aconteça. Os autores não a tratam como defeito. Em condições realistas, ela pode ser uma boa heurística. Em outras, leva a erros sistemáticos [@klayman1987].

Conferência de conformidade está entre as "outras". Quem construiu imagina os caminhos que construiu. O que derruba o sistema costuma estar fora deles: apertar o botão com 300 pedidos no meio, apertar duas vezes, apertar e a tela não responder. Por isso o pedido "mostre que funciona" rende menos que o pedido "**tente fazer falhar, e me conte o que tentou**". O segundo deixa registro mesmo quando nada quebra.

## "Nunca deu problema" não é evidência sobre o que ninguém olhou
O terceiro erro de previsão é usar o passado como prova. "Está no ar há seis anos e nunca caiu." Pode ser um bom sinal sobre o que aconteceu nesses seis anos. Não diz nada sobre uma combinação que ainda não ocorreu, e diz pouco sobre falhas raras e graves.

A parte "Quebre de propósito" conta um caso em que essa crença, repetida por técnicos, gestores e consultores independentes, transformou uma análise de segurança em preenchimento de formulário. A aeronave voava havia trinta anos.

# rodar
## "Quantas verificações bastam?" são três perguntas
A resposta honesta depende do que se quer saber.

1. **Há algum desvio entre estes itens?** O conjunto é fechado e contável: 120 integrações, 40 telas, 15 relatórios.
2. **A taxa de desvio está abaixo do que aceitamos?** O conjunto é grande ou não para de crescer, e algum defeito será tolerado.
3. **Vale a pena olhar mais uma vez?** O dinheiro e o tempo da verificação competem com o que ela pode evitar.

Todas as contas abaixo usam números inventados para a aula.

## Primeira conta: achar pelo menos um desvio em 120
O Alameda tem 120 integrações que deveriam pedir a conta só ao sistema central. Rita suspeita que algumas consultam uma cópia. Olhar cada uma leva uma manhã. Se 6 das 120 estiverem erradas, quantas ela precisa sortear para ter 95% de chance de topar com ao menos uma?

A chance de $n$ sorteadas escaparem das seis é a fração de grupos de $n$ que cabem inteiros nas 114 corretas:

$$ \Pr[\text{nenhuma achada}] = \binom{114}{n} \Big/ \binom{120}{n} $$

```svg alt="Barras que descem: 59% com 10 sorteadas, 33% com 20, 17% com 30, 5% com 47 e 1% com 60" legenda="Com 20 das 120, Rita ainda deixaria escapar as seis erradas em um caso a cada três. A barra só passa abaixo de 5% com 47."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Chance de não achar nenhuma das 6</text><path d="M30 207.0H390" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><text x="390" y="64" font-size="15" text-anchor="end" fill="#34d399">tracejado: 5%</text><rect x="44" y="67.6" width="46" height="152.4" rx="4" fill="#fb8b8b"/><text x="67" y="61.6" font-size="15" text-anchor="middle" fill="#e6edf3">59%</text><text x="67" y="241" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><rect x="112" y="135.2" width="46" height="84.8" rx="4" fill="#fb8b8b"/><text x="135" y="129.2" font-size="15" text-anchor="middle" fill="#e6edf3">33%</text><text x="135" y="241" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><rect x="180" y="175.8" width="46" height="44.2" rx="4" fill="#fb8b8b"/><text x="203" y="169.8" font-size="15" text-anchor="middle" fill="#e6edf3">17%</text><text x="203" y="241" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><rect x="248" y="207.8" width="46" height="12.2" rx="4" fill="#34d399"/><text x="271" y="200" font-size="15" text-anchor="middle" fill="#e6edf3">5%</text><text x="271" y="241" font-size="15" text-anchor="middle" fill="#a9b7c6">47</text><rect x="316" y="216.4" width="46" height="3.6" rx="4" fill="#34d399"/><text x="339" y="200" font-size="15" text-anchor="middle" fill="#e6edf3">1%</text><text x="339" y="241" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">integrações sorteadas, de 120</text></svg>
```

São **47** integrações, 39% do total. Muita gente chutaria 6 ou 12. E a conta piora depressa quando o desvio é raro: se houver **uma** integração errada em vez de seis, são precisas 114 das 120. Para achar o caso único, amostra não serve. Olha-se tudo, ou se muda o desenho para que a integração errada não consiga funcionar.

Daí sai uma regra de decisão, que é da aula. Antes de sortear, pergunte **qual quantidade de desvios já seria inaceitável**. Se a resposta for "um", não sorteie.

## Segunda conta: aceitar sem castigar quem fez certo
A pergunta 2 tem dois erros possíveis, e a primeira conta só cuidava de um. Quem recebe tem medo de aceitar um lote ruim. Quem entrega tem medo de ser recusado por azar com um trabalho bom. O manual de estatística do NIST dá nome aos dois: risco do consumidor e risco do produtor [@nistlasp].

Um **plano de amostragem** é um par: quantos itens olhar, $n$, e quantos defeitos tolerar, $c$. Suponha que 1% de pedidos sem a regra gravada seja aceitável, e 10%, inaceitável.

| Plano | Recusa um trabalho bom (1%) | Aceita um trabalho ruim (10%) |
|---|---|---|
| 22 pedidos, nenhum defeito | 20% | 10% |
| 38 pedidos, até 1 defeito | 6% | 10% |
| 52 pedidos, até 2 defeitos | 2% | 10% |

Os três protegem o banco quase do mesmo jeito. A diferença está em quem paga o azar. Com "22 e nenhum defeito", uma em cada cinco equipes que trabalharam bem volta para casa reprovada. Tolerância zero parece rigor e, com amostra pequena, é sorteio.

Isso tem consequência no comportamento. Uma equipe boa que foi reprovada sem motivo aprende que a conferência é loteria, e passa a tratá-la como loteria. Subir de 22 para 52 custa 30 verificações e compra a confiança de quem é verificado.

## Terceira conta: parar quando a próxima não muda nada
Agora o tempo. Antes de olhar, Rita acha que há 20% de chance de existir um defeito grave na suspensão. Se existir e for ao ar, o prejuízo esperado é de 500 mil reais. Cada rodada de teste custa 4 mil e acha o defeito, quando ele existe, em 60% das vezes. Quantas rodadas fazer?

Cada rodada limpa baixa a suspeita. Depois de $k$ rodadas sem achado, pela regra de Bayes,

$$ p_k = \frac{p\,(1-s)^k}{p\,(1-s)^k + 1 - p} $$

com $p = 0{,}2$ e $s = 0{,}6$. O que a próxima rodada vale é a chance de o defeito ainda estar lá, vezes a chance de achá-lo, vezes o prejuízo evitado.

| Rodadas limpas até agora | Suspeita | Valor da próxima | Custo | Fazer? |
|---|---|---|---|---|
| 0 | 20,0% | 60,0 mil | 4 mil | Sim |
| 1 | 9,1% | 27,3 mil | 4 mil | Sim |
| 2 | 3,8% | 11,5 mil | 4 mil | Sim |
| 3 | 1,6% | 4,7 mil | 4 mil | Sim |
| 4 | 0,6% | 1,9 mil | 4 mil | Não |

Quatro rodadas. O ponto de parada tem fórmula curta: vale a pena enquanto a suspeita for maior que o custo dividido por (chance de achar × prejuízo). Aqui, $4/(0{,}6 \times 500) \approx 1{,}3\%$.

Troque o prejuízo. Se o requisito fosse a cor de um aviso, com 20 mil em jogo, a primeira rodada valeria 2,4 mil e custaria 4 mil. O número certo de verificações seria **zero**. A mesma conta que pede quatro rodadas para o botão de suspender manda não testar o aviso. Conferir tudo com o mesmo rigor não é prudência. É tirar tempo do botão para gastar no aviso.

::: limite O que esta conta supõe
Ela supõe que se saiba a suspeita inicial, a chance de achar e o prejuízo, e que o conserto custe pouco perto do prejuízo. Ninguém sabe esses números com uma casa decimal. Use-os para comparar requisitos entre si, e refaça com a suspeita pela metade e pelo dobro. Com prejuízo que cai sobre pessoas, e não sobre o caixa, a soma em reais deixa de fora o que mais importa.
:::

## A segunda prova vale menos do que parece
A tabela acima escondia uma suposição: cada rodada nova enxerga com olhos novos. Se as rodadas usam os mesmos dados, a mesma pessoa e o mesmo roteiro, o que a primeira não viu a segunda também não verá.

Suponha que uma parte $\beta$ dos pontos cegos seja comum às duas. A chance de ambas deixarem o defeito passar deixa de ser $0{,}4 \times 0{,}4$ e vira $\beta \cdot 0{,}4 + ((1-\beta)\cdot 0{,}4)^2$.

| Parte comum $\beta$ | As duas deixam passar | Suspeita depois de duas limpas |
|---|---|---|
| 0 (independentes) | 16% | 3,8% |
| 0,5 | 24% | 5,7% |
| 1 (a mesma, repetida) | 40% | 9,1% |

Com $\beta = 1$, a segunda rodada custou 4 mil e não mudou nada. É a versão em número do aviso da auditoria sobre juntar evidência do mesmo tipo. Quando houver verba para uma verificação a mais, prefira **outra pessoa, outros dados ou outro método** à repetição.

## Quarta conta: olhar por sorteio também muda quem não foi olhado
Até aqui a verificação procurava defeitos. Ela tem um segundo efeito, sobre a decisão de fazer ou pular a prova. Dá para calculá-lo com um jogo pequeno.

Pular o teste de reenvio poupa 8 horas da equipe. Rita não consegue refazer todos os testes, então sorteia uma parte das entregas e refaz a prova na frente da equipe. Quem declarou "testado" sem ter testado perde 40 horas, entre parar, explicar e refazer. Para quem só faz conta de horas, pular compensa enquanto

$$ 8 > r \times 40 $$

em que $r$ é a chance de ser sorteada. O empate está em $r = 20\%$.

| Entregas sorteadas | Perda esperada de quem pula | Pular compensa, só pelas horas? |
|---|---|---|
| 5% | 2 h | Sim |
| 10% | 4 h | Sim |
| 20% | 8 h | Tanto faz |
| 30% | 12 h | Não |

Três leituras saem daí. **Sortear uma em cada quatro muda o comportamento em todas**, o que a revisão completa faria por quatro vezes o preço. **O sorteio precisa ser sorteio**: se a equipe sabe que nunca é a vez dela, $r$ é zero para ela, qualquer que seja a média. E há um segundo botão além de $r$. Se provar levar 2 horas em vez de 8, o empate cai para 5%. Baratear a prova rende mais do que vigiar.

O modelo é pobre de propósito. Ele supõe gente que só calcula, e a maioria das pessoas não pula um teste por conta de horas. Pula porque ninguém reservou as horas. Use-o para desenhar a regra, nunca para julgar a equipe.

## A prova envelhece por versão, e não por mês
Uma verificação da versão 2.4 fala da 2.4. Depois dela virão outras. Se cada versão tem 10% de chance de mexer em algo que afeta o requisito, a chance de a prova ainda descrever o sistema depois de $k$ versões é $0{,}9^k$.

```svg alt="Curva que cai de 100% para 66% depois de 4 versões, 48% depois de 7, 25% depois de 13 e 10% depois de 22" legenda="Com 10% de chance, por versão, de mexer no requisito. As mesmas 22 versões são cinco anos para uma equipe e um mês para outra."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">A prova ainda descreve o sistema?</text><path d="M44 214H384M44 214V50" stroke="#a9b7c6" stroke-width="1.5" fill="none"/><polyline points="44.0,54.0 58.6,70.0 73.2,84.4 87.8,97.4 102.4,109.0 117.0,119.5 131.6,129.0 146.2,137.5 160.8,145.1 175.4,152.0 190.0,158.2 204.6,163.8 219.2,168.8 233.8,173.3 248.4,177.4 263.0,181.1 277.6,184.4 292.2,187.3 306.8,190.0 321.4,192.4 336.0,194.5 350.6,196.5 365.2,198.2" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="102.4" cy="109.0" r="5.5" fill="#facc15"/><text x="106.4" y="98.0" font-size="15" text-anchor="start" fill="#facc15">66%</text><text x="102.4" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><circle cx="146.2" cy="137.5" r="5.5" fill="#facc15"/><text x="150.2" y="126.5" font-size="15" text-anchor="start" fill="#facc15">48%</text><text x="146.2" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><circle cx="233.8" cy="173.3" r="5.5" fill="#facc15"/><text x="237.8" y="162.3" font-size="15" text-anchor="start" fill="#facc15">25%</text><text x="233.8" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">13</text><circle cx="365.2" cy="198.2" r="5.5" fill="#facc15"/><text x="363.2" y="187.2" font-size="15" text-anchor="middle" fill="#facc15">10%</text><text x="365.2" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">22</text><text x="64" y="62" font-size="15" text-anchor="start" fill="#a9b7c6">100%</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">versões desde o teste</text></svg>
```

Depois de sete versões, é cara ou coroa. Para quem publica uma vez por trimestre, sete versões são quase dois anos. Para quem publica todo dia útil, é uma semana e meia, e ao fim de um mês resta 10%. A mesma frase, "prova válida por seis meses", pode ser prudente em uma equipe e vazia em outra.

O conserto vem do próprio modelo. O 10% é uma média. Algumas mudanças tocam o requisito e outras não, e quem fez a mudança costuma saber. Trocar a pergunta "a prova venceu?" por "**esta versão tocou no que a prova cobre?**" elimina a maior parte das repetições. Exige um mapa entre requisito e partes do sistema. O Alameda pode começar com quatro linhas.

# linhas
## Um princípio vira conferível quando alguém escreve o "não"
O segundo teste de Foorthuis melhorou porque a dupla reescreveu as regras. Vale abrir o que muda nessa reescrita, com um princípio do Alameda: "O sistema central é a fonte da verdade sobre a conta."

| Pergunta | Resposta escrita |
|---|---|
| O que conta como cumprir? | Toda tela ou serviço que mostra a situação da conta a obtém do sistema central no momento da consulta |
| O que conta como **não** cumprir? | Mostrar situação lida de cópia, de planilha ou de memória guardada há mais de 60 segundos |
| O que fica em dúvida? | Relatório do dia anterior: permitido, se trouxer a data no título |
| Onde olhar? | Lista das 120 integrações, coluna "de onde lê" |
| Por que existe? | Em março, duas telas deram respostas diferentes à mesma cliente |
| Quando não se aplica? | Material de treinamento com contas fictícias |

A segunda linha faz a maior parte do trabalho. Uma regra sem o "não" aceita qualquer coisa que alguém consiga defender. A quinta evita a obediência cega: quem sabe por que a regra existe percebe quando ela não cabe. A forma se parece com o que [aula:principios] ensina a escrever, agora do lado de quem confere.

Há um custo, e o autor o aponta. Regras demais não serão lidas nem lembradas, e uma definição operacional cobre as situações conhecidas e ajuda pouco nas novas [@foorthuis2012, p. 108]. Ele também duvidava, em 2012, que ferramentas conseguissem conferir sozinhas os princípios mais abstratos, porque as verificações que se deixam automatizar tendem a ser as menos importantes [@foorthuis2012, p. 109]. A proposta desta aula é um meio-termo: escreva o "não" para os cinco princípios que mais doem, e deixe os outros como orientação declarada, sem fingir que são conferidos.

## A folha do Alameda, com os cinco lugares preenchidos
Esta é a folha da véspera, reescrita. Os dados são inventados.

| Requisito | Afirmação | Evidência na 2.4 | Quem julgou | O que derruba | Estado |
|---|---|---|---|---|---|
| Só o central confirma | Nenhuma tela confirma antes da resposta do central | 60 aberturas com o central desligado; zero confirmações | Rita, sobre teste rodado por Davi | Nova tela ou nova cópia dos dados | Conforme |
| Reenvio não duplica | Dois envios do mesmo pedido geram uma conta | A da 2.3; na 2.4, mudou a numeração dos pedidos | Ninguém ainda | Mudança na numeração | Prova de outra versão |
| Regra gravada | Toda recusa guarda a regra e a data dela | 40 recusas; 11 sem regra | Rita | Mudança no motor de decisão | Não conforme |
| Suspender entradas | Um botão para novas entradas em até 1 minuto, sem perder as que estão no meio | Nenhuma | Ninguém | Mudança na fila de entrada | Sem evidência |

Repare em três escolhas. A coluna da afirmação trocou o nome do requisito por uma frase que pode ser falsa. A coluna "o que derruba" substitui a data de validade por um acontecimento. E a coluna "quem julgou" separa Rita, que conclui, de Davi, que rodou.

Os dois últimos estados continuam separados de propósito. O guia do NIST junta as duas situações em um rótulo só, "diferente de satisfeito", que vale tanto para a anomalia encontrada quanto para a falta de informação suficiente [@nist80053a, p. 31]. Para um relatório com centenas de controles, é uma simplificação razoável. Para decidir o que fazer hoje à tarde, ela esconde a diferença entre testar e consertar. Se a sua ferramenta só tem dois estados, escreva a distinção no comentário.

## Uma afirmação, suas razões e o que tentaria derrubá-la
A quarta linha da folha está vazia. Eis como Sônia, da auditoria, a prepara antes de qualquer teste. A afirmação é "Davi consegue parar novas entradas em até um minuto, sem perder as que estão no meio".

| Razão que sustentaria a afirmação | O que a derrubaria | Prova que responde |
|---|---|---|
| Existe um botão, e ele funciona | O botão depende do mesmo sistema que estará com problema | Apertar com o sistema de contas desligado |
| A parada leva até um minuto | Leva um minuto com 5 pedidos, e nove com 300 | Medir com o volume de uma sexta-feira |
| Pedidos no meio não se perdem | O pedido fica sem dono: nem recusado, nem concluído | Contar entradas, conclusões e recusas; a soma tem de fechar |
| Davi pode apertar | Só duas pessoas têm acesso, e nenhuma está de plantão | Pedir a quem está de plantão que faça, sem ajuda |
| Dá para voltar | Ao religar, os pedidos parados entram todos juntos | Religar com 300 na espera |

A tabela levou vinte minutos e não exigiu ferramenta. Ela muda a conversa de "alguém testou o botão?" para cinco perguntas, das quais só a primeira é sobre o botão. A quarta costuma ser a que falha, e nenhum teste automático a faria.

Repare também no que ela **não** pede. Não há captura de tela, manual nem política de acesso. Cada prova existe porque alguém consegue dizer o que ela derrubaria.

## Quando duas provas se contradizem, a folha para
Evidência não é só o que confirma. A norma americana de auditoria inclui na definição a informação que **contradiz** o que a administração afirma [@pcaob1105, § .02]. E quando duas fontes discordam, ou quando há dúvida sobre a confiança em uma delas, quem audita precisa fazer o trabalho necessário para resolver e avaliar o efeito sobre o resto [@pcaob1105, § .29].

Na prática das empresas, a contradição costuma ser resolvida em silêncio: guarda-se a prova boa e esquece-se a outra. Um caso do Alameda, inventado. O teste de reenvio passou, 200 em 200. No mesmo dia, o atendimento registrou uma cliente com duas contas. Há três saídas honestas.

1. A reclamação é de antes da 2.4. A contradição some, e a data prova isso.
2. A reclamação é da 2.4, por um caminho que o teste não percorre, como abrir pelo aplicativo e pela agência ao mesmo tempo. O teste estava certo sobre menos do que se pensava. A afirmação precisa encolher.
3. Ninguém sabe. A linha volta para "sem evidência", ainda que os 200 testes continuem lá.

A terceira é a que mais custa aceitar. Um caso real que contradiz a afirmação derruba 200 ensaios que a confirmam, porque a frase dizia "nenhum". Por isso a folha ganha uma pergunta que quase nenhum modelo tem: **que notícia contrária chegou nesta semana, e de quem?** A resposta costuma estar no atendimento, em operações ou na loja, com pessoas que ninguém convida para a reunião de conformidade.

## Quando não seguir a regra é a decisão correta
A segunda verificação de Foorthuis aceita que uma regra não seja aplicada, desde que a ausência se justifique naquele lugar [@foorthuis2012, p. 101-102]. Isso incomoda quem gosta de placar. Se a equipe pode ter razão ao não cumprir, como distinguir razão de desculpa?

Três testes ajudam. São da aula.

**O teste do motivo.** Leia a coluna "por que existe". Se o motivo não está presente no caso, a regra não tem o que proteger ali. "Toda consulta passa pelo sistema central" existe porque duas telas se contradisseram diante de uma cliente. Um relatório interno, datado, lido uma vez por mês, não reproduz essa situação.

**O teste do vizinho.** Se outra equipe estivesse no mesmo lugar, você aceitaria? Quando a resposta depende de qual equipe pede, o que está sendo avaliado é a simpatia.

**O teste do registro.** A equipe aceita escrever a justificativa com o nome embaixo, para ser lida daqui a um ano? Desculpa costuma preferir a conversa de corredor.

Passando nos três, o estado correto é "não se aplica", com o motivo ao lado, e **não** exceção. A diferença muda a conta das exceções abertas. Uma casa que registra como exceção tudo o que não se aplica produz uma lista enorme, na qual as que importam somem. E uma casa que registra como "não se aplica" o que era exceção perde o prazo e o dono. Se a lista de "não se aplica" crescer para a mesma regra, volte à última linha do quadro de destinos: talvez a regra tenha sido escrita larga demais.

## Conferir no fim é conferir quando já não dá para mudar
O processo de Foorthuis prevê três momentos: depois do desenho do negócio, depois dos requisitos e do desenho do sistema, e na entrega [@foorthuis2012, p. 98-99]. A razão é econômica. Decisões de arquitetura ficam caras de desfazer depois de construídas.

| Momento | O que já existe para olhar | Pergunta certa | O que ainda se pode fazer |
|---|---|---|---|
| Desenho do negócio | Regras, papéis, promessa | Alguma regra combinada foi esquecida? | Quase tudo, com uma conversa |
| Desenho do sistema | Quem fala com quem, de onde vem o dado | O desenho permite cumprir? | Mudar a peça antes de escrevê-la |
| Entrega | O sistema funcionando | Ele cumpre? | Corrigir o pequeno; o grande vira exceção |

Um requisito que só aparece na terceira linha chegou tarde, mesmo que seja bom. No Alameda, "a regra usada fica gravada" estava no contrato e ninguém a procurou no desenho. Em setembro, teria custado uma coluna. Na véspera, custou uma exceção, um dono e trinta anotações por dia.

## Exceção: o que ela é, antes do que ela precisa ter
Uma exceção é uma decisão de continuar **sabendo** que a regra não está cumprida. Isso a separa de duas vizinhas. O **desvio** é o não cumprimento que ninguém decidiu. A **mudança de regra** é a conclusão de que a regra estava errada. As três têm a mesma aparência no sistema e pedem ações opostas.

| Situação | Quem decidiu? | A regra continua boa? | O que fazer |
|---|---|---|---|
| Desvio | Ninguém | Ainda não se sabe | Descobrir, e escolher uma das duas de baixo ou corrigir |
| Exceção | Quem responde pelo risco | Sim | Prazo, dono, compensação e condição de fim |
| Mudança de regra | Quem mantém a arquitetura | Não | Reescrever para todos e avisar |

A terceira linha é a que as empresas esquecem. O processo de Foorthuis termina com dois relatórios: um para o projeto, com as falhas dele, e outro para quem cuida da arquitetura, com as fraquezas **dela** [@foorthuis2012, p. 97-100]. Se cinco equipes pedem a mesma exceção, a notícia é sobre a regra.

A Intel descreveu em 2021 como trata dispensas dos seus padrões internos de interface. A equipe pede por formulário, com as razões e uma data de expiração; quem lidera o comitê técnico aprova ou recusa e fixa a data [@xu2021, p. 13]. É um relato de quem dirige o programa, sem medida de resultado. Vale pelo desenho: **a data vem no pedido**, e não depois.

### O papel, preenchido
- **O que não está cumprido.** A regra usada não fica gravada em parte das recusas (11 de 40 no teste).
- **Quem fica exposto.** Quem teve o pedido recusado e quer saber por quê. Também Rita, que assina a resposta.
- **O que compensa enquanto isso.** Anotação à mão, feita no dia, por Tomé, com conferência semanal de dez casos por Rita.
- **Limite.** Até 30 recusas por dia. Passou disso, novas entradas são suspensas.
- **Dona.** Nádia, que tem poder para pôr a correção na fila.
- **Quem discorda.** Davi, que preferia adiar. Ele acha que trinta anotações por dia vão falhar na segunda semana.
- **Fim.** Dia 22 de janeiro de 2027, ou a versão que grava a regra, o que vier antes.
- **Se vencer sem correção.** Suspender novas entradas. Renovar exige assinatura de alguém acima de quem aprovou.
- **Como saberemos que acabou.** O teste das 40 recusas, repetido, com zero sem regra.

O prazo de um aceite pode vir do próprio defeito. Na aviação brasileira, o tempo para consertar um item parado depende da categoria dele, e foi fixado antes por quem conhece a peça: três dias, dez ou 120, por exemplo [@anac91012, p. 14]. O gestor com pressa não negocia o número. [aula:apetite] detalha esse sistema.

A linha que mais falta nos modelos prontos é a penúltima. Sem consequência escrita, o vencimento vira um lembrete no calendário de alguém que está de férias.

## Seis perguntas fazem duas exceções caberem lado a lado
O papel de Nádia tem nove linhas e serve a um caso. Quando chega o segundo, o terceiro e o quarto, é preciso **comparar**. Na prática da autora, a exceção cabe em uma ficha de seis partes, sempre na mesma ordem. É experiência de trabalho, sem estudo que compare modelos de ficha.

| Parte | Pergunta | O defeito mais comum |
|---|---|---|
| 1. A regra | De qual regra, e de qual versão dela? | "Não seguimos o padrão", sem dizer qual |
| 2. No lugar | O que se faz em vez disso? | O campo repete a parte 1 com outras palavras |
| 3. A proteção | O que segura o risco **enquanto isso**? | Vazio, ou "a equipe está atenta" |
| 4. O motivo | Por que não há outro jeito hoje? | "Por enquanto" |
| 5. O fim | Que fatos a encerram? | Só uma data, sem fato nenhum |
| 6. O aceite | Quem aceitou, e o que isto autoriza os próximos a pedir? | Um nome, sem dizer o alcance |

A terceira parte é a que costuma faltar. Sem ela, a ficha descreve uma falta e chama isso de decisão. A sexta tem uma metade que quase ninguém escreve, o **precedente**: "vale para este parceiro; não vale como argumento para outro".

```svg alt="Seis cartões com ícone: a regra, no lugar, a proteção, o motivo, o fim e o aceite. O terceiro tem contorno tracejado e a marca de que costuma faltar" legenda="Leia em linha, de 1 a 6. O cartão 3 está tracejado porque é o que mais aparece vazio."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">A ficha tem seis partes</text><rect x="12" y="44" width="184" height="66" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(22 53)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="54" y="71" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">1. a regra</text><text x="22" y="97" font-size="15" fill="#e6edf3" text-anchor="start">qual, e qual versão</text><rect x="202" y="44" width="184" height="66" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(212 53)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><text x="244" y="71" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">2. no lugar</text><text x="212" y="97" font-size="15" fill="#e6edf3" text-anchor="start">o que se faz</text><rect x="12" y="124" width="184" height="66" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(22 133)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="54" y="151" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">3. a proteção</text><text x="22" y="177" font-size="15" fill="#e6edf3" text-anchor="start">o que segura hoje</text><rect x="202" y="124" width="184" height="66" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2"/><g transform="translate(212 133)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="244" y="151" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">4. o motivo</text><text x="212" y="177" font-size="15" fill="#e6edf3" text-anchor="start">por que não dá</text><rect x="12" y="204" width="184" height="66" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(22 213)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="54" y="231" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">5. o fim</text><text x="22" y="257" font-size="15" fill="#e6edf3" text-anchor="start">que fatos encerram</text><rect x="202" y="204" width="184" height="66" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(212 213)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="244" y="231" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">6. o aceite</text><text x="212" y="257" font-size="15" fill="#e6edf3" text-anchor="start">quem, e o precedente</text><text x="12" y="296" font-size="15" fill="#fb8b8b" text-anchor="start">3 · a que costuma faltar</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="7s" repeatCount="indefinite" path="M104 44H294V124H104V204H294"/></circle></svg>
```

::: exemplo A ficha da parceira Cais, preenchida em maio
**1. A regra.** Regra 12, versão de novembro de 2026: todo parceiro avisa o banco na hora, uma conta por vez.

**2. No lugar.** Um arquivo por dia, às 18h, com as contas abertas desde a véspera.

**3. A proteção.** Tomé liga para a parceira às 18h30 e compara a quantidade e a soma. Se não bater, as contas do dia ficam "em confirmação" e o atendimento recebe a lista.

**4. O motivo.** O sistema da Cais envia na hora. Falta ligar os dois lados, trabalho de três semanas sem verba neste trimestre.

**5. O fim.** O primeiro que acontecer: a ligação pronta e testada; 30 de setembro de 2027; ou duas somas erradas no mesmo mês. Se vencer sem conserto, novas contas pela Cais param.

**6. O aceite.** Bartira aceitou o risco em 24 de maio. Davi discorda: acha que setembro vai escorregar. **Precedente:** nenhum. Falta de verba não vale como motivo para outro parceiro.
:::

::: exemplo A ficha em branco, para copiar
**1. A regra** (qual, e qual versão): ____

**2. No lugar** (o que se faz, quem faz, quando): ____

**3. A proteção** (o que segura o risco enquanto isso; quem confere): ____

**4. O motivo** (por que não há outro jeito hoje): ____

**5. O fim** (os fatos que encerram, a data limite, e o que para se vencer): ____

**6. O aceite** (quem aceitou, quem discorda, e o que isto não autoriza): ____
:::

Compare com a ficha aprovada em abril, em quatro minutos. A de abril dizia, na parte 3, "a equipe acompanha". Ninguém da equipe sabia. **Teste rápido da parte 3:** leia-a em voz alta para a pessoa citada. Se ela se surpreender, a proteção não existe.

**O preço.** Preencher leva perto de meia hora, e a parte 3 às vezes obriga a construir algo. **Quando não usar:** se a regra não tem o que proteger ali, o estado é "não se aplica", como a parte sobre deixar de seguir a regra explicou. Ficha para tudo esconde a que importa.

## A segunda exceção igual abre uma pergunta sobre a regra
O caso é fictício, com números inventados. O Banco Alameda abre contas também por meio de parceiros. A regra 12 diz: "todo parceiro avisa o banco na hora, uma conta por vez". Ela existe porque, sem o aviso, a cliente liga e o banco não sabe que ela tem conta.

**Fevereiro de 2027.** A Lume pede exceção. O sistema dela só entrega um arquivo por dia. Exceção aprovada, com conferência à mão.

**Abril.** A Cais pede exceção. Também manda um arquivo por dia. Exceção aprovada no mesmo encontro, em quatro minutos: "é igual à da Lume".

**Maio.** Chega a Juçara, com o mesmo pedido. Rita põe as três fichas lado a lado.

| | Lume | Cais | Juçara |
|---|---|---|---|
| Regra | 12 | 12 | 12 |
| No lugar | Arquivo diário | Arquivo diário | Arquivo diário |
| Proteção | Conferência à mão | **Nenhuma** | Conferência à mão |
| Motivo | O sistema não envia na hora | **Envia na hora; faltou verba para ligar** | O sistema não envia na hora |
| Fim | Troca do sistema | 30 de setembro | Troca do sistema |

```svg alt="Três colunas, Lume, Cais e Juçara. As três têm a regra 12. Lume e Juçara têm o mesmo motivo e a mesma proteção; a Cais tem motivo diferente e nenhuma proteção" legenda="Compare na linha. A primeira linha é igual nas três, e engana. O motivo e a proteção separam a coluna do meio."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Três fichas parecidas, duas iguais</text><text x="133" y="58" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Lume</text><text x="237" y="58" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">Cais</text><text x="341" y="58" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Juçara</text><text x="6" y="95" font-size="15" fill="#a9b7c6" text-anchor="start">regra</text><rect x="84" y="70" width="98" height="38" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="133" y="95" font-size="15" fill="#e6edf3" text-anchor="middle">12</text><rect x="188" y="70" width="98" height="38" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="237" y="95" font-size="15" fill="#e6edf3" text-anchor="middle">12</text><rect x="292" y="70" width="98" height="38" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="341" y="95" font-size="15" fill="#e6edf3" text-anchor="middle">12</text><text x="6" y="143" font-size="15" fill="#a9b7c6" text-anchor="start">motivo</text><rect x="84" y="118" width="98" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="133" y="143" font-size="15" fill="#e6edf3" text-anchor="middle">não envia</text><rect x="188" y="118" width="98" height="38" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="237" y="143" font-size="15" fill="#fb8b8b" text-anchor="middle">não ligou</text><rect x="292" y="118" width="98" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="341" y="143" font-size="15" fill="#e6edf3" text-anchor="middle">não envia</text><text x="6" y="191" font-size="15" fill="#a9b7c6" text-anchor="start">proteção</text><rect x="84" y="166" width="98" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="133" y="191" font-size="15" fill="#e6edf3" text-anchor="middle">à mão</text><rect x="188" y="166" width="98" height="38" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="237" y="191" font-size="15" fill="#fb8b8b" text-anchor="middle">nenhuma</text><rect x="292" y="166" width="98" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="341" y="191" font-size="15" fill="#e6edf3" text-anchor="middle">à mão</text><g transform="translate(12 222)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M5 8v-3a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2h-5" /><path d="M3 14a3 3 0 1 0 6 0a3 3 0 1 0 -6 0" /><path d="M4.5 17l-1.5 5l3 -1.5l3 1.5l-1.5 -5" /></g><text x="44" y="240" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">iguais: viram regra</text><g transform="translate(12 252)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="44" y="270" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">outra história: continua exceção</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M84 210H390"/></circle></svg>
```

Duas exceções eram iguais. A da Cais só parecia. O motivo era outro, e a proteção não existia. **Exceção igual é a que tem a mesma regra, o mesmo motivo e a mesma proteção.** O arquivo diário era o sintoma comum.

**As opções na mesa.**

| Saída | O que melhora | O que piora |
|---|---|---|
| Aprovar mais uma igual | A Juçara começa na segunda | A regra vira ficção, uma ficha por vez |
| Exigir o aviso na hora | A regra fica inteira | Dois parceiros param, e as clientes deles vão a uma agência |
| Escrever uma regra para o caso | Uma discussão no lugar de várias | Três semanas de trabalho, e a Juçara espera |

**Na sala.** Bartira, de canais, defendeu a primeira: "Já fizemos duas vezes. Por que a terceira é difícil?". Rita respondeu: "Porque agora eu sei o que vocês vão dizer na quarta". Nádia propôs a terceira saída e disse o que ela custava: "Preciso de duas pessoas por três semanas, e o relatório de recusas atrasa".

**A decisão, por escrito.** A regra 12 continua. Nasceu a 12-A: "parceiro cujo sistema **só** entrega em lote manda o arquivo até as 19h, com a contagem e a soma no fim. Até a conferência, a cliente vê 'em confirmação'. Cada parceiro nesta situação é citado pelo nome". Lume e Juçara passaram para a 12-A, e as fichas delas foram encerradas. A Cais continuou como exceção, agora com proteção e com a verba na pauta.

**O que ninguém previu.** Às 19h começa o turno de Lúcia. Ela recebia o arquivo, achava a diferença e não encontrava ninguém no parceiro para perguntar. O turno da noite não tinha estado na sala. Entrou na segunda reunião e mudou o horário para 17h30.

**Quem ganhou e quem perdeu.** Ganhou o atendimento, que passou a ter uma resposta para a cliente: "em confirmação, até amanhã cedo". Ganhou quem viria depois: em agosto, um quarto parceiro soube no mesmo dia o que precisava cumprir. Perdeu a Cais, que ouviu "vocês conseguem, então precisam". Perderam as clientes da Juçara, que esperam uma noite a mais do que as outras. E a equipe de Nádia entregou o relatório de recusas onze dias depois.

**Sinal de que é hora de mudar.** A soma do arquivo não bater mais de duas vezes em um mês, ou metade dos parceiros estar na 12-A. No segundo caso, "avisar na hora" descreve a minoria, e a regra principal é que está errada.

### Duas ou três? A conta é de bolso, e a pesquisa puxa para os dois lados
Em [aula:adrvivo], o gatilho é a terceira exceção à mesma decisão. Aqui, a segunda **abre a pergunta**, e a terceira não é aprovada antes da resposta. Os dois números são regras de bolso da autora, sem estudo. O que importa é escrever o critério **antes**, para que ninguém escolha a contagem depois de saber quem está pedindo.

O perigo de fazer regra cedo demais foi descrito por Frederick Schauer, um jurista. Quem escreve uma regra com um caso concreto na frente tende a achar que ele representa todos os outros. O caso está ali, tem nome e pede resposta; os casos ausentes não protestam [@schauer2006, p. 894-896]. Entre as saídas que ele examina está esperar até haver uma coleção de casos, para saber se aquele é típico [@schauer2006, p. 915]. O argumento é sobre juízes, e ele mesmo avisa que os exemplos que escolheu provam que o efeito existe, e não com que frequência ocorre [@schauer2006, p. 905].

A Constituição brasileira tem uma cautela parecida. O Supremo só pode aprovar uma súmula que obriga os outros tribunais **depois de reiteradas decisões** sobre a matéria [@cf103a, art. 103-A]. Ela não diz quantas.

Do outro lado, esperar também custa. Entre a segunda e a décima exceção, cada equipe decide sozinha, e a proteção de cada uma é diferente. O meio-termo desta aula: na segunda, compare as fichas; escreva a regra só para o que for igual nas três coisas; e diga na própria regra o que a faria cair.

**Em uma frase:** antes de contar exceções, confira se elas são a mesma.

## A conferência automática libera nomes, e não um tipo
Um teste do Alameda barra qualquer parceiro que mande contas em lote. Para a 12-A funcionar, ele precisa aceitar dois. Davi, às sete da noite, tem dois jeitos de escrever isso.

O primeiro cria uma categoria:

```yaml
regra: "12"
libera:
  - tipo: "lote"
```

O segundo cita quem foi autorizado, para fazer o quê, e quem mantém a lista:

```yaml
regra: "12-A"
dono_da_lista: "arquitetura e risco"
libera:
  - parceiro: "Lume"
    envia: ["contas_abertas"]
  - parceiro: "Jucara"
    envia: ["contas_abertas"]
exige: ["contagem", "soma", "ate_17h30"]
```

As duas listas são só para leitura e não são executadas aqui. Veja o que cada uma responde:

| O que chega | Libera um tipo | Libera nomes |
|---|---|---|
| Lume, contas, com contagem e soma | passa | passa |
| Parceiro novo, que se declara "lote" | **passa** | recusa: não está na lista |
| Lume, agora também com endereços | **passa** | recusa: não foi combinado |
| Juçara, arquivo sem a soma | **passa** | recusa: falta a proteção |
| Ninguém mandou nada | **passa** | "nada foi olhado" |

```svg alt="Três parceiros chegam à conferência, que tem uma lista com dois nomes. Lume e Juçara passam. O parceiro novo é recusado, e a recusa vira uma conversa" legenda="O parceiro novo diz que é do tipo certo. A lista não tem tipos, tem nomes. A recusa leva a uma pessoa, e não a um beco."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">A porta com nomes na parede</text><rect x="10" y="50" width="118" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(17 58)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><text x="46" y="76" font-size="15" fill="#e6edf3" text-anchor="start">Lume</text><rect x="10" y="104" width="118" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(17 112)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><text x="46" y="130" font-size="15" fill="#e6edf3" text-anchor="start">Juçara</text><rect x="10" y="184" width="118" height="58" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="69" y="208" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">parceiro novo</text><text x="69" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">“sou lote”</text><rect x="168" y="50" width="100" height="192" rx="8" fill="#3a3214" stroke="#facc15" stroke-width="2"/><g transform="translate(178 60)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6" /><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0" /><path d="M8 11v-4a4 4 0 1 1 8 0v4" /></g><text x="208" y="78" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">a lista</text><text x="184" y="112" font-size="15" fill="#e6edf3" text-anchor="start">1. Lume</text><text x="184" y="136" font-size="15" fill="#e6edf3" text-anchor="start">2. Juçara</text><path d="M130 70H158" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#34d399" transform="translate(167 70) rotate(0)"/><path d="M130 124H158" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#34d399" transform="translate(167 124) rotate(0)"/><path d="M130 213H158" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#fb8b8b" transform="translate(167 213) rotate(0)"/><path d="M268 97H300" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#34d399" transform="translate(309 97) rotate(0)"/><rect x="310" y="74" width="80" height="46" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="350" y="102" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">passa</text><path d="M268 200H300" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#fb8b8b" transform="translate(309 200) rotate(0)"/><rect x="310" y="177" width="80" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="350" y="205" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">recusa</text><g transform="translate(252 250)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="284" y="268" font-size="15" fill="#6aaeff" text-anchor="start">vira conversa</text><path d="M350 223V246" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M268 97H308"/></circle><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.4s" repeatCount="indefinite" path="M268 200H308"/></circle><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.4s" repeatCount="indefinite" path="M130 213H166"/></circle></svg>
```

O primeiro jeito é mais curto, e quem o escolhe costuma estar ajudando alguém. Só que ele abre uma porta que se abre sozinha: quem quiser passar precisa apenas se chamar de "lote". **Mudar esse arquivo é uma decisão de governança**, e por isso ele tem dono, e a mudança pede a mesma assinatura da regra.

A recusa do segundo jeito também trabalha. Quando um quarto parceiro tentou, o teste parou, e a conversa que veio depois durou quinze minutos.

**Quebre de propósito antes de confiar.** Um teste que aprovou o arquivo certo talvez aprove qualquer arquivo. Tire uma cópia do arquivo bom e estrague-a de três maneiras: corte a metade, apague a soma, repita uma conta. No Alameda, a primeira versão pegou as duas primeiras e deixou passar a conta repetida, porque a soma do arquivo estragado tinha sido refeita junto. Faça isso sempre na cópia. E diga o que o teste **não** olha: ele não sabe se a conta existe, só se o arquivo está inteiro.

Como escrever a verificação e testar o próprio verificador está em [aula:fitness]. O alcance de cada registro de desvio está em [aula:dividaregistro]. **O preço** do segundo jeito é uma lista para manter. **Quando desistir dela:** se passar de meia dúzia de nomes, a lista está dizendo que a regra mudou.

## A folha de segunda ficou velha na terça, sem ninguém errar
Na segunda, 7 de junho, Nádia escreveu na folha: "nenhuma exceção aberta para a versão 2.9". Era verdade. Na terça, a 12-A entrou em vigor com a exigência da soma, e a 2.9 não calcula a soma. A versão não mudou. A régua mudou, por decisão legítima.

```svg alt="Duas colunas, segunda e terça. A versão 2.9 é a mesma. A regra passa de 12 para 12-A. A folha passa de sem exceção para uma exceção" legenda="Compare as colunas linha por linha. Só a do meio mudou por decisão, e ela arrasta a de baixo."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">A versão ficou parada, a régua andou</text><g transform="translate(40 42)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="70" y="60" font-size="15" fill="#a9b7c6" text-anchor="start">segunda, 7</text><g transform="translate(230 42)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="260" y="60" font-size="15" fill="#a9b7c6" text-anchor="start">terça, 8</text><g transform="translate(12 72)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="42" y="90" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">a versão 2.9</text><rect x="12" y="98" width="160" height="30" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="92" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">a mesma</text><path d="M174 113H200" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#6aaeff" transform="translate(209 113) rotate(0)"/><rect x="210" y="98" width="178" height="30" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="299" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">a mesma</text><g transform="translate(12 136)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="42" y="154" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">a regra</text><rect x="12" y="162" width="160" height="30" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="92" y="182" font-size="15" fill="#e6edf3" text-anchor="middle">12</text><path d="M174 177H200" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#facc15" transform="translate(209 177) rotate(0)"/><rect x="210" y="162" width="178" height="30" rx="8" fill="#242b1c" stroke="#facc15" stroke-width="2"/><text x="299" y="182" font-size="15" fill="#e6edf3" text-anchor="middle">12-A: pede a soma</text><g transform="translate(12 200)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 5h-2a2 2 0 0 0 -2 2v12a2 2 0 0 0 2 2h5.697" /><path d="M18 14v4h4" /><path d="M18 11v-4a2 2 0 0 0 -2 -2h-2" /><path d="M8 5a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2" /><path d="M14 18a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M8 11h4" /><path d="M8 15h3" /></g><text x="42" y="218" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">a folha</text><rect x="12" y="226" width="160" height="30" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="92" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">sem exceção</text><path d="M174 241H200" fill="none" stroke="#f472b6" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#f472b6" transform="translate(209 241) rotate(0)"/><rect x="210" y="226" width="178" height="30" rx="8" fill="#242b1c" stroke="#f472b6" stroke-width="2"/><text x="299" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">refeita: uma exceção</text><text x="200" y="282" font-size="15" fill="#34d399" text-anchor="middle">verdade nos dois dias</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M174 177H208"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M174 241H208"/></circle></svg>
```

Há três reações possíveis. Calar e torcer para ninguém comparar as datas. Trocar a frase, como se a de segunda nunca tivesse existido. Ou a prática da autora: **refazer a leitura e escrever isso à vista**. "Folha refeita em 8 de junho. A de 7 de junho dizia que não havia exceção; ela é de antes da regra 12-A. Agora há uma, com fim em 30 de junho."

Corrigir a própria nota em público custa um minuto de desconforto, e dá motivo para acreditar nas outras. O preço é repetir a conferência a cada mudança de regra. Por isso, a regra nova diz a partir de que dia vale e o que acontece com o que já estava pronto. A conta da régua mudada **depois** da medida, para passar, é outra história, e está na parte "Quebre de propósito".

## Exceções se acumulam em silêncio, e a conta é de fila
Quantas exceções vivem ao mesmo tempo? O número é o produto da chegada pela duração. O Alameda aprova quatro por mês.

- Se cada uma dura três meses, há em média $4 \times 3 = 12$ abertas.
- Se cada uma dura nove, há $4 \times 9 = 36$.

Ninguém aprovou 24 exceções a mais. O prazo escorregou, e o estoque triplicou sozinho. Por isso, para diminuir o estoque, encurtar a vida costuma render mais que dificultar o pedido.

O pior não é a quantidade. Duas exceções aceitáveis podem ser inaceitáveis juntas: a regra não fica gravada, *e* o botão de suspender não foi testado. Cada uma foi avaliada supondo que o resto funcionava. Os pares possíveis crescem depressa. Com 12 abertas são 66 pares; com 36, são **630**. Ninguém revê 630 pares. A saída é agrupar pelo que cada exceção enfraquece, como "explicar uma recusa" ou "parar rápido", e olhar os grupos com mais de uma.

## A lei brasileira separa receber de aceitar
Na obra pública e no serviço contratado, a conferência tem duas etapas. A Lei 14.133, de 2021, manda acompanhar a execução por fiscais designados, que anotam em registro próprio tudo o que ocorre e avisam a chefia, a tempo, do que passa da sua competência [@lei14133, art. 117]. Terminado o trabalho, o recebimento é **provisório**, por quem acompanhou, com termo detalhado e verificação das exigências técnicas. Depois é **definitivo**, por servidor ou comissão que a autoridade designa, com termo detalhado que comprove as exigências do contrato [@lei14133, art. 140, I].

Três detalhes servem a quem governa sistemas.

1. O objeto pode ser recusado **em parte** [@lei14133, art. 140, § 1º]. A escolha não é entre tudo e nada.
2. Receber não encerra a responsabilidade de quem construiu pela solidez e pela segurança [@lei14133, art. 140, § 2º]. O "aprovado" da arquitetura também não deveria transferir a culpa para quem aprovou.
3. Salvo disposição contrária, os ensaios exigidos por normas técnicas correm por conta do contratado [@lei14133, art. 140, § 4º]. Quem entrega paga a prova; quem recebe a julga.

A lei vale para contratos públicos. O que se aproveita fora deles é a forma, e a aplicação a um caso concreto pede orientação jurídica.

## Quem resolve cada resultado
A última peça é saber para onde vai cada estado da folha. O quadro é proposta da aula.

| Resultado | Vai para | Em quanto tempo | O que volta |
|---|---|---|---|
| Conforme | O registro | Na hora | Nada; ninguém se reúne |
| Prova de outra versão | A equipe | Antes de publicar | O teste refeito, ou a nota "esta versão não tocou nisso", assinada |
| Sem evidência | A equipe e quem confere | Antes de publicar | Um teste desenhado para falhar |
| Não conforme, barato de corrigir | A equipe | Nesta versão | A correção e o teste |
| Não conforme, caro de corrigir | Quem responde pelo risco | Dias | Exceção com prazo, ou recusa |
| A mesma falha em várias equipes | Quem mantém a arquitetura | Um ciclo | A regra revista, ou uma peça comum que resolva |

A primeira linha importa tanto quanto as outras. Se o caso conforme também exige reunião, a conferência cobra de quem fez certo.

# quebre
## O que se mediu: conferir ajuda, e assinar a norma não
A melhor pesquisa que encontramos sobre conformidade com arquitetura corporativa é holandesa. Foorthuis e colegas ouviram 293 pessoas de 116 organizações, entre outubro de 2009 e maio de 2010. Perguntaram que práticas a organização usava e se os projetos seguiam a arquitetura [@foorthuis2010, p. 6].

Primeiro, a boa notícia: 65% disseram que os projetos seguem a arquitetura com frequência ou sempre [@foorthuis2010, p. 10]. Depois, o que anda junto com isso. Em um modelo publicado mais tarde, com os mesmos dados, quatro práticas tiveram ligação própria com a conformidade [@foorthuis2015, p. 17-18].

```svg alt="Quatro barras: 0,28 para avaliar projetos, 0,26 para a chefia que explica, 0,19 para a troca com as equipes, e menos 0,11, à esquerda, para a aprovação formal" legenda="Força da ligação com a conformidade, descontadas as outras práticas. À direita, mais conformidade; à esquerda, menos. Dados da pesquisa com 293 pessoas."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">O que anda junto com conformidade</text><path d="M110 50V232" stroke="#a9b7c6" stroke-width="1.5"/><text x="118" y="63" font-size="15" text-anchor="start" fill="#e6edf3">avaliar os projetos</text><rect x="110.0" y="69" width="156.8" height="16" rx="4" fill="#6aaeff"/><text x="274.8" y="83" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">0,28</text><text x="118" y="107" font-size="15" text-anchor="start" fill="#e6edf3">chefia explica por quê</text><rect x="110.0" y="113" width="145.6" height="16" rx="4" fill="#6aaeff"/><text x="263.6" y="127" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">0,26</text><text x="118" y="151" font-size="15" text-anchor="start" fill="#e6edf3">troca com as equipes</text><rect x="110.0" y="157" width="106.4" height="16" rx="4" fill="#6aaeff"/><text x="224.4" y="171" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">0,19</text><text x="118" y="195" font-size="15" text-anchor="start" fill="#e6edf3">aprovação formal</text><rect x="48.4" y="201" width="61.6" height="16" rx="4" fill="#fb8b8b"/><text x="118" y="215" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">−0,11</text></svg>
```

A avaliação dos projetos tem a ligação mais forte. Vem quase empatada com a chefia que explica por que aquilo importa, e depois com a troca entre arquitetas e equipes. A surpresa está embaixo: **aprovar formalmente a arquitetura** aparece com efeito negativo quando as outras práticas são levadas em conta. Os autores sugerem duas explicações, burocracia e acomodação, e não testaram nenhuma [@foorthuis2015, p. 18]. Modelos de documento não mostraram efeito visível.

As quatro juntas explicam 29% da variação da conformidade. O resto está em coisas que a pesquisa não mediu. E o benefício cai em lugar desigual: o modelo explica 60% da variação do resultado da organização e só 14% do resultado dos **projetos** [@foorthuis2015, p. 17]. Quem paga a conta de ser conforme é, em boa parte, quem menos a vê voltar. Metade das respostas, 51%, dizia que projetos obrigados a seguir a arquitetura começam mais devagar [@foorthuis2010, p. 10].

::: limite Três motivos para não carregar esses números como lei
**São opiniões.** Ninguém mediu sistemas. E as opiniões dependem da cadeira: 71% de quem cria a arquitetura a considera um bom instrumento, contra 53% de quem a usa [@foorthuis2010, p. 11].

**É um retrato, e não um experimento.** Organizações que avaliam projetos podem ser diferentes em muitas outras coisas. Os próprios autores dizem que só um ensaio com sorteio provaria a causa [@foorthuis2015, p. 20].

**É um país e uma época.** Holanda, 2009 e 2010, antes de publicar todo dia virar comum. Procuramos uma repetição recente com o mesmo desenho e não encontramos.
:::

Outros estudos apontam na mesma direção, com perguntas vizinhas. Wai Fong Boh e Daniel Yellin, em uma pesquisa com empresas, encontraram que usar padrões de arquitetura ajuda a gerir melhor os recursos de tecnologia, e que a forma de governar influencia esse uso [@boh2006]. No lado menos animador, Kristian Hjort-Madsen acompanhou cerca de 12 casos no governo dos Estados Unidos. Conformidade e imitação moviam a adoção, e a transformação do trabalho só vinha quando havia força institucional a favor dela [@hjortmadsen2007]. **Dá para ser conforme e continuar igual.**

## Nimrod: a análise de segurança que virou formulário
Em 2 de setembro de 2006, um avião Nimrod da força aérea britânica pegou fogo no ar sobre o Afeganistão, depois de um reabastecimento em voo. As 14 pessoas a bordo morreram. Uma revisão independente, publicada em 2009, examinou por que ninguém tinha visto o risco. A resposta está em um documento de conformidade [@nimrod2009, p. 9-10].

Desde 2002, as aeronaves militares precisavam de um dossiê que identificasse os perigos catastróficos e mostrasse como cada um estava controlado. O do Nimrod foi feito entre 2001 e 2005 pela fabricante e pela equipe do ministério, com uma consultoria no papel de independente. Segundo a revisão, um dossiê feito com cuidado teria encontrado o perigo e evitado a perda [@nimrod2009, p. 10].

O que aconteceu, em cinco cenas:

1. **O resumo dizia mais que o miolo.** O texto de abertura concluía que o avião era aceitavelmente seguro. Lá dentro, 43 de 105 perigos seguiam abertos [@nimrod2009, p. 242].
2. **Quem entregou não avisou.** Na reunião de entrega, a fabricante deu a entender que a tarefa estava completa e não revelou quantos perigos ficaram em aberto [@nimrod2009, p. 10].
3. **Quem recebeu não leu.** A equipe do ministério assinou sem examinar os relatórios com atenção [@nimrod2009, p. 11].
4. **A independente também não.** A consultoria apoiou a assinatura sem ter lido nem conferido os documentos [@nimrod2009, p. 248].
5. **A prova foi copiada.** Para fechar os perigos restantes, a mesma justificativa foi repetida em 25 deles: havia sistema de detecção e supressão de incêndio. Em 19 dos 25 locais, esse sistema não existia. Um deles era o local do fogo [@nimrod2009, p. 250].

A revisão descreve um mal-estar geral por baixo de tudo: a crença de que o avião era seguro "de qualquer modo", porque voava havia trinta anos. A tarefa virou papel [@nimrod2009, p. 10].

Leia as cinco cenas como teste para a sua folha. O resumo e o miolo dizem a mesma coisa? Quem entrega é obrigado a dizer o que ficou aberto? Alguém confirma que quem assinou leu? A mesma frase aparece em muitas linhas? A quarta pergunta pode ser feita em dois minutos, com uma busca por texto repetido, e teria chamado atenção para os 25.

A recomendação foi por menos volume. A revisão pediu um documento único e conciso, que estimule a pensar, se mantenha vivo e deixe de ser uma coleção arqueológica de papéis [@nimrod2009, p. 522].

## Brumadinho: a régua escolhida depois do número
O segundo caso é brasileiro, e dói. Em 25 de janeiro de 2019, a barragem I da mina Córrego do Feijão, em Brumadinho, rompeu. O relatório da Auditoria Fiscal do Trabalho conta 270 mortes [@mte2019, p. 10]. A barragem tinha declaração de estabilidade em vigor, assinada em setembro de 2018.

O relatório refaz o caminho do número. Para o tipo de ruptura que preocupava, a liquefação, a consultoria calculou um fator de segurança de **1,09** na seção mais crítica. A referência técnica usada pelas consultoras pedia pelo menos **1,3**. Um painel de especialistas reunido pela própria mineradora, em dezembro de 2017, tinha adotado 1,3 [@mte2019, p. 72, 86-87].

```svg alt="Reta numérica com o fator calculado 1,09 entre o mínimo adotado, 1,05, e o mínimo de referência, 1,30" legenda="O cálculo é o mesmo. A escolha do mínimo decidiu a declaração. Valores do relatório da auditoria fiscal do trabalho sobre Brumadinho."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Um número, duas réguas</text><path d="M30 130H384" stroke="#a9b7c6" stroke-width="2"/><path d="M90 78V150" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><text x="90.00000000000004" y="172" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">1,05</text><path d="M340 78V150" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><text x="340.00000000000006" y="172" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">1,30</text><circle cx="130" cy="130" r="8" fill="#facc15"/><text x="134.00000000000009" y="112" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">1,09</text><text x="90.00000000000004" y="66" font-size="15" text-anchor="middle" fill="#fb8b8b">adotada</text><text x="340.00000000000006" y="66" font-size="15" text-anchor="middle" fill="#34d399">referência</text><text x="200" y="206" font-size="15" text-anchor="middle" fill="#fb8b8b">Na régua da esquerda, passa.</text><text x="200" y="230" font-size="15" text-anchor="middle" fill="#34d399">Na da direita, não passa.</text></svg>
```

A norma brasileira não fixava um mínimo para esse caso. A consultoria escreveu, então, que qualquer valor acima de 1 bastaria em princípio e, apoiada em um artigo, adotou 1,05. Como 1,09 é maior que 1,05, a barragem foi declarada estável. Para a auditoria fiscal, o artigo citado comparava métodos de cálculo e nem tratava de mínimos aceitáveis. A mesma consultoria usava 1,3 em outras barragens da mesma empresa [@mte2019, p. 85-87].

O outro lado precisa ser ouvido. No processo administrativo da Controladoria-Geral da União, a consultoria negou fraude. Disse que a norma não trazia o número, que seu cálculo era mais conservador que o de auditorias anteriores e que recomendou cuidados. A Controladoria não aceitou a tese, aplicou multa em 2023, e em novembro de 2024 a área técnica propôs manter a decisão [@cgu2024, p. 2-3, 25]. Não encontramos o desfecho posterior e não tratamos aqui do processo criminal.

Para quem confere sistemas, a lição cabe em uma ordem. **Primeiro a régua, depois a medida.** Se o limite for escolhido quando o número já está na mesa, quase todo número passa. Isso vale para "o tempo de resposta aceitável", "a cobertura mínima" e "o prazo razoável". Duas proteções custam pouco: a data em que o limite foi escrito, visível na folha, e a regra de que mudar o limite exige a mesma assinatura que o criou.

O outro ponto é de incentivo. Quem atesta é escolhido e pago por quem é atestado. O experimento indiano que mediu esse efeito, contado em [aula:duedil], mudou só o arranjo, com auditor sorteado, pago por fundo comum e sujeito a conferência surpresa. As declarações falsas de conformidade caíram 80% [@duflo2013, p. 4].

## Uma dispensa de 1983, e o que ela não dizia
O terceiro caso serve para ler uma exceção real, com papel e assinatura. O programa do ônibus espacial tinha uma regra geral: todo sistema de voo, salvo poucos casos listados, precisava continuar capaz de encerrar a missão com segurança depois de uma falha [@rogers1986c6, p. 127]. As juntas dos foguetes tinham dois anéis de vedação, e o segundo contava como reserva do primeiro.

Em dezembro de 1982, os testes convenceram a gestão de que o segundo anel deixava de funcionar quando a pressão subia. A classificação da peça mudou: sem reserva, com perda da nave em caso de falha. A partir daí, a peça não cumpria mais a regra geral. Em 28 de março de 1983, uma dispensa foi aprovada, menos de uma semana antes do voo seguinte [@rogers1986c6, p. 126-128].

O que a comissão que investigou o acidente de 1986 encontrou no papel e em volta dele:

- **Uma crença fora do documento.** Vários gestores achavam que a reserva só falhava em casos extremos de medida. Essa ressalva não aparece na lista de itens críticos nem na dispensa [@rogers1986c6, p. 127]. Quem lesse o papel não saberia que a discordância existia.
- **Um caminho lateral.** A dispensa correu por fora do conselho formal do programa, embora representantes dele tenham assinado [@rogers1986c6, p. 128].
- **Duas versões sobre a pressa.** Pessoas envolvidas disseram que ela foi aprovada para o voo poder sair. Quem assinou negou a ligação [@rogers1986c6, p. 128].

Três anos depois, uma junta daquelas falhou e a Challenger foi destruída. As dispensas de 1985, voo a voo, são outra história da mesma peça, contada em [aula:apetite].

Compare com o papel do Alameda. A dispensa tinha objeto e assinatura. Pelo que a comissão descreve, faltava escrever a **divergência** sobre o risco, e não vimos, no trecho lido, prazo nem condição de fim. Uma exceção deveria trazer uma linha para isso: *quem discorda, e do quê*. É a linha mais barata do formulário, e a única que avisa a próxima pessoa de que o assunto não está fechado.

## O carimbo tem uma teoria, e ela explica por que ele resiste
Por que organizações inteligentes mantêm conferências que ninguém leva a sério? A sociologia das organizações responde com uma palavra: **desacoplamento**. A prática formal existe para mostrar a quem está fora que a casa é séria, e o trabalho de verdade segue ao lado.

Olivier Boiral estudou nove organizações canadenses certificadas na norma ambiental ISO 14001. Na maioria, o dia a dia seguia um pouco separado do que o sistema mandava, e as pessoas tinham uma ideia vaga dele. Houve melhora real, sobretudo técnica e administrativa [@boiral2007]. Deepa Aravind e Petra Christmann foram ao resultado. Na média, instalações certificadas não tinham desempenho ambiental diferente das não certificadas. As que **implantaram bem** tinham [@aravind2011]. O selo não separava umas das outras.

No Brasil, a dissertação de Dennis Taquemori, na PUC-Rio, ouviu especialistas em ISO 9001 e descreveu a certificação como uma cerimônia em que se busca o certificado com o menor esforço possível. Entre as brechas: auditoria por amostra, conflito de interesses, auditores inexperientes e requisitos ambíguos [@taquemori2009, p. 93]. Outra dissertação, de Marcus Cunha, no IDP, refez a avaliação que a controladoria do Distrito Federal tinha feito do programa de integridade de uma empresa. O órgão declarara o programa efetivo. O autor discordou em dois pilares: havia tarefas previstas para a diretoria que nunca foram cumpridas, e os treinamentos não falavam de corrupção, embora ela estivesse na matriz de riscos da própria empresa [@cunha2024, p. 84-85]. É um caso, lido por um autor. O tipo de falha é o que nos interessa: **a existência do documento foi conferida, e o conteúdo não**.

Patricia Bromley e Walter Powell acrescentam um segundo desacoplamento, mais traiçoeiro. No primeiro, a regra existe e não é seguida. No segundo, a regra é seguida à risca e **ninguém sabe se ela leva ao objetivo**. Segundo eles, esse tipo tem crescido, e traz estruturas cada vez mais complexas, reforma permanente e recursos desviados do que importa [@bromley2012].

Para a arquitetura, isso pede duas perguntas em vez de uma. "Estamos fazendo o que a regra manda?" E "o que a regra manda está melhorando alguma coisa?". A folha de conformidade só responde a primeira.

## Então conferir é teatro? Não quando é de verdade
Seria cômodo parar no carimbo. A evidência mais forte, porém, está do outro lado, e vem de sorteio.

Na Califórnia, David Levine, Michael Toffel e Matthew Johnson compararam 409 empresas sorteadas para inspeção de segurança do trabalho com 409 parecidas que podiam ter sido sorteadas e não foram. As inspecionadas tiveram **9,4% menos** acidentes (intervalo de 95%: de 2,1% a 17,7%), com custo de acidentes 26% menor. Não apareceu perda de emprego, venda ou sobrevivência [@levine2012].

No Brasil, Eric Avis, Claudio Ferraz e Frederico Finan estudaram o programa federal que sorteava municípios para auditoria do uso de verba. Ter sido auditado antes reduziu a corrupção futura em 8%, e aumentou em 20% a chance de uma ação na Justiça. A interpretação dos autores é que pesou o custo percebido de ser punido [@avis2018].

O que separa essas conferências do carimbo? Nos dois estudos, alguém de fora foi ao local, a escolha não era de quem seria visto, e o achado tinha consequência. São três características que se podem copiar em uma empresa, em escala pequena. A comparação entre os casos é da aula; nenhum estudo testou as três separadamente.

## Um banco que trocou de jeito de controlar três vezes
O Commerzbank, na Alemanha, permite ver a escolha entre controle formal e informal ao longo do tempo. Pesquisadoras, pesquisadores e o próprio time de arquitetura descreveram dez anos, de 2008 a 2018 [@beese2022].

**Crise e fusão, 2008 a 2011.** Com pouco dinheiro e um alvo claro, unir dois bancos, funcionou o controle duro: verba centralizada, desenho-alvo, acompanhamento da chefia. Antes disso, a arquitetura era vista como torre de marfim [@beese2022, p. 6-7].

**Reconstrução, 2012 a 2016.** Com o alvo menos nítido, a equipe concluiu que orientação não se impõe só com desenhos do futuro. Passou a consultar, participar e discutir em comitês. Os projetos começaram a pedir ajuda por conta própria [@beese2022, p. 8].

**Digitalização, 2016 a 2018.** A procura cresceu tanto que faltaram arquitetas e arquitetos, e papéis e processos formais voltaram, por exemplo para tratar desacordos [@beese2022, p. 8].

A conclusão do artigo é que não existe conjunto certo para sempre: existe o que cabe no momento. Duas ressalvas. Quem conta é, em parte, quem fez, e o sucesso da fusão tem muitas causas além da arquitetura. E nenhum número compara o banco com outro que tivesse escolhido diferente.

Para o Alameda, a pergunta que fica é de época. Na véspera de um lançamento com dinheiro e identidade, a folha dura faz sentido. Um ano depois, com a equipe pedindo ajuda antes de desenhar, a mesma folha pode ser o que a afasta.

## Quem paga pela conferência
**As equipes pequenas.** Uma folha de quarenta linhas custa o mesmo para quem mantém um sistema e para quem mantém vinte. Dividida pelo tamanho, é imposto regressivo.

**Quem não escreve bem o que faz.** A conferência por documento mede a escrita. Uma equipe cuidadosa e lacônica sai pior que uma descuidada e eloquente. Aceite demonstração ao vivo como evidência, e registre você.

**Quem achou o problema.** Se a linha vermelha vira cobrança, a próxima será verde. Nádia, na primeira passada, trocou "tudo feito" por quatro linhas piores na aparência. Se for punida por isso, será a última folha honesta que o banco recebe.

**Quem está do lado de fora.** Na maior parte das exceções, quem assina não é quem sofre. A cliente que teve o pedido recusado sem explicação não estava na reunião.

## A pessoa que confere também quer que passe
Três mensagens chegaram a Rita na mesma tarde, no Banco Alameda. Falta um dia para a versão 2.5.

*De Bartira, diretora de canais:* "Conto com você. A campanha já está paga."

*De Nádia, líder da equipe:* "Mandei a folha. Fique à vontade para apertar."

*Do sistema de metas:* "Lançamento da abertura digital até dia 30: 30% da sua avaliação anual."

A terceira mensagem é a que importa, e foi automática. Quando a meta foi criada, em janeiro, alguém quis que riscos e canais "remassem juntos". Era uma boa intenção. O resultado é que a coluna "quem julgou" da folha será preenchida por uma pessoa que perde dinheiro se escrever "não conforme".

### Rita não precisa ser desonesta para errar
Don Moore, Philip Tetlock, Lloyd Tanlu e Max Bazerman escreveram sobre auditoria depois de uma série de escândalos nos Estados Unidos. Eles chamam o mecanismo de **sedução moral**: profissionais muitas vezes não percebem o quanto o conflito de interesses já mudou o seu juízo [@moore2006]. É uma teoria, apoiada em pesquisa anterior. O artigo não mede uma folha de conformidade.

A saída mais comum é declarar: "aviso que tenho meta no lançamento". Daylian Cain, George Loewenstein e Don Moore mostraram que o aviso pode falhar dos dois lados. Quem ouve o conselho desconta menos do que deveria. E quem aconselha, depois de avisar, pode se sentir liberado para exagerar mais [@cain2005]. Dos dois trabalhos lemos o resumo. No experimento, pessoas aconselhavam desconhecidos. Rita e Nádia se conhecem há seis anos, e o efeito pode ser maior ou menor.

Para esta aula sobra uma regra estreita: **declarar o conflito é o começo do remédio.** Falta mudar quem julga ou mudar o que essa pessoa ganha.

### Quem poderia assinar no lugar dela?
A lista é curta, e cada nome tem um defeito.

- **Iara**, a arquiteta, passou duas tardes desenhando com a equipe. Julgaria o próprio desenho.
- **Sônia**, da auditoria, não tem meta no lançamento. Só que ela vai auditar este processo em março, e quem decide agora não pode examinar depois.
- **Otto**, de riscos de crédito, não tem interesse nem conhece a abertura de contas. Precisaria de um dia.
- **Rita** conhece tudo e tem a meta.

Ela propôs separar em dois o trabalho que a folha juntava. Rita reúne as provas e tenta derrubá-las, porque sabe onde olhar. Otto lê a afirmação, a prova e a contraprova, e escreve sozinho o estado de cada linha. Se os dois discordarem, a linha sobe com as duas opiniões, e quem responde pelo risco decide.

**O preço.** A versão saiu um dia e meio depois. A campanha rodou uma manhã com o aviso "em breve". Otto deixou passar uma linha que Rita teria estranhado, e ela a apontou com o próprio nome, como informação, sem mudar o estado. Bartira perguntou, na frente de outras pessoas, se riscos "não confiava mais em ninguém".

Rita respondeu: "Confio na Nádia. Eu é que ganho se passar. Hoje o seu lançamento está mais protegido do que ontem, porque ninguém vai poder dizer que eu fechei os olhos."

::: exercicio Quem não pode assinar
Escolha uma conferência real ou fictícia. Para três pessoas que poderiam julgar, escreva o que cada uma sabe, o que cada uma ganha se o resultado for positivo e o que terá de examinar mais tarde. Depois divida o trabalho e escreva a frase com que você pede para sair de uma das partes.
:::
::: solucao
Exemplo com um fornecedor de nuvem. Lena, que o escolheu, conhece o contrato e será elogiada se ele for bem: reúne as provas. Ravi, de outra área, conhece pouco e nada ganha: escreve o estado. Aldo audita em seis meses: não entra. A frase: "Fui eu que recomendei esse fornecedor, e o sucesso dele conta na minha avaliação. Mostro tudo o que sei, inclusive o que me preocupa. O veredito precisa ser de outra pessoa".

**Correção, de 0 a 5.** Trata o ganho como fato do cargo, sem acusar o caráter (1). Encontra ao menos um ganho que não é dinheiro (1). Vê o conflito de quem vai auditar depois (1). Separa juntar provas de dar o estado, sem perder o conhecimento (1). Diz o que a divisão custa (1).
:::

**Um degrau acima.** Quem é principal põe uma linha na folha antes de haver briga: "quem julga, e o que ganha se passar". Uma diretora olha para a tabela de metas. Bartira pediu metas comuns em nome da parceria, a diretora de riscos concordou, e nenhuma das duas perguntou quem sobraria para dizer não. A meta comum serve para quem constrói. Para quem confere, a meta certa é outra, e as duas podem escrevê-la ainda neste ciclo: os defeitos achados antes que os clientes os achem.

## Quando não conferir
Não confira o que se desfaz em minutos e não toca pessoas de fora. Não confira pela segunda vez com o mesmo método e a mesma pessoa. Não crie a verificação de uma regra que ninguém consegue justificar: conserte a regra. E não peça evidência que você não vai ler. A quarta é a mais difícil de cumprir, e a mais respeitosa com quem produz a prova.

# agora
## Para segunda-feira: uma folha em quarenta minutos
1. **Escolha uma versão que sai nesta semana.** Uma só. Escreva o número dela no alto.
2. **Copie os requisitos combinados.** Não invente novos hoje. Se não houver nenhum por escrito, pare aqui: a descoberta do dia é essa.
3. **Transforme cada um em uma frase que pode ser falsa.** "Dois envios do mesmo pedido geram uma conta."
4. **Para cada frase, escreva o que a derrubaria.** Se ninguém souber, a frase ainda está vaga.
5. **Preencha a evidência com o que existe.** Deixe em branco o que não existe. O branco é informação.
6. **Peça a outra pessoa que preencha a coluna de estado sozinha.** Compare com a sua. As linhas em que vocês discordam mostram regras mal escritas, e não equipes ruins.
7. **Escolha uma linha para tentar derrubar.** A de maior prejuízo, e não a mais rápida.

Nos primeiros meses, meça duas coisas: quantas linhas mudaram uma decisão, e quantas pessoas discordaram do estado. Se em três meses nenhuma decisão mudou, a folha virou carimbo, ou os requisitos são os errados.

## Frases para a conversa difícil
- Para a equipe cansada: "Eu acredito em você. Quero que alguém que não te conhece também consiga acreditar."
- Para quem tem pressa: "Dá para subir hoje com três linhas provadas e uma exceção assinada. Quem assina?"
- Para quem cobra tudo verde: "Uma folha toda verde me preocupa mais. O que tentamos derrubar?"
- Para quem quer renovar pela terceira vez: "O que mudou desde a última renovação? Se nada mudou, talvez a regra esteja errada. Vamos discutir a regra."

## Uma revisão de quinze minutos, do jeito que ela pode soar
O diálogo é fictício. Nádia trouxe a folha; Rita confere; Sônia assiste.

- **Rita:** Vou ler só o que não está conforme. Começo pela suspensão. O que falta?
- **Nádia:** O teste. Davi aperta às três da tarde, com 300 pedidos na fila de ensaio.
- **Rita:** Quem aperta às nove da noite?
- **Nádia:** O plantão. Hoje é a Lúcia, e ela não tem acesso. Achei isso agora, falando com você.
- **Rita:** Então o teste é com a Lúcia. E a regra gravada?
- **Nádia:** Não fica pronta. Peço exceção até 22 de janeiro, com anotação à mão.
- **Rita:** Quantas recusas por dia uma pessoa anota sem errar?
- **Nádia:** Tomé disse trinta.
- **Rita:** O limite é trinta. Com trinta e uma, suspendemos. Você escreve isso?
- **Sônia:** Uma pergunta. Das linhas conformes, qual vocês tentaram derrubar?
- **Nádia:** A do sistema central. Desligamos o central no meio da abertura.
- **Sônia:** Era o que eu queria ouvir.

Ninguém leu as linhas verdes em voz alta. O achado mais importante, o acesso de Lúcia, veio de uma pergunta sobre pessoas. E a exceção ganhou um número que alguém pode contar.

## Três cargos diante da mesma terceira ficha
A Juçara quer começar na segunda. O que cada cargo faz define se ela vira a terceira ficha ou a regra 12-A.

| | O que faz | O que pergunta | O que não faz pela outra |
|---|---|---|---|
| **Principal** (Iara, arquitetura) | Compara as três fichas, escreve a regra com quem vai cumpri-la, mantém a lista de nomes | "É mesmo a mesma exceção?" | Não aceita o risco no lugar de quem responde por ele |
| **Gerente** (Nádia, que lidera a equipe) | Diz quantas pessoas e quantos dias a regra custa, e o que atrasa | "Quem vai executar isto, e em que turno?" | Não aprova a própria exceção nem esconde o atraso |
| **Diretora** (Bartira, canais) | Escolhe entre a data da Juçara e a regra, e responde pela escolha | "O que os próximos vão poder pedir por causa disto?" | Não pede "só mais uma" em particular, nem escreve a regra |

```svg alt="Diretora, gerente e principal ligam-se à regra 12-A. Da regra sai uma seta para Lúcia, do turno da noite, que a cumpre" legenda="As três de cima estavam na primeira reunião. O ponto desce até quem não estava. A seta de volta é a que mudou o horário."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Quem decide e quem cumpre às 17h30</text><rect x="8" y="44" width="124" height="76" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(16 52)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="46" y="70" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">Diretora</text><text x="70" y="104" font-size="15" fill="#e6edf3" text-anchor="middle">escolhe a data</text><path d="M70 120V136" fill="none" stroke="#c084fc" stroke-width="2.5"/><rect x="138" y="44" width="124" height="76" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(146 52)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="176" y="70" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Gerente</text><text x="200" y="104" font-size="15" fill="#e6edf3" text-anchor="middle">diz o custo</text><path d="M200 120V136" fill="none" stroke="#34d399" stroke-width="2.5"/><rect x="268" y="44" width="124" height="76" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(276 52)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 20l10 0" /><path d="M6 6l6 -1l6 1" /><path d="M12 3l0 17" /><path d="M9 12l-3 -6l-3 6a3 3 0 0 0 6 0" /><path d="M21 12l-3 -6l-3 6a3 3 0 0 0 6 0" /></g><text x="306" y="70" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Principal</text><text x="330" y="104" font-size="15" fill="#e6edf3" text-anchor="middle">escreve a regra</text><path d="M330 120V136" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M70 136H330" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 136V146" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#a9b7c6" transform="translate(200 155) rotate(90)"/><rect x="110" y="156" width="180" height="40" rx="8" fill="#3a3214" stroke="#facc15" stroke-width="2"/><g transform="translate(122 164)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M5 8v-3a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2h-5" /><path d="M3 14a3 3 0 1 0 6 0a3 3 0 1 0 -6 0" /><path d="M4.5 17l-1.5 5l3 -1.5l3 1.5l-1.5 -5" /></g><text x="156" y="182" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">a regra 12-A</text><path d="M180 196V222" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#fb8b8b" transform="translate(180 231) rotate(90)"/><path d="M224 232V206" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M-9 -5L0 0L-9 5z" fill="#6aaeff" transform="translate(224 197) rotate(-90)"/><rect x="60" y="232" width="280" height="58" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(70 240)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="102" y="258" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">Lúcia, turno da noite</text><text x="102" y="280" font-size="15" fill="#e6edf3" text-anchor="start">cumpre; entra na 2ª reunião</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M180 196V230"/></circle></svg>
```

Bartira errou a primeira pergunta e acertou a segunda. Depois de ouvir Nádia, quis saber quantos parceiros estavam na fila. Eram quatro. Com esse número, três semanas deixaram de parecer caras. **A diretora não precisava entender de arquivo. Precisava saber que a escolha não era sobre a Juçara.**

O nome que falta na tabela é o de Lúcia. Ela não decide a regra, e é quem a cumpre às 17h30. Convide o turno que vai executar antes de escrever o horário.

## O que o assistente de IA acha nas fichas, e o que ele não pode concluir
Comparar fichas é um bom trabalho para um assistente de IA: são muitas, parecidas e chatas. Concluir que duas são iguais continua sendo de uma pessoa.

| O assistente | A pessoa | Como se confere |
|---|---|---|
| Agrupa as exceções abertas pela regra que furam | Decide quais são mesmo iguais, pelo motivo e pela proteção | Abra duas fichas de cada grupo e leia o motivo inteiro |
| Marca a parte 3 vazia ou com frase genérica | Pede a proteção de verdade, ou recusa | Pergunte a quem executa se ela existe |
| Rascunha a regra nova e os casos que deveriam falhar | Escolhe os casos, inclui um que doeu e assina | Rode a cópia estragada: o teste reclamou? |
| Procura, nos documentos, o que a regra nova tornou falso | Corrige ou marca com a data | Três documentos ao acaso, fora da lista dele |

Dois cuidados. Peça ao assistente que **nunca** altere a lista de nomes: "faça o teste passar" tem um caminho curto, e ele passa por ali. E desconfie da semelhança. No nosso caso, um programa que comparasse textos juntaria Lume, Cais e Juçara, porque as três diziam "arquivo diário". A diferença que decidia estava em uma linha que a Cais preferiu não destacar.

## A semana que vem, em 135 minutos
```svg alt="Um caminho com cinco paradas: segunda 25 minutos, terça 20, quarta 30, quinta 45 e sexta 15" legenda="O tamanho do círculo é o tempo. A parada maior é a única em que se quebra alguma coisa, sempre em uma cópia."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">135 minutos, em cinco paradas</text><path d="M46 150L126 96L206 150L292 96L362 150" fill="none" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="6 5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="8s" repeatCount="indefinite" path="M46 150L126 96L206 150L292 96L362 150"/></circle><circle cx="46" cy="150" r="22.5" fill="#6aaeff"/><text x="46" y="156" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">25</text><text x="46" y="192.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">seg</text><circle cx="126" cy="96" r="20.4" fill="#fb8b8b"/><text x="126" y="102" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">20</text><text x="126" y="67.6" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">ter</text><circle cx="206" cy="150" r="24.6" fill="#facc15"/><text x="206" y="156" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">30</text><text x="206" y="194.6" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">qua</text><circle cx="292" cy="96" r="30.9" fill="#34d399"/><text x="292" y="102" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">45</text><text x="292" y="57.1" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">qui</text><circle cx="362" cy="150" r="18.3" fill="#c084fc"/><text x="362" y="156" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">15</text><text x="362" y="188.3" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">sex</text><g transform="translate(14 216)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="46" y="234" font-size="15" fill="#e6edf3" text-anchor="start">seg · juntar</text><g transform="translate(206 216)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="238" y="234" font-size="15" fill="#e6edf3" text-anchor="start">ter · a parte 3</text><g transform="translate(14 246)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 20l10 0" /><path d="M6 6l6 -1l6 1" /><path d="M12 3l0 17" /><path d="M9 12l-3 -6l-3 6a3 3 0 0 0 6 0" /><path d="M21 12l-3 -6l-3 6a3 3 0 0 0 6 0" /></g><text x="46" y="264" font-size="15" fill="#e6edf3" text-anchor="start">qua · achar iguais</text><g transform="translate(206 246)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="238" y="264" font-size="15" fill="#e6edf3" text-anchor="start">qui · estragar a cópia</text><g transform="translate(14 276)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16.555 3.843l3.602 3.602a2.877 2.877 0 0 1 0 4.069l-2.643 2.643a2.877 2.877 0 0 1 -4.069 0l-.301 -.301l-6.558 6.558a2 2 0 0 1 -1.239 .578l-.175 .008h-1.172a1 1 0 0 1 -.993 -.883l-.007 -.117v-1.172a2 2 0 0 1 .467 -1.284l.119 -.13l.414 -.414h2v-2h2v-2l2.144 -2.144l-.301 -.301a2.877 2.877 0 0 1 0 -4.069l2.643 -2.643a2.877 2.877 0 0 1 4.069 0" /><path d="M15 9h.01" /></g><text x="46" y="294" font-size="15" fill="#e6edf3" text-anchor="start">sex · quem muda</text></svg>
```

1. **Segunda, 25 minutos.** Junte as exceções abertas. Passe cada uma para as seis partes. Deixe em branco o que não souber.
2. **Terça, 20 minutos.** Conte as que têm a parte 3 vazia. Escolha a mais perigosa e pergunte a quem executa o que segura o risco hoje.
3. **Quarta, 30 minutos.** Procure duas iguais: mesma regra, mesmo motivo, mesma proteção. Se achar, marque a conversa sobre a regra.
4. **Quinta, 45 minutos.** Abra um teste que tem exceção. Ele libera nomes ou um tipo? Estrague uma cópia e veja se ele reclama.
5. **Sexta, 15 minutos.** Escreva quem pode mudar aquela lista, e avise as equipes.

::: exercicio Igual ou parecida?
Uma rede de hortas urbanas, fictícia, tem a regra 4: "toda horta mede a água por sensor". Três pedem exceção. A do Morro não tem energia no terreno e anota o medidor à mão duas vezes por dia. A da Praça tem energia; o sensor quebrou e ninguém pediu outro. A da Vila também não tem energia, anota à mão, e uma pessoa da associação confere aos sábados. (a) Quais são iguais? (b) Escreva a regra para elas em duas frases. (c) O que o teste automático deve recusar? Dê dois casos. (d) O que a gerente das hortas faz com a da Praça?
:::
::: solucao
(a) Morro e Vila têm a mesma regra e o mesmo motivo. A proteção ainda é diferente: só a Vila tem conferência. São iguais **se** o Morro passar a ter a mesma. (b) "Horta sem energia no terreno anota o medidor duas vezes por dia, e outra pessoa confere uma vez por semana. Vale para Morro e Vila, citadas pelo nome, até a energia chegar." (c) Uma horta fora da lista sem sensor; o Morro com uma semana sem conferência. (d) A da Praça não é exceção à regra: é um conserto que ninguém pediu. Ela compra o sensor, e dá uma ficha com fim de duas semanas, com anotação à mão até lá.

**Correção, de 0 a 5.** Usa motivo e proteção para comparar, e não a aparência (1). Percebe que falta proteção no Morro (1). A regra cita nomes e o fato que a encerra (1). Os dois casos falham por motivos diferentes (1). Trata a Praça sem culpar ninguém e com prazo (1).
:::

## Exercícios
::: exercicio 1. Ache o lugar vazio
Diga qual dos cinco lugares falta em cada frase. (a) "O módulo de cadastro está conforme, testamos ontem." (b) "A versão 3.1 atende à política de dados, segundo o relatório." (c) "Rita aprovou a versão 3.1 contra a regra de maio, com base em 80 consultas."
:::

::: solucao
(a) Faltam a versão, a regra e quem julgou. "Ontem" é data, e não objeto. (b) Falta a evidência: "o relatório" é onde ela estaria, e a frase não diz o que foi observado. Falta também o texto da regra com data, e quem concluiu. (c) É a melhor das três. Falta a validade: o que faria a aprovação cair. Também cabe perguntar se 80 consultas foram sorteadas ou escolhidas.
:::

::: exercicio 2. Oitenta telas
O banco tem 80 telas que mostram saldo. Você suspeita que quatro leiam de cópia. (a) Com 20 telas sorteadas, qual a chance de não topar com nenhuma das quatro? (b) Quantas são precisas para essa chance cair a 5%? (c) A diretoria diz que uma tela errada já é inaceitável. O que muda?
:::

::: solucao
(a) $\binom{76}{20} / \binom{80}{20} \approx 31\%$. (b) Quarenta e duas, mais da metade. (c) Muda o método. Para uma única tela, a chance de escapar com $n$ sorteadas é $(80-n)/80$, e chegar a 5% exige 76 das 80. Olhe todas, ou bloqueie o acesso à cópia e veja o que quebra. A segunda opção prova mais, porque pega também a tela que ninguém pôs na lista.
:::

::: exercicio 3. A quinta rodada
No exemplo das rodadas de teste, a equipe propõe uma quinta, igual às quatro anteriores. (a) Quanto ela vale? (b) E se, em vez disso, chamarem uma pessoa de fora, com outros dados, que custa 9 mil e acharia o defeito em 80% dos casos? Suponha que o olhar dela seja independente. (c) A partir de que prejuízo essa pessoa se paga?
:::

::: solucao
(a) A suspeita é de 0,636%. Vale $0{,}00636 \times 0{,}6 \times 500 \approx 1{,}9$ mil, e custa 4 mil. Não compensa. (b) Vale $0{,}00636 \times 0{,}8 \times 500 \approx 2{,}5$ mil, menos que 9 mil. Também não. (c) $9 / (0{,}00636 \times 0{,}8) \approx 1.770$ mil, ou 1,8 milhão de reais.

A resposta completa desconfia da premissa. As quatro rodadas só baixaram a suspeita para 0,6% se foram mesmo independentes. Se eram a mesma rodada repetida, a suspeita continua em 9,1%, e a pessoa de fora vale $0{,}091 \times 0{,}8 \times 500 \approx 36$ mil. **O valor do olhar novo depende de quanto o velho era repetido.**
:::

::: exercicio 4. Quarenta requisitos, vinte e duas versões
Uma equipe publica todo dia útil, 22 vezes por mês. Tem 40 requisitos, e cada verificação manual leva meia hora. (a) Quantas horas por mês custa repetir tudo a cada versão? (b) Cada versão toca, em média, quatro requisitos, e a equipe quer repetir sempre os cinco mais graves. Quantas horas agora? (c) Que risco novo apareceu?
:::

::: solucao
(a) $40 \times 0{,}5 \times 22 = 440$ horas, quase três pessoas em tempo integral. (b) $(4 + 5) \times 0{,}5 \times 22 = 99$ horas, supondo que os grupos não se sobreponham. (c) O sistema passou a depender de alguém dizer corretamente o que a versão tocou. O erro dessa lista não aparece na folha. Um remédio barato é sortear, por semana, três requisitos declarados "não tocados" e verificá-los mesmo assim. Se algum falhar, a lista é que não merece confiança.
:::

::: exercicio 5. Quando a tolerância zero erra o alvo
Mostre que, com amostra de $n$ itens e nenhum defeito tolerado, a chance de recusar um trabalho com taxa de defeito $p$ é $1-(1-p)^n$, e que essa chance cresce com $n$ para qualquer $p > 0$. Depois explique por que isso torna perigosa a frase "vamos aumentar a amostra e manter tolerância zero, por segurança".
:::

::: solucao
Aceita-se só se os $n$ itens forem bons. Com itens independentes, a chance é $(1-p)^n$, e recusar é o complemento. Como $0 < 1-p < 1$, a potência diminui quando $n$ cresce, e a recusa cresce para qualquer $p > 0$, inclusive os aceitáveis.

Com $p = 1\%$, 22 itens recusam 20% dos trabalhos bons; 100 itens recusam 63%. Aumentar a amostra sem mexer na tolerância aproxima a regra de "nenhum defeito no mundo". Se essa é a exigência verdadeira, diga isso e pague por ela. Se não é, aumente $n$ **e** $c$ juntos, como na tabela dos planos.
:::

## Uma questão de qualificação: três dossiês e uma assinatura
::: exercicio 6. O que você assina na sexta-feira
Você responde pela arquitetura do Alameda. Três equipes pedem liberação. Só há tempo para examinar uma a fundo hoje.

- **Equipe Pagar.** Folha com 38 linhas, todas conformes. Vinte e nove trazem a mesma frase: "validado em ambiente de testes". A equipe nunca teve um incidente. A versão muda a forma de calcular juros por atraso.
- **Equipe Avisos.** Folha com 12 linhas: oito conformes, três sem evidência, uma não conforme (o aviso não chega a quem desativou notificações). Pede exceção de 30 dias. É a terceira renovação do mesmo item.
- **Equipe Abrir.** Folha com 15 linhas: 14 conformes e uma prova de outra versão. O limite de tempo de resposta, que era de 2 segundos, aparece como 4 segundos, sem data. O teste mediu 3,1.

Decida, para cada uma, o que assina, o que recusa e o que pergunta. Diga qual examina a fundo e por quê. Há mais de uma resposta defensável.
:::

::: solucao
**Uma resposta defensável.** Examinar a **Pagar**. É a folha mais bonita e a de maior dano possível: juros errados atingem muita gente, em dinheiro. A frase repetida em 29 linhas é o sinal que a revisão do Nimrod ensina a procurar. O histórico limpo não fala da mudança de agora. Peço três linhas ao acaso, com a evidência aberta na minha frente, mais o caso de juros calculado à mão por outra pessoa. Se as três se sustentarem, assino. Se uma cair, a folha inteira volta.

**Avisos.** Libero as oito. Para as três sem evidência, pergunto se cabem em testes hoje; se não, elas saem desta versão. Recuso a terceira renovação *do jeito que veio*. Três pedidos iguais indicam regra errada ou correção que ninguém vai fazer. Peço uma reunião sobre a regra: a pessoa que desativou as notificações quer mesmo recebê-lo? Se o aviso for obrigatório, o canal precisa ser outro.

**Abrir.** O número 3,1 passa em 4 e não passa em 2. Antes de discutir desempenho, quero saber quem mudou o limite, quando e por quê. Se a mudança veio antes da medida, com motivo, assino depois de refazer a prova antiga. Se veio depois, vale o limite de 2, e a equipe pede exceção.

**Outra resposta defensável** examina a Abrir, com o argumento de que régua mexida contamina todas as decisões futuras, enquanto o cálculo de juros pode ser corrigido e devolvido. Quem escolher esse caminho precisa dizer quem devolve o dinheiro, e em quanto tempo.

**Critérios de correção.** Peso alto: separar dano possível de aparência da folha; notar a frase repetida, a renovação e a régua sem data; dar a cada caso um destino e um nome. Peso médio: propor prova que possa falhar; tratar a regra como suspeita na Avisos. Perde pontos quem premia a folha verde, quem pune a Avisos por ter sido honesta e quem pede "mais documentação" sem dizer qual decisão ela mudaria.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Escrever o "não" de cada regra aumenta a concordância entre avaliadoras?

**Desenho.** Escolha oito princípios de uma organização e quatro documentos de projeto. Reescreva quatro princípios com a tabela da parte "Linha a linha" e deixe quatro como estão; em metade das duplas, troque os conjuntos. Convide doze pessoas, em seis duplas, que avaliam sem conversar.

**Medida.** Concordância por princípio, com o kappa e também com a porcentagem simples, porque o kappa fica instável com poucas notas. Tempo gasto. Quantos princípios cada pessoa disse não conseguir avaliar.

**Ameaças à validade.** Quem reescreve conhece os documentos e pode escrever a regra para eles: peça a reescrita a quem não os viu. As duplas aprendem de um documento para outro: sorteie a ordem. Concordar não é acertar: duas pessoas podem errar juntas. Para isso, inclua dois desvios plantados e conte quem os achou.

**O que já seria uma contribuição.** Repetir o teste de 2012 com mais de uma dupla, em outra organização, e publicar também se nada mudar.

# lembrar
## O que está firme, o que foi medido e o que é escolha
**É conta, e não muda com a opinião.** A chance de uma amostra não achar desvios, o preço da tolerância zero, a perda de valor da segunda prova quando ela repete a primeira. O que pode estar errado são os números que entram.

**Foi medido, com limites.** Avaliar projetos anda junto com conformidade maior, em opiniões de 293 pessoas na Holanda. Regras mais conferíveis elevaram a concordância entre dois avaliadores. Inspeção com sorteio e consequência reduziu acidentes na Califórnia e corrupção no Brasil. O selo, na média, não distinguiu instalações.

**É juízo desta aula.** A definição com cinco lugares, o quadro de destinos, a separação entre desvio, exceção e mudança de regra. Troque-os se achar melhores.

## A máquina deveria conferir tudo?
Há dois lados com bons argumentos.

De um lado, quem escreve verificações automáticas diz que a conferência manual chega tarde, cansa e varia com a pessoa. O que roda a cada versão não esquece. É a posição de [aula:fitness], e nela a prova quase nunca envelhece, porque é refeita sozinha.

Do outro, Foorthuis desconfiava de que os princípios que mais importam são abstratos demais para uma máquina, e de que o verificável tende a ser o secundário [@foorthuis2012, p. 109]. Um estudo alemão com 17 arquitetas e arquitetos de software chegou perto disso por outro caminho. As pessoas entrevistadas se concentravam nas decisões grandes, de estilo e estrutura, e deixavam as pequenas com as equipes [@schroder2018, p. 13-14]. Ferramentas são boas nas pequenas.

Leo Pruijt mediu o quanto. Em sua tese, na mesma universidade de Foorthuis, testou oito ferramentas que conferem se o código segue a arquitetura desenhada. Todas ajudavam. Nenhuma tratava, juntas, as três formas mais comuns de organizar um sistema, e regras compostas precisavam ser quebradas em pedaços sem ligação entre si [@pruijt2015, p. 41]. São ferramentas de 2015 ou antes, e o achado envelhece. O alerta fica: a regra que a máquina confere pode ser uma versão menor da que a arquiteta escreveu.

A disputa mudou desde então, porque programas que leem linguagem natural passaram a dar parecer sobre documentos. Isso não a encerra. Um parecer automático também precisa dos cinco lugares, e o "quem julgou" fica mais difícil de preencher: uma máquina não responde por nada. A sugestão da aula é usá-la para **procurar**, por exemplo frases repetidas, linhas sem data ou limite alterado, e manter a conclusão com uma pessoa que assina.

## Perguntas em aberto, e como atacar cada uma
**A conferência causa conformidade, ou organizações sérias fazem as duas coisas?** Método: sortear, entre projetos parecidos, quais recebem avaliação completa e quais recebem uma leve. Dado: desvios achados por equipe de fora seis meses depois. Ameaça: projetos conversam, e o grupo leve se prepara como se fosse completo.

**Por que a aprovação formal aparece com efeito negativo?** Os autores sugeriram burocracia e acomodação. Método: acompanhar organizações que passaram a aprovar, ou deixaram de aprovar, e entrevistar equipes antes e depois. Ameaça: quem formaliza costuma fazê-lo porque algo já ia mal.

**Quanto dura uma prova?** O 10% por versão desta aula foi inventado. Método: pegar um ano de versões, repetir testes antigos e contar quantos deixaram de valer, por tipo de requisito. O dado existe em qualquer empresa que guarda versões. Não encontramos esse estudo publicado na busca que fizemos.

## O que faria esta aula mudar de conselho
Se um ensaio com sorteio mostrasse que projetos avaliados e não avaliados terminam com os mesmos desvios, o conselho principal cairia, e o dinheiro iria para ajuda às equipes. Se um estudo mostrasse concordância alta entre avaliadoras com regras abstratas, a reescrita com o "não" perderia o sentido. E se o custo de refazer todas as provas chegar perto de zero, a discussão sobre amostra e validade ficará para os requisitos que só pessoas julgam.

## Para levar
- Uma afirmação de conformidade tem cinco lugares. O vazio mais comum é "quem julgou, e com que critério".
- Escreva a régua antes da medida, e guarde a data das duas.
- Pergunte quanto a próxima verificação pode mudar. Às vezes são quatro; às vezes, nenhuma.
- Outra pessoa vale mais que outra vez.
- Exceção tem dono, alcance, fim e o que acontece se vencer. Cinco pedidos iguais são uma notícia sobre a regra.
- Uma folha com uma linha vermelha verdadeira vale mais que uma toda verde que ninguém tentou derrubar.
