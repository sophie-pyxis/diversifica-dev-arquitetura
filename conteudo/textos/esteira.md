# ideia
## Três nomes para três perguntas
Acompanhe uma empresa inventada, a Balsas do Una. Ela atravessa pessoas e carros entre duas margens, e tem um sistema de tarifas, passes e lotação. Todos os números dela são inventados. Quando alguém ali diz "a gente faz CI/CD", vale trocar a sigla por três perguntas.

::: definicao As três práticas, como perguntas
Seja $c_1, c_2, \dots, c_n$ a sequência de mudanças na linha principal.
**Integração contínua:** quanto tempo uma mudança fica fora da sequência? A prática pede no máximo um dia, com verificação automática a cada entrada.
**Entrega contínua:** dá para pôr no ar a versão $c_n$ de hoje, se alguém pedir? A prática pede que a resposta seja "sim" quase sempre.
**Implantação contínua:** alguém precisa pedir? A prática responde "não": o que passou nas verificações vai sozinho.
:::

As duas primeiras medem **estado**: idade do que está fora, prontidão do que está dentro. A terceira é uma **regra de decisão**. Por isso ela depende das outras, e o contrário não vale.

A revisão de Mojtaba Shahin, Muhammad Ali Babar e Liming Zhu, com 69 artigos, separa as duas últimas por quem puxa. Na entrega, o negócio decide o que publicar e quando. Na implantação, cada mudança é empurrada até o ar [@shahin2017, p. 2]. Os mesmos autores avisam que não há consenso sobre as definições [@shahin2017, p. 4].

## Onde os autores discordam
**O tamanho da integração contínua.** Martin Fowler a define pela pessoa: cada uma junta o seu trabalho ao dos colegas ao menos uma vez por dia [@fowlerci]. Quem mantém ramos de semanas com testes automáticos faz, para ele, uma *semi-integração*: puxa a linha principal para o ramo e nunca devolve [@fowlerci].

**A fronteira com a entrega.** O próprio Fowler conta que há quem ponha a integração dentro da entrega, quem trate as duas como parceiras e quem as considere sinônimas [@fowlerci]. Pergunte sempre o que a pessoa inclui, em vez de corrigir a palavra dela.

**A origem.** O termo costuma ser dado a Grady Booch. Fowler lembra que ele usou a expressão de passagem, em uma frase, e que a prática foi definida por Kent Beck nos anos 1990, na Programação Extrema [@fowlerci]. A esteira com etapas veio depois. Em 2006, Jez Humble, Chris Read e Dan North descreveram uma "linha de produção de implantação": um fluxo automático de vários estágios que cria, configura e publica ambientes com um botão [@humble2006].

## Do código ao ar, para quem não vive nisso
Neide coordena o píer e nunca programou. Ela precisa saber quando a tarifa nova vale. O desenho abaixo é o que Iracema, que cuida das liberações, mostra a ela.

```svg alt="Caminho em seis caixas: seu ramo, clique 1 juntar, linha principal, a máquina testa e publica, ensaio, clique 2 liberar e no ar" legenda="Siga o ponto. Duas caixas amarelas são decisões de gente; entre elas a máquina trabalha sozinha e para no ensaio."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><rect x="14" y="20" width="104" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="66.0" y="43.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">seu ramo</text><text x="66.0" y="61.0" font-size="15" text-anchor="middle" fill="#e6edf3">você testa</text><rect x="148" y="20" width="104" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200.0" y="43.0" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">clique 1</text><text x="200.0" y="61.0" font-size="15" text-anchor="middle" fill="#e6edf3">juntar</text><rect x="282" y="20" width="104" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="334.0" y="43.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">principal</text><text x="334.0" y="61.0" font-size="15" text-anchor="middle" fill="#e6edf3">de todos</text><path d="M118 47H138" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M146 47L136 41L136 53z" fill="#a9b7c6"/><path d="M252 47H272" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M280 47L270 41L270 53z" fill="#a9b7c6"/><path d="M334 74V112" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M334 120L328 110L340 110z" fill="#a9b7c6"/><rect x="224" y="122" width="162" height="54" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="305.0" y="145.0" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">a máquina</text><text x="305.0" y="163.0" font-size="15" text-anchor="middle" fill="#e6edf3">testa e publica</text><path d="M224 149H186" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M178 149L188 143L188 155z" fill="#a9b7c6"/><rect x="14" y="122" width="162" height="54" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="95.0" y="145.0" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">ensaio</text><text x="95.0" y="163.0" font-size="15" text-anchor="middle" fill="#e6edf3">a esteira para</text><path d="M66 176V214" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M66 222L60 212L72 212z" fill="#a9b7c6"/><rect x="14" y="224" width="104" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="66.0" y="247.0" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">clique 2</text><text x="66.0" y="265.0" font-size="15" text-anchor="middle" fill="#e6edf3">liberar</text><path d="M118 251H240" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M248 251L238 245L238 257z" fill="#a9b7c6"/><rect x="250" y="224" width="136" height="54" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="318.0" y="247.0" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">no ar</text><text x="318.0" y="265.0" font-size="15" text-anchor="middle" fill="#e6edf3">quem viaja vê</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M118 47H334V149H66V251H250"/></circle><text x="200" y="306" font-size="15" text-anchor="middle" fill="#a9b7c6">amarelo: decide gente; verde: age a máquina</text></svg>
```

**São dois cliques de gente.** Um junta a mudança à linha principal. O outro libera uma versão para o ar. Entre os dois, a máquina testa, publica no ensaio e para.

O **ensaio** é uma cópia do sistema em que ninguém viaja de verdade. Muita confusão some quando cada lugar ganha uma frase que se pode afirmar.

| Onde a mudança está | O que já é verdade | O que ainda não é |
|---|---|---|
| no seu ramo | você testou a sua parte | funciona com a parte dos outros |
| na linha principal | passou nos testes com tudo o que já entrou | alguém pode usá-la |
| verde no ensaio | foi publicada e abriu em um ambiente parecido | quem viaja vê; o dado é o real |
| no ar, desligada | está instalada na produção | o comportamento mudou |
| no ar, ligada | quem viaja usa | o resultado era o esperado |

Esse caminho de dois cliques é a forma mais comum de **entrega** contínua. Tire o segundo clique, e ela vira **implantação** contínua. Tire a rotina diária do primeiro, e sobra um servidor de testes.

