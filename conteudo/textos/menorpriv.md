# ideia
## A frase nasceu para conter acidentes
Em agosto de 1973, Jerome Saltzer preparou um artigo sobre o Multics, um sistema em que muita gente dividia o mesmo computador. Ele listou sete princípios que guiaram o projeto. O sexto dizia que todo programa e todo **usuário privilegiado** deveriam operar com a menor quantidade de privilégio necessária para terminar o trabalho [@saltzer1974, p. 2 do manuscrito]. O artigo saiu em 1974.

Um ano depois, Saltzer e Michael Schroeder reescreveram a lista, agora com oito princípios. A frase mudou em uma palavra: caiu o "privilegiado". O dever passou a valer para **todo usuário** [@saltzer1975].

As razões que os dois textos dão surpreendem quem aprendeu o princípio como defesa contra invasores. São três:

- **Limitar o dano de um acidente ou de um erro.** É a primeira, e aparece com a palavra "primariamente".
- **Reduzir as conversas entre programas privilegiados.** Com menos combinações possíveis, há menos usos indevidos sem intenção.
- **Reduzir o que se investiga.** Se um privilégio foi mal usado, só precisam ser auditados os programas que o tinham.

A terceira razão é a menos lembrada e a mais útil no dia a dia. Se cinco programas podem apagar o relatório, um relatório apagado abre cinco investigações. Se um pode, abre uma.

Os autores acrescentam uma ressalva que o mercado esqueceu. Os princípios não são regras absolutas. Servem como **avisos**: a violação é sintoma de um problema possível, e pede que se olhe o projeto com cuidado [@saltzer1975]. Quem escreve "menor privilégio" em uma política como se fosse uma lei da física está sendo mais duro que os autores.

## Quatro conjuntos e um só número que importa
A aula comparou o concedido com o usado. Para ir além, é preciso um terceiro conjunto, que ninguém enxerga por inteiro.

::: definicao Excesso e falta
Para um programa e uma tarefa, sejam $G$ o conjunto de permissões **concedidas**, $N$ o das **necessárias** para a tarefa e $U_w$ o das permissões **usadas** durante uma janela de observação $w$.

- O **excesso** é $G \setminus N$: o que está concedido e não é necessário.
- A **falta** é $N \setminus G$: o que é necessário e não está concedido.
- A política é de **menor privilégio** para a tarefa quando os dois são vazios, isto é, $G = N$.
:::

O que se consegue medir é $G \setminus U_w$, o concedido e não usado. O que se quer é $G \setminus N$. Os dois diferem em dois pedaços, e cada um causa um tipo de estrago:

- **Necessário e ainda não usado**, $N \setminus U_w$. É a leitura do inventário, que só acontece em janeiro. Quem apaga pelo registro quebra isto.
- **Usado e não necessário**, $U_w \setminus N$. É o programa que lê o cadastro inteiro quando precisava de uma contagem, ou o uso feito por quem roubou a credencial. Quem copia o registro para a política eterniza isto.

```svg alt="Três círculos que se cruzam: concedido, necessário e usado. O balanço de janeiro está no concedido e no necessário, fora do usado. A leitura a mais está no concedido e no usado, fora do necessário" legenda="O registro mostra o círculo azul tracejado. A política deveria seguir o verde. Os dois pontos amarelos são os enganos de quem confunde um com o outro."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><circle cx="150" cy="118" r="92" fill="#fb8b8b" fill-opacity=".10" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="238" cy="96" r="66" fill="#34d399" fill-opacity=".12" stroke="#34d399" stroke-width="2.5"/><circle cx="204" cy="164" r="62" fill="#6aaeff" fill-opacity=".12" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 5"/><text x="112" y="96" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">concedido</text><text x="300" y="56" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">necessário</text><text x="306" y="222" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">usado</text><circle cx="212" cy="80" r="9" fill="#facc15"/><path d="M212 71V15H246" stroke="#facc15" stroke-width="2" fill="none"/><text x="252" y="20" font-size="15" text-anchor="start" fill="#facc15">balanço de janeiro</text><circle cx="172" cy="184" r="9" fill="#facc15"/><path d="M172 193V246H146" stroke="#facc15" stroke-width="2" fill="none"/><text x="140" y="251" font-size="15" text-anchor="end" fill="#facc15">leitura a mais</text><circle cx="216" cy="130" r="6" fill="#e6edf3"/><text x="112" y="132" font-size="15" text-anchor="middle" fill="#e6edf3">sobra</text></svg>
```

Repare que $N$ depende da **tarefa**. Não existe "a permissão mínima do programa de relatórios". Existe a permissão mínima para montar o relatório diário, e outra para o relatório diário mais o balanço. Mudou a tarefa, mudou o mínimo. É por isso que uma revisão feita uma vez envelhece.

## O mínimo exato é uma régua, e não um lugar aonde se chega
Seria bom ter uma ferramenta que lesse um programa e devolvesse $N$. Fred Schneider examinou essa ideia em 2003 e concluiu que ela esbarra em um limite de princípio. Para saber o mínimo é preciso saber o que o programa **deveria** fazer, e provar que ele faz, e isso não se decide em geral [@schneider2003, p. 210]. A versão mais simples do argumento cabe aqui.

::: teorema Nenhuma ferramenta acerta sempre
Não existe um procedimento que receba qualquer programa e qualquer permissão e responda sempre, corretamente, se o programa chega a usar aquela permissão.
:::

::: demonstracao
Suponha que exista, e chame-o de $D$. Tome um programa $M$ qualquer. Construa $P$: primeiro ele executa $M$ até o fim; depois usa a permissão $a$ uma vez, que não aparece em nenhum outro lugar. $P$ usa $a$ se, e somente se, $M$ termina. Então $D(P, a)$ diria se $M$ termina, para todo $M$. Isso é o problema da parada, que Turing mostrou não ter solução. Logo $D$ não existe.
:::

O teorema não proíbe ferramentas boas. Proíbe ferramentas que acertem em **todos** os casos. As que existem escolhem um lado: algumas leem o código e aproximam por cima, outras observam a execução e aproximam por baixo. A parte "Veja rodar" compara as duas.

Schneider tira daí uma leitura elegante. Há ideias úteis que não podem ser construídas. A melhor política possível de troca de páginas na memória exige conhecer o futuro, e mesmo assim serve de régua para comparar as políticas reais. O menor privilégio pode ser outra dessas ideias, e valer sobretudo como referência para comparar o que se faz de verdade [@schneider2003, p. 212].

Isso muda a conversa na equipe. A pergunta "estamos em menor privilégio?" não tem resposta boa. A pergunta "a política de hoje está mais perto do mínimo que a do trimestre passado, e quanto custou?" tem.

## O que a frase não diz: o grão e o tempo
"A menor quantidade de privilégio" deixa duas perguntas sem resposta: de que tamanho é a unidade, e por quanto tempo ela vale. Schneider vê nessa omissão a força do princípio, e lembra que Roger Needham, em 1972, já escrevia sobre permissões que mudam enquanto o trabalho avança [@schneider2003, p. 209]. Para quem precisa reduzir, a omissão vira um menu. Há quatro direções para cortar, e a lista de permissões mostra só a primeira.

| direção | a permissão ampla | a mesma tarefa, com menos |
|---|---|---|
| **ação** | tudo sobre empréstimos | ler empréstimos |
| **objeto** | ler todas as tabelas | ler a tabela de empréstimos, sem o telefone de quem pegou |
| **tempo** | sempre | das 5h às 6h, ou de 4 a 6 de janeiro |
| **condição** | de qualquer máquina | só a partir do servidor de relatórios |

As direções se multiplicam. Um programa que lê uma tabela em vez de vinte, durante uma hora por dia em vez de vinte e quatro, oferece a quem roubar a credencial $\frac{1}{20} \times \frac{1}{24}$ do que oferecia, ou uma parte em 480. A conta é grosseira, porque as tabelas não valem o mesmo e um ladrão paciente espera a hora certa. Ela serve para mostrar que vale procurar a direção **barata**. Às vezes a equipe briga por semanas para tirar uma ação que o programa talvez use, quando limitar a hora ou a origem do pedido traria o mesmo ganho em uma tarde.

## Contar permissões engana
Duas permissões não pesam o mesmo. Ler a lista de livros e **alterar permissões** contam como uma linha cada, e a segunda vale por todas as outras. O que importa é até onde se chega.

::: definicao Alcance
O **alcance** de um papel é o conjunto de tudo o que se consegue fazer partindo dele, inclusive assumindo outros papéis e mudando as próprias permissões.
:::

O programa calcula o alcance de dois papéis que parecem iguais no papel.

```python rodar
concede = {
    "relatorio": {"ler:emprestimos", "gravar:relatorio"},
    "painel": {"ler:emprestimos", "assumir:manutencao"},
    "manutencao": {"apagar:relatorio", "alterar:permissoes"},
}
tudo = set().union(*concede.values()) | {"ler:leitores"}


def alcance(papel):
    papeis, poderes = {papel}, set()
    while True:
        novos = set().union(*(concede[p] for p in papeis))
        if "alterar:permissoes" in novos:
            return tudo
        for poder in novos:
            if poder.startswith("assumir:"):
                papeis = papeis | {poder.split(":")[1]}
        if novos == poderes:
            return poderes
        poderes = novos


for papel in ["relatorio", "painel"]:
    print(f"{papel}: {len(concede[papel])} na lista, {len(alcance(papel))} ao alcance")
```

As duas listas têm tamanho dois. O painel, porém, pode assumir o papel de manutenção, e a manutenção pode alterar permissões. Ele alcança tudo. Uma tabela com o número de permissões por programa colocaria os dois na mesma linha.

O nome disso, na literatura, é escalada de privilégio. Um estudo de 789 aplicações publicadas que rodam na AWS achou permissões desse tipo em 93 delas, e só 19 precisavam [@yeboah2026, p. 10]. Comece a limpeza por aí. **Uma** permissão que altera permissões, retirada, vale mais que cem leituras sem uso.

## O que fica com as vizinhas
Como escrever a regra, testá-la e decidir quem vê o quê está em [aula:politicaacesso]. Como a nuvem decide se um pedido passa é assunto de [aula:awsiam], e papéis contra atributos, de [aula:rbac]. A permissão de um assistente que escolhe as próprias ações está em [aula:menorprivagente]. Separar a identidade que lê da que escreve, e pedir uma segunda pessoa, é a aula seguinte, [aula:leiturapadrao]. Esta aqui responde a uma pergunta só: a permissão ampla **já existe**, o trabalho depende dela, e você precisa reduzi-la.

# imagine
## A chave de metal não conta quantas vezes abriu a porta
**Onde acerta.** O tamanho do molho é o tamanho do problema quando ele cai do bolso. A administradora do teatro não precisa desconfiar do coral para entregar só duas chaves. Ela pensa no que acontece se o molho se perder, e o molho se perde com gente honesta também.

**Onde engana.** Quem devolve a chave deixa de ter a chave. Credencial é informação: quem a copiou continua com ela, e o dono não sente falta de nada. Por isso a permissão com prazo vale mais do que a promessa de devolver. Outra diferença é boa: a porta de metal não anota quem passou. O sistema pode anotar, e é essa anotação que torna possível a comparação da aula.

**O que esconde.** No teatro, alguém escolheu quais chaves entregar. Na maioria dos sistemas, a permissão ampla não foi escolhida por ninguém: veio do exemplo copiado, da pressa do primeiro dia ou do padrão da ferramenta. Reduzir, então, não é corrigir uma pessoa que decidiu mal. É tomar, pela primeira vez, uma decisão que foi pulada.

