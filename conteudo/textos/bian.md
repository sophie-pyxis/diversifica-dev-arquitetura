# ideia
## Um mapa de referência responde "como se chama isto", e não "o que devemos ter"
A primeira passada mostrou Helena lendo quatro nomes em voz alta. O gesto parece pequeno. Ele supõe uma coisa grande: que alguém, fora daquele banco, já dividiu o trabalho bancário em partes, deu nome a cada uma e publicou a lista. Esta parte pergunta que tipo de objeto é essa lista, porque as brigas mais longas sobre o BIAN nascem de esperar dela um trabalho que ela não faz.

::: definicao Mapa de referência, nesta aula
Uma lista de responsabilidades de um setor, com **nome**, **definição** e **versão**, feita por gente de fora da sua organização para servir a muitas. Ele responde a "como se chama isto?" e a "existe algo assim que eu não procurei?". Não responde a "nós fazemos isto bem?", a "vale a pena?" nem a "quem deveria fazer?".
:::

O guia de 2020 descreve o Service Landscape como um arranjo que ajuda a achar e escolher os domínios [@bianguia, p. 26-27]. A página atual diz quase o mesmo: uma estrutura para facilitar o acesso [@bianmapa]. É a fala de quem faz um índice.

O mesmo guia, algumas páginas antes, promete mais. Vale separar as promessas, porque cada uma pode ser conferida de um jeito.

| O que o guia afirma | Onde | Que tipo de frase é | Onde esta aula a examina |
|---|---|---|---|
| As partes não se sobrepõem e, juntas, cobrem o trabalho do banco | p. 12, 19 e 22 | Regra de construção, declarada por quem construiu | "Linha a linha" |
| O papel de cada parte é estável no tempo | p. 13 | Previsão, que dá para medir nas versões | "Linha a linha" |
| A definição serve igual para qualquer banco | p. 13 e 15 | Ambição, que depende de quem lê | "Quebre de propósito" |
| A lista nasceu de testar candidatas em situações reais | p. 15 | Relato de método, sem dados publicados no guia | "Quebre de propósito" |

A quarta linha merece uma pausa. O guia chama a técnica de empírica: propõe-se uma parte, testa-se em cenários e ajusta-se a definição [@bianguia, p. 15]. É um modo honesto de trabalhar. Também quer dizer que o mapa guarda a experiência de quem estava na sala. Um trabalho que ninguém ali fazia não foi testado.

A forma de cada domínio por dentro, com o registro e o padrão de comportamento, é assunto de [aula:sd] e de [aula:registrocontrole]. Aqui o domínio é um ponto no mapa, com nome e definição.

## A ideia tem décadas, e a prova chegou devagar
O BIAN pertence a uma família antiga na pesquisa de sistemas de informação: a dos **modelos de referência**. Peter Fettke e Peter Loos usam uma definição enxuta: é um modelo que ajuda a criar os modelos próprios de uma classe de empresas [@fettke2004, p. 1]. A palavra que importa é "ajuda". O modelo da casa continua sendo da casa.

Em 2004, os dois reuniram mais de 80 trabalhos sobre como avaliar modelos assim e os organizaram em 15 perspectivas [@fettke2004, p. 4, 6]. O retrato é instrutivo pelo que falta. Os autores não conheciam nenhuma avaliação econômica de um modelo de referência, nenhum experimento de laboratório e nenhum estudo de campo sobre eles [@fettke2004, p. 16-18]. Citam uma pesquisa alemã em que 10 de 42 empresas usavam modelos de dados de referência [@fettke2004, p. 16].

O texto tem mais de vinte anos, e a busca desta aula não refez a revisão inteira. Serve para calibrar a conversa: a ideia é velha e útil, e a pergunta "quanto ela rende?" já nasceu sem resposta. Quem afirma um percentual de economia deve mostrar de onde veio.

## Três andares com o mesmo nome de arquitetura
Elena Rogante, Robert van Wessel e Henk de Vries entrevistaram 19 especialistas sobre arquiteturas de referência e separaram três andares que as reuniões costumam misturar [@rogante2022, p. 12, 17].

| Andar | O que traz | Exemplo |
|---|---|---|
| Estrutura geral | Como descrever qualquer arquitetura | TOGAF |
| Arquitetura de referência | Uma solução modelo para um nicho | BIAN, para bancos |
| Arquitetura da casa | O que esta organização tem e quer ter | O mapa do Banco Alameda |

No andar de baixo mora a responsabilidade. O primeiro ensina a escrever, o segundo empresta palavras, e só o terceiro faz afirmações sobre um banco que existe. "Seguimos o BIAN" é uma frase do segundo andar. Ela não informa nada sobre o terceiro até alguém preencher a folha.

```svg alt="Três faixas empilhadas: estrutura geral, com TOGAF; referência do setor, com BIAN; e a casa, com o mapa do Alameda. Só a de baixo tem dono e data" legenda="Leia de cima para baixo: cada faixa diz mais sobre menos gente. A de baixo é a única que pode estar errada sobre o seu banco."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><rect x="12" y="14" width="376" height="78" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="38" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Estrutura geral</text><text x="200" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">TOGAF: como descrever</text><text x="200" y="81" font-size="15" text-anchor="middle" fill="#a9b7c6">para qualquer organização</text><path d="M200 92V97" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 106l-6 -9h12z" fill="#a9b7c6"/><rect x="34" y="106" width="332" height="78" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="130" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Referência do setor</text><text x="200" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">BIAN: como se chama</text><text x="200" y="173" font-size="15" text-anchor="middle" fill="#a9b7c6">para qualquer banco</text><path d="M200 184V189" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 198l-6 -9h12z" fill="#a9b7c6"/><rect x="56" y="198" width="288" height="78" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="222" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">A casa</text><text x="200" y="244" font-size="15" text-anchor="middle" fill="#e6edf3">quem cuida, com data</text><text x="200" y="265" font-size="15" text-anchor="middle" fill="#a9b7c6">só para o Alameda</text><text x="200" y="312" font-size="15" text-anchor="middle" fill="#e6edf3">Só a de baixo fala do seu banco.</text></svg>
```

## Quatro contagens honestas para a pergunta "quantos domínios?"
Alguém sempre pergunta o tamanho. Para a versão 14.0, há pelo menos quatro respostas certas, e todas saem de fontes oficiais.

| O que se conta | Quantos | De onde |
|---|---|---|
| Domínios no mapa | 322 | Quadro das notas da versão [@bian14, p. 6] |
| Arquivos de API no repositório | 258 | Contagem da aula, em 30/12/2026 [@bianrepo] |
| Arquivos com ao menos uma operação | 242 | Notas da versão, e a contagem confere [@bian14, p. 6, 23] |
| Nomes novos anunciados nesta versão | 18, dos quais 12 com arquivo | Notas, conferidas no repositório [@bian14, p. 10; @bianrepo] |

As quatro convivem porque um domínio passa por estágios. Primeiro ganha nome e papel. Depois ganha as partes do registro. Depois, operações. Só então alguém consegue pedir alguma coisa a ele. Quem diz "o BIAN tem 322 serviços prontos" juntou a primeira linha com a terceira.

Os números do passado também se mexem. A página do BIAN fala em 322 domínios na versão 11.0 [@bianmapa]; o quadro das notas da 12.0 e o da 14.0 trazem 326 para ela [@bian12, p. 6; @bian14, p. 6]. As notas da 12.0 davam 326 domínios à própria 12.0, e as da 13.0 passaram a dar 327 [@bian12, p. 6; @bian13, p. 6]. Não é escândalo. É o que acontece com qualquer catálogo vivo contado em dias diferentes, e é o motivo de anotar **a versão, a fonte e a data** ao lado do número.

::: limite A conta que não fecha
A 13.0 tinha 327 domínios. As notas da 14.0 listam 18 novos, 7 marcados como obsoletos e 1 trocado por outro [@bian14, p. 10-11]. A soma não chega a 322. Pode haver saídas que o documento não lista, ou regras de contagem diferentes. Nós não sabemos, e as notas não explicam. Se o seu relatório depende do total, cite o quadro e não tente deduzi-lo da lista.
:::

## O que fica com as vizinhas
Como as prateleiras do mapa são arrumadas, e por que elas não dizem quem manda, está em [aula:areabian]. Ligar uma ação a uma operação é de [aula:bianapi]. Seguir um caso entre domínios é de [aula:biancenario]. Sobrepor BIAN, contextos e desenhos de sistema é de [aula:lentes]. O que o BIAN deixa em aberto fica em [aula:bianlimite], e o que pedir a um fornecedor, em [aula:contratobian]. Capacidade de negócio, que é parente e não gêmea do domínio, está em [aula:capacidade].

# imagine
## O dente existe antes do número; o domínio, não
**Onde acerta.** O número do dente resolve a conversa entre duas pessoas que nunca se viram. Ninguém discute se o 21 é bonito. Discute-se o que fazer com ele. O nome de um domínio serve para isto: tirar da mesa a discussão sobre a palavra e deixar a discussão sobre o trabalho.

