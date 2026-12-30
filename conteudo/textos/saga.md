# ideia

## A promessa é sobre o formato da história

A definição curta diz o que uma saga faz. A definição formal diz o que ela **promete**, e a promessa é menor do que parece. O artigo de 1987 parte de uma operação longa que pode ser quebrada em transações menores, intercaladas de qualquer modo com as transações de outras pessoas [@garciamolina1987, p. 2]. Cada pedaço é uma transação de verdade no seu próprio banco. O que o conjunto perde é a propriedade de parecer um só passo.

::: definicao Saga e história admissível
Uma saga é uma sequência de transações $T_1, T_2, \dots, T_n$ com transações compensatórias $C_1, \dots, C_{n-1}$. O sistema garante que a execução termina em uma destas histórias:

$$ T_1\, T_2 \cdots T_n \qquad\text{ou}\qquad T_1 \cdots T_j\, C_j \cdots C_1 \quad (0 \le j < n) $$

Entre dois símbolos quaisquer podem aparecer operações de fora da saga.
:::

A definição é dos autores [@garciamolina1987, p. 3]. Leia nela três coisas que costumam passar despercebidas.

- **Não há $C_n$.** Se o último passo confirmou, a saga acabou. Só um desenho que separa "último passo" de "fim da saga" precisa compensar o último [@garciamolina1987, p. 5].
- **A garantia não fala do estado final.** Ela diz quais transações rodaram e em que ordem. Se o saldo ficou certo depois de $C_1$ é responsabilidade de quem escreveu $C_1$.
- **A intercalação está dentro da definição.** Uma saga pode ver resultados parciais de outra, e os autores dizem isso ao separar a saga da transação aninhada [@garciamolina1987, p. 4].

O artigo também admite histórias mais longas. Com um ponto de salvamento depois de $T_1$, uma queda pode produzir $T_1\,T_2\,C_2\,T_2\,T_3$: volta um trecho e avança de novo [@garciamolina1987, p. 5]. Os autores chamam de recuperação **para trás** o caminho das compensações e de recuperação **para a frente** o que executa o que falta [@garciamolina1987, p. 7]. O pivô da primeira passada é o lugar em que o desenho troca a primeira pela segunda.

```svg alt="Quatro histórias de uma saga de três passos, uma por linha: a primeira com T1, T2 e T3 em azul; as outras param em T2, T1 ou antes do começo e voltam com C2 e C1 em rosa" legenda="Uma saga de três passos admite quatro histórias. Leia cada linha da esquerda para a direita. Azul é passo feito, rosa é compensação. Nenhuma linha termina com um passo sem par, exceto a primeira, em que todos foram feitos."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><g font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3"><rect x="14" y="16" width="56" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="42" y="41">T1</text><rect x="84" y="16" width="56" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="112" y="41">T2</text><rect x="154" y="16" width="56" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="182" y="41">T3</text><rect x="14" y="78" width="56" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="42" y="103">T1</text><rect x="84" y="78" width="56" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="112" y="103">T2</text><rect x="154" y="78" width="56" height="38" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2" stroke-dasharray="5 3"/><text x="182" y="103">C2</text><rect x="224" y="78" width="56" height="38" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2" stroke-dasharray="5 3"/><text x="252" y="103">C1</text><rect x="14" y="140" width="56" height="38" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="42" y="165">T1</text><rect x="84" y="140" width="56" height="38" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2" stroke-dasharray="5 3"/><text x="112" y="165">C1</text></g><g font-size="15" fill="#a9b7c6"><text x="222" y="41">tudo concluído</text><text x="290" y="103">T3 recusou</text><text x="152" y="165">T2 recusou</text><text x="14" y="227">nada aconteceu: T1 recusou</text></g><path d="M14 200H386" stroke="#334155" stroke-width="1.5"/></svg>
```

## A ideia veio da contabilidade antes de chegar aos microsserviços

Jim Gray descreveu a compensação em 1981, seis anos antes do nome "saga". O ponto de partida dele são os livros contábeis: um registro errado não é alterado, recebe uma anotação e um lançamento compensatório novo, e por isso os livros são uma história completa [@gray1981, p. 7]. É a mesma regra do conserto da primeira passada, em que o estorno entra como lançamento.

No mesmo texto, Gray usa uma agência de viagens que negocia com companhias aéreas, locadoras e hotéis. Cada organização enxerga uma transação completa. Quem viaja enxerga uma só. A agência não pode cancelar sozinha o que o hotel já confirmou, então precisa de uma transação que reverta a anterior [@gray1981, p. 17]. Ele separa ainda as **ações reais**, que podem ser adiadas mas não desfeitas [@gray1981, p. 18]. Essa categoria é o motivo de existir um pivô.

A linha do tempo ajuda a ver o que cada grupo acrescentou:

| Obra | O que trouxe | O que muda para quem projeta |
|---|---|---|
| Gray, 1981 | Compensação como lançamento novo; ações reais | Separe o que se reverte do que só se adia |
| Garcia-Molina, 1983 | Conhecimento da aplicação para aceitar ordens não serializáveis, com contrapassos | Quem conhece o negócio informa o que pode se misturar |
| Garcia-Molina e Salem, 1987 | A saga e um componente que a executa e recupera | Existe um diário e alguém que o lê depois da queda |
| Korth, Levy e Silberschatz, 1990 | Modelo formal do que é compensar bem | A pergunta certa é o que acontece com quem leu o meio |
| Zhang e outros, 1994 | Semiatomicidade em bancos autônomos | A ordem de confirmação entre os passos vira regra de projeto |
| Frank e Zahle, 1998 | Contramedidas para a falta de isolamento, em uso em um banco | Isolamento passa a ser trabalho da aplicação |

As linhas de 1983, 1994 e 1998 resumem apenas o que os resumos dessas obras afirmam [@garciamolina1983; @zhang1994; @frank1998]. O último caso merece nota: os autores contam que o maior banco da Dinamarca construiu todas as suas aplicações com os métodos descritos [@frank1998]. A técnica rodava em produção bancária muito antes da palavra microsserviço.

## Os autores discordam sobre o que é compensar bem

Garcia-Molina e Salem dizem que a compensação desfaz **do ponto de vista semântico** e não precisa devolver o banco ao estado anterior [@garciamolina1987, p. 2-3]. É uma definição por intenção. Ela não dá um teste para saber se uma compensação concreta está certa.

Korth, Levy e Silberschatz dão esse teste. Chamam de **dependentes** as transações que leram algo escrito por $T$, e perguntam se o resultado final é igual ao de um mundo em que $T$ nunca existiu e só as dependentes rodaram [@korth1990, p. 96-97]. Quando é igual, a história é **sã** (em inglês, *sound*). Em seguida mostram que exigir isso sempre seria demais, e propõem versões aproximadas [@korth1990, p. 102-103].

Bruni, Melgratti e Montanari tratam o assunto como linguagem de programação: constroem uma hierarquia de cálculos que começa só com sequência e ganha paralelismo, aninhamento, compensação programável e exceções [@bruni2005]. Schuldt e coautores olham o conjunto de processos concorrentes e propõem um modelo único para concorrência e recuperação [@schuldt2002].

Um livro atual de arquitetura volta à ideia que o artigo de 1987 evitou. Ford e coautores descrevem a compensação como reverter a escrita, até apagando a linha inserida, para tentar levar os dados ao estado de antes [@ford2022, p. 327]. Em um extrato, apagar a linha é o que não se pode fazer.

::: debate Três perguntas diferentes com o mesmo nome
**Garcia-Molina e Salem** perguntam se a saga chega ao fim. **Korth e coautores** perguntam se quem leu o meio do caminho saiu ileso. **Schuldt e coautores** perguntam se vários processos juntos se comportam bem. Uma saga pode passar na primeira e falhar nas outras duas. Quando alguém disser "a saga garante consistência", pergunte qual das três foi verificada. Esta comparação é da aula; os autores não a fazem nesses termos.
:::

Os livros de projeto também não usam a palavra do mesmo jeito:

| Livro | O que chama de saga |
|---|---|
| Richards e Ford, 2020 | um serviço mediador que chama os outros e manda desfazer quando um falha [@richardsford, p. 261-262] |
| Ford e outros, 2022 | oito combinações de comunicação, consistência e coordenação; a tradicional é uma delas [@ford2022, p. 324-325] |
| Khononov, 2021 | um fluxo simples, que casa cada evento com um comando [@khononov2021, p. 150] |

Khononov tira do nome o que decide: se há `if` para escolher o próximo passo, ele chama de gestor de processo [@khononov2021, p. 151]. Pela leitura da aula, o código da primeira passada, que escolhe entre voltar e repetir, já cairia nesse segundo nome. Seguimos a definição de 1987, que não faz o corte.

## Quatro vizinhos que não são compensação

| Mecanismo | Quando age | Outros viram o meio? | Quem escreve a volta |
|---|---|---|---|
| Rollback do banco | Antes de confirmar | Não, no isolamento usual | O próprio banco, pelo log |
| Confirmação em duas fases | Antes de confirmar em todos | Não; quem depende espera | O protocolo |
| Tentar, confirmar, cancelar | Entre a reserva e a confirmação | Veem a reserva, com nome | A aplicação, com um estado próprio |
| Compensação | Depois de confirmar | Sim | A aplicação, com uma regra de negócio |

A terceira linha é a operação **tentativa** de Pat Helland: uma parte pede um compromisso e deixa aberta a possibilidade de cancelar, e a incerteza fica registrada como estoque reservado ou crédito alocado [@helland2007, p. 9-10 do PDF]. A diferença para a compensação pura está no que as outras pessoas veem. Uma reserva visível diz "isto pode mudar". Um débito visível não diz nada.

