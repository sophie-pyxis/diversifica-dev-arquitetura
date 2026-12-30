# ideia
## Uma fila com prioridade é uma ordem, e a ordem precisa ser total
"Quem tem a senha 1 vai antes" parece uma regra completa. Ela não diz o que fazer com duas pessoas de senha 1. Enquanto isso não estiver escrito, o programa decide sozinho, e a primeira passada mostrou como: por ordem alfabética.

::: definicao Ordem total
Uma regra de comparação é uma **ordem total** quando, para quaisquer duas pessoas diferentes, ela diz qual vem antes, nunca as duas, e não se contradiz ao passar por uma terceira. Se a regra deixa pares sem resposta, ela é uma ordem com **empates**.
:::

A senha sozinha tem empates. O número de chegada não tem, porque ninguém recebe o mesmo número. O par (senha, chegada), comparado da esquerda para a direita, herda a prioridade da primeira parte e a ausência de empates da segunda.

::: teorema A fila de senhas equivale a uma arrumação estável
Se todos já chegaram, chamar sempre a menor dupla (senha, chegada) dá a mesma sequência que arrumar a lista pela senha sem trocar de lugar quem empata.
:::

::: demonstracao
Tome duas pessoas quaisquer. Se as senhas são diferentes, a dupla menor é a de menor senha, nas duas construções. Se são iguais, a dupla menor é a de quem chegou antes. Na arrumação que preserva os empates, também fica antes quem estava antes. As duas sequências concordam em todos os pares. Duas sequências das mesmas pessoas que concordam em todos os pares são iguais.
:::

A documentação do Python recomenda esse contador para resolver os empates, e avisa do segundo problema que ele evita: sem ele, a comparação pode chegar a objetos que não sabem se comparar [@pyheapq].

## O heap promete pouco, e por isso é rápido
A lista de dentro da `Fila` não fica em ordem. O heap promete só isto: **cada item é menor ou igual aos dois que estão abaixo dele**. Na lista, os filhos da posição $k$ ficam em $2k+1$ e $2k+2$ [@pyheapq].

Dessa promessa fraca sai o que interessa. De qualquer posição, suba de pai em pai: os valores nunca aumentam, e a subida termina na posição 0. Então o menor de todos está lá.

O preço também sai do desenho. Com $n$ pessoas, a árvore tem no máximo $\lfloor \log_2 n \rfloor$ degraus. Quem entra vai para o fim e sobe, no pior caso, a altura inteira. Com mil pessoas, são 9 comparações. Arrumar a lista toda a cada chegada custaria muito mais trabalho, embora ninguém percebesse em uma sala com vinte pessoas.

```python rodar
from heapq import heappop, heappush


def ordenada(itens: list) -> bool:
    return all([itens[(i - 1) // 2] <= itens[i] for i in range(1, len(itens))])


def ordem(chegadas: list[tuple[str, int]]) -> list[str]:
    itens: list[tuple[int, int, str]] = []
    for numero, (nome, senha) in enumerate(chegadas):
        heappush(itens, (senha, numero, nome))
        assert ordenada(itens)
    return [heappop(itens)[2] for _ in chegadas]


chegadas = [("Téo", 2), ("Íris", 1), ("Caio", 2), ("Bia", 1)]
pela_fila = ordem(chegadas)
estavel = sorted(chegadas, key=lambda par: par[1])
print(pela_fila)
print(pela_fila == [nome for nome, _ in estavel])
```

O programa confere a promessa depois de cada entrada, e depois confere o teorema contra o `sorted` do Python, que preserva os empates.

## O mesmo balcão, três mundos
O Posto Jatobá é fictício, e as cinco pessoas também. A dupla que escreve o programa é **Lívia** e **Breno**, os dois no primeiro ano de profissão. Eles foram ouvir quem usa a fila.

| Quem | O que disse | O que "prioridade" quer dizer ali | O que essa pessoa responde a alguém |
|---|---|---|---|
| **Cleide**, recepção | "prioridade passa na frente, é lei" | um direito: idade, gestação, criança de colo e outros | à pessoa que reclama no balcão |
| **Otávio**, enfermagem | "prioridade sou eu que dou, e muda" | risco avaliado, que pode piorar na espera | a quem passou mal na cadeira |
| **Samira**, gerência | "prioridade é quem tem hora marcada" | um compromisso com horário | à secretaria, que mede pontualidade |

Na reunião, os três disseram "a prioridade vai primeiro" e balançaram a cabeça, de acordo. Ficaram de acordo por vinte minutos. Ninguém mentiu, ninguém foi distraído. Usavam a mesma palavra para três coisas.

A lei brasileira é um desses três mundos, e existe de verdade. A Lei 10.048 lista quem tem atendimento prioritário. Desde 2023, ela diz também o que fazer onde não há guichê separado: atender essas pessoas logo depois do atendimento em andamento, antes de quaisquer outras [@lei10048, art. 1º, § 4º]. Repare que isso é uma especificação de fila: não interrompe quem está sendo atendido e passa à frente de todo o resto. A senha inventada da primeira passada não cuida disso. Um posto real teria de cuidar.

## Breno e Lívia também tinham dois modelos
Antes da reunião, cada um já tinha escrito uma classe.

| | Lívia | Breno |
|---|---|---|
| O modelo | `Pessoa` com um campo `prioridade: int` | três informações separadas, cada uma com seu nome |
| A frase dela ou dele | "é uma fila, fila tem um número" | "esse número mistura coisas diferentes" |
| O que acerta | uma tela só, pronta na sexta | não mente sobre o que cada pessoa quis dizer |
| O que custa | alguém vai ter de decidir se idosa é 1 ou 2, e ninguém verá essa decisão | mais código, mais perguntas, talvez não fique pronto na sexta |