# preveja
## "Ninguém usou em 90 dias" diz menos do que parece
Diante de noventa dias sem uso, a intuição conclui que a chance de uso é quase zero. A medicina tem um nome para esse engano, porque ele aparece quando um remédio novo é dado a um grupo e ninguém passa mal. James Hanley e Abby Lippman-Hand mostraram, em 1983, como ler um resultado de "zero casos" [@hanley1983]. A conta ficou conhecida como regra do três.

::: teorema A regra do três
Observe $n$ dias independentes, com a mesma chance $p$ de uso em cada um, e nenhum uso. As taxas $p$ para as quais esse silêncio teria pelo menos 5% de chance de acontecer são as que vão até cerca de $3/n$.
:::

::: demonstracao
A chance de $n$ dias sem uso é $(1-p)^n$. Ela é pelo menos $0{,}05$ quando $n \ln(1-p) \ge \ln 0{,}05 \approx -3$. Para $p$ pequeno, $\ln(1-p) \approx -p$, e sobra $p \le 3/n$.
:::

Com 90 dias, $3/90 \approx 3{,}3\%$ por dia. Noventa dias de silêncio são compatíveis com uma permissão usada, em média, **uma vez por mês**. Com 30 dias, são compatíveis com uma usada a cada dez dias. O silêncio de uma semana não diz quase nada.

E a conta ainda é otimista, porque supõe dias iguais. O balanço não é um sorteio que pode cair em qualquer dia: ele acontece em janeiro. Uma tarefa anual de data fixa escapa de uma janela de 90 dias em 275 dos 365 começos possíveis, ou três vezes em quatro.

```svg alt="Linha do tempo de janeiro a janeiro. Uma faixa azul cobre outubro a dezembro, com pontos diários do relatório. O balanço, em janeiro, fica fora da faixa" legenda="A janela de 90 dias termina na véspera do balanço. Tudo o que ela mostra é verdade, e a conclusão tirada dela está errada."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><rect x="276" y="54" width="76" height="64" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="27" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><path d="M27 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="55.5" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">F</text><path d="M55.5 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="84" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">M</text><path d="M84 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="112.5" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><path d="M112.5 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="141" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">M</text><path d="M141 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="169.5" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><path d="M169.5 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="198" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><path d="M198 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="226.5" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><path d="M226.5 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="255" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">S</text><path d="M255 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="283.5" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><path d="M283.5 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="312" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">N</text><path d="M312 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="340.5" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">D</text><path d="M340.5 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="369" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><path d="M369 124v8" stroke="#a9b7c6" stroke-width="2"/><path d="M14 124H386" stroke="#a9b7c6" stroke-width="2.5"/><text x="270" y="40" font-size="15" text-anchor="end" fill="#6aaeff">90 dias observados</text><path d="M274 36H314V52" stroke="#6aaeff" stroke-width="2" fill="none"/><circle cx="369" cy="110" r="9" fill="#facc15"/><path d="M369 158V184" stroke="#facc15" stroke-width="2"/><text x="386" y="202" font-size="15" text-anchor="end" fill="#facc15">balanço: fora da janela</text><circle cx="282" cy="100" r="2.6" fill="#34d399"/><circle cx="290" cy="100" r="2.6" fill="#34d399"/><circle cx="298" cy="100" r="2.6" fill="#34d399"/><circle cx="306" cy="100" r="2.6" fill="#34d399"/><circle cx="314" cy="100" r="2.6" fill="#34d399"/><circle cx="322" cy="100" r="2.6" fill="#34d399"/><circle cx="330" cy="100" r="2.6" fill="#34d399"/><circle cx="338" cy="100" r="2.6" fill="#34d399"/><circle cx="346" cy="100" r="2.6" fill="#34d399"/><text x="14" y="88" font-size="15" text-anchor="start" fill="#34d399">relatório, todo dia</text><path d="M150 84H262" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/></svg>
```

## Dois erros, e só um deles faz barulho
Quem revisa permissões pode errar de duas formas. Pode tirar o que era necessário. Pode manter o que não era.

O primeiro erro aparece em minutos: o programa para, alguém liga, e todo mundo sabe quem tirou. O segundo não aparece. A permissão a mais fica quieta por anos, e no dia em que serve a um invasor ninguém lembra quem a manteve. Thomas Baumer e colegas descrevem essa assimetria com clareza: a retirada errada é notada logo e recai sobre uma pessoa; a aprovação errada fica invisível, e a responsabilidade se divide com todos que aprovaram antes [@baumer2024, p. 248].

Preveja, então, o que faz uma pessoa sensata, sem tempo e avaliada pelo que para de funcionar. Ela mantém. Não por descuido, e sim porque a organização cobra um dos erros e perdoa o outro. Qualquer plano de redução que dependa de coragem individual começa perdendo. Voltaremos a isso em "Quebre de propósito", com números.

## Saber não leva a fazer
Resta uma previsão otimista: quem entende o risco vai preferir a conta com menos poder. Sara Motiee, Kirstie Hawkey e Konstantin Beznosov observaram 45 pessoas usando o próprio computador com Windows. As 45 trabalhavam todos os dias com a conta de administrador. Quase todas (91%) não sabiam dizer o que a conta comum tem de vantagem [@motiee2010, p. 1].

O estudo tem limites. A amostra é pequena, a maioria era de estudantes, e o sistema é de outra época. Um detalhe ainda interessa: 62% já tinham usado uma conta comum e não a queriam, por causa das coisas que ela impedia. A experiência com o menor privilégio, para essas pessoas, era a de esbarrar em porta fechada.

A lição é de projeto. Saltzer já tinha escrito, no sétimo princípio da lista de 1973, que as pessoas ignoram ou contornam a proteção por conveniência, e que por isso ela precisa ser natural de usar [@saltzer1974, p. 2 do manuscrito]. O sexto princípio sem o sétimo produz 45 administradores em 45 pessoas.

# rodar
## O que se encontrou ao comparar concedido e usado
A pergunta da aula já foi feita em escala, por pesquisadores, em três lugares muito diferentes: telefones, esteiras de publicação e funções na nuvem.

| estudo | o que comparou | tamanho | resultado |
|---|---|---|---|
| Android [@felt2011, p. 8 do PDF] | permissões pedidas pelo aplicativo contra as que o código exige | 795 aplicativos com análise completa | 32,7% pediam a mais; cerca de 30% depois de descontar enganos da ferramenta |
| GitHub [@koishybayev2022, p. 2755] | esteiras que declaram suas permissões contra as que ficam com o padrão, que era ler e escrever | 447 mil esteiras de 213 mil repositórios | 0,2% declaravam; o resto podia escrever |
| AWS [@yeboah2026, p. 10] | permissões da política contra as que o código exige | 789 aplicações, 1.293 funções | 47,7% com excesso; mediana de 9 concedidas para 1 necessária |

Leia a tabela devagar, porque as três linhas contam histórias diferentes.

**No Android, o excesso era pequeno.** Entre os aplicativos com sobra, 56% tinham **uma** permissão a mais, e 94% tinham quatro ou menos. Adrienne Felt e colegas concluíram que os autores tentavam acertar e erravam por confusão: documentação incompleta, exemplo copiado de fórum, permissão de teste que ninguém tirou [@felt2011, p. 8, 10 do PDF].

**No GitHub, o excesso era o padrão.** Quem não escrevia nada recebia escrita no repositório. Quase ninguém escrevia nada. Os autores contam isso como excesso em 99,8% dos casos. O número pede cuidado: eles não verificaram quantas daquelas esteiras precisavam mesmo escrever, por exemplo para publicar uma versão. O que ficou provado é que 99,8% **não tinham decidido**.

**Na nuvem, o excesso é desigual.** Metade das aplicações não tem sobra detectada. A outra metade tem, e umas poucas têm milhares.

## O excesso cresce sozinho
Falta uma pergunta sobre a tabela: o excesso é uma foto do começo, ou aumenta com o tempo? Vincent Taylor e Ivan Martinovic fotografaram a loja de aplicativos do Android durante vinte meses, até junho de 2016. A cada três meses, em média, **13,2%** dos aplicativos ganhavam ao menos uma permissão sensível nova, e 7,9% perdiam alguma. A maioria não mudava [@taylor2016, p. 9].

A soma dos dois fluxos é um crescimento lento, quase invisível para quem olha um aplicativo só. O estudo não diz quantas das permissões novas eram necessárias. Diz que o ganho e a perda não se equilibram. Faz sentido: para ganhar há um motivo imediato, porque sem ela o recurso novo não funciona. Para perder não há motivo nenhum, porque com ela tudo continua funcionando.

Se você ainda não sabe por que a revisão precisa ser periódica, é por isto. Não é porque as pessoas erraram ao conceder. É porque a torneira que enche é mais larga que o ralo.

## Como ler "99,65% das permissões são desnecessárias"
O estudo da AWS traz uma frase pronta para apresentação: 99,65% das permissões poderiam sair. A conta está certa. São 538.390 concedidas e 1.896 necessárias, somando todas as aplicações [@yeboah2026, p. 10]. E a frase engana.

A soma é dominada por quem usou o asterisco, o sinal que concede todas as ações de um serviço de uma vez. As 184 aplicações com asterisco têm, em média, 2.878 permissões. As 605 sem ele têm 15 [@yeboah2026, p. 10]. Quem pega a aplicação **do meio** da fila encontra 9 concedidas e 1 necessária: sobra de 89%, e não de 99,65%. As duas contas são verdadeiras. A primeira descreve o ecossistema, e a segunda descreve o seu vizinho.

Há mais três motivos para ler com calma:

- **Quem está na amostra.** São projetos públicos, com pelo menos dez estrelas, feitos com uma ferramenta específica. Sistemas fechados de empresa podem ser melhores ou piores. O estudo não sabe.
- **O que é "necessário".** É o que a análise do código achou. Uma chamada feita por meio de uma biblioteca de terceiros escapa, como os próprios autores avisam [@yeboah2026, p. 12]. Isso infla o excesso.
- **Os números não fecham entre si.** A introdução fala em média de 418,75 permissões por aplicação, e os resultados, em 683,37. O texto diz que 93 aplicações com escalada de privilégio são 18,8% do total, mas 93 em 789 são 11,8%. É um manuscrito que ainda não passou pela versão final. Usamos aqui os totais e as medianas da seção de resultados, que conferem com a conta.

Você também vai encontrar relatórios de fornecedores com frases como "as identidades usam 1% do que recebem". Eles podem estar certos. Não os usamos porque não abrem o dado nem o método, e porque quem publica vende o conserto.

O que fica, somando tudo? Excesso é **comum** em toda parte onde alguém mediu. O tamanho dele depende menos da competência de quem programa e mais de duas escolhas da plataforma: o padrão de quem não decide e a facilidade de pedir tudo com um sinal só.

## Meça na sua própria máquina
Dá para repetir a experiência sem nuvem nenhuma. O SQLite, o banco que já vem com o Python, chama uma função sua a cada tabela e coluna que um comando toca, e obedece à resposta. A documentação sugere esse recurso para rodar comandos de origem não confiável, e recomenda começar negando tudo [@sqliteauth]. Aqui ele serve a duas coisas: primeiro **anota**, depois **impede**.

