# ideia
## Um corte são três escolhas com um nome só
A primeira passada comparou domínio, grupo e percentual. Um grupo, aqui, é qualquer conjunto de pessoas escolhido por uma característica; "coorte" é outro nome para ele. Em uma reunião, as três palavras costumam disputar a mesma vaga: "vamos por região ou por percentual?". Elas não disputam. Cada uma responde a uma pergunta diferente, e toda migração responde às três, mesmo quando ninguém percebe.

Pense em cada pedido que chega como um par: **quem** pede e **o que** pede. O cartão 17 consulta o saldo. O cartão 17 compra crédito. O cartão 903 consulta o saldo. Um corte é uma regra que olha para esse par e diz "novo" ou "antigo".

::: definicao Corte
Seja $C$ o conjunto de quem usa o sistema e $F$ o conjunto do que se pode fazer nele. Um **corte** é uma parte $N \subseteq C \times F$: os pares atendidos pelo sistema novo. Um **plano** é uma sequência de cortes $N_1, N_2, \dots, N_k$ que termina em $C \times F$. O plano é **crescente** quando $N_i \subseteq N_{i+1}$: ninguém que já mudou volta sem que alguém decida.
:::

Agora os três nomes ficam precisos.

- **Domínio** escolhe em $F$. Todo mundo muda, em uma parte das funções: $N = C \times F'$.
- **Grupo** escolhe em $C$ por uma característica: região, agência, tipo de contrato, vínculo com a empresa. $N = C' \times F$.
- **Percentual** também escolhe em $C$, e a característica é um número sem significado, tirado do código da pessoa.

O percentual, então, é um grupo. A diferença está em *como* o grupo foi formado, e ela muda tudo o que vem depois. Uma região reúne gente parecida entre si e diferente do resto. Um sorteio reúne gente parecida com o resto. A primeira contém o estrago. O segundo ensina o que vai acontecer com todos. **Nenhum corte faz bem as duas coisas ao mesmo tempo**, e esta aula é, em boa parte, sobre esse conflito.

```svg alt="Três quadros iguais, com pessoas nas linhas e funções nas colunas. No domínio, uma coluna inteira está pintada; no grupo, duas linhas vizinhas; no percentual, duas linhas espalhadas" legenda="Cada linha é uma pessoa, cada coluna é uma função, e o verde foi para o sistema novo. A área pintada é parecida nos três. A forma muda, e é ela que decide o que dá para provar."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">linhas: pessoas; colunas: funções</text><rect x="24" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="40" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="59" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="78" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="97" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="116" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="135" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="154" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="173" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><text x="73" y="214" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Domínio</text><text x="73" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">uma função</text><rect x="150" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="175" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="200" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="225" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="150" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="175" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="200" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="225" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="150" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="175" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="200" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="225" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="150" y="97" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="175" y="97" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="200" y="97" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="225" y="97" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="150" y="116" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="175" y="116" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="200" y="116" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="225" y="116" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="150" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="175" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="200" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="225" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="150" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="175" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="200" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="225" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="150" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="175" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="200" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="225" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><text x="199" y="214" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Grupo</text><text x="199" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">gente parecida</text><rect x="276" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="301" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="326" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="351" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="276" y="59" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="301" y="59" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="326" y="59" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="351" y="59" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="276" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="301" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="326" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="351" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="276" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="301" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="326" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="351" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="276" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="301" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="326" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="351" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="276" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="301" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="326" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="351" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="276" y="154" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="301" y="154" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="326" y="154" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="351" y="154" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="276" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="301" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="326" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="351" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><text x="325" y="214" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Percentual</text><text x="325" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">gente variada</text></svg>
```

## O que cada forma permite provar
Provar, aqui, quer dizer responder com dados a uma pergunta que alguém fez antes. As perguntas são quatro.

| Pergunta | Domínio | Grupo | Percentual sorteado |
|---|---|---|---|
| Esta função está certa? | Sim, com todos os tipos de cliente | Sim, para os clientes do grupo | Sim, na proporção em que os casos aparecem |
| A pessoa consegue fazer tudo do começo ao fim? | Não; ela atravessa os dois sistemas | Sim | Sim |
| O resto do público vai ter o mesmo resultado? | Para esta função, sim | Não se sabe | Sim, com a margem da amostra |
| Aguenta a carga total? | Só a desta função | Não | Não, até chegar perto de 100% |

A última linha surpreende. Um percentual pequeno e bem sorteado prova muito sobre as pessoas e quase nada sobre o volume. Cinco por cento dos cartões fazem cinco por cento da carga. O defeito que nasce quando todos chegam juntos espera, intacto, a última onda. A parte "Quebre de propósito" traz um banco que descobriu isso com 5,2 milhões de clientes.

A segunda linha pesa contra o domínio. Quem cortou só a consulta de saldo provou a consulta, e deixou cada pessoa com um pé em cada sistema. Entre os motivos que o banco inglês TSB deu para não migrar em etapas está este: dividindo por produto ou por código de agência, o cliente perderia a visão única dos seus produtos [@pra2022, p. 23]. O motivo é real. O que se fez com ele é outra história.

## O que cada forma permite desfazer
A volta também tem três formatos.

**No domínio**, volta-se uma função para todos. É rápido decidir, porque a função tem nome, e o alcance é o público inteiro. Se a função grava dados, eles precisam voltar junto; a conta dessa volta está em [aula:reversivel].

**No grupo**, volta-se um lugar. Dá para telefonar para a agência, avisar, mandar alguém. Em troca, as pessoas do grupo sentem a ida e a volta, e são sempre as mesmas.

**No percentual**, volta-se um número. É a volta mais rápida de executar e a mais difícil de explicar: ninguém sabe dizer, sem consultar a regra, se dona Celeste estava dentro. Quando ela liga para reclamar, quem atende precisa ver isso na tela. Um corte por percentual sem essa informação no atendimento joga a confusão no colo de quem ligou.

Um cuidado vale para os três. **Baixar o percentual para de ferir, e não cura.** Quem recebeu saldo errado continua com ele até alguém corrigir. O plano precisa da lista de quem esteve no novo, com data e hora de entrada e saída. Sem essa lista, a equipe conhece o tamanho do dano e não conhece o endereço.

## De onde veio a ideia de mudar aos poucos
Três áreas chegaram a ela por caminhos separados, e cada uma guardou um pedaço.

**A medicina e a saúde pública** precisavam avaliar programas que não dá para sortear pessoa a pessoa. A saída foi sortear a *ordem* em que os lugares recebem o programa, até que todos recebam. O desenho se chama **cunha em degraus**, porque a tabela de lugares por mês fica com esse formato. Michael Hussey e James Hughes publicaram em 2007 a referência usada para desenhar e analisar esses estudos [@hussey2007]. A saúde guardou a pergunta "como eu sei que foi o programa, e não o tempo passando?".

**A operação de software** herdou a imagem dos canários levados às minas de carvão: a ave sentia o gás antes das pessoas. O manual do Google define a prática como expor uma parte pequena e por tempo limitado, comparar com o resto e só então seguir [@srecanario]. Ela guardou a pergunta "quanto estrago cabe antes de alguém notar?". A imagem é boa e incômoda: o canário não escolheu estar ali. Voltaremos a isso.

**O governo** faz isso há décadas com obrigações e serviços, muitas vezes sem chamar de experimento. O Brasil trocou o voto em papel pela urna eletrônica por tamanho de município. Trocou a prestação de contas das empresas por faturamento. Ligou o Pix para uma amostra de clientes antes de ligar para o país. Esses três casos aparecem adiante, e em cada um a forma do corte decidiu o que se pôde aprender.

As três tradições se leem pouco. Quem programa redescobre problemas que a epidemiologia estuda há décadas. Quem avalia política pública raramente pensa em botão de volta.

## Vizinhas que dividem o assunto
**As estratégias de implantação**, como canário e azul-verde, dizem como pôr uma versão no ar. Estão em [aula:canario]. Esta aula serve para uma troca de *sistema*, que dura meses e carrega dados.

**A execução em sombra** compara sem que ninguém receba a resposta nova; veja [aula:sombra]. Ela vem antes do corte e responde a outra dúvida: as respostas são iguais?

**A ordem das jornadas** é um corte por domínio visto de perto, e tem aula própria: [aula:primeirajornada].

**O ponto sem retorno** é o momento em que baixar o percentual deixa de funcionar. Fica em [aula:corte]. **Quem manda no dado** em cada fase fica em [aula:fonteverdade].

Aqui a pergunta é uma só: *quem vai antes, quantos vão, e o que isso nos deixa saber?*

# imagine
O coral acerta em três pontos. Trocar por naipe contém o erro. Trocar por naipe também esconde o que os outros naipes vão sentir. E a divisão precisa ser estável, porque ninguém canta metade de cada arranjo.

A imagem esconde três coisas, e todas pesam em uma migração de verdade.

**No coral, todos se ouvem.** O regente percebe o erro no primeiro compasso. Em um sistema, o erro de uma pessoa entre vinte pode demorar dias para virar um número que alguém olha. A distância entre o erro e o aviso é o que mais custa, e a parte "Veja rodar" faz essa conta.

**No coral, cada um canta a própria parte.** Clientes não são independentes assim. Um cartão de família tem quatro donos. Uma transferência tem duas pontas. Se uma ponta está no sistema novo e a outra no antigo, o corte passou *por dentro* de uma operação. A parte "Linha a linha" mostra como descobrir por onde dá para cortar.

**No coral, os cantores sabem que é um ensaio.** O cliente da primeira onda em geral não sabe. Ele descobre quando o ônibus não aceita o cartão, às seis da manhã. A escolha de quem ensaia com público pagante é uma escolha sobre pessoas, e merece uma regra que se possa dizer em voz alta.

# preveja
## Quatro palpites que atrapalham a escolha do corte
**"Cinco por cento é pouca gente."** Cinco por cento é uma fração, e dano se conta em pessoas. Em 120 mil cooperados, são 6 mil. Para cada um deles, a exposição não foi de 5%: foi de 100%. A fração descreve o risco de quem decide. O número inteiro descreve o de quem usa.

**"Se 5% passou, 100% passa."** A frase supõe que o resto se parece com os 5% e que a única coisa que muda é a quantidade. A primeira parte só vale com sorteio. A segunda quase nunca vale por completo: filas, travas e limites aparecem com volume.

**"Vamos começar pelos casos simples."** Parece prudência. É também uma decisão de medir a parte errada. O governo britânico fez isso com o Universal Credit, o benefício que substituiu outros seis. A partir de 2013, os primeiros a entrar foram, em sua maioria, adultos solteiros, sem filhos, sem trabalho e sem custo de moradia: os pedidos de manejo mais simples [@nao2018, item 1.9]. Uma avaliação inicial mostrou que quem estava no benefício novo tinha chance quatro pontos percentuais maior de achar trabalho nos seis primeiros meses. O escritório nacional de auditoria leu o resultado e respondeu que não se sabe se ele vale para o programa inteiro: aquelas agências atendiam gente com necessidades relativamente simples e tinham mais recursos por pessoa [@nao2018, p. 9].