**Onde engana.** O dente está na boca. Se o sistema de numeração sumisse, ele continuaria lá, com o mesmo tamanho e a mesma raiz. Um domínio é um corte combinado. "Avaliar fraude" e "examinar a suspeita de fraude" são duas partes porque um grupo decidiu separá-las. Outro grupo, com outra experiência, poderia ter juntado.

**O que esconde.** A ficha com o número foi escrita por alguém, em um dia, com a boca aberta de uma pessoa que talvez estivesse com medo. A folha de Helena também. Quem leu "é comigo" ali não vê a hesitação de quem falou. Essa parte volta em "Quebre de propósito".

# preveja
## "Ninguém respondeu, então ninguém faz"
Na primeira passada, o silêncio sobre a avaliação de fraude virou lacuna, e a lacuna tinha gente dentro. Foi azar? Dá para estimar com que frequência isso acontece.

Suponha que, antes de perguntar, você ache que 20% dos nomes lidos não têm ninguém no banco. Suponha também que, quando há alguém, essa pessoa fique calada em 30% das vezes: faltou à reunião, não reconheceu o nome em inglês ou preferiu não falar. Os dois números são inventados. A chance de a lacuna ser verdadeira, dado o silêncio, é:

$$ \Pr(\text{lacuna} \mid \text{silêncio}) = \frac{0{,}20}{0{,}20 + 0{,}80 \times 0{,}30} \approx 45\% $$

Menos da metade. Quem escreve "lacuna" depois de uma pergunta só está jogando uma moeda um pouco pior que a comum.

Repita a pergunta por outro caminho, com outra pessoa e com a definição lida em português. Se a chance de silêncio for de novo 30%, e se as duas vezes forem independentes, a conta sobe:

$$ \frac{0{,}20}{0{,}20 + 0{,}80 \times 0{,}30^2} \approx 74\% $$

| Quem existe se cala em | Depois de 1 silêncio | Depois de 2 |
|---|---|---|
| 10% das vezes | 71% | 96% |
| 30% das vezes | 45% | 74% |
| 50% das vezes | 33% | 50% |

A última linha é a mais séria. Se metade das pessoas que fazem o trabalho não se manifesta, dois silêncios ainda valem uma moeda. O melhor investimento, ali, não é perguntar uma terceira vez. É descobrir por que as pessoas se calam. "Independentes" também é uma suposição forte: o mesmo medo cala nas duas reuniões.

## "Perguntar o que cada um faz dá no mesmo"
Helena leu os nomes e perguntou de quem eram. O caminho contrário parece igual: pedir a cada equipe a lista do que faz e depois procurar no catálogo.

A psicologia da memória dá um motivo para duvidar. Em 1966, Endel Tulving e Zena Pearlstone mostraram a estudantes listas de palavras agrupadas em categorias. Quem recebeu o nome da categoria na hora de lembrar recuperou mais palavras do que quem lembrou livremente. Os autores separaram o que está **guardado** do que está **acessível** naquele momento [@tulving1966]. Lemos só trechos do resumo.

A ponte para o banco é da aula. "O que a sua equipe faz?" pede lembrança livre, e a resposta traz o que ocupou a semana passada. "Quem avalia transações em busca de fraude?" oferece a pista.

O preço da pista é conhecido de quem faz pesquisa: a lista também delimita. Nada no catálogo pergunta pelo cadastro de chaves Pix, e por isso ninguém falará dele. Faça as duas leituras. A do catálogo acha o que você esqueceu. A das equipes acha o que o catálogo não conhece.

## "Se está no catálogo oficial, está certo"
Modelos de referência são revisados por muita gente, e isso passa segurança. Jan Mendling e colegas examinaram com um programa os 604 modelos de processo do modelo de referência da SAP. Ao menos 34, ou 5,6%, tinham erro formal, do tipo que impede o processo de seguir até o fim por algum caminho [@mendling2008sap, p. 14, 27]. O método só pega um tipo de defeito, e por isso os autores tratam o número como um piso [@mendling2008sap, p. 2-3].

O BIAN é outra coisa: descreve responsabilidades, e não sequências, e aquele programa não se aplica a ele. O que o caso ensina é a postura. "Publicado por muitos" reduz o erro e não o elimina. As notas da 14.0 têm um nome de domínio com erro de digitação na lista de novidades [@bian14, p. 10]. Copie os nomes do repositório, e não do texto corrido.

## "O nome que eu anotei vai durar"
A quarta previsão divide as pessoas. Quem conhece tecnologia aposta que tudo muda. Quem leu o guia aposta na estabilidade. Antes de ler a resposta em "Linha a linha", escreva a sua: de cada 100 nomes com arquivo na versão 10.0, quantos ainda têm arquivo na 14.0?

# rodar
## Três caminhos para achar um nome, e uma parcela atrasada para testá-los
Ler o catálogo inteiro toma um dia e não fixa nada. Quem navega bem tem uma pergunta na mão. A de Rui, colega de Helena, era: "quem cuida da cliente que atrasou dez dias a parcela do empréstimo?".

**Pelo assunto.** Ele procurou palavras de cobrança entre os nomes de arquivo da 14.0 e achou quatro candidatos. Leu a frase de abertura de cada um [@bianrepo]. O resumo é nosso.

| Domínio | O que a frase diz cuidar | Serve para os dez dias? |
|---|---|---|
| DelinquentAccountHandling | Contas em atraso, em geral de cartão, até serem canceladas e irem para a cobrança | Quase: fala de cartão |
| AccountRecovery | Empréstimo em dificuldade, depois de esgotada a recuperação comum | Não: é cedo demais |
| CardCollections | Valores de cartões já cancelados | Não |
| Collections | Venda de bens para cobrir perdas | Não |

**Pela vizinhança.** Se o nome não aparece, procure quem estaria ao lado. O empréstimo mora em ConsumerLoan, cuja frase fala de criar o crédito e cumprir as tarefas programadas dele. Um atraso de dez dias é uma tarefa programada que falhou? Alguém no banco precisa decidir.

**Pelo caso.** Rui escreveu a história em seis linhas, do dia do vencimento à renegociação, e marcou em que ponto o trabalho muda de mão. Do dia 1 ao 15, a equipe do empréstimo manda lembretes. Do 16 em diante, a central de cobrança liga. Eram dois trabalhos, com um corte no dia 15 que ninguém tinha escrito.

A linha final: "ConsumerLoan até o dia 15; DelinquentAccountHandling a partir do 16, **por extensão da casa**, porque a frase do BIAN fala em cartão. Conferido na 14.0, no repositório."

O mapa não tinha a resposta pronta, e foi muito útil. Ele obrigou Rui a dizer **quando** o trabalho muda de dono. Os três caminhos têm custos diferentes: o assunto leva minutos e falha quando a palavra é outra; a vizinhança pede que você já conheça um pedaço; o caso é o mais lento e o único que acha o corte. As prateleiras do mapa, que são um quarto caminho, ficam para [aula:areabian].

## A linha da folha tem mais de dois estados
A folha da primeira passada tinha três anotações: um dono, dois donos, ninguém. Em uma semana de trabalho, Helena descobriu que precisava de mais palavras. Estas são as que ficaram. O banco é fictício; os nomes dos domínios foram conferidos nos arquivos da versão 14.0 em 30 de dezembro de 2026 [@bianrepo].

| Domínio | Quem disse que cuida | O que foi mostrado | Estado |
|---|---|---|---|
| CurrentAccount | Nelson, core | Tela de abertura e encerramento | Confirmado |
| PaymentOrderInitiation | Nelson, core | Só o pagamento feito na agência | **Parcial**: falta o do aplicativo |
| PartyAuthentication | Davi e Socorro | Dois modos de entrar, para públicos diferentes | Dois donos, com motivo |
| FraudEvaluation | Yara, risco | Planilha do dia seguinte | Feito à mão |
| FraudDiagnosis | Yara, risco | Uma pessoa, três tardes por semana | Feito à mão |
| CustomerCase | Atendimento | Caixa de mensagens lida por duas equipes | **Disputado** |
| Correspondence | Um fornecedor | Contrato vence em março | Fora de casa |
| RegulatoryReporting | Ninguém respondeu | Duas perguntas, dois caminhos | Silêncio, a investigar |

Seis estados ou mais, e não dois. "Confirmado" exige que alguém **mostre** o trabalho. "Parcial" impede o erro mais caro, que é dar por coberto o que está pela metade. "Feito à mão" protege quem trabalha sem sistema. "Fora de casa" lembra que o dono do risco continua sendo o banco. "Silêncio" é diferente de "lacuna": diz quantas vezes se perguntou.

A última linha virou uma conta. Com dois silêncios por caminhos diferentes, a chance de o trabalho não existir era de 74%, pelos números de "Preveja". Helena não escreveu "não temos". Escreveu: "perguntado em 3 e em 10 de março, a duas áreas; próxima tentativa com a contabilidade". Era lá. Uma pessoa montava o relatório obrigatório havia seis anos.