A tese de Kakugawa, da USP, mostra a mesma preferência em outro cenário. Ao analisar uma proposta em que cada serviço mantém uma lista de escritas prévias, ela observa que desistir passa a ser retirar o item da lista, sem atividade compensatória [@kakugawa2016, p. 40 do PDF]. O custo aparece logo depois: em estágios desse tipo, um pedido pode sofrer inanição, ou seja, esperar para sempre por um recurso [@kakugawa2016, p. 41 do PDF].

# imagine

## A festa esconde quem já recebeu o convite

A analogia acerta no principal: ligar para o salão é uma ação nova, e o extrato guarda as duas. Ela engana em três pontos.

**A festa tem uma organizadora só.** Você lembra quem já contratou. Um programa que cai no meio não lembra de nada que não esteja em disco. A lista de ligações por fazer é a peça central da saga, e a história da festa a trata como óbvia.

**As ligações são atendidas.** Na festa, o bufê responde "cancelado". Em rede, a ligação pode cair depois que o bufê anotou e antes de você ouvir. Você não sabe se cancelou. Repetir a ligação só é seguro se o bufê reconhecer que é a mesma festa.

**Os convidados somem da conta.** Alguém comprou passagem porque recebeu o convite. Desmarcar o salão não devolve essa passagem. No vocabulário de Korth e coautores, essa pessoa é uma transação dependente, e o caso deles é parecido: uma compra desfeita já pode ter disparado um pedido ao fornecedor e posto a cliente em uma lista de correspondência [@korth1990, p. 96]. Desfazer a compra não decide sozinho o que fazer com o pedido e com a lista.

# preveja

## Os erros de previsão mais prováveis têm a mesma raiz

Não encontrei experimento que meça como as pessoas erram ao prever o comportamento de uma saga. A lista a seguir é inferência desta aula, a partir dos avisos que os textos técnicos repetem. Avisos repetidos são sinal de erro comum, não medida de frequência.

**"Se compensou, voltou ao começo."** O exemplo clássico contra essa ideia é um voo com 100 lugares, 95 já reservados. $T$ reserva 5. Outra pessoa pede 3 e é recusada, porque o voo encheu. Depois $T$ é compensada. O contador de reservas volta a 95, mas a recusa continua contada, e a pessoa recusada foi embora [@korth1990, p. 102]. Os autores consideram o resultado aceitável, embora não seja igual ao de um mundo sem $T$.

```python rodar
def reservar(s, n):
    if s["reservados"] + n <= 100:
        return {**s, "reservados": s["reservados"] + n}
    return {**s, "recusas": s["recusas"] + 1}


def cancelar(s, n):
    return {**s, "reservados": s["reservados"] - n}


inicio = {"reservados": 95, "recusas": 10}
com_saga = cancelar(reservar(reservar(inicio, 5), 3), 5)
sem_saga = reservar(inicio, 3)
print("com a saga compensada:", com_saga)
print("se ela não existisse: ", sem_saga)
```

Preveja antes de olhar: a compensação apagou o efeito da saga? O contador que ela tocou, sim. O efeito que ela teve sobre a outra pessoa, não.

**"Falha quer dizer que não fez."** Um passo que não respondeu pode ter feito, não ter feito ou ainda estar fazendo. [aula:falhaparcial] trata esse estado. Na saga ele tem uma consequência própria: a lista do que compensar precisa incluir o passo **duvidoso**, e não só os confirmados.

**"A ordem inversa é obrigatória."** Ela vem da definição para sagas em sequência. Em sagas com ramos paralelos, só a ordem dentro de cada ramo e os pontos de separação e junção limitam a compensação [@garciamolina1987, p. 12]. A documentação da Azure também diz que os passos de volta podem ocorrer em outra ordem ou em paralelo, e sugere tratar antes o dado mais sensível a inconsistência [@azurecompensa]. Na parte "Linha a linha" há uma condição exata.

**"Chamar a compensação de novo é perigoso."** Depende de quem a executa. A linguagem WS-BPEL resolve isso na especificação: tentar compensar um escopo cuja compensação já rodou, ou nunca foi instalada, equivale a uma atividade vazia [@wsbpel2007]. Fora de um motor assim, a proteção é sua, com a chave por saga e passo do desafio.

# rodar

## A posição da recusa muda o custo, e dá para calcular quanto

O código da primeira passada mostra que o lugar da falha decide a direção. Falta a pergunta de quem projeta: em que ordem pôr os passos que podem ser recusados?

Suponha $m$ passos antes do pivô, sem dependência entre si. O passo $i$ é recusado com probabilidade $f_i$, independente dos outros, e fazer mais desfazer custa $w_i$. O custo $w_i$ só é jogado fora quando o passo $i$ deu certo e **algum passo posterior** recusou. Uma recusa não custa nada além da espera. O desperdício esperado é:

$$ E = \sum_{j=1}^{m} \left(\prod_{k<j}(1-f_k)\right) f_j \sum_{i<j} w_i $$

::: teorema Ordem de menor desperdício
Com recusas independentes e $0 < f_i < 1$, o desperdício esperado é mínimo quando os passos ficam em ordem crescente do índice

$$ r_i = \frac{w_i\,(1-f_i)}{f_i} $$
:::

::: demonstracao
Troque dois passos vizinhos, $a$ e depois $b$. Seja $Q$ a probabilidade de chegar ao par e $K$ o custo já acumulado. O que vem depois do par não muda, porque a probabilidade de passar pelos dois é $(1-f_a)(1-f_b)$ e o custo acumulado é $K+w_a+w_b$ nas duas ordens.

Com $a$ primeiro, a contribuição do par é $Q\,[f_a K + (1-f_a) f_b (K + w_a)]$. Com $b$ primeiro, é $Q\,[f_b K + (1-f_b) f_a (K + w_b)]$. Os termos em $K$ somam $f_a+f_b-f_af_b$ nos dois casos e se cancelam. Sobra que $a$ primeiro não é pior exatamente quando $(1-f_a) f_b w_a \le (1-f_b) f_a w_b$. Divida por $f_a f_b$, que é positivo: $r_a \le r_b$.

Uma ordem com um par vizinho fora do lugar pode, então, ser trocada sem piorar. Repetindo, chega-se à ordem crescente sem nunca aumentar $E$. Logo ela é mínima.
:::

O resultado e a prova são desta aula; a técnica de trocar vizinhos é comum em problemas de sequência. O índice traduz uma intuição: vem antes o que é **barato de desfazer e provável de recusar**. Confira por força bruta, com números inventados:

```python rodar
from itertools import permutations

passos = {
    "validar cadastro": (1, 0.10),
    "reservar limite": (4, 0.05),
    "cobrar tarifa": (6, 0.02),
    "analisar crédito": (9, 0.30),
}


def desperdicio(ordem):
    chance, feito, total = 1.0, 0, 0.0
    for nome in ordem:
        custo, recusa = passos[nome]
        total += chance * recusa * feito
        chance *= 1 - recusa
        feito += custo
    return total


def indice(nome):
    custo, recusa = passos[nome]
    return custo * (1 - recusa) / recusa


todas = sorted(permutations(passos), key=desperdicio)
for nome in sorted(passos, key=indice):
    print(f"{nome}: índice {indice(nome):.1f}")
print("melhor:", round(desperdicio(todas[0]), 3), todas[0])
print("pior:  ", round(desperdicio(todas[-1]), 3), todas[-1])
print("o índice achou a melhor:", tuple(sorted(passos, key=indice)) == todas[0])
```

A melhor ordem desperdiça 0,753 por saga e a pior 4,325, quase seis vezes mais, com os mesmos quatro passos. Repare que a tarifa vai para o fim. Ela custa menos que a análise para desfazer, mas quase nunca é recusada, então pôr dinheiro da pessoa em movimento cedo não ajuda a descobrir nada.

```svg alt="Duas barras horizontais comparam o desperdício esperado por saga: 0,753 na melhor ordem e 4,325 na pior" legenda="Mesmos passos, ordens opostas. O comprimento é o desperdício esperado por saga, na unidade de custo inventada do exemplo. A ordem de baixo cobra e reserva antes de perguntar o que mais costuma recusar."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><g fill="#e6edf3" font-size="16" font-weight="700"><text x="14" y="30">Melhor ordem</text><text x="14" y="126">Pior ordem</text></g><g fill="#a9b7c6" font-size="15"><text x="14" y="52">cadastro, análise, limite, tarifa</text><text x="14" y="148">tarifa, limite, análise, cadastro</text></g><rect x="14" y="62" width="52" height="28" rx="5" fill="#34d399"/><rect x="14" y="158" width="300" height="28" rx="5" fill="#fb8b8b"/><g font-size="17" font-weight="700" fill="#e6edf3"><text x="76" y="82">0,753</text><text x="324" y="178">4,325</text></g></svg>
```

::: limite Onde a conta deixa de valer
As recusas foram supostas independentes. Quem não passa no cadastro também tende a não passar na análise, e isso muda os números. Os passos também podem ter dependência: não se reserva limite sem saber qual é. Nesse caso, use o índice para ordenar só o que é livre. E $w_i$ precisa incluir o que não aparece em servidor nenhum: o susto de ver uma cobrança e depois um estorno.
:::

## A janela visível cresce com a duração, não com o número de passos

