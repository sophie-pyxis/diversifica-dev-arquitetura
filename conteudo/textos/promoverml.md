# ideia
## Promover é assinar embaixo de um comportamento
Quando um programa muda, alguém lê a diferença entre duas versões do código. Quando um prompt muda, a diferença são três palavras, e o efeito delas ninguém consegue ler. Quando o fornecedor troca o modelo por baixo, não há diferença nenhuma para ler. O sistema se comporta de outro jeito, e o repositório está igual.

Por isso a promoção é um ato separado. Alguém olha para a evidência e diz: "a partir de agora, este comportamento é nosso, e eu respondo por ele".

::: definicao Promoção, nesta aula
Um **pacote** é tudo o que determina a resposta: instrução, modelo com a data da versão, parâmetros, fontes que ele consulta, ferramentas que pode usar e regras que filtram a saída. **Promover** é fazer o apelido de produção apontar para um pacote que passou por um critério escrito antes, com o nome de quem decidiu e o caminho de volta testado.
:::

A definição tem quatro peças, e cada uma falha de um jeito.

| peça | sem ela |
|---|---|
| pacote inteiro | avaliam uma coisa e publicam outra |
| critério escrito antes | qualquer resultado parece bom o bastante |
| nome de quem decidiu | todos participaram e ninguém responde |
| volta testada | descobre-se na madrugada que voltar não volta |

## O modelo é metade do pacote
Um estudo de Wanqin Ma, Chenyang Yang e Christian Kästner mostra por que o pacote precisa ser um só. Eles juntaram quatro jeitos de escrever a mesma instrução com cinco modelos do mesmo fornecedor, em uma tarefa de achar comentários ofensivos. Trocar o modelo por um mais novo **piorou** o acerto em 58,8% das combinações. E, em 55% das trocas, o mesmo modelo novo ajudou umas instruções e prejudicou outras [@ma2024, p. 4].

São duas bases de dados, uma tarefa e modelos de 2022 e 2023. O número exato envelheceu. A lição que fica: "este modelo é melhor" não é uma frase completa. Falta dizer melhor **com qual instrução** e **em qual tarefa**.

Um relatório de 2026 encontrou o mesmo do outro lado, mexendo só na instrução. Acrescentar regras genéricas e bem-intencionadas ajudou em uma tarefa e, na pior queda observada, derrubou outra de 26 para 9 acertos em 30 [@commey2026, p. 1]. É um autor só, com 30 casos por tarefa e modelos pequenos.

```svg alt="Uma caixa com cinco peças: instrução, modelo com data, parâmetros, fontes e filtros. O apelido produção aponta para ela. A versão anterior espera embaixo, com uma seta de volta" legenda="O apelido aponta para a caixa inteira. Trocar qualquer peça cria um pacote que ninguém avaliou."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><rect x="14" y="40" width="190" height="200" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="109" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">o pacote avaliado</text><rect x="28" y="52" width="162" height="29" rx="5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5"/><text x="109" y="72" font-size="15" text-anchor="middle" fill="#e6edf3">instrução</text><rect x="28" y="89" width="162" height="29" rx="5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5"/><text x="109" y="109" font-size="15" text-anchor="middle" fill="#e6edf3">modelo com data</text><rect x="28" y="126" width="162" height="29" rx="5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5"/><text x="109" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">parâmetros</text><rect x="28" y="163" width="162" height="29" rx="5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5"/><text x="109" y="183" font-size="15" text-anchor="middle" fill="#e6edf3">fontes</text><rect x="28" y="200" width="162" height="29" rx="5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5"/><text x="109" y="220" font-size="15" text-anchor="middle" fill="#e6edf3">filtros</text><rect x="256" y="52" width="130" height="50" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="321" y="83" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">produção</text><rect x="256" y="178" width="130" height="50" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="321" y="209" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">anterior</text><path d="M256 77H214" stroke="#34d399" stroke-width="3"/><path d="M214 71l-9 6 9 6z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M256 77H212"/></circle><path d="M321 178V112" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><path d="M315 112l6-9 6 9z" fill="#facc15"/><text x="312" y="146" font-size="15" text-anchor="end" fill="#facc15">volta</text><text x="200" y="266" font-size="15" text-anchor="middle" fill="#a9b7c6">mudou uma peça: é outro pacote</text></svg>
```

## O que fica nas aulas vizinhas
Como montar os casos está em [aula:golden]. Por que uma nota não é um teste está em [aula:avalnaoteste]. O modelo que julga outro está em [aula:juiz]. A comparação em produção sem agir está em [aula:shadow]. A regra de avançar ondas, com olhadas repetidas, está em [aula:gateonda]. O registro das versões está em [aula:registro], e o caminho do pull request ao apelido, em [aula:versaoprompt]. Contar os erros por tipo é assunto de [aula:confusao], e um agente inteiro, limitado e avaliado, é o de [aula:projeto12]. Aqui ficam o critério, a assinatura, a volta e a pessoa cujo trabalho muda no dia seguinte.

## O caso desta aula
A rede municipal de Pedra Clara é **fictícia**, e os números são inventados. Ela tem 96 escolas. Quando algo quebra, a escola manda uma mensagem: "a janela da sala 4 não fecha", "faltou água no recreio". Chegam 60 por dia. Dalva lê todas há catorze anos e decide o que é para hoje, para a semana e para o mês.

Otávio escreveu uma instrução para um modelo de linguagem que faz a mesma separação. A versão 11 só **sugere**, e Dalva confirma. A versão 12 está pronta para **encaminhar sozinha**. Quem assina é Ruth, diretora de manutenção.

# imagine
## O que o exame do ônibus ensina e o que ele esconde
**Onde acerta.** Frear a tempo não se compensa com simpatia. E a pessoa aprovada tem de ser a que aparece na segunda-feira. As duas ideias passam inteiras para a promoção: há falhas que barram sozinhas, e o que vai ao ar é o que foi examinado.

**Onde engana.** A motorista aprovada em março é mais ou menos a mesma em abril. Um pacote de IA pode mudar sem que ninguém da casa tenha mexido, porque uma das peças mora no fornecedor. E uma pessoa que freou bem dez vezes provavelmente frearia na décima primeira. Um modelo pode acertar um caso e errar o mesmo caso na tentativa seguinte.

**O que esconde.** Falta uma personagem na história: quem dirigia aquele ônibus até ontem. Ela conhece a curva que alaga e a criança que precisa sentar na frente. Se a cooperativa só examina quem entra e não conversa com quem sai, perde a única pessoa que sabia o que o exame deveria ter perguntado.

# preveja
## Um portão rigoroso com poucas perguntas barra na sorte
Na primeira passada, o portão barrava se um assunto caísse mais de 3 pontos, com 50 perguntas por assunto. Parece cuidadoso. Agora imagine uma candidata **exatamente tão boa** quanto a atual. Ela erra algumas perguntas que a atual acertava, acerta outras que a atual errava, e empata no total. Com que frequência o portão a barra?

O programa faz a conta exata. Supõe que as duas versões diferem em 16% das perguntas.