## Vizinhas que respondem a outra coisa
**Para quantas pessoas a versão aparece primeiro** é [aula:canario]. **Por que o pacote do ensaio e o do ar precisam ser o mesmo** é [aula:umafoto]. **Como a infraestrutura passa de um ambiente a outro** é [aula:promoverinfra]. **Quem reconcilia o ambiente com o repositório** é [aula:gitops]. **Que evidência uma norma aceita no lugar de uma reunião** é [aula:mudanca]. **Em que casos o segundo clique merece uma segunda pessoa** é [aula:aprovacao]. **Como os ramos chegam à linha principal** é [aula:trunk].

Esta aula cuida do que fica entre elas: o que cada clique significa, o que ele leva junto e o que acontece quando dois se cruzam.

# imagine
## A balsa explica o que o jornal esconde
No jornal da primeira passada, cada texto é uma folha separada. A editora pode tirar uma da pilha. Na esteira isso não acontece.

Pense na balsa da Neide. Os carros embarcam em fila e ficam um atrás do outro no convés. Quando ela solta as amarras, atravessa **tudo o que embarcou**. Não existe "a travessia do carro azul". Se o caminhão da frente está com a carga solta, ele também vai.

A balsa também ensina sobre a volta. Se a das 18h já atracou, a das 17h30, que se atrasou, não pode encostar por cima dela e deixar o píer como estava antes. Alguém no cais segura a atrasada. A trava da esteira faz esse papel.

## Onde ela engana
**Carro embarcado pode descer.** Mudança juntada só sai com outra mudança, que a desfaz. A história cresce, não encolhe.

**A balsa vazia volta igual.** O sistema, não. Uma versão nova pode ter gravado dado que a versão antiga não entende. Voltar deixa de ser a viagem ao contrário, e a seção "Linha a linha" prova quando ela é possível.

# preveja
## Quanto vale o verde do ensaio
A luz verde convida a uma frase errada: "está funcionando". A conta mostra o que ela permite dizer.

Suponha que 10% das mudanças cheguem ao ensaio com defeito. O ensaio pega 80% dos defeitos e nunca acusa uma mudança boa. De cada 1.000 mudanças, 100 têm defeito, 80 param e 20 passam. As boas são 900. Entre as 920 verdes, 20 têm defeito: **2,2%**. O verde reduziu o risco de 10% para 2,2%. Reduziu, não zerou.

Agora divida os defeitos em dois tipos. Metade aparece no ensaio, como antes. A outra metade depende do que o ensaio **não tem**: o volume de um feriado, a tarifa real de cada píer, a permissão do usuário da produção. Para esses, a chance de pegar é zero. Dos 100 defeitos, 40 param e 60 passam. O risco depois do verde sobe para 60 em 960, ou **6,3%**.

::: limite O que a segunda conta ensina
O valor do verde depende do quanto o ensaio se parece com o ar, e não de quantos testes rodam nele. Mais testes do mesmo tipo levam a primeira metade a zero e deixam a segunda intacta. Os percentuais são inventados; meça os seus.
:::

## Quantos suspeitos cabem em um lote
Cada mudança tem 3% de chance de causar um problema no ar, independente das outras. Com $k$ mudanças na mesma liberação, a chance de haver ao menos um problema é $1 - 0{,}97^k$.

| Mudanças na liberação | Chance de problema | Suspeitas a examinar |
|---|---|---|
| 1 | 3% | 1 |
| 3 | 9% | 3 |
| 8 | 22% | 8 |
| 20 | 46% | 20 |

As duas colunas da direita se multiplicam na madrugada: com o lote grande, dá errado mais vezes, e cada vez demora mais para achar a causa. A independência é uma simplificação. Mudanças no mesmo assunto falham juntas, o que muda os números e não a direção.

O programa DORA explica por que os lotes crescem assim mesmo: passar uma mudança adiante tem um **custo fixo** alto, e as pessoas juntam muitas para pagá-lo uma vez só [@dorabatch]. A esteira serve para baixar esse custo. Se ela tem um passo que dura uma tarde, espere lotes de uma tarde.

# rodar
## Veja quem embarca junto
Davi escreveu a meia passagem. Ele quer liberar "a versão de cima". O comando mostra a carga inteira antes do clique.

```shell rodar
git init -q -b principal balsas && cd balsas
muda() { echo "$2" >> "$1"; git add .; git commit -q -m "$3"; }
muda tarifa.txt "inteira 12" "tarifa inicial"
git tag no-ar
muda tarifa.txt "meia 6" "Davi: meia passagem"
muda peso.txt "limite 0" "Luzia: peso do veiculo, incompleto"
muda manual.txt "fila B" "Neide: texto do manual"
echo "Davi quer liberar a versao de cima. Vai junto:"
git log --reverse --format='  %s' no-ar..principal
```

Duas mudanças de outras pessoas vão junto, e uma está incompleta. O intervalo `no-ar..principal` quer dizer "o que se alcança a partir da linha principal e não se alcança a partir do que está no ar". É a **carga** da próxima liberação.

```svg alt="Quatro versões em linha: v1 no ar, v2 meia passagem, v3 peso incompleto e v4 manual. Uma chave abaixo mostra que liberar v4 leva v2, v3 e v4" legenda="Quem libera a v4 pensando na meia passagem leva também o peso incompleto. A carga é tudo o que está entre a versão do ar e a escolhida."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M50 96H350" stroke="#a9b7c6" stroke-width="3"/><circle cx="50" cy="96" r="22" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><text x="50" y="101" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">v1</text><text x="50" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">tarifa</text><circle cx="150" cy="96" r="22" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="150" y="101" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">v2</text><text x="150" y="142" font-size="15" text-anchor="middle" fill="#34d399">meia</text><circle cx="250" cy="96" r="22" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="250" y="101" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">v3</text><text x="250" y="142" font-size="15" text-anchor="middle" fill="#fb8b8b">peso</text><circle cx="350" cy="96" r="22" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="350" y="101" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">v4</text><text x="350" y="142" font-size="15" text-anchor="middle" fill="#6aaeff">manual</text><text x="250" y="162" font-size="15" text-anchor="middle" fill="#fb8b8b">incompleta</text><path d="M50 40V62" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M50 70L44 60L56 60z" fill="#a9b7c6"/><text x="50" y="32" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">no ar hoje</text><path d="M350 40V62" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M350 70L344 60L356 60z" fill="#a9b7c6"/><text x="340" y="32" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">liberar aqui</text><path d="M122 184V194H378V184" fill="none" stroke="#facc15" stroke-width="3"/><text x="250" y="218" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">tudo isto embarca junto</text></svg>
```

