# ideia
## Uma onda é uma compra de prova, com recibo
Na primeira passada, o Banco Alameda, que é fictício, ordenou cinco ondas de modo que cada uma entregasse o que a seguinte exigia. Aqui o caso continua, com mais números e mais resistência. Todos os valores do banco são inventados. As normas brasileiras são reais e foram lidas em 29 de dezembro de 2026. Esta aula explica desenho de migração e não é orientação jurídica: antes de decidir, fale com quem cuida de regulação e com o jurídico.

A palavra "onda" costuma significar "um pedaço do trabalho". Com esse sentido, dividir em ondas é fatiar o cronograma. O sentido que torna uma sequência defensável é outro.

::: definicao Onda, nesta aula
Uma onda é um passo com seis partes escritas antes de começar: um **grupo** exposto, uma **mudança**, as **provas que exige**, a **prova que entrega**, o **estado de repouso** em que o banco pode ficar se tudo parar ali e o **teto** de tempo e dinheiro. Falta uma parte, e o passo é uma tarefa.
:::

A quinta parte é a que mais some. Uma onda que termina com metade dos dados em cada lado, uma ponte provisória e três pessoas conferindo planilhas pode ter cumprido a tarefa. Mas ninguém consegue morar ali.

A ideia de passos pequenos é antiga. Em 1993, Michael Brodie e Michael Stonebraker descreveram uma migração por incrementos em que cada passo pede poucos recursos, dura pouco e produz um resultado específico. Se um passo falha, repete-se **o passo**, e não o projeto [@brodie1993, p. 3]. Um dos dois casos que eles contam é o de um sistema bancário [@brodie1993, p. 11]. O mesmo texto avisa onde mora a dificuldade: escolher incrementos independentes, pô-los em ordem e lidar com as dependências entre eles [@brodie1993, p. 4]. É nesse ponto que esta aula começa.

## "Conta corrente" são nove promessas, e elas não mudam de lugar juntas
"Migrar a conta corrente" parece uma coisa só. Antes de desenhar ondas, Iara reuniu operações, atendimento, jurídico e contabilidade por uma tarde, com uma pergunta: o que o banco promete a quem tem conta? A lista encheu o quadro.

| Promessa | O que acontece se falhar | Em que onda muda de dono |
|---|---|---|
| Dizer o saldo e o extrato | A pessoa decide errado sobre o próprio dinheiro | Leitura na 2; verdade, conta a conta, da 3 em diante |
| Receber e enviar Pix a qualquer hora | Compra recusada no caixa do mercado | 3, 4 e 5 |
| Creditar salário e benefício | O dinheiro da semana não chega | 4 e 5, fora do dia de pagamento |
| Pagar o que foi agendado | Multa, corte de luz, nome sujo | Vai junto com a conta |
| Calcular limite, juros e tarifas | Cobrança errada em massa | Provada na 1; vale da 3 em diante |
| Cumprir bloqueio judicial | Ordem descumprida, ou bloqueio da pessoa errada | 4 e 5, com teste próprio |
| Abrir e encerrar conta | Conta aberta de um lado e fechada do outro | Última a sair do antigo |
| Prestar contas ao regulador e ao fisco | Informação divergente | Soma dos dois lados até a 5 |
| Guardar a história | Prova perdida em um processo | Continua depois da 5 |

A tabela muda o plano de três maneiras.

**O agendado viaja com a conta.** A onda não move saldo. Move saldo e **compromissos futuros**: débito automático, boleto marcado para o dia 10, parcela do consórcio. Um saldo certo com a lista de agendamentos incompleta é uma conta quebrada que ninguém percebe até o vencimento.

**Algumas promessas não têm grupo pequeno.** Prestar contas exige somar os dois lados desde a primeira conta movida. Para essa linha, a onda de 2 mil funcionários já é a migração inteira.

**A última linha não acaba.** O fim da onda 5 não é o fim da guarda.

A cobrança certa das promessas também decide quem entra em cada onda. Funcionários têm salário creditado no próprio banco, celular recente e pouca chance de bloqueio judicial. Eles provam a volta. Não provam a linha seis.

## Por que a conta tem um dono de cada vez
Uma pergunta aparece cedo: por que não deixar a mesma conta nos dois lados por um tempo, com os saldos sincronizados? A regra do Pix ajuda a responder. Quando alguém manda um Pix para outro banco, o banco de quem paga precisa **identificar que há saldo suficiente e bloquear o valor** antes de a liquidação começar [@bcb1, art. 36]. O serviço funciona 24 horas por dia, todos os dias do ano [@bcb1, art. 3º].

Se dois sistemas guardam o mesmo saldo, os dois podem dizer "há saldo" no mesmo segundo, para dois pagamentos diferentes. O dinheiro sai duas vezes. Por isso o plano divide **contas** entre os lados, e nunca divide **uma conta**. Cada conta mora em um lugar, com data e hora de mudança. As aulas [aula:fonteverdade] e [aula:bidirecional] mostram o mecanismo e o que dá errado sem ele.

A escolha tem um custo: transferências entre uma conta de cada lado atravessam uma ponte. Quantas atravessam depende de quem foi movido, e [aula:coorte] ensina a contar esses laços.

## Vizinhas que cuidam do resto
Escolher a primeira jornada é de [aula:primeirajornada]; quem entra primeiro, de [aula:coorte]. O número que libera uma onda e quem mede, recomenda e assina são de [aula:gateonda]. A noite da troca está em [aula:corte], os dias proibidos em [aula:diascriticos], a conferência diária em [aula:reconciliar] e o relatório de progresso em [aula:medirmig]. O extrato deste mesmo banco fictício tem aula própria, [aula:extrato].

O que sobra é o que nenhuma delas resolve sozinha: **por que esta ordem, até quando insistir e como sustentar isso diante de quem assina o cheque.**

# imagine
## O que o circo mostra e o que ele esconde
A caravana acerta no essencial: a segunda só parte quando a primeira avisa que há energia, e cada parada permite um espetáculo menor. É a ideia de estado de repouso em uma imagem.

Ela esconde três coisas.

**O circo para enquanto muda de cidade.** O banco, não. É como se o espetáculo continuasse na cidade antiga, com público, enquanto a lona sobe na nova, e cada espectador fosse levado de uma arquibancada à outra sem perder um número.

**O elefante de pano não reclama.** Quem vai na última caravana de um banco costuma ser quem tem a conta mais antiga, a senha no papel e a visita mensal à agência. Chamá-los de "a peça mais pesada" seria uma injustiça. Eles são mais pesados **para o projeto**, porque o projeto deixou para depois o que eles precisam.

**Na estrada, a ponte cai ou não cai.** No banco, a pior falha é parcial: 40 lançamentos que não voltaram, em 2 mil contas, e todo o resto perfeito. O circo não tem uma imagem para isso. É o caso que esta aula discute, porque foi o que aconteceu na terça-feira.

# preveja
## Quase todo mundo acerta a onda 3 e erra a pergunta de Olavo
A pergunta da primeira passada tem resposta exata: a onda 3 é a última a rodar. Olavo, o diretor, faz outra na mesma reunião: "então, quando acaba?". A sala responde em coro: 18 meses, mais um ou dois das tentativas.

Escreva o seu palpite antes de seguir. **Qual é a chance de o plano caber no teto de 20 meses?** A maioria das pessoas diz algo entre 60% e 80%. Com suposições moderadas de atraso, a conta da parte "Veja acontecer" dá **28%**.

## "O teste com pouca gente já mostrou a proporção"
Uma onda pequena mostra que algo existe. Ela mostra mal **quanto**.

O governo britânico viveu isso ao encerrar benefícios sociais antigos e levar as famílias a um novo. O plano inicial supunha que 3% não fariam a passagem. O primeiro teste enviou 499 cartas: 439 famílias, 88%, pediram o benefício novo. Quando a passagem ganhou escala, os números mudaram outra vez: em 148.700 casos encerrados, 21% não pediram. O departamento refez o plano e passou a supor 26% para um dos grupos e 4% para os outros [@nao2024, p. 34].

Olhe os quatro números em ordem: 3, cerca de 10, 21, 26. O teste pequeno já desmentia o plano. E ainda assim errou a escala, por um motivo que ele próprio trazia: das 51 famílias que não pediram, 49 recebiam **um só** dos benefícios antigos [@nao2024, p. 34]. A onda grande começou justamente por esse grupo, porque os casos pareciam mais simples [@nao2024, p. 29].

Duas lições para o Alameda. A média de uma onda depende de quem estava nela. E o grupo "mais fácil" era fácil para o sistema, não para as pessoas.

## "Já falhou duas vezes; agora vai"
É a frase de Bruna, e quase todo mundo já a disse. Ela mistura duas situações.

Se a equipe **achou a causa**, as falhas anteriores dizem pouco sobre a próxima tentativa. Se apenas mudou alguma coisa e quer ver, cada falha é informação sobre a própria equipe: talvez o problema seja maior do que ela pensa. A conta mais simples trata a chance de acerto como desconhecida e a corrige a cada resultado. Quem começou sem opinião, com 50%, deveria acreditar em 33% depois de uma falha e em **25%** depois de duas.

A pergunta que separa os dois casos cabe em uma linha: "que teste, feito hoje, mostraria o defeito acontecendo e depois deixando de acontecer?". Sem esse teste, a terceira tentativa é uma aposta.

## "A última onda é a mais fácil, porque já sabemos tudo"
A quinta onda tem 5,7 milhões de contas, dezenove vezes a quarta. O programa já rodou, e as provas já existem. O que cresce na última onda não é o risco técnico. É tudo o que não cresce com o programa: a central de atendimento, a impressão de cartas, as pessoas que explicam na agência. Mais adiante, uma conta mostra que o plano do Alameda não cabia na própria central, e ninguém tinha notado.