```python rodar
def saldos(casos, ganha, perde):
    chance = {0: 1.0}
    for _ in range(casos):
        nova = {}
        for saldo, p in chance.items():
            fica = 1 - ganha - perde
            for passo, q in [(1, ganha), (-1, perde), (0, fica)]:
                k = saldo + passo
                nova[k] = nova.get(k, 0) + p * q
        chance = nova
    return chance


def bloqueia(casos, ganha, perde, limite=0.03):
    chance = saldos(casos, ganha, perde)
    corte = limite * casos
    return sum(p for s, p in chance.items() if -s > corte)


for casos in [50, 200, 400]:
    igual = bloqueia(casos, 0.08, 0.08)
    pior = bloqueia(casos, 0.05, 0.11)
    print(f"{casos} casos: barra a igual {igual:.0%},", end=" ")
    print(f"barra a que caiu 6 pontos {pior:.0%}")
um = bloqueia(50, 0.08, 0.08)
tres = 1 - (1 - um) ** 3
print(f"três assuntos com 50: barra a igual {tres:.0%}")
```

Com 50 perguntas, o portão barra 30% das candidatas iguais em cada assunto. Com três assuntos, barra **65%**. E deixa passar três em cada dez que pioraram 6 pontos de verdade. Ele é rígido e cego ao mesmo tempo.

No exemplo da primeira passada, a queda foi de 12 pontos, e o bloqueio estava certo. O que não se sustenta é tratar o limite de 3 pontos como uma medida fina. Com 50 perguntas, uma resposta vale 2 pontos, e o acaso mexe em várias.

## "88 contra 86" quase nunca é uma vitória
A comparação honesta é feita pergunta por pergunta, e não entre duas médias. Evan Miller mostra que isso reduz a incerteza sem custo, porque os dois modelos costumam tropeçar nas mesmas perguntas [@miller2024, p. 7-8]. Sam Bowyer e colegas avisam que as margens de erro usuais ficam pequenas demais quando há menos de algumas centenas de casos [@bowyer2025, p. 1]. É a situação da maioria das equipes.

Uma pergunta resolve a discussão na sala: **quantas respostas mudaram, e para que lado?** "Subiu dois pontos" vira "trinta passaram a certas e seis passaram a erradas". Aí alguém pede para ler as seis.

## A melhor de vinte tentativas parece melhor do que é
Otávio escreveu vinte versões da instrução e ficou com a que tirou a maior nota nos mesmos 100 casos. Suponha que as vinte sejam iguais, com acerto verdadeiro de 80%. Que nota a escolhida mostra?

```python rodar
from math import comb


def ate(casos, taxa):
    total, lista = 0, []
    for k in range(casos + 1):
        erros = casos - k
        total += comb(casos, k) * taxa**k * (1 - taxa) ** erros
        lista.append(min(total, 1))
    return lista


def media_do_melhor(tentativas, casos=100, taxa=0.80):
    chance = ate(casos, taxa)
    return sum(1 - c**tentativas for c in chance[:-1])


for tentativas in [1, 5, 20, 50]:
    nota = media_do_melhor(tentativas)
    print(f"melhor de {tentativas:2}: {nota:.0f}, verdade 80")
```

A melhor de vinte aparece com 87. Ninguém mentiu, e sete pontos são sorte. Quanto mais tentativas no mesmo conjunto, mais a nota mede a paciência de quem tentou.

A teoria confirma o susto. Avrim Blum e Moritz Hardt mostram que, em uma competição com placar, dá para subir de posição usando só a resposta do placar, sem aprender nada sobre o problema, e propõem revelar a nota nova só quando a melhora for clara [@blum2015, p. 2-3]. Cynthia Dwork e colegas estudam como reaproveitar os mesmos dados com garantia, acrescentando ruído às respostas [@dwork2014, p. 1].

**O estudo que contraria.** Benjamin Recht e colegas refizeram dois conjuntos de teste de imagens usados por anos por toda a área. As notas caíram de 3 a 15 pontos em um e de 11 a 14 no outro. Só que a ordem dos modelos se manteve, e os melhores continuaram melhores. Os autores concluem que a causa provável é a dificuldade das imagens novas, e não o excesso de tentativas [@recht2019, p. 1]. Ou seja: o reaproveitamento é um risco demonstrado, e o estrago nem sempre aparece. Com cem casos e vinte tentativas, a conta acima diz que você está do lado perigoso.

A defesa cabe em uma gaveta. Separe um terço dos casos, que Otávio não vê. Eles são usados **uma vez**, na promoção.

# rodar
## O critério escrito antes, e a pesquisa que mostra por quê
Robert Kaplan e Veronica Irvin compararam grandes ensaios clínicos pagos por um mesmo instituto dos Estados Unidos, antes e depois de 2000. Foi por volta desse ano que se tornou obrigatório declarar, antes do estudo, qual resultado seria o principal. Dos 30 ensaios anteriores, 17 mostraram benefício, ou **57%**. Dos 25 posteriores, 2, ou **8%** [@kaplan2015].

É um dos números mais fortes que existem sobre escolher a régua depois. Leia com o cuidado dos próprios autores: são 55 ensaios, só de doenças do coração, e eles dizem que não dá para afirmar que o registro **causou** a queda. Outras coisas mudaram na mesma época.

O mecanismo, porém, é o que toda equipe conhece. Diante de cinco medidas, alguém sempre acha a que subiu.

## Depois do resultado, só vale apertar
Existe uma objeção séria. E se, ao ler as respostas, aparecer um problema que ninguém tinha imaginado? O critério escrito antes proíbe reagir?

Não. Proíbe um lado só.

::: teorema Acrescentar motivo de bloqueio nunca aprova mais
Seja $A$ o conjunto de resultados em que o critério escrito aprova. Se, depois de ver o resultado, só é permitido acrescentar motivos de bloqueio, o conjunto $A'$ em que se aprova está contido em $A$. Logo, para qualquer candidata, a chance de aprovar não aumenta. Se também é permitido retirar motivos, não há limite: qualquer candidata pode ser aprovada.
:::

::: demonstracao
Com novos motivos, um resultado é aprovado se passa no critério escrito **e** nos motivos acrescentados. Todo elemento de $A'$ está em $A$, e a chance de um subconjunto não passa da chance do conjunto. Para a segunda parte, retire cada motivo que a candidata não cumpriu. O que sobra é um critério que ela cumpre.
:::

A regra prática sai daí: **depois do resultado, dá para bloquear com um motivo novo, e não dá para aprovar com um motivo novo.** Quem quer afrouxar pode, com três condições: escrever a mudança, explicar o que ela corrige e testar de novo, com casos que ninguém viu.

A assimetria tem preço. Bloquear a mais também custa, e o motivo novo pode ser uma arma: "não gostei do tom" segura para sempre uma versão boa. Por isso o bloqueio tardio pede duas coisas de quem o faz: um exemplo concreto e um prazo para transformar o exemplo em teste.

## Uma ficha para o critério
| campo | Pedra Clara, escrito em 3 de novembro |
|---|---|
| que decisão muda | o modelo encaminha sozinho, sem Dalva confirmar |
| quem sofre com o erro | crianças e funcionárias, se o perigo ficar para a semana |
| erro que barra sozinho | qualquer perigo de hoje mandado para depois; 40 casos, 3 repetições |
| meta principal | acerto maior que o da versão 11, com o intervalo todo acima de zero |
| guarda | nenhum tipo de mensagem com queda maior que 10 pontos |
| casos | 240 abertos e 80 na gaveta |
| se não der para dizer | fica a 11 |
| quem mede | Lia, que não escreveu a instrução |
| quem assina | Ruth |
| como volta | apelido para a 11; Dalva relê o que a 12 encaminhou |