Disso sai a regra que a Balsas do Una passou a seguir. Quem junta declara três coisas: *isto precisa ser liberado?*, *quem é dona ou dono?*, *depende de quê?* Quem libera lê a carga e procura cada pessoa. A lista não depende de memória: é o comando acima.

Para que a mudança incompleta da Luzia não assuste ninguém, ela entra **desligada**. Assim ela pode viajar no convés sem aparecer para quem compra passagem. [aula:trunk] trata do custo dessas chaves.

## A trava que impede voltar no tempo
Duas liberações podem se cruzar. A trava compara a versão pedida com a que está no ar: só aceita uma que **contenha** a do ar.

```shell rodar
git init -q -b principal balsas && cd balsas
for n in 1 2 3; do
  echo "$n" > v.txt; git add .
  git commit -q -m "versao $n"; git tag "v$n"
done
git tag no-ar v1
liberar() {
  if git merge-base --is-ancestor no-ar "$1"; then
    git tag -f no-ar "$1" > /dev/null; echo "$1: no ar"
  else
    echo "$1: recusada, e mais velha que a do ar"
  fi
}
liberar v3
liberar v2
```

A opção `--is-ancestor` responde com o código de saída: zero se o primeiro commit é ancestral do segundo, um se não é, e outro valor se houve erro [@gitmb]. Preste atenção ao terceiro caso. Um script que trata todo valor diferente de zero como "não" está seguro aqui, porque recusar é o lado prudente. Se a pergunta fosse invertida, o erro viraria um "sim".

## Publicar a definição não carrega o dado
Na semana seguinte, a tela de lotação foi ao ar. Neide abriu e leu zero veículos em todas as travessias. A tabela existia. Ninguém a tinha enchido.

```sql rodar
create table passe (travessia text, veiculos int);
insert into passe values ('07h', 12), ('07h', 9), ('08h', 15);
create table lotacao (travessia text, total int);
select 'depois de publicar' as momento, count(*) as linhas from lotacao;
insert into lotacao
  select travessia, sum(veiculos) from passe group by travessia;
select 'depois do trabalho rodar' as momento, count(*) as linhas
from lotacao;
select * from lotacao order by travessia;
```

São dois relógios. A esteira publica a **definição**: tabela, consulta, agenda do trabalho. O dado muda quando o **trabalho roda**, e isso pode ser de madrugada. Entre um e outro, a tela mostra um vazio que parece resposta.

Três cuidados cabem em qualquer sistema com dado derivado. A tela diz "sem carga desde" em vez de zero. O plano da liberação inclui rodar o trabalho uma vez. E a frase "terminou" só é dita depois que alguém contou linhas.

**Uma fonte nova dá três voltas.** Primeiro ela entra no ensaio, com dado de mentira. Depois entra na produção, e o dado real começa a chegar. Só então o cálculo que a usa pode ser liberado, porque antes não haveria o que calcular. Quem promete "uma liberação" para uma fonte nova promete a data errada duas vezes.

# linhas
## O que a trava garante, com prova
::: teorema Nenhuma mudança sai do ar sem alguém pedir
Se toda liberação aceita põe no ar uma versão que contém a versão atual, então toda mudança que já esteve no ar continua contida em todas as versões seguintes.
:::
::: demonstracao
Escreva $a \preceq b$ quando $a$ é ancestral de $b$ ou é o próprio $b$. Essa relação é transitiva: um caminho de $a$ até $b$ seguido de um caminho de $b$ até $c$ é um caminho de $a$ até $c$.
Sejam $v_0, v_1, \dots, v_m$ as versões postas no ar, nessa ordem. A trava garante $v_{i} \preceq v_{i+1}$ para todo $i$. Se a mudança $x$ está em $v_i$, então $x \preceq v_i$. Por transitividade, $x \preceq v_j$ para todo $j \ge i$.
:::

O teorema fala de **conter**, e não de **valer**. Uma mudança desfeita por outra continua na história, e o seu efeito não está mais lá. É assim que se volta atrás sem quebrar a trava: juntando o contrário.

A prova também mostra o que não pode ser trocado. Comparar por **hora de chegada** parece igual e não é. A documentação do GitLab descreve a sua proteção contra liberações velhas e avisa: a idade é medida pelo início do trabalho, e não pelo commit. Uma versão mais nova pode ser barrada em alguns casos [@glsafety]. O horário ordena execuções. Quem ordena versões é a ancestralidade.

## A trava e a fila, no arquivo da esteira
Este trecho usa a sintaxe do GitHub Actions. Ele serve para leitura e não foi executado aqui.

```yaml
on:
  push:
    branches: [principal]
jobs:
  testar:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: ./testar.sh
  ensaio:
    needs: testar
    runs-on: ubuntu-latest
    environment: ensaio
    steps:
      - uses: actions/checkout@v4
      - run: ./publicar.sh ensaio
  producao:
    needs: ensaio
    runs-on: ubuntu-latest
    environment: producao
    concurrency:
      group: producao
      cancel-in-progress: false
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - run: ./trava.sh "$GITHUB_SHA"
      - run: ./publicar.sh producao
```

`environment: producao` é onde mora o segundo clique. O ambiente pode exigir revisão: até seis pessoas ou times na lista, e a aprovação de uma já libera. Há uma opção para impedir que quem iniciou aprove a própria liberação. Por padrão, quem administra o repositório pode passar por cima das regras, e isso também se desliga [@ghenv].

`concurrency` deixa uma liberação por vez. O comportamento padrão merece atenção: quando já há uma em andamento e outra esperando, uma terceira que chega **cancela a que esperava** e toma o lugar dela [@ghconc]. A documentação diz também que a ordem não é garantida [@ghconc]. Portanto, esse grupo evita duas publicações ao mesmo tempo e não substitui a trava de ancestralidade. São duas proteções, para dois acidentes.

`fetch-depth: 0` traz a história inteira. Sem ela, a trava não tem como procurar ancestrais.

Decisões assim cabem melhor em um script que roda na sua máquina do que no arquivo de configuração. O motivo está em [aula:semlogicayaml].