```svg alt="Seis caixas com os estados da linha: confirmado, parcial, dois donos, feito à mão, fora de casa e silêncio, cada uma com uma pergunta ao lado" legenda="Leia cada linha como um par: o estado, à esquerda, e a próxima pergunta, à direita. Nenhum estado encerra a conversa sozinho."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="78" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">estado</text><text x="278" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">a próxima pergunta</text><rect x="12" y="36" width="132" height="36" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="78" y="59" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">confirmado</text><path d="M146 54H161" stroke="#34d399" stroke-width="2.5"/><path d="M170 54l-12 -7v14z" fill="#34d399"/><text x="180" y="59" font-size="15" text-anchor="start" fill="#e6edf3">conferir de novo quando?</text><rect x="12" y="82" width="132" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="78" y="105" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">parcial</text><path d="M146 100H161" stroke="#facc15" stroke-width="2.5"/><path d="M170 100l-12 -7v14z" fill="#facc15"/><text x="180" y="105" font-size="15" text-anchor="start" fill="#e6edf3">o que falta, e de quem é?</text><rect x="12" y="128" width="132" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="78" y="151" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">dois donos</text><path d="M146 146H161" stroke="#6aaeff" stroke-width="2.5"/><path d="M170 146l-12 -7v14z" fill="#6aaeff"/><text x="180" y="151" font-size="15" text-anchor="start" fill="#e6edf3">um caso que só você tem?</text><rect x="12" y="174" width="132" height="36" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="78" y="197" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">feito à mão</text><path d="M146 192H161" stroke="#c084fc" stroke-width="2.5"/><path d="M170 192l-12 -7v14z" fill="#c084fc"/><text x="180" y="197" font-size="15" text-anchor="start" fill="#e6edf3">o que para nas férias?</text><rect x="12" y="220" width="132" height="36" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="78" y="243" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">fora de casa</text><path d="M146 238H161" stroke="#a9b7c6" stroke-width="2.5"/><path d="M170 238l-12 -7v14z" fill="#a9b7c6"/><text x="180" y="243" font-size="15" text-anchor="start" fill="#e6edf3">quem responde, aqui?</text><rect x="12" y="266" width="132" height="36" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="78" y="289" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">silêncio</text><path d="M146 284H161" stroke="#fb8b8b" stroke-width="2.5"/><path d="M170 284l-12 -7v14z" fill="#fb8b8b"/><text x="180" y="289" font-size="15" text-anchor="start" fill="#e6edf3">a quem mais perguntar?</text></svg>
```

## Mapear domínios ou completar jornadas?
O desafio da primeira passada mandava contar em quantas jornadas cada domínio aparece e começar pelos mais citados. A regra é boa para quem vai estudar três domínios. Para quem vai gastar a verba toda, ela tem um defeito que só aparece na conta.

Uma jornada só apoia uma decisão quando **todos** os domínios dela estão mapeados. Quatro de cinco não permitem dizer quanto custa consertá-la. O valor vem em blocos, e o custo vem por domínio, com uma vantagem: um domínio pago uma vez serve a todas as jornadas que passam por ele.

Suponha cinco jornadas, 14 domínios no total e verba para oito. O valor de cada jornada é uma nota inventada, dada pela diretoria. O programa compara a regra dos mais citados com a melhor escolha possível.

```python rodar
from itertools import combinations

TABELA = """
abrir conta: 30: autenticar, cadastro, contrato, conta, carta
pagar: 50: autenticar, conta, fraude, ordem, trilho
contestar: 35: autenticar, caso, fraude, diagnóstico, carta
emprestar: 40: autenticar, cadastro, conta, nota, empréstimo
pedir cartão: 20: autenticar, nota, cartão, aparelho, carta
"""
LIMITE = 8

jornadas = {}
for linha in TABELA.strip().splitlines():
    nome, valor, lista = linha.split(": ")
    jornadas[nome] = (int(valor), set(lista.split(", ")))


def uniao(nomes):
    return set().union(*(jornadas[n][1] for n in nomes))


def soma(nomes):
    return sum(jornadas[n][0] for n in nomes)


todos = sorted(uniao(jornadas))


def vezes(dominio):
    return sum(dominio in s for _, s in jornadas.values())


ordem = sorted(todos, key=lambda d: (-vezes(d), d))
citados = set(ordem[:LIMITE])
feitas = [n for n in jornadas if jornadas[n][1] <= citados]
print("os mais citados:", ", ".join(ordem[:LIMITE]))
print("jornadas inteiras:", feitas, "valor", soma(feitas))

cabem = [g for k in range(1, 6) for g in combinations(jornadas, k) if len(uniao(g)) <= LIMITE]
melhor = max(cabem, key=soma)
print("melhor conjunto:", melhor, "valor", soma(melhor))
print("domínios usados:", len(uniao(melhor)), "de", len(todos))
```

Os seis primeiros da lista aparecem em duas ou mais jornadas. Os dois últimos entraram por desempate em ordem alfabética, porque oito domínios estavam empatados com uma aparição. A regra completou só a jornada de menor valor: 20, contra 90 da melhor escolha.

O desempate não salva a regra. Com os seis primeiros fixos, há 28 maneiras de escolher os outros dois. Conferimos todas: em 12 delas nenhuma jornada se completa, e a mais feliz chega a 70.

O motivo cabe em uma frase. **Os domínios mais citados são os corredores da casa, e ninguém mora no corredor.** Autenticação aparece em tudo e não termina nada sozinha.

::: limite O que esse problema tem de difícil
Escolher conjuntos que dividem peças, com um limite de peso, é conhecido como problema da mochila com união de conjuntos. Olivier Goldschmidt, David Nehme e Gang Yu mostraram que ele é NP-difícil mesmo em casos muito restritos [@goldschmidt1994]. Richard Taylor, em 2016, propôs um método aproximado e disse não conhecer resultado anterior de aproximação para ele [@taylor2016, p. 1].

Isso assusta menos do que parece. Com cinco jornadas há 31 combinações, e o programa testa todas. Com 15, são 32.767, e ele ainda dá conta. Nenhum banco leva 40 jornadas a uma reunião de verba. O problema difícil, aqui, é outro: combinar as notas de valor.
:::

A regra dos mais citados continua útil em uma situação: quando a pergunta é sobre **o que uma mudança pode quebrar**. Um domínio que aparece em cinco jornadas, se parar, para as cinco. São duas listas, para duas perguntas.

## Quanto custa manter as linhas vivas
A primeira passada orçou 60 horas para criar 30 linhas. O mapa volta a cobrar quando o BIAN publica uma versão, e de novo cada vez que o banco muda por dentro.

Da 13.0 para a 14.0, 11 dos 250 nomes com arquivo saíram do repositório [@bianrepo]. Se os 30 domínios do Alameda fossem um sorteio desses 250, o número esperado de linhas a refazer seria $30 \times 11/250 \approx 1{,}3$. A chance de ter ao menos uma é de 76%.

O sorteio é uma suposição ruim, e vale saber em que direção. Dos 11 nomes que saíram, 8 são de pagamentos. Um mapa que cobre a jornada de pagar está bem em cima da área que mais mudou.

| Trabalho por ano | Conta | Horas |
|---|---|---|
| Conferir os 30 nomes na versão nova | 30 × 5 minutos | 2,5 |
| Refazer 3 linhas mudadas | 3 × 2 horas | 6 |
| Reconfirmar os donos, duas vezes | 60 × 10 minutos | 10 |
| Total | | 18,5 |

Os tempos são inventados; troque pelos seus. Repare que o BIAN responde por menos da metade. O que mais envelhece no mapa é a coluna das pessoas. A 18,5 horas por ano, em pouco mais de três anos a manutenção alcança as 60 horas da criação. Para o catálogo inteiro, a conta equivalente passa de 190 horas por ano. Antes de aprovar um mapa completo, pergunte quem as tem.

::: exemplo Uma linha que se defende sozinha
*PaymentOrderInitiation, versão 14.0. Cuida: Nelson, core, confirmado em 12 de março, com tela. Parcial: o pagamento feito no aplicativo não passa por aqui. Na 13.0 chamava-se PaymentInitiation. Decisão que esta linha apoia: trocar ou não o motor de pagamentos, reunião de abril. Conferir de novo: ao sair a próxima versão, ou se o core mudar de fornecedor.*

Cinco informações curtas. A que mais muda a vida do mapa é a quarta: **que decisão isto apoia**. Uma linha sem essa frase é candidata a sair.
:::

## Três fornecedores na mesma folha
O Alameda recusou criar um vocabulário próprio porque vai comparar três fornecedores neste ano. É o uso em que o mapa mais ajuda, e o que mais depressa se estraga. A equipe pediu a cada empresa que marcasse os 30 domínios das duas jornadas. Os dados são inventados.

| | Fornecedor A | Fornecedor B | Fornecedor C |
|---|---|---|---|
| Marcou "atende" | 28 | 21 | 24 |
| Mostrou funcionando, a pedido | 15 | 19 | 14 |
| Mostrou o ciclo inteiro | 9 | 17 | 11 |

Pela primeira linha, A ganha com folga. Pela terceira, fica em último. As três empresas responderam à pergunta que ouviram: "atende?" é uma pergunta de catálogo, e "mostre do começo ao fim" é uma pergunta de trabalho. O nome comum fez o seu papel, que foi permitir pôr as três colunas lado a lado. O julgamento veio da demonstração.