Os dois modelos são razoáveis. O de Lívia serve bem a uma fila em que só existe **um** critério. Discutir qual é "o certo" antes de saber quantos critérios existem é gastar a tarde à toa.

::: definicao Homônimo e sinônimo no código
**Homônimo:** o mesmo nome para ideias diferentes. **Sinônimo:** nomes diferentes para a mesma ideia. O sinônimo incomoda e aparece logo. O homônimo compila, roda e fica escondido até o dia em que duas pessoas comparam o resultado.
:::

Achar a fronteira entre dois sentidos em uma empresa inteira é assunto de [aula:linguagem]. Aqui o tamanho é outro: uma classe, uma dupla, uma sala de espera.

# imagine
## A senha de papel esconde quem inventou os números
A senha acerta no essencial: um critério, um desempate, uma ordem que qualquer pessoa da sala consegue conferir. Ela esconde três coisas.

- **O número parece da pessoa, e é da visita.** Bia tem a senha 1 hoje porque marcou hora. Amanhã, sem marcar, terá a 2. Ela não mudou.
- **O papel não envelhece.** Quem piora na cadeira continua com a mesma senha na mão.
- **Alguém decidiu quem ganha qual senha.** A sala vê a ordem. Não vê a reunião em que a ordem foi escolhida, nem quem faltou a ela.

A terceira é a que mais gera briga no balcão, e quem ouve a briga é Cleide, que não estava na reunião.

# preveja
## Achamos que os outros usam a palavra como nós
Você previu a ordem Íris, Bia, Téo e Caio porque a regra estava escrita. Agora preveja outra coisa: se você perguntar a dez pessoas do posto o que é "prioridade", quantas dariam a sua resposta?

Louis Marti e colegas mediram algo parecido com palavras comuns, como nomes de bicho. Quase 1.800 pessoas nos Estados Unidos responderam perguntas do tipo "o que é mais parecido com um tentilhão, uma baleia ou um pinguim?". Cada pessoa era coerente consigo: repetia a própria resposta em 88% das vezes. Entre duas pessoas sorteadas, a concordância média era de 50% [@marti2023, experimento 1]. Para cada palavra, os autores estimaram pelo menos dez a trinta variantes de sentido na população [@marti2023, resumo].

O achado que interessa ao balcão é outro. Pediram a cada pessoa que adivinhasse quantas, em cem, concordariam com ela. Na maior parte da escala, o palpite ficava perto de dois terços, **fosse qual fosse a concordância real**. Até quem deu uma resposta que quase ninguém deu achava estar com a maioria [@marti2023, experimento 1].

O limite: são bichos e políticos, em inglês, pela internet, e não termos de trabalho. Um grupo que convive pode combinar mais. A ponte para o posto é da aula. Mesmo assim, o tamanho do engano aconselha uma regra barata: **quando todos concordam depressa sobre uma palavra importante, peça um exemplo.**

## O que ninguém disse pesa mais do que a palavra ambígua
Depois de aprender sobre homônimos, a tentação é procurá-los em toda parte. Um dado brasileiro segura o entusiasmo.

Na tese de doutorado de Andréa Mendonça, na Universidade Federal de Campina Grande, 70 estudantes de programação, em 15 grupos, conversaram com um "cliente" antes de programar. Os defeitos dos documentos foram contados, um a um. Somando os três problemas da tabela, 89 de 150 defeitos eram **omissões**, cerca de 59%. Os requisitos **ambíguos** eram 4, menos de 3% [@mendonca2010, tabela 4.1, p. 49]. A soma é da aula. O que mais se omitia eram as restrições: maiúsculas contam? E os acentos? [@mendonca2010, p. 50]

São turmas de uma universidade, com problemas pequenos e um cliente que sabia a resposta. Em uma organização com três áreas, a ambiguidade pode pesar mais. O dado serve para equilibrar a lista de perguntas. Pergunte "o que você quer dizer com prioridade?" e também "**o que acontece com alguém que não cabe em nenhum desses casos?**".

A mesma tese descreve o remédio que esta aula usa. A conversa começa solta e vai virando exemplo de entrada e saída, até o cliente dizer "correto" [@mendonca2010, p. 30]. A autora observa que registrar esses exemplos ajudou os grupos a documentar requisitos [@mendonca2010, p. 50].

# rodar
## Quatro pessoas na sala e nenhuma lista igual
Lívia propôs parar de discutir a palavra e preencher um caso. Quatro pessoas chegam nesta ordem: Téo, Íris, Caio e Bia. Cada um diz a ordem que espera.

```python rodar
from enum import Enum
from typing import NamedTuple


class Lei(Enum):
    PRIORITARIO = 0
    COMUM = 1


class Agenda(Enum):
    COM_HORA = 0
    SEM_HORA = 1


class Chegada(NamedTuple):
    nome: str
    numero: int
    lei: Lei
    agenda: Agenda


def regra_cleide(c: Chegada) -> tuple:
    return (c.lei.value, c.numero)


def regra_samira(c: Chegada) -> tuple:
    return (c.agenda.value, c.numero)


def regra_combinada(c: Chegada) -> tuple:
    return (c.lei.value, c.agenda.value, c.numero)


L, A = Lei, Agenda
sala = [
    Chegada("Téo", 1, L.COMUM, A.SEM_HORA),
    Chegada("Íris", 2, L.COMUM, A.COM_HORA),
    Chegada("Caio", 3, L.PRIORITARIO, A.SEM_HORA),
    Chegada("Bia", 4, L.PRIORITARIO, A.COM_HORA),
]
for regra in [regra_cleide, regra_samira, regra_combinada]:
    ordem = [c.nome for c in sorted(sala, key=regra)]
    print(f"{regra.__name__:16}", ordem)
```