O tamanho da diferença apareceu depois. Em dezembro de 2017, 91% dos pedidos só com a parcela básica foram pagos inteiros e no prazo. Com auxílio para moradia, 76%. Com auxílio para creche, 68% [@nao2018, figura 11]. São dados do serviço que veio em seguida, e não do primeiro, então a comparação ilustra e não mede o erro do piloto. Ela mostra que "simples" e "completo" eram dois sistemas do ponto de vista de quem esperava o dinheiro.

**"Funcionário é o grupo ideal para começar."** É ótimo para uma coisa: relatar. Conhece o produto, tem a quem escrever e perdoa. É péssimo para representar. O funcionário do banco tem conta há anos, celular recente, senha em dia e um colega ao lado. Quem recuperou o acesso ontem, divide o aparelho com a filha ou usa o aplicativo na rua com sinal fraco não está na sala.

## Zero defeito no grupo errado não prova nada, por maior que seja o grupo
O último palpite merece uma conta. Suponha que o sistema novo falhe em 30% das vezes para quem paga por um representante autorizado, e nunca para os demais. Só 2% dos clientes usam representante. No conjunto, a falha é de $0{,}02 \times 0{,}30 = 0{,}6\%$.

Com 500 clientes **sorteados**, a chance de não ver nenhum caso é $(1-0{,}006)^{500} \approx 5\%$. O corte por sorteio acha o defeito em 95 de cada 100 tentativas.

Com 500 **funcionários**, nenhum deles representado por outra pessoa, a chance de não ver é de 100%. Com 5 mil funcionários, também. O tamanho não conserta a composição.

A medicina tem um nome para esse buraco. Luke Oakden-Rayner e colegas chamam de **estratificação escondida** o caso em que um conjunto traz subgrupos que ninguém rotulou, e o resultado médio, dominado pelos subgrupos grandes, esconde o desempenho ruim em um pequeno. Em sistemas que leem imagens médicas, eles encontraram diferenças de até 20% em subgrupos importantes para o cuidado [@oakden2019, p. 1]. O alerta deles sobre medicina serve aqui: o caso raro costuma ser o grave.

::: exemplo Antes de escolher, escreva quem não está
Para cada grupo candidato, complete a frase "neste grupo **não há** ninguém que...". Na Rota Sul, a garagem dos funcionários não tem ninguém que: use gratuidade de idoso; recarregue em dinheiro; divida o cartão; faça integração com outra empresa; viaje depois da meia-noite. São cinco linhas do plano da segunda onda, escritas em dois minutos.
:::

## O palpite sobre o próprio experimento
Há mais um erro de previsão, e é sobre as pessoas. Quem planeja imagina que o público aceita melhor um teste cuidadoso do que uma mudança imposta a todos. A pesquisa achou o contrário.

Michelle Meyer e colegas fizeram 16 estudos com 5.873 participantes. Descreviam uma decisão, como dar aos médicos uma lista de cuidados no crachá ou em um cartaz. As duas opções, sozinhas, eram bem aceitas. Sortear quem recebe qual, para descobrir a melhor, era considerado menos apropriado do que impor qualquer uma a todos [@meyer2019]. Um segundo grupo de estudos, com 1.955 pessoas, procurou uma explicação mais simples, a de que elas só estariam reagindo à opção de que gostam menos. Encontrou gente que aprovava as duas opções e ainda assim rejeitava o sorteio [@heck2020].

São cenários lidos em uma tela, na maior parte por participantes dos Estados Unidos, e não clientes de um banco no dia da troca. O achado ainda serve de aviso em duas direções. Quem conduz a mudança não deve concluir que o silêncio é consentimento. E quem critica o sorteio deve notar que a alternativa costuma ser impor a novidade a todos, sem saber se funciona.

# rodar
## Quantas pessoas o grupo precisa ter
A pergunta "5% ou 10%?" está mal feita. O que decide é quantas pessoas são necessárias para que um problema apareça, e isso depende do tamanho do problema. São três perguntas, com três contas.

**O defeito que nunca devia acontecer.** Saldo negativo onde é impossível, pagamento em dobro. Um caso já é alarme. Se o defeito atinge uma fração $d$ das pessoas, a chance de um grupo de $n$ não ver nenhum é $(1-d)^n$. Para que ela fique abaixo de 5%, é preciso

$$ n \ge \frac{\ln 0{,}05}{\ln(1-d)} \approx \frac{3}{d}. $$

Essa é a **regra de três** dos médicos, lembrada em um texto curto e muito citado [@eypasch1995]. Um defeito em cada 200 pessoas pede 598. A aula [aula:sombra] usa a mesma conta para comparações.

**O que já acontecia e piorou.** Falha de rede, senha errada, pagamento recusado: sempre há um pouco. Um caso não é alarme. É preciso comparar duas taxas, a do grupo novo e a do resto, e separar a piora do acaso. Se a taxa era $p_0$, se a piora que importa leva a $p_1$ e se uma parte $f$ das pessoas está no novo, o total de pessoas necessário é

$$ n = \frac{(z_a + z_b)^2}{(p_1 - p_0)^2} \left( \frac{p_1(1-p_1)}{f} + \frac{p_0(1-p_0)}{1-f} \right). $$

Os dois $z$ vêm de escolhas suas. O programa usa $z_a = 1{,}645$, que aceita 5% de alarme falso, e $z_b = 0{,}842$, que acha a piora em 80% das vezes em que ela existe. Os parênteses somam o ruído dos dois grupos. O menor manda: quando $f$ é pequeno, a primeira parcela domina.

```python rodar
from math import ceil

ALARME, PODER = 1.645, 0.842


def pessoas(antes, depois, parte):
    ruido = depois * (1 - depois) / parte
    ruido += antes * (1 - antes) / (1 - parte)
    total = (ALARME + PODER) ** 2 * ruido / (depois - antes) ** 2
    return ceil(total * parte), ceil(total)


print("de -> para    onda    no grupo      no total")
for antes, depois in ((0.01, 0.02), (0.01, 0.012), (0.001, 0.002)):
    for parte in (0.01, 0.05, 0.50):
        grupo, total = pessoas(antes, depois, parte)
        print(
            f"{antes:.1%} -> {depois:.1%} {parte:>5.0%} {grupo:>11,} {total:>13,}".replace(",", ".")
        )
```

Leia a coluna "no grupo" e depois compare os blocos. Dobrar de 1% para 2% aparece com cerca de 1.200 pessoas na onda, seja ela de 1% ou de 5%. Subir de 1% para 1,2% pede mais de 18 mil. **O que encarece a prova é a sutileza do defeito, e não o percentual.** Quando a mudança cai pela metade, o número de pessoas quadruplica.

A última coluna é a que derruba planos. Uma empresa com 100 mil clientes não consegue, com uma onda de 1%, ver uma taxa dobrar de 1% para 2%: precisaria de 121.848 pessoas ao todo. Ela tem duas saídas honestas. Aumenta a onda, ou admite que a primeira serve para pegar defeito grosso e não para comprovar qualidade.

**O que só atinge alguns.** Volte ao pagamento por representante. A conta vale dentro do subgrupo. Se 2% das pessoas o usam e a onda sorteada tem 6 mil, há cerca de 120 delas. Para um problema raro entre elas, é pouco. Quando um subgrupo importa, reserve vagas para ele em vez de esperar que o sorteio o traga em número suficiente.

::: limite O que estas contas supõem
Que cada pessoa conta uma vez e não influencia a outra. Que o tempo de observação alcança o defeito. Que a taxa de comparação é medida no mesmo período. E que alguém definiu "piora que importa" **antes** de olhar. As duas próximas partes tratam do que acontece quando as duas primeiras falham.
:::

## Dez garagens valem no máximo quinhentas pessoas
A Rota Sul pensa em cortar por garagem. Dez garagens, 500 cartões em cada uma: 5 mil cartões, um grupo que parece enorme. Quanto ele prova?

Pessoas da mesma garagem se parecem. Usam as mesmas linhas, as mesmas máquinas de recarga, o mesmo fiscal. Se uma máquina está ruim, todas sentem. Os dados repetem a mesma notícia muitas vezes. Os estatísticos medem essa semelhança com um número $\rho$, a **correlação dentro do grupo**: 0 quando as pessoas do grupo são tão diferentes entre si quanto quaisquer outras, 1 quando são iguais. A partir dele se calcula a **amostra efetiva**, o número de pessoas independentes que dariam a mesma informação [@killip2004]. Com $k$ grupos de $m$ pessoas:

$$ n_{ef} = \frac{k\,m}{1 + (m-1)\rho}. $$

::: teorema O teto do grupo
Se $\rho > 0$, a amostra efetiva de $k$ grupos é menor que $k/\rho$, por mais pessoas que haja em cada um.
:::

::: demonstracao
Como $0 < \rho \le 1$, temos $1 + (m-1)\rho = (1 - \rho) + m\rho \ge m\rho$. Logo $n_{ef} \le km/(m\rho) = k/\rho$. A igualdade exigiria $\rho = 1$; para $\rho < 1$ a desigualdade é estrita. Quando $m$ cresce, $n_{ef}$ se aproxima de $k/\rho$ e nunca chega.
:::

```python rodar
def valem(grupos, pessoas, semelhanca):
    inflacao = 1 + (pessoas - 1) * semelhanca
    return grupos * pessoas / inflacao


print("garagens  pessoas em cada  total  valem por")
for grupos, pessoas in ((1, 5000), (10, 500), (10, 5000), (100, 50)):
    v = valem(grupos, pessoas, 0.02)
    print(f"{grupos:>8} {pessoas:>16} {grupos * pessoas:>6} {v:>10.0f}")
```

Com $\rho = 0{,}02$, uma semelhança pequena, uma garagem de 5 mil pessoas vale 50. Dez garagens de 500 valem 455. Encher as dez até 5 mil cada multiplica o público exposto por dez e leva a prova de 455 para 495. **Para aprender mais, acrescente grupos, e não gente.** Cem grupos de 50 valem 2.525 com as mesmas 5 mil pessoas.

O valor de $\rho$ é um chute até ser medido. Calcule-o com os dados do sistema antigo: quanto a taxa de falha já varia entre garagens, hoje, sem mudança nenhuma?

A mesma conta aparece disfarçada em quem mede pedidos. Um passageiro faz seis consultas por dia. Seis mil consultas podem ser mil pessoas, e as seis de cada uma não são independentes. Zhenyu Zhao, Mandie Liu e Anirban Deb, da Uber, avisam que tratar observações da mesma pessoa como independentes aumenta os alarmes falsos, e corrigem isso no sistema de liberação gradual da empresa [@zhao2019, p. 4]. A regra prática cabe em uma linha: **conte na unidade em que você cortou**. Cortou por cartão, conte cartões.

## Olhar todo dia muda a conta
A equipe abre o painel toda manhã. No oitavo dia a diferença passou do limite, e alguém grita. Quantas vezes isso acontece sem defeito nenhum?

```python rodar
import random


def alarmes_falsos(olhadas, limite, rodadas=3000):
    sorte = random.Random(15)
    falsos = 0
    for _ in range(rodadas):
        soma = 0.0
        for dia in range(1, olhadas + 1):
            soma += sorte.gauss(0, 1)
            if soma / dia**0.5 > limite:
                falsos += 1
                break
    return falsos / rodadas


print("olhadas  limite 1,645  limite 3,09")
for olhadas in (1, 5, 20, 50):
    comum = alarmes_falsos(olhadas, 1.645)
    alto = alarmes_falsos(olhadas, 3.09)
    print(f"{olhadas:>7} {comum:>12.1%} {alto:>12.1%}")
```