## O preço da trava: a corrida contra a próxima junção
A trava tem um efeito que ninguém pediu. Se a equipe só libera a versão mais nova, e alguém precisa conferi-la antes, cada junção nova joga fora a conferência em andamento.

::: teorema Quanto tempo leva até conseguir liberar
As junções chegam ao acaso, $\lambda$ por hora, de forma independente (processo de Poisson). Conferir uma versão leva $A$ horas. Cada junção obriga a recomeçar a conferência. O tempo médio até terminar uma conferência inteira é
$$ E[T] = \frac{e^{\lambda A} - 1}{\lambda} $$
:::
::: demonstracao
Comece uma conferência. O tempo $X$ até a próxima junção é exponencial de taxa $\lambda$. Se $X \ge A$, ela termina em $A$. Se $X < A$, gastou-se $X$, e tudo recomeça igual, porque o processo não tem memória. Logo
$$ E[T] = A\,e^{-\lambda A} + \int_0^A \left(x + E[T]\right)\lambda e^{-\lambda x}\,dx $$
A parte com $x$ vale $\dfrac{1 - e^{-\lambda A}}{\lambda} - A e^{-\lambda A}$. A parte com $E[T]$ vale $E[T]\,(1 - e^{-\lambda A})$. Some: o termo $A e^{-\lambda A}$ se cancela, e sobra $E[T]\,e^{-\lambda A} = \dfrac{1 - e^{-\lambda A}}{\lambda}$. Multiplique por $e^{\lambda A}$.
:::

```python rodar
import math
import random


def simula(por_hora, minutos, vezes, semente):
    sorte = random.Random(semente)
    prazo, soma = minutos / 60, 0.0
    for _ in range(vezes):
        while True:
            folga = sorte.expovariate(por_hora)
            if folga >= prazo:
                soma += prazo
                break
            soma += folga
    return 60 * soma / vezes


def conta(por_hora, minutos):
    a = por_hora * minutos / 60
    return 60 * (math.exp(a) - 1) / por_hora


for por_hora, minutos in [(1, 20), (3, 20), (3, 60)]:
    feita = simula(por_hora, minutos, 20_000, 7)
    previsto = conta(por_hora, minutos)
    print(
        f"{por_hora} por hora, conferir leva {minutos} min:",
        f"conta {previsto:.0f}, simulado {feita:.0f}",
    )
```

```svg alt="Três curvas de espera até liberar conforme o tempo de conferência. Com 3 junções por hora, conferir em 60 minutos leva a mais de 380 minutos de espera" legenda="Cada curva é um ritmo de junção. À esquerda, as três quase se tocam. À direita, a conferência lenta perde a corrida para a próxima junção."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><path d="M52 26V226H314" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M52 178H314" stroke="#26323f" stroke-width="1"/><text x="46" y="183.5" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><path d="M52 131H314" stroke="#26323f" stroke-width="1"/><text x="46" y="136.0" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><path d="M52 84H314" stroke="#26323f" stroke-width="1"/><text x="46" y="88.5" font-size="15" text-anchor="end" fill="#a9b7c6">300</text><path d="M52 36H314" stroke="#26323f" stroke-width="1"/><text x="46" y="41.0" font-size="15" text-anchor="end" fill="#a9b7c6">400</text><text x="139.33333333333331" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="226.66666666666666" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">40</text><text x="314.0" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><polyline points="52.0,226.0 65.1,224.5 78.2,222.7 91.3,220.6 104.4,218.2 117.5,215.4 130.6,212.1 143.7,208.4 156.8,204.0 169.9,198.9 183.0,192.9 196.1,186.0 209.2,178.0 222.3,168.7 235.4,157.9 248.5,145.4 261.6,130.8 274.7,113.8 287.8,94.1 300.9,71.3 314.0,44.7" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="320" y="50" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">3 por hora</text><polyline points="52.0,226.0 65.1,224.5 78.2,222.8 91.3,221.0 104.4,219.0 117.5,216.8 130.6,214.3 143.7,211.6 156.8,208.5 169.9,205.2 183.0,201.5 196.1,197.4 209.2,192.9 222.3,188.0 235.4,182.5 248.5,176.4 261.6,169.7 274.7,162.2 287.8,154.0 300.9,145.0 314.0,135.0" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="320" y="140" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">2 por hora</text><polyline points="52.0,226.0 65.1,224.5 78.2,223.0 91.3,221.4 104.4,219.7 117.5,217.9 130.6,216.0 143.7,214.1 156.8,212.0 169.9,209.8 183.0,207.5 196.1,205.1 209.2,202.6 222.3,199.9 235.4,197.1 248.5,194.2 261.6,191.1 274.7,187.8 287.8,184.4 300.9,180.8 314.0,177.0" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="2 5"/><text x="320" y="183" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">1 por hora</text><text x="190" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">minutos para conferir a versão</text><text x="60" y="18" font-size="15" text-anchor="start" fill="#e6edf3">minutos até liberar</text></svg>
```

Com uma junção por hora, a trava quase não custa: 20 minutos viram 24. Com três por hora e uma conferência de uma hora, a espera média passa de **seis horas**. Ninguém errou, e a equipe conclui que "a esteira não deixa liberar".

A fórmula mostra as saídas, e nenhuma delas é desligar a trava.

**Diminua $A$.** O expoente é o produto. Metade da conferência, no caso pior, leva a espera de 382 para 70 minutos.

**Diminua $\lambda$ tirando o que não precisa ser liberado.** Se 40% das junções só mexem em documento e deixam de contar, o ritmo cai de 3 para 1,8. Com 30 minutos de conferência, a espera cai de 70 para 49.

**Congele a candidata, e não a linha.** Escolha uma versão, confira essa e libere essa, enquanto as outras continuam a entrar. A trava aceita, porque a candidata contém a que está no ar. O tempo volta a ser $A$. O que se perde: a candidata sai sem as mudanças da última hora, e elas esperam a próxima.

**Separe o que pode ir sozinho.** Um sistema com seis junções por hora e meia hora de conferência espera, em média, 191 minutos. Dividido em três partes com esteiras próprias, cada uma recebe duas por hora e espera 51. O ganho é real se as partes puderem mesmo ir ao ar sem combinar com as outras. Shahin e colegas ouviram 21 profissionais e questionaram outros 91: um sistema inteiro em um bloco e a entrega contínua não se excluem, e o bloco dificulta autonomia do time, retorno rápido e automação. A alternativa que apareceu foram unidades pequenas e independentes na hora de publicar [@shahin2018, p. 2].