A sala ficou quieta. Cleide chama Caio primeiro. Samira chama Íris. As duas tinham dito a mesma frase minutos antes. Repare em Téo: com a regra de Cleide ele é o terceiro, e com a de Samira também, mas por motivos diferentes. Se o único caso testado fosse o de Téo, ninguém teria descoberto nada. **O exemplo bom é aquele em que os dois sentidos dão respostas diferentes.**

A terceira regra combina as duas: primeiro o direito, depois a hora marcada, depois a chegada. Ela é uma proposta, e não uma descoberta. A máquina mostra as consequências de cada ordem. Não diz qual é justa.

Otávio olhou as três listas e disse que nenhuma servia para ele: "se o Téo piorar, ele entra agora, e eu não vou procurar um número na tela para isso". Ele não estava pedindo uma quarta coluna. Estava dizendo que o risco **não faz fila com os outros critérios**. No Distrito Federal, por exemplo, o manual da rede pública descreve a classificação como um processo dinâmico, feito por enfermeiro, e admite reclassificar quem espera além do previsto [@manualdf2021, p. 13, 14 e 18].

```svg alt="A palavra prioridade se divide em três caixas: direito, com Cleide, que não muda na visita; agenda, com Samira, que muda se remarcar; risco, com Otávio, que pode mudar na espera" legenda="Uma palavra, três ideias. Compare a última linha de cada caixa: o que muda durante a espera não cabe em um número fixo."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="110" y="16" width="180" height="46" rx="10" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="200" y="45" font-size="19" text-anchor="middle" fill="#facc15" font-weight="700">“prioridade”</text><path d="M200 62V84H70V108" fill="none" stroke="#6aaeff" stroke-width="3"/><rect x="12" y="108" width="116" height="106" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="70" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">Cleide</text><text x="70" y="156" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">direito</text><text x="70" y="182" font-size="15" text-anchor="middle" fill="#e6edf3">não muda</text><text x="70" y="202" font-size="15" text-anchor="middle" fill="#e6edf3">na visita</text><path d="M200 62V84H200V108" fill="none" stroke="#34d399" stroke-width="3"/><rect x="142" y="108" width="116" height="106" rx="10" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="200" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">Samira</text><text x="200" y="156" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">agenda</text><text x="200" y="182" font-size="15" text-anchor="middle" fill="#e6edf3">muda se</text><text x="200" y="202" font-size="15" text-anchor="middle" fill="#e6edf3">remarcar</text><path d="M200 62V84H330V108" fill="none" stroke="#f472b6" stroke-width="3"/><rect x="272" y="108" width="116" height="106" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="3"/><text x="330" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">Otávio</text><text x="330" y="156" font-size="18" text-anchor="middle" fill="#f472b6" font-weight="700">risco</text><text x="330" y="182" font-size="15" text-anchor="middle" fill="#e6edf3">pode mudar</text><text x="330" y="202" font-size="15" text-anchor="middle" fill="#e6edf3">na espera</text><text x="135" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">entram na fila automática</text><path d="M14 222H258" stroke="#a9b7c6" stroke-width="2"/><path d="M272 222H388" stroke="#f472b6" stroke-width="2" stroke-dasharray="6 5"/><text x="330" y="240" font-size="15" text-anchor="middle" fill="#f472b6">fica fora dela</text></svg>
```

## Prioridade não cria tempo: muda de lugar a espera
Samira perguntou o que a sua regra faria com a espera de quem não marcou. Há uma conta para isso, com hipóteses fortes: um só atendimento por vez, chegadas ao acaso, durações variáveis com média conhecida, e ninguém é interrompido. Seja $\rho_1$ a parte do tempo ocupada pela classe que passa antes, $\rho_2$ a da outra, e $\rho = \rho_1 + \rho_2 < 1$. Medindo em durações médias de atendimento, as esperas médias são
$$ W_1 = \frac{\rho}{1 - \rho_1}, \qquad W_2 = \frac{\rho}{(1 - \rho_1)(1 - \rho)}, $$
contra $W = \rho/(1-\rho)$ sem prioridade. A fórmula vem de Cobham, de 1954, e aparece na forma usada aqui em um estudo recente de filas de saúde [@oz2020, eq. 3].

```python rodar
def esperas(alta: float, baixa: float, minutos: int) -> None:
    total = alta + baixa
    junta = total / (1 - total) * minutos
    um = total / (1 - alta) * minutos
    dois = total / ((1 - alta) * (1 - total)) * minutos
    print(f"ordem de chegada: {junta:.0f} min para todos")
    print(f"com prioridade:   {um:.0f} e {dois:.0f} min")
    print(f"soma com pesos:   {total * junta:.0f}", f"e {alta * um + baixa * dois:.0f}")


esperas(0.5, 0.3, 10)
print()
esperas(0.7, 0.2, 10)
```

No primeiro caso, 80% do tempo ocupado e atendimentos de 10 minutos, a prioridade reduz a espera de uns de 40 para 16 minutos e sobe a dos outros para 80. No segundo, com 90%, a segunda classe espera 300 minutos em média. A terceira linha de cada caso não é coincidência.

::: teorema A espera pesada se conserva
Com as fórmulas acima, $\rho_1 W_1 + \rho_2 W_2 = \rho\, W$.
:::