```python rodar
import sqlite3

LER = sqlite3.SQLITE_READ
banco = sqlite3.connect(":memory:")
banco.executescript("""
    create table emprestimo (dia text, livro int);
    create table leitor (id int, nome text, telefone text);
    create table inventario (livro int, prateleira text);
    insert into emprestimo values ('seg', 1), ('seg', 2);
""")


def relatorio(mes):
    banco.execute("select dia, count(*) from emprestimo group by dia").fetchall()
    if mes == 1:
        banco.execute("select livro from inventario").fetchall()


usado = set()


def anota(acao, tabela, coluna, base, gatilho):
    if acao == LER and coluna:
        usado.add((tabela, coluna))
    return sqlite3.SQLITE_OK


banco.set_authorizer(anota)
for mes in [10, 11, 12]:
    relatorio(mes)
print("Usado em três meses:", sorted(usado))


def confere(acao, tabela, coluna, base, gatilho):
    if acao == LER and coluna and (tabela, coluna) not in usado:
        print("  barrado:", tabela, coluna)
        return sqlite3.SQLITE_DENY
    return sqlite3.SQLITE_OK


banco.set_authorizer(confere)
for mes in [12, 1]:
    print("Mês", mes)
    try:
        relatorio(mes)
        print("  relatório pronto")
    except sqlite3.DatabaseError as erro:
        print("  parou:", erro)
```

O programa observou outubro, novembro e dezembro, montou a política com o que viu e passou a aplicá-la. Dezembro funcionou. Janeiro parou no inventário. Você acabou de ver, em trinta linhas, o ganho e o defeito de toda ferramenta que gera política a partir do uso. O telefone dos leitores ficou protegido sem ninguém pensar nele. E o balanço quebrou.

Repare no grão. A política nasceu com tabela **e coluna**, porque foi isso que se anotou. O registro decide a finura do corte: quem anota "acessou o banco" só consegue liberar ou proibir o banco inteiro.

## Já observei o bastante?
A pergunta prática vem em seguida: quando parar de observar? A estatística tem um resultado bonito para isso, da linha que Irving Good publicou em 1953 para outro problema: estimar o que ainda falta ver quando se sorteiam animais de uma população com muitas espécies [@good1953]. Troque espécie por permissão.

::: teorema O que ainda não foi visto se estima pelo que foi visto uma vez só
Usos chegam um a um, cada um sorteado de forma independente entre tipos de permissão com chances fixas $p_1, p_2, \dots$, que ninguém conhece. A chance de o uso de número $n+1$ ser de um tipo **nunca visto** é igual ao número esperado de tipos vistos exatamente uma vez em $n+1$ usos, dividido por $n+1$.
:::

::: demonstracao
O uso $n+1$ é do tipo $j$, e $j$ é novo, com chance $p_j (1-p_j)^n$. Somando, a chance de novidade é $\sum_j p_j (1-p_j)^n$. Já o número esperado de tipos vistos uma única vez em $n+1$ usos é $\sum_j (n+1)\, p_j (1-p_j)^n$, porque o uso único pode estar em qualquer uma das $n+1$ posições. Uma soma é a outra vezes $n+1$.
:::

Na prática: conte quantas permissões apareceram uma única vez e divida pelo total de usos. Se deu 2 em 100, espere uma surpresa a cada cinquenta usos. Parece um critério de parada perfeito. Veja o que ele faz com a biblioteca.

```python rodar
from collections import Counter


def registro(dias):
    linhas = []
    for dia in range(1, dias + 1):
        linhas += ["ler:emprestimos"] * 6 + ["gravar:relatorio"]
        if dia % 7 == 0:
            linhas.append("ler:multas")
        if dia % 30 == 0:
            linhas.append("gravar:fechamento")
        if dia % 365 == 0:
            linhas.append("ler:inventario")
    return linhas


for dias in [7, 30, 90, 364, 400]:
    visto = Counter(registro(dias))
    total = sum(visto.values())
    unicas = sum(1 for n in visto.values() if n == 1)
    print(
        f"{dias:3} dias: {len(visto)} permissões vistas, "
        f"uso novo a cada 100: {100 * unicas / total:.2f}"
    )
```

Com 90 dias, o critério diz **zero**. Com 364 dias, continua dizendo zero. No dia 365 chega a leitura do inventário. O teorema está certo. O que falhou foi a hipótese: os usos não são sorteados, eles têm **calendário**. A tarefa anual não é rara, é pontual.

Esta é a versão exata do conselho da aula. A estatística do registro responde bem sobre o que acontece ao acaso, como a permissão que só se usa quando um arquivo vem corrompido. Sobre o que tem data, ela não sabe nada, e uma pessoa com a agenda na mão sabe tudo. Por isso existem as duas etapas, e nenhuma substitui a outra.

Um trabalho com dados reais mostra que a estatística ajuda até onde o acaso alcança. Matthew Sanders e Chuan Yue pegaram 4,7 milhões de eventos de uma empresa que vendia software e usava 77 serviços da AWS com uma política de "permitir tudo". Geraram políticas a partir de janelas de 7 a 60 dias e testaram no período seguinte. Janelas maiores deixaram passar mais trabalho legítimo e também mais excesso, e a diferença entre elas foi pequena [@sanders2019, p. 10-11 do PDF]. Aquela empresa gerava muito evento repetido. A biblioteca, com um balanço por ano, é outro mundo.

## Quanto custa esperar
Falta juntar os dois lados. Cada dia de observação deixa a permissão ampla exposta. Cada dia a menos aumenta a chance de cortar algo necessário. Uma conta simples põe os dois na mesma moeda.

Chame de $\rho$ o custo diário de conviver com o excesso: a chance de vazamento por dia vezes o estrago que só existe por causa da permissão a mais. Chame de $B$ o custo de uma parada. Uma permissão necessária, usada em média $r$ vezes por dia, continua sem aparecer depois de $T$ dias com chance $e^{-rT}$, se os usos caem ao acaso. O custo de esperar $T$ dias é

$$ C(T) = \rho\,T + B\,e^{-rT} $$

::: teorema Quando vale a pena esperar
O melhor $T$ é $\frac{1}{r}\ln\frac{rB}{\rho}$ se $rB > \rho$. Se $rB \le \rho$, o melhor é não esperar nada.
:::

::: demonstracao
A derivada é $C'(T) = \rho - rB\,e^{-rT}$, e ela cresce com $T$, então $C$ tem no máximo um ponto de mínimo. Ela vale zero quando $e^{rT} = rB/\rho$, o que dá o $T$ do enunciado, positivo só se $rB > \rho$. Quando $rB \le \rho$, a derivada já começa maior ou igual a zero em $T=0$, e o custo só sobe.
:::

O programa faz a conta para quatro permissões ao mesmo tempo, com valores inventados: uma parada custa 1.000, e o excesso custa 2, 20 ou 3.000 por dia.

```python rodar
from math import exp

USOS = {"diário": 1, "semanal": 1 / 7, "mensal": 1 / 30, "anual": 1 / 365}
PARADA = 1000


def custo(dias, risco_dia):
    quebra = sum(PARADA * exp(-r * dias) for r in USOS.values())
    return risco_dia * dias + quebra


for nome, risco in [("calmo", 2), ("sensível", 20), ("sob suspeita", 3000)]:
    melhor = min(range(366), key=lambda d: custo(d, risco))
    print(
        f"{nome:13} esperar {melhor:3} dias;"
        f" custo {custo(melhor, risco):5.0f},"
        f" com 90 dias {custo(90, risco):6.0f}"
    )
```

Três situações, três respostas. No sistema calmo, vale esperar até mais que os 90 dias. No sistema que guarda dado sensível, a espera certa cai para menos de um mês, e insistir nos 90 custa quase 40% a mais. Sob suspeita de vazamento, a resposta é **zero**: corta-se agora e devolve-se o que fizer falta. A seção de decisão da aula dizia isso em palavras. A fórmula mostra onde fica a virada.

Ela mostra também o que fazer com a permissão anual. Com $r = 1/365$ e $B = 1.000$, a virada está em $rB \approx 2{,}7$ por dia. Se o excesso custa mais que isso, nenhuma espera compensa para ela: sai mais barato **perguntar** a alguém. Perguntar custa uma mensagem e vale por um ano de registro.

Os números são inventados, e a hipótese do acaso falha para o que tem data, como acabamos de ver. Use a fórmula para ordenar os sistemas, e não para defender "26 dias" em uma reunião.

# linhas
## Seis passos, e em cada um o trabalho continua
O programa da aula separa uma lista em três. Na vida real, a lista chega bagunçada, há gente dependendo dela e ninguém quer ser o autor da parada. O caminho abaixo é da aula. Ele foi montado para que, em qualquer ponto, seja possível parar sem deixar nada quebrado.

1. **Descubra de quem é.** Para cada credencial, escreva o programa, a pessoa que responde por ele e a última vez que a permissão mudou. Credencial sem dono é o primeiro achado, e costuma ser o pior.
2. **Ordene pelo alcance.** Primeiro o que altera permissões, depois o que apaga, depois o que lê dado sensível em massa. O resto espera.
3. **Observe e pergunte ao mesmo tempo.** O registro corre sozinho. A pergunta ao dono sai no primeiro dia, e não no nonagésimo.
4. **Negue no papel.** Calcule o que a regra nova decidiria, sem aplicá-la, e anote as diferenças.
5. **Retire de um programa por vez**, em horário calmo, com o dono avisado e a volta ensaiada.
6. **Ponha a data da próxima revisão** ao lado do que ficou, com o motivo.

O passo 3 merece uma pergunta bem feita. "Você ainda precisa disto?" convida ao "sim", porque a resposta não custa nada e o "não" pode custar. Prefira perguntas que tenham conteúdo: "Em que dia do ano isto roda?", "O que para se eu tirar na terça às dez?", "Quem percebe primeiro?". Quem sabe responder tem um uso raro. Quem não sabe acaba de dizer que ninguém sabe.

## Negar no papel antes de negar de verdade
O quarto passo é o que mais protege o trabalho, e muita gente o pula. A regra nova roda ao lado da antiga. A antiga decide. A nova só opina, e a opinião fica escrita.

```python rodar
atual = {
    "ler:emprestimos",
    "ler:leitores",
    "gravar:relatorio",
    "apagar:relatorio",
    "ler:inventario",
}
nova = {"ler:emprestimos", "gravar:relatorio"}
diferencas = []


def pode(acao, dia):
    if acao in atual and acao not in nova:
        diferencas.append((dia, acao))
    return acao in atual


pedidos = [
    (1, "ler:emprestimos"),
    (1, "gravar:relatorio"),
    (2, "ler:emprestimos"),
    (9, "ler:leitores"),
    (9, "ler:salarios"),
]
for dia, acao in pedidos:
    print(dia, acao, "passa" if pode(acao, dia) else "negado")
print("A regra nova teria barrado:", diferencas)
```

O pedido do dia 9 passou, porque a regra antiga ainda vale. E deixou um recado: com a regra nova, teria sido barrado. Agora existe uma pergunta concreta para fazer a alguém, com dia e hora, antes de qualquer coisa parar. O pedido de salários foi negado pelas duas e não entra na lista: ali não há diferença a investigar, e sim uma tentativa.