Entre um passo e a sua volta, outras operações podem tocar no mesmo dado. Se elas chegam a uma taxa $\mu$ por hora, sem combinar entre si (um processo de Poisson), e a janela dura $W$, a chance de pelo menos uma cair dentro é:

$$ P = 1 - e^{-\mu W} $$

Com duas operações por hora na conta, uma janela de 5 minutos dá $1-e^{-1/6} \approx 0{,}154$. Uma janela de 3 horas dá $1-e^{-6} \approx 0{,}998$. A conclusão prática contraria um hábito: cortar passos rápidos quase não reduz o risco. O que reduz é tirar a **espera** de dentro da janela, pondo a análise demorada antes do primeiro passo visível.

O modelo é grosseiro. Contas de pessoas têm horários de pico e operações em rajada, e a taxa que importa é a das operações que **conflitam**, não a de todas.

## Insistir ou voltar é uma aposta sobre o tipo da falha

Antes do pivô, a saga tem uma escolha a cada falha: tentar o passo outra vez ou compensar. A primeira passada supôs que falhar é "recusar de vez". Na prática, o coordenador não sabe se o erro é passageiro ou permanente, e cada nova falha é uma pista.

Seja $\pi$ a crença de que a falha é passageira, $q$ a chance de acerto por tentativa nesse caso, $c$ o custo de uma tentativa e $G$ o ganho de concluir: a venda mantida mais a compensação evitada. Depois de uma falha, a regra de Bayes atualiza a crença:

$$ \pi' = \frac{\pi(1-q)}{\pi(1-q) + (1-\pi)} $$

::: teorema Quando parar de insistir
Se as tentativas são independentes e os custos são constantes, a melhor regra é tentar enquanto $\pi\, q\, G > c$ e compensar na primeira vez em que isso deixar de valer.
:::

::: demonstracao
Como $0<q<1$, cada falha reduz a crença: $\pi' < \pi$ sempre que $0<\pi<1$. Se $\pi q G > c$, uma tentativa seguida de desistência já tem ganho esperado positivo, $\pi q G - c$, então parar agora não é o melhor. Se $\pi q G \le c$, a tentativa atual não tem ganho esperado positivo, e as futuras têm menos ainda, porque a crença só cai com novas falhas. Qualquer plano que continue soma parcelas que não são positivas. Parar é o melhor.
:::

```python rodar
def tentativas(crenca, acerto, ganho, custo):
    n = 0
    while crenca * acerto * ganho > custo:
        n += 1
        falhou = crenca * (1 - acerto)
        crenca = falhou / (falhou + 1 - crenca)
    return n, crenca


for inicial in (0.99, 0.90, 0.50):
    n, final = tentativas(inicial, acerto=0.6, ganho=40, custo=1)
    print(f"crença inicial {inicial:.2f}: até {n} tentativas, crença final {final:.3f}")
```

Os números são inventados, mas o formato do resultado serve. Mesmo quem tem 99% de certeza de que o erro passa não deve insistir para sempre. O custo $c$ inclui a janela aberta: cada tentativa dá tempo para mais alguém ler o dado que talvez volte. A prova e o modelo são da aula.

Depois do pivô a conta muda de natureza. Não há compensação para comparar, então a escolha passa a ser entre repetir e chamar uma pessoa.

## O que já foi medido em laboratório

A tese de Psarakis, na universidade de Delft, implementou saga e confirmação em duas fases no mesmo motor e comparou as duas com transferências entre contas [@psarakis2025, p. 60-62 do PDF]. Três achados interessam aqui.

- Com poucas contas (100 e 2.000), a saga teve vazão bem maior. O autor atribui isso a dois motivos: ela pode agrupar chamadas, por não exigir isolamento, e as travas da outra limitam a vazão.
- Com 5.000 a 10.000 contas, as duas ficaram **comparáveis**, embora a confirmação em duas fases dê garantias mais fortes. Havia menos disputa pela mesma conta.
- Com 5.000 contas e só transferências, passar de 25% para 75% de operações revertidas derrubou a vazão da saga em 18%. Ainda assim ela ficou 20% acima da alternativa no pior caso.

O segundo achado é o que mais gente ignora. A vantagem de velocidade da saga depende de disputa. Sem disputa, você paga a falta de isolamento e recebe pouco em troca.

::: limite Até onde esses números vão
As chaves foram sorteadas de modo uniforme, e o texto avisa que cargas reais podem ser concentradas em poucas contas [@psarakis2025, p. 61 do PDF]. Cada saga tinha dois participantes no mesmo motor, em milissegundos. O experimento não diz nada sobre passos que esperam uma pessoa por horas, que são o caso para o qual a saga foi proposta.
:::

A dissertação de Tikir, na universidade de Tallinn, compara três versões do mesmo sistema de pedidos: confirmação em duas fases, saga com coordenador e saga coreografada. Cada versão recebeu 100 pessoas simuladas por um minuto, em dez repetições, em um só computador [@tikir2024, p. 50-53].

| Medida | Duas fases | Saga com coordenador | Saga coreografada |
|---|---|---|---|
| Pedidos por segundo | 48,9 | 53,6 | 74,6 |
| Resposta com sucesso, sob carga | 70 ms | 67 ms | 40 ms |
| Resposta quando o último passo falha, sob carga | 32 ms | 85 ms | 30 ms |
| Uso total de processador | 10,5% | 14,4% | 12,1% |

A terceira linha mostra o preço da compensação: na versão com coordenador, falhar no fim demora mais que concluir. O desenho do experimento limita a leitura. As duas sagas usam mensagens assíncronas e a de duas fases usa chamadas síncronas, então estilo e meio de comunicação variam juntos. Todos os serviços dividem a mesma máquina, sem rede real. A autoria também calcula o ganho sobre o maior valor: diz que a coreografada processa 34% a mais que a de duas fases, e a conta usual, $74{,}6/48{,}9$, dá 53% a mais.

O resultado também contraria uma previsão. Ford e coautores esperam que, sem coordenador, o caminho do erro fique mais lento, porque os serviços precisam se acertar entre si [@ford2022, p. 332-333]. Aqui foram 30 ms contra 85 ms. Não é refutação: a previsão trata de chamadas síncronas. É um lembrete de que as notas do livro são julgamento, sem medição nessas páginas.

Os dois trabalhos não se contradizem. Em Delft, com pouca disputa, a vantagem da saga some. Em Tallinn, ela aparece, mas junto com a troca do meio de comunicação. Nenhum dos dois mede o custo que esta aula considera central: quantas pessoas decidiram com base em um dado que voltou atrás.

# linhas

## O histórico em disco tem de ser escrito antes do efeito

Na primeira passada, o histórico recebe o passo depois que ele deu certo. Em memória, isso funciona. Em disco, há um instante perigoso: o efeito aconteceu e o registro ainda não. Uma queda ali deixa um efeito que ninguém sabe compensar.

O componente descrito em 1987 grava cada comando da saga no log **antes** de agir, com os parâmetros da compensação. Depois de uma queda, ele lê o log, acha as sagas sem registro de fim e continua dali [@garciamolina1987, p. 7-8]. O artigo também descreve a versão que hoje chamaríamos de biblioteca: rotinas que gravam em tabelas comuns e um processo sempre ativo, o *saga daemon*, que varre essas tabelas [@garciamolina1987, p. 11]. O coordenador moderno é parente direto desse processo.

O programa abaixo derruba a saga em **todos** os instantes possíveis e mostra o que sobra depois da recuperação.

```python rodar
class Queda(Exception):
    pass


PASSOS = ["reservar", "cobrar"]


def rodar(anota_antes, cai_em):
    efeitos, diario, relogio = set(), [], [0]

    def instante():
        relogio[0] += 1
        if relogio[0] == cai_em:
            raise Queda

    try:
        for passo in PASSOS:
            if anota_antes:
                diario.append(("vou fazer", passo))
                instante()
            efeitos.add(passo)
            instante()
            diario.append(("feito", passo))
            instante()
        return "concluída"
    except Queda:
        marca = "vou fazer" if anota_antes else "feito"
        for tipo, passo in reversed(diario):
            if tipo == marca:
                efeitos.discard(passo)
        return "limpa" if not efeitos else "sobrou " + ", ".join(sorted(efeitos))


for anota_antes, instantes in ((False, 4), (True, 6)):
    print("anota antes do efeito:", anota_antes)
    for k in range(1, instantes + 1):
        print("  queda no instante", k, "->", rodar(anota_antes, k))
```

Anotando só depois, duas das quatro quedas deixam sobra. Anotando a intenção antes, nenhuma das seis deixa. O preço está em uma palavra do código: `discard`. Ela aceita remover o que não existe. A recuperação agora compensa também passos que **talvez não tenham ocorrido**, então toda compensação precisa responder bem a "não há nada para desfazer".

```svg alt="Linha do tempo com três marcas: anotar vou fazer, efeito e anotar feito. A faixa entre o efeito e a segunda anotação está em vermelho, com o texto o diário não sabe" legenda="O tempo anda para a direita. Uma queda na faixa vermelha deixa um efeito sem registro de conclusão. Só a anotação da esquerda, feita antes, avisa que é preciso conferir."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><rect x="190" y="70" width="110" height="50" fill="#4a2327"/><path d="M20 95H380" stroke="#a9b7c6" stroke-width="2.5"/><path d="M382 95l-12 -7v14z" fill="#a9b7c6"/><circle cx="70" cy="95" r="9" fill="#34d399"/><circle cx="190" cy="95" r="9" fill="#facc15"/><circle cx="300" cy="95" r="9" fill="#6aaeff"/><g font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="70" y="50">vou fazer</text><text x="190" y="50">efeito</text><text x="300" y="50">feito</text></g><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="70" y="146">no diário</text><text x="190" y="146">no serviço</text><text x="300" y="146">no diário</text></g><text x="245" y="186" font-size="16" font-weight="700" fill="#fb8b8b" text-anchor="middle">aqui, o diário não sabe</text><path d="M245 168V124" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/></svg>
```