::: demonstracao
Ponha $\rho/(1-\rho_1)$ em evidência no lado esquerdo. Sobra $\rho_1 + \rho_2/(1-\rho)$, que é $\frac{\rho_1 - \rho_1\rho + \rho_2}{1-\rho}$. Como $\rho_1 + \rho_2 = \rho$, o numerador é $\rho - \rho_1\rho = \rho(1-\rho_1)$. Multiplicando de volta, o fator $1-\rho_1$ se cancela e resta $\rho^2/(1-\rho)$, que é $\rho W$.
:::

Kleinrock provou em 1965 que isso vale para uma família larga de regras de fila, com chegadas ao acaso: a soma das esperas, cada uma pesada pela carga da sua classe, não muda com a regra escolhida [@kleinrock1965]. Em palavras de balcão: **ninguém ganha minutos com a prioridade sem que outra pessoa os pague.** Só mais gente atendendo, atendimentos mais curtos ou menos chegadas mudam o total.

Leve isso para a reunião. A pergunta "quem vai primeiro?" soa como generosidade. A pergunta completa é "quem espera mais por causa disso, e sabe disso?".

## O que a dupla fez com as três respostas
Havia duas saídas razoáveis para sexta-feira.

| Saída | Ganha | Perde |
|---|---|---|
| entregar a fila com um número só, e a regra combinada escondida em quem digita o número | a data; uma tela que Cleide já conhece | a decisão some; quando a secretaria perguntar, ninguém saberá por que a idosa esperou |
| entregar com lei e agenda separadas, sem o risco, que continua na mão de Otávio | cada critério tem nome e dono; a regra cabe em uma linha que Samira consegue ler | dois dias a mais; Otávio fica com um papel ao lado da tela por mais um mês |

Escolheram a segunda, com data nova combinada na terça e não na sexta à noite. O custo foi real: Samira já tinha prometido a sexta à secretaria e teve de ligar. Ela disse isso com todas as letras, e Lívia agradeceu em vez de se explicar.

# linhas
## A senha mora na chegada, e não na pessoa
A solução da primeira passada guarda a senha dentro de `Pessoa`. Para um exercício de uma manhã, serve. Para o posto, ela afirma algo falso: que a prioridade faz parte de quem a pessoa é.

A pesquisa em modelagem tem nome para isso. Na tese de Giancarlo Guizzardi, um tipo é **rígido** se quem pertence a ele pertence sempre, e **antirrígido** se quem pertence poderia deixar de pertencer sem deixar de existir. Pessoa é rígido. Estudante é antirrígido [@guizzardi2005, p. 101 e 102]. "Prioritária" é antirrígido, e depende também de uma relação: com esta visita, neste serviço, neste momento.

A consequência no código cabe em uma pergunta: **se eu apagar esta visita, a informação ainda faz sentido?** O nome faz. A senha não. Por isso o programa da parte anterior criou `Chegada`, que junta a pessoa, o número, a lei e a agenda. Há um ganho a mais: Bia pode ter duas chegadas no mesmo mês sem que uma apague a outra.

## Três palavras, três tipos, e uma máquina que reclama
Combinar nomes na reunião ajuda até a próxima pessoa nova chegar. O código pode guardar o combinado.

- `Lei` e `Agenda` são dois `Enum`. Um verificador de tipos recusa passar um no lugar do outro, porque são tipos diferentes, embora os dois guardem 0 e 1.
- Os membros de um `Enum` comum não se comparam com `<`. Isso obriga quem escreve a regra a dizer `.value`, e portanto a **ver** que está transformando um direito em número.
- A regra é uma função com nome, `regra_combinada`, em uma linha. É a única linha do programa que Samira precisa ler para saber quem passa na frente.

A última é a que mais importa para as pessoas. Uma regra espalhada em cinco `if` só pode ser discutida por quem programa. Uma regra em uma linha pode ser contestada por Cleide.

## Ouvir quem usa a palavra de outro jeito
Herbert Clark e Susan Brennan descrevem a conversa como trabalho a dois. Quem fala **apresenta** algo. Quem ouve dá um sinal de que entendeu. A contribuição só está completa depois das duas fases, e o alvo é entender o suficiente para o que se vai fazer agora [@clark1991, p. 129 e 130]. Não receber sinal de erro é pouco: eles insistem que as pessoas buscam prova **positiva** de entendimento. A forma mais comum é o "aham". Outra, melhor de conferir, é a próxima fala fazer sentido como resposta [@clark1991, p. 131 e 132]. A aula acrescenta uma cautela: em reunião longa, "aham" também quer dizer cansaço.

A reunião do posto parou na primeira fase. Quatro perguntas levam à segunda:

| Pergunta | O que ela traz | Quem a fez no posto |
|---|---|---|
| "Me conta a última vez em que isso deu errado" | um caso, com gente e hora | Breno, a Cleide |
| "Com estas quatro pessoas, quem você chama?" | uma resposta que se compara | Lívia, a todos |
| "Quem perde se eu fizer do seu jeito?" | o custo, dito por quem conhece | Lívia, a Samira |
| "Deixa eu dizer com as minhas palavras: …. O que falta?" | a segunda fase, com convite para corrigir | Breno, a Otávio |

Compare com "então é por prioridade, certo?". Essa pede um sim, e quase sempre recebe.