A folha também ajuda quem perde. B pôde ver em que quatro domínios ficou devendo o ciclo inteiro ou a demonstração, com o nome que o setor usa, e não com o apelido da casa. Como escrever essa exigência em contrato é de [aula:contratobian].

## Um vocabulário vale o que os outros sabem dele
Uma palavra que só você conhece não economiza conversa. O valor do mapa cresce com o número de parceiros que também o usam, e a economia chama isso de efeito de rede. Rogante e colegas lembram que ele empurra na direção de um padrão dominante; nas entrevistas deles, porém, ficou só em 12º lugar entre os fatores citados [@rogante2022, p. 3, 21].

Dá para fazer a conta da casa. Criar e manter o mapa custa 78,5 horas no primeiro ano. Suponha que cada conversa com um parceiro que conhece os nomes poupe 3 horas de explicação. O número de conversas $n$, com uma fração $p$ de parceiros que conhecem o BIAN, precisa cumprir:

$$ 3 \times n \times p \ge 78{,}5 \quad \Rightarrow \quad n \times p \ge 26{,}2 $$

Com metade dos parceiros familiarizados, são 53 conversas no ano. Com um em cada dez, 262. Do segundo ano em diante, só a manutenção conta, e o empate cai para pouco mais de 6 conversas úteis. As 3 horas são inventadas, e é o número a medir primeiro.

A conta mostra por que o mesmo mapa rende em um banco que compra de muita gente e pesa em uma cooperativa com quatro fornecedores. Também mostra uma saída: faça valer pela **decisão** que o mapa apoia dentro da casa, que não depende de ninguém conhecer o BIAN lá fora.

# linhas
## A linha "dois donos": sim e não escondem duas perguntas
A folha marca quem cuida de cada domínio. É tentador ler nela as duas coisas que a diretoria mais quer saber: onde há trabalho repetido e onde há buraco. A folha de sim e não não contém nenhuma das duas respostas, e isso se prova.

Chame de $T_d$ o conjunto de tarefas de um domínio $d$ e de $C_s$ as tarefas que o sistema $s$ faz. A folha marca "sim" para o par $(s, d)$ quando $s$ faz **ao menos uma** tarefa de $d$, isto é, quando $C_s \cap T_d \neq \emptyset$.

::: teorema A folha de sim e não não distingue repetição de divisão, nem cobertura de buraco
Existem três bancos com a mesma folha tais que: no primeiro, os dois sistemas repetem todo o trabalho do domínio; no segundo, não repetem nada e juntos fazem tudo; no terceiro, uma tarefa do domínio não é feita por ninguém.
:::

::: demonstracao
Tome um domínio com duas tarefas, $T_d = \{a, b\}$, e dois sistemas. No primeiro banco, $C_1 = C_2 = \{a, b\}$: tudo repetido. No segundo, $C_1 = \{a\}$ e $C_2 = \{b\}$: nada repetido e nada faltando. No terceiro, $C_1 = C_2 = \{a\}$: a tarefa $b$ não é feita. Nos três, cada sistema faz ao menos uma tarefa de $d$, e a folha marca "sim" para os dois. As folhas são iguais.
:::

O caso do login é o segundo banco, e não o primeiro. Davi confirma quem entra com o celular na mão. Socorro confirma quem está no balcão com um documento. "Corta um" trataria como repetição o que era divisão.

A saída tem preço. Para separar os três casos, alguém precisa descer ao nível das tarefas, e só nos domínios em que há decisão. A pergunta que faz isso em cinco minutos é: **"me conte um caso que só você atende"**. Se os dois lados têm um, é divisão. Se nenhum tem, investigue a repetição. Se os dois descrevem o mesmo caso difícil e dizem que ninguém resolve, você achou o buraco.

```svg alt="Três bancos com dois sistemas cada. No primeiro, os dois fazem A e B. No segundo, um faz A e o outro B. No terceiro, os dois fazem só A, e B fica vazio" legenda="As três linhas geram a mesma folha. Só olhando as tarefas, A e B, dá para ver a diferença."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="178" y="24" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">sistema 1</text><text x="320" y="24" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">sistema 2</text><text x="12" y="72" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">repete</text><rect x="118" y="40" width="120" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="130" y="50" width="44" height="30" rx="6" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="152" y="71" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="182" y="50" width="44" height="30" rx="6" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="204" y="71" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">B</text><rect x="260" y="40" width="120" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="272" y="50" width="44" height="30" rx="6" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="294" y="71" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="324" y="50" width="44" height="30" rx="6" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="346" y="71" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">B</text><text x="12" y="138" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">divide</text><rect x="118" y="106" width="120" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="130" y="116" width="44" height="30" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="152" y="137" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="182" y="116" width="44" height="30" rx="6" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><rect x="260" y="106" width="120" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="272" y="116" width="44" height="30" rx="6" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><rect x="324" y="116" width="44" height="30" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="346" y="137" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">B</text><text x="12" y="204" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">falta B</text><rect x="118" y="172" width="120" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="130" y="182" width="44" height="30" rx="6" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="152" y="203" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="182" y="182" width="44" height="30" rx="6" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><rect x="260" y="172" width="120" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="272" y="182" width="44" height="30" rx="6" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="294" y="203" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="324" y="182" width="44" height="30" rx="6" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><text x="200" y="262" font-size="15" text-anchor="middle" fill="#e6edf3">Na folha, os três ficam iguais: sim e sim.</text></svg>
```

## A linha do nome: 94 de cada 100 ficaram
Voltemos à previsão. Entre os nomes com arquivo na versão 10.0, 229 de 243 ainda tinham arquivo na 14.0: 94% [@bianrepo]. Quem apostou na estabilidade ganhou, em média.

A média conta metade da história. Contamos versão por versão.

| De | Para | Nomes que saíram | Nomes que entraram | Ficaram |
|---|---|---|---|---|
| 10.0 | 11.0 | 2 | 3 | 241 de 243 |
| 11.0 | 12.0 | 3 | 5 | 241 de 244 |
| 12.0 | 13.0 | 2 | 6 | 244 de 246 |
| 13.0 | 14.0 | 11 | 19 | 239 de 250 |

Três passagens calmas e uma agitada. Quem tivesse medido entre a 10.0 e a 13.0 concluiria que os nomes quase não mudam, e levaria um susto em fevereiro de 2026. Séries curtas e calmas enganam quem planeja.

O que houve com os 11 que saíram na última? As notas permitem acompanhar um por um [@bian14, p. 10-11].

| Destino | Quantos | Exemplo | O que fazer com a sua linha |
|---|---|---|---|
| Mudou de nome | 4 | PaymentInitiation virou PaymentOrderInitiation | Trocar o nome e reler a definição |
| Trocado por outro domínio | 1 | ProductBrokerAgreement deu lugar a PartnerAgreement | Reler a definição antes de trocar |
| Obsoleto, com substituto anunciado | 5 | PaymentExecution, com substituição prevista por PaymentSettlement | Decidir se espera ou se migra |
| Obsoleto, sem substituto dito | 1 | DirectDebitsService | Perguntar quem faz isso hoje, na sua casa |

A diferença entre a primeira linha da tabela e as outras é a que mais importa. Uma mudança de nome se resolve com busca e troca. Uma substituição mexe no **corte**: o trabalho que estava sob um nome pode ter sido repartido. Trocar o nome sem reler é o caminho mais curto para uma planilha impecável e falsa.

## A linha da fonte: dois relógios oficiais
Há um detalhe que pega até gente cuidadosa. O mapa e o repositório são publicados pela mesma associação e não andam no mesmo passo.

As notas da versão 11.0, de dezembro de 2022, anunciam cinco domínios novos, entre eles um para assessoria jurídica e um para consórcio de empréstimo [@bian11, p. 9]. Procuramos os arquivos de API. Um deles, ProcessingOrder, aparece na pasta da 12.0. Os outros quatro só aparecem na da 13.0, de junho de 2025 [@bianrepo]. Do nome no mapa até o contrato no repositório, foram dois anos e meio.

A 14.0 repete o padrão. Seis dos 18 nomes novos não têm arquivo na pasta dessa versão, e cinco deles são de pagamentos, como PaymentSettlement e CustomerConsent [@bian14, p. 10; @bianrepo]. Ao mesmo tempo, os dois domínios que PaymentSettlement e PaymentConfirmation vão substituir já saíram da pasta, embora as notas falem em substituição "na próxima versão". Quem mapeia pagamentos pelos arquivos encontra, hoje, um vão entre os que saíram e os que ainda não chegaram.