A primeira linha confere: com uma olhada, o alarme falso fica perto dos 5% prometidos. Com 20 olhadas no mesmo limite, passa de um em cada cinco. Ninguém trapaceou. Cada olhada é um bilhete novo na loteria do acaso. Ramesh Johari, Leo Pekelis e David Walsh mostraram que, com 10 mil observações, essa espiada contínua pode multiplicar por cinco o alarme falso, e propuseram medidas que continuam válidas quando quer que se olhe [@johari2019, p. 3].

Em uma migração, parar de olhar não é opção: o objetivo é ver o estrago cedo. As saídas são duas. A simples é exigir mais de cada olhada, como na coluna da direita, em que o limite de 3,09 mantém o alarme falso perto de 1% mesmo com 50 olhadas. O preço é demorar mais a ver uma piora pequena. A outra é usar um teste **sequencial**, feito para ser consultado a cada dado. Michael Lindon, Chris Sanden e Vaché Shirikian relatam um caso da Netflix em que um teste assim apontou uma queda no início das reproduções em cerca de 11 segundos [@lindon2022, p. 8]. Era um defeito grosso, com muito tráfego, contado por quem construiu a ferramenta. Não espere 11 segundos na cooperativa.

O custo de errar aqui é assimétrico, e isso muda a escolha. Um alarme falso custa uma volta e uma tarde de investigação. Um defeito não visto custa pessoas. Para as primeiras ondas, aceite alarme falso. Para declarar "pronto", exija mais.

## Uma onda menor protege de uma coisa só: a demora
Todo mundo diz que a onda pequena reduz o dano. A conta mostra em que condição.

Suponha que chegam $\lambda$ pessoas por dia, que a onda leva uma parte $f$ delas ao novo e que o defeito atinge uma parte $d$. O ritmo de feridos é $r = f\lambda d$ por dia. O painel precisa de $c$ casos para disparar. Depois do disparo, passam $D$ dias até a volta terminar: alguém acorda, confere, decide, executa.

::: teorema O dano tem uma parte que a onda não muda
O número esperado de pessoas atingidas é $c + f\lambda d\,D$, e o tempo até o disparo é $c/(f\lambda d)$. Se cada dia de espera custa $w$ e cada pessoa atingida custa $h$, a onda que minimiza o custo total é
$$ f^* = \frac{1}{\lambda d}\sqrt{\frac{w\,c}{h\,D}}, $$
limitada a 100%.
:::

::: demonstracao
O disparo vem no $c$-ésimo caso; até ele há $c$ feridos, seja qual for o ritmo, e passam em média $c/r$ dias. Durante $D$, o ritmo continua e acrescenta $rD$. A soma é $c + rD$.

O custo é $K(r) = w\,c/r + h\,(c + rD)$. A derivada $-wc/r^2 + hD$ se anula em $r^* = \sqrt{wc/(hD)}$. Antes dele é negativa, depois é positiva, então ali está o mínimo. Dividindo por $\lambda d$, sai $f^*$. Se o resultado passar de 1, o custo cai em todo o intervalo permitido, e o melhor é $f = 1$.
:::

```python rodar
def onda(parte, por_dia=20000, defeito=0.01, sinais=30, demora=0.25):
    ritmo = parte * por_dia * defeito
    dias = sinais / ritmo
    feridas = sinais + ritmo * demora
    return dias, feridas


print("onda   dias até o alarme   pessoas atingidas")
for parte in (0.01, 0.05, 0.25, 1.0):
    dias, feridas = onda(parte)
    print(f"{parte:>4.0%} {dias:>16.2f} {feridas:>18.1f}")
```

De 1% para 100%, o público exposto cresce cem vezes. As pessoas atingidas vão de 30 para 80. As primeiras 30 são o **preço do alarme**, e nenhuma onda o reduz: o painel só enxerga depois que elas sofrem. O que a onda controla é o que acontece durante a demora.

```svg alt="Quatro barras para ondas de 1%, 5%, 25% e 100%. Todas têm a mesma base de 30 pessoas; a parte de cima cresce de quase nada até 50 pessoas" legenda="Pessoas atingidas até a volta terminar, com os números do programa. A base azul é igual em todas: é o que o alarme precisa para disparar. A parte rosa é a demora em voltar."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="22" font-size="15" text-anchor="start" fill="#a9b7c6">pessoas atingidas</text><rect x="52" y="143.5" width="50" height="61.49999999999999" fill="#6aaeff"/><rect x="52" y="142.0" width="50" height="1.5" fill="#f472b6"/><text x="77" y="134.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">30,5</text><text x="77" y="225" font-size="15" text-anchor="middle" fill="#a9b7c6">1%</text><rect x="138" y="143.5" width="50" height="61.49999999999999" fill="#6aaeff"/><rect x="138" y="138.4" width="50" height="5.1" fill="#f472b6"/><text x="163" y="130.375" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">32,5</text><text x="163" y="225" font-size="15" text-anchor="middle" fill="#a9b7c6">5%</text><rect x="224" y="143.5" width="50" height="61.49999999999999" fill="#6aaeff"/><rect x="224" y="117.9" width="50" height="25.6" fill="#f472b6"/><text x="249" y="109.875" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">42,5</text><text x="249" y="225" font-size="15" text-anchor="middle" fill="#a9b7c6">25%</text><rect x="310" y="143.5" width="50" height="61.49999999999999" fill="#6aaeff"/><rect x="310" y="41.0" width="50" height="102.5" fill="#f472b6"/><text x="335" y="33.000000000000014" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">80</text><text x="335" y="225" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><path d="M36 205H384" stroke="#94a3b8" stroke-width="2"/><path d="M36 143.5H384" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><rect x="40" y="238" width="14" height="14" fill="#6aaeff"/><text x="60" y="250" font-size="15" text-anchor="start" fill="#e6edf3">até o alarme</text><rect x="222" y="238" width="14" height="14" fill="#f472b6"/><text x="242" y="250" font-size="15" text-anchor="start" fill="#e6edf3">durante a volta</text></svg>
```

Isso reordena o trabalho. Reduzir $c$ (um sinal melhor, uma checagem que dispara no primeiro saldo impossível) ajuda em qualquer onda. Reduzir $D$ (volta automática) permite ondas maiores com o mesmo dano. Diminuir $f$ sem mexer nos outros dois compra pouco e custa calendário: com 1%, o alarme desta conta leva 15 dias.

A fórmula diz mais uma coisa. O custo de esperar entra pela raiz. Quem dobra a pressa não dobra a onda: multiplica por 1,4. O modelo é desta aula, e seus números são inventados. Ele supõe defeito constante e independente, e a próxima parte mostra um que não é.

## Três jeitos de escolher o próximo degrau
O plano precisa dizer quando a onda cresce. Zhao, Liu e Deb compararam três regras em dados da Uber, simulando mudanças inofensivas e mudanças com defeito [@zhao2019, p. 7-9].

**Por calendário.** Um degrau por dia: 1%, 5%, 20%, 50%. É transparente e cega: sobe mesmo que ainda não haja gente bastante para concluir algo.

**Por prova.** O próximo degrau tem o tamanho necessário para enxergar a piora combinada. É a conta da primeira parte desta seção, refeita a cada passo.

**Por risco.** O próximo degrau é o maior que mantém pequena a chance de passar de um dano combinado, por exemplo mil pessoas prejudicadas. A cada dado, a estimativa do dano muda, e o degrau muda junto.

Nos dados reais, as três acharam o defeito em 97% das vezes ou mais. A regra por risco terminou antes: em média, 44 horas até achar o defeito, contra 58 do calendário lento. O dano médio foi parecido, de 124 a 141 na unidade usada por eles. Os autores avisam que a ordem pode mudar com outros parâmetros e recomendam **começar pelo calendário**, por ser o mais claro para quem opera [@zhao2019, p. 9-10]. É conselho de quem vende a versão sofisticada, e por isso vale a pena ouvi-lo.

As escadas publicadas mostram que os degraus não medem todos a mesma coisa.

| Quem | Ordem descrita | O que os degraus têm de diferente |
|---|---|---|
| Azure [@li2020, p. 2 do PDF] | preparação, canário, piloto, região leve, região pesada, metade dos pares de regiões, a outra metade | Lugar e carga; os pares nunca mudam juntos |
| Meta, servidor das páginas [@grubic2023, p. 9 do PDF] | tráfego de funcionários, 2% do público, o resto | Primeiro quem relata, depois quem representa |
| Modelo da Uber [@zhao2019, p. 4] | 1%, 5%, 20%, 50%, 100% | Só o tamanho; controle do mesmo tamanho até a metade |
| Pix [@bcb217, p. 39] | clientes escolhidos pagam por 13 dias, depois todos | Público e horário |

Repare no detalhe da Azure. As regiões trabalham em pares, uma como reserva da outra. A última divisão põe metade dos pares de cada lado, para que um defeito não derrube uma região e a sua reserva no mesmo dia. **O corte respeita o plano de emergência.** Pergunte o mesmo da sua onda: se ela falhar inteira, quem socorre está fora dela?

E repare no modelo da Uber: há um grupo de comparação **do mesmo tamanho** da onda, e não "todo o resto". Fica mais limpo comparar quem foi marcado para mudar com quem foi marcado, do mesmo jeito e no mesmo dia, para não mudar.

## O tempo de cada onda vem do defeito mais lento
A fórmula supõe que quem usa sente logo. Muitos defeitos esperam. Na nuvem da Microsoft, um artigo sobre o sistema que decide se uma implantação continua mostra um problema detectado mais de 32 horas depois da implantação, sem pico nenhum no começo. O sistema observa a primeira hora com uma parte rápida e os 30 dias seguintes com outra, mais lenta [@li2020, p. 5-6 do PDF].

Uma migração tem calendários piores que esse. O fechamento do mês, a fatura, o reajuste, o imposto anual. Uma onda que passou três semanas no ar e não atravessou um fechamento **não provou o fechamento**. Escreva, para cada onda, a lista do que ela atravessa. Quem define a duração é essa lista, e não a paciência da diretoria.

Há ainda um defeito que melhora sozinho e engana no sentido contrário. Na primeira semana, as pessoas erram porque a tela mudou, e não porque o sistema falha. Se você compara veteranos do antigo com novatos do novo, mede aprendizado. A saída é comparar por tempo de casa: a segunda semana da onda 2 com a segunda semana da onda 3. Se a curva de erros é a mesma em cada onda e cai com os dias, é aprendizado, e pede ajuda na tela. Se começa mais alta a cada onda, é defeito de volume, e pede parada.

# linhas
## O balde faz três promessas, e cada uma pode ser quebrada
As linhas 4 e 5 do programa cabem em uma frase: some uma conta fixa ao código do cartão e compare com o percentual. A frase esconde três promessas.

::: teorema Ondas por balde só crescem
Seja $b(x)$ um número de 0 a 99 que depende só do cartão $x$, e seja $N_p = \{x : b(x) < p\}$ a onda de percentual $p$. Se $p \le q$, então $N_p \subseteq N_q$.
:::