# rodar
## Em que ordem comprar as provas
A sequência do Alameda parece inevitável depois de explicada. Vale testá-la contra as outras. Cada onda tem uma duração, um custo de 400 mil por mês e uma chance de revelar algo que **para o plano**. As chances são estimativas inventadas para a aula; em um projeto real, saem de quem já fez algo parecido, e com discussão.

| Onda | Meses | Chance de parar o plano |
|---|---|---|
| Sombra | 4 | 25% |
| Consultas | 3 | 5% |
| Funcionários | 2 | 20% |
| 5% dos clientes | 3 | 15% |
| Todos | 6 | 5% |

Se o plano vai parar, é melhor descobrir cedo e gastando pouco. Então a pergunta vira: que ordem gasta menos, em média, até chegar ao fim ou parar? O programa lista todas as ordens que respeitam as exigências e, no final, a que ganharia se não houvesse exigência nenhuma.

```python rodar
from itertools import permutations

# onda: (meses, chance de parar o plano, exige antes)
ondas = {
    "sombra": (4, 0.25, ()),
    "consulta": (3, 0.05, ("sombra",)),
    "equipe": (2, 0.20, ("sombra",)),
    "5%": (3, 0.15, ("equipe",)),
    "todos": (6, 0.05, ("5%", "consulta")),
}
MES = 0.4


def permitida(ordem):
    lugar = {o: i for i, o in enumerate(ordem)}
    return all(lugar[a] < lugar[o] for o in ordem for a in ondas[o][2])


def gasto(ordem):
    segue, total = 1.0, 0.0
    for o in ordem:
        meses, para, _ = ondas[o]
        total += segue * meses * MES
        segue *= 1 - para
    return total


filas = sorted((gasto(o), o) for o in permutations(ondas) if permitida(o))
for valor, ordem in filas:
    print(f"{valor:.2f} mi", " > ".join(ordem))
livre = min(permutations(ondas), key=gasto)
print(
    "sem exigencias:",
    f"{gasto(livre):.2f} mi",
    " > ".join(livre),
)
```

O resultado incomoda. A ordem do Alameda, com consultas em segundo lugar, é a **mais cara** das três permitidas: 4,92 milhões em média, contra 4,69. A diferença é de 230 mil. Pela lógica da prova, as consultas deveriam vir quase no fim. Elas custam três meses e quase nunca param nada.

A melhor ordem livre começa pelos funcionários e deixa a sombra para depois. Seria gravar dinheiro de colegas com um cálculo que ninguém conferiu. O modelo não sabe que isso é inaceitável, porque só conta dinheiro do projeto. Por isso as exigências existem.

::: teorema Quando nada prende a ordem, compare custo com chance de parar
Sejam $n$ provas independentes, com custo $c_i > 0$ e chance $q_i$ de parar o plano, com $0 < q_i < 1$. O gasto esperado até parar ou terminar é mínimo quando as provas são feitas em ordem crescente de $c_i / q_i$.
:::

::: demonstracao
Tome uma ordem qualquer e duas provas vizinhas, $a$ e depois $b$. Seja $s$ a chance de chegar até elas. A parte do gasto esperado que depende da ordem das duas é $s\,[c_a + (1-q_a)c_b]$. Trocadas, seria $s\,[c_b + (1-q_b)c_a]$. O que vem antes não muda, e o que vem depois também não, porque a chance de passar pelas duas é $(1-q_a)(1-q_b)$ nos dois casos. A primeira ordem é melhor ou igual quando $c_a + (1-q_a)c_b \le c_b + (1-q_b)c_a$, isto é, $q_b c_a \le q_a c_b$, ou $c_a/q_a \le c_b/q_b$. Se uma ordem tem vizinhas fora dessa regra, trocá-las não aumenta o gasto. Repetindo, chega-se à ordem crescente, que portanto é ótima.
:::

O resultado tem mais de sessenta anos. Hylton Boothroyd o publicou em 1960, em duas páginas, para peças que precisam passar por vários testes na fábrica [@boothroyd1960]. Com exigências entre as provas, o problema muda de natureza. Wenchao Wei, Kris Coolen e Roel Leus reúnem o que se sabe: há solução eficiente quando as exigências formam uma floresta, e o caso geral é NP-difícil [@wei2013, seção 3]. Para cinco ondas, isso não importa: o programa testa as 120 ordens em um instante. Para um portfólio de oitenta sistemas, importa, e ninguém deveria prometer "a ordem ótima".

E gasto médio não é o único critério respeitável. Aline Saettler, em dissertação na PUC-Rio, estuda problemas desse tipo olhando ao mesmo tempo o custo esperado e o do **pior caso**, porque quase todo o trabalho da área escolhia só um dos dois [@saettler2013, p. 5]. Um diretor pensa do mesmo jeito: a média interessa, e o pior caso é o que o demite.

## Por que o Alameda paga 230 mil a mais, e tem razão
Se a conta diz que as consultas deveriam esperar, a sequência está errada? Não, mas agora ela precisa de um argumento melhor do que "cada onda prova algo". Compre as consultas cedo por duas outras razões.

**O estado de repouso.** Suponha que os funcionários falhem de vez. Na ordem barata, o banco para com uma sombra pronta, uma volta que não funciona e nada no ar para os clientes. Na ordem escolhida, para com 6 milhões de contas usando uma consulta mais rápida. A onda 2 é o seguro contra terminar de mãos vazias. O prêmio do seguro é 230 mil em média.

**A paciência de quem paga.** Projetos longos sem nada visível ficam vulneráveis no primeiro corte de orçamento. Este argumento é da aula, e não do modelo. Bruna o conhece bem: foi a consulta rápida que salvou a campanha dela.

A diferença entre as duas defesas é grande. A primeira diz "a ordem é óbvia", e desmonta quando alguém refaz a conta. A segunda diz "a ordem custa 230 mil a mais, e compramos com isso um lugar onde parar". **Uma decisão fica mais forte quando mostra o próprio preço.**

```svg alt="Três faixas de 18 meses com as cinco ondas em ordens diferentes. A mais barata gasta em média 4,69 milhões, a do meio 4,77 e a escolhida 4,92" legenda="Cada bloco é uma onda, com largura proporcional aos meses. O número à direita é o gasto médio até parar ou terminar. A escolhida custa mais e põe a onda 2 no ar antes do primeiro risco de escrita."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="16" y="36" font-size="15" fill="#a9b7c6" text-anchor="start">mais barata</text><text x="384" y="36" font-size="15" fill="#a9b7c6" text-anchor="end">4,69 mi</text><rect x="17" y="44" width="70" height="34" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="52" y="67" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">1</text><rect x="89" y="44" width="34" height="34" rx="5" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="106" y="67" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">3</text><rect x="125" y="44" width="52" height="34" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="151" y="67" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">4</text><rect x="179" y="44" width="52" height="34" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="205" y="67" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">2</text><rect x="233" y="44" width="106" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="286" y="67" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5</text><text x="16" y="102" font-size="15" fill="#a9b7c6" text-anchor="start">no meio</text><text x="384" y="102" font-size="15" fill="#a9b7c6" text-anchor="end">4,77 mi</text><rect x="17" y="110" width="70" height="34" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="52" y="133" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">1</text><rect x="89" y="110" width="34" height="34" rx="5" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="106" y="133" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">3</text><rect x="125" y="110" width="52" height="34" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="151" y="133" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">2</text><rect x="179" y="110" width="52" height="34" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="205" y="133" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">4</text><rect x="233" y="110" width="106" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="286" y="133" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5</text><text x="16" y="168" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">escolhida</text><text x="384" y="168" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">4,92 mi</text><rect x="17" y="176" width="70" height="34" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="52" y="199" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">1</text><rect x="89" y="176" width="52" height="34" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="115" y="199" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">2</text><rect x="143" y="176" width="34" height="34" rx="5" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="160" y="199" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">3</text><rect x="179" y="176" width="52" height="34" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="205" y="199" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">4</text><rect x="233" y="176" width="106" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="286" y="199" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5</text><text x="16" y="238" font-size="15" fill="#a9b7c6" text-anchor="start">1 sombra, 2 consulta, 3 equipe, 4 clientes, 5 todos</text></svg>
```

## E se os palpites estiverem errados?
As chances da tabela vieram de uma conversa. Alguém vai dizer que 5% para as consultas é otimista. Em vez de defender o número, calcule **quanto ele teria de mudar** para a ordem mudar.

As consultas custam 1,2 milhão. Os funcionários custam 0,8 e param o plano com chance de 20%, razão 4. Pelo teorema, só compensaria, pelo dinheiro, pôr as consultas antes se $1{,}2/q < 4$, isto é, se a chance de elas pararem o plano passasse de **30%**. Ninguém na sala acredita nisso. A conclusão "as consultas vêm cedo por outro motivo" resiste a qualquer palpite razoável.

Faça o mesmo com os clientes. A onda de 5% tem razão 8. Os funcionários continuam na frente enquanto a chance deles for maior que 10%. Aqui a folga é menor, e a exigência da volta ensaiada decide antes da conta.

Este é o uso mais honesto de um modelo com números inventados: ele não diz a verdade, diz **qual número precisa ser discutido**. No Alameda, a discussão que valia a pena era sobre os 25% da sombra. Se o cálculo do antigo estivesse bem documentado, a chance seria menor, e quatro meses de sombra seriam caros demais. A equipe foi verificar. A documentação mais recente tinha onze anos.