```svg alt="Linha do tempo de dezembro de 2022 a junho de 2025. Em cima, cinco nomes surgem no mapa em 2022. Embaixo, um arquivo surge em novembro de 2023 e quatro em junho de 2025" legenda="A faixa de cima é o mapa; a de baixo, o repositório. No intervalo entre as marcas, o nome existia e o contrato não."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="12" y="26" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">No mapa</text><text x="12" y="134" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">No repositório</text><path d="M20 74H384" stroke="#6aaeff" stroke-width="2.5"/><path d="M20 182H384" stroke="#34d399" stroke-width="2.5"/><circle cx="50" cy="74" r="15" fill="#6aaeff"/><text x="50" y="79" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">5</text><text x="78" y="62" font-size="15" text-anchor="start" fill="#e6edf3">cinco nomes novos</text><circle cx="190" cy="182" r="15" fill="#34d399"/><text x="190" y="187" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">1</text><text x="190" y="160" font-size="15" text-anchor="middle" fill="#e6edf3">um arquivo</text><circle cx="350" cy="182" r="15" fill="#34d399"/><text x="350" y="187" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">4</text><text x="388" y="160" font-size="15" text-anchor="end" fill="#e6edf3">quatro arquivos</text><text x="50" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">dez 2022</text><text x="50" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">11.0</text><text x="190" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">nov 2023</text><text x="190" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">12.0</text><text x="350" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">jun 2025</text><text x="350" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">13.0</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M72 74H350V165"/></circle><text x="200" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">Do nome ao contrato: até dois anos e meio.</text></svg>
```

Existe ainda a ida e volta. ATMNetworkOperations e SystemsAdministration têm arquivo na 12.0, não têm na 13.0 e voltam na 14.0. CollateralAssetAdministration some na 12.0 e volta na 13.0 [@bianrepo]. As notas da 12.0 e da 13.0 dizem que nenhum domínio foi apagado nelas [@bian12, p. 9; @bian13, p. 9]. **Sumir da pasta não é sair do padrão.**

Daí a regra de anotação que o Alameda adotou: cada linha diz a versão **e** onde o nome foi conferido, no mapa ou no repositório. O portal do mapa na 14.0 pede nome, e-mail, empresa e país antes de abrir [@bianmapa]. Esta aula não se cadastrou. Tudo o que dizemos sobre a versão 14.0 vem das notas e dos arquivos públicos, e um domínio pode ter no portal uma descrição que não vimos.

## A linha da promessa: "não se sobrepõem e cobrem tudo" é uma frase que se testa
O guia usa uma expressão de consultoria para descrever a lista: as partes seriam mutuamente exclusivas e, juntas, completas [@bianguia, p. 19]. Quem usa o mapa pode tratar a frase como hipótese, e testá-la na própria casa em uma tarde.

**Completas.** Sorteie 60 atividades reais do banco: tarefas da agenda, chamados, relatórios. Para cada uma, procure um domínio. Suponha que 4 fiquem sem lugar. A estimativa é de 6,7%, e com 60 casos o intervalo de confiança de 95% vai de 2,6% a 15,9%, pelo método de Wilson. Se nenhuma ficar sem lugar, ainda não dá para dizer que o mapa cobre tudo: com zero em 60, a taxa real pode chegar a 4,9%.

**Exclusivas.** Dê as mesmas 60 atividades a duas pessoas, separadas. Quando uma põe "ligar para o cliente com parcela atrasada" em um domínio e a outra em outro, há duas explicações: a definição tem folga, ou a atividade são duas. Escreva qual das duas antes de culpar o mapa. O índice que desconta o acaso está em [aula:capacidade].

O teste dá um subproduto melhor que a nota. As atividades sem lugar são a lista do que é **seu**: regra brasileira, hábito da casa, trabalho que ninguém pediu. E as divididas são a lista de conversas a marcar.

::: limite O que o teste não prova
Sessenta atividades de um banco falam daquele banco. E a pessoa que sorteia escolhe de onde sortear: se a fonte for a lista de sistemas, o trabalho manual nem entra na urna.
:::

## A linha da definição: ler em voz alta, e parar nos verbos
Socorro e Davi concordaram com um nome em inglês em três segundos. O acordo verdadeiro vem da definição. Um roteiro curto, que cabe em dez minutos por domínio:

1. Leia a definição em português comum, sem dizer o nome em inglês. Quem ouve não deve concordar com uma palavra bonita.
2. Pare nos **verbos**. "Testa", "examina" e "trata" separam os três domínios de fraude da primeira passada.
3. Peça o último caso real. "Me conte a última vez que você fez isso."
4. Pergunte onde o trabalho **começa** e onde **termina**. O guia diz que cada domínio responde pelo ciclo inteiro do que faz [@bianguia, p. 12 e 20]. Se a pessoa cuida só do meio, a linha é "parcial".
5. Escreva a frase dela, e não a do guia, na coluna "o que foi mostrado".

A regra do ciclo inteiro é o melhor instrumento que o BIAN oferece a quem mapeia. Ela transforma "é comigo" em uma pergunta com resposta. Quem abre o caso e não o fecha não cuida do caso.

## A linha que não casa: cinco explicações para a mesma diferença
Mais cedo ou mais tarde, o mapa diz uma coisa e a casa faz outra. A tese de Timm oferece uma lista que vale colar na parede. Ele comparou o modelo de referência com o que um banco alemão fazia, em dois dias de oficina com quem cuidava da conformidade, e encontrou cinco motivos para as diferenças [@timm2021, p. 263]. Adaptamos cada um ao vocabulário desta aula.

| Motivo da diferença | O que fazer | Quem está "errado" |
|---|---|---|
| O assunto não surgiu na conversa | Perguntar de novo | Ninguém |
| Houve mal-entendido na sala | Reler a definição com um caso | Ninguém |
| Aquilo não se aplica a este banco | Marcar "não se aplica", com o motivo | O mapa é geral, e tudo bem |
| O banco faz algo que o modelo ainda não tem | Registrar como extensão | O modelo está atrasado |
| O banco poderia melhorar | Abrir a conversa de investimento | Talvez a casa |

Só o quinto motivo é o que o patrocinador espera ouvir. Quem pula os quatro primeiros transforma um problema de escuta em projeto. O autor observa que as melhores discussões vieram desse quinto grupo, quando os próprios participantes, sem ninguém pedir, começaram a perguntar se deveriam mudar [@timm2021, p. 263]. Foi um banco e duas pessoas do lado de lá. A lista serve como guia de perguntas, e não como estatística.

## A linha do silêncio: três explicações antes de "lacuna"
Na folha, "Ninguém mais falou" ocupou uma linha. Antes de virar conclusão, o silêncio passa por três perguntas, da mais barata para a mais cara.

- **A pessoa certa estava na sala?** Yara chegou atrasada. Confira a lista de presença antes do mapa.
- **O nome fez sentido?** Leia a definição e troque o exemplo.
- **Falar tinha algum risco?** Esta é a que ninguém anota. Ela é o começo da próxima parte.

# quebre
## "Se eu disser que é comigo também, o meu time some?"
Socorro fez essa pergunta no corredor, dez minutos antes da reunião. Helena respondeu: "imagina, é só um mapa". Foi a frase mais cara do trimestre. (O caso e os valores são inventados.)

Na reunião, Nelson olhou os dois logins e disse "achamos uma economia, corta um". Ele não estava sendo cruel. O core antigo é apontado como custo há cinco anos, e pela primeira vez o mapa mostrava desperdício em outro lugar. Davi concordou na hora: a equipe dele vive sem gente e ficaria com o orçamento. Na sexta, a folha entrou no material da diretoria com uma linha a mais: "duplicação de autenticação, potencial de R\$ 1,2 milhão". Ninguém perguntou a Helena de onde veio o número. Veio do custo inteiro da equipe de Socorro: nove pessoas.

Na segunda-feira, a leitura dos nomes continuou com outras áreas. Dos 12 domínios lidos, 7 ficaram sem resposta. Na semana anterior tinham sido 2 de 11.

Volte à conta de "Preveja". Quando quem existe se cala em 30% das vezes, um silêncio vale 45%. Se o medo leva esse número a 70%, o mesmo silêncio passa a valer:

$$ \frac{0{,}20}{0{,}20 + 0{,}80 \times 0{,}70} \approx 26\% $$

O mapa não ficou só mais triste. Ficou **errado**. Três em cada quatro "lacunas" daquela segunda-feira tinham alguém dentro, em casa, contando os meses. Os números são inventados; a direção do efeito é o que interessa.

### O que a pesquisa diz, com o tamanho que ela tem
Kimberley Breevaart e colegas acompanharam por cinco semanas 97 profissionais que trabalhavam em várias organizações no Chile e faziam um MBA. Nas semanas em que a pessoa se sentia mais insegura quanto ao emprego, relatava necessidades menos atendidas no trabalho, como autonomia e competência. Isso, por sua vez, vinha com menos sugestões e mais informação guardada para si, na mesma semana e na seguinte [@breevaart2020, p. 4-5 e 7-9 do PDF].

Dois cuidados. O efeito encontrado é **indireto**: os autores não acharam ligação direta entre insegurança e silêncio, e contam que os estudos anteriores se contradizem [@breevaart2020, p. 11 do PDF]. E tudo foi respondido pela própria pessoa. O estudo sustenta "a ameaça percebida, inclusive a que ainda é boato, muda o que se conta". Não sustenta os 70% do nosso exemplo.

### A promessa que não era dela
Helena errou em quê? Não foi em mapear. Foi em garantir o que não controla. Ela decide o que entra na folha. Quem decide o que se faz com a folha é a diretoria, que nem sabia da conversa do corredor. Na segunda-feira à tarde, com sete silêncios na mesa, ela tinha quatro caminhos.