## A volta pode chegar antes da ida

Compensar o que talvez não tenha ocorrido abre uma corrida nova. O pedido de reserva ficou preso na rede. O coordenador desistiu e mandou cancelar. O cancelamento chega primeiro, não acha nada e responde bem. Depois chega a reserva atrasada, e o serviço a aceita. A saga terminou como compensada e há um limite preso que ninguém vai soltar.

```python rodar
def servico(lembra_cancelados):
    reservas, cancelados = set(), set()

    def cancelar(saga):
        if lembra_cancelados:
            cancelados.add(saga)
        if saga not in reservas:
            return "nada a cancelar"
        reservas.remove(saga)
        return "cancelada"

    def reservar(saga):
        if saga in cancelados:
            return "recusada, saga já cancelada"
        reservas.add(saga)
        return "reservada"

    return reservar, cancelar, reservas


for lembra in (False, True):
    reservar, cancelar, reservas = servico(lembra)
    print("lembra cancelados:", lembra)
    print("  1º cancelar:", cancelar("s1"))
    print("  2º reservar:", reservar("s1"))
    print("  presas no fim:", sorted(reservas))
```

A proteção é guardar o cancelamento mesmo quando não há o que cancelar. A especificação MicroProfile LRA chega a uma regra vizinha: o participante que sabe que nunca conseguirá compensar deve lembrar disso até ser avisado de que pode esquecer, porque a entrega de mensagens não é garantida [@lra2023]. Lembrar tem custo e prazo. O registro só pode ser apagado quando o maior atraso possível da rede e das filas já passou, e esse máximo é uma decisão sua.

Um caso só não convence. Suponha que cada mensagem possa chegar duas vezes e em qualquer ordem. São duas reservas e dois cancelamentos da mesma saga, ou seja, seis ordens diferentes. Como a saga foi cancelada, nenhuma delas deveria deixar reserva.

```python rodar
from itertools import permutations


def fica_presa(mensagens, lembra_cancelados):
    reservado = cancelado = False
    for mensagem in mensagens:
        if mensagem == "cancelar":
            reservado, cancelado = False, True
        elif not (lembra_cancelados and cancelado):
            reservado = True
    return reservado


ordens = set(permutations(["reservar", "reservar", "cancelar", "cancelar"]))
for lembra in (False, True):
    ruins = sum(fica_presa(ordem, lembra) for ordem in ordens)
    print(
        "lembra cancelados:", lembra, "->", ruins, "de", len(ordens), "ordens deixam reserva presa"
    )
```

Sem a lembrança, metade das ordens termina mal: todas em que a última mensagem é uma reserva. Com ela, nenhuma. Este é um bom teste para qualquer participante de saga, e cabe em poucas linhas porque o número de ordens é pequeno. Enumerar todas é mais forte que sortear algumas.

## Uma compensação é sã quando comuta com o que veio no meio

Agora a pergunta de Korth e coautores, em uma versão pequena o bastante para provar aqui. Trate cada operação como uma função que recebe um estado e devolve outro. Duas operações **comutam** quando a ordem não muda o resultado.

::: teorema Compensação sã por comutação
Seja $T$ um passo e $C$ a sua compensação, com $C(T(s)) = s$ para todo estado $s$. Sejam $d_1, \dots, d_m$ operações de outras transações executadas entre $T$ e $C$. Se $C$ comuta com cada $d_i$, e se as mesmas $d_i$ seriam executadas sem a saga, então o estado final é igual ao de um mundo em que $T$ e $C$ nunca existiram.
:::

::: demonstracao
A história é $T, d_1, \dots, d_m, C$. Como $C$ comuta com $d_m$, a história $T, d_1, \dots, C, d_m$ leva ao mesmo estado. Repita com $d_{m-1}$ e siga até $d_1$. Depois de $m$ trocas a história é $T, C, d_1, \dots, d_m$. Pela hipótese, $T$ seguido de $C$ devolve o estado inicial $s$. Resta $d_1, \dots, d_m$ aplicado a $s$, que é a história sem a saga.
:::

A forma geral é o Teorema 1 do artigo de 1990 [@korth1990, p. 101]. A segunda hipótese, "as mesmas $d_i$ seriam executadas", parece detalhe e é o ponto mais frágil. Um programa com `if` escolhe a operação conforme o que leu. Os autores insistem nisso: por essa razão tratam transações como programas, e não como listas de leituras e escritas [@korth1990, p. 97 e 101].

Os quatro casos abaixo testam as duas hipóteses.

```python rodar
def somar(n):
    return lambda s: {**s, "saldo": s["saldo"] + n}


def fixar(n):
    return lambda s: {**s, "saldo": n}


def render(s):
    return {**s, "saldo": round(s["saldo"] * 1.10, 2)}


def sacar_90(s):
    if s["saldo"] >= 90:
        return {**s, "saldo": s["saldo"] - 90}
    return {**s, "recusas": s["recusas"] + 1}


inicio = {"saldo": 100, "recusas": 0}
tarifa = somar(-20)
casos = [
    ("depósito de 30", somar(30), "somar 20", somar(20)),
    ("depósito de 30", somar(30), "voltar a 100", fixar(100)),
    ("rendimento de 10%", render, "somar 20", somar(20)),
    ("saque de 90, com teste", sacar_90, "somar 20", somar(20)),
]
for nome, outra, volta, compensa in casos:
    com_saga = compensa(outra(tarifa(inicio)))
    sem_saga = outra(inicio)
    print(
        f"{nome} + {volta}: {com_saga['saldo']} contra {sem_saga['saldo']},",
        "sã" if com_saga == sem_saga else "não sã",
    )
```

O primeiro caso é o conserto da primeira passada: somas comutam. O segundo é o erro da foto antiga. O terceiro surpreende: devolver os 20 deixa a pessoa com 108 em vez de 110, porque os 2 de rendimento sobre a tarifa nunca foram pagos. O quarto viola a outra hipótese, já que sem a saga o saque teria sido aceito.

Repare no que a prova não pede: ela não exige que $T$ comute com ninguém. Os autores preferem pôr a exigência em $C$ porque a compensação é menos exposta a quem usa o sistema [@korth1990, p. 101]. É um conselho de projeto útil. Quando não puder mudar o produto, mude a forma da volta.

## A ordem de volta só importa entre passos que não comutam

O mesmo raciocínio responde à dúvida da ordem inversa. Se $C_1$ e $C_2$ comutam, tanto faz. Se não comutam, a ordem inversa é a que mantém cada $C_i$ agindo sobre o estado que o seu $T_i$ deixou.

Com ramos paralelos, troque "sequência" por "dependência". Desenhe uma seta de $A$ para $B$ quando $B$ precisou de $A$. Compense em qualquer ordem que respeite as setas ao contrário. O artigo de 1987 dá o caso particular: todas as compensações de um processo filho vêm antes das compensações do que o pai fez antes de criá-lo. Ele acrescenta que, se $T_2$ leu um dado de $T_1$ em um processo paralelo, compensar $T_1$ não obriga a compensar $T_2$ primeiro [@garciamolina1987, p. 12].

Uma armadilha fica escondida em ferramentas. A especificação LRA chama os participantes em ordem inversa, mas avisa em nota que isso não garante compensações em sequência estrita: um participante pode responder que ainda está compensando e terminar depois [@lra2023]. Se a sua regra depende da ordem, espere a **conclusão** de cada volta, e não a resposta à chamada.

## O formato compensável, pivô, repetível é o único que sempre termina bem

A primeira passada recomenda pôr antes do pivô tudo que pode ser recusado. Dá para provar que essa forma é necessária, e não uma preferência. Classifique cada passo:

- **C**, compensável: pode ser recusado e tem uma volta que um dia conclui.
- **P**, pivô: pode ser recusado e não tem volta.
- **R**, repetível: um dia conclui, se repetido, e não tem volta.

Os três papéis e a ordem entre eles vêm do modelo de Frank e Zahle. Em um artigo de 2004, Frank descreve o pivô como a parte que decide o destino da transação global, com as compensáveis sempre antes e as repetíveis depois [@frank2004, p. 224]. A página da Azure usa os mesmos nomes [@azuresaga]. Frank mostra que a ordem funciona. A formulação abaixo acrescenta a volta: fora dela, sempre há uma execução que termina mal. Essa prova é da aula.

::: teorema Forma que sempre termina
Uma saga em sequência termina, para toda combinação de recusas, em "tudo feito" ou "tudo compensado" se e somente se a sequência de tipos tem a forma: zero ou mais C, no máximo um P, zero ou mais R.
:::

::: demonstracao
**A forma é suficiente.** Considere a primeira recusa definitiva. Ela não ocorre em um R, por definição. Se ocorre em um C ou no P, todos os passos anteriores são C, porque a forma não põe P nem R antes deles. Todos têm volta que conclui, e a saga termina compensada. Se não há recusa, termina feita.

**Fora da forma, algo pode sobrar.** Se a sequência não tem a forma, existe um passo que pode ser recusado (C ou P) depois de um passo sem volta (P ou R). Escolha a execução em que tudo dá certo até esse passo e ele é recusado de vez. O passo sem volta está feito e não pode ser compensado. O passo recusado não será feito. A saga não está em nenhum dos dois finais.
:::