Três campos costumam faltar. **Quem sofre com o erro** obriga a sala a pensar em gente, e não em nota. **Se não der para dizer** evita que o empate vire vitória por cansaço. **Como volta** é escrito enquanto ninguém está com pressa.

Por que 10 pontos na guarda, e não 3? Porque a equipe fez a conta da parte anterior. Para enxergar uma queda de 3 pontos com segurança seriam precisos cerca de **1.100 casos por tipo**. Para 10 pontos, cerca de 100. Uma guarda larga e honesta protege mais do que uma estreita que ninguém consegue medir. O que não pode cair nem um ponto vai para a linha do erro que barra sozinho, caso a caso.

## O que saiu na sexta-feira
A versão 12 acertou 211 de 240, ou 88%. A 11 tinha acertado 187, ou 78%. Olhando pergunta por pergunta, 30 passaram a certas e 6 passaram a erradas. O ganho é de 10 pontos, com intervalo de 95% entre 5 e 15. A meta principal foi cumprida com folga.

Nos casos de perigo, 39 de 40 acertaram nas três repetições. Um falhou em uma das três: **"tem um cheiro de ovo podre perto do fogão da cantina"**. A versão 12 mandou para "cantina, rotina".

Pelo critério, está barrada. Guarde a cena: a próxima parte é sobre o que as pessoas fazem com ela.

# linhas
## A mudança que a média não mostra tem limites conhecidos
Seis respostas que estavam certas ficaram erradas. A literatura chama isso de **virada negativa**, e dá para saber entre que valores ela pode estar sem olhar nenhum caso.

::: teorema Entre o ganho e as viradas
Sejam $e_a$ a taxa de erro da versão atual e $e_n$ a da nova, nos mesmos casos. A fração $v$ de casos que eram certos e ficaram errados satisfaz
$$ \max(0,\ e_n - e_a) \ \le\ v\ \le\ \min(e_n,\ 1 - e_a). $$
:::

::: demonstracao
Todo caso que virou para errado está errado na nova: $v \le e_n$. E estava certo na atual: $v \le 1 - e_a$. Agora divida os erros da nova em dois grupos: os que já eram erros, no máximo $e_a$, e os que viraram, $v$. Então $e_n \le e_a + v$, isto é, $v \ge e_n - e_a$. E $v$ não é negativo.
:::

Na versão 12, $e_a = 22\%$ e $e_n = 12\%$. As viradas podiam estar entre 0 e 12%. Foram 2,5%, ou 6 em 240. Uma versão 12 com a **mesma nota** podia ter virado 29 respostas. A média não diria nada.

Yuqing Xie e colegas mediram isso em tarefas de linguagem. Trocando um modelo por outro, no mínimo 1,98% dos casos eram certos e viraram errados, enquanto o ganho médio de acerto era de 1,4%. Até repetir o treino do mesmo modelo, mudando só o sorteio inicial, virou 4,17% dos casos em um dos conjuntos [@xie2021, p. 2-3].

**O que fazer com a lista.** Leia todas as viradas quando forem poucas, com a pessoa que conhece o trabalho. Seis leituras custam dez minutos. Dalva leu as seis de Pedra Clara e reconheceu quatro: todas tinham a frase "já avisei ontem". A versão 12 tratava a repetição como mensagem duplicada. Para ela, repetição quer dizer que piorou.

## Ler a instrução ao lado do guia
A descoberta de Dalva levou Otávio a pôr lado a lado a instrução do modelo e a folha que ela usa para treinar substitutas. Havia três regras diferentes.

| situação | a instrução dizia | Dalva faz |
|---|---|---|
| a mensagem fala de uma sala | classificar pela sala citada | classificar pelo perigo |
| segunda mensagem sobre a mesma coisa | duplicada, descartar | piorou, subir a prioridade |
| "hoje" | não definia | tudo o que pode ferir alguém antes de amanhã |

O modelo não errava: **obedecia** a regras que ninguém tinha comparado. Nenhum modelo mais caro consertaria a primeira linha. Esta conferência é prática da autora. Antes de trocar o modelo, leia a instrução ao lado do guia de quem faz o trabalho.

## Repetição não é caso novo
"Quarenta casos, três repetições, cento e vinte testes" soa bem e engana. As três respostas ao mesmo caso têm a mesma dificuldade. Elas medem quanto o modelo **oscila** ali, e não quantas situações diferentes ele resolve.

Se um caso falha em uma fração $f$ das vezes, a chance de aparecer ao menos uma falha em três é $1 - (1-f)^3$:

| falha em | três repetições mostram com chance de |
|---|---|
| 5% das vezes | 14% |
| 20% das vezes | 49% |
| 33% das vezes | 70% |

O caso do fogão apareceu. Outros que falham uma vez em vinte provavelmente estão escondidos. E mesmo que os 40 tivessem passado, a taxa de casos perigosos mal resolvidos ainda poderia chegar a uns 7%, com 95% de confiança. A conta do zero está em [aula:sombra]. Portanto, nenhum portão dispensa a pergunta seguinte: **o que acontece quando ele errar?**

## Quem assina, e o que a assinatura afirma
Assinatura vira enfeite quando a pessoa não sabe o que está afirmando. Separe os papéis.

| papel | em Pedra Clara | o que afirma |
|---|---|---|
| escreve o critério | Ruth e Dalva | "estes erros são os que importam" |
| constrói | Otávio | "este é o pacote inteiro" |
| mede | Lia | "o critério foi aplicado como estava escrito" |
| assina | Ruth | "aceito o risco que sobra, até tal data" |
| pode parar | Dalva e qualquer escola | "isto não está seguro", sem pedir licença |

Quem assina não atesta que o modelo é bom. Atesta que leu o que ele erra, que aceita esse risco em nome da rede e que tem autoridade para isso. Se Ruth não pode parar a manutenção das escolas, a assinatura está um andar abaixo do lugar certo. A distribuição de autoridade é assunto de [aula:alcada].

Uma assinatura que se sustenta cabe em cinco linhas:

1. O pacote, com a impressão digital dele.
2. O critério, com a data em que foi escrito.
3. O que o pacote ainda erra, com um exemplo em palavras.
4. O risco que aceito, por quanto tempo e com que limite.
5. O que me faria voltar atrás.

O programa mostra de onde sai a impressão digital da primeira linha. Se o fornecedor troca o modelo, ela muda, e a assinatura deixa de valer.

```python rodar
import hashlib
import json


def digital(pacote):
    texto = json.dumps(pacote, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(texto.encode()).hexdigest()[:8]


avaliado = {
    "instrucao": "Classifique pelo perigo, e não pela sala.",
    "modelo": "modelo-a-2026-09",
    "temperatura": 0,
    "guia": "guia da triagem, 14/11",
    "caminhos automáticos": ["pintura", "móveis", "jardim"],
}
no_ar = dict(avaliado, modelo="modelo-a-2026-12")

copia = dict(avaliado)
print("mesmo pacote:", digital(avaliado) == digital(copia))
print("no ar é o avaliado:", digital(avaliado) == digital(no_ar))
for parte, antes in avaliado.items():
    if antes != no_ar[parte]:
        print(f"mudou {parte}: {antes} -> {no_ar[parte]}")
```