## Dezoito meses era o melhor caso
O plano soma a duração de cada onda: $4+3+2+3+6 = 18$. É uma soma de durações **sem nenhum atraso**. Suponha que cada onda termine no prazo metade das vezes, atrase um mês em 30%, dois em 15% e três em 5%. É um atraso médio de 0,75 mês por onda, que muita gente chamaria de otimista.

```python rodar
planos = {
    "sombra": 4,
    "consulta": 3,
    "equipe": 2,
    "5%": 3,
    "todos": 6,
}
atraso = {0: 0.50, 1: 0.30, 2: 0.15, 3: 0.05}


def chances():
    dist = {0: 1.0}
    for meses in planos.values():
        nova = {}
        for t, p in dist.items():
            for a, q in atraso.items():
                fim = t + meses + a
                nova[fim] = nova.get(fim, 0) + p * q
        dist = nova
    return dist


def ate(teto, dist):
    return sum(p for t, p in dist.items() if t <= teto)


dist = chances()
media = sum(t * p for t, p in dist.items())
print(
    "plano:",
    sum(planos.values()),
    "meses; media:",
    f"{media:.2f}",
)
for teto in (18, 20, 22, 24, 26):
    chance = ate(teto, dist)
    print(f"ate {teto} meses ({teto * 0.4:.1f} mi): {chance:.0%}")
```

Só há 3% de chance de terminar em 18 meses. A média é 21,75. E a chance de caber no teto de 8 milhões é de **28%**. A diretoria aprovou o plano com um teto que ele estoura em sete de cada dez futuros possíveis.

```svg alt="Barras com a chance de o plano terminar em cada mês, de 18 a 28. As três primeiras, até 20 meses, somam 28 por cento. As demais somam 72 por cento" legenda="Verde: futuros que cabem no teto. Rosa: futuros que o estouram. O plano aprovado, 18 meses, é a menor barra verde. Atrasos inventados, os mesmos do programa."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><path d="M20 196H384" stroke="#a9b7c6" stroke-width="2"/><rect x="28" y="174.4" width="24" height="21.6" rx="2" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><text x="40" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">18</text><rect x="60" y="131.3" width="24" height="64.7" rx="2" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><rect x="92" y="86.0" width="24" height="110.0" rx="2" fill="#1f5a45" stroke="#34d399" stroke-width="2"/><text x="104" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><rect x="124" y="61.0" width="24" height="135.0" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><rect x="156" y="66.9" width="24" height="129.1" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><text x="168" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">22</text><rect x="188" y="95.2" width="24" height="100.8" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><rect x="220" y="130.3" width="24" height="65.7" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><text x="232" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">24</text><rect x="252" y="159.7" width="24" height="36.3" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><rect x="284" y="179.0" width="24" height="17.0" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><text x="296" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">26</text><rect x="316" y="189.2" width="24" height="6.8" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><rect x="348" y="193.7" width="24" height="2.3" rx="2" fill="#3a2233" stroke="#f472b6" stroke-width="2"/><text x="360" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">28</text><path d="M120 196V44" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="112" y="38" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">teto: 20 meses</text><text x="66" y="92" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">28%</text><text x="66" y="112" font-size="15" fill="#34d399" text-anchor="middle">cabe</text><text x="328" y="92" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">72%</text><text x="328" y="112" font-size="15" fill="#f472b6" text-anchor="middle">estoura</text><text x="200" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">meses até o fim da onda 5</text></svg>
```

Não houve má-fé. Cada onda, sozinha, tem 50% de chance de sair no prazo, e todo mundo sente isso como "provável". Para o conjunto sair no prazo, as cinco precisam acertar: $0{,}5^5 = 3\%$. Uma dissertação da Universidade Federal de Pernambuco registra um caso real: migração de dados com prazo imposto de oito meses, concluída em dezoito [@mendonca2009, p. 101].

E o modelo é gentil. Nele, o pior atraso possível é de 15 meses. Bent Flyvbjerg e colegas reuniram 5.392 projetos de tecnologia e compararam o custo real com o estimado em 4.677 deles. Encontraram outra forma: muitos estouros pequenos e uma cauda pesada, com alguns estouros enormes. O risco é maior do que gestores e pesquisadores costumavam supor [@flyvbjerg2022, p. 607-608 e 615]. A aula [aula:atraso] trata disso. A consequência aqui é prática: peça um teto que caiba nos 22 a 24 meses, ou reduza o escopo. Pedir 8 milhões e torcer é adiar a mesma conversa para o mês 19.

## Quanto precisa valer a terceira tentativa
Volte à sala. A volta falhou duas vezes. Cada tentativa custa 400 mil e um mês. O programa mostra como a chance de acerto deveria cair a cada falha, para três graus de confiança inicial, e quanto a volta precisa valer para a terceira tentativa se pagar.

```python rodar
crencas = {
    "nao sei": (1, 1),
    "confiante": (4, 1),
    "muito": (9, 1),
}
for nome, (certo, errado) in crencas.items():
    linha = []
    for falhas in range(4):
        linha.append(certo / (certo + errado + falhas))
    texto = "  ".join(f"{p:.0%}" for p in linha)
    vale = 0.4 / linha[2]
    print(f"{nome:10} 0, 1, 2, 3 falhas: {texto}")
    print(f"{'':10} apos 2, precisa valer {vale:.2f} mi")
```

A regra por trás é a de Laplace: a chance estimada é $\frac{a}{a+b+k}$ depois de $k$ falhas seguidas, em que $a$ e $b$ resumem a confiança inicial. Quem não tinha opinião precisa acreditar que a volta vale pelo menos 1,6 milhão. Quem começou muito confiante precisa de 530 mil.

Agora compare com o que a volta compra. Sem ela, a onda 4 não começa, e todo o plano depois da onda 2 perde o sentido. O valor é de vários milhões. **Pela conta do dinheiro, insistir vale a pena**, e Bruna tem razão nesse ponto.

O que segura a decisão são duas coisas que a conta não tem. O teto: a terceira tentativa leva a previsão a 8,4 milhões, e quem assina precisa saber antes. E a causa: se ninguém a encontrou, o número $a$ foi inventado para dar o resultado desejado. A regra das três falhas não diz que a terceira é irracional. Diz que, a partir dali, **insistir deixa de ser decisão da equipe**. Passa a ser de quem definiu o teto, com o desenho reaberto. A aula [aula:matar] estuda esse tipo de regra por dentro.

## A central de atendimento é uma peça do sistema
Falta conferir se as ondas cabem em quem atende. Suponha que 6% das contas movidas gerem um contato nos dias seguintes: "meu saldo mudou de cor", "não acho o comprovante". No primeiro dia chegam 30% desses contatos, e a cada dia chegam 70% do dia anterior. A central aguenta 3 mil contatos a mais por dia.

```python rodar
CAPACIDADE = 3000  # contatos extras que a equipe atende por dia


def dias_de_fila(contas, taxa=0.06, pico=0.30, queda=0.70):
    novos = contas * taxa * pico
    fila = maior = 0.0
    dia = 0
    while novos > 1 or fila > 0:
        dia += 1
        fila = max(0.0, fila + novos - CAPACIDADE)
        maior = max(maior, fila)
        novos *= queda
        if fila == 0 and novos < CAPACIDADE:
            break
    return round(maior), dia


for contas in (2_000, 150_000, 300_000, 1_000_000, 5_698_000):
    maior, dias = dias_de_fila(contas)
    print(f"{contas:>9} contas: fila {maior:>6}, dias: {dias}")
```

Com 2 mil ou 150 mil contas, ninguém espera de um dia para o outro. Com as 300 mil da onda 4, sobram mais de 3 mil pessoas sem resposta em algum dia, e a fila leva cinco dias para sumir. A onda 4 inteira, de uma vez, já reprova.

A maior leva sem fila sai de uma divisão: $3.000 / (0{,}06 \times 0{,}30) \approx 167$ mil contas. Então a onda 4 são duas levas de 150 mil. E a onda 5, com 5.698.000 contas, são 35 levas. Uma por semana dá oito meses. O plano reservou **seis**.

Ninguém errou no cálculo, porque ninguém tinha feito o cálculo. A saída não é apertar as levas. É descobrir na onda 4 qual é a taxa de contato de verdade e trabalhar para baixá-la. Para 26 levas semanais caberem em seis meses, a taxa precisa ficar abaixo de 4,5%.

Aqui o plano muda. A onda 4 passa a dever uma **segunda prova**: "no máximo 4,5% das contas geram contato". Sem ela, a onda 5 começa e congestiona. É o tipo de exigência que só aparece quando alguém de atendimento está na sala. Rosa estava.

# linhas
## As cinco ondas, com as seis partes preenchidas
Esta é a folha que Iara levou à diretoria depois da semana difícil. As mudanças em relação ao primeiro plano estão em negrito.

| Onda | Grupo | Exige | Entrega | Estado de repouso |
|---|---|---|---|---|
| 1 Sombra | Ninguém vê | Nada | Cálculo igual, com **mês fechado e virada de ano repetida** | Antigo manda em tudo; o novo pode ser desligado em um dia |
| 2 Consultas | 6 milhões, só leitura | Cálculo igual | Resposta rápida | Antigo manda; consulta nova no ar por tempo indefinido |
| 3 Funcionários | 2 mil contas | As duas anteriores | Volta ensaiada, **com agendamentos** | Voltar os 2 mil ao antigo; **ficar misturado não é repouso** |
| 4 Clientes | **Duas levas de 150 mil** | Volta ensaiada | Um mês limpo e **contato abaixo de 4,5%** | 5% no novo por até seis meses, com equipe para dois lados |
| 5 Todos | **26 levas semanais** | Mês limpo e taxa de contato | Antigo sem uso | Entre duas levas quaisquer, por até um mês |