::: demonstracao
Se $x \in N_p$, então $b(x) < p \le q$, logo $x \in N_q$. A prova usa uma única hipótese: $b(x)$ é o mesmo número nas duas contas. Trocar a função, o sal ou a quantidade de baldes entre as ondas quebra essa hipótese, e aí $N_p$ e $N_q$ podem não ter relação nenhuma.
:::

**Primeira promessa: estabilidade.** É a do teorema. Ela cai quando alguém troca `% 100` por `% 1000` para poder abrir em 0,5%. A mudança parece um refinamento e sorteia todos de novo. Se a empresa pode querer passos finos, comece com 10 mil baldes no primeiro dia.

**Segunda promessa: proporção.** O balde menor que 5 deve pegar perto de 5% das pessoas. Isso depende de o código do cartão se espalhar bem, e de ninguém ter mexido na lista no caminho.

**Terceira promessa: independência.** Quem caiu na onda desta mudança não devia ter mais chance de cair na próxima. Esta quase ninguém confere, e ela falha por padrão.

```python rodar
from hashlib import sha256
from zlib import crc32


def vezes(balde, cartoes=4000, mudancas=20):
    contas = {}
    for n in range(cartoes):
        v = sum(balde(m, n) < 5 for m in range(mudancas))
        contas[v] = contas.get(v, 0) + 1
    return dict(sorted(contas.items()))


def sempre(m, n):
    return crc32(f"cartao-{n}".encode()) % 100


def com_sal(m, n):
    texto = f"mudanca-{m}:cartao-{n}".encode()
    return int(sha256(texto).hexdigest(), 16) % 100


print("a mesma conta:", vezes(sempre))
print("sal por mudança:", vezes(com_sal))


def diferencas():
    return {crc32(b"A:%04d" % n) ^ crc32(b"B:%04d" % n) for n in range(1000)}


print("CRC com sal A e B, diferenças distintas:", len(diferencas()))
```

Com a mesma conta em todas as mudanças, 201 cartões em 4 mil ficam no primeiro grupo **nas vinte**. Os outros 3.799 nunca ficam. Um defeito da mudança 3 cai sobre as mesmas pessoas que o defeito da mudança 11. A empresa criou, sem decidir, uma classe de clientes de teste permanente. Eles vão reclamar mais, usar menos, talvez ir embora, e ninguém ligará uma coisa à outra.

A correção é juntar ao código do cartão um texto próprio de cada mudança, o **sal**. Com ele, o fardo se espalha: a maioria entra cedo em nenhuma, uma ou duas mudanças, e ninguém passa de seis. Há também um motivo estatístico. A equipe que cuida de experimentos na Microsoft recomenda sementes diferentes para que a distribuição de um teste não carregue o efeito do anterior [@fabijan2019, p. 4].

A última linha da saída traz uma armadilha de quem tenta corrigir pela metade. O CRC-32, que a primeira passada usa por ser estável e curto, foi feito para achar erro de transmissão. Trocar o sal na frente de códigos do mesmo tamanho muda o resultado **sempre pela mesma diferença**. As contas parecem novas e continuam ligadas. Para uma onda só, o CRC serve. Para várias mudanças ao longo do ano, use uma função de resumo como a SHA-256, com sal, que é o que o programa faz.

## Confira se os 5% são mesmo 5%
A segunda promessa tem um teste, e ele é barato. Se a onda é de 5% de 120 mil, o esperado é 6 mil. O acaso faz variar um pouco. Quanto?

```python rodar
from math import erfc, sqrt


def suspeita(no_novo, total, parte):
    esperado = total * parte
    desvio = sqrt(total * parte * (1 - parte))
    z = (no_novo - esperado) / desvio
    return z, erfc(abs(z) / sqrt(2))


for no_novo in (6060, 6200, 5600):
    z, chance = suspeita(no_novo, 120_000, 0.05)
    print(f"{no_novo} no novo: {z:+.1f} desvios, acaso explica {chance:.2%}")
```

Chegar a 6.060 é normal. A 6.200, é raro: menos de 1 chance em 100. Com 5.600, pare tudo. Quatrocentas pessoas que deviam estar no novo não apareceram, e o motivo provável é justamente o que você queria descobrir: elas tentaram entrar, falharam e sumiram da contagem.

Esse desencontro tem nome, **desvio de proporção da amostra**. Aleksander Fabijan e colegas o encontraram em cerca de 6% dos experimentos de um ano na Microsoft. Um exemplo deles mostra como o olho engana: 821.588 pessoas de um lado e 815.482 do outro, 50,2% contra 49,8%. Parece igual. A chance de o acaso produzir isso é menor que uma em 500 mil [@fabijan2019, p. 2-3]. **Conte quem devia estar no grupo, e não só quem apareceu.** Uma taxa de erro calculada sobre os que conseguiram entrar dá nota boa a um sistema que barrou os demais.

## Por onde dá para cortar: a conta dos laços
A primeira passada avisou: se dois cartões dividem um saldo de família, corte pela família. Vamos generalizar, porque esta é a pergunta que decide se o corte por pessoas é possível.

Desenhe um ponto para cada pessoa. Ligue dois pontos quando existe um dado que os dois **alteram** ou uma operação que precisa dos dois ao mesmo tempo. Um corte entre pessoas é **limpo** quando nenhuma ligação tem uma ponta no novo e outra no antigo.

::: definicao Bloco
Um **bloco** é um conjunto de pessoas em que se chega de qualquer uma a qualquer outra andando pelas ligações, e que não tem ligação para fora.
:::

::: teorema Só dá para cortar limpo entre blocos
Um corte é limpo se, e somente se, cada bloco fica inteiro de um lado.
:::

::: demonstracao
Suponha que cada bloco fica inteiro de um lado. Toda ligação une duas pessoas do mesmo bloco, logo as duas pontas estão do mesmo lado, e o corte é limpo.

Suponha agora que um bloco foi dividido. Tome $u$ no novo e $v$ no antigo, os dois do mesmo bloco. Existe um caminho de $u$ até $v$. Percorra-o a partir de $u$: o primeiro ponto está no novo e o último, no antigo. Em algum passo se sai do novo para o antigo, e a ligação desse passo tem uma ponta em cada lado. O corte não é limpo.
:::

Família, empresa com vários usuários, conta conjunta: blocos pequenos, e o corte por bloco resolve. O perigo está nas ligações *entre* clientes. Transferências, indicações, turmas, grupos de compra. Quantas são necessárias para que não exista mais corte limpo?

```python rodar
import random


def maior_grupo(pessoas, lacos, semente=3):
    sorte = random.Random(semente)
    chefe = list(range(pessoas))

    def raiz(p):
        while chefe[p] != p:
            chefe[p] = chefe[chefe[p]]
            p = chefe[p]
        return p

    for _ in range(lacos):
        a, b = sorte.randrange(pessoas), sorte.randrange(pessoas)
        chefe[raiz(a)] = raiz(b)
    tamanhos = {}
    for p in range(pessoas):
        tamanhos[raiz(p)] = tamanhos.get(raiz(p), 0) + 1
    return max(tamanhos.values()) / pessoas


print("laços por pessoa  maior grupo inseparável")
for media in (0.2, 0.5, 0.8, 1, 2, 4):
    parte = maior_grupo(20000, int(20000 * media / 2))
    print(f"{media:>16} {parte:>24.1%}")
```

A virada é brusca. Com menos de um laço por pessoa, em média, o maior bloco é minúsculo. Passando de um, nasce um bloco gigante. Com dois laços por pessoa, quase 80% do público forma um bloco só. Com quatro, praticamente todos. **Se os seus clientes transferem dinheiro entre si, não há grupo limpo para separar.** Procurá-lo é perder o mês.

O sorteio de laços do programa é uma simplificação; laços reais se concentram em cidades e famílias. O caso das redes sociais foi estudado a fundo. Johan Ugander e colegas mostraram como agrupar pessoas de modo que a maioria das vizinhas de alguém caia do mesmo lado, e como calcular a chance de isso acontecer [@ugander2013]. A solução reduz as ligações cortadas. Não as zera.

Quando não há corte limpo, sobram três caminhos.

1. **Corte por domínio.** Leve a função inteira que cria os laços, como as transferências, para todos de uma vez, e deixe o resto dividido.
2. **Aceite a travessia e construa uma ponte.** A operação entre os dois lados passa por um tradutor, com um único dono do dado. É mais trabalho do que parece; [aula:fonteverdade] e [aula:bidirecional] tratam dele.
3. **Troque o tipo de ligação.** Se um lado só *lê* o dado do outro, uma cópia atrasada pode servir. A ligação que obriga é a de escrita.

## Duas normas brasileiras, lidas como planos de corte
O Banco Central escreveu um plano de ondas em forma de regulamento. O voto que propôs o regulamento do Pix desenhou uma fase de operação restrita de 3 a 15 de novembro de 2020, em ambiente de produção, com horários e públicos menores [@bcb217, p. 9 e 39]. O artigo sobre quem participa merece leitura lenta. Cada instituição seleciona os clientes que poderão **pagar**. A amostra deve refletir o perfil de clientes da instituição. E recomenda-se incluir prepostos da própria instituição e pessoas com conta também em outras [@bcb217, art. 108 da minuta].

Repare no conflito, dentro de um só artigo. "Refletir o perfil" pede sorteio. "Prepostos" e "pessoas com conta em outras instituições" pedem escolha. Os dois objetivos são legítimos: o primeiro serve para prever o dia 16, e o segundo, para testar o caminho entre instituições com gente que sabe relatar. O texto não diz como pesar um contra o outro. Quem fosse montar a amostra faria bem em separar: um grupo sorteado para medir e um grupo convidado para caçar defeito, **com resultados contados à parte**.

O regulamento trata ainda da saída. Quem apresentasse problema e não resolvesse teria destino diferente conforme o tipo: participante obrigatório corrige e entra assim que puder; facultativo volta para a etapa de homologação [@bcb217, art. 110 da minuta]. É uma regra de parada escrita antes da largada.

O segundo plano é maior. O eSocial, em que empregadores informam vínculos e folha, tem um cronograma que é literalmente uma tabela de grupos por domínios.