```svg alt="Um pedido segue para duas regras. A antiga decide e deixa passar. A nova recebe uma cópia, só anota, e as diferenças vão para uma lista" legenda="Siga as duas setas que saem do pedido. Só a de cima muda o que acontece. A de baixo produz a lista que alguém lê antes da troca."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="10" y="92" width="88" height="48" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="54" y="121" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">pedido</text><rect x="148" y="28" width="116" height="52" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="206" y="50" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">regra antiga</text><text x="206" y="70" font-size="15" text-anchor="middle" fill="#e6edf3">decide</text><rect x="148" y="152" width="116" height="52" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="206" y="174" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">regra nova</text><text x="206" y="194" font-size="15" text-anchor="middle" fill="#e6edf3">só anota</text><path d="M80 90L138.0 60.1" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M146 56L135.5 55.2L140.5 65.0z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M80 90L146 56"/></circle><path d="M80 142L138.0 171.9" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M146 176L140.5 167.0L135.5 176.8z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M80 142L146 176"/></circle><rect x="306" y="32" width="84" height="44" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="348" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">passa</text><path d="M266 54L295.0 54.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M304 54L295.0 48.5L295.0 59.5z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M266 54L304 54"/></circle><rect x="306" y="152" width="84" height="52" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="348" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">lista de</text><text x="348" y="194" font-size="15" text-anchor="middle" fill="#e6edf3">diferenças</text><path d="M266 178L295.0 178.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M304 178L295.0 172.5L295.0 183.5z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M266 178L304 178"/></circle><text x="200" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">alguém lê a lista antes da troca</text></svg>
```

A mesma ideia serve para trocar um sistema inteiro, e [aula:sombra] trata dela com mais espaço. Para permissões, há uma vantagem: comparar duas respostas de sim ou não é barato, e não há efeito colateral para isolar.

**Quando terminar.** Troque quando a lista de diferenças estiver vazia por um ciclo completo do trabalho, ou quando cada linha dela tiver uma resposta. "Ciclo completo" quer dizer que passou o fechamento do mês, se houver fechamento. Se há balanço anual, ele entra pela conversa, porque ninguém vai esperar um ano.

**Quando não dá.** Algumas plataformas só sabem negar ou permitir. O substituto é mais fraco: retire em um ambiente de teste que receba os mesmos pedidos, ou retire por uma hora em horário combinado, com alguém pronto para devolver.

## A medicina já estudou como se retira
Outra profissão tem o mesmo problema, com mais estudo e mais a perder. Pessoas idosas acumulam remédios receitados por médicos diferentes, ao longo de anos, e muitos deixaram de fazer sentido. Tirar dá medo: ninguém sabe por que o remédio está ali, e quem tirar responde pelo que acontecer. A área chama o trabalho de **desprescrever**.

Emily Reeve e colegas revisaram os métodos publicados e propuseram cinco passos: levantar tudo o que a pessoa toma, achar o que talvez não sirva, decidir com ela o que pode parar, planejar a retirada e acompanhar depois, com registro [@reeve2014]. A semelhança com os nossos seis passos não foi combinada. Três detalhes de lá melhoram o que fazemos aqui.

- **Um de cada vez.** Se dois saem juntos e algo piora, não se sabe qual foi. Vale igual para permissões, e é o motivo de "um programa por vez" que a pressa costuma derrubar.
- **O que saiu volta.** Os autores citam estudos em que uma parte importante dos remédios retirados reaparece em meses, muitas vezes porque alguém novo não sabia da decisão. Escreva **por que** a permissão saiu, no lugar onde a próxima pessoa vai pedi-la.
- **A pessoa participa desde o começo.** Ela sabe de usos que nenhum prontuário registra.

E funciona? Aqui a comparação fica mais interessante, porque existe medida. Amy Page e colegas juntaram 132 trabalhos, com 34 mil participantes. Nos estudos sem sorteio, retirar remédios aparecia ligado a uma queda enorme na mortalidade. Nos estudos com sorteio, a queda não se distinguia do acaso. Separando por tipo, os programas feitos **para cada pessoa** reduziram a mortalidade, com razão de chances de 0,62 e intervalo de 0,43 a 0,88. As campanhas educativas gerais não mudaram nada: 1,21, de 0,86 a 1,69 [@page2016].

Duas lições, com a ressalva de que credencial não é corpo e de que a transposição é nossa. A primeira: desconfie de quem mostra que "as equipes que reduziram permissões tiveram menos incidentes". Pode ser que as equipes cuidadosas façam as duas coisas. A segunda: palestra sobre menor privilégio para a empresa inteira é a campanha geral. Sentar com o dono de **um** programa, com a lista dele na mão, é o que tem chance.

## O que o registro não conta
Cada ferramenta tem os seus pontos cegos, e a documentação costuma dizê-los em letra pequena. Vale ler a da AWS com atenção, porque o padrão se repete nas outras. Os itens abaixo são das páginas lidas em 29 de dezembro de 2026.

- **O leitor de janela longa vê pouco detalhe.** A informação de "último acesso" cobre pelo menos 400 dias, para serviços. Para ações, cobre as de administração, e não as que leem e gravam os dados [@awslast2026].
- **O gerador de políticas vê até 90 dias.** Ele não identifica ações sobre os dados, como a leitura de um arquivo guardado [@awsgera2026]. Se o programa lê arquivos, o rascunho sai sem a linha principal.
- **Tentativa conta como acesso.** Os dois recursos incluem pedidos **negados** [@awslast2026; @awsgera2026]. É a falha que a aula mostrou em "Quebre de propósito".
- **Entregar um papel a outro serviço não aparece.** Essa ação, das mais perigosas da plataforma, não é registrada e não entra na política gerada [@awsgera2026]. O silêncio do registro sobre ela não significa nada.

Traduza a lista em quatro perguntas para qualquer ferramenta: até quando você enxerga? Com que detalhe? Separa o que passou do que foi barrado? Que ações você sabidamente não vê? A quarta é a que o vendedor não traz pronta.

## Duas fontes de prova, cada uma cega de um lado
Além de observar a execução, dá para ler o código. As duas abordagens erram em direções opostas, e por isso se completam.

| | ler o código | observar o uso |
|---|---|---|
| vê | o caminho que existe e nunca rodou | o que aconteceu de verdade |
| não vê | chamadas escondidas em bibliotecas | o que ainda não aconteceu |
| tende a | listar de mais, e às vezes de menos | listar de menos |
| precisa de | acesso ao código, na linguagem certa | tempo e um registro completo |
| tarefa de janeiro | aparece, se estiver no código | some |

Quando o estudo da AWS reduziu a política de cinco aplicações a partir do código e as colocou para rodar, só uma função, em 31, quebrou por culpa da redução. A causa foi uma chamada feita por uma biblioteca de terceiros [@yeboah2026, p. 12]. O resultado anima e é pequeno: cinco aplicações, escolhidas pelos autores, em que cada função faz uma coisa só. No ambiente real da AWS, um terço das funções nem pôde ser comparado, por problemas que os autores atribuem à instalação.

Há um aviso brasileiro para quem confia demais na observação. Francisco Costa, em tese na Universidade de Brasília, avaliou uma técnica com a mesma lógica do nosso programa: testar um aplicativo, anotar que recursos sensíveis ele usa e barrar o resto. O objetivo ali era outro, reconhecer versões maliciosas de um aplicativo conhecido. Nos conjuntos pequenos dos estudos anteriores, o índice que combina acertos e omissões era 0,90. Em um conjunto maior e mais variado, caiu para **0,54** [@costa2025, p. 75-76]. O conjunto maior tinha 4.076 pares de aplicativos. Duas famílias de programas maliciosos respondiam por boa parte das falhas, e o autor sugere que elas baixam conteúdo pela rede, coisa que a vigilância das chamadas sensíveis não distinguia. A leitura que levamos é da aula: limitar um programa ao que ele já fez não protege contra o mau uso do que ele **já podia** fazer.

## Dividir o programa vale mais que apertar a política
Às vezes a permissão ampla é necessária, e o que está errado é o tamanho de quem a recebe. Em 2003, Niels Provos, Markus Friedl e Peter Honeyman mostraram isso com um programa que quase todo servidor do mundo usa, o OpenSSH. Ele precisa de poder total por alguns instantes, para trocar de usuário depois da senha. Rodava **inteiro** com esse poder.

Eles cortaram o programa em dois processos. Um, pequeno, guarda o privilégio e responde a poucos pedidos. O outro, grande, conversa com a rede e não pode quase nada. Mudaram 2% das linhas existentes e escreveram cerca de três mil novas [@provos2003, p. 8 do PDF]. Contando as bibliotecas, dois terços do código passaram a rodar sem privilégio [@provos2003, p. 9 do PDF]. A estimativa de que dois terços dos erros futuros deixam de ser graves depende de supor que os erros se espalham por igual, e os autores a chamam de conta de guardanapo. O formato do ganho é o que interessa: a parte exposta à rede deixou de ser a parte perigosa.

O mesmo corte aparece hoje em outra escala. No estudo da AWS, 88,6% das aplicações davam **uma política só** a todas as funções. As poucas com uma política por função tinham, em média, 23 permissões; as de política única, 739 [@yeboah2026, p. 8, 10]. Não é prova de causa, porque quem separa políticas talvez já fosse mais cuidadoso. É um lugar barato para procurar.

Na biblioteca, o relatório e o balanço são duas tarefas com um só dono e uma só credencial. Separar em dois programas resolve o caso de janeiro melhor que qualquer janela: a credencial do balanço fica desligada onze meses, e a do relatório nunca vê o inventário.

## Depois de cortar, resista a juntar tudo de novo
Uma redução bem feita deixa um problema de presente: em vez de uma política larga, há dezenas de políticas pequenas. Alguém vai propor agrupar. A proposta é razoável, porque quem mantém noventa listas à mão erra. O perigo é o agrupamento devolver, sem alarde, o excesso que se acabou de tirar.

Vale medir antes de decidir. Para cada agrupamento, conte os papéis e as **sobras**: permissões que um programa recebe só porque um colega de grupo precisa.

```python rodar
pede = {
    "relatorio": {"emprestimos", "resumo"},
    "painel": {"emprestimos", "leitores"},
    "cobranca": {"emprestimos", "leitores", "multas"},
    "balanco": {"inventario"},
}


def excesso(grupos):
    total = 0
    for grupo in grupos:
        papel = set().union(*(pede[p] for p in grupo))
        total += sum(len(papel - pede[p]) for p in grupo)
    return total


opcoes = {
    "um papel por programa": [["relatorio"], ["painel"], ["cobranca"], ["balanco"]],
    "junta painel e cobrança": [["relatorio"], ["painel", "cobranca"], ["balanco"]],
    "um papel para todos": [list(pede)],
}
for nome, grupos in opcoes.items():
    print(f"{nome:24} {len(grupos)} papéis, {excesso(grupos)} sobras")
```

Do primeiro para o segundo arranjo, some um papel e nasce uma sobra. Do segundo para o terceiro, somem dois papéis e nascem onze. O joelho da curva está no meio. A decisão pergunta também **qual** é a sobra: o painel passar a ler multas é diferente de o balanço passar a ler leitores.

Achar o menor número de papéis que cubra todo mundo sem sobra nenhuma parece trabalho para uma máquina. É um problema difícil no sentido técnico: Jaideep Vaidya, Vijayalakshmi Atluri e Qi Guo mostraram que ele é NP-completo, e definiram versões que toleram um pouco de sobra em troca de menos papéis [@vaidya2007]. Ferramentas que propõem papéis usam aproximações. Trate a proposta como rascunho, olhe as sobras e dê a cada papel um nome que um ser humano reconheça. Papel que só se consegue chamar de "grupo 17" costuma juntar coisas que não têm relação. Quando papéis bastam e quando não bastam é a pergunta de [aula:rbac].