**Tirar o nome de Socorro da linha.** Protege uma pessoa e falsifica o mapa. Quando alguém descobrir, e alguém descobre, nenhuma linha de Helena valerá mais nada, inclusive as que protegem gente.

**Seguir em frente e registrar os silêncios.** É o que o plano manda. O resultado seria uma lista de sete buracos que não existem, com a assinatura dela embaixo.

**Pedir à diretoria uma regra de uso, antes da próxima leitura.** Custa uma semana e o risco de ouvir não. Também obriga alguém com poder a dizer em voz alta o que pretende fazer.

**Parar o mapa.** Honesto, e deixa a decisão da fraude sem apoio. O dinheiro que sai antes da conferência de Yara continua saindo.

Ela escolheu o terceiro, e começou por si mesma. A mensagem a Socorro dizia: "Eu falei que era só um mapa. Eu não podia prometer isso, e o número que saiu na sexta não veio de mim, mas saiu da minha folha. Pedi à diretoria uma regra para o uso. Até ela sair, não vou perguntar mais nada ao seu time. Quero que você leia a linha antes de todo mundo."

A Otávio, o diretor que patrocina o trabalho, ela levou uma página com uma regra e um preço:

- A folha registra **responsabilidade**. Ela não traz custo, número de pessoas nem a palavra "duplicação".
- Se o banco quiser cortar algo com base nela, abre outro trabalho, com nome próprio, e avisa antes as equipes citadas.
- Cada equipe lê a sua linha 48 horas antes de qualquer outra pessoa.
- **O preço:** o mapa atrasa duas semanas, e a diretoria perde a economia rápida que já tinha contado a alguém.

Otávio cortou a segunda regra pela metade. "Não vou prometer que não corto. Prometo que não descubro pela folha, e que falo com a equipe antes de falar com a diretoria." Helena achou pouco. Socorro, quando ouviu, achou a primeira frase honesta em semanas, e voltou a responder. Outra gerente não voltou.

Ninguém sai inteiro. O diretor paga com tempo. Davi perde um orçamento que já imaginava gasto. Nelson continua sendo o custo de sempre, e tem razão em reclamar que só o dele é discutido em público. Helena perdeu uma conhecida que talvez não volte a confiar nela.

::: exercicio Responda em voz alta, em um minuto
Uma colega pergunta, antes da sua oficina de mapeamento: "posso confiar que isso não vai virar lista de corte?". Você não sabe a resposta. Grave a sua fala, sem roteiro.
:::

::: solucao
Uma resposta que se sustenta: "Eu não sei, e não vou fingir que sei. O que eu controlo é a folha: ela não terá custo nem número de pessoas, e você lê a sua linha antes de todo mundo. O que eu não controlo é a decisão da diretoria. Vou perguntar ao Otávio até quinta e te conto o que ele disser, com as palavras dele. Se você preferir esperar a resposta para falar, eu espero."

**Correção, de 0 a 5.** Diz "não sei" sem rodeio (1). Separa o que controla do que não controla (1). Oferece algo que pode cumprir sozinha (1). Dá data para voltar, com ou sem novidade (1). Aceita que a pessoa não fale agora, sem tratar isso como falta de colaboração (1). Quem prometeu que não haverá corte tira zero, mesmo com a melhor intenção.
:::

**Um degrau acima.** Uma principal olha a taxa de silêncio como quem olha a febre: se ela sobe de uma semana para outra, algo aconteceu fora da sala, e o mapa daquela semana não vale. Uma diretora repara que o estrago começou no próprio material: aceitar um "potencial de economia" sem perguntar quem estava dentro dele ensinou a banca inteira a ficar calada. A regra de uso custa pouco antes da primeira oficina. Depois da sexta-feira, custou uma gerente.

## Quem escreve o mapa também ocupa um lugar nele
O BIAN se apresenta como associação com um só tipo de membro e voto igual para todos [@biansobre]. A página de histórias de sucesso fala em mais de cem organizações, entre bancos, fornecedores de software, prestadores de serviço e consultorias [@biancasos]. A direção executiva mostrada em 30 de dezembro de 2026 reúne gente de bancos e de empresas que vendem tecnologia e consultoria a bancos [@biansobre].

Nada disso é irregular, e quase todo padrão de setor nasce assim. É bom saber ler. Três perguntas ajudam, e nenhuma acusa ninguém.

**Quem pode mandar gente às reuniões?** Voto igual não quer dizer tempo igual. Os grupos de trabalho são formados por membros [@biansobre], e um banco grande libera três especialistas por um ano. Uma cooperativa com seis pessoas de tecnologia, não. O que ela faz de diferente chega ao mapa por outra boca, ou não chega.

**Quem ganha com o corte?** Uma empresa que vende um produto de crédito prefere que o domínio de crédito tenha o tamanho do produto. Um banco com o crédito espalhado prefere outra coisa. Os dois podem estar de boa-fé.

**Quem é obrigado a usar?** Aqui mora a maior diferença entre padrões. O BIAN é voluntário. Compare com a troca de informações entre planos de saúde e hospitais no Brasil. O padrão também é discutido em um comitê com muitas partes: na reunião de setembro de 2025 havia entidades de operadoras, de hospitais e laboratórios, conselhos profissionais e o Ministério da Saúde [@copiss2025, p. 1]. Só que quem conduz é a agência reguladora. A mesma ata registra data para a versão nova entrar em vigor e data final para implantá-la, sete meses depois, e um indicador de qualidade dos dados que conta na avaliação das operadoras [@copiss2025, p. 3 e 5]. Quando há obrigação, a briga acontece antes, na mesa. Quando não há, ela acontece depois, na adoção.

Lynne Markus e colegas estudaram um padrão de setor também conduzido por organizações usuárias, o do crédito imobiliário nos Estados Unidos. A conclusão ajuda a pensar: um padrão de setor enfrenta **dois** problemas de ação coletiva, criar e difundir, e resolver o primeiro pode não resolver o segundo [@markus2006]. Lemos só o resumo. Um mapa excelente que ninguém usa é um resultado previsto pela teoria, e não um mistério.

## Um selo melhor, mais caro e abandonado
A história mais instrutiva que encontramos sobre poder e padrão não é de banco. James Backhouse, Carol Hsu e Leiser Silva mostraram como uma norma britânica de segurança da informação nasceu de um grupo informal de chefes de segurança e, por alianças e pressões externas, virou norma internacional [@backhouse2006]. Dela lemos o resumo. A continuação, que lemos em boa parte, conta o fracasso do irmão.

Para certificar empresas naquela norma, o governo britânico apoiou um selo mais exigente, o c:cure, que competia com um selo comum e mais barato. Pôs 1 milhão de libras no projeto [@silva2016, p. 15 do manuscrito]. Os responsáveis esperavam de 20 a 30 certificados no primeiro ano e 60 no segundo [@silva2016, p. 16-17 do manuscrito]. Em julho de 2000 havia 10. Em outubro, o selo acabou [@silva2016, p. 12 do manuscrito].

Os pesquisadores entrevistaram 14 pessoas envolvidas. Três achados servem a quem defende um padrão dentro de um banco.

- **"Feito em consulta com o setor" não convenceu o setor.** Muitos sabiam que tinha havido pressão, e viram uma imposição cara e complexa [@silva2016, p. 18 do manuscrito]. Legitimidade não se declara. Quem participou reconhece se foi ouvido.
- **Já havia outro jeito de conseguir o mesmo.** Um chefe de segurança de banco explicou que o contrato com o parceiro já dava direito de auditoria; o selo não acrescentava nada [@silva2016, p. 17 do manuscrito].
- **O melhor tecnicamente perdeu.** Os autores concluem que o rigor não atrai por si só, e que a ideia mais enraizada venceu: por que pagar mais se o mais barato já serve? [@silva2016, p. 29 do manuscrito].

É um caso só, contado com uma teoria escolhida de antemão, e os próprios autores reconhecem que ela separa mal quem manda e quem obedece quando os papéis se misturam [@silva2016, p. 30 do manuscrito]. O paralelo com o BIAN é da aula. A pergunta que ele deixa para segunda-feira: o que a sua casa já consegue sem o mapa? Se a resposta for "quase tudo", o mapa vai perder, e talvez deva.

## O que se sabe sobre adotar o BIAN
Pouco, e quase tudo contado por parte interessada.

O estudo de Rogante e colegas ajuda, com um limite grande. Dos 19 entrevistados, 17 estavam do lado de quem oferece arquiteturas de referência, e só 2 do lado de quem usa [@rogante2022, p. 11-12]. O que mais apareceu como motivo de adoção foi ser compreensível e útil para gente que não é arquiteta. A qualidade técnica pesou menos do que os autores esperavam [@rogante2022, p. 13, 19]. O BIAN entrou na lista de candidatos, classificado como de ampla disponibilidade e **pouca acessibilidade**, e não foi um dos casos estudados [@rogante2022, p. 9-10].

Um uso independente aparece na tese de Felix Timm, na Universidade de Rostock. Ele construiu, com um grupo de especialistas, uma arquitetura de referência para prevenção à lavagem de dinheiro, conhecimento do cliente e fraude em instituições alemãs. O mapa do BIAN, na versão 8.0, foi o único conhecimento reaproveitável que a equipe tinha no início [@timm2021, p. 181, 209]. Ajudou a situar o assunto. Não bastou: sobre conformidade, trazia três grupos de serviços e nada sobre que ações tomar ou que dados usar [@timm2021, p. 210]. O resto veio de lei, de manuais de sistemas e de entrevistas.