Aqui está o sentido de uma frase útil: **o seu teste dura dias; a sua vez na fila dura minutos**. A mudança da Luzia ficou três dias em observação no ensaio, enquanto outras seis passaram. Como a sequência só cresce, o ensaio de hoje ainda contém a mudança dela. Ninguém precisou parar.

## Que tamanho de lote o custo fixo pede
A primeira passada disse que lote pequeno é melhor. A conta diz **quanto** menor, e o que precisa mudar antes.

Cada liberação custa $F$ minutos de gente, qualquer que seja o tamanho: avisar, ler a carga, acompanhar, conferir. As mudanças chegam a $\lambda$ por hora. Uma mudança pronta e parada custa $c$ minutos por hora de espera, em memória que se perde e em benefício que não chega. Se você libera a cada $T$ horas, a espera média de uma mudança é $T/2$.
$$ C(T) = \frac{F}{T} + \frac{c\,\lambda\,T}{2} \qquad\Longrightarrow\qquad T^{*} = \sqrt{\frac{2F}{c\,\lambda}} $$

O mínimo sai de igualar a derivada a zero: $-F/T^2 + c\lambda/2 = 0$. Com $F = 60$, $c = 2$ e $\lambda = 1$, valores inventados, $T^{*}$ é 7,7 horas: uma liberação por dia. Para liberar a cada duas horas sem prejuízo, $F$ precisa cair de 60 para 4 minutos.

Duas leituras. **Quem manda liberar mais vezes sem baixar $F$ aumenta o custo total.** É a versão em conta do que o DORA diz sobre custo fixo e lote. E o intervalo cresce com a **raiz** de $F$: cortar o custo doze vezes encurta o intervalo ideal 3,5 vezes. O modelo deixa de fora o risco do lote grande, que empurra $T^{*}$ para baixo ainda mais.

## Tirar o documento do caminho, com cuidado
O filtro por pasta tem uma armadilha. No GitHub, quando um fluxo inteiro é pulado por filtro de caminho, a verificação exigida por ele fica **pendente** e impede a junção. Quando só um trabalho é pulado por condição, ela conta como sucesso [@ghchecks]. O mesmo desejo, "não rode isto para documento", trava em um desenho e libera no outro.

Separe por **pasta**, e não por extensão. Um arquivo `.md` pode ser manual, e pode ser o texto que aparece na tela de compra. Se a pasta `manual/` não entra no pacote publicado, a regra é segura, e um teste pode conferir isso a cada junção.

## Consertar para a frente ou voltar
"Se der errado, a gente volta" é uma promessa sobre dados, e não sobre código.

::: definicao Volta segura
Voltar da versão $n+1$ para a $n$ é seguro quando o código da $n$ consegue ler tudo o que a $n+1$ gravou.
:::

Martin Kleppmann dá nome às duas direções. Código novo que lê dado velho tem *compatibilidade para trás*. Código velho que lê dado novo tem *compatibilidade para a frente*, a mais difícil das duas [@kleppmann2017, p. 112]. A volta precisa da segunda. Uma implantação gradual também, porque durante alguns minutos as duas versões escrevem e leem o mesmo banco [@kleppmann2017, p. 129].

O caminho seguro divide a mudança em passos. A técnica se chama *mudança em paralelo*, ou expandir e contrair: primeiro aceitar as duas formas, depois migrar quem usa, por fim remover a antiga [@sato2014]. O programa aplica isso à troca do campo `peso` por `peso_kg`. Cada passo diz o que grava e o que lê.

```python rodar
passos = [
    ("1 hoje", {"peso"}, {"peso"}),
    ("2 grava os dois", {"peso", "peso_kg"}, {"peso"}),
    ("3 lê o novo", {"peso", "peso_kg"}, {"peso_kg"}),
    ("4 para de gravar o velho", {"peso_kg"}, {"peso_kg"}),
]
for antes, agora in zip(passos, passos[1:]):
    falta = antes[2] - agora[1]
    resposta = f"não, falta {falta.pop()}" if falta else "sim"
    print(f"{agora[0]} -> voltar um passo? {resposta}")
antes, agora = passos[0], passos[3]
direto = "não" if antes[2] - agora[1] else "sim"
print("direto do 1 ao 4 -> voltar?", direto)
```

Quatro liberações pequenas, cada uma com volta. Uma liberação grande, sem volta. O programa supõe que os registros antigos foram preenchidos com o campo novo antes do passo 3; se não foram, o passo 3 falha para a frente.

A pesquisa registra o mesmo desacordo que se ouve nos corredores. O levantamento de Leonardo Leite, Carla Rocha, Fabio Kon, Dejan Milojicic e Paulo Meirelles observa que voltar versão costuma ser tratado como prática de DevOps, que com integrações complexas ou evolução de banco isso fica complicado, e que parte dos profissionais prefere chaves ou conserto da causa [@leite2019, p. 22, 31].

Na prática da autora, a maior parte dos problemas se conserta **para a frente**, com uma mudança pequena que segue a esteira inteira. Isso só é prudente se a esteira for rápida. Com três horas do conserto até o ar, a volta precisa estar ensaiada.

## Duas perguntas, uma resposta cada
Quem vai apertar o botão não quer vinte luzes. Quer saber: *posso juntar? posso liberar?* E o motivo. A função abaixo responde à segunda.

```python rodar
def posso_liberar(leitura):
    if leitura is None:
        return "não sei: a leitura falhou, tente de novo"
    if not leitura["contem_a_do_ar"]:
        return "não: já há versão mais nova no ar"
    if leitura["ensaio"] != "verde":
        return f"espere: ensaio {leitura['ensaio']}"
    abertas = [
        dona for dona, situacao in leitura["carga"].items() if situacao == "incompleta e ligada"
    ]
    if abertas:
        return "pergunte a " + " e ".join(abertas)
    return "sim, e leva junto: " + ", ".join(leitura["carga"])


base = {"contem_a_do_ar": True, "ensaio": "verde"}
casos = [
    base | {"carga": {"Davi": "pronta", "Neide": "pronta"}},
    base | {"carga": {"Davi": "pronta", "Luzia": "incompleta e ligada"}},
    base | {"ensaio": "rodando", "carga": {}},
    None,
]
for caso in casos:
    print(posso_liberar(caso))
```