## O padrão decide por quem não decide
Em 2022, quase todas as esteiras do GitHub podiam escrever no repositório porque esse era o padrão [@koishybayev2022, p. 2755]. Em 2 de fevereiro de 2023, a empresa trocou: contas e repositórios novos passaram a receber permissão só de leitura. O aviso traz a ressalva que interessa a esta aula: a mudança **não afeta** quem já existia [@github2023].

Pense no que as duas frases dizem juntas. Trocar o padrão é a medida mais barata que existe, e vale para todo mundo que nasce depois. O estoque antigo fica como estava, com a permissão ampla, até alguém ir lá. O trabalho desta aula é o do estoque. O de trocar o padrão é da equipe de plataforma, e deve vir **antes**, para que o estoque pare de crescer enquanto você limpa. Quem começa pela limpeza seca o chão com a torneira aberta.

## A lista de convidados, e o campo que nasceu ontem
O padrão decide também sobre o que ainda não existe. Na Folha Viva, o relatório de cada filial recebe uma cópia da tabela de leitores. Quem a configurou, anos atrás, escreveu "todas as colunas". Em março, a equipe do cadastro criou uma coluna nova, com o telefone de emergência de quem é menor de idade. Na manhã seguinte, ela estava nos relatórios das filiais. Ninguém pediu, ninguém aprovou, e ninguém fez nada fora da regra.

Há duas maneiras de descrever o que pode passar. Uma lista do que **fica de fora** precisa adivinhar o futuro: ela barra o que alguém já imaginou. Uma lista do que **entra** não precisa. O campo novo espera do lado de fora até que alguém o chame pelo nome. É o mesmo raciocínio da festa. A portaria trabalha com a lista de convidados, porque a de barrados nunca estaria completa.

A documentação do PostgreSQL mostra a diferença em um produto real. Na replicação de uma tabela sem lista de colunas, toda coluna criada depois é enviada sozinha. Por isso uma lista que cita todas as colunas de hoje não equivale a não ter lista [@pgcolunas]. As duas copiam a mesma coisa hoje. Amanhã, não.

A mesma página traz um aviso que impede o excesso de confiança: não use esse recurso como segurança, porque quem recebe os dados com má intenção consegue obter colunas não publicadas [@pgcolunas]. A lista de colunas evita acidente. Contra quem age de propósito, a permissão de leitura precisa estar limitada na origem.

Adélia, da segurança, propôs a lista por nome para as 14 filiais. Breno, que faz os relatórios, respondeu: "Vou virar pedinte. Cada coluna, um favor". Leia a frase duas vezes. Há nela uma conta verdadeira: na lista atual, ele teria feito onze pedidos no último ano. Há também algo que ele não disse inteiro: hoje ele decide sozinho o que mostrar a uma filial, e passaria a depender da resposta de outra pessoa.

Breno e Adélia têm a mesma chefia, e nenhum dos dois manda no outro. Os caminhos eram estes.

- **Manter "todas" e avisar a cada coluna nova.** Preserva a autonomia de Breno e depende de alguém lembrar do aviso, na semana mais cheia.
- **Lista por nome, com cada pedido aprovado por Adélia.** Fecha a porta e cria uma fila com uma pessoa só.
- **Lista por nome, com duas faixas.** Coluna sem dado de pessoa: Breno inclui sozinho e registra o motivo. Coluna com dado de pessoa: o dono do cadastro responde em dois dias úteis.

Ficou a terceira. Dos onze pedidos do ano anterior, oito cairiam na primeira faixa. O que se perdeu foi velocidade nos outros três, e o trabalho, que ninguém queria, de classificar as 38 colunas existentes. Adélia cedeu em um ponto que lhe custava: deixou de ver tudo antes. Passou a ver depois, em uma lista mensal.

Falta um cuidado com o silêncio. Se em três meses não chegar pedido nenhum, a lista está perfeita ou as pessoas desistiram de pedir? Francis Flynn e a coautora mostraram, em seis estudos, que quem precisa de ajuda subestima a chance de ouvir sim, e que presta pouca atenção no quanto custa ao outro dizer não [@flynn2008]. Lemos o resumo. Os pedidos eram feitos cara a cara, e a passagem para um formulário de acesso é nossa. A consequência prática é publicar a taxa: "dos últimos 20 pedidos, 17 foram aceitos, em um dia e meio, em média". Quem vê isso pede. Quem não vê copia a planilha de um colega.

::: exercicio Três linhas de um pedido
Escreva o modelo de pedido de coluna, com no máximo três linhas para preencher, e a resposta a este pedido real de Breno: "preciso do bairro do leitor, para o mapa das filiais".
:::

::: solucao
**Modelo.** Coluna, pelo nome. Que pergunta ela responde e quem lê a resposta. Dado de pessoa: sim, não ou não sei.

**Resposta.** "Breno, bairro é dado de pessoa, porque está ligado ao cadastro. Para o mapa, a contagem de leitores por bairro resolve? Se sim, incluo hoje a contagem, com os bairros de menos de dez leitores juntos em 'outros'. Se você precisa da linha de cada leitor, me diga para quê, e respondo até quinta."

**Critérios.** O modelo cabe em três linhas? Aceita "não sei"? A resposta oferece um caminho no mesmo dia? Dá prazo para o outro? Um modelo com doze campos ensina a contornar a regra.
:::

Quem é principal muda o padrão uma vez, para todos os relatórios, e mede a espera dos pedidos ao lado do número de colunas barradas. Quem dirige olha quem espera: se só as filiais pequenas esperam, a regra é igual no papel e desigual no uso.

## O que a norma pede, item por item
O catálogo de controles do NIST trata o assunto em AC-6. O texto principal cabe em uma frase: permitir só os acessos necessários para as tarefas atribuídas, a pessoas e a processos que agem por elas. Os complementos são mais úteis que a frase [@nist80053, p. 36-38].

| complemento | o que pede | onde esta aula o encontra |
|---|---|---|
| AC-6(2) | quem tem poder usa conta comum para o resto | [aula:leiturapadrao] |
| AC-6(4) | separar domínios de processamento | dividir o programa |
| AC-6(7) | revisar privilégios em uma frequência definida e remover | a revisão periódica |
| AC-6(8) | programa não roda com mais poder que quem o chama | o alcance indireto |
| AC-6(9) | registrar o uso de funções privilegiadas | a prova de uso |

Repare que a norma deixa a frequência em branco, para a organização preencher. Quem escreve "anual" porque o vizinho escreveu perdeu a chance de pensar. A seção seguinte propõe um critério.

No Brasil, instituições autorizadas pelo Banco Central têm uma regra explícita desde dezembro de 2025. Os controles de acesso devem incluir, no mínimo, a **revisão periódica e tempestiva** das permissões, em especial as de colaboradores terceirizados. A mesma resolução pede ferramentas para tratar eventos atípicos em produção e cita, como exemplo, tentativas de acesso privilegiado à noite e em dias não úteis [@cmn4893, art. 3º]. "Tempestiva" é a palavra a sublinhar. Uma revisão anual em dia não cobre a pessoa que mudou de área em fevereiro. Este resumo não substitui a leitura da norma por quem responde pela conformidade.

## De quanto em quanto tempo revisar
Uma permissão deixa de ser necessária em um dia qualquer. Até a próxima revisão, ela sobra. Se as revisões acontecem a cada $T$ dias, a sobra dura em média $T/2$. Com revisão anual, são seis meses por permissão esquecida.

Dá para cortar esse número de dois jeitos. O primeiro é revisar mais vezes, e custa atenção, que acaba. O segundo é prender a retirada ao **acontecimento** que a tornou desnecessária: a pessoa mudou de área, o contrato terminou, o programa foi desligado. Nesse caso a sobra dura horas, e a revisão periódica fica com a função de pegar o que escapou.

Uma regra de bolso, que é da aula e não de norma: o que altera permissões ou alcança dado sensível, a cada três meses; o que escreve, a cada seis; o que lê dado comum, uma vez por ano; e o que tem prazo não precisa de revisão, porque termina sozinho. Quanto mais permissões nascem com data para acabar, menos sobra para revisar. É a ideia do desafio da aula, vista de longe.

# quebre
## Um servidor de fachada que alcançava setecentos depósitos
Em março de 2019, uma pessoa de fora copiou cerca de 30 gigabytes de pedidos de cartão do banco americano Capital One. Foram atingidas cerca de 106 milhões de pessoas nos Estados Unidos e no Canadá. O banco soube em julho, por um e-mail que alguém mandou ao seu canal de avisos [@neto2021, p. 51, 54, 56].

Nelson Novaes Neto e colegas, em parte pesquisadores e em parte funcionários de um banco brasileiro, reconstruíram o caso com documentos públicos. O caminho, em linhas gerais: um servidor voltado para a internet, que fazia papel de filtro de proteção, foi induzido a buscar a própria credencial e entregá-la. Com ela foi possível listar os depósitos de arquivos da conta e copiar o conteúdo. A denúncia fala em mais de 700 depósitos ao alcance daquela credencial [@neto2021, p. 58].

Pare nesse número. Um filtro de proteção examina pedidos que chegam da rua. Para que ele precisaria ler setecentos depósitos de dados de clientes? Os documentos públicos não respondem, e pode ter havido um motivo. O que os autores concluem é que faltaram vários controles, e a gestão de permissões com menor privilégio está entre eles [@neto2021, p. 61, 65].

Dois cuidados antes de transformar o caso em slogan.

**A permissão não foi a causa única.** Houve a falha que entregou a credencial, a falta de alerta durante a cópia e a demora de quatro meses. O regulador americano aplicou multa de 80 milhões de dólares e fundamentou a decisão em outra coisa: a falta de um processo eficaz de avaliação de risco **antes** de levar a operação para a nuvem, e a demora em corrigir [@occ2020]. A permissão ampla era um sintoma disso.

**A versão curta circula errada.** Um dos estudos que usamos resume o caso como "uma função comprometida" [@yeboah2026, p. 8]. O estudo de caso descreve um servidor. Quando você contar esta história, vá ao relato mais longo.

O que o menor privilégio teria mudado? A falha do filtro continuaria existindo. A credencial continuaria roubada. A pessoa listaria os depósitos e veria **nenhum**, ou os poucos de que o filtro precisasse. É o argumento de Saltzer em estado puro: não impede o acidente, encolhe o que vem depois.

## A revisão que aprova tudo
Uma empresa revisa as permissões todo ano. Quarenta gerentes recebem planilhas, marcam, devolvem. O auditor vê quarenta planilhas assinadas. O que mudou?

Thomas Baumer e colegas reuniram dois números que, lado a lado, incomodam. Dez especialistas em gestão de acesso estimaram que, em empresas médias e grandes, cerca de **22,8%** das autorizações são excessivas. E um estudo anterior, que eles citam e que não abrimos, encontrou em uma empresa real revisões que retiravam **1,2%** [@baumer2024, p. 239].

Faça a conta com mil permissões. Haveria 228 a retirar. A revisão tira 12. Se todas as 12 forem certas e nenhum excesso novo nascer, seriam necessárias dezenove rodadas para chegar ao fim. Com revisão anual, dezenove anos. O excesso novo nasce bem antes.

Os dois números vêm de lugares diferentes, e o primeiro é opinião de dez pessoas. A distância entre eles é tão grande que sobra conclusão mesmo com margem para erro.

O grupo foi além e fez um experimento. Cento e dois estudantes de uma universidade alemã revisaram, cada um, 160 autorizações inventadas, das quais **metade** era excessiva. A tela vinha de três jeitos: sem nada marcado, com tudo marcado para aprovar, ou com tudo marcado para retirar. O que apareceu:

- **As pessoas aprovam demais mesmo sem pressão.** Aprovaram 56%, quando o certo era 50% [@baumer2024, p. 247].
- **A revisão ajuda e não resolve.** A parcela de excesso entre o que ficou caiu de 50% para 21,6% [@baumer2024, p. 247].
- **Marcar "retirar" por padrão muda o número e não a qualidade.** As pessoas retiraram mais, inclusive o que era necessário. O acerto geral não mudou de forma que se possa distinguir do acaso [@baumer2024, p. 247].
- **Pressa custa.** Quem terminou em até seis minutos acertou 77%, contra 91% do grupo todo. Eram só seis pessoas [@baumer2024, p. 249].

Na vida real, a proporção é outra, há relação entre quem revisa e quem é revisado, e ninguém sabe a resposta certa. Os autores dizem isso, e esperam resultado pior fora do laboratório.

O que aproveitar? Não adianta pedir mais empenho. Mude o que a pessoa vê e o que se cobra dela:

1. **Mostre o último uso ao lado de cada linha.** A pergunta deixa de ser "confia nesta pessoa?" e passa a ser "por que manter o que não se usa desde março?".
2. **Mande menos linhas.** Só o que alcança algo sensível, o que nunca foi usado e o que mudou desde a última vez.
3. **Peça motivo para manter**, e não para retirar. É o inverso do que quase toda tela faz.
4. **Conte retiradas certas**, e não planilhas entregues. Plante algumas permissões sabidamente erradas e veja quantas voltam marcadas. Avise que faz isso.
5. **Proteja quem tirou.** Se a parada de dez minutos vira cobrança pública, a próxima revisão aprova tudo, com razão.

## Cortar pela média e deixar o gargalo
Uma equipe fictícia tem um painel com o número de permissões por programa. Em três meses, o número cai de 12.000 para 2.500. Há comemoração. No quarto mês, um fornecedor é invadido, e a credencial que a equipe lhe deu altera permissões. Todo o corte volta em um minuto.

O erro é o do indicador que substitui o objetivo, assunto de [aula:goodhart]. Aqui ele tem uma forma própria: as permissões mais fáceis de tirar são as mais inofensivas, porque ninguém as defende. As perigosas têm dono, urgência e história. Uma meta de contagem empurra a equipe para as primeiras.

Troque a medida. Em vez de "quantas permissões existem", pergunte **"quantas credenciais, sozinhas, alcançam o pior que pode acontecer?"**. Escreva o pior em uma linha, por exemplo "apagar os empréstimos e as cópias". Conte as credenciais que chegam lá, direta ou indiretamente. Esse número costuma ser pequeno, assusta mais do que o grande e cai devagar. Quando ele muda, mudou alguma coisa de verdade.

## A porta de emergência que virou corredor
Toda redução de permissão precisa de uma saída para o dia em que a regra estiver errada. A saída tem um nome antigo, o do alarme de incêndio atrás do vidro. O que acontece com ela depois de quatro anos de uso?

Ana Ferreira e colegas tinham os registros de um hospital no Porto. A lei portuguesa restringe laudos genéticos a um grupo definido de profissionais. Até abril de 2009, o sistema não fazia nada a respeito: dos 1.001 acessos a esses laudos, 842, ou **84%**, eram de gente de fora do grupo. Em maio entrou uma tela que avisava, citava a lei, pedia um motivo e deixava continuar [@ferreira2013, p. 48-49].

```svg alt="Duas barras. Das 5.608 tentativas de fora do grupo, 55 por cento continuaram e 45 por cento desistiram. Entre quem continuou, 40 por cento marcaram urgência, 27 por cento disseram ser do grupo e 33 por cento escreveram um texto" legenda="De maio de 2009 a dezembro de 2012, só com quem não era do grupo autorizado. A barra de baixo detalha os 3.071 que continuaram. Dados de Ferreira e colegas."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">5.608 tentativas de fora do grupo</text><rect x="14" y="38" width="204.6" height="48" rx="4" fill="#3a3312" stroke="#facc15" stroke-width="2"/><rect x="218.6" y="38" width="167.4" height="48" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="116.3" y="60" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">55%</text><text x="116.3" y="79" font-size="15" text-anchor="middle" fill="#e6edf3">continuaram</text><text x="302.3" y="60" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">45%</text><text x="302.3" y="79" font-size="15" text-anchor="middle" fill="#e6edf3">desistiram</text><path d="M14 90L14 134M218.6 90L386 134" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="6 5"/><text x="14" y="128" font-size="15" text-anchor="start" fill="#e6edf3">  </text><rect x="14" y="138" width="148.8" height="48" rx="4" fill="#3b1d22" stroke="#fb8b8b" stroke-width="2"/><text x="88.4" y="160" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">40%</text><text x="88.4" y="179" font-size="15" text-anchor="middle" fill="#e6edf3">urgência</text><rect x="162.8" y="138" width="100.44" height="48" rx="4" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="213.02" y="160" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">27%</text><text x="213.02" y="179" font-size="15" text-anchor="middle" fill="#e6edf3">sou do grupo</text><rect x="263.24" y="138" width="122.76" height="48" rx="4" fill="#2c1f40" stroke="#c084fc" stroke-width="2"/><text x="324.62" y="160" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">33%</text><text x="324.62" y="179" font-size="15" text-anchor="middle" fill="#e6edf3">texto livre</text><text x="200" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">motivo escolhido por quem continuou</text></svg>
```

Leia os dois lados. Quase metade das tentativas, 45%, **parou** diante de um aviso. Eram acessos que antes aconteciam sem ninguém ver. E mais da metade continuou: 3.071 vezes em menos de quatro anos. O motivo mais escolhido foi a opção pronta "tenho urgência" [@ferreira2013, p. 49].

Os três profissionais que mais quebravam o vidro escolhiam, cada um, **sempre a mesma resposta**, durante os quatro anos [@ferreira2013, p. 50-51]. Um deles marcava "pertenço ao grupo", e talvez devesse mesmo pertencer. Entre os textos livres, metade dizia "sou o médico do paciente e pedi o exame" [@ferreira2013, p. 49]. Isso não descreve uma emergência. Descreve o trabalho comum, com a regra escrita de outro jeito.

Os autores não acusam ninguém, e fazem bem: o registro não diz quais acessos eram indevidos. O que ele diz é que a política precisava ser revista, e que ninguém a tinha revisto. A saída de emergência funcionou como **medidor da regra**, e o medidor não estava ligado a nenhuma pessoa.

A equipe do Google escreve a mesma coisa como prática: quando uma tarefa específica precisa da porta de emergência, é sinal de que falta um caminho normal para ela. Sugerem revisar os usos na reunião semanal do time, com quem entende o contexto [@barrett2020]. E pedem que o mecanismo seja testado com regularidade, por quem vai precisar dele. A aula [aula:politicaacesso] conta outro hospital, com outro desfecho.

## Um acesso de emergência que se defende sozinho
Dos dois relatos saem cinco propriedades. O programa mostra as cinco funcionando, com o relógio passado de fora, para a saída ser sempre igual.

```python rodar
class Emergencia:
    def __init__(self, minutos):
        self.prazo, self.aberta, self.diario = minutos, None, []

    def abrir(self, quem, motivo, agora):
        self.aberta = (quem, agora + self.prazo)
        self.diario.append([agora, quem, motivo, "a revisar"])
        return f"ALARME: {quem} abriu a emergência"

    def pode(self, quem, agora):
        if self.aberta is None:
            return False
        dono, fim = self.aberta
        return quem == dono and agora < fim

    def revisar(self, numero, por, conclusao):
        if por == self.diario[numero][1]:
            return "recusado: outra pessoa precisa revisar"
        self.diario[numero][3] = f"{conclusao} ({por})"
        return "revisado"


vidro = Emergencia(minutos=60)
print("antes:", vidro.pode("Rute", 0))
print(vidro.abrir("Rute", "balanço parado, chamado 812", 5))
print("no prazo:", vidro.pode("Rute", 30))
print("outra pessoa:", vidro.pode("Caio", 30))
print("vencido:", vidro.pode("Rute", 65))
print(vidro.revisar(0, "Rute", "tudo certo"))
print(vidro.revisar(0, "Davi", "criar permissão de janeiro"))
print(vidro.diario[0])
```

- **Fechado por padrão.** Antes de abrir, a resposta é não.
- **Abre sem pedir licença, e faz barulho.** Quem está em uma emergência não espera aprovação. O alarme substitui a aprovação.
- **Vale para uma pessoa.** Caio não aproveita a porta que Rute abriu.
- **Fecha sozinho.** Aos 60 minutos, acabou, mesmo que ninguém lembre.
- **Outra pessoa revisa, e a revisão termina em decisão.** A conclusão ali não é "tudo certo". É "criar permissão de janeiro".

A última linha é a que os hospitais ensinam. Se a revisão só pode concluir "justificado" ou "injustificado", a porta vira corredor. Dê a ela um terceiro resultado: **a regra está errada**.

Uma escolha difícil ficou de fora do código. Se há um uso sem revisão, a porta deveria abrir de novo? Travar protege contra o abuso e pode prender alguém do lado de fora no pior momento. Esta aula escolhe abrir e aumentar o barulho. Para dado que não se desfaz depois de visto, a escolha contrária é defensável.

Duas coisas o exemplo não mostra. A credencial de emergência precisa funcionar quando o sistema de identidade **está fora do ar**, porque esse é um dos dias em que ela será usada. E ela precisa ser ensaiada, com data marcada. Uma chave guardada há três anos, que ninguém testou, é uma esperança.

## A credencial mais perigosa tem nome: Dalva
A medida que troca "quantas permissões?" por "quantas credenciais alcançam o pior?" chegou à Folha Viva. Adélia, da segurança, escreveu o pior em uma linha, "apagar os empréstimos e as cópias", e contou quem consegue fazer isso sem pedir ajuda a ninguém. Deu seis: a conta de Dalva, a da diretora Quitéria, uma conta de suporte que várias pessoas usam, a de um fornecedor e as de dois programas.

Ela começou por Dalva, que usa a dela todos os dias. Mandou uma mensagem curta: "Por política de segurança, seu acesso de administradora será removido na sexta".

Dalva montou o sistema de empréstimos há onze anos. Leu duas vezes e foi até a mesa de Adélia. "Onze anos. Nunca perdi um livro. O que foi que eu fiz?"

### A pergunta merecia resposta
Ela não fez nada, e essa é a parte que a mensagem escondeu. O princípio nunca falou de confiança. Saltzer pensava em acidente e em quanto se investiga depois. Se alguém roubar a senha de Dalva, o ladrão não herda o cuidado dela. Herda o alcance.

Dalva tem um motivo prático, também. No último ano, foi chamada nove vezes entre 22h e 6h, e resolveu quase tudo em dez minutos porque não precisou acordar ninguém. Quem tira o acesso sem falar disso está transferindo as madrugadas para alguém que ainda não sabe.

E há o que ela não disse inteiro. Naquele prédio, o acesso de administradora virou uma espécie de cargo. Perdê-lo por mensagem, em uma lista de seis em que ela foi a primeira, soa como rebaixamento.

Jennifer Marr e Stefan Thau estudaram o que acontece com o desempenho de quem cai de posição. Entre jogadores profissionais de beisebol, quem tinha status alto e o perdeu passou a jogar pior; quem tinha pouco, não. Um experimento em grupo repetiu o padrão. Em outro, pessoas de status alto recuperaram a qualidade depois de reafirmar o que valorizavam em si [@marr2014]. Lemos o resumo. Acesso a sistema não é classificação de atleta, e a passagem é nossa. Ela sugere um cuidado: a perda pode custar mais trabalho justamente em quem mais sabe, e **reconhecer o que a pessoa é, com fatos, faz parte do corte**.

