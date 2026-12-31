# ideia
## Um ramo separa os arquivos, e também separa as pessoas
A Linha Miramar é um trem de subúrbio inventado, com 22 estações e um balcão de Achados e Perdidos. Tudo o que alguém esquece no banco vai para lá: guarda-chuva, mochila, dentadura, violão. Cinco pessoas cuidam do sistema que registra os objetos e procura os donos.

| Quem | O que faz | O que mais teme |
|---|---|---|
| **Jovelina** | júnior há quatro meses | mostrar código feio |
| **Dorival** | programa há seis anos, pega o que o balcão pede | fazer trabalho que vai para o lixo |
| **Eleutério** | o mais antigo, revisa quase tudo | ser a pessoa que atrasa os outros |
| **Marlúcia** | estagiária, começou em fevereiro | perguntar o que todos já sabem |
| **Filomena** | coordena o time | saber do atraso na sexta |

Do outro lado está **Benvinda**, que atende no balcão há dezessete anos.

Em 1º de março, Jovelina recebeu a maior tarefa até então: quando um objeto combina com uma busca, mandar uma mensagem ao dono. Ela criou um ramo chamado `aviso` e trabalhou nele por dez dias. Não quebrou nada de ninguém. Também não contou a ninguém o que havia lá dentro.

O ramo fez as duas coisas. A primeira é o serviço dele. A segunda é o assunto escondido desta aula.

::: definicao Ramo, em duas leituras
**Para o Git**, um ramo é um nome que aponta para um commit e anda quando você faz outro. **Para o time**, um ramo é trabalho que existe e que os outros ainda não têm. A primeira leitura custa quase nada. A segunda fica mais cara a cada dia.
:::

## O nome é leve; o que pesa é a distância
O glossário do Git diz que o ramo é uma linha de desenvolvimento, que o commit mais recente dela é a ponta e que um nome marca essa ponta e avança com o trabalho [@gitglossary]. Repare no que a frase não diz: não fala em cópia. Criar um ramo não duplica o projeto. Você vai conferir isso na parte "Veja rodar", contando os objetos guardados antes e depois.

Daí vem uma confusão comum. Se criar é tão barato, parece que manter também é. Só que o preço de um ramo não está no nome. Está em quanto a linha principal andou sem ele, e em quanto trabalho ninguém viu.

```svg alt="Três commits em linha. A etiqueta main aponta para o segundo e a etiqueta aviso anda até o terceiro" legenda="As etiquetas são os ramos. A rosa avança quando um commit nasce; a azul fica onde estava."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">cada círculo é um commit</text><path d="M75 120L185 120" stroke="#b9c5d2" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M200 120L315 120" stroke="#b9c5d2" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="70" cy="120" r="15" fill="#1c2530" stroke="#b9c5d2" stroke-width="3"/><text x="70" y="125" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1</text><circle cx="190" cy="120" r="15" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><text x="190" y="125" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><circle cx="320" cy="120" r="15" fill="#3a1f31" stroke="#f472b6" stroke-width="3"/><text x="320" y="125" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><rect x="140" y="168" width="100" height="32" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(147 174) scale(0.833)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="173" y="190" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">main</text><path d="M190 168L190 147" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M190 138L196 149L184 149z" fill="#6aaeff"/><g class="move"><rect x="268" y="48" width="108" height="32" rx="7" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(275 54) scale(0.833)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M9 18h6a2 2 0 0 0 2 -2v-5" /><path d="M14 14l3 -3l3 3" /></g><text x="301" y="70" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">aviso</text><path d="M320 80L320 93" fill="none" stroke="#f472b6" stroke-width="2.5"/><path d="M320 102L314 91L326 91z" fill="#f472b6"/><animateTransform attributeName="transform" type="translate" dur="5s" repeatCount="indefinite" keyTimes="0;.35;.65;1" values="-130 0;0 0;0 0;-130 0"/></g><text x="200" y="232" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">commit novo: só um nome anda</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#b9c5d2">nenhum arquivo foi copiado</text></svg>
```

## O que fica com as aulas vizinhas
Quando os dois lados mudam a mesma linha, a história é [aula:conflito]. Pedir que alguém leia o ramo é [aula:pr]. Dividir um ramo grande demais é [aula:prpequeno]. Escolher o fluxo de ramos de uma equipe inteira é decisão de quem já opera o sistema, e está em [aula:trunk]. Aqui ficamos com um ramo só, o seu, da criação ao dia em que o nome é apagado.

# imagine
## O ônibus de teste tem passageiros, e o seu ramo não
A imagem do ônibus acerta em um ponto que importa: quem usa a linha de sempre não percebe o teste. Um erro no caminho novo não atrasa ninguém.

Ela engana em outro. O ônibus de teste roda na rua, com gente dentro. No primeiro dia, alguém reclama que a parada ficou longe do portão. Um ramo guardado no seu computador não tem passageiro. Você pode dar dez voltas pelo caminho errado, e a cidade inteira continua achando que não há teste nenhum.

Quem dá passageiros ao ramo é você, quando o publica. É um gesto separado de programar, e quase ninguém ensina que ele existe.

# preveja
## Prevemos que o time sabe no que estamos trabalhando
Na reunião de toda manhã, Jovelina dizia: "continuo no aviso, quase pronto". Para ela, isso informava tudo. Para os outros, não dizia se era uma mensagem de celular ou de e-mail, se já havia texto, se faltava uma hora ou uma semana.