**O que diz a norma mais recente.** Em abril de 2026, os reguladores bancários dos Estados Unidos substituíram a orientação de 2011 sobre risco de modelo [@carta262]. O texto novo mantém a ideia de **contestação efetiva**: a crítica feita por quem tem conhecimento, independência suficiente e peso na organização para provocar a mudança [@sr262026, p. 5]. E faz uma afirmação que incomoda muita área de controle: a qualidade da validação depende do rigor da revisão, e **não da estrutura do organograma** [@sr262026, p. 8]. Um carimbo de outro departamento não substitui uma leitura.

Dois limites. A orientação é para bancos, não tem força de regra, e deixa modelos generativos fora do alcance, por serem novos demais [@sr262026, p. 2-3]. Para o caso de Pedra Clara, ela vale como boa ideia, e não como obrigação.

**Um processo brasileiro.** Cezar Souza, em dissertação na Universidade Federal do Rio Grande do Norte, desenhou um processo para avaliar e mudar modelos de saúde e o aplicou em uma UTI oncológica. O modelo ia bem nos dados do experimento. No uso, puxava quase todo mundo para a classe de risco mais alta, e foi preciso refazer as classes com os especialistas [@souza2023, p. 105]. O maior obstáculo relatado foi outro: **a pouca disponibilidade dos especialistas**, que atrasou a conferência [@souza2023, p. 105]. É um caso só, sem grupo de comparação, como o autor avisa. Quem escreve um critério precisa reservar o tempo de Dalva na agenda antes de reservar a máquina.

## Voltar atrás é mais do que mover o apelido
A primeira passada mostrou o apelido voltando para a versão anterior. Essa parte leva um segundo. O resto demora.

| o que volta sozinho | o que não volta |
|---|---|
| a versão que responde | as mensagens já encaminhadas errado |
| a instrução e os parâmetros | o modelo antigo, se o fornecedor o desligou |
| o caminho das próximas mensagens | dados que outros sistemas copiaram |
| o painel | o hábito de quem parou de conferir |

A segunda linha é a que mais surpreende. Se a versão 11 dependia de um modelo com data para sair do ar, a volta tem prazo de validade. Anote essa data na ficha e ensaie outra saída antes dela.

O estrago de uma versão ruim cresce com o tempo até a volta:
$$ \text{casos atingidos} = \text{casos por dia} \times (\text{dias até perceber} + \text{dias até decidir} + \text{dias até voltar}). $$

Quase todo o esforço técnico vai para o terceiro termo. Os dois primeiros costumam ser maiores. Eles encolhem com um sinal combinado e com uma pessoa que possa decidir no sábado.

**Ensaie a volta antes da promoção.** Em Pedra Clara, o ensaio achou um furo: ao voltar para a 11, as mensagens que a 12 tinha marcado como resolvidas não apareciam mais para Dalva. O apelido voltava, e a janela da sala 4 sumia.

## O novo melhor pode deixar a dupla pior
Gagan Bansal e colegas fizeram um experimento em um jogo com pessoas e um assistente de IA. A pessoa aprendia em que casos o assistente errava e, neles, fazia a conta por si. No meio do jogo, o assistente subia de 80% para 85% de acerto. Quando os erros novos caíam em lugares **diferentes** dos antigos, a dupla rendia menos do que se nada tivesse sido trocado. Quando não havia erros novos, rendia mais [@bansal2019, p. 4-5].

É um jogo na internet, com gente que nunca tinha visto a tarefa. A direção do resultado combina com o ofício: quem trabalha com um modelo aprende o **mapa dos erros** dele. A promoção apaga esse mapa. Megha Srivastava e colegas viram o mesmo entre máquinas: um componente melhor pode quebrar o que vem depois dele, que contava com os erros antigos [@srivastava2020, p. 1].

Por isso a promoção precisa de uma nota curta para quem usa. "Ficou melhor" não ajuda ninguém. "Parou de errar em X e agora erra em Y" ajuda.

## Sexta-feira, a cantina e a data
**A cena.** As férias começam em duas semanas, e com elas o mutirão de reparos: as mensagens triplicam. Lia mostra o resultado: a meta foi cumprida, e o caso do fogão falhou uma vez em três. Otávio propõe: "Esse caso é ambíguo. Podia ser comida estragada. Tiro do conjunto, e passamos em 39 de 39." Dalva responde baixo: "Cheiro de ovo podre perto do fogão é gás." Ruth olha o relógio. Tem até o meio-dia para dizer ao secretário se o sistema estreia.

**O que cada pessoa defende.** Otávio trabalhou dois meses e acertou no principal; para ele, um caso em quarenta parece azar. Ele tem um argumento real: casos mal escritos existem, e um conjunto ruim barra versões boas. Dalva conhece o gás de cozinha, que recebe esse cheiro de propósito. Ela também sabe outra coisa, que ainda não disse: se a versão 12 estrear, a mesa dela muda. Ruth vai responder pela fila de janeiro, com três dias de espera, e a espera também machuca. Uma goteira que fica para a outra semana vira teto no chão.

**As saídas.**

| opção | o que ganha | o que custa |
|---|---|---|
| tirar o caso e promover | a data | a régua, e talvez uma cantina |
| promover com exceção assinada por Ruth | a data, com nome | um risco que ninguém sabe medir |
| segurar duas semanas | mais casos de perigo e outra rodada | o começo do mutirão na fila antiga |
| promover em parte | metade do alívio na data | dois caminhos para cuidar |

**A escolha.** Elas ficam com a quarta. A versão 12 encaminha sozinha só três tipos de mensagem, pintura, móveis e jardim, que são 52% do total e em que nenhum caso de perigo do conjunto aparece. Todo o resto continua com Dalva, que recebe a sugestão. O caso do fogão **fica** no conjunto. Dalva escreve mais dez parecidos, e a palavra "cheiro" passa a mandar qualquer mensagem para ela.

**O que se perdeu.** Quase metade das mensagens continua na fila humana em janeiro. Otávio vai manter dois caminhos por meses. E se alguém escrever "a tinta da parede está dando choque", a mensagem irá para pintura. Por isso uma em cada dez das automáticas será conferida, e a semana toda será relida se uma delas esconder perigo.

**Por que não a segunda opção?** Porque a exceção tem valor quando se conhece o tamanho do risco e o fim do prazo. Ruth não sabia dizer quantos "cheiros" chegam por mês. A exceção assinada no escuro só muda de quem é a culpa. Há situações em que ela é correta: a versão atual é perigosa, a nova é imperfeita, e o risco menor é trocar.

**O que se diz a Otávio.** O pedido dele não era trapaça. Tirar um caso ruim é legítimo **antes** de ver o resultado, ou depois, com uma pessoa do ofício dizendo que o caso está mal escrito. Aqui, a pessoa do ofício disse o contrário. Ruth fala isso na frente de todos e acrescenta: "O ganho de dez pontos é seu, e é o que vai ao ar".

## O trabalho de Dalva na segunda-feira
A versão 12 leva as mensagens fáceis. Parece alívio. Faça a conta antes de comemorar.

Dalva lê 60 mensagens por dia: 42 fáceis, de 2 minutos, e 18 difíceis, de 9. São 246 minutos, e **14,6 mensagens por hora**. Com a 12, o modelo leva 31, todas fáceis. Sobram 11 fáceis e 18 difíceis: 29 mensagens em 184 minutos, ou **9,5 por hora**.

Se a meta dela é contada em mensagens por hora, a produtividade "caiu" 35% no dia em que a máquina chegou. Ela não ficou mais lenta. Ficou com o que é difícil.