### Abrir exceção para quem merece?
Foi a primeira ideia de Quitéria: "Deixa a Dalva. Os outros cinco saem". Parece justo e resolve a semana. Em troca, a exceção ensina que o acesso mede apreço, e cada pessoa que perder o seu saberá quanto vale para a casa.

Adélia refaz a ordem. O primeiro acesso a sair é o da **diretora**, que não o usava havia 400 dias. Quitéria conta isso na reunião geral, em duas frases. No mesmo dia saem o do fornecedor e a conta de suporte. Os dois programas são divididos na semana seguinte. Dalva fica por último e desenha a própria parte.

O resultado é a porta de emergência da seção anterior, com a mão dela. No dia a dia, uma conta comum. Quando precisa, ela abre o acesso maior sozinha, por uma hora, sem esperar ninguém. A abertura avisa Adélia, e alguém lê o motivo no dia útil seguinte. Dalva escreve o passo a passo das nove madrugadas e ensina Edilson, que passa a poder abrir também.

**O que custou.** Quatro minutos a mais em cada chamado noturno: com nove por ano, 36 minutos. Isso é pouco. O resto pesou mais. Dalva passou a ter o trabalho lido por quem entende menos do sistema do que ela, falou pouco nas reuniões daquele mês e disse a Adélia que a primeira mensagem ainda doía. As credenciais que alcançavam o pior o tempo todo foram de seis para **zero**.

::: exercicio A mensagem para Dalva
Reescreva "Por política de segurança, seu acesso de administradora será removido na sexta". Ela precisa caber em seis linhas. Depois diga em que ordem você trataria as seis credenciais e por quê.
:::
::: solucao
"Dalva, posso passar aí às 14h? Seis contas conseguem hoje apagar os empréstimos e as cópias, e a sua é uma delas. Se qualquer uma for roubada, perdemos tudo, e isso não depende do cuidado de quem usa. A primeira a sair é a da Quitéria, na segunda. A sua muda por último, com um jeito de você abrir sozinha de madrugada. Quero desenhar isso com você, porque só você sabe o que aconteceu nas nove chamadas do ano."

Ordem: quem não usa e tem poder, depois as contas de fora e as partilhadas, depois os programas, e por fim quem depende do acesso para trabalhar.

**Correção, de 0 a 5.** Explica o risco pela credencial, e não pela pessoa (1). Mostra que a regra alcança a chefia primeiro (1). Resolve a madrugada antes de cortar (1). Pede algo que só ela sabe (1). A conversa acontece antes da data, e não depois (1).
:::

**Um degrau acima.** Quem é principal começa a lista pela diretoria, sempre, e traz ao lado de cada credencial o último uso: poder sem uso no alto da casa é o corte mais barato e o que mais ensina. Quem dirige pergunta de onde veio a ideia de que acesso é cargo. Quitéria pediu o dela na primeira semana de trabalho, "para o caso de precisar". Nunca precisou. Todo mundo viu o pedido.

## Quem paga pela porta fechada
Sara Sinclair entrevistou e observou 52 pessoas em quatro organizações dos setores financeiro, de software e de saúde. A conclusão do doutorado é seca: a prática do controle de acesso é, na melhor das hipóteses, disfuncional, porque os modelos supõem um mundo que não existe [@sinclair2013]. Do trabalho lemos o resumo.

A redução de permissões tem custos que raramente aparecem na planilha de quem a propõe.

**A espera cai sobre quem tem menos voz.** A diretora que perde um acesso liga e o recebe de volta. A pessoa terceirizada do turno da noite abre um chamado e perde a madrugada. Meça o tempo de resposta por grupo, e não só a média.

**A falta vira gambiarra.** Quem não consegue trabalhar com a própria conta pede emprestada a de alguém. O resultado é pior que o de partida: o acesso continua, e agora o registro mente sobre quem fez.

**A prova de uso é também um registro de gente.** O que mostra que um programa leu uma tabela mostra que uma pessoa trabalhou às 23h, e com que ritmo. Diga para que o registro serve, limite quem o lê e apague no prazo. Usá-lo depois para avaliar desempenho destrói a confiança de que a revisão precisa. A aula [aula:dadospessoastime] trata disso.

**Reduzir pode ser usado contra alguém.** Tirar acessos de uma pessoa em conflito com a chefia, em nome da segurança, é um abuso conhecido de qualquer controle. O antídoto é o critério: a lista nasce do uso e do alcance, vale para todos, e quem perde o acesso recebe o motivo e um caminho de volta.

## Quando não usar esta receita
- **Sob suspeita de vazamento.** Corte primeiro. A observação de 90 dias, aí, é observação do invasor.
- **Quando a permissão pode ser trocada por outra coisa.** Um programa que não existe mais não precisa de menos privilégio. Precisa ser desligado.
- **Em sistema prestes a sair do ar.** Se ele morre em dois meses, corte só o que altera permissões e gaste o esforço na saída.
- **Onde a falta mata.** Em cuidado de saúde, transporte e energia, o erro de negar pode ser pior que o de permitir. Comece pelo que escreve e pelo que altera, e deixe a leitura urgente com porta de emergência generosa e bem lida.
- **Em equipe de duas pessoas, com o método inteiro.** Seis passos para três credenciais é teatro. Faça a pergunta, tire o que ninguém defende e ponha data no resto.

# agora
## Noventa minutos na segunda-feira
**Vinte minutos: escolha uma credencial.** Só uma, a de maior alcance que você conhece. Anote o programa, a pessoa que responde e o que ela pode fazer. Se ninguém souber quem responde, pare aqui: você achou o trabalho da semana.

**Trinta minutos: monte três colunas.** Concedido, usado nos últimos 90 dias, e motivo declarado. Preencha as duas primeiras com o registro. Deixe a terceira em branco.

**Vinte minutos: faça as perguntas.** Mande ao dono só as linhas sem uso, cada uma com uma pergunta que tenha data: "em que dia do ano isto roda?". Dê prazo de resposta e diga o que acontece sem ela.

**Vinte minutos: escreva a volta.** O comando exato que devolve a permissão, quem pode rodá-lo e em quanto tempo. Rode uma vez, agora, em ambiente de teste. Sem volta ensaiada, não há retirada.

A retirada em si fica para outro dia. Quem tenta fazer tudo na segunda costuma terminar devolvendo tudo na terça.

## A ficha de uma permissão, preenchida
É o documento mais curto que sustenta uma auditoria. Uma linha por permissão que fica. O exemplo é da rede fictícia da aula.

| campo | exemplo |
|---|---|
| quem recebe | programa do balanço |
| o quê | ler `inventario`, coluna `livro` |
| para quê | contagem anual de acervo |
| quem responde | Rute, coordenação de acervo |
| prova de uso | rodou em 4, 5 e 6 de janeiro |
| vale até | 6 de janeiro, com renovação pedida em dezembro |
| se faltar | o balanço para; ninguém do público percebe |
| como devolver | chamado com o nome da permissão; dez minutos |
| próxima revisão | dezembro |

O campo que mais muda decisões é "se faltar". Ele obriga a dizer quem sofre e quanto. Permissões para as quais ninguém sabe preencher esse campo são as candidatas mais fortes a sair.

## O recado que evita metade das brigas
A mensagem que anuncia a redução decide o tom dos três meses seguintes. "Por razões de segurança, estamos removendo acessos desnecessários" informa pouco e soa como acusação. Uma versão melhor diz cinco coisas, nesta ordem.

1. **O que vai mudar, e quando.** "Na terça, dia 12, às 10h, o programa de relatórios deixa de poder apagar arquivos."
2. **Por que este.** "Ele não apaga nada há um ano. Se a credencial vazar, hoje ela apaga tudo."
3. **O que não muda.** "O relatório diário continua igual."
4. **O que fazer se algo parar.** "Ligue para este número. A devolução leva dez minutos e não precisa de justificativa por escrito."
5. **O que queremos saber.** "Se ele apaga algo em alguma data do ano, responda até sexta."

O quarto item é o que compra paciência. Devolver **primeiro** e perguntar depois custa pouco: a permissão já existia ontem. Exigir formulário de quem está com o serviço parado ensina todo mundo a responder "preciso" na próxima pergunta. E conte as devoluções em voz alta. Uma equipe que nunca devolveu nada provavelmente cortou pouco, ou não está ouvindo.

## Exercícios
::: exercicio 1. Excesso, falta e o que o registro mostra
Um programa tem concedidas as permissões A, B, C, D e E. A tarefa precisa de A, B, C e F. Em 90 dias, o registro mostra uso de A, B e D. Diga o excesso, a falta, o que uma política copiada do registro quebraria e o que ela manteria sem precisar.
:::

::: solucao
Excesso: $G \setminus N = \{D, E\}$. Falta: $N \setminus G = \{F\}$, e o programa já deve estar falhando em algum lugar por causa dela. A política copiada do registro seria $\{A, B, D\}$. Quebraria C, que é necessária e não foi usada na janela. Manteria D, que foi usada sem ser necessária. Só E sai certo. Um acerto, um erro barulhento e um erro silencioso.
:::

::: exercicio 2. Quanto vale o silêncio
Uma permissão não foi usada em 180 dias. Se os usos caem ao acaso, que frequência ainda é compatível com esse silêncio, com o critério de 5%? E se a permissão serve ao fechamento de cada trimestre, qual é a chance de 180 dias de silêncio?
:::

::: solucao
Pela regra do três, até $3/180 \approx 1{,}7\%$ por dia, ou cerca de um uso a cada 60 dias.

No segundo caso, a pergunta muda. Qualquer janela de 180 dias seguidos contém pelo menos um fim de trimestre, então o silêncio seria **impossível** se o fechamento usasse mesmo a permissão. Aqui o registro prova: ela não serve ao fechamento. O calendário, que atrapalhou no caso do balanço, desta vez ajuda. A lição é escolher a janela maior que o maior ciclo conhecido.
:::

::: exercicio 3. A ordem da limpeza
Você tem tempo para tratar duas destas quatro permissões do mesmo programa. (a) Ler 40 tabelas de estatística pública, sem uso há um ano. (b) Assumir o papel de administração, usado uma vez em 90 dias. (c) Apagar arquivos de cópia de segurança, sem uso. (d) Ler o cadastro com telefone, usado todos os dias. Quais e por quê?
:::

::: solucao
Primeiro (b): pelo alcance, ela vale por todas as outras, e o uso único merece uma conversa. O que foi feito naquele dia? Quase sempre cabe em uma permissão menor. Depois (c): quem apaga as cópias transforma um incidente em perda definitiva, e não há uso a proteger.

A (a) é a que mais melhora o indicador, com 40 linhas a menos, e quase não muda o risco. É a armadilha de quem conta permissões. A (d) é necessária como **leitura do cadastro**, e o telefone talvez não. Anote para a rodada seguinte: cortar por coluna.
:::

::: exercicio 4. Prove que dividir não piora
Um programa com permissões $G$ é dividido em dois, com $G_1$ e $G_2$, tais que $G_1 \cup G_2 = G$. Um invasor toma um dos dois. Mostre que ele nunca alcança mais do que alcançaria antes. Diga uma condição sem a qual a prova falha.
:::