Georgios Gousios, Margaret-Anne Storey e Alberto Bacchelli perguntaram a 645 pessoas que contribuem com projetos abertos como elas se preparam. Antes de começar, a maioria procura se alguém já fez algo parecido. Depois que o código está pronto, a maioria diz que **não** procura de novo. E, enquanto trabalham, raramente contam ao time o que pretendem mudar. Os autores chamam isso de paradoxo: cada uma acha importante saber o que se passa no projeto, e poucas gastam tempo para que os outros também saibam [@gousios2016, seções 4 e 5.1].

São pessoas de projetos abertos, que muitas vezes nem se conhecem, e contaram o que fazem em um questionário. Um time de cinco, na mesma sala, deveria ir melhor. O time de Jovelina não foi.

## Prevemos que dois ramos iguais só acontecem com gente distraída
O nome da coisa é *pull request* duplicado: duas pessoas entregam a mesma melhoria sem saber uma da outra. Um grupo liderado por Zhixing Li estudou o assunto em 26 projetos conhecidos do GitHub. Os duplicados gastam tempo de quem escreve, de quem revisa e das máquinas que testam. Aparecem mais entre pessoas com menos experiência e em tarefas que já estavam registradas, à vista de todos [@li2022]. Cleyciane Lima e Daricélio Soares, no Brasil, olharam quase 50 mil pedidos de seis projetos e também viram a inexperiência entre as características que acompanham os duplicados [@lima2022]. Desses dois estudos, lemos o resumo.

"Menos experiência" não quer dizer "mais distração". Uma leitura possível, que é desta aula: quem chegou há pouco tem mais vergonha de contar que começou, e conhece menos gente a quem perguntar. O remédio, então, não é prestar atenção. É tornar barato o ato de contar.

## O que Jovelina previu na quinta-feira
Em 4 de março, às 17h40, Dorival escreveu no canal do time: "Benvinda pediu de novo um aviso para quem perdeu objeto. Alguém está mexendo nisso? Se ninguém estiver, começo na segunda".

Jovelina leu na sexta, às 8h10. Digitou "estou, quase pronto". Olhou o próprio código, viu três funções com nomes provisórios e um teste que falhava, e pensou no que Dorival diria se pedisse para ver. Apagou a mensagem. Terminaria no fim de semana e responderia na segunda com tudo bonito.

Antes de ler a próxima parte, preveja: quem paga por essa mensagem apagada, e quanto?

# rodar
## Criar dois ramos não guardou nada novo
O programa conta quantos objetos o Git guarda antes e depois de criar dois ramos. Depois lista para onde cada nome aponta.

```shell rodar
git init -q achados && cd achados
echo "guarda-chuva preto" > itens.txt
git add . && git commit -q -m "primeiro item"
antes=$(git count-objects | cut -d' ' -f1)
git branch aviso
git branch fotos
depois=$(git count-objects | cut -d' ' -f1)
echo "objetos: $antes antes, $depois depois"
lista='%(refname:short) aponta para %(objectname:short)'
git for-each-ref --format="$lista"
echo "você está em: $(git symbolic-ref --short HEAD)"
git switch -q aviso
echo "mochila azul" >> itens.txt
git commit -q -am "segundo item"
git for-each-ref --format="$lista"
```

Três objetos antes, três depois. Os três nomes apontam para o mesmo commit. Quando um commit novo nasce em `aviso`, só esse nome anda. `HEAD` é a palavra que o Git usa para "onde você está". Quase sempre ela guarda o nome de um ramo, e é por isso que o commit sabe qual nome empurrar.

## Meça a distância com dois números
"Meu ramo está atrasado" é uma sensação. O Git dá a medida: quantos commits você tem que a `main` não tem, e quantos ela tem que você não tem.

```shell rodar
git init -q achados && cd achados
passo() {
  echo "$1" > "$1.txt"; git add .; git commit -q -m "$1"
}
conta() {
  set -- $(git rev-list --left-right --count main...aviso)
  echo "aviso: $2 à frente, $1 atrás"
}
passo base
git switch -q -c aviso; passo texto; passo horario
git switch -q main; passo etiqueta; passo busca; passo foto
conta
git switch -q aviso
git merge -q -m "traz a main para o ramo" main
conta
git switch -q main
git merge -q --ff-only aviso
conta
```

Na primeira medida, o ramo tem dois commits só dele e está três atrás. Ele então **recebe** a `main`, dentro do próprio ramo. Fica três à frente, porque a junção também é um commit, e zero atrás. Por fim, a `main` recebe o ramo sem criar nada: só avança o nome.

Guarde a ordem. Primeiro o ramo recebe a linha principal e você resolve as surpresas ali, sozinha, com os testes à mão. Só depois a linha principal recebe o ramo.

## Dez dias no escuro, dia por dia
O ramo de Jovelina, no papel, ficou assim. A coluna do meio é a segunda medida do programa.

| Dia | Commits atrás da `main` | O que aconteceu fora do ramo |
|---|---|---|
| seg, 1º | 2 | Jovelina cria o `aviso` |
| qui, 4 | 8 | Dorival pergunta no canal |
| sex, 5 | 10 | ela apaga a resposta |
| ter, 9 | 15 | Dorival termina a versão dele, em dois dias |
| qua, 10 | 18 | a versão de Dorival entra na `main` |
| sex, 12 | 23 | o balcão já usa o aviso há dois dias |