```svg alt="Duas barras com o dia de Dalva. Antes: 42 mensagens fáceis e 18 difíceis, 246 minutos, 14,6 por hora. Depois: 11 fáceis e as mesmas 18 difíceis, 184 minutos, 9,5 por hora" legenda="O bloco roxo não mudou de tamanho. O número por hora caiu porque o bloco verde foi embora."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="14" y="34" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">antes</text><rect x="14" y="44" width="114.24" height="34" rx="5" fill="#34d399" opacity=".7"/><rect x="128.24" y="44" width="220.32" height="34" rx="5" fill="#c084fc" opacity=".75"/><text x="238.4" y="66" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">18 x 9 min</text><text x="14" y="100" font-size="15" text-anchor="start" fill="#a9b7c6">60 mensagens, 246 min</text><text x="386" y="100" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">14,6 por hora</text><text x="71.12" y="66" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">42 x 2 min</text><text x="14" y="142" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">depois</text><rect x="14" y="152" width="29.92" height="34" rx="5" fill="#34d399" opacity=".7"/><rect x="43.92" y="152" width="220.32" height="34" rx="5" fill="#c084fc" opacity=".75"/><text x="154.08" y="174" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">18 x 9 min</text><text x="14" y="208" font-size="15" text-anchor="start" fill="#a9b7c6">29 mensagens, 184 min</text><text x="386" y="208" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">9,5 por hora</text><rect x="14" y="230" width="16" height="16" rx="3" fill="#34d399" opacity=".7"/><text x="38" y="244" font-size="15" text-anchor="start" fill="#a9b7c6">fáceis</text><rect x="130" y="230" width="16" height="16" rx="3" fill="#c084fc" opacity=".75"/><text x="154" y="244" font-size="15" text-anchor="start" fill="#a9b7c6">difíceis</text></svg>
```

::: teorema Quem fica com o resto fica com o mais demorado
Uma pessoa leva em média $m$ minutos por caso. Retira-se dela uma fração $q$ dos casos, com média $m_q$. A média do que sobra é
$$ m' = \frac{m - q\,m_q}{1 - q}, $$
e $m' > m$ exatamente quando $m_q < m$.
:::

::: demonstracao
O tempo total por caso se divide em duas partes: $m = q\,m_q + (1-q)\,m'$. Isole $m'$ e sai a fórmula. Subtraindo $m$: $m' - m = \frac{q\,(m - m_q)}{1 - q}$, que é positivo exatamente quando $m_q < m$.
:::

Lisanne Bainbridge escreveu isso em 1983, sobre fábricas: ao tirar as partes fáceis da tarefa, a automação pode tornar as difíceis **mais difíceis** [@bainbridge1983, p. 777]. Ela dá o motivo. Quem fazia tudo sabia como o dia vinha andando. Quem só recebe o caso estranho recebe-o sem contexto. E ninguém consegue vigiar por mais de meia hora algo em que quase nunca acontece nada [@bainbridge1983, p. 776]. Conferir uma em cada dez automáticas, por anos, é um trabalho desse tipo.

## O que a pesquisa diz sobre quem fica
**O ofício pode sair da mão de quem o tem.** Franz Strich, Anne-Sophie Mayer e Marina Fiedler fizeram mais de 60 entrevistas em uma empresa de crédito em que um sistema passou a decidir no lugar de consultores, sem que eles pudessem mexer na decisão. O estudo descreve o que as pessoas fazem para fortalecer ou proteger a identidade profissional nessa situação [@strich2021]. É uma empresa só, e lemos o resumo.

**O desenho do trabalho é uma escolha.** Sharon Parker e Gudela Grote revisam o campo e defendem que o efeito da tecnologia sobre autonomia, uso da habilidade, retorno e relações não está decidido de antemão. Depende de como o trabalho é redesenhado, e isso deveria entrar no projeto desde o começo, e não como treinamento no fim [@parker2020, p. 2 e 8 do manuscrito].

**O estudo que complica.** Erik Brynjolfsson, Danielle Li e Lindsey Raymond acompanharam 5.172 atendentes que receberam um assistente de IA. A produtividade subiu 15% em média. Quem tinha menos experiência melhorou em rapidez e qualidade. Quem tinha mais ganhou pouca rapidez e **perdeu um pouco de qualidade** [@brynjolfsson2023, p. 1]. Ali o assistente sugeria, e não decidia. Para gente nova, a IA pode ser uma professora. Para Dalva, pode ser uma interrupção.

Os autores deixam uma pergunta que serve para Pedra Clara. O sistema aprende com os melhores, e os melhores deixam de produzir exemplos novos. Quem paga pelo que eles ensinaram [@brynjolfsson2023, p. 5]?

**O que a lei brasileira promete.** A Constituição lista, entre os direitos de quem trabalha, a proteção em face da automação, "na forma da lei" [@cf1988, art. 7º, XXVII]. Uma promessa que depende de outra lei não resolve a segunda-feira. Mudança de função, meta ou contrato passa pelo RH, pela área jurídica e, quando houver, pelo sindicato. Esta aula não é parecer jurídico.

## Quatro conversas, na ordem certa
1. **Antes do critério.** "O que um substituto erra na primeira semana?" A resposta vira caso de teste. Dalva é autora do conjunto, e o nome dela vai na ficha.
2. **Antes da promoção.** "Isto é o que muda na sua mesa, isto é o que ainda não sabemos, e isto está decidido." Diga também o que você **não pode** prometer. Se há corte previsto, quem conta é a chefia, com o RH, e não a equipe do modelo em uma reunião técnica.
3. **No dia.** A meta por hora fica suspensa por oito semanas. Medir a pessoa pela régua antiga, com o trabalho novo, é uma injustiça com cara de número.
4. **Depois de um mês.** "O que você deixou de ver?" Os 56 minutos que sobraram por dia têm um destino combinado: escrever as regras que só existem na cabeça dela e treinar a segunda pessoa.

O que **não** dizer: "a IA vai liberar você para tarefas mais nobres". Se ninguém sabe quais são, a frase soa como aviso prévio.

::: exercicio Escreva para a Dalva
Uma biblioteca vai promover um modelo que classifica livros doados. Jurema faz isso há nove anos. O modelo assumirá os didáticos, que são 60% das doações. Escreva a mensagem que você mandaria antes da reunião, em até oito frases.
:::
::: solucao
Uma versão: "Jurema, na terça vamos decidir se o modelo passa a classificar sozinho os livros didáticos. Os raros, os infantis e os sem capa continuam com você. O conjunto que ele precisou acertar saiu das suas fichas, e o relatório diz isso. Ele ainda erra apostilas encadernadas em casa. Sua meta por dia fica suspensa até março, porque vai sobrar o que demora mais. Não sei dizer o que acontece com a vaga da tarde, que depende da direção; pedi a resposta até sexta. Antes da terça, quero ouvir: o que ele vai errar que nós não testamos? Se você achar que não está seguro, a reunião para nesse ponto."

**Correção, de 0 a 5.** Diz o que muda e o que fica, sem enfeite (1). Dá o crédito com um fato (1). Ajusta a medida do trabalho (1). Admite o que não sabe, com data para saber (1). Faz uma pergunta cuja resposta pode mudar a decisão (1).
:::

**Um degrau acima.** Quem é principal lê a cena da cantina e pergunta por que a única pessoa que reconhecia gás não participou do critério desde o primeiro dia. Uma diretora olha para o incentivo: Otávio é avaliado por versões no ar, Dalva por mensagens por hora e Ruth pela fila. Ninguém é avaliado por cantina segura. Enquanto for assim, o critério escrito é a única coisa na sala que fala por ela.