O nome combinado não é um rótulo colado por cima. Em três experimentos clássicos, quem conversa sobre os mesmos objetos passa a usar os mesmos termos, e cada termo funciona como uma proposta de **como ver** o objeto, que o outro pode aceitar ou não [@brennan1996]. Um estudo de 2026, com 151 duplas que nomeavam figuras abstratas, foi além: depois de combinar nomes, as duplas descreviam de modo mais parecido também figuras **das quais nunca tinham falado**, mais quanto mais semelhantes elas eram [@ji2026]. O efeito médio foi pequeno, e eram figuras de jogo, não conceitos de trabalho.

A lição para a dupla é prática. Se vocês combinam bem "direito" e "agenda" agora, a próxima ideia que aparecer, um encaixe, um retorno, já nasce mais perto uma da outra. O nome ruim também se espalha assim.

## O que ceder e no que insistir
Ceder em tudo para ser agradável parece cooperação. Uma metanálise de 28 estudos de negociação sugere que não é. Quem se importava com o resultado do outro brigou menos, resolveu mais problemas e chegou a acordos melhores para os dois, **mas só quando também resistia a ceder** [@dedreu2000]. Lemos o resumo. A ideia combina com o que se viu no posto: importar-se com o outro **e** segurar o que é essencial.

Como saber o que é essencial? A dupla separou assim:

| Assunto | Quem cedeu | Por quê |
|---|---|---|
| o nome da classe, `Fila` ou `Espera` | Breno | gosto; Cleide diz "fila" o dia todo |
| ter três telas | Breno | uma tela atende, e o balcão é estreito |
| senha dentro de `Pessoa` | Lívia | afirmava algo falso, e o caso de Bia mostrou |
| a data de sexta | os dois | custava uma decisão escondida |

| Insistiram em | Por quê | Como disseram |
|---|---|---|
| lei e agenda nunca no mesmo número | misturar apaga quem decidiu | "podemos mostrar um número só na tela; dentro, guardamos os dois" |
| o risco não entra na fila automática | quem avalia é a enfermagem, e um programa errado aqui machuca | "nessa parte eu não consigo ceder, e queria explicar o motivo" |
| a regra em uma linha, assinada por Samira | escolher quem espera é da gestão, e não de quem programa | "a gente escreve; a decisão tem de ser sua" |

O critério cabe em uma pergunta: **se eu ceder, alguém fica pior sem saber?** Se não, ceda depressa e com gosto. Se sim, insista, mostre o caso e ofereça outra coisa em troca. A mecânica completa, com alternativa e zona de acordo, está em [aula:negociar] e [aula:batna].

## Um degrau acima
Quem é **principal** notaria que as três definições vão reaparecer no painel da secretaria, no aplicativo de marcação e no relatório anual. Não tentaria impor uma palavra única. Escreveria uma página com os três nomes, quem é dono de cada um e onde um se traduz no outro, e a poria onde as três áreas a encontrem.

Quem é **diretora** perceberia que Samira está sendo medida por pontualidade enquanto Cleide ouve a reclamação de quem tem direito. As duas têm razão dentro das próprias metas, e nenhuma reunião sobre palavras conserta isso. A decisão que só ela pode tomar é mudar a meta, ou pagar mais uma pessoa no atendimento, e dizer em voz alta quem vai esperar mais enquanto isso não acontece.

# quebre
## O heap não percebe que Téo piorou
Lívia tentou atender Otávio do jeito direto: achar Téo dentro da lista e trocar o número dele. O programa não reclamou.

```python rodar
from heapq import heappop, heappush

itens: list[list] = []
for numero, (nome, senha) in enumerate([("Íris", 1), ("Bia", 1), ("Téo", 2)]):
    heappush(itens, [senha, numero, nome])

for item in itens:
    if item[2] == "Téo":
        item[0] = 0

print("menor de verdade:", min(itens)[2])
print("a fila chama:    ", heappop(itens)[2])
```

Téo tem agora a menor prioridade em número, e a fila chama Íris. O heap só confere a promessa quando alguém entra ou sai. Mudar um item por dentro quebra a promessa em silêncio, e a posição 0 deixa de ser a menor. A documentação trata a mudança de prioridade como um problema conhecido e sugere outro caminho: marcar o item antigo como retirado e pôr um novo [@pyheapq].

O defeito técnico ensina a mesma coisa que Otávio disse. O risco dele **muda durante a espera**. A senha de Samira não. Pôr os dois no mesmo número só funciona se alguém lembrar, para sempre, que um deles pode mudar. Foi mais um argumento para separar.

## Quem tem a senha 2 pode nunca ser chamado
A primeira passada avisou desse risco. Ele tem nome, **inanição**, e a fórmula da parte anterior mostra quando ele chega: se $\rho$ se aproxima de 1, $W_2$ cresce sem limite, enquanto $W_1$ fica parado perto de $1/(1-\rho_1)$.

Uma saída clássica é deixar a prioridade **crescer com a espera**. Há duas versões, e a diferença entre elas decide o programa.

::: teorema Crescer no mesmo ritmo não muda a ordem
Se a pontuação de cada pessoa é $b + g\,(t - a)$, com bônus $b$ da classe, chegada $a$, hora $t$ e o mesmo ritmo $g > 0$ para todos, a ordem entre duas pessoas que esperam nunca muda. É a mesma ordem da chave fixa $a - b/g$, da menor para a maior.
:::

::: demonstracao
A diferença entre as pontuações de duas pessoas é $b_1 - b_2 - g(a_1 - a_2)$. A hora $t$ sumiu, então o sinal não muda com o tempo. A pessoa 1 vem antes quando essa diferença é positiva, isto é, quando $a_1 - b_1/g < a_2 - b_2/g$.
:::