```svg alt="Tabela com quatro grupos nas linhas e quatro fases nas colunas. As grandes empresas começam em janeiro de 2018 e o setor público termina em janeiro de 2023" legenda="Mês e ano em que cada obrigação começou. Leia cada linha da esquerda para a direita: um grupo recebe uma fase por vez. O asterisco marca o terceiro grupo, que inclui as entidades do Simples e outras; a data da folha é a das pessoas jurídicas. Redação da portaria de abril de 2022."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="140" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">tabelas</text><text x="214" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">vínculos</text><text x="288" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">folha</text><text x="362" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">saúde</text><text x="10" y="66" font-size="15" text-anchor="start" fill="#e6edf3">grandes</text><rect x="106" y="42" width="68" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="140" y="66" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">01/18</text><rect x="180" y="42" width="68" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="214" y="66" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">03/18</text><rect x="254" y="42" width="68" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="288" y="66" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">05/18</text><rect x="328" y="42" width="68" height="36" rx="6" fill="#3b2f14" stroke="#facc15" stroke-width="2"/><text x="362" y="66" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">10/21</text><text x="10" y="110" font-size="15" text-anchor="start" fill="#e6edf3">demais</text><rect x="106" y="86" width="68" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="140" y="110" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">07/18</text><rect x="180" y="86" width="68" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="214" y="110" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">10/18</text><rect x="254" y="86" width="68" height="36" rx="6" fill="#1d3350" stroke="#6aaeff" stroke-width="2"/><text x="288" y="110" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">01/19</text><rect x="328" y="86" width="68" height="36" rx="6" fill="#3d1f33" stroke="#f472b6" stroke-width="2"/><text x="362" y="110" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">01/22</text><text x="10" y="154" font-size="15" text-anchor="start" fill="#e6edf3">Simples*</text><rect x="106" y="130" width="68" height="36" rx="6" fill="#1d3350" stroke="#6aaeff" stroke-width="2"/><text x="140" y="154" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">01/19</text><rect x="180" y="130" width="68" height="36" rx="6" fill="#1d3350" stroke="#6aaeff" stroke-width="2"/><text x="214" y="154" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">04/19</text><rect x="254" y="130" width="68" height="36" rx="6" fill="#3b2f14" stroke="#facc15" stroke-width="2"/><text x="288" y="154" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">05/21</text><rect x="328" y="130" width="68" height="36" rx="6" fill="#3d1f33" stroke="#f472b6" stroke-width="2"/><text x="362" y="154" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">01/22</text><text x="10" y="198" font-size="15" text-anchor="start" fill="#e6edf3">público</text><rect x="106" y="174" width="68" height="36" rx="6" fill="#3b2f14" stroke="#facc15" stroke-width="2"/><text x="140" y="198" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">07/21</text><rect x="180" y="174" width="68" height="36" rx="6" fill="#3b2f14" stroke="#facc15" stroke-width="2"/><text x="214" y="198" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">11/21</text><rect x="254" y="174" width="68" height="36" rx="6" fill="#3d1f33" stroke="#f472b6" stroke-width="2"/><text x="288" y="198" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">08/22</text><rect x="328" y="174" width="68" height="36" rx="6" fill="#3d1f33" stroke="#f472b6" stroke-width="2"/><text x="362" y="198" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">01/23</text><rect x="36" y="230" width="14" height="14" fill="#34d399"/><text x="56" y="243" font-size="15" text-anchor="start" fill="#a9b7c6">2018</text><rect x="120" y="230" width="14" height="14" fill="#6aaeff"/><text x="140" y="243" font-size="15" text-anchor="start" fill="#a9b7c6">2019</text><rect x="204" y="230" width="14" height="14" fill="#facc15"/><text x="224" y="243" font-size="15" text-anchor="start" fill="#a9b7c6">2021</text><rect x="288" y="230" width="14" height="14" fill="#f472b6"/><text x="308" y="243" font-size="15" text-anchor="start" fill="#a9b7c6">22 ou 23</text></svg>
```

Os grupos são: empresas com faturamento acima de 78 milhões de reais em 2016; as demais empresas fora do Simples; as entidades restantes, entre elas as do Simples, e as pessoas físicas; e o setor público com os organismos internacionais. As fases são: cadastros e tabelas; admissões e desligamentos; folha; saúde e segurança no trabalho [@portaria71, art. 2º e 3º]. Entre a primeira obrigação do primeiro grupo, em 8 de janeiro de 2018, e a última do quarto, em 1º de janeiro de 2023, passam quase cinco anos [@portaria71, art. 4º].

Três coisas se aprendem com a tabela. Esta leitura é da aula, porque a portaria não explica as escolhas.

**A ordem dos domínios é técnica.** Não há folha sem empregado cadastrado. A primeira fase alimenta as outras.

**A ordem dos grupos troca representatividade por fôlego.** Começar pelas grandes põe na frente quem tem equipe para errar e corrigir. O que se aprende ali sobre o pequeno escritório de contabilidade é pouco.

**O plano mudou no meio.** Entre a segunda e a terceira fase do terceiro grupo passam 25 meses. Um corte em duas direções permite isso: congelar uma linha sem desfazer as que já andaram.

E há uma exceção que o quadro não mostra. O empregador doméstico, uma pessoa em casa, já era obrigado desde 1º de outubro de 2015 [@portaria71, art. 5º]. O menor de todos entrou antes do maior. Quem começou não era o mais preparado; era o que a lei alcançou primeiro.

## Quando o antigo adoece junto com o novo
Comparar os dois lados supõe que o lado antigo está são. Em uma migração ele raramente está isolado. Os dois sistemas costumam dividir o banco, a rede, a fila de mensagens ou a equipe de atendimento. Se o novo pesa mais, os dois ficam lentos, e a *diferença* entre eles continua pequena.

O modelo a seguir é um brinquedo com esse formato. O sistema novo usa uma vez e meia a carga do antigo por pessoa. Os dois dividem um banco que começa a formar fila quando a carga passa de 1,1.

```python rodar
def medir(parte, folga=1.1):
    peso_novo = 1.5
    carga = (1 - parte) + parte * peso_novo
    fila = 100 * max(0, carga - folga)
    antigo = 200 + fila
    novo = 200 + fila + 5
    return antigo, novo


print("onda  antigo (ms)  novo (ms)  diferença")
for parte in (0.05, 0.25, 0.50, 1.0):
    antigo, novo = medir(parte)
    print(f"{parte:>4.0%} {antigo:>12.1f} {novo:>10.1f} {novo - antigo:>10.1f}")
```

A última coluna diz que está tudo bem: cinco milissegundos em qualquer onda. As outras contam a história. Com 25% começou uma fila; com 100%, todo mundo espera 40 milissegundos a mais, inclusive quem nunca mudou. O manual do Google avisa que a parte nova e a antiga dividem peças, que o mau comportamento de uma pode atingir a outra, e manda usar **também medidas absolutas**, ligadas à meta do serviço [@srecanario, seção sobre dependências e isolamento].

Há uma segunda forma de contágio, pelas pessoas. O atendimento é um só. Se a onda 3 gera 200 ligações por dia, quem está no sistema antigo também espera na linha. Esse dano não aparece em painel nenhum do sistema novo, e quem o sofre nem estava na onda.

Para cada onda, então, três comparações: novo contra antigo, para achar defeito; os dois contra a meta, para achar contágio; e hoje contra a previsão de carga em 100%, para achar o que ainda não chegou.

## O que uma ordem bem escolhida deixa descobrir
O mesmo calendário pode servir de prova ou de nada. Compare três jeitos de ordenar dez garagens.

**Todas no mesmo mês.** Só resta comparar antes e depois. O manual do Google chama atenção para o defeito: o tempo é uma das maiores fontes de mudança nas medidas, e a queda pode ter acontecido também no sistema antigo [@srecanario, seção sobre antes e depois].

**Uma por mês, da mais fácil para a mais difícil.** Há comparação entre quem mudou e quem não mudou. Ela está contaminada, porque os dois grupos diferem em tudo o que tornou uma garagem "mais fácil".

**Uma por mês, em ordem sorteada.** É a cunha em degraus. A cada mês há garagens dos dois lados, escolhidas pelo acaso. Karla Hemming e colegas descrevem o desenho como um jeito de conciliar avaliação séria com limites políticos e logísticos, e avisam do preço: como há mais lugares no novo no fim do que no começo, o efeito se confunde com qualquer tendência do período, e a análise precisa separar as duas coisas [@hemming2015].

O sorteio da ordem custa pouco e quase nunca é feito. Ele não atrasa ninguém: as dez vão mudar de qualquer jeito, e a única coisa sorteada é o mês. James Hargreaves e colegas dão a condição em que o desenho convence mais: quando a introdução por etapas já está decidida e ainda resta algo a aprender [@hargreaves2015]. É a descrição de quase toda migração.

# quebre
## Dois mil funcionários e 5,2 milhões de clientes: TSB, 2018
O TSB, banco inglês, passou anos preparando a saída do sistema alugado do antigo dono. O regulador prudencial britânico publicou em 2022 o relato mais completo do que aconteceu, ao multar o banco.

O plano tinha etapas. Parte das funções mudou antes: aplicativo, caixas eletrônicos, pagamentos rápidos. Foi um corte por domínio [@pra2022, p. 23]. Houve também um piloto com pessoas. Começou com amigos e familiares seguindo um roteiro de tarefas e cresceu para até 2 mil funcionários que eram clientes, sem roteiro, em mais produtos e canais [@pra2022, p. 39]. Depois, em um fim de semana de abril de 2018, vieram todos os outros. O banco tinha cerca de 5,2 milhões de clientes. O piloto era 0,04% deles.

As falhas começaram quase imediatamente. Aplicativo, internet, telefone e as 550 agências foram atingidos, e parte dos problemas durou meses [@pra2022, p. 9-10]. Uma das causas ajuda a pensar em cortes. Os dois centros de dados deviam funcionar juntos, com cada cliente preso a um deles durante a sessão. A configuração estava errada, e o pedido seguinte de um cliente podia cair no outro centro, que não o reconhecia [@pra2022, p. 55]. O teste de volume tinha sido feito em um centro só, e essa decisão não foi tratada como risco [@pra2022, p. 57].

Três lições, e a primeira é a mais incômoda, porque o banco *tinha* piloto.

**O piloto provou o que um piloto pequeno prova.** O próprio relatório guarda a descrição: ele foi "amplo, mas ralo". Muitas funções, poucas contas e poucos incidentes para treinar a resposta [@pra2022, p. 72]. Nenhum tamanho de piloto com funcionários revelaria um defeito de volume.

**O salto entre a penúltima e a última onda é o plano.** De 2 mil para 5,2 milhões há um fator de 2.600. Entre os dois não havia degrau onde parar.

**Não havia para onde voltar.** A migração era irreversível, e o relatório trata isso como risco conhecido [@pra2022, p. 24]. Sem volta, a onda seguinte não é um teste. É uma aposta com nome de teste.

O banco tinha razões. Migrar em etapas a partir de um sistema de outra empresa é difícil e caro, ele acreditava que o antigo dono resistiria, e o cliente perderia a visão única [@pra2022, p. 23]. O relato é de quem pune, escrito depois. Ainda assim, ele separa duas perguntas que costumam vir coladas: "dá para fazer em etapas?" e "se não dá, o que provamos *antes*?".

## A taxa melhorou, e o número de pessoas sem dinheiro dobrou
Volte ao benefício britânico. Durante 2017, a parcela de pedidos pagos inteiros e no prazo subiu mês a mês. Em setembro, chegou perto de 74%. O departamento considerou o nível aceitável para acelerar a expansão, em outubro. Naquele momento, isso equivalia a cerca de 7 mil pedidos por mês sem pagamento completo no prazo. Em março de 2018, com a taxa melhor, eram cerca de 15 mil [@nao2018, item 2.16].

A conta não tem mistério. Se a taxa de falha cai de 26% para 21% enquanto o volume triplica, o número de pessoas atingidas sobe. **Toda onda precisa de dois limites: um na taxa e outro na contagem.** "Avançamos se a falha ficar abaixo de 1% *e* se não houver mais de 40 pessoas com caso aberto." O segundo limite é o que cabe na capacidade de atendimento. Quem está na fila não recebe em porcentagem.

O mesmo caso mostra um dano mais silencioso. O departamento pretendia avaliar o efeito do benefício sobre famílias e casais e não conseguiu, porque o modo de expandir deixou as áreas sem um grupo de comparação [@nao2018, p. 10]. A ordem da expansão destruiu a prova. Ninguém decidiu isso em reunião; veio de graça com o calendário.