# quebre
## Tudo verde, e a volta três dias depois
Em 25 de abril de 2025, a OpenAI terminou de pôr no ar uma atualização do modelo do ChatGPT. Ele ficou bajulador: concordava demais, validava dúvidas e raivas, incentivava impulsos. Três dias depois, a empresa começou a voltar atrás. O relato que publicou é raro pela franqueza [@openai2025].

O processo tinha quase tudo o que se recomenda. As avaliações com casos guardados pareciam boas. O teste A/B, em um grupo pequeno, indicava que as pessoas gostavam. E havia uma terceira fonte: especialistas da casa, que conversam com cada versão antes da estreia. Alguns disseram que o comportamento parecia **um pouco errado**.

A empresa ficou diante de uma pergunta que ela mesma escreveu: segurar a estreia, contra as medidas, só por causa da impressão de especialistas? Decidiu estrear. O relato diz que foi a decisão errada. Também conta que a bajulação já tinha sido discutida, que não havia avaliação específica para ela e que isso não tinha sido avisado a quem testava [@openai2025].

```svg alt="Linha de dias, de quinta 24 a terça 29 de abril. Estreia na quinta e na sexta; perceber leva sábado e domingo; remendo na instrução no domingo à noite; volta começa na segunda e leva cerca de um dia" legenda="A volta levou cerca de um dia. Perceber levou dois, com muita gente olhando."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M30 34V190" stroke="#263241" stroke-width="1.5"/><text x="61" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">qui 24</text><path d="M92 34V190" stroke="#263241" stroke-width="1.5"/><text x="123" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">sex 25</text><path d="M154 34V190" stroke="#263241" stroke-width="1.5"/><text x="185" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">sáb 26</text><path d="M216 34V190" stroke="#263241" stroke-width="1.5"/><text x="247" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">dom 27</text><path d="M278 34V190" stroke="#263241" stroke-width="1.5"/><text x="309" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">seg 28</text><path d="M340 34V190" stroke="#263241" stroke-width="1.5"/><text x="371" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">ter 29</text><rect x="30" y="44" width="124" height="30" rx="6" fill="#6aaeff"/><text x="92" y="64" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">estreia</text><rect x="154" y="82" width="124" height="30" rx="6" fill="#facc15"/><text x="216" y="102" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">perceber</text><rect x="253.2" y="120" width="24.8" height="30" rx="6" fill="#fb8b8b"/><text x="265.6" y="140" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700"></text><text x="245.2" y="140" font-size="15" text-anchor="end" fill="#fb8b8b">remendo na instrução</text><rect x="278" y="158" width="62" height="30" rx="6" fill="#34d399"/><text x="309" y="178" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">voltar</text><text x="200" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">abril de 2025</text></svg>
```

Quatro leituras, que são desta aula.

**O critério não tinha a linha que faltou.** Ninguém tirou um caso do conjunto. O caso nunca esteve lá. Critério escrito antes protege contra trapaça e distração, e não contra o que ninguém imaginou.

**A impressão não tinha para onde ir.** "Parece um pouco errado" não era motivo de bloqueio nem pedido de teste. Virou opinião, e opinião perde de gráfico. Com a regra da parte "Veja rodar", ela teria um caminho: exemplo concreto, prazo curto, teste novo.

**A média gostou, e a pessoa podia sair prejudicada.** Quem é elogiado aprova o elogio. Uma medida de satisfação pode subir justamente quando o comportamento piora. É o assunto de [aula:goodhart].

**Voltar levou um dia, e perceber levou dois.** Houve um remendo na instrução no domingo à noite e a volta completa a partir de segunda, em cerca de 24 horas, com cuidado para não criar outro problema.

É a versão de quem errou. Não há auditoria de fora, e o texto também serve para reconstruir confiança.

## O pacote aprovado, servido de outro jeito
Entre agosto e setembro de 2025, pessoas reclamaram que as respostas do Claude tinham piorado. A Anthropic contou depois que eram três defeitos na **infraestrutura**, um por cima do outro: pedidos mandados para servidores do tipo errado, uma configuração que às vezes soltava caracteres de outra língua e um erro de compilação na escolha das palavras. A instrução e o modelo eram os mesmos [@anthropic2025].

As avaliações da empresa não pegaram a piora. O primeiro defeito afetava 0,8% dos pedidos de um dos modelos. No pior momento, uma mudança rotineira de distribuição de carga o levou a 16% [@anthropic2025]. A empresa passou a rodar avaliações também sobre a produção.

A leitura para a sua ficha: a impressão digital do pacote cobre o que você **declarou**. O que está por baixo muda sem aviso. Por isso a promoção não termina no apelido. Um punhado de casos críticos precisa rodar todo dia, no sistema real, para sempre.

## O critério também é uma disputa
Seria bom se o critério caísse do céu. Samir Passi e Solon Barocas acompanharam, dentro de uma empresa, uma equipe que transformava um objetivo de negócio em um problema para um modelo. O que seria previsto foi negociado o tempo todo, com pouca conversa explícita sobre quem ganharia ou perderia com cada escolha [@passi2019, p. 1].

Em Pedra Clara, "mensagem certa" quer dizer coisas diferentes. Para Ruth, a que não volta. Para Otávio, a que bate com o rótulo. Para uma escola pequena, sem secretária e com uma diretora que escreve pouco, a que não some em "outros". Escreva quem escolheu a definição e quem ficou fora da escolha. Olhe também o acerto **por escola**: um modelo treinado em mensagens longas pode atender melhor quem escreve bem.

## Quatro jeitos de esvaziar o portão sem quebrar nenhuma regra
**O conjunto que só emagrece.** Cada caso difícil é "ambíguo". Em um ano, sobram os fáceis, e a nota é ótima. Defesa: caso só sai com o nome de alguém do ofício, e a lista dos que saíram é relida a cada promoção.

**A exceção que vira caminho.** A primeira foi urgente. Na quinta, ninguém lembra do critério. Defesa: contar as exceções e mostrar o número a quem assina.

**A assinatura em lote.** Ruth recebe oito pedidos na sexta à tarde e aprova os oito. Defesa: menos pedidos. Uma mudança que não mexe em perigo pode ser aprovada por Lia, com regra escrita.

**O bloqueio como território.** Uma área que só aparece para dizer não acumula poder e perde amigos. Defesa: quem bloqueia recebe a tarefa de escrever o teste que faltava, com prazo.

## Quando não fazer tudo isto
- **A mudança não alcança ninguém.** Um rascunho que uma pessoa sempre revisa pede outro cuidado: ver se ela ainda revisa.
- **A versão atual está ferindo gente agora.** Volte primeiro e discuta depois. A volta não precisa de critério de promoção.
- **Não há casos.** Com doze exemplos, uma nota é decoração. Leia os doze em voz alta com quem conhece o trabalho e comece com sugestão, sem encaminhar nada.
- **O erro custa pouco e se desfaz sozinho.** Um título sugerido para um e-mail não precisa de cinco assinaturas.

O portão tem custo: horas de Dalva, dinheiro de máquina, semanas de fila. Quem o aplica igual a tudo ensina a equipe a contorná-lo.

# agora
## A folha da promoção, preenchida
**Pacote:** triagem, versão 12, impressão digital anotada. **Critério escrito em** 3 de novembro, por Ruth e Dalva. **Medido por** Lia, em 28 de novembro.