::: solucao
O alcance é **monótono**: com menos permissões de partida, não se chega a nada que antes fosse inalcançável, porque todo caminho que usa só elementos de $G_1$ também existe em $G$. Como $G_1 \subseteq G$, o alcance de $G_1$ está contido no de $G$. O mesmo vale para $G_2$.

A condição escondida é que a divisão não crie **permissões novas**. Os dois programas precisam conversar, e o canal entre eles é uma permissão que não existia. Se $G_1$ puder pedir a $G_2$ qualquer coisa, o invasor alcança tudo pelo pedido. No OpenSSH, o processo com privilégio responde só a uma lista curta, conforme a etapa em que a conexão está. É essa lista que sustenta a prova.
:::

::: exercicio 5. Refaça a conta da manchete
Três aplicações têm, concedidas e necessárias: 9 e 1; 4 e 4; 5.000 e 3. Calcule o percentual de permissões desnecessárias somando tudo e a mediana dos percentuais. Escreva a frase honesta para a diretoria.
:::

::: solucao
Somando: 5.013 concedidas e 8 necessárias, 99,8% desnecessárias. Por aplicação: 88,9%, 0% e 99,9%. A mediana é 88,9%.

Uma frase honesta: "das nossas três aplicações, uma está no mínimo, uma tem oito permissões a mais, e uma pede quase tudo o que existe; é por esta que vamos começar". Ela tem os mesmos dados da manchete e diz o que fazer.
:::

::: exercicio 6. O custo de esperar
O excesso custa 10 por dia e uma parada custa 500. Uma permissão necessária é usada em média uma vez por semana, ao acaso. Quanto esperar? E se ela for usada uma vez por ano?
:::

::: solucao
Semanal: $r = 1/7$, $rB = 500/7 \approx 71{,}4$, maior que 10. Então $T = 7 \ln(7{,}14) \approx 13{,}8$, umas duas semanas.

Anual: $rB = 500/365 \approx 1{,}37$, menor que 10. Não vale esperar por ela: pergunte ao dono. A fórmula não diz para cortar sem perguntar. Diz que o registro é um jeito caro de obter esta informação.
:::

::: exercicio 7. A tela da revisão
Uma ferramenta mostra ao gerente: nome da pessoa, nome técnico da permissão, e dois botões, com "aprovar todos" no alto. Aponte três problemas e redesenhe a linha. Que medida mostraria que a tela nova é melhor?
:::

::: solucao
Problemas: o nome técnico não diz o que se pode fazer; falta o último uso; "aprovar todos" transforma a revisão em um clique. Linha nova: "Caio **pode apagar** os relatórios de todas as unidades. Último uso: nunca. Recebeu em março de 2023, para a migração, que acabou. [Retirar em 7 dias] [Manter, porque...]".

A medida **não** é a quantidade de retiradas. O experimento de Baumer mostra que dá para aumentar as retiradas sem melhorar o acerto. Plante permissões sabidamente erradas e outras sabidamente certas, e compare as duas taxas antes e depois.
:::

## Um caso de qualificação: quatro relatórios que não combinam
A rede fictícia Clínicas do Vale tem 14 unidades, 600 pessoas e 90 programas. Uma auditoria pediu "adequação ao menor privilégio em 60 dias". Você recebe quatro documentos.

1. **Ferramenta de análise.** "96% das permissões concedidas não foram usadas em 90 dias." Cinco programas concentram 80% delas.
2. **Equipe de plantão.** No trimestre, houve 41 usos do acesso de emergência. Em 29 deles, o motivo foi "integração parada", do mesmo programa de exames.
3. **Coordenação de enfermagem.** Uma redução feita no ano passado tirou a leitura de alergias do turno da noite por três horas. Ninguém se feriu. A confiança na segurança acabou.
4. **Fornecedor do sistema de exames.** O contrato exige que o programa dele rode com poder de administração. "Sem isso, não damos suporte."

A auditoria quer uma data. A diretoria quer um número.

**Pedido.** Em até três páginas: o que os 96% provam; a ordem de ataque; o que fazer com o plantão, a enfermagem e o fornecedor; o que responder à auditoria; e que três medidas acompanhar. Diga também o que você **não** vai fazer.

::: solucao
**Os 96%.** Provam que existe muito excesso na soma, e que ele mora em cinco programas. Não provam que 96% podem sair: 90 dias não viram tarefa anual, e o número não separa ler de alterar. A frase útil é "cinco programas, comecemos por eles".

**A ordem.** Pelo alcance: o que altera permissões, nos cinco. Depois o que apaga. Leitura clínica fica por último, com negação no papel por um ciclo completo. Também é defensável começar pelo programa de exames, porque ele aparece em dois documentos.

**O plantão.** Vinte e nove em 41, ou 71%, com o mesmo motivo. Não é emergência, é uma permissão que falta ou um defeito. Conserte isso primeiro: é rápido, melhora a vida de alguém e devolve à porta de emergência o significado.

**A enfermagem.** O relato traz a informação mais importante do conjunto. A falta, ali, pode ferir. Reconheça o erro do ano passado por escrito, inclua a coordenação na escolha da ordem e prometa uma volta de poucos minutos, a qualquer hora, **demonstrada** antes da primeira retirada.

**O fornecedor.** Peça a lista do que o programa faz e a justificativa de cada item. Enquanto a resposta não vem, limite pelas outras direções: máquina de origem, horário, registro de tudo. Leve a cláusula para a renovação. Recusar o contrato amanhã seria coragem com o risco dos outros. Aceitar em silêncio também não serve: o desvio entra no registro de riscos, com dono e data.

**A auditoria.** Não prometa "adequação". Prometa, em 60 dias, os cinco programas sem poder de alterar permissões, a porta de emergência com revisão semanal e um plano datado para o resto.

**Três medidas.** Quantos programas alcançam a alteração de permissões; parcela dos usos de emergência que virou regra ou conserto em até 30 dias; tempo para devolver uma permissão tirada por engano, no pior turno.

**O que não fazer.** Não publicar o percentual de permissões removidas como meta. A equipe o atingiria tirando leituras inofensivas.

**Critérios de correção.** Separar o que o número prova do que sugere (20%). Ordenar por alcance e por quem sofre com a falta (25%). Tratar a emergência como sintoma (15%). Lidar com o fornecedor sem bravata e sem rendição (20%). Responder à auditoria com compromisso que se verifica (10%). Dizer o que ficou de fora e o que mudaria a recomendação (10%).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Perguntas com data ("em que dia do ano isto roda?") revelam mais usos raros que a pergunta comum ("você ainda precisa disto?")?

**Método.** Escolha uma organização com pelo menos cem permissões sem uso no último trimestre. Sorteie, para cada permissão, qual das duas perguntas o dono recebe. Compare a parcela de respostas que apontam um uso futuro específico. Acompanhe por um ciclo do trabalho e veja quais usos aconteceram.

**Dado.** As respostas, o registro de uso e as permissões devolvidas depois da retirada.

**Ameaças à validade.** O mesmo dono pode receber as duas formas e comparar; sorteie por dono, e não por permissão, se houver poucos. Uma resposta detalhada pode ser inventada, e só o acompanhamento separa. Uma organização só não representa as outras.

**Ética.** As respostas não podem servir para avaliar quem respondeu. Diga isso no convite e cumpra.

# lembrar
## O que está firme e o que é aposta
**Firme.** O argumento de Saltzer: menos privilégio encolhe o dano e a investigação. O excesso é comum onde alguém mediu. O padrão da ferramenta decide por quase todo mundo. O registro de uso não vê tarefa com data.

**Provável.** Dividir programas rende mais que apertar a política de um programa grande. Mostrar o último uso melhora a revisão. As duas ideias têm apoio em observação e em casos, sem teste controlado que a gente tenha encontrado.

**Aposta.** Os prazos: 90 dias, três meses, um ano. Nenhum deles saiu de medida. Trate-os como ponto de partida e corrija com o que aparecer.

## Antes, depois ou perguntando
::: debate Quem deve dizer o que é necessário?
**O código.** Quem trabalha com análise antes da publicação sustenta que esperar o uso é tarde: a permissão ampla já esteve no ar. Yeboah-Duako e Datta fazem esse argumento contra as ferramentas que só olham o que já foi instalado [@yeboah2026, p. 2].

**O registro.** Sanders e Yue tratam o assunto como equilíbrio entre dois erros, medem ambos e mostram que a mineração do registro acerta os dois lados no dado deles [@sanders2019]. O grupo de Ka Lok Wu segue a mesma linha com um método que aperta uma regra existente sem negar nada do que o registro mostra como legítimo [@wu2026, p. 1].

**A pessoa.** Quem estuda as revisões mostra que ela decide mal quando decide sozinha, cansada e sem informação [@baumer2024].

**Quando cada um tem razão.** O código, para o que ainda vai nascer. O registro, para o que já roda e se repete. A pessoa, para o que tem data, para o que é grave e para o que nenhum dos dois explica. A aula defende os três nesta ordem, e desconfia de quem vende um só.
:::

## Problemas em aberto
::: aberto Quanto do excesso se transforma em dano?
Os estudos contam permissões que sobram. Não encontramos, nesta busca, um que ligue o tamanho do excesso ao prejuízo de incidentes reais. O estudo da AWS classifica permissões por tipo de ataque possível e diz com clareza que é uma aproximação [@yeboah2026, p. 9].

**Como investigar.** Pegar relatos públicos de incidentes que descrevam a credencial usada e estimar o que ela alcançava e o que alcançaria com o mínimo. **Ameaça:** só se publica o incidente grande, e o excesso parecerá sempre culpado.
:::

::: aberto Como limitar um programa cujo trabalho muda a cada pedido?
O princípio supõe que a tarefa é conhecida. Schneider já apontava a dificuldade de saber o que uma extensão deveria fazer [@schneider2003, p. 210-211]. Um assistente que escolhe as próprias ações leva isso ao extremo. A aula [aula:menorprivagente] começa daí.

**Como investigar.** Comparar permissão fixa por programa com permissão concedida por pedido, e medir trabalho interrompido e ações indevidas. **Ameaça:** tarefas de laboratório têm fim claro, e as reais não.
:::

::: aberto Uma pessoa revisa melhor com ajuda de uma máquina, ou só mais rápido?
No experimento de Baumer, a tela com tudo marcado para aprovar economizou cerca de um quarto do tempo e não piorou o acerto. Metade das autorizações, porém, era excessiva, e isso não se parece com a vida real [@baumer2024, p. 247-248].

**Como investigar.** Repetir com 5% e 20% de excesso, com profissionais e com sugestões que às vezes erram. **Ameaça:** quem sabe que está em um experimento revisa com mais cuidado.
:::

## O que faria esta aula mudar de conselho
Se um estudo mostrasse que organizações com menos excesso sofrem o **mesmo** dano por incidente, o esforço deveria ir para detecção e recuperação. Se a retirada errada se revelasse frequente e grave em saúde ou energia, a ordem do trabalho mudaria: primeiro a volta rápida, depois a redução. E se as plataformas passassem a negar por padrão também no estoque antigo, metade desta aula viraria história.

## Para levar
- Compare concedido, usado e **necessário**. O terceiro só aparece conversando.
- Comece pelo que altera permissões. Contar linhas engana.
- Corte pela direção barata: ação, objeto, tempo ou condição.
- Troque o padrão antes de limpar o estoque.
- Negue no papel por um ciclo completo.
- O registro responde sobre o acaso. O calendário, pergunte.
- Uso repetido da porta de emergência é um pedido de regra nova.
- Ensaie a volta antes da ida.
- Sob suspeita, inverta tudo: corte primeiro.