## Ir devagar também tem uma fatura
Até aqui a aula defendeu degraus. Falta dizer quem paga por eles. Enquanto a migração dura, a empresa mantém dois sistemas, duas equipes de plantão, duas rotinas de fechamento e uma ponte entre elas. Na conta do benefício britânico, manter o sistema novo e os antigos juntos durante a implantação custa 860 milhões de libras a mais, em valor presente [@nao2018, figura 21].

Existe também o custo de quem espera. Um defeito corrigido só no sistema novo continua ferindo quem ainda está no antigo. Se o antigo está perto do limite, cada mês de cautela é um mês de risco **para os últimos**. A cautela não elimina o risco; ela o transfere.

O sinal de que um plano gradual virou outra coisa é conhecido: a onda parou em 60% há oito meses, a equipe foi para outro projeto e ninguém sabe o que falta para os 40%. Quase sempre são os casos difíceis, adiados onda após onda com boas razões. **Marque a data da última onda no mesmo dia em que marcar a da primeira**, e escreva quem são os últimos e por quê. Se a lista dos adiados reúne quem usa atendimento presencial, quem tem contrato antigo e quem mora longe, o plano fez uma escolha que ninguém assinou.

## Um corte por tamanho que ensinou o que ninguém tinha perguntado
Em 1998, a Justiça Eleitoral brasileira não tinha urnas eletrônicas para todos. Escolheu uma regra: municípios com mais de 40.500 eleitores votariam na urna, e os demais, em papel. Dos 5.281 municípios do estudo, 307 ficaram acima [@fujiwara2015, p. 430-431]. A regra veio do estoque: distribuíram-se os aparelhos do maior município para o menor até acabarem [@fujiwara2015, p. 430].

Quatro estados fugiram à regra e votaram inteiros na urna. Dois eram remotos, na Amazônia, escolhidos para testar a entrega em áreas isoladas. Nos outros dois, o exército garantia a segurança em certas áreas, e queria-se testar a operação conjunta [@fujiwara2015, p. 431]. É um corte por grupo com pergunta declarada: o lugar difícil foi escolhido **por ser difícil**.

Thomas Fujiwara comparou, anos depois, municípios logo acima e logo abaixo do número. Eles eram parecidos em renda, instrução e população. Onde se votou em papel, um pouco mais de 75% dos votos para deputado estadual foram válidos. Onde se votou na urna, perto de 90% [@fujiwara2015, p. 433]. O resto tinha sido anulado por erro de preenchimento ou deixado em branco, e o efeito era maior onde havia mais analfabetismo. Murilo Moraes, em dissertação na USP, usou a mesma troca de tecnologia e achou também aumento de votos válidos e mais competição política [@moraes2012].

O caso inverte a pergunta da justiça. Costumamos perguntar quem se expõe por ser o **primeiro**. Aqui, quem pagou foi quem ficou por **último**. Nos municípios logo abaixo do número, em 1998, cerca de um em cada sete ou oito votos foi perdido por causa de uma tecnologia que já tinha substituta. O motivo era escassez real, e ninguém sabia o tamanho do efeito. O projetista da urna chamou a queda de votos perdidos de surpresa [@fujiwara2015, p. 430].

::: limite Um corte por limiar prova perto do limiar
A comparação vale para municípios com cerca de 40.500 eleitores. O próprio autor avisa que estender o resultado a cidades muito maiores ou menores pede cautela [@fujiwara2015, p. 432]. Quem corta por faturamento ou por número de contas herda a mesma restrição: aprende muito sobre a fronteira e pouco sobre os extremos.
:::

## Quando não houve corte nenhum: CrowdStrike, 2024
Em 19 de julho de 2024, uma empresa de segurança enviou um arquivo de conteúdo aos computadores dos clientes, e as máquinas com Windows que o receberam travaram. O relatório técnico da empresa conta a causa. O componente que lê o arquivo recebia 20 valores, e o arquivo novo pedia o vigésimo primeiro. Vários envios anteriores do mesmo tipo tinham passado, porque nenhum usava aquele campo [@crowdstrike2024, p. 2].

Entre as correções está a que nos interessa: cada envio desse tipo deveria passar por implantação em etapas, com anéis cada vez maiores, tempo de observação em cada um e controle do cliente sobre quando recebe [@crowdstrike2024, p. 6]. O programa principal da empresa tinha cuidados que o arquivo de conteúdo não tinha.

A lição cabe em qualquer migração. **O corte protege o caminho em que ele existe.** Mudança de programa passa por ondas. Mudança de configuração, de tabela de preços, de regra de negócio e de permissão costuma ir para todos na mesma hora, porque "é só um dado". Liste os caminhos por onde algo novo chega ao cliente e confira se cada um tem ondas.

Repare ainda no campo 21. Os envios anteriores provaram que envios *parecidos* funcionavam. O sucesso repetido foi tomado como prova de um caso que nunca tinha ocorrido. É a estratificação escondida outra vez, agora no tempo.

## Poucos clientes, e um deles é enorme
As contas da aula supõem muita gente. Quem vende para empresas pode ter 30 clientes, e um deles faz metade do movimento. Sortear 5% de 30 dá uma empresa e meia.

David Issa Mattos estudou esse mundo em tese na Universidade Chalmers, na Suécia, com a Ericsson, que fornece sistemas para operadoras de telefonia. O processo que ele descreve não começa por percentual. Começa com **um cliente**, em geral o que participou desde o estudo inicial e tem interesse no resultado. Primeiro no laboratório do cliente, depois em um cenário restrito de baixo risco, depois aos poucos na rede dele. Só então vêm outros clientes, escolhidos para **aumentar a cobertura** do que o primeiro não tem [@mattos2021, p. 204-206]. Quando é a operadora que decide que parte da rede muda antes, não há sorteio, e o autor lembra que isso enfraquece a conclusão de causa e efeito [@mattos2021, p. 192].

Com poucos clientes, então, troque a pergunta. Em vez de "quantos preciso?", pergunte "que situações diferentes existem e qual é o menor conjunto de clientes que passa por todas?". E combine por escrito. O primeiro cliente aceita um risco e deve saber o que recebe por ele.

## Quem vai primeiro, e com que direito
Chegamos à parte que a estatística não resolve. Alguém vai ser o canário. As regras mais usadas são cinco, e cada uma distribui o risco de um jeito.

| Regra | O que a sustenta | O que a derruba |
|---|---|---|
| Os que reclamam menos | Menos barulho para a equipe | O silêncio costuma ser falta de canal |
| Os mais simples | Menos defeitos no começo | Adia a prova que importa |
| Os que mais precisam | Recebem antes o benefício | Recebem antes o defeito |
| Voluntários | Consentiram | São diferentes do resto; o convite chega a quem está conectado |
| Sorteio | Ninguém foi escolhido | Ninguém consentiu |

A primeira regra é a única que não tem defesa. O Relatório Belmont, escrito nos Estados Unidos em 1979 depois de abusos em pesquisas, pede que se examine se certos grupos estão sendo escolhidos por estarem à mão, em posição comprometida ou serem fáceis de manipular, em vez de por razões ligadas ao problema estudado [@belmont, seção B.3]. O documento trata de pesquisa com pessoas, e uma troca de sistema em geral não é pesquisa. O critério atravessa a fronteira sem esforço: **"eles não vão reclamar" é uma confissão, e não um critério**.

As outras quatro dependem de saber se a novidade é, para quem recebe, um ganho ou um risco. E isso muda ao longo do plano. Na primeira onda, o sistema novo é sobretudo risco. Na quinta, depois de corrigido, é sobretudo ganho. A justiça pede então **duas ordens**: no começo, quem pode suportar um erro e sabe relatá-lo; depois, assim que a segurança estiver demonstrada, quem mais ganha. Esta regra é proposta da aula.

A saúde pública tem debate real sobre isso. Karuna Joag e colegas examinaram dois estudos em que os lugares "mais necessitados" passaram à frente do sorteio por pressão de autoridades e lideranças. A escolha parece justa e tem um custo que eles nomeiam: o primeiro lugar deixa de ser comparável, e a evidência que justificaria a expansão enfraquece [@joag2019]. Audrey Prost e colegas vão ao ponto por outro lado. Dizer que "todos vão receber no fim" não absolve o atraso: se é errado negar, é preciso explicar por que seria certo adiar [@prost2015].

::: debate Pedir consentimento ou informar?
**A favor de pedir.** A pessoa vai correr um risco que não escolheu, em benefício dos demais. Há como perguntar: um convite na tela, com a opção de recusar.

**Contra.** Quem aceita não representa ninguém, e a onda perde o poder de prever. Além disso, todo mundo vai para o sistema novo mais cedo ou mais tarde; o que se escolhe é o dia.

**Uma saída.** Use os dois grupos com papéis diferentes. Voluntários na primeira onda, para caçar defeito. Sorteio nas seguintes, **com aviso antes, canal direto, conserto garantido e porta de saída** para quem não pode esperar. O aviso não estraga a medida das falhas técnicas. O que ele muda é o comportamento, e isso só importa quando comportamento é o que se mede.
:::

## O hotel da Palmira topa, e quem paga é a Zenaide
A tabela anterior tem uma linha para voluntários: "consentiram". Convém perguntar **quem** consentiu. Uma rede fictícia de doze hotéis vai trocar o programa que distribui os quartos entre as camareiras. Valdemar, que dirige a operação, já escolheu a primeira onda: "começa pela Palmira. Ela topa tudo".

É verdade. Palmira gerencia o hotel mais organizado da rede e disse sim em dez minutos. As 38 camareiras souberam por um cartaz.

Elas recebem um prêmio de R\$ 4 por quarto a partir do décimo quinto do dia. A média é de 17 quartos, e o prêmio soma R\$ 12 por dia, ou R\$ 264 em um mês de 22 dias. No ensaio, com o aplicativo novo, a média caiu para 15 nas duas primeiras semanas. Ninguém pôs isso na apresentação, porque a apresentação media quartos prontos às 14h, e esse número quase não mudou.

| Quem | O que ganha na primeira onda | O que paga |
|---|---|---|
| Valdemar | Começa na data | Nada, se correr bem |
| Palmira | Confiança da direção, e influência no desenho | Reclamação no corredor |
| Equipe do projeto | Um lugar que colabora | Um retrato otimista demais |
| Zenaide e as outras 37 | Um aplicativo melhor, um dia | R\$ 80 cada em dez dias, 30% do prêmio do mês |

Zenaide foi quem fez a conta, no verso do cartaz. Levou a Palmira e ouviu: "é só no começo, meninas". Palmira não mentia. Para ela, que tem salário fixo, começo é uma palavra sem preço.

### O pedido certo custa menos do que a discussão
Jussara, que conduz o projeto, soube do cartaz pela recepção. Somou: R\$ 3.040 para as 38. O projeto perde mais do que isso em uma semana de atraso. O problema nunca foi o valor. Foi ninguém ter dito que ele existia.

Ela considerou trocar de hotel. Só que o próximo teria outras camareiras e a mesma conta. Sortear o hotel tiraria a suspeita de favor e não tiraria os R\$ 80 de ninguém. Propôs, então, duas coisas a Valdemar.