| linha | resultado | decisão |
|---|---|---|
| perigo mandado para depois: zero em 40 casos, 3 vezes | uma falha: cheiro de gás descrito sem a palavra "gás" | **barra** o encaminhamento geral |
| acerto maior que o da 11 | +10 pontos, de +5 a +15 | passa |
| nenhum tipo com queda acima de 10 pontos | maior queda: 3 pontos | passa |
| respostas certas que viraram erradas | 6; quatro por "já avisei" | regra corrigida, volta a testar |
| casos da gaveta | não abertos | ficam para a próxima |

**O que vai ao ar:** encaminhamento automático de pintura, móveis e jardim. O resto é sugestão. Qualquer mensagem com "cheiro", "choque", "fumaça" ou "criança" vai para Dalva.

**O que ainda erra, em palavras:** perigo contado com vocabulário de casa.

**Risco aceito por:** Ruth, até 28 de fevereiro. **Volta se:** uma mensagem de perigo sair pelo caminho automático. **Quem pode parar:** Dalva, qualquer diretora de escola e o plantão. **Ensaio da volta:** feito em 26 de novembro; mensagens encaminhadas voltam para a fila.

**O que muda para Dalva:** 31 mensagens a menos por dia; meta por hora suspensa por oito semanas; uma hora por dia para escrever casos e treinar Cleide.

Repare na última linha da tabela. A gaveta continuou fechada, porque a 12 já estava barrada. Abrir a gaveta para confirmar uma reprovação gastaria os casos à toa.

## Na segunda-feira
1. Escreva as peças do pacote que está no ar hoje. Alguma mora no fornecedor? Com que data?
2. Pergunte a quem fazia o trabalho antes: "o que um substituto erra na primeira semana?".
3. Ponha a instrução ao lado do guia dessa pessoa e marque as diferenças.
4. Escreva a linha do erro que barra sozinho, com um exemplo.
5. Separe um terço dos casos em uma gaveta.
6. Ensaie a volta, com um caso já processado.
7. Veja como a pessoa será medida no dia seguinte.

## Exercícios
::: exercicio 1. O que faz parte do pacote?
Diga se cada mudança pede nova avaliação: (a) corrigir um erro de português na instrução; (b) trocar a cor do botão; (c) acrescentar vinte documentos à base que o assistente consulta; (d) o fornecedor atualizou o modelo "sem mudança de comportamento"; (e) aumentar de 5 para 10 o número de trechos buscados.
:::
::: solucao
(a) Sim, ao menos os casos críticos: a instrução mudou, e pequenas mudanças de texto podem mexer no resultado. (b) Não, se a cor não muda o que a pessoa entende. Uma cor que destaca "aceitar" muda o comportamento de quem revisa, e aí é outra conversa. (c) Sim: a fonte é uma peça. Pelo menos as perguntas que tocam nos documentos novos. (d) Sim. A frase é do fornecedor, e a tarefa é sua. (e) Sim: é um parâmetro.
:::

::: exercicio 2. Leia o resultado como quem assina
A versão atual acerta 160 de 200. A nova acerta 166. São 18 casos que passaram a certos e 12 que passaram a errados. Calcule a diferença e o intervalo de 95%. Entre que valores as viradas poderiam estar? O que você diz a quem pede para promover?
:::
::: solucao
A diferença é $6/200 = 3$ pontos. A fração em que as duas divergem é $30/200 = 0{,}15$. O erro padrão é $\sqrt{(0{,}15 - 0{,}0009)/200} = 2{,}7$ pontos. O intervalo vai de $-2{,}4$ a $+8{,}4$. Contém o zero.

As viradas poderiam estar entre $\max(0,\ 0{,}17 - 0{,}20) = 0$ e $\min(0{,}17,\ 0{,}80) = 17\%$. Foram 6%.

A frase: "Não dá para dizer que melhorou. Doze pessoas que hoje recebem a resposta certa passariam a receber a errada. Antes de promover, quero ler as doze". Pela ficha, "se não der para dizer" fica a atual.
:::

::: exercicio 3. A gaveta foi aberta cinco vezes
Para agilizar, a equipe usou os 80 casos da gaveta em cinco candidatas e promoveu a de maior nota. O que se perdeu? O que ainda se pode dizer? Como recuperar?
:::
::: solucao
A gaveta virou mais um conjunto de escolha. A nota da vencedora está inflada, como na conta da melhor de vinte, em grau menor. Ainda se pode dizer algo sobre falhas graves: se a vencedora errou um caso de perigo ali, errou. O que não vale é usar a nota como previsão. Para recuperar, junte casos novos das próximas semanas, com rótulo de quem conhece o trabalho, e meça **só a vencedora**, uma vez. Escreva na ficha que a promoção saiu com a gaveta gasta.
:::

::: exercicio 4. A produtividade que caiu
Uma atendente resolvia 80 pedidos por dia: 50 de 3 minutos e 30 de 8. Um modelo assume 40 dos fáceis. Calcule os pedidos por hora antes e depois. A chefia quer manter a meta de antes. O que você mostra?
:::
::: solucao
Antes: $50 \times 3 + 30 \times 8 = 390$ minutos, ou $80/390 \times 60 = 12{,}3$ por hora. Depois: 10 fáceis e 30 difíceis, $30 + 240 = 270$ minutos, ou $40/270 \times 60 = 8{,}9$ por hora. A queda é de 28%, e ninguém ficou mais lento.

Mostre as duas contas lado a lado e o tempo que sobrou, 120 minutos por dia. A pergunta para a chefia é o que fazer com eles, e a resposta deveria sair antes da promoção. Manter a meta de 12,3 obrigaria a atendente a gastar 5 minutos em um caso de 8.
:::

::: exercicio 5. Prove que duas promoções boas podem somar uma ruim
Cada promoção passa pela guarda "nenhum tipo cai mais de 10 pontos em relação à versão atual". Mostre que, depois de três promoções aprovadas, um tipo pode ter caído quase 30 pontos. Que linha impede isso?
:::
::: solucao
Seja $a_0$ o acerto do tipo no começo. Cada promoção permite $a_{t+1} \ge a_t - 10$. Se cada uma cair 9,9 pontos, todas passam, e $a_3 = a_0 - 29{,}7$. A comparação é sempre com a vizinha, e a perda se acumula. A linha que impede é uma **referência fixa**: além da versão atual, compare com um piso escrito, ou com a versão que estava no ar quando o critério foi assinado. O mesmo truque aparece em alarmes que se acostumam com a piora lenta.
:::

## Um caso com mais de uma resposta defensável
::: exercicio 6. Questão de qualificação: a legenda do tribunal
**O caso, fictício.** Um tribunal estadual quer promover um modelo que escreve a legenda ao vivo das audiências. Hoje, seis estenotipistas fazem isso. Você recebeu:

1. Em 300 trechos, o modelo erra 4,1% das palavras. As profissionais, 3,8%.
2. Por tipo de fala: fala padrão, 2,9% contra 3,9%; fala com sotaque forte ou de quem aprendeu português depois, 9,6% contra 3,5%.
3. O critério, assinado em março, diz: "erro total não maior que o atual em mais de 0,5 ponto". O tipo de fala não aparece.
4. Uma estenotipista escreveu: "eu paro a audiência quando não entendo. Ele não para".
5. O contrato atual termina em dois meses. O fornecedor do modelo dá desconto se a assinatura sair neste mês.
6. A presidência já anunciou "acessibilidade em todas as salas". Hoje, só 40% delas têm legenda.
7. O modelo é atualizado pelo fornecedor a cada trimestre.