Leia primeiro a última coluna. Ela é a que muda a conversa com quem paga: em cada linha, diz onde o banco mora se o dinheiro acabar.

```svg alt="Cinco degraus subindo, um por onda. Quatro têm contorno verde contínuo e servem para parar. O terceiro, o da equipe, é tracejado e serve só de passagem" legenda="Suba da esquerda para a direita. Em um degrau verde o banco pode ficar por meses. No tracejado, contas de colegas estão em um lado novo cuja volta não funciona: ou se prova a volta, ou se desce ao degrau 2."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M14 180H82V210H14Z" fill="#17302a" stroke="#34d399" stroke-width="2"/><text x="48" y="170" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">sombra</text><text x="48" y="201" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><path d="M89 150H157V210H89Z" fill="#17302a" stroke="#34d399" stroke-width="2"/><text x="123" y="140" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">consultas</text><text x="123" y="174" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><path d="M164 118H232V210H164Z" fill="#3a2233" stroke="#f472b6" stroke-width="2" stroke-dasharray="6 5"/><text x="198" y="108" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">equipe</text><text x="198" y="142" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">3</text><path d="M239 86H307V210H239Z" fill="#17302a" stroke="#34d399" stroke-width="2"/><text x="273" y="76" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5%</text><text x="273" y="110" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">4</text><path d="M314 52H382V210H314Z" fill="#17302a" stroke="#34d399" stroke-width="2"/><text x="348" y="42" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">todos</text><text x="348" y="76" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">5</text><text x="14" y="232" font-size="15" fill="#34d399" text-anchor="start">verde: dá para ficar</text><text x="386" y="232" font-size="15" fill="#f472b6" text-anchor="end">rosa: só passagem</text></svg>
```

## Onda 1: a sombra precisa ver o que quase nunca acontece
Quatro meses de sombra veem quatro fechamentos de mês. Não veem a virada do ano, o informe de rendimentos nem o dia em que a taxa de juros muda. Esperar por isso custaria 400 mil por mês. A alternativa é **repetir o passado**: rodar no novo os lançamentos do último dezembro e comparar com o que o antigo publicou. A técnica está em [aula:sombra].

A prova da onda 1 é "cálculo igual". Igual não é certo: se o antigo arredonda errado há vinte anos, o novo só passa se repetir o erro. A equipe achou três casos assim. Decidiu repetir dois e corrigir um, com o jurídico na sala, porque corrigir o terceiro mudava o valor cobrado de clientes. Uma sombra boa produz decisões, e não só um placar verde.

**Critério de parada desta onda.** Se depois de dois meses a lista de causas de diferença ainda cresce, o problema é que ninguém sabe o que o antigo faz. Isso pede entrevistas, e não mais comparação.

## Onda 2: ler parece inofensivo
Consultar não estraga dado. Pode estragar decisão. Se a cópia que alimenta a consulta atrasa vinte minutos em um dia de pagamento, a pessoa vê um saldo que já não existe e faz uma compra que será recusada. A aula [aula:extrato] mostra esse episódio neste mesmo banco. Por isso o "resposta rápida" da primeira passada precisa de uma companheira: **quão velho o dado pode estar**, e o que a tela mostra quando passa disso.

A onda 2 tem o melhor estado de repouso do plano. O banco pode ficar nela por anos. Isso é uma vantagem e um perigo, porque o alívio de ter algo pronto pode tirar a energia do resto. O remédio é escrever, já na aprovação, que a onda 2 **não** resolve o motivo do projeto, que é a dificuldade de mudar o sistema antigo.

## Onda 3: o que "a volta falhou" quer dizer, exatamente
Na terça-feira, alguns lançamentos não voltaram. O relatório da equipe precisou responder a cinco perguntas antes de qualquer nova tentativa.

1. **Quantos e de que tipo?** Foram 40 lançamentos, todos débitos agendados criados depois da ida.
2. **O dinheiro ficou errado ou o registro ficou incompleto?** Os saldos bateram. Faltaram compromissos futuros.
3. **Alguém descobriu ou alguém reclamou?** A conferência achou 31. Nove foram achados por colegas, dois dias depois. **É o dado mais grave da lista.**
4. **A causa foi demonstrada?** Na primeira falha, não: havia uma suspeita. Na segunda, sim: o caminho de volta copiava os agendamentos pela data de criação do contrato, e não do agendamento.
5. **O que mais usa o mesmo caminho?** Consórcio, seguro e doação mensal.

A terceira resposta muda a prova exigida. "Volta ensaiada" passa a querer dizer: todas as promessas da lista voltam, **e a conferência encontra sozinha o que não voltou**. Um ensaio em que a volta dá certo e ninguém testou se a conferência acharia uma falha prova metade. Dá para testar plantando dez erros de propósito.

Funcionários são colegas, e isso tem um lado incômodo. Eles não escolheram o banco em que recebem do mesmo jeito que um cliente escolhe, e podem não se sentir à vontade para reclamar. O Alameda pediu adesão voluntária, com um canal que não passava pela chefia e com a promessa escrita de cobrir qualquer prejuízo no mesmo dia. Sobraram contas suficientes para o teste.

## Onda 4: o grupo que se parece com os difíceis
Cinco por cento dos clientes podem ser 300 mil pessoas jovens, com celular novo e uma conta simples. A prova sairia linda e não serviria para os outros 95%. A composição da onda entra na folha: conta conjunta, menor com responsável, conta de empresa pequena, pessoa atendida em agência, conta com bloqueio judicial, conta parada há anos, cada uma com um **mínimo**. Quantas de cada, e por que sortear dentro de cada tipo, é de [aula:coorte].

A regra brasileira reforça o ponto. O relacionamento com clientes deve incluir tratamento justo e equitativo, considerando os perfis e as **vulnerabilidades associadas** [@cmn4949, art. 3º]. Na leitura desta aula, isso pesa contra dois desenhos comuns: deixar para o fim, sem plano, quem depende da agência; e usar como cobaia quem tem menos condição de reclamar. A norma também exige que as informações necessárias à decisão do cliente sejam claras e precisas [@cmn4949, art. 4º]. Um aviso de que "melhorias foram realizadas" não ajuda quem teve o débito automático afetado.

Se a migração mexe nas regras de funcionamento da conta, o contrato pode precisar mudar, porque é nele que ficam as características da conta, as formas de movimentação e os procedimentos de encerramento [@cmn4753, art. 4º]. Mudar de sistema sem mudar nada disso é o caso mais tranquilo. O jurídico precisa confirmar qual dos dois é o seu.

## Onda 5: vinte e seis portas pequenas
"Todos" não é um passo. São 26 levas de cerca de 219 mil contas, e cada uma pode ser a última por um mês. Duas regras evitam que a rotina adormeça a equipe.

**A leva seguinte é decidida pela anterior, e não pelo calendário.** Quem assina olha o painel na quinta para liberar a segunda.

**A dificuldade não fica para o fim.** Cada leva leva a sua parte dos casos difíceis. Se eles se acumulam, a leva 26 vira um projeto novo, com o antigo inteiro ligado por causa dela.

E a prova da onda não é "todos no novo". É o antigo **sem uso**: nenhuma gravação, nenhuma consulta, nenhuma rotina noturna, por um ciclo que inclua o evento mais raro. O desmonte tem orçamento próprio desde o começo. No sistema britânico que liquida pagamentos entre bancos, os planos de desmonte do antigo eram um dos critérios de prontidão da estreia, e a retirada estava quase completa quatro meses depois de começar [@nao2025, p. 43].

## Depois da última onda, a história continua guardada
O antigo desliga, e o dever de guardar permanece. A regra contra lavagem de dinheiro manda conservar por **no mínimo dez anos** as informações de conhecimento do cliente, contadas do primeiro dia do ano seguinte ao fim do relacionamento, e os registros de operações, contados do primeiro dia do ano seguinte ao da operação [@bcb3978, art. 67]. Um lançamento de março de 2027 precisa estar disponível até o fim de 2037. Outras áreas têm outros prazos, e o maior vence.

Então o plano tem uma sexta linha, que não é onda: **levar a história para um lugar legível sem o sistema antigo**, e provar isso recuperando um lançamento de nove anos atrás, com cronômetro. Se essa linha faltar, o banco mantém um sistema inteiro ligado como estante.

## O que o regulador espera ver no caminho
As ondas são uma decisão do banco. As normas que lemos não dizem quantas devem existir nem em que ordem. Elas pedem coisas que uma boa sequência produz de qualquer jeito.

| O que a norma pede | Onde está | O que serve de evidência no plano |
|---|---|---|
| Identificar **antes** os riscos de mudanças significativas em processos e sistemas | Resolução 4.557, art. 7º, V [@cmn4557] | A folha das ondas, com data anterior à onda 1 |
| Análise de impacto, estratégias e planos de continuidade, com testes | Resolução 4.557, art. 20 [@cmn4557] | O ensaio da volta e o que ele achou |
| Verificar a capacidade do prestador antes de contratar nuvem ou processamento relevante | Resolução CMN 4.893, art. 12 [@cmn4893] | O relatório de avaliação, com pendências |
| Comunicar a contratação ao Banco Central em até **dez dias** depois dela | Resolução CMN 4.893, art. 15 [@cmn4893] | O protocolo |
| Prever cenários de interrupção e de **troca do prestador** | Resolução CMN 4.893, art. 19 [@cmn4893] | O estado de repouso de cada onda |