A última linha é a mais importante. Quando a leitura falha, a resposta é "não sei", e nunca "sim". Um painel que mostra o último verde conhecido depois de perder a conexão mente no pior momento. A tela inteira pode ter um segundo defeito: ficar velha. Por isso toda resposta traz a hora da leitura.

# quebre
## Caso: a noite em que a trava funcionou
Quinta-feira, na Balsas do Una. O caso é fictício.

**10h.** Davi junta a meia passagem. O ensaio fica verde em vinte minutos. Ele combina com Iracema liberar às 21h, depois da última balsa.

**16h40.** Neide pede a correção de uma frase no manual do píer. Luzia faz a mudança e junta. Não avisa ninguém: é um texto.

**21h05.** Davi aperta liberar. A trava recusa a versão dele e mostra que só a mais nova pode ir. A mais nova tem o nome da Luzia. Ela não atende. Davi não sabe se a versão traz mais alguma coisa e decide não arriscar.

**Sexta, 6h.** Os cartazes anunciam meia passagem. O caixa cobra inteira.

Cada pessoa fez o seu passo certo. A trava também: ela existe para isso. O que faltava era **entre** os passos.

| Saída | O que ganha | O que custa |
|---|---|---|
| Combinar regras: declarar se precisa liberar, dizer quem é dona, olhar a fila antes | começa amanhã, sem código | depende de disciplina; combinado de corredor não aparece na tela |
| Fazer a trava ignorar mudança só da pasta `manual/` | acaba com este caso para sempre | mais uma regra para testar; o filtro errado deixa passar o que importa |
| Proibir juntar enquanto há liberação pendente | nenhum cruzamento | para o trabalho de todo mundo por causa de uma pessoa |
| Liberar uma por uma, na ordem | cada mudança tem o seu momento | o ar fica cada vez mais atrás; a fila de aprovações cresce |

A equipe escolheu a primeira no dia seguinte e a segunda na semana seguinte, com teste. Recusou a terceira porque trocava um atraso raro por um diário. Recusou a quarta porque ela apaga a informação que o ensaio dá: verde é da **soma**, e não de cada parte. Alguém sugeriu levar o manual para outro repositório. Também foi recusado: longe do código, o texto envelhece sozinho.

**O que se perdeu:** uma manhã de tarifa errada, devolvida no balcão a quem pediu. **O que se aprendeu:** liberar é um trabalho com dona, e não um botão que sobra para o último.

## O quadro "se der errado"
Escreva este quadro antes da primeira liberação e deixe-o ao lado do botão. Cada linha diz quem fica parado, porque é isso que decide a pressa.

| O que houve | Quem fica parado | O que fazer |
|---|---|---|
| teste vermelho no seu ramo | você | conserte com calma; ninguém depende disso ainda |
| linha principal vermelha | todo o time | desfaça a última mudança primeiro e investigue depois |
| ensaio vermelho por falha do ambiente | quem quer liberar | rode de novo **uma** vez e registre; na segunda, é defeito até prova em contrário |
| a trava recusou a sua versão | você | veja a carga da mais nova, fale com as donas, libere a mais nova |
| liberou, e a tela está vazia | quem usa aquela tela | o trabalho já rodou? conte linhas antes de mexer no código |
| liberou, e deu erro para quem viaja | clientes | desligue a chave, se houver; senão, conserto pequeno para a frente, ou volta ensaiada |
| liberou o trabalho incompleto de outra pessoa | a dona e quem usa | avise a dona na hora; desligar vem antes de discutir |

A segunda linha segue uma recomendação antiga. Fowler relata que o melhor jeito de consertar a linha principal costuma ser desfazer a última mudança, para o time seguir enquanto a causa é estudada à parte [@fowlerci].

## Mensagens prontas
Combinado de corredor não aparece na tela. Cinco mensagens curtas, sempre no mesmo canal, resolvem a maior parte dos cruzamentos.

- **Vou juntar.** "Vou juntar a meia passagem. Precisa ser liberada hoje às 21h. Dona: Davi. Depende de nada."
- **A fila está livre.** "A linha principal está verde e não há liberação marcada até as 21h."
- **Comecei a liberar.** "Liberando a versão 8f2. Vai junto: peso do veículo, desligado (Luzia); manual (Neide)."
- **Terminou.** "No ar às 21h12. Conferi: uma meia passagem comprada e 214 linhas na lotação."
- **Posso passar?** "Tenho um conserto que para o caixa 2. Posso ir antes da meia passagem? São 15 minutos."

Existe evidência para mensagem padronizada, vinda de outro ofício, e ela tem dois lados. Em nove hospitais, um programa de passagem de plantão com roteiro, treino e observação foi seguido por queda de 23% nos erros médicos, em 10.740 internações, sem alongar a conversa [@starmer2014]. Em Ontário, 101 hospitais adotaram uma lista de verificação cirúrgica por política geral, e a mortalidade não mudou de forma significativa [@urbach2014]. Os dois estudos comparam antes e depois. A leitura da aula, e não dos estudos: um roteiro com treino e gente observando não é a mesma intervenção que um formulário obrigatório. As cinco mensagens ajudam enquanto alguém as lê.

## O que a pesquisa sustenta, e o que não
**A entrega rápida não apareceu sozinha.** João Helis Bernardo, Daniel Alencar da Costa, Uirá Kulesza e Christoph Treude compararam 87 projetos do GitHub antes e depois de adotar um serviço de integração contínua, com 162.653 pedidos de mudança. Em 72 deles houve diferença estatística no tempo até a entrega. Desses, 37, ou 51,3%, ficaram mais rápidos: quase cara ou coroa, e com efeito mediano pequeno [@bernardo2023, p. 13]. Uma parte da explicação é o sucesso: a mediana de pedidos por versão subiu de 15,3 para 42,6 [@bernardo2023, p. 13]. O ganho que os autores destacam é outro, decidir melhor sobre cada mudança [@bernardo2023, p. 1]. São projetos abertos e um serviço de testes, não equipes que juntam todo dia. O estudo é um aviso contra comprar a ferramenta e esperar o efeito da prática.

**Parar no segundo clique é uma escolha comum.** Pesquisadores finlandeses entrevistaram 15 empresas. Nenhuma tinha uma esteira toda automática até o ar, elas podiam mais do que faziam, e em muitos casos tinham escolhido não ir até o fim [@leppanen2015]. Os motivos incluíam restrição do setor, desejo de clientes e confiança da equipe.