```svg alt="Jovelina fica dez dias no ramo sem publicar. Dorival pergunta no dia 4, refaz o trabalho nos dias 8 e 9 e junta no dia 10. Embaixo, os commits que faltam no ramo dela sobem de 2 a 23" legenda="Leia de cima para baixo. A seta amarela é a pergunta que ficou sem resposta. As barras são a distância até a main."
<svg viewBox="0 0 400 384" font-family="system-ui"><rect width="400" height="384" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">Jovelina</text><rect x="18" y="36" width="352" height="40" rx="9" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(26 44) scale(1)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="60" y="61" font-size="15" text-anchor="start" fill="#e6edf3">dez dias no ramo, sem publicar</text><text x="14" y="104" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Dorival</text><rect x="126" y="112" width="30" height="40" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(129 120) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><rect x="198" y="112" width="66" height="40" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(219 120) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><rect x="270" y="112" width="30" height="40" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(273 120) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 12a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M7 8a4 4 0 0 0 4 4h4" /></g><text x="141" y="172" font-size="15" text-anchor="middle" fill="#facc15">pergunta</text><text x="231" y="172" font-size="15" text-anchor="middle" fill="#6aaeff">refaz</text><text x="314" y="172" font-size="15" text-anchor="middle" fill="#34d399">entra</text><g class="move"><path d="M141 112L141 87" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M141 78L147 89L135 89z" fill="#facc15"/><animate attributeName="opacity" dur="4s" begin="-0s" repeatCount="indefinite" values="1;.45;1"/></g><text x="14" y="204" font-size="15" text-anchor="start" fill="#b9c5d2">commits que faltam no ramo dela</text><rect x="19" y="320" width="28" height="8" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="33" y="312" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><text x="33" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><rect x="55" y="312" width="28" height="16" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="69" y="304" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">4</text><text x="69" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">2</text><rect x="91" y="308" width="28" height="20" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="105" y="300" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">5</text><text x="105" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">3</text><rect x="127" y="296" width="28" height="32" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="141" y="288" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">8</text><text x="141" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">4</text><rect x="163" y="288" width="28" height="40" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="177" y="280" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">10</text><text x="177" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">5</text><rect x="199" y="276" width="28" height="52" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="213" y="268" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">13</text><text x="213" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">8</text><rect x="235" y="268" width="28" height="60" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="249" y="260" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><text x="249" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">9</text><rect x="271" y="256" width="28" height="72" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="285" y="248" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">18</text><text x="285" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">10</text><rect x="307" y="248" width="28" height="80" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="321" y="240" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">20</text><text x="321" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">11</text><rect x="343" y="236" width="28" height="92" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="357" y="228" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">23</text><text x="357" y="348" font-size="15" text-anchor="middle" fill="#b9c5d2">12</text><path d="M14 328L386 328" stroke="#b9c5d2" stroke-width="2" fill="none" stroke-linecap="round"/><text x="200" y="372" font-size="15" text-anchor="middle" fill="#b9c5d2">dias úteis de março</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="8s" begin="-0s" repeatCount="indefinite" path="M20 328L380 328"/></circle></svg>
```

Na segunda, dia 15, Jovelina abriu o pedido de revisão. Trinta e um commits. A primeira linha da resposta de Eleutério foi uma pergunta: "Você viu que isso já existe?".

## Quem tinha razão em quê
Ninguém ali agiu de má-fé, e cada um tem um pedaço da conta.

- **Dorival** perguntou antes de começar e esperou três dias. Gastou dois dias no aviso e viu o time discutir se o dele ou o dela ficaria. "Eu perguntei", ele disse. É verdade.
- **Jovelina** trabalhou dez dias em algo mais completo. O aviso dela não mandava mensagem entre 22h e 7h e deixava a pessoa parar de receber. O de Dorival mandava a qualquer hora.
- **Eleutério** tinha perguntado "tudo bem com o aviso?" três vezes e aceitado "quase pronto" três vezes. Ele nunca pediu para ver.
- **Benvinda** só queria que o dono do violão soubesse que o violão estava lá.

Havia três saídas. Trocar a versão de Dorival pela de Jovelina daria mais recursos e pararia por dias um aviso que já funcionava. Jogar fora a dela seria rápido e apagaria duas ideias boas. O time escolheu a do meio: a versão de Dorival fica no ar, e Jovelina leva para dentro dela o horário de silêncio e a opção de parar, em dois ramos pequenos.

A escolha teve preço. A maior parte de dez dias de trabalho dela não foi usada. Ela ouviu isso na frente de quatro pessoas, de cabeça baixa, e passou a tarde achando que não servia para aquilo. Na quarta-feira, os dois ramos pequenos entraram na `main`. Na quinta, uma mensagem que sairia às 23h saiu às 7h.

O que ela aprendeu não foi "programar mais depressa". Foi que uma frase na sexta, "estou nisso, está feio, falta isto", teria custado um minuto de vergonha e poupado dois dias de Dorival.

# linhas
## Quando juntar é só mover o nome
O resultado que você viu na segunda medida, `0 atrás`, tem uma razão que cabe em meia página. Vale entender, porque ela explica também quando é seguro apagar um ramo.

Chame de $A(x)$ o conjunto formado pelo commit $x$ e por todos os que vieram antes dele, seguindo os pais. São os commits que se **alcançam** a partir de $x$. Se $y$ está em $A(x)$, então tudo o que se alcança de $y$ também se alcança de $x$: é andar mais um pouco para trás no mesmo caminho.