Há um detalhe que o cronograma costuma esquecer. O contrato do serviço em nuvem é assinado meses antes da onda 1, e o prazo de dez dias corre a partir **dele**, e não da migração. E a norma mudou em dezembro de 2025, com novas exigências de controle [@cmn4893]. Uma onda planejada em 2025 para acontecer em 2027 precisa ser relida contra o texto do dia. Ponha uma linha no plano: "reler as normas antes de cada onda", com nome.

Este quadro é um ponto de partida, lido em 29 de dezembro de 2026. Ele não lista tudo o que se aplica a um banco, e não substitui quem responde por isso.

## A carta de parada, escrita antes
Três paradas diferentes costumam caber na mesma palavra. O Alameda as separou, porque pedem velocidades e pessoas diferentes.

| Parada | O que dispara | Quem decide | Em quanto tempo | O que acontece |
|---|---|---|---|---|
| **De proteção** | Uma conta de cliente errada, sem causa conhecida | Quem está de plantão, sozinho | Minutos | Nenhuma conta nova vai; as da leva voltam se a volta estiver provada |
| **De desenho** | A mesma prova falhou três vezes, ou a lista de causas não para de crescer | Iara e Denise propõem; Olavo assina | Dias | O plano volta à mesa, e o estado de repouso vira a casa |
| **De dinheiro** | A **previsão** passa do teto | A diretoria | Uma reunião já marcada | Reduzir escopo, encerrar em repouso ou aumentar o teto por escrito |

Três frases dessa carta deram trabalho e merecem ser copiadas.

**"Uma pessoa pode parar. Para recomeçar, são duas."** Parar tem de ser barato. A assimetria é de propósito.

**"A previsão, e não o gasto."** O teto dispara quando a conta futura passa dele, com o gasto ainda no meio. Esperar o dinheiro acabar é perder as opções.

**"Parar não encerra ninguém."** O encerramento de um projeto tem consequência para quem trabalha nele. Se a pessoa que aperta o botão perde o emprego por isso, o botão não existe.

## Uma pessoa parou, e não era nada
A frase "uma pessoa pode parar" é cômoda de escrever e difícil de sustentar na segunda-feira seguinte. A cena é composta e fictícia, em outra casa, com números inventados.

Uma concessionária de rodovias troca o sistema que cobra o pedágio por etiqueta. São 18 praças, em seis ondas de três. A terceira onda entra em uma quinta-feira, véspera de feriado. Às 17h40, Janete, supervisora de plantão, vê na conferência 11 passagens cobradas em dobro, em 4.200. Ninguém sabe a causa. A carta de parada é clara: cobrança errada sem causa conhecida, o plantão para. Ela para.

No sábado, a causa aparece. Um carro da empresa de manutenção levava **duas etiquetas** no vidro e passou onze vezes. Nenhum motorista foi prejudicado. A próxima data livre é dali a quatro semanas, e o atraso custa 180 mil reais.

Valmor, diretor de operações, passa na sala dela na segunda, às 8h. É cordial. "Você fez o que estava escrito. Da próxima vez, me liga antes."

### O que se sabia às 17h40
Julgar Janete pelo carro da manutenção é julgá-la com uma informação de sábado. Refaça a conta com a de quinta.

As três praças receberiam 360 mil passagens no feriado. Se 11 em 4.200 fosse a taxa de verdade, seriam cerca de **940 cobranças em dobro**. A equipe estimava em 1,2 milhão o custo de deixar um defeito real atravessar o feriado: devoluções, multa do contrato e a onda desfeita às pressas. Parar custa 180 mil. Então parar compensa sempre que a chance de o defeito ser real passar de $180/1.200 = 15\%$.

E qual era a chance? Nas duas ondas anteriores e nos ensaios, oito alarmes desse tipo tinham sido investigados. Dois eram defeitos. Dá 25%, com uma amostra pequena. **A mesma conta que recomenda parar prevê três paradas à toa para cada uma certa.** Quem escreve a regra compra esse pacote inteiro.

### "Me liga antes" pode até ser uma boa regra
Valmor não quer esconder defeito. Ele responde ao órgão público pela data, e soube da parada por um telefonema de fora. O pedido merece uma conta, e não uma cara feia.

| Para cada oito alarmes | Paradas à toa | Defeitos que passam | Custo |
|---|---|---|---|
| Janete para sozinha | 6 | 0 | 1,44 milhão |
| Liga antes, e a ligação evita 4 das 6 paradas, mas deixa passar 1 dos 2 defeitos | 2 | 1 | 1,74 milhão |
| Liga antes, e a ligação evita as 6 e não deixa passar nenhum | 0 | 0 | 0,36 milhão |
| Ninguém para | 0 | 2 | 2,40 milhões |

A terceira linha seria ótima. Ela supõe que, às 17h40 da véspera do feriado, um diretor com a data na cabeça julga melhor do que a conferência. Pode ser. Só que o telefonema muda a pergunta. Janete deixa de perguntar "isto está errado?" e passa a perguntar "tenho certeza bastante para incomodar o Valmor?".

Há um agravante medido. Sriraj Aiyer e colegas repetiram, com 692 pessoas pela internet, um experimento clássico: a mesma decisão médica, descrita com final bom ou ruim. O final mudou bastante a nota dada à **decisão**. Mudou até entre quem declarou que o resultado não deveria contar [@aiyer2023]. São cenários escritos, sem chefe nem dinheiro. O aviso serve para Valmor: ele pode acreditar que julga a regra, e estar julgando o sábado.

### O que ficou combinado
Iolanda, que responde pela sequência das ondas, junta os dois. Fica assim: Janete para sozinha, e **depois** liga. Uma segunda pessoa tem uma hora para procurar a causa, com uma lista curta que começa por "é carro nosso?". Se achar, a onda volta no mesmo dia, com as duas assinaturas. Valmor é avisado em até dez minutos, por mensagem, e nunca saberá de fora.

Teria salvado aquela quinta? Talvez. A hora de busca exige outra pessoa de plantão em véspera de feriado, e alguém perdeu a viagem com a família na onda seguinte. A regra também continuará parando à toa. Iolanda escreve isso no plano: "esperamos três falsos para cada verdadeiro, até termos dado melhor".

Faltava uma coisa, e ela não cabe em carta nenhuma. Na reunião de quarta, com trinta pessoas, alguém faz piada com "o feriado da Janete".

::: exercicio O que Valmor diz na quarta-feira
Escreva a fala de Valmor, em até seis frases, logo depois da piada. Os 180 mil são reais, e todos sabem disso.
:::
::: solucao
Uma versão: "Paramos na quinta por minha regra, e ela funcionou. Às 17h40 havia cobrança em dobro sem explicação, e eu teria parado também. Custou 180 mil, que saem do orçamento do projeto, e não da área da Janete. Pedi que ela me ligasse antes de parar. Retiro o pedido: ela para e depois me avisa. O que muda é que agora alguém procura a causa na primeira hora."

**Correção, de 0 a 5.** Defende a decisão com o que se sabia na hora (2). Diz o custo e onde ele cai (1). Corrige em público a frase dita em particular (1). Anuncia uma melhoria na busca da causa, e não na coragem de parar (1). Perde um ponto quem trata Janete como heroína: a próxima pessoa precisa achar que parar é parte do trabalho.
:::

**Um degrau acima.** Quem é principal conta as paradas. Se em seis ondas não houver nenhuma à toa, desconfia de que o botão não está sendo usado. Uma diretora olha para a frase das 8h de segunda. Dita com simpatia, por quem assina as avaliações, "me liga antes" revogou uma regra que a diretoria inteira tinha aprovado, e ninguém registrou a mudança. A carta de parada vale o que quem a assinou disser depois da primeira parada errada.

# quebre
## Trocar a ordem é o erro visível; estes são os outros
Na primeira passada, Bruna propôs os clientes antes dos funcionários e multiplicou por 150 quem ficaria exposto à primeira volta. É um erro que se vê no quadro. Os que derrubam planos aprovados são mais discretos.

## A onda que terminou em lugar nenhum
A equipe concluiu a onda 3 com 1.960 contas no novo e 40 devolvidas à mão ao antigo, "por enquanto". Três meses depois, ninguém sabe dizer por que aquelas 40 estão lá. Elas têm uma rotina própria, uma planilha e uma pessoa que confere. É um estado que não foi desenhado e que agora precisa ser mantido.

Um caso real mostra a mesma falha em escala de país. A receita federal dos Estados Unidos suspendeu, em 2022, seis iniciativas de modernização para usar o dinheiro em prioridades mais urgentes. Duas eram essenciais para substituir o sistema que guarda as contas dos contribuintes. As equipes foram para outros projetos, e as datas passaram a ser desconhecidas [@gao2023, p. 21]. Suspender pode ter sido certo. O que o episódio ensina é que **toda sequência longa será interrompida alguma vez por um motivo que nada tem a ver com ela**: um orçamento, uma eleição, uma crise. A pergunta do estado de repouso é para esse dia.

O contraste vem do Banco da Inglaterra. A troca do sistema de liquidação foi dividida em **estados de transição**, cada um com função nova e capaz de operar sozinho se os seguintes atrasassem ou não acontecessem [@nao2025, p. 40]. Houve quatro replanejamentos no caminho [@nao2025, p. 20], e o desenho permitia parar entre um estado e outro.

::: exemplo O teste da segunda-feira
Para cada onda, complete a frase: "se o projeto for cancelado na segunda-feira seguinte, na terça o banco…". Se a resposta tiver as palavras "provisório", "manual" ou "por enquanto", a onda ainda não tem fim.
:::