```python rodar
from itertools import product


def sempre_termina(tipos):
    for recusas in product([False, True], repeat=len(tipos)):
        feitos = []
        for tipo, recusou in zip(tipos, recusas):
            if recusou and tipo != "R":
                if any(feito != "C" for feito in feitos):
                    return False
                break
            feitos.append(tipo)
    return True


boas = ["".join(t) for t in product("CPR", repeat=3) if sempre_termina(t)]
print(len(boas), "de 27 sequências:", boas)
```

Das 27 sequências de três passos, sete servem, e são exatamente as da forma. Nenhum coordenador, por mais confiável, conserta as outras vinte. É uma propriedade do **negócio**, e por isso a conversa sobre a ordem acontece com quem conhece o produto.

O teorema também mostra onde está a parte difícil. "Um dia conclui" é uma hipótese forte. O artigo de 1987 a escreve em nota de rodapé: para a recuperação só para a frente, é preciso supor que todo passo acabará dando certo se for repetido o bastante [@garciamolina1987, p. 9]. "Quebre de propósito" começa quando essa suposição cai.

## O dinheiro no meio do caminho precisa de um lugar

A saga libera cada banco logo, então uma auditoria pode rodar entre dois passos. Se o valor saiu de uma conta e ainda não chegou à outra, a soma não fecha. A solução de 1987 é guardar o valor em trânsito **no próprio banco**, em uma relação criada para isso, e avisar quem precisa ver o total [@garciamolina1987, p. 15]. Os autores recomendam desenhar esse lugar desde o começo.

```sql rodar
create table lancamentos (passo int, conta text, valor int);
insert into lancamentos values
  (0, 'origem', 100), (0, 'destino', 40),
  (1, 'origem', -50), (1, 'em trânsito', 50),
  (3, 'em trânsito', -50), (3, 'destino', 50);

select p.passo,
       sum(l.valor) filter (where l.conta <> 'em trânsito') as so_as_contas,
       sum(l.valor) as com_transito
from range(0, 4) as p(passo)
join lancamentos l on l.passo <= p.passo
group by p.passo
order by p.passo;
```

Nos passos 1 e 2, quem soma só as contas perde 50. Quem inclui o trânsito vê 140 o tempo todo. O estado intermediário continua visível, mas agora tem **nome** e entra na conta. O mesmo recurso serve para crédito reservado, pedido em separação e vaga pendente.

## As contramedidas trocam isolamento por informação

A documentação da Azure lista três anomalias comuns: atualização perdida, leitura suja e leitura que muda entre dois passos. Lista também contramedidas [@azuresaga]. O resumo de Frank e Zahle já tratava o isolamento como algo que a aplicação implementa com contramedidas [@frank1998]. A tabela junta a lista ao que esta aula provou.

| Contramedida | O que faz | Qual hipótese ela protege | O que cobra |
|---|---|---|---|
| Trava semântica | Marca o dado como "em andamento" | Quem lê sabe que pode mudar | Alguém espera ou é recusado; pode haver impasse |
| Atualização comutativa | Soma e subtrai, sem fixar valor | $C$ comuta com o meio | Nem toda regra é soma |
| Visão pessimista | Tira opções cedo, nos compensáveis, e devolve opções tarde, nos repetíveis | Quem lê o meio vê menos do que existe, nunca mais | Muda a ordem do negócio e recusa vendas possíveis |
| Reler o valor | Confere antes de gravar | A decisão usa dado atual | Recomeços sob disputa |
| Registro de versões | Guarda as operações e as aplica na ordem certa | Ida e volta trocadas | Espaço e prazo de guarda |
| Escolha por risco | Saga no valor baixo, transação no alto | Limita o prejuízo | Dois caminhos para manter |

A regra da visão pessimista é de Frank: no estoque, a baixa vai em um passo compensável e a entrada vai em um repetível, para que ninguém use uma informação otimista demais [@frank2004, p. 225]. O artigo é direto sobre o ponto de partida: em bancos assim, a consistência clássica não é uma propriedade útil, porque o banco quase sempre está inconsistente [@frank2004, p. 224].

Nenhuma linha devolve o isolamento. Cada uma protege uma hipótese e deixa as outras descobertas. A primeira trava semântica mal desenhada também traz de volta o impasse, tema do último exercício.

# quebre

## A compensação que falha é um estado, não uma exceção

O artigo de 1987 já perguntava o que acontece quando a compensação encontra um erro no próprio código. A resposta é direta: o sistema fica preso, porque não consegue abortar nem completar. Os autores oferecem duas saídas. Uma é ter um bloco alternativo de código. A outra é a intervenção manual, que eles chamam de pouco elegante e prática, com uma vantagem: enquanto alguém conserta, a saga não segura travas [@garciamolina1987, p. 10].

Korth e coautores são mais rígidos no modelo: uma vez iniciada, a compensação precisa terminar, e não faz sentido abortá-la [@korth1990, p. 96]. A LRA fica no meio. Ela tenta de novo de tempos em tempos e, se o participante declara que não consegue, existe um estado final com esse nome, `FailedToCompensate` [@lra2023]. A Azure afirma que a compensação nem sempre funciona e que às vezes só a intervenção manual resolve, com alerta e motivo registrados [@azurecompensa].

Compare as três posições com uma conta. Falhas **passageiras** cedem à repetição: se cada tentativa dá certo 90% das vezes, de modo independente, três tentativas chegam a 99,9%. Falhas **permanentes**, como conta encerrada ou erro de programa, não cedem nunca. Suponha 200 mil sagas por dia, 2% compensadas e 0,5% dessas com falha permanente, números inventados. São 20 casos por dia para uma pessoa resolver. Isso define uma fila, um prazo e um nome responsável, e deveria estar no orçamento do projeto.

Há uma escolha anterior: não compensar. Ford e coautores comparam a compensação com registrar em que estado a saga ficou, responder logo a quem pediu e corrigir por trás, ao preço de dados desencontrados por um tempo [@ford2022, p. 351-352, 356]. Se falhar a mensagem de boas-vindas do empréstimo, desfazer o crédito seria absurdo. A saga para em `contratado, mensagem pendente`. No vocabulário desta aula, a mensagem era um passo repetível que alguém tinha posto entre os compensáveis.

::: exemplo Mais tentativas pioram o caso permanente
Uma equipe configura repetição infinita, para "garantir" a compensação. A conta foi encerrada. A volta falha para sempre, ocupa o consumidor e esconde o alerta no meio de milhares de tentativas iguais. O desenho correto classifica o erro: passageiro volta para a fila com espera crescente; permanente vira um estado com dono. O destino dessas mensagens é o assunto de [aula:dlq].
:::

## Um caso documentado: a devolução no Pix, na regra de hoje

O Pix oferece uma compensação em escala nacional, com regras e resultados públicos. A transferência é o passo sem volta. A devolução é outra transação. Uso o regulamento na versão consolidada que o Banco Central mostrava em 26 de dezembro de 2026 e a versão 4.4 do guia de implementação. A leitura do mecanismo como saga é da aula; as normas não usam o termo.

| Pergunta de projeto | Regra vigente | O que mudou desde 2021 |
|---|---|---|
| A volta pode falhar? | Pode: pressupõe saldo na conta de quem recebeu (art. 41-A) | Desde 2024, em erros do Pix Automático, o banco de quem pagou devolve com recursos próprios e depois tenta recuperar |
| Pode ser parcial? | Pode, em várias partes, até o total (art. 40) | Igual |
| Há trava semântica? | Bloqueio assim que chega a notificação, completado a cada entrada de dinheiro (art. 41-D) | Em 2021, o bloqueio era imediato e podia ser parcial; o reforço automático vale desde 1º de julho de 2026 |
| Há prazo? | A devolução começa em até 90 dias (art. 41-A) | Igual para o caso geral |
| Quem leu o meio é alcançado? | Sim: a recuperação de valores rastreia as transações seguintes (arts. 78-F e 78-N) | Não existia; foi criada em agosto de 2025 |
| A volta tem volta? | Quem foi debitado contesta a devolução como transação suspeita, em até 80 dias | O pedido de cancelamento em 30 dias, do art. 41-G, foi revogado com efeito em 1º de julho de 2026 |
| O que fica de fora? | Desacordo sobre o negócio que motivou o pagamento (art. 41-B) | Igual |

As regras e as datas de cada redação estão no texto consolidado [@bcb1]. O rastreamento veio com a Resolução BCB nº 493, de 28 de agosto de 2025 [@bcb493]. O bloqueio que se completa e o fim do cancelamento em 30 dias vieram com a Resolução BCB nº 559, de 23 de abril de 2026 [@bcb559]. O prazo de 80 dias está no guia [@guiamed, p. 14 e 33]. O consolidado já lista alterações com efeito em 2027, então confira a versão antes de aplicar.

Três escolhas merecem atenção de quem projeta sagas.

**O alcance passou às transações dependentes.** O guia manda notificar também os bancos das outras pessoas identificadas no rastreamento, e a notificação informa a camada em que a transação está, a partir da raiz [@guiamed, p. 15]. É o conjunto de dependentes de Korth e coautores, desenhado como grafo. Se a análise de uma transação do meio é rejeitada, o sistema cancela as notificações que perderam o caminho até a raiz [@guiamed, p. 15]. A compensação segue as setas de dependência.