Isso é ótimo para quem programa: o heap comum serve, com a chave fixa. E dá para explicar no balcão: "ter hora marcada vale como ter chegado 30 minutos antes". Quem não marcou espera, mas ninguém que chegue mais de 30 minutos depois passa na frente. A inanição acabou, embora em um dia sobrecarregado todos esperem mais.

Na outra versão, cada classe cresce em um **ritmo próprio**. Aí a ordem muda enquanto as pessoas esperam, e o heap não serve. Não é preciso recalcular todo mundo: dentro de uma classe, quem chegou antes está sempre na frente. Só os primeiros de cada classe disputam.

```python rodar
from collections import deque

PESO = {"alta": 3, "baixa": 1}


class FilaQueCresce:
    def __init__(self) -> None:
        self._filas = {classe: deque() for classe in PESO}

    def entrar(self, nome: str, classe: str, hora: int) -> None:
        self._filas[classe].append((hora, nome))

    def chamar(self, agora: int) -> str:
        cheias = [c for c in PESO if self._filas[c]]

        def pontos(classe: str) -> int:
            hora, _ = self._filas[classe][0]
            return PESO[classe] * (agora - hora)

        return self._filas[max(cheias, key=pontos)].popleft()[1]


def primeira(agora: int) -> str:
    fila = FilaQueCresce()
    fila.entrar("Téo", "baixa", 0)
    fila.entrar("Íris", "alta", 20)
    return fila.chamar(agora)


for agora in [22, 29, 31, 40]:
    print(agora, primeira(agora))
```

Téo chegou no minuto 0 e cresce 1 ponto por minuto. Íris chegou no 20 e cresce 3. Os dois empatam no minuto 30, e a partir daí Íris passa na frente. Com $k$ classes, cada chamada custa $k$ comparações, e não importa quantas pessoas há na sala.

```svg alt="Duas linhas de pontos no tempo. A de Téo sai do minuto 0 e sobe devagar; a de Íris sai do minuto 20 e sobe depressa; elas se cruzam no minuto 30" legenda="Quem está mais alto é chamado. Antes do minuto 30, Téo; depois, Íris. Nada entrou nem saiu da sala: só o tempo passou."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M50 24V204H372" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 204L354 88" stroke="#6aaeff" stroke-width="4"/><path d="M202 204L354 30" stroke="#facc15" stroke-width="4" stroke-dasharray="9 5"/><path d="M278 117V204" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 4"/><circle cx="278" cy="117" r="7" fill="#e6edf3"/><text x="120" y="134" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Téo, 1 por min</text><text x="262" y="60" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Íris, 3 por min</text><text x="50" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="202" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="278" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="354" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">40</text><text x="210" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">minutos</text><text x="60" y="20" font-size="15" text-anchor="start" fill="#a9b7c6">pontos</text></svg>
```

## A regra mais justa em um dia calmo falha no dia cheio
Parece que a prioridade que cresce é melhor sempre. Binyamin Oz, Seva Shneer e Ilze Ziedins mostraram por que não. Com folga, ela faz todas as classes serem vistas em tempo razoável. Quando a procura encosta na capacidade ou a ultrapassa, **todas** as classes passam a esperar muito, inclusive a mais grave. A regra fixa, nesse mesmo cenário, protege as classes de cima e deixa a espera crescer só para a última [@oz2020, seções 3 e 4]. Eles sugerem misturar as duas.

Outro estudo simulou uma emergência de 30 leitos com nove regras. A campeã dependia da medida: por ordem de chegada foi a melhor para os casos leves e a pior para os intermediários [@dehollander2025]. Os próprios autores avisam que os números são ilustração, e não recomendação para um hospital.

A frase que sai daí serve para qualquer reunião em que alguém peça "a melhor regra": **melhor para quem, e em que dia?** Isso é uma pergunta de valor, com consequência que se calcula. Quem programa entrega a consequência. Quem responde pelo serviço escolhe.

E a média não conta tudo. Richard Larson defendeu, em um texto que ele mesmo chama de especulativo, que as pessoas se irritam mais com a injustiça de ver alguém passar à frente do que com o tempo em si [@larson1987]. Um cartaz que explica a regra não tira um minuto da espera. Pode tirar Cleide do meio da briga.

## Cinco jeitos de um acordo sobre palavras dar errado
- **A palavra de quem manda vence.** Samira é a gerente. Se a tela disser "prioridade" para hora marcada, a definição dela apaga as outras sem que ninguém tenha decidido. O remédio é perguntar primeiro a quem tem menos cargo, e escrever as três respostas do mesmo tamanho.
- **O glossário que ninguém abre.** Combinar os nomes em um documento e escrever outros no código deixa dois mundos de novo. O nome combinado precisa aparecer na tela, na classe e na fala.
- **Uma palavra só, por organização.** Às vezes a boa saída é **manter** os dois sentidos, cada um no seu lugar, e traduzir na passagem. Forçar a enfermagem a falar como a agenda troca um incômodo por um risco.
- **Traduzir é visto como fraqueza.** Beth Bechky acompanhou engenheiros, técnicos e montadores em uma fábrica. As dificuldades vinham da linguagem, do lugar de trabalho e do modo de imaginar o produto. Elas se resolviam quando alguém criava terreno comum a partir dessas diferenças, e o entendimento de todos mudava [@bechky2003]. Lemos o resumo, e é uma fábrica só.
- **Insistir por orgulho.** Breno gostava muito da palavra `Espera`. Defendeu-a por dez minutos com argumentos técnicos, até Lívia perguntar "se for `Fila`, quem se machuca?". Ninguém. Ele riu e cedeu.