::: teorema Zero atrás quer dizer que o nome pode só avançar
Sejam $m$ a ponta da `main` e $r$ a ponta do ramo. Mover o nome `main` de $m$ para $r$ não faz nenhum commit sumir da `main` se, e somente se, o ramo está zero commits atrás.
:::

::: demonstracao
"Zero atrás" significa que não há commit em $A(m)$ fora de $A(r)$, ou seja, $A(m) \subseteq A(r)$. Depois de mover o nome, a `main` alcança $A(r)$. Se $A(m) \subseteq A(r)$, tudo o que ela alcançava continua lá. Se não, existe um commit de $A(m)$ fora de $A(r)$, e ele deixa de ser alcançado pela `main`.
:::

É por isso que o Git chama esse avanço de *fast-forward* e o faz sem criar commit [@gitglossary]. Quando o ramo está atrás, avançar o nome perderia trabalho alheio. Aí a junção precisa de um commit novo, com dois pais.

## A `main` do seu computador é uma lembrança
Até aqui, tudo aconteceu em uma pasta só. No trabalho há pelo menos três cópias: a do servidor, a sua e a de Dorival. Quando você cria um ramo a partir da `main`, parte da **sua** `main`, que pode estar velha.

O programa imita isso com duas pastas e um servidor de mentira.

```shell rodar
git init -q --bare servidor.git
git clone -q servidor.git jovelina 2> /dev/null
cd jovelina
echo "guarda-chuva" > itens.txt; git add .
git commit -q -m "base"; git push -q origin main
cd ..; git clone -q servidor.git dorival; cd dorival
echo "aviso" > aviso.txt; git add .
git commit -q -m "aviso de Dorival"; git push -q origin main
cd ../jovelina
atras() { git rev-list --count "main..$1"; }
echo "antes de buscar: $(atras origin/main) atrás"
git fetch -q
echo "depois de buscar: $(atras origin/main) atrás"
[ -f aviso.txt ] || echo "aviso.txt ainda não está aqui"
git merge -q --ff-only origin/main
echo "e agora? $(ls aviso.txt)"
```

Antes de buscar, o Git respondeu "0 atrás", e o trabalho de Dorival já estava no servidor. O Git não mentiu. Ele comparou com `origin/main`, que é a **última notícia** que a sua pasta teve do servidor. `git fetch` atualiza a notícia sem tocar nos seus arquivos. `git merge` ou `git pull` traz o conteúdo.

Isso muda dois hábitos. Antes de criar um ramo, busque. E, quando medir a distância, meça até `origin/main`, e não até a sua `main`. Jovelina mediu uma vez, na quinta, dia 11. Deu zero. Fazia nove dias que ela não buscava.

O caminho contrário também precisa de um gesto. O seu ramo só chega ao servidor com `git push -u origin aviso`. O `-u` faz o Git lembrar a ligação, e das próximas vezes `git push` sozinho resolve. Enquanto você não envia, o ramo não existe para ninguém. E, se o computador quebrar, não existe para você também.

## Apagar o nome não apaga o trabalho, na maioria das vezes
A mesma ideia responde a uma pergunta que dá medo: "se eu apagar o ramo, perco o código?".

::: teorema Quando apagar um nome é seguro
Apagar o nome de um ramo com ponta $r$ não deixa nenhum commit inalcançável se, e somente se, $r$ se alcança a partir de outro nome.
:::

::: demonstracao
Se outro nome alcança $r$, alcança também tudo em $A(r)$, e nada se perde. Se nenhum outro nome alcança $r$, então o próprio commit $r$ fica sem caminho até ele.
:::

O comando `git branch -d` faz uma conferência desse tipo: exige que o ramo já esteja todo dentro do ramo remoto que ele acompanha ou, se não houver um, dentro do lugar em que você está. O `-D` maiúsculo é o mesmo comando sem a conferência [@gitbranch]. Se o `-d` recusar, não troque pela letra grande por reflexo. Ele acabou de dizer que há commits que só existem ali.

E se você já trocou? Veja.

```shell rodar
git init -q achados && cd achados
passo() {
  echo "$1" > "$1.txt"; git add .; git commit -q -m "$1"
}
passo base
git switch -q -c aviso; passo texto; passo horario
git switch -q main
git branch -d aviso 2> /dev/null || echo "-d: o Git recusou"
git branch -q -D aviso && echo "-D: o Git obedeceu"
echo "--- por onde você passou:"
git reflog --format='%gd  %gs'
git branch aviso 'HEAD@{1}'
echo "--- o ramo voltou:"
git log --format='%s' aviso
```

O **reflog** é o diário de por onde você passou neste computador. `HEAD@{1}` é "onde eu estava um passo antes". Um `git branch` com esse endereço põe o nome de volta. Aconteceu com Marlúcia em abril, e levou quatro minutos, porque Jovelina já conhecia o comando.