**Mais frequência não piorou a qualidade, em um lugar.** Em um estudo da própria Facebook, com sete anos de dados, a versão Android passou de uma publicação a cada oito semanas para uma por semana, sem efeito direto na produtividade ou na qualidade. Os autores atribuem isso à automação que o ritmo forçou [@rossi2016]. É uma empresa enorme que estuda a si mesma.

**Aprovação de fora e segurança.** O DORA relata que processos pesados de aprovação externa pioram o desempenho de entrega e que não achou evidência de que reduzam falhas [@doraappr]. São questionários e associações. A frase correta é "não encontramos o benefício", e não "está provado que não existe".

**Um retrato brasileiro.** Emanuel Galhardo de Oliveira estudou uma grande instituição financeira e mediu, em média, 16,2 implantações por mês, 9 dias até a mudança chegar ao ar e 30,6% de falhas [@oliveira2025, p. 88]. A esteira existia. Uma das pessoas entrevistadas contou que um *deploy* sem complicação ainda esperava semanas por aprovação [@oliveira2025, p. 87]. O gargalo tinha mudado de lugar: saiu da máquina e foi para a decisão.

## Sexta, 17h: o diretor quer no ar agora
Tomé, diretor comercial, chega à mesa de Iracema. "A rádio vai anunciar a meia passagem às 18h. Libera."

A carga tem três mudanças. A do Davi está pronta. A do manual também. A de peso, da Luzia, está **ligada** por engano: ela percebeu às 16h50 e ainda não contou. A tela de embarque pode recusar carros pesados sem motivo.

**Os interesses, ditos com generosidade.** Tomé prometeu isso ao conselho e já houve cobrança errada naquela manhã; o prazo dele é real. Davi quer que o seu trabalho pare de ser "aquele que não saiu". Luzia teme virar a culpada de um atraso que tem dono em outra sala. Quem está de plantão no fim de semana é ela, pela terceira vez seguida, porque é quem sabe resolver. Iracema quer dizer sim a um diretor sem entregar a conta à equipe.

**A má notícia chegou tarde, e isso tem explicação.** Sidney Rosen e Abraham Tesser mostraram em 1970 que as pessoas transmitem menos uma informação ruim do que uma boa, mesmo sem relação anterior com quem recebe e sem prêmio ou castigo previsto [@rosen1970]. O silêncio de Luzia não prova descaso. Amy Edmondson estudou 16 equipes de cirurgia que aprendiam uma técnica nova. Falar com facilidade e ter quem lidera reduzindo o peso da hierarquia estavam associados a adotar a técnica com sucesso [@edmondson2003]. São equipes de cirurgia e uma associação; não é receita. Mas diz onde olhar: na primeira reação de quem ouve.

Luzia fala às 17h10. Iracema responde: "Obrigada por dizer agora. Temos cinquenta minutos."

| Resposta possível | O que preserva | O que se perde |
|---|---|---|
| Desligar o peso com uma mudança pequena, passar pela esteira e liberar às 17h50 | as duas promessas | se algo falhar, falha com a rádio no ar e a equipe indo embora |
| Não liberar; o balcão dá meia passagem à mão, com um vale numerado, até segunda | o fim de semana e o sistema | trabalho no balcão, erro de troco, e Tomé explica a rádio |
| Liberar como está e torcer | a hora prometida | carros recusados no sábado, e quem atende é Luzia |

As duas primeiras são defensáveis. A escolha depende de três números que Iracema precisa ter: quanto a esteira leva (22 minutos, aqui), se há volta ensaiada (há, a chave) e quem atende depois das 18h. Ela escolhe a primeira, com uma condição dita em voz alta: "Se às 17h45 não estiver verde, vale o balcão. Tomé, você avisa a rádio nesse caso?" Ele aceita, porque agora sabe o que está comprando.

A terceira perde em qualquer conta. Ainda assim, ela costuma ser escolhida em silêncio quando ninguém diz o risco a quem decide.

**O plantão também entra na conversa.** Quem marca a hora da liberação divide o custo dela. A Balsas do Una passou a escrever, junto de cada liberação de sexta, quem fica de sobreaviso; a escala roda, e quem pediu a hora fica disponível para decidir. Jornada, sobreaviso e pagamento seguem a lei e o contrato: isso é conversa com a área de pessoas, e não favor entre colegas. E a sabedoria que só Luzia tem vira roteiro escrito, para ela poder folgar.

**Um degrau acima.** Quem é principal ou diretora lê a mesma cena e não pergunta "quem ligou a chave?". Pergunta por que a promessa saiu para a rádio antes de alguém consultar a carga, e muda o caminho da promessa.

# agora
::: exercicio Quatro frases, quatro estados
Diga o que cada frase permite afirmar e o que não: (a) "está na linha principal"; (b) "verde no ensaio"; (c) "liberada, com a chave desligada"; (d) "publicamos a tabela nova".
:::
::: solucao
(a) Passou nos testes com tudo o que já entrou; ninguém usa ainda. (b) Abriu em um ambiente parecido; nada diz sobre volume, dado real ou permissões do ar. (c) Está instalada na produção; o comportamento é o antigo. (d) A definição existe; pode haver zero linhas até o trabalho rodar.
:::

::: exercicio A conta da corrida
Juntam-se quatro mudanças por hora, ao acaso. Conferir uma versão leva 45 minutos, e só a mais nova pode ser liberada. (a) Qual é a espera média? (b) Duas propostas: contratar uma máquina que baixa a conferência para 30 minutos, ou tirar da conta as mudanças só de manual, que são metade. Qual ajuda mais? (c) Existe uma saída que não depende de nenhuma das duas?
:::
::: solucao
(a) $\lambda A = 3$ e $E[T] = (e^3 - 1)/4 = 4{,}77$ horas. (b) Com 30 minutos, $\lambda A = 2$ e $E[T] = (e^2-1)/4 = 1{,}60$ hora. Com metade das junções, $\lambda = 2$, $\lambda A = 1{,}5$ e $E[T] = (e^{1{,}5} - 1)/2 = 1{,}74$ hora. A máquina ajuda um pouco mais; o filtro talvez saia de graça. (c) Congelar a candidata: a espera volta a 45 minutos, e as três mudanças que chegam nesse tempo, em média, ficam para a próxima.
*Critério:* quem notou que as junções reais vêm em rajadas, e não ao acaso, merece ponto extra. A rajada piora a manhã e alivia a noite.
:::