## A economia que era só mudança de data
Adiar uma onda parece neutro. No programa britânico de benefícios, o governo decidiu em 2022 adiar para 2028 a passagem de quem recebia um benefício por dificuldade de trabalhar, para economizar cerca de 1 bilhão de libras em pagamentos. A estimativa **não incluía** o efeito nos custos de implantação, inclusive o de retomar a atividade em 2028 [@nao2024, p. 10]. E a economia existia porque, no conjunto, aquelas pessoas receberiam mais no sistema novo. O departamento calculava que 51% delas estariam melhor nele, em cerca de 130 libras por mês [@nao2024, p. 11].

O caso é duro, porque mostra as duas contas que somem quando alguém diz "vamos deixar esse grupo para depois". O custo de voltar a montar a equipe. E o que as pessoas do grupo **deixam de receber** enquanto esperam. No Alameda, o último grupo fica sem a consulta em tempo real, sem o limite recalculado e com o sistema mais frágil. A última onda não é neutra. Alguém está pagando por ela com espera.

## A condição que ninguém fecha
"Aprovado, com ressalvas" é a forma mais educada de pular uma prova. Na segunda semana, alguém propôs liberar a onda 4 "condicionada à correção da volta até o fim do mês". Parece prudente. Ela troca a ordem de duas palavras: a prova deixa de ser **exigência para começar** e vira **tarefa durante**.

A partir daí, a pressão muda de lado. Antes, quem queria avançar precisava mostrar a prova. Agora, quem quer parar precisa justificar por que interromper 150 mil contas que já andam bem. A regra do plano é curta: **uma prova exigida não admite condição**. Se a diretoria quiser dispensá-la, pode, com esse nome: "dispensamos a prova da volta, e assumimos que, em caso de erro, os clientes esperam". Poucas pessoas assinam essa frase. Quem a assina pode ter um bom motivo, e então ele fica registrado.

## Cinco relatórios verdes e um plano vermelho
Cada onda tem um responsável, e cada um informa o próprio estado. Na soma, ninguém disse que o plano não cabia na central de atendimento, porque ninguém é dono da soma.

David Ford e John Sterman estudaram por que projetos chegam perto do fim no prazo e empacam. O modelo deles mostra que juntar mais fases ao mesmo tempo, junto com as reações habituais à pressão do prazo, agrava o atraso e piora a qualidade [@ford2003, p. 177]. No plano do Alameda, a tentação aparece na hora em que falta prazo: começar a onda 4 enquanto se conserta a 3. As duas andariam mais rápido, e a 4 carregaria o defeito da 3 para 300 mil pessoas.

O remédio é um papel de uma linha: **quem responde pela sequência inteira**, com autoridade para dizer que cinco verdes somam um vermelho. No Alameda, é Iara. Ela precisa de uma hora por semana com atendimento, contabilidade e jurídico, que são as áreas onde a soma aparece.

## O seguro que custou caro, e foi pago
Manter a volta possível tem preço, e às vezes ele assusta. No aeroporto europeu estudado por Stefan Strobl, em tese na Universidade Técnica de Viena, o sistema central não podia parar por mais de uma hora sem fechar uma pista, e em quatro horas o aeroporto inteiro fecharia. A equipe escolheu uma migração por partes, com operação paralela longa e volta praticamente imediata ao antigo. Strobl chama essa volta de apólice de seguro e registra que o custo extra foi **substancial** [@strobl2019, p. 55-56].

É o melhor argumento contra esta aula, e merece ser levado a sério. Dezoito meses com dois sistemas custam 7,2 milhões no plano, e o Alameda poderia gastar esse dinheiro de outra forma. Há bancos menores para quem a troca em um feriado, bem ensaiada, é a decisão certa. A aula [aula:bigbang] mostra em que condições. **Ondas não são uma virtude. São um seguro**, e quem compra seguro deve conhecer o prêmio, a cobertura e a franquia.

## Quem paga a ordem escolhida
Toda sequência distribui risco e espera. No plano do Alameda, os funcionários correram o primeiro risco. Os 5% escolhidos correm o segundo. Os últimos ficam por mais de um ano no sistema que o próprio banco considera difícil de manter.

Escreva isso na folha e responda a três perguntas. Quem foi exposto primeiro podia recusar? Quem ficou por último sabe por quê, e sabe até quando? Se algo der errado, quem corre atrás: o cliente ou o banco? A terceira tem uma resposta que o Alameda pôs no contrato interno: **o banco descobre, avisa e corrige antes de a pessoa ligar**. Quando não consegue, é porque a conferência falhou, e isso aciona a parada de proteção. O compromisso tem um custo por mês, e ele entra na previsão junto com as máquinas.

## Quando não usar este desenho
**Poucas contas.** Uma cooperativa com 8 mil associados pode ensaiar tudo e trocar em um fim de semana. Cinco ondas custariam mais que o risco.

**O antigo está para cair.** Se o fornecedor encerra o suporte em seis meses, 18 meses de ondas é uma escolha impossível. Reduza o escopo até caber, e aceite uma troca maior.

**A regra de cálculo vai mudar junto.** Se o objetivo é também redesenhar os produtos, a sombra não serve, porque não há com o que comparar. Separe: primeiro o mesmo produto no sistema novo, depois o produto novo.

**Ninguém quer morar no estado de repouso.** Se a resposta honesta à frase da segunda-feira é sempre "não dá para ficar", as ondas são fatias de uma troca única. Planeje-a como tal.

# agora
## A página que foi à diretoria
Olavo tem quarenta minutos e outros três assuntos. Este é o texto que Iara mandou na véspera, com os números desta aula. O caso é fictício.

**Decisão pedida.** Escolher entre três caminhos, até sexta: (A) uma terceira tentativa da volta, com teto novo de 9,6 milhões; (B) ficar na onda 2 e encerrar; (C) reduzir o escopo a contas novas.

**Recomendação.** A, porque a causa foi demonstrada na segunda falha. Se a terceira falhar, passamos a B sem nova reunião.

| | A: terceira tentativa | B: ficar na onda 2 | C: só contas novas |
|---|---|---|---|
| Previsão | 8,4 milhões; faixa de 8,4 a 10 | O já gasto, mais a devolução dos 2 mil | Sem data para acabar |
| O cliente ganha | Tudo, ao fim | Consulta rápida, já no ar | Só quem chega agora |
| O pior caso | Mais 400 mil e um mês, e vamos a B | O antigo continua difícil de mudar | Dois sistemas para sempre |
| O que nos faria mudar | A causa não se confirmar no teste de quinta | Um risco novo no sistema antigo | Um teto novo, com prazo |

**De onde vem o 9,6.** Com o mesmo modelo de atrasos, faltando as ondas 4 e 5, há 93% de chance de caber nele. Com 8,8 milhões seriam 55%.

**O que não sabemos.** A taxa de contato dos clientes. Supusemos 6%, e o plano só cabe em seis meses de levas semanais com 4,5% ou menos. A onda 4 mede isso.

**O que mudou desde a aprovação.** O teto de 8 milhões tinha 28% de chance de bastar, e nós não dissemos. O erro foi nosso.

**Quem é contra, e por quê.** Denise prefere B: acha que a conferência ainda não encontra todas as falhas. O argumento dela está no anexo, escrito por ela.

Cinco linhas fazem o trabalho. A recomendação vem com **condição de saída**. O pior caso de cada caminho está na mesma tabela. O que não se sabe tem nome e data para ser sabido. O erro foi dito por quem o cometeu. E a discordância foi escrita pela pessoa que discorda, e não resumida por quem perdeu a paciência com ela.

## As opções recusadas merecem a melhor defesa
Quem decide confia mais em uma recomendação quando percebe que as outras foram levadas a sério. O teste é este: uma pessoa favorável à opção recusada leria o seu parágrafo e diria "é isso mesmo que eu penso".

**Trocar tudo em um feriado.** A melhor defesa: acaba com 18 meses de dois sistemas, que são o maior custo do plano; elimina a ponte, a conferência dupla e as levas; e concentra a atenção do banco em uma data, em vez de cansá-lo por um ano e meio. O que pesa contra, no Alameda: a volta teria sido testada pela primeira vez com 6 milhões de contas, e sabemos o que aconteceu com 2 mil. O que nos faria escolhê-la: três ensaios completos seguidos, com volta, e um feriado longo o bastante para desfazer.

**Levar os programas antigos para outra máquina.** A melhor defesa: é o caminho mais curto, preserva um cálculo que funciona há décadas e corta boa parte da despesa de infraestrutura. Em cinco modernizações estudadas por Khadka e colegas, as duas que fizeram isso economizaram muito e continuaram com a linguagem antiga [@khadka2015, p. 484-485]. O que pesa contra: o motivo do projeto é a dificuldade de mudar, e ela viajaria junto. O que nos faria escolhê-la: se o problema fosse o preço da máquina, e não o tempo de lançar um produto.

**Não fazer nada.** Esta opção costuma faltar no papel. A melhor defesa: o antigo funciona, o dinheiro rende em outro lugar e a tecnologia de daqui a três anos será melhor. O que pesa contra: a equipe que conhece o antigo se aposenta. Se isso não for verdade no seu caso, leve a opção a sério.

## O teste de quinta-feira
Olavo só aceitou discutir a opção A depois de ver a causa. A cena é curta, e foi ela que decidiu.

**Denise:** "Peguei 200 contas de teste e criei agendamentos em dias diferentes. Com o programa de ontem, a volta perde 11. São todos de contratos antigos com agendamento novo."

**Iara:** "É a causa que suspeitávamos. Com a correção?"

**Denise:** "Zero. E plantei dez erros de outros tipos. A conferência achou os dez."

**Olavo:** "Então está resolvido?"

**Denise:** "Está demonstrado em 200 contas inventadas por mim. Eu conheço os casos que conheço. A terceira tentativa é para os que eu não conheço."