```svg alt="No alto, main e aviso alcançam os seus commits. Embaixo, sem o nome aviso, dois commits ficam tracejados, e o reflog ainda aponta para eles" legenda="Apagar o nome não apaga os círculos. Tira o caminho até eles. O diário local guarda o endereço por algum tempo."
<svg viewBox="0 0 400 360" font-family="system-ui"><rect width="400" height="360" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#b9c5d2" font-weight="700">1. dois nomes</text><path d="M60 70L140 70" stroke="#b9c5d2" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M140 70L220 104" stroke="#f472b6" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M220 104L300 104" stroke="#f472b6" stroke-width="3" fill="none" stroke-linecap="round"/><circle cx="60" cy="70" r="15" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><circle cx="140" cy="70" r="15" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><circle cx="220" cy="104" r="15" fill="#3a1f31" stroke="#f472b6" stroke-width="3"/><circle cx="300" cy="104" r="15" fill="#3a1f31" stroke="#f472b6" stroke-width="3"/><rect x="170" y="38" width="92" height="32" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(177 44) scale(0.833)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="203" y="60" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">main</text><path d="M155 62L170 56" stroke="#6aaeff" stroke-width="2" fill="none" stroke-linecap="round"/><text x="322" y="96" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">aviso</text><path d="M14 140L386 140" stroke="#334155" stroke-width="2" fill="none" stroke-linecap="round"/><text x="14" y="170" font-size="15" text-anchor="start" fill="#b9c5d2" font-weight="700">2. um nome apagado</text><path d="M60 212L140 212" stroke="#b9c5d2" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M140 212L220 246" stroke="#b9c5d2" stroke-width="2" fill="none" stroke-linecap="round" stroke-dasharray="5 5"/><path d="M220 246L300 246" stroke="#b9c5d2" stroke-width="2" fill="none" stroke-linecap="round" stroke-dasharray="5 5"/><circle cx="60" cy="212" r="15" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><circle cx="140" cy="212" r="15" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><g class="move"><circle cx="220" cy="246" r="15" fill="#1c2530" stroke="#b9c5d2" stroke-width="3" stroke-dasharray="5 5"/><circle cx="300" cy="246" r="15" fill="#1c2530" stroke="#b9c5d2" stroke-width="3" stroke-dasharray="5 5"/><animate attributeName="opacity" dur="4s" begin="-0s" repeatCount="indefinite" values="1;.45;1"/></g><rect x="170" y="180" width="92" height="32" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(177 186) scale(0.833)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="203" y="202" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">main</text><path d="M155 204L170 198" stroke="#6aaeff" stroke-width="2" fill="none" stroke-linecap="round"/><text x="322" y="241" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">sem</text><text x="322" y="260" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">nome</text><rect x="14" y="284" width="372" height="62" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(26 303) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="60" y="310" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">o reflog ainda sabe o caminho</text><text x="60" y="332" font-size="15" text-anchor="start" fill="#b9c5d2">só neste computador, por um tempo</text><path d="M300 284L300 273" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M300 264L306 275L294 275z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0s" repeatCount="indefinite" path="M300 284L300 266"/></circle></svg>
```

O diário tem limites. Ele é local: não ajuda quem apagou a pasta. E tem prazo: por padrão, registros de commits que nenhum nome alcança podem ser limpos depois de 30 dias [@gitgc]. Trabalho que nunca virou commit não está nele.

## O commit foi parar na `main`
A parte curta mostrou o erro. Aqui está o conserto, para quando você percebe **antes de enviar** ao servidor:

```shell rodar
git init -q achados && cd achados
passo() {
  echo "$1" > "$1.txt"; git add .; git commit -q -m "$1"
}
passo base; passo etiqueta
passo "teste do aviso"
git branch aviso
git reset -q --hard HEAD~1
echo "main:"; git log --format='  %s' main
echo "aviso:"; git log --format='  %s' aviso
```

A ordem protege você. Primeiro o nome novo, `aviso`, segura o commit. Só depois a `main` recua um passo. Trocando as duas linhas, o commit ficaria sem nome, e você dependeria do reflog. `git reset --hard` também joga fora mudanças que ainda não viraram commit: rode `git status` antes. As diferenças entre os jeitos de desfazer estão em [aula:desfazer]. Se o commit já foi enviado, pare e chame alguém, porque outras pessoas podem ter trabalhado em cima dele.

## A folha do ramo, preenchida
Depois do dia 15, o time combinou uma folha de quatro linhas. Ela vai na descrição do pedido de revisão, aberto como **rascunho** no primeiro dia. No GitHub, um rascunho não pode ser juntado e serve para mostrar trabalho em andamento sem pedir revisão formal [@ghpr].

| Linha | Exemplo do ramo `silencio` |
|---|---|
| O que vai mudar para quem usa | mensagem depois das 22h espera até as 7h |
| O que já funciona | segura a mensagem; o teste das 23h passa |
| O que está feio ou falta | nomes provisórios; não sei o que fazer com fuso horário |
| O que eu quero de vocês agora | só isto: a regra das 7h vale no domingo? |

E a mesma folha em branco, para copiar:

| Linha | O seu ramo |
|---|---|
| O que vai mudar para quem usa | |
| O que já funciona | |
| O que está feio ou falta | |
| O que eu quero de vocês agora | |

A terceira linha é a mais difícil de escrever e a que mais protege. Quem lê "nomes provisórios" não vai gastar um comentário com os nomes. E você deixa de carregar sozinha a parte que dá vergonha.