**A trava tem prazo para cair.** O banco de quem recebeu analisa em até 7 dias corridos. Se o banco de quem pagou não pede a devolução em 72 horas depois da análise, o sistema encerra o processo e os valores são liberados [@guiamed, p. 15-16]. Uma trava semântica sem esse limite prenderia o dinheiro de uma pessoa inocente por tempo indefinido.

**O estado final diz o motivo.** Cada pedido termina como aceito por inteiro, aceito em parte ou rejeitado, e a rejeição traz a causa: sem saldo, conta encerrada ou outra [@guiamed, p. 16-17]. Por isso existe estatística.

## Quantas compensações falham, medido em um país inteiro

O Banco Central publica, por mês, o destino das contestações aceitas [@bcbdados]. Somei os 36 meses disponíveis, de novembro de 2023 a outubro de 2026, em três períodos de doze. A consulta é de 26 de dezembro de 2026. O total impresso é a soma dos destinos; no último período ela passa em 33 o total de aceitas publicado.

```python rodar
periodos = {
    "nov/23 a out/24": (919999, 564081, 2812482, 99867, 174617),
    "nov/24 a out/25": (739666, 767203, 2416691, 95569, 180043),
    "nov/25 a out/26": (486193, 697492, 1994827, 138364, 170439),
}
valores = {
    "nov/23 a out/24": (6.365, 0.544),
    "nov/24 a out/25": (7.506, 0.665),
    "nov/25 a out/26": (7.922, 0.969),
}
destinos = ("inteira", "em parte", "sem saldo", "conta encerrada", "outro motivo")
for periodo, contagens in periodos.items():
    total = sum(contagens)
    partes = ", ".join(f"{d} {100 * c / total:.1f}%" for d, c in zip(destinos, contagens))
    aceito, devolvido = valores[periodo]
    print(f"{periodo}: {total} aceitas")
    print(f"  {partes}")
    print(f"  do valor em reais, voltou {100 * devolvido / aceito:.1f}%")
```

No último período, em cada 100 contestações aceitas, 14 voltaram inteiras, 20 em parte e 66 não voltaram. A causa dominante é falta de saldo: o dinheiro já tinha seguido. Em valor, voltaram cerca de 12%.

```svg alt="Barra dividida em cinco partes para 100 contestações aceitas entre novembro de 2025 e outubro de 2026: 14 inteiras, 20 em parte, 57 sem saldo, 4 com conta encerrada e 5 por outro motivo" legenda="Cada faixa é uma parte de 100 contestações aceitas, de novembro de 2025 a outubro de 2026. Verde e amarelo voltaram, no todo ou em parte. A faixa rosa é a compensação que chegou depois do dinheiro sair."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><g stroke="#0f1419" stroke-width="2"><rect x="14" y="30" width="52" height="54" fill="#34d399"/><rect x="66" y="30" width="74" height="54" fill="#facc15"/><rect x="140" y="30" width="213" height="54" fill="#f472b6"/><rect x="353" y="30" width="15" height="54" fill="#c084fc"/><rect x="368" y="30" width="18" height="54" fill="#a9b7c6"/></g><g font-size="17" font-weight="700" fill="#0f1419" text-anchor="middle"><text x="40" y="63">14</text><text x="103" y="63">20</text><text x="246" y="63">57</text></g><g font-size="15" fill="#e6edf3"><rect x="14" y="104" width="14" height="14" fill="#34d399"/><text x="36" y="117">voltou inteira</text><rect x="200" y="104" width="14" height="14" fill="#facc15"/><text x="222" y="117">voltou em parte</text><rect x="14" y="136" width="14" height="14" fill="#f472b6"/><text x="36" y="149">sem saldo</text><rect x="200" y="136" width="14" height="14" fill="#c084fc"/><text x="222" y="149">conta encerrada: 4</text><rect x="14" y="168" width="14" height="14" fill="#a9b7c6"/><text x="36" y="181">outro motivo: 5</text></g><text x="14" y="212" font-size="15" fill="#a9b7c6">100 contestações aceitas</text></svg>
```

::: limite O que esta série permite dizer
A parte do valor que voltou subiu de 8,9% para 12,2% entre os dois últimos períodos, e o rastreamento entrou no meio. A coincidência no tempo não prova a causa. No mesmo intervalo mudaram o canal de contestação, o número de pedidos e, talvez, o tipo de golpe. A proporção de devoluções inteiras até caiu, de 17,6% para 13,9%. A série conta suspeitas de fraude, em que alguém corre para sacar. Uma saga comercial comum enfrenta menos pressa contrária. Use o número como lembrete de que "a volta sempre conclui" é hipótese, e não como taxa esperada do seu sistema.
:::

## Quando a outra parte recusa a volta

Em 11 de agosto de 2020, o Citibank devia processar 7,8 milhões de dólares em juros de um empréstimo e enviou o principal inteiro, quase 894 milhões, com dinheiro próprio. A pessoa que operou marcou uma das três caixas necessárias no sistema, e duas pessoas que conferiram não viram o erro. No dia seguinte, o banco pediu a devolução. Quem administrava cerca de metade do valor devolveu logo. O restante, mais de 500 milhões, foi à Justiça [@citibank2022, p. 2-5].

O banco perdeu no primeiro julgamento. Só em setembro de 2022 o tribunal de apelação concluiu que ele tinha direito de cobrar a devolução [@citibank2022, p. 1-2]. O relato vem do voto de um dos juízes, que concordou com o resultado.

Leia o caso com o vocabulário da aula. O passo era um pivô e foi tratado como compensável. A volta dependia da vontade de terceiros, e "um dia conclui" levou dois anos e um processo. Nenhuma repetição automática ajudaria. O que ajudaria está **antes** do pivô: o valor enviado era mais de cem vezes o esperado, e uma verificação de faixa teria recusado o passo.

## Quem já trabalhou em cima do passo que voltou
Dan Ariely, Emir Kamenica e Dražen Prelec pagaram estudantes para montar bonecos de Lego, por um valor que caía a cada unidade. Para uns, os bonecos prontos se acumulavam na mesa. Para outros, a pessoa do experimento desmontava cada boneco enquanto o seguinte era montado. O pagamento era igual. Os primeiros montaram 10,6 em média; os segundos, 7,2 [@ariely2008, p. 674-675].

O outro experimento do artigo traz a surpresa. Estudantes marcavam letras em folhas de papel. Algumas folhas eram examinadas e arquivadas com o nome de quem fez. Outras iam para uma pilha, sem que ninguém olhasse. Outras iam direto para o triturador. As pessoas fizeram 9,03 folhas no primeiro caso, 6,77 no segundo e 6,34 no terceiro. A diferença entre ser **ignorado** e ser **triturado** não foi estatisticamente significativa [@ariely2008, p. 673].

Guarde os dois números. Uma saga tritura trabalho por desenho, e às vezes precisa. Ignorar é outra decisão, e quase sempre ninguém a tomou.

### Oitenta e quatro minutos de filme
A cena é composta e fictícia, com números inventados. Um estúdio de legendas atende produtoras. O pedido é uma saga: reservar a tradutora, reservar a revisão, confirmar a licença do filme com a cliente. Se a licença não sai, o sistema compensa e devolve a agenda da tradutora ao estado anterior.

Marisol traduziu 61 dos 84 minutos em duas noites. Na quinta, às 8h10, o filme não está mais na lista dela. Não há mensagem. A agenda mostra dois dias livres. Ela pergunta no grupo se perdeu algum arquivo.

Ninguém perdeu nada. Caetano escreveu a compensação conforme o pedido: "liberar a reserva". No painel dele, o mês está perfeito: 140 pedidos, 21 compensados, 21 compensações concluídas. Em 8 delas havia trabalho começado, somando 46 horas de tradução. O painel não tem essa coluna.

Neusa, das vendas, começa os pedidos antes da licença assinada. Tem motivo: as concorrentes começam no mesmo dia, e em 119 dos 140 pedidos deu certo. Ela supunha que a tradutora era avisada "pelo sistema". Caetano supunha que era avisada pelas vendas. Os dois supuseram com boa-fé, e a mensagem ficou no meio.

### Horas de uma pessoa não voltam com uma escrita
A leitura técnica ajuda. A agenda é um dado, e volta. As duas noites são uma **ação real**, no sentido de Gray, e não voltam. Quando alguém começa a trabalhar, a reserva deixa de ser um passo que se desfaz de graça. O desenho não registrava essa passagem.

| Caminho | Ganha | Custa |
|---|---|---|
| Reservar a tradutora só depois da licença | nenhuma hora perdida | dois dias a mais em **todos** os pedidos, e alguns clientes |
| Manter a ordem; ao voltar, avisar com o motivo e pagar as horas feitas | a velocidade continua | perto de R$ 3.220 por mês, a R$ 70 a hora |
| Só avisar | custa quase nada | a tradutora sabe por que trabalhou de graça |

Escolhem o segundo, com uma regra: passadas oito horas de trabalho, a saga não volta sozinha. Ela para e chama Neusa, que decide se insiste com a cliente. O que o contrato e a lei mandam pagar por trabalho feito é pergunta ao jurídico, e não um parâmetro de Caetano. O preço da escolha é de Neusa: o custo da pressa, que não aparecia, agora sai da conta das vendas.

### O que esses estudos não autorizam
Os dois experimentos de 2008 têm 104 e 40 participantes, em universidades, com tarefas sem importância. Dana Chandler e Adam Kapelner levaram a ideia a cerca de 2.500 pessoas em um mercado real de tarefas pela internet. Um grupo soube que o trabalho seria descartado. Comparado a quem não recebeu explicação nenhuma, não fez menos: fez **pior**, com precisão cerca de 7 pontos menor. E, perguntadas depois, essas pessoas não disseram ter visto menos sentido na tarefa [@chandler2013, p. 12-15]. Para a sua equipe, isso sugere não esperar queixa: o efeito pode aparecer antes na qualidade.