Foi um uso exemplar, e o resultado diz o tamanho certo da expectativa. O mapa deu o endereço. A casa foi construída com outros materiais.

Na nossa busca, em bases de artigos e de teses, em português e inglês, não encontramos estudo independente que compare bancos com e sem o mapa. A página de histórias de sucesso traz relatos dos próprios membros [@biancasos]. Leia-os como se lê uma carta de recomendação: informam, e foram escolhidos.

## A cobertura que virou meta
Seis meses depois, alguém põe no painel "78% dos domínios do BIAN mapeados". Três estragos vêm em seguida.

1. **As linhas fáceis entram primeiro.** Domínios que ninguém disputa sobem o número. Os disputados, que são os que precisam de conversa, ficam para depois.
2. **"Parcial" vira "sim".** A tabela da linha a linha mostrou o que isso esconde.
3. **O mapa ganha partes que o banco não tem.** Há 322 domínios no catálogo. Uma cooperativa que não opera mercado de capitais pode terminar o ano "devendo" 40.

Se a diretoria pedir um número, ofereça outro: **quantas decisões deste trimestre citaram o mapa**. É pequeno, constrangedor e honesto.

## Quem o mapa não vê
Geoffrey Bowker e Susan Leigh Star estudaram classificações usadas no mundo inteiro, da lista de doenças às categorias de raça. Uma frase deles resume o que está em jogo: cada categoria valoriza um ponto de vista e silencia outro, e isso não é um defeito a corrigir, porque é inevitável; é uma escolha ética, e por isso merece vigilância [@bowker1999, introdução]. O mapa do BIAN trata de tarefas bancárias, e não de pessoas. Ainda assim, vale perguntar quem ficou calado em cada corte.

**Quem trabalha à mão.** O mapa pergunta por sistemas e recebe sistemas. A planilha de Yara, a pessoa do relatório de seis anos, a caixa de mensagens: só aparecem quando alguém pergunta "quem", e não "o quê".

**Quem é pequeno.** Para uma cooperativa, vocabulário mundial é um curso a mais. Às vezes vinte palavras da casa, com definição, resolvem. A resposta para isso está desenvolvida em [aula:q2].

**O que é daqui.** Boleto e Pix têm regra, prazo e nome brasileiros. O mapa oferece domínios gerais de pagamento, e a tradução é trabalho seu. Registre como extensão da casa, com esse nome, e sem vergonha.

## Quando não usar
- **A dúvida é sobre um sistema só.** Fale com quem cuida dele.
- **A decisão já foi tomada.** O mapa servirá de enfeite, e as pessoas percebem.
- **Ninguém pode dizer como a folha será usada.** Primeiro a regra, depois a oficina.
- **O banco já tem um vocabulário vivo.** Ligue os dois nas palavras que cruzam a fronteira da empresa, e deixe o resto em paz.

# agora
## A regra de uso, em meia página
Este é o documento que faltou antes da primeira oficina. Preencha com quem patrocina, e leia em voz alta na abertura.

| Pergunta | Resposta do Alameda, fictícia |
|---|---|
| Que decisão este mapa apoia? | Trocar ou não o motor de pagamentos; quando avaliar fraude antes da saída |
| Até quando? | Reunião de 20 de abril. Depois, o mapa é revisto ou arquivado |
| O que ele registra? | Quem cuida, o que mostrou, estado, versão do BIAN |
| O que ele não registra? | Custo, número de pessoas, nota de desempenho |
| Quem lê antes? | A equipe citada, 48 horas antes |
| E se virar base para corte? | Outro trabalho, com nome próprio, e a equipe avisada antes |
| Quem respondeu por esta regra? | Otávio, em 14 de março |
| Quem cuida do mapa? | Helena; na ausência, Rui |

A penúltima linha é a que dá valor às outras. Regra sem nome de quem pode cumpri-la é desejo.

## Exercícios
::: exercicio 1. Dê o estado certo
Escolha entre confirmado, parcial, dois donos, feito à mão, fora de casa, disputado e silêncio. (a) Uma equipe diz "é nosso" e, ao mostrar, só atende pessoa jurídica. (b) Duas equipes dizem "é nosso", e cada uma descreve o mesmo caso com regras diferentes. (c) O contrato com o fornecedor cobre o serviço, e ninguém no banco acompanha. (d) Perguntou-se uma vez, na sexta-feira às 17h.
:::

::: solucao
**(a)** Parcial. Escreva qual parte falta: "pessoa física, ninguém mostrou".
**(b)** Disputado. "Dois donos" serve quando cada um tem o seu público; aqui o mesmo caso recebe tratamentos diferentes, e o cliente percebe.
**(c)** Fora de casa, com um alerta: falta quem responda do lado do banco. A execução foi contratada; a responsabilidade, não.
**(d)** Silêncio, com data. Uma pergunta em mau horário quase não é evidência. Repita antes de concluir.
:::

::: exercicio 2. Refaça a conta do silêncio
Você acha que 10% dos nomes não têm ninguém. Quem existe se cala em 20% das vezes. Qual é a chance de a lacuna ser verdadeira depois de um silêncio? E depois de dois, por caminhos independentes?
:::

::: solucao
Depois de um: $0{,}10 / (0{,}10 + 0{,}90 \times 0{,}20) = 0{,}10/0{,}28 \approx 36\%$.

Depois de dois: $0{,}10 / (0{,}10 + 0{,}90 \times 0{,}04) = 0{,}10/0{,}136 \approx 74\%$.

O segundo caminho dobra a confiança. Se a segunda pergunta for feita à mesma pessoa, na mesma sala, ela não é independente, e a conta não vale. Diga isso ao entregar o número.
:::

::: exercicio 3. Quando os mais citados acertam
Invente um conjunto de três jornadas e uma verba em que a regra dos domínios mais citados escolhe tão bem quanto a melhor escolha possível. O que há de especial nele?
:::

::: solucao
Exemplo: jornadas $\{a, b\}$, $\{a, b, c\}$ e $\{d, e, f\}$, todas de valor 10, com verba para três domínios. As contagens são $a = 2$, $b = 2$ e as demais 1. A regra leva $a$ e $b$ e, no desempate alfabético, $c$. Completa duas jornadas, valor 20, e nenhuma escolha faz melhor, porque a terceira jornada sozinha gasta toda a verba.

O especial é que as jornadas estão **encaixadas**: uma cabe dentro da outra. Os mais citados formam uma jornada inteira. Quando as jornadas só se cruzam em um corredor, a regra falha.
:::

::: exercicio 4. Demonstre o que a folha garante
A folha de sim e não não prova repetição nem cobertura. Ela prova alguma coisa? Mostre que, se um domínio não tem nenhum "sim" e a folha está correta, então nenhuma tarefa dele é feita pelos sistemas listados. Diga o que "correta" esconde.
:::

::: solucao
Se não há "sim" na linha de $d$, então $C_s \cap T_d = \emptyset$ para todo sistema $s$ da folha. Logo a união dos $C_s$ também não tem elemento em comum com $T_d$, e nenhuma tarefa de $d$ é feita por eles.

"Correta" esconde duas suposições: que cada "não" foi conferido, e não deduzido do silêncio; e que a lista de sistemas está completa. A planilha de Yara não estava na lista. A folha garantia algo sobre os sistemas listados e nada sobre o banco.
:::

::: exercicio 5. Leia a novidade com cuidado
Uma colega escreve: "na 14.0, o BIAN eliminou o domínio de ordem de pagamento. Apaguem a linha." O que você confere antes de responder, e o que responde?
:::

::: solucao
Confira as notas e a pasta. As notas dizem que o domínio passou a obsoleto e será trocado por outro na versão seguinte; a pasta da 14.0 já não traz o arquivo, e o substituto também não tem arquivo ainda [@bian14, p. 10; @bianrepo].

Resposta possível: "Não apague. O trabalho continua existindo no banco. Marquei a linha com a versão 13.0 e a nota 'obsoleto na 14.0, substituto anunciado sem arquivo'. Revejo quando sair a próxima. Se alguém for assinar contrato com esse nome, me avise antes."

Vale mais quem separa três coisas: o nome no padrão, o arquivo na pasta e o trabalho na casa.
:::

::: exercicio 6. Leia o estudo como quem vai assinar embaixo
Um consultor escreve na proposta: "pesquisa revisada por pares mostra que a qualidade técnica não importa na adoção de arquiteturas de referência". Ele cita Rogante e colegas. O que está certo, o que está errado e o que você perguntaria?
:::

::: solucao
**Certo:** o estudo existe, passou por revisão, e a qualidade técnica ficou atrás de compreensão e utilidade percebida.

**Errado:** "não importa". Os próprios autores estranham o resultado e lembram que outros estudos a consideram relevante, embora não decisiva [@rogante2022, p. 19]. "Mostra" também exagera: são 19 entrevistas, 17 com quem oferece arquiteturas, sobre quatro casos, e o BIAN não é um deles.