**Olavo:** "E por que você ainda prefere parar na onda 2?"

**Denise:** "Porque nove colegas acharam erros que nós não achamos. Se eu estiver errada, custa um mês a mais. Se vocês estiverem errados, custa a confiança de quem confia na gente."

A resposta de Denise não venceu. Entrou no anexo, e mudou uma linha do plano: a terceira tentativa passou a incluir consórcio, seguro e doação, que usam o mesmo caminho. Uma discordância bem ouvida melhora a decisão que a contraria.

## Dez minutos em pé
1. **Um minuto: a decisão.** "Preciso que escolham entre três caminhos. Recomendo o primeiro, com uma condição."
2. **Dois minutos: onde estamos.** A sombra e as consultas valem dinheiro hoje. A volta falhou duas vezes, entre funcionários, e nenhum cliente foi atingido.
3. **Dois minutos: por que nesta ordem.** "A ordem mais barata pelo papel é outra. Pagamos 230 mil a mais, em média, para ter um lugar onde parar. Estamos nele agora."
4. **Três minutos: o dinheiro, em faixa.** "Vai custar entre 8,4 e 10 milhões. O mais provável é perto de 9."
5. **Um minuto: a saída.** "Se falhar, paramos na onda 2, e não volto a pedir."
6. **Um minuto: silêncio.** Deixe a primeira pergunta vir.

O quarto item assusta quem apresenta. Dizer uma faixa parece fraqueza. Anne Marthe van der Bles e colegas testaram isso com notícias, em cinco experimentos com 5.780 pessoas. Quem recebeu a incerteza junto com o número percebeu mais incerteza, e a confiança caiu **pouco**. A queda veio principalmente de dizer em palavras que "há incerteza". Com uma **faixa numérica**, o efeito foi perto de zero: $-0{,}03$ desvio-padrão, contra $-0{,}21$ na versão em palavras [@vanderbles2020]. São leitores de notícias, e não diretorias aprovando orçamento; a transposição é desta aula. Mesmo assim, a escolha prática é clara: diga "entre 8,4 e 10", e nunca "pode variar um pouco".

## Oito perguntas que virão, e o que responder
**"Por que não fazer tudo em um feriado?"** Porque a volta seria testada pela primeira vez com 6 milhões de contas. Já sabemos que ela falhou duas vezes com 2 mil.

**"Por que não começar pelos clientes que dão mais lucro?"** Porque são também os que mais perdemos se a volta falhar. Eles ganharam a consulta rápida na onda 2.

**"Você disse 8 milhões e agora diz 9. O que garante que não serão 12?"** Nada garante. Doze exigiria doze meses de atraso, e paramos muito antes: a previsão é revista todo mês, e o teto dispara pela previsão.

**"O fornecedor garante que funciona."** Peça a garantia na forma de prova: que ele rode a volta com as nossas contas, na nossa frente, com dez erros plantados.

**"Outro banco fez em um ano."** Pergunte quantas contas, o que ficou no antigo e quando a última fatura foi paga. Muitas vezes a resposta é a do relatório de progresso, e não a do desligamento.

**"E se eu disser não a tudo?"** Então ficamos na onda 2. É um lugar seguro, e a despesa de manter os dois lados acaba. O custo muda de endereço: cada produto novo continua demorando meses, porque o sistema antigo é difícil de mudar.

**"O regulador aceita?"** As normas que lemos pedem risco identificado antes, continuidade testada e comunicação de contratos relevantes. O quadro está no anexo, e a palavra final é do jurídico e da área de regulação.

**"Você apostaria o seu emprego nisso?"** É uma pergunta ruim, e merece uma boa resposta: "aposto que saberemos cedo se eu estiver errada, e que custará pouco descobrir. Foi para isso que desenhamos assim".

## Na segunda-feira, em uma hora
1. **Dez minutos.** Escreva as ondas do seu plano em uma coluna. Ao lado, a prova que cada uma entrega. Onde não houver prova, escreva "tarefa".
2. **Dez minutos.** Complete para cada uma: "se cancelarem na segunda, na terça nós…".
3. **Quinze minutos.** Some as durações. Peça a cada responsável o melhor caso, o provável e o pior. Some os prováveis. Compare com o teto.
4. **Quinze minutos.** Ligue para o atendimento. Quantos contatos a mais por dia eles aguentam? Divida.
5. **Dez minutos.** Escreva as três paradas, com nome e tempo. Mande para quem assina, antes que alguma seja necessária.

## Exercícios
::: exercicio 1. O que falta nesta onda?
"Onda 2: em abril, migrar as contas de pessoa jurídica da região Sul." Quais das seis partes estão presentes? Reescreva a onda inteira, inventando o que faltar.
:::
::: solucao
Há grupo e mudança. A data não é teto. Faltam a prova exigida, a prova entregue, o estado de repouso e o teto. Uma versão possível: "Grupo: 12 mil contas de empresas do Sul, com ao menos 500 que pagam folha. Exige: volta ensaiada com agendamentos. Entrega: um pagamento de folha completo sem diferença. Repouso: as 12 mil no novo por até quatro meses, com ponte para transferências. Teto: três meses e 900 mil." Se a sua prova for "contas migradas com sucesso", tente de novo: ela descreve a tarefa.
:::

::: exercicio 2. A ordem livre, na mão
Três provas independentes: A custa 6 e para o plano com chance 30%; B custa 2 e para com 20%; C custa 3 e para com 5%. (a) Qual é a ordem de menor gasto esperado? (b) Calcule o gasto dessa ordem e o da ordem inversa. (c) Agora B exige A. O que muda?
:::
::: solucao
(a) As razões são $6/0{,}3 = 20$, $2/0{,}2 = 10$ e $3/0{,}05 = 60$. Ordem: B, A, C. (b) B, A, C: $2 + 0{,}8 \times 6 + 0{,}8 \times 0{,}7 \times 3 = 8{,}48$. C, A, B: $3 + 0{,}95 \times 6 + 0{,}95 \times 0{,}7 \times 2 = 10{,}03$. (c) As ordens permitidas são A-B-C, A-C-B e C-A-B. A-B-C: $6 + 0{,}7 \times 2 + 0{,}7 \times 0{,}8 \times 3 = 9{,}08$. A-C-B: $6 + 0{,}7 \times 3 + 0{,}7 \times 0{,}95 \times 2 = 9{,}43$. A melhor é A-B-C. A exigência custa $0{,}60$ em média, e esse é o preço máximo que vale pagar para eliminá-la.
:::

::: exercicio 3. A chance do conjunto
Um plano tem $n$ ondas, cada uma com chance $p$ de sair no prazo, independentes. (a) Qual a chance de todas saírem? (b) Para $n = 5$, que $p$ dá 80% no conjunto? (c) Em geral, os atrasos têm causa comum: a mesma equipe, o mesmo fornecedor. Isso aumenta ou diminui a chance de todas saírem no prazo, com o mesmo $p$? E a chance de um atraso muito grande?
:::
::: solucao
(a) $p^n$. (b) $0{,}8^{1/5} = 95{,}6\%$ em cada uma. (c) Aumenta a chance de todas no prazo: no extremo em que as cinco dependem de uma só causa, a chance é $p$, e não $p^5$. Aumenta também a chance de atraso enorme, porque, quando uma atrasa, as outras tendem a atrasar. A média não muda; a faixa se alarga. Por isso a causa comum é boa notícia para quem olha "tudo no prazo" e má para quem precisa pagar o pior caso.
:::

::: exercicio 4. Quando a prova plantada falha
Para testar a conferência, a equipe planta 10 erros. A conferência acha 8. (a) Qual é a estimativa da chance de achar um erro? (b) Se a volta real produziu erros e a conferência achou 31, quantos você estima ao todo? Compare com os 40 do caso. (c) Que suposição está por trás, e como ela pode falhar?
:::
::: solucao
(a) 80%. (b) $31/0{,}8 \approx 39$, perto dos 40. (c) Supõe que os erros plantados são tão visíveis quanto os reais. Quem planta escolhe erros que consegue imaginar, e os reais incluem os que ninguém imaginou. No caso, os nove que escaparam eram de um tipo só, agendamentos. Se nenhum erro plantado for desse tipo, a estimativa sai otimista. Peça que os erros sejam plantados por alguém de fora da equipe. Com dez, a margem é larga: 8 de 10 é compatível com uma chance real entre cerca de 44% e 97%.
:::

::: exercicio 5. A leva que cabe
A central aguenta $K$ contatos a mais por dia. Uma leva de $N$ contas gera $rN$ contatos ao todo, uma fração $f$ deles no primeiro dia, e o fluxo cai com razão $g$ por dia. (a) Mostre que não há fila se $N \le K/(rf)$. (b) Com levas a cada 7 dias, a leva seguinte encontra restos da anterior. Mostre que, em regime, o primeiro dia recebe $rfN/(1-g^7)$. (c) Refaça a conta do Alameda com $K = 3.000$, $r = 6\%$, $f = 30\%$ e $g = 0{,}7$.
:::
::: solucao
(a) O primeiro dia é o pior, porque o fluxo cai. Se $rfN \le K$, nenhum dia passa da capacidade. (b) A leva de $j$ semanas atrás ainda manda $rfN\,g^{7j}$. A soma é geométrica: $rfN(1 + g^7 + g^{14} + \dots) = rfN/(1-g^7)$. (c) $g^7 = 0{,}082$. A leva máxima cai de 167 mil para $167 \times (1 - 0{,}082) \approx 153$ mil. São 38 levas para 5,7 milhões, e não 35. A conta da aula era generosa. Note também que $f/(1-g)$ deveria ser 1 se todos os contatos chegassem nesse ritmo: $0{,}3/0{,}3 = 1$. Os números são coerentes.
:::