**Primeira: uma garantia.** Enquanto o ritmo medido no hotel ficar abaixo do de antes, o prêmio é pago pela média das quatro semanas anteriores. Em três semanas, ou quinze dias úteis, o pior caso é de R\$ 6.840.

**Segunda: dois hotéis, com papéis diferentes.** O da Palmira caça defeitos, porque lá se fala. O segundo é **sorteado** entre os outros onze e serve para prever. Isso custa uma semana a mais.

Valdemar resistiu, e o motivo era sério: "se eu garanto em um, os doze vão pedir". Vão. Jussara não discutiu e mudou a regra para uma que ele pudesse repetir em voz alta: a garantia vale para todos, e acaba sozinha em cada hotel quando o ritmo volta. Nos últimos, com o aplicativo corrigido, ela espera cinco dias com um quarto a menos, ou R\$ 20 por pessoa.

Sobrou uma perda que ninguém compensou. Palmira queria ser a vitrine e virou uma de duas. Jussara contou a ela antes da reunião, e não depois.

### Um experimento sobre bolas, e outro sobre energia
Em Sialkot, no Paquistão, pesquisadores deram a fabricantes de bolas de futebol uma técnica de corte que desperdiçava menos material. Quinze meses depois, quase ninguém a usava. Os cortadores ganhavam por peça, a técnica os atrasava no começo, e alguns informaram mal os donos sobre o valor dela. Um pagamento único, perto de um mês de ganho, para quem mostrasse que sabia usá-la aumentou a adoção [@atkin2017]. A aula [aula:resistencia] conta o caso inteiro. Zenaide fez algo melhor do que informar mal: mostrou a conta. Se ninguém responde a quem mostra a conta, a próxima pessoa dirá que o aplicativo trava.

O segundo estudo pesa contra começar **só** por quem topa. Hunt Allcott examinou 111 experimentos de um programa de economia de energia, com 8,6 milhões de residências. Os dez primeiros lugares fizeram prever bem mais do que os 101 seguintes entregaram [@allcott2015]. Quem adere cedo costuma ser diferente. O hotel da Palmira vai mostrar um aplicativo melhor do que os outros onze verão. Dos dois trabalhos, lemos aqui o resumo, e nenhum trata de hotéis.

::: exercicio Refaça o cartaz
Escreva o texto que Jussara lê para as 38 camareiras antes da primeira onda, em até oito frases. Elas vão usar o aplicativo de qualquer modo; não finja que é um convite. Depois, escreva a pergunta que faria a Zenaide em particular.
:::
::: solucao
Uma versão: "Na segunda, a lista de quartos passa para o aplicativo, e este hotel é um dos dois primeiros. Isso já está decidido. No ensaio, vocês fizeram dois quartos a menos por dia, e isso tiraria uns R\$ 80 do prêmio em duas semanas. Por isso, enquanto o ritmo não voltar, o prêmio será o da média das últimas quatro semanas. Está escrito, e a cópia fica na copa. Quem achar defeito fala com a Zenaide ou comigo, no horário de trabalho, e vê a resposta no quadro até o dia seguinte. Se o aplicativo mandar alguém para um quarto ocupado, volta a lista de papel naquele dia. O que eu ainda não perguntei?" A Zenaide: "você aceita receber os defeitos das outras, com uma hora por dia para isso, ou prefere que seja outra pessoa?".

**Correção, de 0 a 5.** Diz o que está decidido e o que não está (1). Mostra a perda em dinheiro antes que perguntem (1). Traz a garantia com a regra de fim (1). Dá um caminho de defeito com resposta e uma condição de volta (1). Paga o tempo de Zenaide e aceita o não dela (1). "Contamos com a colaboração de todas" vale zero.
:::

**Um degrau acima.** Quem é principal acrescenta uma coluna ao plano de ondas: "quem perde nesta onda, quanto, e quem disse a ela". Valdemar tem um espelho mais incômodo. "Ela topa tudo" descreve um incentivo que ele criou: quem diz sim ganha confiança, e quem pergunta pelo prêmio ganha fama de difícil. Depois de alguns anos assim, a operação dele só ouve sins, e as contas aparecem no verso dos cartazes.

## A lei brasileira não conhece a palavra "canário"
Quando a onda 2 cobra em dobro, quem responde? Em relação de consumo, o Código de Defesa do Consumidor não abre exceção para teste. O fornecedor de serviços responde pelo dano causado por defeito **independentemente de culpa** [@cdc1990, art. 14]. Ter feito uma onda pequena e cuidadosa não muda a obrigação de reparar; muda o número de pessoas a reparar.

Dois trechos do mesmo artigo puxam em direções diferentes. O serviço é defeituoso quando não dá a segurança que se pode esperar, considerado, entre outras coisas, o modo como é fornecido. E o serviço não é tido por defeituoso só porque se adotou técnica nova [@cdc1990, art. 14, §§ 1º e 2º]. Lidos juntos, eles dizem algo útil para o plano: inovar não é a falta. Falhar com quem confiou, sim.

A lei trata também da informação. É direito básico recebê-la adequada e clara sobre o serviço e sobre os riscos que apresente [@cdc1990, art. 6º, III]. Se isso obriga a avisar cada pessoa de que ela está na primeira onda de uma troca de sistema, é pergunta para uma advogada, e a resposta depende do serviço e do risco. Esta aula não é aconselhamento jurídico. O que ela sustenta é mais modesto: avisar custa pouco, e o plano que tem vergonha do próprio aviso merece ser revisto.

Uma consequência prática passa despercebida. A lista de quem esteve no novo, com hora de entrada e saída, serve para consertar **e** para provar o que aconteceu com cada pessoa. Guarde-a pelo prazo que a área jurídica indicar, com o acesso restrito que dados pessoais pedem.

## E se um algoritmo escolhesse a onda?
Há um método que ajusta a divisão sozinho: quem vai melhor recebe mais gente. Em estatística, ele se chama **bandido de muitos braços**, por causa das máquinas de apostas. Mattos o descreve como um desenho para que menos pessoas passem pelas opções piores, e conta que a Ericsson o usa para ajustar parâmetros [@mattos2021, p. 191].

A ideia é sedutora para uma migração e, em geral, inadequada, por três motivos. Esta crítica é da aula. **O objetivo é outro:** o algoritmo procura a melhor opção, e na migração a opção já foi escolhida; falta saber se está pronta. **O sinal chega tarde:** ele aprende com respostas rápidas, e o erro que importa pode aparecer no fechamento. **A pessoa muda de lado:** se a divisão se ajusta a cada hora, alguém que estava no novo volta ao antigo sem ninguém ter decidido, e a promessa de estabilidade cai.

Para uma escolha que se repete milhões de vezes, sem memória, como a ordem de uma lista, o método brilha. Para uma conta bancária, prefira degraus que uma pessoa autoriza.

## O que não encontramos
Procuramos um estudo que comparasse, em migrações de sistemas de empresas, planos que começam por domínio, por grupo e por percentual, e o resultado de cada um. Não encontramos nesta busca. O que existe são relatos de empresas muito grandes sobre as próprias ferramentas, relatórios de auditoria e pesquisa em saúde. Também não achamos medida de quantas empresas usam a mesma conta de balde em todas as mudanças, com o efeito das vinte ondas. O mecanismo é certo. A frequência, não sabemos.

# agora
## O plano de ondas em uma página
Este é um modelo preenchido para a Rota Sul. Os números são inventados.

| Onda | Corte | Quantos | Pergunta que ela responde | O que ela atravessa | Avança se | Para se |
|---|---|---|---|---|---|---|
| 0 | Domínio: só consulta de saldo, em sombra | 0 expostos | As respostas são iguais? | Um fechamento | 3 mil comparações iguais | Qualquer diferença sem explicação |
| 1 | Grupo: funcionários e voluntários | 180 | Dá para usar? | Uma semana cheia | Nenhum caso aberto há 3 dias | 1 saldo errado |
| 2 | Percentual: 2% sorteados | 2.000 | Há defeito grosso? | Um fim de semana | Taxa e contagem dentro do limite | 5 casos abertos |
| 3 | Percentual: 10%, com vagas para gratuidade e recarga em dinheiro | 10.000 | A taxa piorou? | Virada de mês | Intervalo da diferença abaixo de 0,5 ponto | 40 casos abertos |
| 4 | Percentual: 50% | 50.000 | Aguenta volume? | Volta às aulas | Tempo de resposta na meta no pico | Fila acima de 2 minutos |
| 5 | Todos | 100.000 | Podemos desligar o antigo? | Dois fechamentos | Decisão registrada | Ver [aula:corte] |

Leia a coluna do meio. Cada linha tem **uma pergunta diferente**. Se duas ondas respondem à mesma, uma delas é só espera. Se uma pergunta importante não tem linha, o plano tem um buraco.

## Exercícios
::: exercicio 1. Que corte é este?
Classifique e diga o que cada um deixa de provar: (a) todos os clientes passam a pagar boletos no novo; (b) a agência de Lajes passa inteira; (c) contas terminadas em 7; (d) quem abriu conta depois de 1º de março.
:::

::: solucao
(a) Domínio. Deixa de provar a jornada completa, porque o resto continua no antigo.

(b) Grupo. Deixa de provar que as outras agências se comportam igual. Vale por muito menos pessoas do que tem.

(c) Percentual de 10%, se o último algarismo for bem distribuído. Confira: se ele for dígito verificador ou se um tipo de conta usar sempre o mesmo final, virou grupo sem ninguém notar. E a próxima mudança que usar "terminadas em 7" cai sobre as mesmas pessoas.

(d) Grupo por data de entrada, a **coorte** no sentido estrito. É ótimo para limitar a migração de dados, porque não há histórico para levar. Deixa de provar justamente a conversão do histórico, que costuma ser a parte difícil.
:::

::: exercicio 2. Quantos cooperados?
Uma cooperativa tem 120 mil pessoas. Hoje 0,5% dos pagamentos mensais atrasa. A diretoria quer perceber se a taxa dobrar. A onda proposta é de 5%. É suficiente? E uma onda com 1.500 pessoas?
:::

::: solucao
Pela fórmula, com $p_0 = 0{,}005$, $p_1 = 0{,}01$, $f = 0{,}05$ e os mesmos $z$, são necessárias cerca de 2.514 pessoas no grupo e 50.282 no total. A onda de 5% tem 6 mil, e a cooperativa tem 120 mil: é suficiente, supondo um pagamento por pessoa.

Com 1.500 na onda, não. A conta daria uma chance de achar a piora menor que os 80% combinados. Restam três opções: esperar dois meses, e então a mesma pessoa conta duas vezes e é preciso descontar a semelhança; aceitar mais alarme falso; ou declarar que a onda procura defeito grosso.
:::

::: exercicio 3. Oito agências
A mesma cooperativa pensa em cortar por agência. São oito, e a variação histórica dá $\rho = 0{,}02$. Quantas pessoas independentes as oito valem, no máximo? O que isso diz do exercício anterior?
:::

::: solucao
No máximo $8 / 0{,}02 = 400$, sejam quantos forem os cooperados de cada uma. O exercício 3 pedia 2.514 só no grupo novo. **Nenhum plano por agência, nem com as oito, comprova que a taxa não dobrou.** O corte por agência continua útil para treinar gente e conter estrago. A prova tem de vir de um percentual sorteado dentro das agências.
:::