**Perguntas:** "Qual dos dois entrevistados do lado de quem usa disse isso?" e "o que o seu produto faz para ser compreendido por quem não é arquiteto?". A segunda aproveita o achado bom do estudo e tira o consultor do slide.
:::

## Um caso de qualificação
::: exercicio 7. Vinte dias, um mapa e uma fusão
A Cooperativa Ipê vai se juntar à Cooperativa Buriti. A presidência quer, em 20 dias úteis, "um mapa BIAN das duas, para saber o que é repetido". Os fatos são inventados:

- Você tem uma colega por meio período. Cada domínio toma 2 horas por cooperativa.
- A Buriti usou o BIAN 11.0 há três anos e tem uma planilha com 140 linhas. Metade traz o nome de alguém que já saiu.
- Na Ipê nunca se falou em BIAN.
- Um jornal da cidade publicou que "a fusão deve reduzir áreas em duplicidade".
- Três decisões têm data: qual aplicativo fica (dia 45), qual central de cartões (dia 60) e quem responde por fraude no primeiro dia (dia 30).
- O diretor da Buriti pede que o trabalho "comece pela planilha pronta, por respeito ao que já foi feito".

Escreva uma recomendação de até uma página. Diga o que entrega em 20 dias, o que não entrega, que regra de uso exige e o que faria você mudar de ideia.
:::

::: solucao
Não há resposta única. Uma recomendação defensável:

**Conta primeiro.** São 20 dias de uma pessoa e meia: cerca de 240 horas, das quais talvez 150 livres para isto. Mapear 140 domínios nas duas casas tomaria 560. O mapa pedido não cabe.

**O que entrego.** As três decisões com data, pela ordem: fraude, aplicativo, cartões. Devem somar perto de 25 domínios, ou 100 horas nas duas casas. Para cada um: quem cuida, o que mostrou, estado, e um caso que só aquela casa atende.

**O que não entrego.** A lista de repetições do título. Uma folha de sim e não não distingue repetição de divisão, e publicar essa lista três semanas depois do jornal encerraria a colaboração das duas equipes.

**A planilha da Buriti.** Uso como índice de nomes e de pessoas a procurar, com crédito a quem fez. Não uso como evidência: é da versão 11.0, e metade dos donos saiu. Começo a conversa com quem a escreveu, se ainda estiver lá.

**Regra de uso.** Assinada pelas duas presidências antes da primeira conversa: sem custo, sem número de pessoas, leitura prévia por quem é citado, e outro trabalho se houver corte. Peço também que as duas digam em voz alta o que já se sabe sobre empregos, inclusive "ainda não sabemos".

**O que me faria mudar.** Se a regulação ou um contrato exigir a relação completa de serviços, o prazo precisa mudar, e digo isso no primeiro dia. Se a decisão sobre fraude já estiver tomada em sigilo, prefiro saber e retirar esse item a encenar uma escolha.

**Critérios de correção.** Vale mais: fazer a conta de horas e recusar o escopo com um substituto útil (3 pontos); ligar cada parte do mapa a uma decisão com data (2); tratar o medo como fator que estraga o dado, e não só como gentileza (2); usar a planilha antiga sem humilhar nem obedecer (1); separar "dois donos" de "repetição" (1); dizer o que mudaria a decisão (1). Perde ponto quem promete que ninguém será demitido, e quem entrega a lista de duplicidades sem ressalva.
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Ler o nome do domínio em inglês, o nome em português ou a definição em português muda quantas pessoas dizem "é comigo"?

**Método.** Vinte domínios que você sabe que existem na casa. Três grupos de pessoas, formados por sorteio. Cada grupo recebe uma das três formas e responde sozinho, por escrito.

**Medida.** De cada 20, quantos foram reconhecidos por quem de fato faz o trabalho, com intervalo de confiança.

**Ameaças à validade.** "Você sabe que existem" depende do seu próprio mapa. Quem fala inglês no trabalho vai se sair melhor no primeiro grupo; registre isso. E ninguém deve ser avaliado pela resposta.

**Para que serve.** A resposta entra direto na conta do silêncio: é a sua estimativa local do número que nesta aula foi inventado.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Grau | Por quê |
|---|---|---|
| 94% dos nomes com arquivo na 10.0 seguem na 14.0 | Firme | Contagem que qualquer pessoa repete |
| A folha de sim e não não separa repetição de divisão | Provada | Três bancos com a mesma folha |
| Escolher os domínios mais citados pode não completar jornada nenhuma | Provada, com exemplo | O programa e as 28 combinações |
| Nome no mapa e arquivo no repositório podem distar anos | Firme para os cinco casos da 11.0 | Notas e pastas públicas |
| Medo de corte aumenta o silêncio | Boa evidência, efeito indireto | Um estudo com diário e resultados anteriores mistos |
| Adotar o BIAN reduz custo ou prazo | Aposta | Não encontramos medida independente |

::: limite Até onde lemos
Das 22 obras desta aula, 4 foram lidas só no resumo ou em trechos dele: as de Backhouse, Goldschmidt, Markus e Tulving. As notas de versão do BIAN são públicas; o portal da 14.0 pede cadastro, e não entramos nele.
:::

## Três debates que não se fecham com um mapa
::: debate O corte certo existe?
O guia sustenta que sim: partes que não se sobrepõem, cobrem tudo e valem para qualquer banco [@bianguia, p. 12-13, 19]. O contra-argumento vem do próprio histórico. Se o corte fosse descoberto, e não combinado, por que cinco domínios de pagamento seriam trocados em uma versão só?

As duas leituras cabem. Um corte pode ser combinado e ainda assim ser bom, se muita gente o testou. O que não cabe é usar o mapa como prova de que uma divisão da sua casa está errada. Ele prova que outros cortaram diferente. O resto é argumento seu.
:::

::: debate Um nome a mais ou um nome a menos?
Quem adota o mapa diz que acaba com a confusão de palavras. No primeiro ano, porém, ele **acrescenta** uma: a equipe continua falando "cadastro", e agora existe também PartyReferenceDataDirectory. O ganho só aparece quando a conversa cruza a fronteira da equipe.

Isso sugere onde usar. Na borda, com fornecedores, na fusão, no edital: nome do setor. No dia a dia da equipe: a palavra dela, com uma linha que liga as duas.
:::

::: debate O padrão deveria ser aberto a quem não é membro?
O repositório e as notas são públicos. O portal da versão nova pede dados de quem entra. Uma associação pode responder que precisa se sustentar e conhecer quem usa. Quem é pequeno pode responder que a porta estreita escolhe quem participa. O estudo holandês registrou justamente essa combinação, disponível e pouco acessível [@rogante2022, p. 9]. Não conhecemos medida de quantas organizações deixam de usar por isso.
:::

## Problemas em aberto
::: aberto Que parte do mapa cada tipo de banco usa?
**Pergunta.** Cooperativas, bancos digitais e bancos múltiplos usam os mesmos domínios?
**Método.** Reunir mapas anônimos de várias instituições, na mesma versão, e comparar os conjuntos.
**Dado.** Só a linha "usamos, sim ou não", sem dono nem sistema.
**Ameaça.** Quem aceita compartilhar o mapa costuma ser quem tem um mapa bom.
:::

::: aberto O silêncio cai quando existe regra de uso?
**Pergunta.** Oficinas com regra de uso assinada têm menos lacunas falsas?
**Método.** Na mesma organização, sortear a ordem das áreas: metade ouve a regra antes, metade depois. Conferir cada lacuna três meses mais tarde.
**Ameaça.** As áreas conversam entre si, e a regra vaza para quem ainda não deveria ouvi-la.
:::

::: aberto Dá para prever onde a próxima versão vai mexer?
**Pergunta.** Domínios com nomes parecidos, ou com arquivo novo, mudam mais?
**Dado.** As pastas públicas da 10.0 à 14.0.
**Ameaça.** São quatro passagens, e uma concentra quase tudo. Qualquer padrão encontrado pode ser o retrato de fevereiro de 2026.
:::

São perguntas da aula. Não encontramos, nesta busca, trabalho publicado que as responda para o BIAN, e isso não prova que não haja.

## Para a segunda-feira
1. Escolha uma decisão com data. Liste os domínios que ela toca, e só eles.
2. Escreva a regra de uso em meia página e consiga um nome embaixo, **antes** da primeira conversa.
3. Troque "sim" por um dos estados da folha. Exija que alguém mostre.
4. Em cada silêncio, anote quando perguntou, a quem e por qual caminho.
5. Ao lado de cada nome, escreva a versão e se foi conferido no mapa ou no repositório.

## O que faria esta aula mudar de opinião
Se aparecer um estudo independente que compare bancos com e sem o mapa, com prazos e custos medidos, a última linha da tabela muda de grau. Se a próxima versão do BIAN trocar outra vez um grupo inteiro de domínios, a palavra "estável" do guia precisará de ressalva, e o orçamento de manutenção sobe. E se na sua casa o silêncio for raro porque as pessoas confiam em quem pergunta, você pode pular metade das cautelas daqui. Nesse caso, o mais valioso que você tem não é o mapa.