São tarefas de minutos, feitas por desconhecidos. Uma tradutora que volta todo mês tem mais a perder, e também mais modos de reagir. Essa extensão é da aula.

**Um degrau acima.** Uma principal acrescenta uma pergunta à tabela de passos: entre a ida e a volta, **quem** já começou a trabalhar, e como fica sabendo? Uma diretora repara na palavra "concluída". Ela pediu um painel que mostrasse compensações sem falha, e recebeu 100%. Se quer saber quanto custa a pressa de começar antes da licença, precisa pedir a coluna que lhe dará um número pior.

::: exercicio Escreva a mensagem que a saga manda
A compensação acaba de tirar um trabalho já começado da lista de alguém. Escreva o texto automático, em até cinco frases.
:::
::: solucao
Uma versão: "Marisol, o pedido do filme 311 foi cancelado hoje às 8h10, porque a cliente não obteve a licença. O motivo não tem relação com a sua tradução. O arquivo com os 61 minutos feitos está guardado, e as horas registradas até agora serão pagas no fechamento deste mês. Se o registro de horas estiver incompleto, responda até sexta. Quem decidiu e pode explicar é a Neusa, das vendas."

**Correção, de 0 a 5.** Diz o que foi desfeito e quando (1). Dá o motivo verdadeiro, e separa-o da qualidade do trabalho (1). Diz o que acontece com o que já estava feito: arquivo e pagamento (2). Põe o nome de uma pessoa, e não "o sistema" (1). Perde ponto o "lamentamos o transtorno" que ocupa o lugar do motivo. E só vale prometer o pagamento se ele estiver mesmo combinado.
:::

## Sagas em produção, contadas por quem as operou

**Halo 4, estatísticas de partidas.** Caitie McCaffrey, que trabalhou no serviço, descreve sagas em produção para gravar o resultado de cada partida no registro de cada participante. O exemplo da palestra usa recuperação para a **frente**: se a gravação de uma pessoa falha, repete-se a gravação, e por isso cada uma precisa ser idempotente [@mccaffrey2015, p. 80-87]. Não há compensação, porque apagar a estatística das outras pessoas não faria sentido para ninguém. É o caso R R R do teorema da forma.

A palestra resume a regra de entrega assim: o passo de ida, no máximo uma vez; a compensação, pelo menos uma vez. Se o diário tem o começo de um passo e não tem o fim, o estado não é seguro, e a saga aborta e compensa [@mccaffrey2015, p. 74-76]. É a versão de campo do experimento do diário.

**Danske Bank, câmbio.** Dragoni e coautores acompanharam a troca de um sistema crítico por microsserviços. A equipe escolheu coreografia por mensagens, para desacoplar os serviços, com entrega de pelo menos uma vez [@dragoni2017, p. 10-11]. O estudo descreve a arquitetura e a escala, e não relata compensações nem a taxa de falhas. É um limite comum nesses relatos: contam a construção, e não o que quebrou.

**O que as ferramentas deixam para você.** Dürr, Lichtenthäler e Wirtz implementaram a mesma saga em quatro tecnologias. Em uma delas, há um único fluxo de falha para a saga inteira, então compensações desnecessárias podem rodar. Em outra, o andamento depois da queda do coordenador é responsabilidade de quem desenvolve [@durr2022, p. 144-145]. As duas situações pedem a compensação que tolera "não há nada para desfazer". A avaliação é qualitativa e de versões de 2021.

## A lei também escreve compensações

Em um sistema comercial, parte das voltas não é escolha da equipe. O Código de Defesa do Consumidor permite desistir em 7 dias de uma contratação feita fora do estabelecimento comercial, e manda devolver de imediato os valores pagos, com atualização monetária [@cdc1990, art. 49]. Para o projeto, isso traz três requisitos: a compra continua compensável por pelo menos 7 dias depois do recebimento, o estorno não é igual ao valor original e a regra tem fonte externa que pode mudar.

Compare com o teorema da comutação. "Com atualização monetária" é o terceiro caso do experimento, o do rendimento: devolver 20 não é suficiente para igualar a situação de quem ficou sem o dinheiro. A lei percebeu o que a soma de sinal contrário não percebe.

## O que os estudos sobre saga ainda não sustentam

Leia com cuidado os trabalhos que comparam ferramentas. Alguns exemplos de crítica possível, com os próprios dados deles.

**Štefanko, Chaloupka e Rossi (2019)** implementaram o mesmo pedido em quatro ferramentas Java. No cenário de 10 mil pedidos, uma delas completou 5.657, e outra produziu 19.791 pedidos, quase o dobro do pedido, por reenvio dos mesmos eventos [@stefanko2019, p. 489]. O achado mais valioso é esse: sem idempotência, a repetição duplica. Já a comparação de tempo é fraca. O cenário rodou três vezes e a tabela mostra a **melhor** execução [@stefanko2019, p. 489]. Não há medida de variação, e as versões testadas são de 2019.

**Daraghmi, Zhang e Yuan (2022)** propõem fazer os passos em uma cópia em memória e só gravar no banco principal quando todos dão certo, e relatam desempenho melhor que o da saga comum [@daraghmi2022, p. 1 e 7]. Há uma pergunta em aberto no desenho: se a memória cair entre a reserva e a gravação, o que acontece? A janela mudou de lugar. O texto traz também uma conta que não fecha. No teste com 70% de erro, ele informa 63% de um tipo e 17% de outro, o que soma 80%, enquanto a proporção anunciada de 9 para 1 daria 7% [@daraghmi2022, p. 21-22]. Parece erro de digitação e não muda a conclusão dos autores, mas mostra por que se refaz a conta alheia.

**Padilha (2018)**, na USP, constrói uma linguagem com apoio transacional para processos e declara o limite: o motor captura a exceção, interrompe a instância e deixa a recuperação para ferramentas externas [@padilha2018, p. 66 do PDF]. A honestidade é útil. Quando uma ferramenta promete saga, pergunte se ela **executa** a volta ou só avisa que alguém deveria executá-la.

::: limite O que não encontrei
A série do Pix dá a proporção de compensações que falham em um arranjo de pagamentos. Não encontramos, nesta busca, o equivalente para sagas dentro de uma empresa: proporção de falhas, tempo até a solução manual e custo de cada caso. Os relatos de quem opera, como os de Halo e do Danske Bank, descrevem o desenho e calam sobre esses números. Isso descreve a nossa busca e não prova que o estudo não existe.
:::

## Quando a saga é a resposta errada

A primeira passada já deu três situações. A teoria e os livros de projeto acrescentam outras três.

**As outras transações decidem com `if` sobre o seu dado.** Limite de crédito, vaga única e saldo mínimo são assim. O teorema da comutação não protege quem foi recusado enquanto a saga ocupava o recurso. Korth e coautores concluem que dados ainda sujeitos a volta deveriam ser expostos só a transações que atendem às condições, e as demais deveriam esperar [@korth1990, p. 105]. Na prática: ou uma reserva com nome, ou uma transação.

**A disputa é baixa e os participantes são seus.** O experimento de Delft mostrou vazões comparáveis com milhares de contas [@psarakis2025, p. 61 do PDF]. Se os dados podem morar juntos, uma transação local é mais barata de escrever, de testar e de explicar.

**Os serviços foram cortados finos demais.** Richards e Ford dão o conselho mais duro: não faça transação entre serviços, conserte o tamanho deles e guarde a saga para as exceções [@richardsford, p. 260, 263]. Khononov diz o equivalente por dentro: a saga não é remédio para agregado mal cortado [@khononov2021, p. 150]. O sinal é a frequência. Se quase toda operação do dia cruza os mesmos dois serviços, a divisa está no lugar errado. Os três falam por experiência, sem medição citada.

# agora

## Exercícios do básico à qualificação

::: exercicio Conte as histórias
Uma saga tem 5 passos, sem pontos de salvamento. Quantas histórias admissíveis existem? Em quantas delas o passo 3 aparece?

::: solucao
São 5 formas de parar compensando, para $j = 0, 1, 2, 3, 4$, mais a história completa: 6. O passo 3 aparece quando $j \ge 3$, ou seja, em $j=3$ e $j=4$, e na história completa: 3 histórias. Em duas delas aparece também $C_3$.
:::
:::

::: exercicio Classifique e ordene
Uma biblioteca vende ingressos para uma oficina. Os passos são: enviar o ingresso por mensagem, verificar se a pessoa tem idade mínima, reservar a vaga, cobrar no cartão. O envio pode demorar, mas um dia sai. A cobrança pode ser recusada e pode ser estornada. Classifique em C, P ou R e proponha uma ordem.

::: solucao
Verificar a idade é só leitura: pode recusar e não deixa nada para desfazer, então conta como C de custo zero. Reservar a vaga é C, com volta "liberar". Cobrar é C, com volta "estornar". Enviar o ingresso é R: não volta, mas conclui.

Uma ordem válida é C C C R: verificar idade, reservar, cobrar, enviar. Pelo índice $r_i$, a verificação tem $w=0$ e vem primeiro. Entre reservar e cobrar, há dependência: não se cobra por uma vaga que pode não existir. O envio não pode vir antes de nenhum passo que recusa, pelo teorema da forma. Aqui não há P, e a forma permite isso.
:::
:::