```svg alt="Três degraus que sobem: dia 1, publicar com a folha; dia 2, contar em uma linha; dia 3, dez minutos para cortar" legenda="Cada degrau é um gesto pequeno. O terceiro só acontece se o ramo ainda estiver aberto."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#b9c5d2">ramo aberto há quanto tempo?</text><rect x="14" y="212" width="116" height="104" rx="8" fill="#3a1f31" stroke="#f472b6" stroke-width="2"/><g transform="translate(26 224) scale(1.08)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="60" y="243" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">dia 1</text><text x="26" y="274" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">publicar</text><text x="26" y="296" font-size="15" text-anchor="start" fill="#b9c5d2">com a folha</text><rect class="move" x="14" y="212" width="116" height="104" rx="8" fill="none" stroke="#f472b6" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><rect x="142" y="146" width="116" height="170" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(154 158) scale(1.08)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="188" y="177" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">dia 2</text><text x="154" y="208" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">contar</text><text x="154" y="230" font-size="15" text-anchor="start" fill="#b9c5d2">uma linha</text><rect class="move" x="142" y="146" width="116" height="170" rx="8" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.333;0.5;0.667;1" values="0;0;1;0;0"/></rect><rect x="270" y="80" width="116" height="236" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(282 92) scale(1.08)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="316" y="111" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">dia 3</text><text x="282" y="142" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">cortar</text><text x="282" y="164" font-size="15" text-anchor="start" fill="#b9c5d2">dez minutos</text><rect class="move" x="270" y="80" width="116" height="236" rx="8" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6s" repeatCount="indefinite" keyTimes="0;0.667;0.833;1" values="0;0;1;0"/></rect></svg>
```

O combinado tem três datas. No **primeiro dia**, o ramo é publicado, mesmo com um commit só. No **segundo**, uma linha diz o que andou. No **terceiro**, se ainda está aberto, dez minutos de conversa sobre como cortar o que falta. A conversa do terceiro dia não é cobrança: é a hora em que duas cabeças acham um pedaço que já pode entrar.

Este é o roteiro que Jovelina e Dorival usam no terceiro dia. São cinco perguntas, nesta ordem:

1. "Se você parasse agora, o que quem usa já ganharia?"
2. "O que nesse pedaço ainda impede de juntar hoje?"
3. "O resto depende dele, ou pode vir em outro ramo?"
4. "Tem alguém esperando por isto, ou mexendo no mesmo lugar?"
5. "O que você quer que eu leia, e o que não quer?"

Quem ouve não pega o teclado. A última pergunta devolve o comando da conversa a quem escreveu. Na primeira vez, com o ramo `silencio`, a resposta à pergunta 1 foi "nada". A da pergunta 3 mostrou que o fuso horário podia esperar, porque a Linha Miramar inteira vive no mesmo. O ramo entrou na `main` naquela tarde. Dorival tinha a tentação de dizer "deixa que eu termino". Ele se segurou, e isso também se aprende.

Três dias é a escolha deste time, e não um número da ciência. O DORA, grupo que pesquisa entrega de software, recomenda até três ramos ativos e juntar pelo menos uma vez por dia [@doratbd]. Um time que está começando pode não ter testes rápidos para isso. Escolha um número, escreva e reveja em um mês.

# quebre
## O que atravessa a parede do ramo
O ramo isola commits. Muita coisa passa por baixo.

```shell rodar
git init -q achados && cd achados
echo "guarda-chuva preto" > itens.txt
git add . && git commit -q -m "primeiro item"
git switch -q -c aviso
echo "rascunho do aviso" >> itens.txt
git switch main 2>&1
echo "última linha: $(tail -1 itens.txt)"
```

Jovelina voltou para a `main`, e o rascunho veio junto. O `M` na saída avisa: há um arquivo modificado. Mudança sem commit pertence à sua pasta, e não ao ramo. O Git só recusa a troca quando ela faria você perder algo [@gitswitch]. Por isso, antes de trocar de ramo, faça um commit, mesmo com o título "rascunho: aviso ainda sem teste".

Outras coisas que o ramo não separa:

- **O banco de dados de teste.** Se o seu ramo muda uma tabela e todos usam o mesmo banco, você quebrou os outros sem juntar nada.
- **Arquivos que o Git ignora**, como configurações e resultados gerados. Eles ficam na pasta quando você troca.
- **A mensagem de verdade.** Um teste do ramo `aviso` que usa o serviço real manda mensagem a uma pessoa real. O dono do violão não sabe o que é um ramo.

## O medo de juntar cresce sozinho
Martin Fowler descreve um laço em equipes que tiveram junções ruins. Com medo, elas juntam menos vezes. Juntando menos, cada junção fica maior e pior. O medo aumenta [@fowlerbranching]. O laço de Jovelina era parecido, com vergonha no lugar do medo. Quanto mais o ramo crescia, mais pronto ela achava que ele precisava estar para ser mostrado. E mais ele crescia.

Em empresas grandes, a demora aparece até sem vergonha nenhuma. Christian Bird e Thomas Zimmermann simularam a retirada dos ramos que custavam muito e protegiam pouco no desenvolvimento do Windows. Cada mudança teria poupado 8,9 dias de espera, com 0,04 conflito a mais, em média [@bird2012]. Lemos o resumo. É um projeto enorme, com ramos para equipes inteiras, e não um time de cinco. O sentido serve: a separação tem custo mesmo quando ninguém erra.

::: limite Isolar também tem valor
O mesmo grupo de pesquisa comparou partes do Windows Vista e do Windows 7 e achou que o jeito de organizar os ramos se associa à qualidade. A pior situação foi a de ramos que não acompanham a organização das pessoas [@shihab2012, resumo]. A pergunta útil não é "ramo é bom ou ruim?". É "este ramo separa pessoas que precisam conversar?".
:::