## Quando a palavra não é sua para negociar
Alguns sentidos não se decidem em dupla, nem com boa vontade. Quem tem atendimento prioritário está na lei, e a leitura dela em um serviço de saúde é de quem responde pelo serviço, com apoio jurídico. Classificar risco é ato de profissional habilitado. A aula não ensina nenhum dos dois, e o programa também não deve.

Há ainda o dado. Para aplicar a regra da lei, o posto pode ser tentado a registrar **por que** a pessoa tem direito. Isso é dado pessoal, às vezes sensível. Breno propôs guardar só "prioritário: sim", conferido no balcão, sem o motivo. Se alguém pedir o motivo para um relatório, a resposta certa é levar o pedido a quem cuida de privacidade, e não criar a coluna porque pareceu útil.

# agora
## Exercícios
::: exercicio 1. A promessa do heap
Quais listas cumprem a promessa do heap? (a) `[1, 3, 2, 7, 4]`; (b) `[1, 2, 5, 3, 4]`; (c) `[2, 1, 3]`; (d) `[1, 1, 1]`. Para a que não cumpre, diga entre que posições está o problema.
:::

::: solucao
(a), (b) e (d) cumprem. Em (a), os filhos da posição 0 são 3 e 2, e os da posição 1 são 7 e 4. Em (b), 2 e 5 ficam abaixo de 1, e 3 e 4 abaixo de 2; a lista não está em ordem, e não precisa. (d) tem empates, e "menor ou igual" os permite. (c) falha entre as posições 0 e 1.
:::

::: exercicio 2. Quem paga os minutos
Um serviço atende em 10 minutos, em média. A classe que passa antes ocupa 60% do tempo, e a outra, 20%. Calcule as três esperas médias e confira a conservação. Depois escreva, em uma frase sem símbolo, o que diria a Samira.
:::

::: solucao
Aqui $\rho = 0{,}8$. Sem prioridade: $0{,}8/0{,}2 = 4$ atendimentos, 40 minutos. Classe 1: $0{,}8/0{,}4 = 2$, 20 minutos. Classe 2: $0{,}8/(0{,}4 \times 0{,}2) = 10$, 100 minutos. Conferindo: $0{,}6 \times 20 + 0{,}2 \times 100 = 32$ e $0{,}8 \times 40 = 32$. Uma frase possível: "Para três pessoas com hora esperarem 20 minutos a menos, uma sem hora espera uma hora a mais". Atenção: a proporção de três para um vem das cargas, com atendimentos do mesmo tamanho.
:::

::: exercicio 3. O bônus de trinta minutos
Use a chave fixa $a - b$, com $b = 30$ minutos para quem marcou e 0 para quem não marcou. Chegadas: Téo, sem hora, 8h00; Íris, com hora, 8h20; Caio, sem hora, 8h05; Bia, com hora, 8h40. Dê a ordem. Prove que quem não marcou só pode ser ultrapassado por quem chega menos de 30 minutos depois.
:::

::: solucao
As chaves são 8h00, 7h50, 8h05 e 8h10. Ordem: Íris, Téo, Caio, Bia. Prova: se a pessoa sem hora chegou em $a$, e a outra em $a'$, a outra passa à frente quando $a' - 30 < a$, isto é, quando $a' - a < 30$. Se as duas são sem hora, a segunda passa quando $a' < a$, o que não acontece com quem chegou depois. No empate exato de 30 minutos, o número de chegada decide.
:::

::: exercicio 4. Resposta falada: descubra o segundo sentido
Você vai conversar com a pessoa que cuida dos pedidos de uma padaria. Ela diz: "me avisa quando tiver pedido atrasado". Diga em voz alta, em até um minuto, como você descobre o que é "atrasado" para ela. Não vale perguntar "o que é atrasado?".
:::

::: solucao
Uma versão: "Deixa eu entender com um caso. Um bolo era para as 15h. São 14h50 e ele ainda está no forno. Você já queria ter sido avisada? E se saiu daqui às 14h55 e chegou às 15h20? E se o cliente pediu para passar das 15h para as 17h? Então, com as minhas palavras: atrasado é quando a gente já sabe que não vai cumprir a hora combinada, mesmo antes de ela passar. O que eu deixei de fora?"

**Correção, de 0 a 5.** Usa pelo menos dois casos em que os sentidos possíveis dão respostas diferentes (2). Diz de volta com as próprias palavras (1). Termina com pergunta aberta para correção (1). Não corrige a palavra dela nem ensina a "certa" (1). Quem só pede uma definição recebe uma definição, e continua sem saber o que fazer às 14h50.
:::

::: exercicio 5. Resposta escrita: insistir com Samira
Samira escreve: "Coloca hora marcada na frente de todo mundo e pronto. A secretaria só olha pontualidade. Depois a gente ajusta." Responda em até 110 palavras. Você não é chefe dela, e o prazo é dela.
:::

::: solucao
Uma versão: "Samira, entendo a pressão da pontualidade, e quero que esse número melhore. Do jeito pedido, uma pessoa com direito legal, sem hora, pode esperar mais do que todas as outras, e quem ouve isso no balcão é a Cleide. Não consigo escrever essa regra sem que você a confirme com o jurídico. Posso entregar na mesma data outra coisa: o direito primeiro, depois a hora marcada com 30 minutos de vantagem, e um relatório de pontualidade separado para a secretaria. Testei com a manhã de ontem, e a lista está anexa. Quer olhar comigo às 11h?"

| Critério | Pontos |
|---|---|
| reconhece o interesse dela com um fato, e não com elogio | 1 |
| diz quem fica pior, com pessoa e consequência | 1 |
| separa no que cede (data, relatório) e no que não cede | 1 |
| não decide a lei: aponta quem confirma | 1 |
| oferece alternativa pronta e um passo com hora | 1 |