::: exercicio Calcule a ordem
Três passos livres antes do pivô: $A$ com $w=10$ e $f=0{,}5$; $B$ com $w=2$ e $f=0{,}1$; $C$ com $w=30$ e $f=0{,}6$. Ache a melhor ordem e o desperdício esperado.

::: solucao
Os índices são $r_A = 10 \cdot 0{,}5/0{,}5 = 10$, $r_B = 2 \cdot 0{,}9/0{,}1 = 18$ e $r_C = 30 \cdot 0{,}4/0{,}6 = 20$. A ordem é $A, B, C$.

O desperdício soma dois termos. Recusa em $B$ depois de $A$: $0{,}5 \cdot 0{,}1 \cdot 10 = 0{,}5$. Recusa em $C$ depois de $A$ e $B$: $0{,}5 \cdot 0{,}9 \cdot 0{,}6 \cdot 12 = 3{,}24$. Total: $3{,}74$. Repare que $C$ tem a maior chance de recusa e mesmo assim fica por último, porque desfazê-lo é caro.
:::
:::

::: exercicio Conserte a compensação do rendimento
No experimento da comutação, a tarifa de 20 saiu antes de um rendimento de 10%, e devolver 20 deixou 108 em vez de 110. Escreva uma compensação que dê 110. Ela continua certa se, no meio, houver também um depósito de 30 depois do rendimento?

::: solucao
A volta precisa devolver $20 \cdot 1{,}10 = 22$: o valor corrigido por todo rendimento aplicado desde a tarifa. Com o depósito de 30 depois do rendimento, a história é $100 \to 80 \to 88 \to 118 \to 140$. Sem a saga: $100 \to 110 \to 140$. Bate.

A regra geral: guarde o fator acumulado de rendimento $F$ entre a tarifa e o estorno e devolva $20F$. Funciona porque cada operação do meio tem a forma $x \mapsto ax + b$, e a diferença entre os dois mundos é multiplicada só pelos fatores $a$. Se o meio tiver um teste, como o saque de 90, a regra volta a falhar.
:::
:::

::: exercicio Encontre o furo do diário
Um coordenador anota "vou fazer" antes e "feito" depois. Ao recuperar, para cada passo com "vou fazer" e sem "feito", ele pergunta ao serviço se o passo ocorreu e só compensa se a resposta for sim. Mostre uma execução em que sobra um efeito.

::: solucao
O pedido do passo está atrasado na rede. O coordenador cai, volta e pergunta. O serviço responde "não ocorreu", o que é verdade naquele instante. O coordenador não compensa e encerra a saga. O pedido atrasado chega e é aceito. Sobrou um efeito.

Perguntar não fecha o caso, porque a resposta fala do passado. É preciso uma ação que impeça o futuro: o cancelamento que fica lembrado, como no experimento da volta que chega antes da ida.
:::
:::

::: exercicio Nível de qualificação: travas semânticas e impasse
Várias sagas usam trava semântica: marcam cada recurso como "em andamento" e, se encontram a marca de outra saga, esperam. A marca só sai quando a saga termina ou compensa.

(a) Dê uma execução com duas sagas e dois recursos em que nenhuma avança. (b) Prove que, se todos os recursos têm uma ordem total e toda saga marca em ordem crescente, não há impasse. (c) O que muda se um passo repetível, depois do pivô, também precisar de uma marca nova?

::: solucao
(a) $S_1$ marca $x$. $S_2$ marca $y$. $S_1$ pede $y$ e espera $S_2$. $S_2$ pede $x$ e espera $S_1$.

(b) Suponha um impasse: um ciclo $S_1, S_2, \dots, S_k, S_1$ em que cada saga espera um recurso marcado pela seguinte. Seja $r_i$ o recurso que $S_i$ espera, marcado por $S_{i+1}$. A saga $S_{i+1}$ já marcou $r_i$ e agora espera $r_{i+1}$. Como marca em ordem crescente, $r_i < r_{i+1}$. Dando a volta no ciclo, $r_1 < r_2 < \dots < r_k < r_1$, o que é impossível.

(c) Antes do pivô, uma saga em impasse tem saída: compensar e soltar as marcas. Depois do pivô, não tem, porque não pode voltar. Se ela pedir uma marca nova fora de ordem, o ciclo pode ficar sem ninguém autorizado a ceder. Há duas soluções: exigir que toda marca seja obtida antes do pivô, o que torna os passos seguintes repetíveis de fato, ou manter a mesma ordem crescente também depois dele, e então vale a prova de (b). A primeira é mais curta de conferir em uma revisão, porque olha só a posição do pivô.
:::
:::

## Um roteiro de pesquisa que cabe em um semestre

**Pergunta.** Em que proporção das compensações de um sistema de comércio alguém já leu o dado que voltou?

**Por que importa.** A teoria diz que o problema mora nas transações dependentes. Os experimentos citados medem vazão e latência, não dependentes.

**Método.** Use o Online Marketplace, um banco de testes para gestão de dados em microsserviços que inclui transações entre serviços e critérios de atomicidade e de invariantes [@laigner2024, p. 2-3 e 7]. Implemente a compra como saga. Registre, para cada compensação, as leituras feitas por outras transações entre a ida e a volta. Varie três fatores: duração da janela, concentração das chaves e taxa de recusa.

**Medida.** A fração de compensações com ao menos uma dependente e, entre elas, a fração em que a dependente teria decidido de outro modo. A segunda exige reexecutar a dependente sem a saga, que é o teste de Korth e coautores.

**Ameaças à validade.** A carga é sintética, e a concentração de chaves escolhida decide boa parte do resultado. Por isso, publique a curva inteira e não um ponto. Compare a fração medida com $1-e^{-\mu W}$: se diferirem muito, o modelo de Poisson não serve, e isso também é resultado.

# lembrar

## O debate atual é sobre quem deve carregar o peso

Helland defendeu em 2007 que, em escala muito grande, a gestão da incerteza vai parar nas mãos de quem escreve a aplicação, na forma de estoque reservado e crédito alocado. Ele descreve isso como mais complicado que usar transações distribuídas e mais parecido com o modo como as empresas de fato trabalham [@helland2007, p. 9-10 do PDF].

Uma linha recente discorda da resignação. Laigner e coautores ouviram mais de 120 profissionais e pesquisadores, concluem que vários desafios não se resolvem só com práticas de engenharia e pedem apoio dos sistemas de dados [@laigner2021, p. 1]. Psarakis descreve times que vão a extremos para manter fluxos transacionais e aponta que a compensação fica difícil quando há mudanças concorrentes [@psarakis2025, p. 45 do PDF]. Esse trabalho e o sistema Beldi levam transações para dentro da plataforma. Beldi oferece *opacidade*: nem mesmo a transação que será abortada enxerga um estado incoerente [@zhang2020, p. 4 e 11 do PDF].

::: debate Quem tem razão, e em que condição
**Helland** tem razão quando os participantes são de donos diferentes. Nenhuma plataforma vai unir o banco de uma loja ao de um hotel, e as regras de cancelamento já estão no contrato. **Laigner e Psarakis** têm razão quando todos os serviços são da mesma empresa e rodam na mesma plataforma: ali, escrever compensação à mão é repetir trabalho que o sistema poderia fazer. O dado que decide é a fronteira de posse, e não o número de serviços. Esta síntese é da aula.
:::

## Problemas em aberto, e como atacar cada um

::: aberto Atomicidade a um custo aceitável
**Pergunta.** Quanto do custo da atomicidade entre serviços é inevitável? No Online Marketplace, garantir tudo ou nada e controlar a concorrência apareceram como custos dominantes nas duas plataformas testadas, e os autores listam novos algoritmos para isso como direção necessária [@laigner2024, p. 12-13].
**Método.** Mesma carga, três versões: saga, saga com trava semântica e transação da plataforma.
**Dado.** Vazão, latência no percentil 99 e **número de invariantes violadas**, que costuma faltar.
**Ameaça.** Comparar uma versão bem ajustada com outra padrão. Declare o esforço de ajuste de cada uma.
**O que mudaria a conclusão.** Se a saga sem contramedida quase não violar invariantes sob disputa realista, o argumento pela plataforma perde força.
:::

::: aberto Compensar com programas que decidem
**Pergunta.** Que classes de programas dependentes toleram compensação? Os teoremas de 1990 pedem programas sem desvio ou outras condições que os próprios autores chamam de severas [@korth1990, p. 104]. A dificuldade com mudanças concorrentes segue registrada em 2025 [@psarakis2025, p. 45 do PDF].
**Método.** Escreva a relação aceitável entre os dois mundos, como "ninguém ficou com saldo negativo", e use teste baseado em propriedades para procurar contraexemplos.
**Dado.** Regras reais de um domínio, com a relação aceitável escrita por quem conhece o negócio.
**Ameaça.** Teste não é prova: a ausência de contraexemplo depende dos casos gerados.
**O que mudaria a conclusão.** Uma análise que decidisse a tolerância a partir do código, para uma classe útil de programas.
:::

## O que levar para uma revisão de projeto

- Peça a sequência de tipos. Se houver recusa depois de um passo sem volta, nenhum coordenador resolve.
- Pergunte quem lê o dado entre a ida e a volta, e se decide com base nele.
- Pergunte o que acontece quando a volta chega antes da ida.
- Peça o nome do estado em que a compensação falhou, e o nome de quem cuida dele.
- Pergunte se uma transação local resolveria. Às vezes a melhor saga é a que não foi escrita.