## Quando mostrar cedo atrapalha
O combinado novo quase morreu na segunda semana. Marlúcia publicou o primeiro rascunho dela às 10h. Às 11h havia oito comentários: nomes, espaços, um jeito melhor de escrever um laço. Nenhum respondia ao que ela tinha perguntado. À tarde, ela disse a Jovelina que preferia terminar em casa e mostrar pronto.

Existe pesquisa do lado de Marlúcia. Ethan Bernstein acompanhou uma fábrica de celulares na China. Quatro linhas de montagem foram cercadas por uma cortina, e 28 continuaram à vista de todos. As quatro chegaram a produzir de 10% a 15% a mais depois da primeira semana e seguiram na frente pelos cinco meses restantes do experimento [@bernstein2012, seção dos resultados]. Observadas, as pessoas gastavam esforço escondendo os ajustes que faziam. Atrás da cortina, podiam experimentar.

Parece um argumento contra o rascunho no primeiro dia. Olhe o detalhe que muda a conclusão: a cortina cercava a **linha inteira**. Por dentro, os ajustes ficaram mais visíveis para os colegas. A privacidade era do grupo, e não de cada um [@bernstein2012, seção sobre o que mudou nas linhas].

A tradução para um time de software é desta aula, e uma fábrica não é um repositório. Ela sugere duas regras. O rascunho é para quem trabalha com você, e não um painel para a diretoria. E, dentro dele, vale a quarta linha da folha.

**A regra que Jovelina propôs:** em rascunho, só se comenta o que a pessoa perguntou. A exceção é risco: dado de passageiro exposto, mensagem real sendo enviada, chave no código. O resto espera o pedido de revisão. Eleutério achou que perderia a chance de corrigir cedo, e tinha razão em parte: dois problemas de desenho só apareceram no fim. O time aceitou esse preço para que os rascunhos continuassem existindo.

```svg alt="No alto, três pessoas isoladas, cada uma atrás da própria cortina. Embaixo, uma cortina em volta das três, que se veem entre si" legenda="O tracejado é a cortina. A fábrica do estudo se parece com o quadro de baixo."
<svg viewBox="0 0 400 358" font-family="system-ui"><rect width="400" height="358" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">cada pessoa atrás da sua</text><rect x="24" y="44" width="104" height="84" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><g transform="translate(58 66) scale(1.5)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><rect x="148" y="44" width="104" height="84" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><g transform="translate(182 66) scale(1.5)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><rect x="272" y="44" width="104" height="84" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><g transform="translate(306 66) scale(1.5)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="200" y="152" font-size="15" text-anchor="middle" fill="#b9c5d2">ninguém vê ninguém, nem quem ajudaria</text><path d="M14 172L386 172" stroke="#334155" stroke-width="2" fill="none" stroke-linecap="round"/><text x="14" y="202" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">uma só, em volta do time</text><rect x="24" y="218" width="352" height="100" rx="12" fill="#12302a" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><g transform="translate(58 248) scale(1.5)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><g transform="translate(182 248) scale(1.5)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><g transform="translate(306 248) scale(1.5)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><path d="M104 266L174 266" stroke="#34d399" stroke-width="3" fill="none" stroke-linecap="round"/><path d="M228 266L298 266" stroke="#34d399" stroke-width="3" fill="none" stroke-linecap="round"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-0s" repeatCount="indefinite" path="M104 266L174 266"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="-1s" repeatCount="indefinite" path="M298 266L228 266"/></circle><text x="200" y="342" font-size="15" text-anchor="middle" fill="#b9c5d2">dentro se vê tudo; fora, só o combinado</text></svg>
```

## O que pedir à máquina, e o que não entregar a ela
Um assistente de IA cria, junta e apaga ramos por você. Enquanto você ainda está aprendendo, separe três usos.

**Peça que explique.** Cole a saída de `git status` ou de `git log --oneline --graph --all` e pergunte: "em que ramo estou, o que ainda não tem commit e o que a `main` tem que eu não tenho?". Antes de ler a resposta, escreva a sua. Depois confira com `git rev-list --left-right --count main...HEAD`. Se as duas discordarem, o Git decide.

**Peça a folha, e corrija.** Ele lê as mudanças e propõe as duas primeiras linhas. A terceira e a quarta são suas: a máquina não sabe do que você tem vergonha nem o que quer perguntar.

**Não entregue a tesoura.** `reset --hard`, `branch -D`, `push --force` e `clean` apagam ou reescrevem. Se o assistente propuser um deles, pare, diga em voz alta o que vai sumir e guarde antes um nome: `git branch reserva`. Custa um segundo e segura tudo o que já tem commit. O que ainda não tem, ele não segura.

Há um cuidado novo. Alguns assistentes trabalham em vários ramos ao mesmo tempo. Dez ramos abertos em uma tarde são dez coisas que alguém do time vai ter de ler. Contar o que você começou ficou mais importante, e não menos. Como repartir trabalho entre assistentes é assunto de [aula:iaparalelo].

# agora
## Exercícios
Dê a si mesma de 0 a 5 em cada um, com o critério que vem na solução.

::: exercicio 1. Os dois números
A `main` tem os commits A, B, C, D. O ramo `busca` saiu de B e tem E e F. (a) Quantos à frente e quantos atrás ele está? (b) A `main` pode receber o ramo só avançando o nome? (c) Você traz a `main` para dentro do ramo. Quais são os números agora?
:::