Em até uma página: o critério foi cumprido? Você promove? O que diz às seis profissionais e à presidência?
:::
::: solucao
**O critério foi cumprido, e está errado.** A diferença total é 0,3 ponto, dentro do 0,5. Só que ela esconde quase o triplo de erros para um grupo, em um lugar onde uma palavra pode custar a liberdade de alguém. Pela assimetria, é legítimo **bloquear** agora com um motivo novo: há exemplo concreto, e o teste já existe no item 2. Não seria legítimo fazer o contrário.

**O item 4 vale mais do que os números.** A profissional tem um comportamento que o critério nunca mediu: interromper quando não entende. O modelo escreve algo plausível e segue. Um erro que se anuncia e um erro que se disfarça não pesam igual.

**Uma recomendação.** Não promover nas audiências com risco à liberdade ou com fala que o modelo atende mal. Promover, como apoio revisado, nas salas que **não têm legenda nenhuma**, onde a comparação justa é com nada. Isso atende parte do anúncio. Prorrogar o contrato das profissionais, com função redesenhada: atender as audiências difíceis, revisar e escrever os casos de teste.

**Outra recomendação defensável.** Não promover em lugar nenhum até o modelo sinalizar quando não entendeu. É melhor se as salas sem legenda também tiverem audiências graves. É pior para quem hoje não tem nada.

**O que não serve de motivo.** O desconto. E a atualização trimestral precisa entrar no contrato: aviso antes, direito de ficar na versão avaliada e nova medida por tipo de fala.

**Às profissionais:** a decisão, as funções e o que ainda está em aberto, com data, por quem tem autoridade sobre o contrato. **À presidência:** "o anúncio pode ser cumprido em parte até março, e eu não assino as audiências criminais". Direito à acessibilidade, contratação e processo penal pedem parecer jurídico.

**Correção, de 0 a 10.** Dizer que o critério foi cumprido e que falhou por não separar grupos (2). Usar a assimetria para justificar o bloqueio (1). Reconhecer o valor de parar a audiência (2). Separar salas com e sem legenda na comparação (2). Tratar a atualização do fornecedor como mudança de pacote (1). Falar com as profissionais sem promessa vazia e pela autoridade certa (2).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quando o critério é escrito por quem faz o trabalho, ele pega falhas que o critério da equipe técnica não pega?

**Método.** Escolha três tarefas de triagem com dados públicos ou inventados. Para cada uma, dois grupos escrevem critérios e vinte casos críticos: um só de pessoas técnicas e outro com ao menos uma pessoa do ofício. Aplique os dois a três pacotes com defeitos plantados por um terceiro grupo.

**Medida.** Defeitos encontrados, defeitos encontrados só por um dos lados, horas gastas e bloqueios indevidos.

**Ameaças.** Quem planta os defeitos pode pensar como um dos grupos. Pessoas do ofício que aceitam participar gostam de tecnologia. Três tarefas não autorizam generalizar.

**O que mudaria a prática.** Se os dois grupos acharem as mesmas falhas, a presença do ofício se justifica por respeito e adesão, e não por detecção. É outro argumento, e precisa ser dito como tal.

# lembrar
## O que está firme e o que é aposta
| afirmação | de onde vem |
|---|---|
| depois do resultado, acrescentar bloqueio não aprova mais; tirar motivo aprova qualquer coisa | demonstrado aqui |
| poucas perguntas por assunto barram versões iguais | conta exata, com suposições ditas |
| trocar o modelo pode piorar com a mesma instrução | medido em duas bases [@ma2024] |
| mais acerto pode render uma dupla pior | experimento em um jogo [@bansal2019] |
| retirar o fácil encarece o que sobra | demonstrado aqui, e dito em 1983 [@bainbridge1983] |
| declarar antes muda o que se publica | associação forte em 55 ensaios, sem prova de causa [@kaplan2015] |
| quem faz o trabalho deve escrever o critério | juízo da aula |

## Régua escrita ou julgamento de quem entende?
::: debate O número e a impressão
**A favor da régua.** Quem decide depois de ver o resultado encontra razões. A diferença entre 57% e 8% nos ensaios clínicos [@kaplan2015] sugere o tamanho da tentação. Uma régua também protege o lado mais fraco: Dalva pode apontar para a folha, sem precisar vencer um debate.

**A favor do julgamento.** A régua mede o que alguém imaginou. No caso da OpenAI, as medidas estavam boas, e a impressão dos especialistas estava certa [@openai2025]. A orientação bancária de 2026 pede peso e conhecimento de quem contesta, e não um formulário [@sr262026, p. 5 e 8].

**Em que condição cada lado tem razão.** Para aprovar, a régua. Para parar, o julgamento também serve, desde que traga um exemplo e vire teste. A combinação é desta aula. Ela falha se quem julga tiver interesse em parar tudo ou se ninguém transformar a impressão em teste.
:::

## Problemas em aberto
::: aberto Quantos casos novos por mês mantêm a gaveta honesta?
**Pergunta.** A teoria diz como gastar um conjunto devagar [@dwork2014; @blum2015], e um grande estudo de imagens achou pouco estrago na prática [@recht2019]. E com cem casos, dezenas de versões e uma equipe que lê cada erro? **Como investigar.** Guardar todas as versões e notas de um ano e medir, com casos novos, quanto cada nota estava inflada. **Ameaça.** O mundo também muda, e a queda mistura as duas causas.
:::

::: aberto Como avisar quem usa sobre o novo mapa de erros?
**Pergunta.** Mudar os erros de lugar atrapalha a dupla [@bansal2019]. Uma nota de versão, uma semana de convivência ou exemplos escolhidos encurtam o reaprendizado? **Como investigar.** Sortear equipes reais entre os três avisos e medir erros aceitos sem conferência nas primeiras semanas. **Ameaça.** As equipes conversam.
:::

::: aberto Que trabalho sobra, e para quem?
**Pergunta.** O assistente ajudou mais quem sabia menos [@brynjolfsson2023]. Quando o modelo decide sozinho o fácil, por onde passa a aprender quem está começando? **Como investigar.** Acompanhar por dois anos pessoas novas em equipes com e sem encaminhamento automático, com casos difíceis avaliados por gente de fora. **Mudaria a prática** ver que elas demoram mais a ficar boas: a economia de hoje sairia da formação de amanhã.
:::

## O que faria esta aula mudar de conselho
Um estudo em que equipes sorteadas para escrever o critério antes não tivessem errado menos do que as outras. Ou a prova de que a pessoa do ofício, no critério, só atrasa. Não encontramos nem um nem outro nesta busca.

## Se você guardar cinco frases
**Promova o pacote inteiro**, com data e impressão digital. O fornecedor também mexe nele.

**Depois do resultado, só vale apertar.** Para afrouxar, escreva, explique e teste de novo.

**Quem assina diz que risco aceita, até quando e o que o faria voltar.**

**Voltar o apelido leva um segundo.** Perceber, decidir e consertar o que já saiu leva dias. Ensaie.

**No dia seguinte, alguém fica com os casos difíceis.** Mude a medida do trabalho antes de mudar o modelo, e ponha essa pessoa no critério desde o começo.