::: exercicio 6. Defenda a ordem que você não escolheu
Escreva a melhor defesa possível da ordem sombra, funcionários, 5%, consultas, todos. Depois diga que fato faria você adotá-la.
:::
::: solucao
Uma boa defesa: gasta 230 mil a menos em média; chega ao risco maior, a volta, três meses antes; evita construir uma cópia de leitura que será refeita quando as contas mudarem de lugar; e impede o alívio prematuro de "já entregamos algo". Fatos que a tornariam melhor: a consulta atual já ser boa, e o cliente não notar a diferença; o orçamento estar garantido por lei ou contrato, de modo que ninguém precise de resultado visível; ou a chance de os funcionários pararem o plano ser bem maior que 20%.
:::

## Um caso em que as provas brigam
::: exercicio 7. Questão de qualificação: o Banco Jatobá e a onda que ninguém quer
O Banco Jatobá é fictício, com 2 milhões de contas de depósito. Está no mês 13 de 20. As ondas 1 a 3 terminaram. A onda 4, com 100 mil contas, roda há seis semanas.

**Os números.** Diferenças na conferência: zero nas últimas 30 noites. Contatos: 7% das contas, contra 4% supostos. Entre pessoas acima de 70 anos, 19%. A volta foi ensaiada há cinco meses, antes de o novo sistema ganhar uma função de investimento automático. A previsão de custo é de 11,2 milhões, com teto de 11. O contrato do sistema antigo renova por 24 meses se não houver aviso em 45 dias, e a multa por renovar e sair no meio é de 1,5 milhão.

**As vozes.** A diretora financeira quer avisar já o fornecedor antigo: "zero diferença em 30 noites". O responsável por atendimento quer parar seis semanas e refazer as telas. A arquiteta quer repetir o ensaio da volta, que leva três semanas. O diretor de produto lembra que o investimento automático já tem 22 mil clientes, todos no lado novo. O jurídico pergunta o que será dito a quem tem mais de 70 anos.

Escreva a recomendação em uma página: o que se sabe, o que não se sabe, a decisão, a data e a saída.
:::
::: solucao
**O que se sabe, e quanto vale.** Zero diferença prova o que a conferência olha. Ela olha o investimento automático? Se foi montada antes dele, 22 mil contas podem estar fora do alcance. A volta **não está provada**: a prova envelheceu quando o sistema ganhou uma função que o antigo não tem. Uma conta com investimento automático não tem para onde voltar. A taxa de contato quase dobrou, e a média esconde um grupo com 19%.

**A armadilha do prazo.** Avisar o fornecedor em 45 dias fecha a porta de volta depois do fim do contrato. Não avisar custa até 24 meses ou 1,5 milhão. A decisão parece binária e não é: peça preço para renovar por seis ou doze meses. Existe uma pergunta anterior: quanto falta, de verdade? De 100 mil para 2 milhões, com 7% de contato, é preciso refazer a conta das levas.

**Uma resposta defensável.** Não começar levas novas. Em três semanas, repetir o ensaio, com contas que têm investimento, e decidir o que "voltar" significa para elas: encerrar a aplicação, mantê-la no novo ou não permitir a volta e assumir isso por escrito. Em paralelo, refazer as duas telas que geram mais contato e abrir atendimento por pessoa para quem tem mais de 70 anos, com aviso por carta e telefone. No dia 30, decidir o contrato com os resultados na mão e uma cotação de renovação curta. Pedir teto de 12,5 milhões agora, com a faixa.

**Outra resposta defensável.** Avisar o fornecedor antigo já, negociando extensão mensal cara, por considerar que a renovação de 24 meses tiraria toda a pressão para terminar. Quem defende isso precisa dizer que está comprando pressa, e mostrar o plano para o caso de a volta falhar no ensaio.

**Respostas que não passam.** "Trinta noites sem diferença, pode seguir." Usar a média de 7% sem falar dos 19%. Tratar as pessoas de mais de 70 anos como o problema, em vez de tratar as telas e o canal. Ignorar o investimento automático. Pedir 200 mil a mais e fingir que o resto está sob controle.

**Critérios de correção (10 pontos).** Viu que a prova da volta venceu (2). Perguntou o que a conferência não cobre (1). Separou a média do grupo e propôs ação para ele (2). Tratou o contrato como decisão com alternativas e fez a conta (2). Definiu o estado de repouso durante as três semanas (1). Disse o que não sabe e quando saberá (1). Deu a saída, com nome e teto (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em migrações feitas por ondas, os planos dizem que prova cada onda entrega, e isso muda o que acontece quando uma onda falha?

**Método.** Estudo de casos múltiplos, com 6 a 10 migrações terminadas ou interrompidas em organizações de um mesmo setor. Para cada uma, recolha o plano aprovado, as atas de avanço e o cronograma real. Duas pessoas classificam cada onda nas seis partes desta aula, sem conversar. Entreviste quem propôs, quem assinou e quem atendia o público.

**Dado.** Documentos e entrevistas. Em órgãos públicos, parte pode ser pedida pela Lei de Acesso à Informação.

**Ameaças à validade.** Quem conta a história já sabe o final. Planos bem escritos podem vir de organizações melhores em tudo. Migrações abandonadas deixam menos papel. Compare a memória com a ata, e procure ativamente os casos interrompidos.

**O que já seria uma contribuição.** Uma descrição de onde os projetos pararam quando foram interrompidos, e se dava para ficar ali.

# lembrar
## O que está firme e o que é aposta
**Firme**, porque é demonstrado: sem exigências, a ordem de menor gasto esperado é a da razão entre custo e chance de parar; com exigências, ela pode não ser possível; e a chance de cinco prazos se cumprirem é muito menor que a de cada um.

**Firme**, porque está na norma lida em 29 de dezembro de 2026: riscos de mudanças significativas são identificados antes; a contratação relevante de nuvem é comunicada em até dez dias; registros de operações ficam guardados por pelo menos dez anos.

**Razoável**, porque casos públicos apontam para o mesmo lado: testes pequenos erram a escala; adiar um grupo tem custo que a planilha esquece; programas longos são interrompidos por motivos de fora.

**Aposta**, porque não encontramos medida: que planejar por provas dê melhor resultado do que planejar por entregas. O argumento é lógico e a experiência de quem trabalha nisso o apoia. Não é evidência.

## O que ainda se discute
::: debate Entregar valor cedo ou descobrir o risco cedo?
**Valor cedo.** Um projeto sem nada no ar é o primeiro a ser cortado. A onda 2 comprou tempo e confiança.

**Risco cedo.** Cada mês gasto antes da prova mais difícil pode ser jogado fora. A conta da ordem mostra 230 mil de diferença, e em projetos maiores ela é maior.

**Como decidir.** Pergunte o que ameaça mais o seu projeto: ficar sem dinheiro por falta de resultado ou descobrir tarde que não funciona? No Alameda, a direção era nova e o orçamento, anual. Com orçamento garantido e tecnologia desconhecida, inverta.
:::

::: debate A regra das três falhas é boa ou é superstição?
**É boa.** Foi escrita antes, qualquer pessoa entende e tira a decisão de quem está exausto.

**É superstição.** Três não sai de conta nenhuma. Duas falhas com causa demonstrada são menos graves do que uma falha sem explicação.

**Uma versão melhor.** Conte só as falhas **sem causa demonstrada**, e deixe o teto de dinheiro cuidar do resto. No Alameda, a contagem seria um, e não dois. Ainda assim, a diretoria seria chamada, porque o teto estourou.
:::

## Problemas em aberto, e como investigar
::: aberto Como somar provas que envelhecem?
**Pergunta.** Uma prova de volta feita há cinco meses vale quanto hoje? **Método.** Registrar, em várias migrações, as mudanças feitas no sistema entre dois ensaios e o resultado do segundo. **Ameaça.** Quem ensaia com frequência também muda com mais cuidado. **O que mudaria a conclusão:** se a chance de falhar no segundo ensaio não depender das mudanças, a prova vence pelo tempo, e bastaria um calendário.
:::

::: aberto Qual é a boa ordem quando as chances são palpites?
**Pergunta.** A ordem ótima muda muito quando as chances de parar são estimadas por pessoas otimistas? **Método.** Simular com chances sorteadas em torno do palpite e contar em quantos casos a ordem escolhida continua entre as duas melhores. **Dado.** Os palpites, antes, e o que aconteceu, depois. **Ameaça.** Poucas organizações escrevem o palpite.
:::

::: aberto Quem fica por último, em bancos de verdade?
**Pergunta.** A ordem das ondas repete desigualdades de renda, idade e região? **Método.** Comparar a data de passagem com o perfil do cliente, em dados agregados. **Ameaça.** É informação sensível e pouco publicada; um estudo precisaria de acordo com a instituição e de cuidado com a privacidade.
:::

## O que faria esta aula mudar de conselho
Um conjunto de migrações de contas em que a troca única, com ensaio completo, tivesse causado menos dano que as ondas, para bancos do mesmo tamanho. Também mudaria se o custo da convivência se mostrasse, na prática, muito maior que o do plano: a apólice deixaria de valer o prêmio.

## Se você guardar quatro frases
1. **Uma onda compra uma prova e termina em um lugar onde dá para morar.**
2. **Mostre o preço da ordem que você escolheu.** A defesa fica mais forte.
3. **Some os atrasos antes de pedir o teto, e diga a faixa em números.**
4. **Para parar, uma pessoa. Para recomeçar, duas.**