::: solucao
(a) Dois à frente, E e F, e dois atrás, C e D. (b) Não: C e D sumiriam da `main`. (c) Três à frente, porque o commit da junção também conta, e zero atrás. **Pontos:** 2 por (a), 1 por (b) com o motivo, 2 por (c). Quem respondeu "dois à frente" em (c) esqueceu a junção: tire 1.
:::

::: exercicio 2. Salve o ramo
Dorival apagou o ramo `fotos` com `-D` há dez minutos. Depois disso, ele mudou de ramo uma vez e fez um commit. Escreva os passos para recuperar o trabalho e diga em que caso não daria certo.
:::

::: solucao
Rodar `git reflog`, procurar a última linha em que ele estava em `fotos` e criar o nome de volta com `git branch fotos` seguido do código daquele commit. O número entre chaves não será 1, porque ele andou depois: leia a descrição em vez de decorar o número. Não daria certo se o trabalho nunca tivesse virado commit, se a pasta tivesse sido apagada ou se ele esperasse meses. **Pontos:** 2 pelo reflog, 1 por criar o nome a partir do commit certo, 2 pelos limites (1 para cada, até 2).
:::

::: exercicio 3. A mensagem das 8h10
Escreva a resposta que Jovelina deveria ter mandado a Dorival na sexta. Até quatro frases. Ela não pode mentir sobre o estado do código.
:::

::: solucao
Uma versão: "Estou nisso desde segunda, no ramo `aviso`, que acabei de publicar. Já manda a mensagem; falta o horário de silêncio, e um teste está falhando. O código ainda está feio. Se a Benvinda precisa antes de quarta, me ajuda a separar a parte que já dá para usar?". **Pontos:** 1 por dizer que está fazendo, 1 por dizer onde ver, 1 pelo estado verdadeiro, com o que falha, 1 por uma pergunta ou oferta que Dorival possa responder, 1 por não pedir desculpa mais de uma vez. "Quase pronto" sem explicação vale zero no terceiro ponto.
:::

::: exercicio 4. Falado, com alguém
Peça a uma pessoa que faça o papel de Eleutério. Ela pergunta: "tudo bem com o ramo?". Você tem um minuto para responder sem usar "quase", "só falta" e "pronto". Grave ou peça que ela anote o que entendeu.
:::

::: solucao
A resposta boa deixa a outra pessoa capaz de dizer três coisas: o que já funciona, o que falta e se você precisa dela. **Pontos:** 1 para cada uma das três que ela conseguir repetir, 1 se você disse um risco para a data, 1 se coube em um minuto. Se ela só souber repetir "está indo bem", a nota é zero, e isso ensina mais do que a nota cinco.
:::

## A semana seguinte, em minutos
| Dia | Gesto | Minutos |
|---|---|---|
| segunda | publicar o ramo como rascunho, com a folha | 8 |
| terça | uma linha com o que andou; trazer a `main` | 10 |
| quarta | dez minutos com alguém: o que já pode entrar? | 10 |
| quinta | listar os seus ramos e apagar os que já entraram | 5 |
| sexta | anotar o que você quase não contou nesta semana | 5 |

Para a quinta, `git branch --merged main` lista os ramos que já estão inteiros na `main`. Eles podem ser apagados com `-d`.

# lembrar
## O que cresceu em Jovelina
Não foi a lista de comandos. Foi a **autonomia**, que mudou de sentido. Em março, ser autônoma era não incomodar. Em abril, era o time saber onde ela estava sem precisar perguntar. A outra coisa foi **gente**: quando Marlúcia quis esconder o rascunho, foi Jovelina quem mudou a regra, porque sabia o que era estar daquele lado.

## Um degrau acima
**Quem é pleno** lê a história e procura o corte. O aviso cabia em três ramos: mandar a mensagem, respeitar o horário, deixar parar. O primeiro ficaria no ar no terceiro dia. Escolher essa ordem, antes de começar, é trabalho do próximo degrau, e [aula:prpequeno] já começa a ensinar.

**Quem dirige** olha para o "quase pronto" repetido três vezes. Uma júnior que esconde o código por dez dias aprendeu, em algum lugar, que mostrar coisa feia custa caro. Se a última pessoa que mostrou ouviu uma piada, a direção causou parte desses dez dias. A pergunta dela é "o que aconteceu aqui da última vez que alguém mostrou algo inacabado?".

## O que está firme e o que é da aula
**Firme:** o que o Git faz com nomes, commits e reflog, que você rodou e que a documentação descreve. **Indício:** ramos longos e trabalho escondido custam caro; os estudos são de projetos abertos e de uma empresa enorme, e de quatro deles lemos só o resumo. **Da aula:** a folha de quatro linhas, os três dias e a regra dos rascunhos. São práticas para testar, e não resultados.

Não encontramos nesta busca um estudo que medisse o efeito de publicar o rascunho no primeiro dia em times pequenos. Se você quiser ajudar, anote por um mês a idade de cada ramo e quantas vezes alguém disse "eu não sabia que você estava nisso".

## Se você guardar três frases
Um ramo é um nome, e o que pesa é a distância. Traga a `main` para o ramo antes de levar o ramo para a `main`. Trabalho que ninguém vê ainda não começou, para quem depende dele.