Perde tudo quem escreve a regra calado e reclama com Breno depois. Também perde quem ameaça.
:::

::: exercicio 6. Qualificação: o que é "entregue"
Caso fictício. A cooperativa de entregas Pé na Rua tem 200 pedidos no dia. **Jussara**, que pedala, marca "entregue" quando deixa o pacote com alguém ou na portaria: 180. **Ramon**, do atendimento, considera entregue quando o cliente confirma: 150. **Celeste**, das contas, só paga a corrida com foto ou assinatura: 140. O contrato com os restaurantes dá um bônus à cooperativa se "85% dos pedidos forem entregues". O sistema tem um campo só, `entregue: bool`, e quem entrou primeiro no projeto o ligou ao clique de Jussara. O bônus foi pago por três meses. Agora Ramon quer trocar o campo para o sentido dele, "que é o certo". Modele, decida e diga o que fazer com o passado.
:::

::: solucao
**Os números.** 90%, 75% e 70%. Só o primeiro sentido alcança os 85%. Quem trocar o campo hoje muda o bônus sem ter decidido isso.

**O modelo.** O pedido não "é" entregue: ele passa por acontecimentos, cada um com hora e autoria. `deixado` (Jussara), `confirmado` (cliente), `comprovado` (foto ou assinatura). Cada área lê o que precisa. O campo antigo vira uma pergunta calculada, com o nome do sentido, e não some de um dia para o outro, porque outros programas o leem.

**A decisão.** Três respostas são defensáveis: pagar bônus por `deixado`, por ser o que os três meses praticaram; por `comprovado`, por ser o que se consegue provar; ou por `confirmado`, com regra para quem nunca responde. Nenhuma é da dupla que programa, nem de Ramon. Quem assina o contrato leva a pergunta aos restaurantes, com os três números, antes de qualquer mudança.

**O passado.** Contar aos restaurantes qual sentido foi usado nos três meses. Esperar a renovação do contrato para contar é a saída barata que custa mais depois. Se houve pagamento em dúvida, entra quem entende do contrato.

**As pessoas.** Jussara não inflou nada: clicou no que a tela pedia. Se `comprovado` virar a regra, ela perde minutos em cada porta, e isso precisa entrar no preço da corrida. Uma resposta que corrige o dado e transfere o custo para quem pedala, sem dizer, está incompleta.

**Correção, de 0 a 10.** Calcula e mostra os três (2). Troca o sim ou não por acontecimentos (2). Preserva o sentido antigo durante a passagem (1). Põe a decisão em quem tem o contrato (2). Trata os três meses com franqueza (2). Vê o custo para Jussara (1).
:::

## Um estudo pequeno que cabe em dois meses
**Pergunta.** Preencher um caso com quatro linhas descobre mais sentidos escondidos do que discutir a definição? **Método.** Reúna trios em que cada pessoa recebe, em segredo, um sentido diferente para a mesma palavra de trabalho. Metade tem dez minutos para combinar a definição; a outra metade, dez minutos para ordenar quatro casos. Depois, cada pessoa ordena sozinha seis casos novos. **Medida.** Quantos pares de pessoas dão a mesma ordem. **Tamanho.** Vinte trios por grupo é um piloto: serve para acertar o material, e não para concluir. **Ameaças.** Sentido recebido em um cartão não é sentido vivido por anos; os casos podem ter sido escolhidos para dar certo; e quem coordena sabe a resposta. Peça a outra pessoa que conduza sem saber a hipótese.

# lembrar
## O que ainda está em aberto
::: aberto Dá para medir o desencontro antes que ele custe?
O estudo de Marti mede variação em bichos e políticos, com centenas de respostas por palavra [@marti2023]. Uma equipe tem oito pessoas e cinquenta palavras. **Como investigar:** pedir a cada uma que classifique vinte casos reais, sem identificar ninguém, e medir a concordância por palavra. **Ameaça:** discordar no questionário pode ser distração. Os autores repetiram as perguntas para separar as duas coisas, e um estudo em equipe teria de fazer o mesmo. **O que mudaria esta aula:** ver que o desencontro medido não prevê defeito nenhum.
:::

::: aberto Qual regra de fila as pessoas acham justa?
A teoria calcula esperas. Ela não diz o que a sala aceita. O levantamento de regras para emergências nota que não há consenso nem sobre as medidas a comparar [@dehollander2025]. **Como investigar:** mostrar a pacientes e profissionais as mesmas quatro pessoas e três ordens, e pedir a escolha **e o motivo**. **Ameaça:** quem responde sentado em casa escolhe diferente de quem está na fila.
:::

::: aberto Até onde um acordo de nomes se espalha
As duplas do estudo de 2026 estenderam os nomes a figuras vizinhas [@ji2026]. Não sabemos se isso vale para uma equipe de verdade, com gente entrando e saindo, nem por quanto tempo dura. Para quem programa, há uma pergunta parente e pouco estudada: classes com bons nomes puxam bons nomes nas classes seguintes?
:::

## Para a segunda-feira
- Quando todos concordarem depressa, peça a ordem de quatro casos.
- Escolha o caso em que os sentidos dão respostas diferentes.
- Pergunte também pelo caso que ninguém mencionou.
- Dê a cada sentido um nome e um dono, no código e na tela.
- Antes de insistir, pergunte: se eu ceder, alguém fica pior sem saber?
- Ao mostrar uma prioridade, mostre quem espera mais por causa dela.