::: exercicio 4. Onde gastar o dinheiro?
Hoje o alarme precisa de 30 casos e a volta demora 6 horas. O sistema recebe 20 mil pessoas por dia, e um defeito típico atinge 1%. Com uma onda de 25%, compare duas melhorias: reduzir o alarme para 10 casos ou reduzir a volta para 1 hora.
:::

::: solucao
O ritmo é $0{,}25 \times 20.000 \times 0{,}01 = 50$ pessoas por dia. Hoje: $30 + 50 \times 0{,}25 = 42{,}5$. Com alarme de 10 casos: $10 + 12{,}5 = 22{,}5$. Com volta em 1 hora: $30 + 50/24 \approx 32{,}1$. O alarme melhor poupa 20 pessoas; a volta rápida, 10.

A resposta se inverte em ondas grandes ou defeitos comuns. Em 100% e com defeito de 10%, o ritmo é 2 mil por dia, e as 6 horas custam 500 pessoas. Aí a volta manda.
:::

::: exercicio 5. Prova: por que multiplicar as ondas
Um plano multiplica a onda por $g > 1$ a cada $T$ dias. Um defeito gera, em uma onda, casos a um ritmo proporcional ao tamanho dela. A onda "não vê" o defeito quando produz menos de $c$ casos em $T$ dias. A volta demora $D \le T$. Trate os casos pelo valor esperado. Mostre que, se o defeito é visto depois da primeira onda, o total de atingidos é menor que
$$ c\left(1 + \frac{g}{g-1} + \frac{gD}{T}\right), $$
e ache o $g$ que torna esse teto o menor possível.
:::

::: solucao
Seja $r$ o ritmo na última onda que não viu. Por definição, $rT < c$. As anteriores tinham ritmos $r/g, r/g^2, \dots$ Somando todas as que não viram:
$$ rT\left(1 + \frac1g + \frac1{g^2} + \dots\right) < c\,\frac{1}{1 - 1/g} = c\,\frac{g}{g-1}. $$
Na onda que vê, há $c$ casos até o alarme. Durante a volta, o ritmo é $gr$, e somam-se $grD < gcD/T$. O total é menor que a soma das três parcelas.

Chame de $B(g)$ o parêntese. $B'(g) = -\frac{1}{(g-1)^2} + \frac{D}{T}$, que é negativa antes e positiva depois de
$$ g^* = 1 + \sqrt{T/D}. $$
Com ondas de uma semana e volta em 6 horas, $T/D = 28$ e $g^* \approx 6{,}3$. Com volta em 1 dia, $g^* \approx 3{,}6$. **Quem volta depressa pode dar passos maiores.** A escada de 1%, 10% e 100% que a Meta descreve como comum [@grubic2023, p. 11 do PDF] tem $g = 10$ e supõe volta rápida e muito tráfego.
:::

## Um caso de qualificação: a cooperativa Serra Clara
A Serra Clara é fictícia. Tem 120 mil cooperados em oito agências e vai trocar o sistema de pagamento de contas. Quatro propostas chegaram ao comitê.

1. **Diretoria comercial:** começar pela agência de Vale Novo, rural, 3 mil pessoas. "Lá quase não reclamam."
2. **Tecnologia:** começar com 1% dos *pagamentos*, sorteados a cada pedido.
3. **Relacionamento:** convidar voluntários pelo aplicativo.
4. **Auditoria:** nada antes de passar um fechamento inteiro em sombra.

Dados: 0,5% dos pagamentos atrasam hoje. Há 4.800 pessoas (4%) que só pagam no terminal da agência, com ajuda de um atendente. Existem 9 mil contas com dois ou mais titulares. Há 300 funcionários cooperados. O atendimento resolve 25 casos por dia. O contrato do sistema antigo vence em sete meses, com multa. Um conselheiro lembra que, em Vale Novo, o telefone da agência ficou mudo por três semanas no ano passado e ninguém da sede soube.

Escreva o plano: a ordem dos cortes, o tamanho de cada onda, a regra de avanço, a regra de parada e o que dizer às pessoas. Defenda também o que você recusou.

::: solucao
Há mais de uma resposta defensável. Uma boa resposta passa por estes pontos.

**A proposta 1 cai pelo motivo que a sustenta.** O dado do telefone explica o silêncio: não é satisfação, é falta de canal. Vale Novo pode entrar cedo por outra razão, como testar conexão ruim, com um atendente dedicado e linha direta. A justificativa muda o plano: aí se investe em ouvir.

**A proposta 2 corta na unidade errada.** Por pedido, a mesma pessoa passa pelos dois sistemas. O corte deve ser pela conta. E, com 9 mil contas de mais de um titular, "a conta" quer dizer o bloco inteiro de titulares.

**A proposta 3 serve à primeira onda.** Voluntários do aplicativo excluem, por construção, as 4.800 pessoas do terminal. Quem usar só voluntários deve escrever isso no plano.

**A proposta 4 é um pré-requisito**, e não uma alternativa. Pagamento muda o mundo; em sombra, o comando final precisa estar travado.

**Uma sequência possível.** Sombra por um fechamento. Depois 300 funcionários e 200 voluntários por duas semanas: um defeito que atinge 1 em 200 passaria despercebido por 500 pessoas em 8% das vezes, porque $0{,}995^{500} \approx 0{,}08$. Depois 5% por conta, com sal próprio, 6 mil pessoas, atravessando um fechamento: é o bastante para ver a taxa dobrar. Nessa onda, o sorteio traria só 240 pessoas do terminal; um defeito que atinge 1 em 200 delas escaparia em 30% das vezes. Reservar 600 vagas, 12,5% desse grupo, baixa a chance para 5%. Depois 25%, 60% e todos.

**Dois limites.** Com 25 casos por dia, a parada por contagem deve ficar perto de 25 abertos, ainda que a taxa esteja boa. Na onda de 60%, meio ponto percentual já são 360 pessoas em um mês.

**O prazo.** Sombra, seis ondas e dois fechamentos no fim cabem em sete meses com pouca folga. Uma resposta forte pede já uma extensão do contrato e compara o preço dela com a multa. Uma resposta fraca corta ondas para caber no prazo sem dizer o que deixou de provar.

**Critérios de correção (10 pontos).** Unidade do corte justificada, com contas conjuntas: 2. Tamanho das ondas com conta: 2. Subgrupo do terminal tratado: 2. Regra de parada com taxa e contagem: 1. Recusa da proposta 1 pelo motivo certo: 1. Aviso, canal e conserto para quem vai primeiro: 1. Prazo enfrentado com honestidade: 1. Perde ponto quem escreve "monitorar de perto" sem dizer quem olha, o quê e com que poder de parar.
:::

## Para usar na segunda-feira: seis perguntas
1. Qual é a pergunta desta onda, em uma frase que pode ter resposta "não"?
2. Qual é a unidade do corte, e que ligações ela parte ao meio?
3. Quantas pessoas são necessárias para ver o problema que importa? A onda tem isso?
4. Quem *não* está nesta onda? Quando entra?
5. Quem para a onda, com que número, e sem pedir licença a quem?
6. Você explicaria a escolha dos primeiros a um deles, olhando nos olhos?

::: experimento Meça a semelhança dos seus grupos
Pegue seis meses de dados do sistema atual. Calcule a taxa de falha por agência, turno ou região. Sorteie agências imaginárias com o mesmo número de clientes, misturando todos, e calcule de novo. Se as taxas reais variam bem mais que as sorteadas, há semelhança dentro do grupo, e uma onda por agência vale menos do que parece. Uma tarde de trabalho muda o plano inteiro.
:::

## Uma pesquisa pequena e viável
**Pergunta.** Em uma empresa com muitas mudanças por ano, as mesmas pessoas ficam sempre no primeiro grupo?

**Método.** Reúna as regras de divisão das últimas 20 mudanças. Recalcule quem estava em cada primeira onda. Compare a distribuição com a que o sorteio independente daria. Em seguida, compare reclamações e cancelamentos entre quem esteve em muitas e em poucas.

**Dado.** Registro das liberações, códigos das pessoas sem nome, histórico de atendimento agregado. Peça autorização e guarde o mínimo.

**Ameaças.** Empresas diferentes têm regras diferentes, e uma só não representa as outras. Se a divisão usou uma característica, quem esteve em muitas ondas já era diferente antes. Relate a primeira parte, que é contagem, com mais firmeza que a segunda.

# lembrar
## O que está firme e o que ainda se discute
**Provado, dentro das hipóteses:** ondas por balde fixo só crescem; só há corte limpo entre blocos; dez grupos semelhantes têm teto de informação; a onda menor reduz apenas a parte do dano que vem da demora.

**Medido em estudos ou relatórios independentes:** a expansão do benefício britânico começou por casos simples e perdeu o grupo de comparação; a urna mudou a proporção de votos válidos nos municípios perto do limiar; o piloto do TSB teve cerca de 2 mil participantes.

**Relatado por quem construiu a ferramenta:** os números da Microsoft, da Meta, da Uber e da Netflix. São úteis e vêm de empresas com tráfego que quase ninguém tem. Os 92,4% de alertas corretos do sistema da Microsoft para um tipo de implantação [@li2020, p. 2 do PDF], por exemplo, dizem respeito àquela nuvem.

**Opinião da aula:** as duas ordens de justiça, o limite por contagem e a separação entre quem caça e quem mede.

## Três discussões abertas
**Integrar experimento e liberação, ou separar?** Tong Xia e colegas, na Microsoft, propõem fazer um experimento controlado dentro de cada anel, e relatam que combinar as duas práticas é mais difícil do que parece [@xia2019]. Do outro lado, a tabela de Zhao e colegas mantém as perguntas separadas: uma liberação pergunta se algo piorou; um experimento pergunta se a ideia deu certo [@zhao2019, p. 3]. Em uma migração, a primeira pergunta quase sempre domina, porque o sistema novo virá de qualquer jeito.

**Quanto cabe automatizar?** Parar sozinho é consenso crescente. Avançar sozinho divide opiniões. Um sistema que avança por falta de alarme trata ausência de sinal como prova, e a aula inteira avisa contra isso.

**A ordem sorteada é justa ou só cômoda?** Para Hargreaves e colegas, sem dúvida real sobre o benefício não há justificativa ética para adiar a entrada de alguém [@hargreaves2015]. Em uma empresa, quase ninguém faz a pergunta. Seria um bom começo escrevê-la no plano: *o que ainda não sabemos que justifica fazer esperar quem está por último?*

## O que faria esta aula mudar de conselho
Um estudo com dezenas de migrações mostrando que quem começa por percentual sofre o mesmo ou menos que quem começa por grupo derrubaria a nossa ordem preferida. Uma medida mostrando que a semelhança dentro das agências é quase zero devolveria valor ao corte por região. E, se ficar barato devolver em segundos todos os dados gravados no novo, $D$ vai a perto de zero, e ondas pequenas perdem quase toda a razão de ser.

## Se você guardar quatro frases
Domínio, grupo e percentual respondem a perguntas diferentes; um bom plano usa os três.

Um grupo contém o erro porque é diferente do resto, e por isso mesmo não prevê o resto.

Quem decide o tamanho da onda é o defeito que você precisa ver, e não um número redondo.

O primeiro grupo paga o preço do alarme. Escolha-o por um motivo que você possa dizer a ele.