::: exercicio Ache o passo falso
"Liberamos sempre a versão que chegou por último ao servidor. Logo, nunca tiramos do ar uma mudança que já esteve lá." Dê um contraexemplo com duas versões.
:::
::: solucao
A versão 2 contém a 1. Alguém manda rodar de novo a esteira da versão 1, que ficou parada. A execução dela começa depois da execução da 2 e "chegou por último". Liberada, ela tira do ar a mudança que só a 2 tinha. O passo falso é trocar a ordem de ancestralidade pela ordem de chegada.
:::

::: exercicio Um plano para a troca de campo
O cadastro grava `cpf` como número e vai passar a texto. O sistema fica no ar durante a troca, com duas versões ao mesmo tempo por alguns minutos. Escreva os passos, diga em qual deles a volta deixa de ser segura e como adiar esse momento.
:::
::: solucao
1. Criar `cpf_texto` e gravar os dois. 2. Preencher os registros antigos, com os zeros à esquerda, e contar os que faltam até dar zero. 3. Ler do novo, ainda gravando os dois. 4. Parar de gravar o velho. 5. Remover o velho.
A volta de um passo é segura até o 4. Depois de um tempo gravando só o novo, voltar ao passo 2 perde: o campo velho está vazio nos registros recentes. O passo 5 não tem volta sem cópia. Adie o 4 e o 5 até que ninguém queira voltar ao 2, e escreva essa data. *Critério:* a resposta que junta 1 e 3 na mesma liberação erra, porque a versão velha em execução ainda grava só o campo velho.
:::

::: exercicio Escreva a resposta de Iracema
É sexta, 17h. O diretor pede uma liberação que leva junto o trabalho incompleto de uma colega. Escreva até 90 palavras, para ele, por mensagem.
:::
::: solucao
Uma versão possível: "Tomé, dá para ter a meia passagem às 18h com uma condição. A versão leva também uma mudança que precisa ser desligada antes. O conserto passa pela esteira em 22 minutos. Se às 17h45 não estiver verde, o balcão dá meia passagem com vale até segunda, e você avisa a rádio. Prefere tentar agora, ou já seguir com o vale? Preciso da sua resposta até 17h15."
*Critérios:* a resposta à pergunta dele vem primeiro; há dois caminhos com o custo de cada um; há hora limite e quem faz o quê; nenhum nome de culpada; nenhuma sigla. Perde pontos quem escreve "vamos tentar" sem dizer o que acontece se falhar.
:::

## Um estudo pequeno, com os seus próprios registros
**Pergunta.** Na sua equipe, quanto do tempo entre juntar e liberar é máquina, e quanto é espera por gente?

**Método.** Para cada liberação de um trimestre, anote quatro horas: junção, ensaio verde, primeira tentativa de liberar, no ar. Conte também quantas tentativas foram recusadas pela trava e quantas mudanças foram junto. Calcule mediana e percentil 90 de cada trecho.

**Compare com o modelo.** Estime $\lambda$ e $A$, use a fórmula da corrida e veja se a espera medida é maior.

**Ameaças.** As junções vêm em rajadas; a fórmula supõe acaso. Liberações difíceis podem ter ficado fora do registro. Publique por etapa, nunca por pessoa: medida de fluxo vira vigilância com facilidade, e [aula:dora] mostra o que se perde.

# lembrar
## Discussões que continuam
::: debate Tirar ou manter o segundo clique?
A favor de tirar: o clique vira fila, a fila cria lote, e o lote aumenta o risco que o clique deveria reduzir. O DORA descreve esse círculo quando comenta aprovações pesadas [@doraappr]. A favor de manter: nem toda mudança se desfaz, e há efeito que nenhum teste vê, como anunciar no rádio uma tarifa que ainda não vale.
As duas posições concordam mais do que parece. O clique que só repete o que a máquina já verificou deve sair. O que decide **quando** e **com quem avisado** é trabalho de verdade, e merece alguém com tempo para ler a carga.
:::

::: debate Voltar ou consertar para a frente?
Quem defende a volta lembra que ela não exige entender a causa. Quem defende o conserto lembra que os dados já mudaram. Na literatura reunida por Leite e colegas, a questão aparece como tensão, e não como consenso [@leite2019, p. 31]. O critério desta aula: sem volta segura provada para esta versão, ela não é um plano, é uma esperança.
:::

::: aberto O que a esteira faz com quem trabalha nela
A revisão de Shahin e colegas encontrou seis estudos que relatam mais pressão e carga para o time [@shahin2017, p. 15]. O DORA relata o contrário, menos esgotamento onde há entrega contínua [@doracd]. Os dois podem estar certos em condições diferentes: quem controla o ritmo, quem atende de madrugada, há quanto tempo a mudança começou. *Como investigar:* acompanhar equipes antes, durante e dois anos depois, com escala de plantão e horas fora do horário, além de questionário. *Ameaça:* as equipes que sofrem mais são as que saem do estudo.
:::

::: aberto Medir quanto o ensaio se parece com o ar
A conta do verde depende da fração de defeitos que o ensaio não tem como mostrar. Não encontramos, nesta busca, um modo consolidado de medi-la. *Como investigar:* classificar um ano de problemas no ar pela pergunta "o ensaio poderia ter mostrado isto?", com duas pessoas classificando sem conversar.
:::

## Para a segunda-feira
1. Rode o comando da carga e leia a lista em voz alta com o time. Alguém se surpreendeu?
2. Pergunte quem é dona da próxima liberação. Se a resposta for "quem estiver livre", você achou o primeiro conserto.
3. Desligue a conexão do painel e veja se ele diz "não sei".
4. Escreva o quadro "se der errado" com três linhas. Complete depois de cada susto.
5. Escolha uma mudança recente e responda: dava para voltar? Como você sabe?

## O que levar para uma entrevista
Se perguntarem a diferença entre entrega e implantação contínua, não pare na definição. Diga quem decide em cada uma, o que uma liberação leva junto e por que a trava compara ancestralidade, e não horário. Conte uma vez em que o verde enganou. Depois diga o limite: a rapidez da máquina não encurta uma decisão que ninguém sabe de quem é.
