# ideia
## O ramo saiu do Git e entrou no código
O nome confunde quase todo mundo. *Branch by abstraction* quer dizer, em português, "ramificar por meio de uma abstração". Quem ouve *branch* procura um ramo no Git, e a técnica existe para que ele não seja preciso.

Paul Hammant pôs a técnica no papel em 2007, dizendo que ela já era antiga e que o nome vinha de um colega, Stacy Curl. O exemplo dele é a troca de uma biblioteca de acesso a banco usada por milhares de classes. A reação comum seria: "isso vai quebrar o projeto por semanas, abra um ramo separado". A proposta dele é fazer a separação **no código**, com tudo entrando no ramo principal a cada passo [@hammant2007].

A sequência tem seis passos. Cada um termina com o sistema funcionando e um commit no principal [@hammant2007]:

1. Criar uma abstração sobre a parte que vai mudar.
2. Fazer todo o código que usava a parte direto passar pela abstração.
3. Escrever a segunda implementação, com testes próprios.
4. Passar os usos para a nova.
5. Apagar a antiga.
6. Retirar a abstração, se ela ficou feia.

A primeira passada juntou tudo em quatro etapas. Repare no passo 6, que costuma sumir das explicações: **a abstração também pode ser andaime.** Se `calcular_frete` só existia para esconder dois motores e agora há um, talvez ela não tenha mais motivo para existir.

::: definicao Troca por abstração, nesta aula
Seja $P$ uma parte do sistema usada pelos clientes $C_1, \dots, C_n$. Uma **troca por abstração** é uma sequência de mudanças pequenas no ramo principal em que (a) todos os $C_i$ passam a usar $P$ somente por uma interface $A$; (b) uma segunda implementação de $A$ convive com a primeira por um tempo limitado; (c) o sistema pode ser publicado depois de **cada** mudança; e (d) uma das duas implementações é apagada no fim.
:::

A condição (c) separa a técnica de "refatorar com cuidado". A condição (d) a separa de "ter dois jeitos de fazer". Falta uma das duas em quase todo caso que dá errado.

```svg alt="Cinco colunas: criar, mover, conviver, trocar, apagar. O antigo existe nas quatro primeiras e o novo nas três últimas; a flag, só em conviver e trocar" legenda="Cheio: o código existe. Tracejado: não existe. A faixa amarela é o tempo em que se paga em dobro. Parar no meio dela é a forma mais comum de o método falhar."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="55" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Criar</text><rect x="24" y="42" width="62" height="40" fill="#94a3b8" opacity=".8"/><rect x="24" y="92" width="62" height="40" fill="none" stroke="#64748b" stroke-dasharray="5 4"/><text x="127" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Mover</text><rect x="96" y="42" width="62" height="40" fill="#94a3b8" opacity=".8"/><rect x="96" y="92" width="62" height="40" fill="none" stroke="#64748b" stroke-dasharray="5 4"/><text x="199" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Conviver</text><rect x="168" y="42" width="62" height="40" fill="#94a3b8" opacity=".8"/><rect x="168" y="92" width="62" height="40" fill="#34d399" opacity=".85"/><text x="271" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Trocar</text><rect x="240" y="42" width="62" height="40" fill="#94a3b8" opacity=".8"/><rect x="240" y="92" width="62" height="40" fill="#34d399" opacity=".85"/><text x="343" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Apagar</text><rect x="312" y="42" width="62" height="40" fill="none" stroke="#64748b" stroke-dasharray="5 4"/><rect x="312" y="92" width="62" height="40" fill="#34d399" opacity=".85"/><text x="55" y="67" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">antigo</text><text x="343" y="117" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">novo</text><path d="M168 146H302" stroke="#facc15" stroke-width="4"/><text x="235" y="168" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">flag no ar</text><text x="200" y="196" font-size="15" text-anchor="middle" fill="#a9b7c6">dá para publicar no fim de cada coluna</text></svg>
```

## A flag é outra ideia, e as duas se encontram
A primeira passada usou a abstração e a flag juntas. Elas resolvem problemas diferentes, e dá para usar uma sem a outra.

Jez Humble, que aplicou a técnica na ferramenta em que trabalhava, separa assim: a abstração serve para **mudar por dentro**, aos poucos; a flag serve para **esconder de quem usa** algo que ainda não está pronto. A escolha entre as duas implementações pode ficar fixa no código, decidida na montagem do programa, sem flag nenhuma [@humble2011, seção sobre a relação com outros padrões]. Uma equipe pode trocar uma classe por dia, de trinta, sem ligar nem desligar nada em produção.

A flag entra quando você quer decidir **depois de publicar**: por canal, por cliente, com volta em segundos. É uma liberdade a mais, com um custo a mais, e o resto da aula mede esse custo.

Pete Hodgson propõe olhar para duas perguntas: por quanto tempo a flag vive e com que frequência a decisão muda. Daí saem quatro famílias [@hodgson2017, seção sobre categorias]:

| Família | Para quê | Vida esperada | Na Correio do Campo |
|---|---|---|---|
| De lançamento | Levar ao ar código incompleto, desligado | Dias ou semanas | A fórmula nova do frete |
| De experimento | Comparar dois jeitos com pessoas reais | O tempo de juntar dados | Dois textos no botão "calcular" |
| De operação | Diminuir carga ou desligar uma parte em apuros | Curta, ou longa se for um freio de emergência | Parar o e-mail de aviso em dia de pico |
| De permissão | Dar uma função a alguns clientes | Anos | Coleta em casa para quem tem contrato |

A tabela evita um erro comum: tratar todas com a mesma regra. Exigir data de saída da flag de permissão não faz sentido, porque ela é parte do produto. Deixar a de lançamento sem data é o começo da dívida. Nesta aula, "flag" sem complemento é a de lançamento.

## Três lugares para o "se"
Hammant apresentou a técnica como a quarta opção de uma lista. As outras três eram separar pelo controle de versão, separar por instruções que o compilador lê (`#ifdef`, em C) e espalhar `if` pelo código [@hammant2007]. A lista ajuda a ver o que se escolhe: **em que momento a decisão entre antigo e novo é tomada.**

| Onde fica a escolha | Quando se decide | Para mudar de ideia | O que os outros veem |
|---|---|---|---|
| Ramo no Git | Na junção | Desfazer a junção e publicar | Nada, até o fim |
| Instrução de compilação | Na montagem | Montar de novo e publicar | O código, sem que ele rode |
| Abstração, montada no início | Quando o programa começa | Reiniciar com outra configuração | O código, testado todo dia |
| Abstração com flag | A cada pedido | Mudar um valor | O código, rodando para alguns |

De cima para baixo, a decisão fica mais tardia e mais barata de mudar. O preço também muda de lugar: na primeira linha ele está na junção; na última, no número de estados que o sistema pode ter em produção. Adiar uma decisão tem valor quando ainda há algo a aprender, e [aula:opcoes] faz essa conta. Se você já sabe que a peça nova vai ficar e nenhum pedido precisa voltar em segundos, pare na terceira linha. Muita flag existe porque ninguém fez essa pergunta.

## Integrar de verdade é um hábito, e não um servidor
A restrição da Correio do Campo é "o time publica todo dia". Isso supõe **integração contínua**, e o termo é usado para duas coisas.

Uma é a ferramenta que roda os testes a cada envio, assunto de [aula:ci]. A outra é o hábito: cada pessoa junta o próprio trabalho ao principal pelo menos uma vez por dia, em pedaços pequenos. O guia do programa de pesquisa DORA trata o segundo como parte da definição, e resume o que encontrou nos dados de 2016 e 2017: equipes com melhor entrega tinham três ramos ativos ou menos, juntavam ao menos uma vez por dia e não paravam para congelar o código [@dora, seção sobre como implantar].

É possível ter a ferramenta sem o hábito. Pesquisadores da UFPA, do IFPE e da Universidade de Otago examinaram 1.270 projetos abertos que usavam um serviço de integração contínua. Cerca de 60% tinham poucos envios por dia, abaixo da média de 2,36. Em 85% havia ao menos uma quebra que levou mais de quatro dias para ser consertada. Eles chamaram isso de **teatro da integração contínua** [@felidre2019, p. 1 e 2]. O corte de 2,36 é a média dos próprios projetos, então dizer que muitos ficam abaixo dele é menos dramático do que parece. O dado dos quatro dias é o que incomoda.

A troca por abstração é o que torna o hábito possível quando a mudança é grande. Sem ela, "junte todo dia" soa como um conselho para quem só faz mudanças de um dia.

## Dois jeitos de fatiar: por quem usa ou pelo que faz
A primeira passada fatiou por canal: site primeiro, balcão depois. Fowler lembra que nem sempre dá. Às vezes a troca precisa ser de uma vez para todos os clientes, e às vezes é a própria peça que se divide em funções menores, trocadas uma por uma [@fowler2014].

**Fatiar por quem usa** serve quando a peça faz uma coisa só, como calcular frete. Cada cliente passa inteiro para o lado novo. A nova precisa estar completa antes do primeiro.

**Fatiar pelo que a peça faz** serve quando ela faz vinte coisas. A equipe de Humble trocou a biblioteca de acesso ao banco assim: uma classe de repositório por vez, cada uma cuidando de um tipo de dado, com o resto do sistema sem saber qual biblioteca havia atrás. Toda consulta nova já nascia na biblioteca nova [@humble2011, seção sobre a troca de iBatis por Hibernate]. Nenhum cliente viu a nova completa, porque ela só ficou completa no fim.

A segunda forma tem uma armadilha própria. As fatias precisam ser independentes. Se gravar um pedido usa duas classes, uma de cada lado, as duas bibliotecas talvez não consigam participar da mesma transação. Antes de escolher a fatia, pergunte: *o que precisa acontecer junto?* O que precisa, muda junto.

## O que o código precisa ter antes
Humble faz uma ressalva honesta. Se o código é um emaranhado, até criar a abstração é difícil. Primeiro é preciso achar uma **costura**, um lugar onde dê para pôr a interface, e abri-la com pequenas refatorações. Em caso extremo, ele admite um ramo só para chegar a esse ponto [@humble2011, seção sobre a comparação com ramos].

Três perguntas dizem se você está pronto:

- **Todos os usos cabem na mesma interface?** Se um relatório lê a tabela de preços direto do banco, ele não cabe. Precisa mudar antes, ou ficar de fora por escrito.
- **A parte tem estado?** Cálculo puro troca de lado quando você quiser. Quem guarda dados, não. A parte "Quebre de propósito" mostra um número de guia repetido por esse motivo.
- **Existe um jeito de comparar?** Sem testes que rodem contra as duas, você saberá que a nova funciona no dia em que alguém reclamar.

Depender de uma interface, e não de uma implementação, é uma ideia de projeto que você já viu em [aula:inverter]. O que muda aqui é o motivo: a interface nasce para uma **mudança com data**, e não para uma flexibilidade imaginada.

## Vizinhas que dividem o assunto
| Aula | O que ela troca | Onde fica o desvio |
|---|---|---|
| [aula:strangler] | Um sistema inteiro, jornada por jornada | Na entrada, antes do sistema |
| Esta | Uma peça dentro do sistema | No código, em uma interface |
| [aula:sombra] | Nada ainda: compara as respostas das duas | Depois do pedido, em paralelo |
| [aula:expandir] | O formato de uma tabela | No banco |
| [aula:coorte] | Quem passa primeiro pelo novo | Na regra da flag |
| [aula:trunk] | O fluxo de ramos do time | No Git |

As cinco vizinhas podem aparecer no mesmo projeto. A migração do frete talvez comece com uma comparação em sombra, continue com uma flag por canal e termine com a retirada de uma coluna do banco. Esta aula cuida da parte do meio, e do que fica para apagar.

# imagine
## O que os registros mostram e o que escondem
**Onde acerta.** O encanador gastou o primeiro dia instalando registros, e ninguém no prédio ganhou nada com isso. O trabalho só faz sentido porque a caldeira vai ser trocada. Os passos 1 e 2 da técnica são assim: custam, não aparecem e precisam ser defendidos.

**Onde engana.** Água é água. A caldeira nova e a antiga entregam a mesma coisa, e misturar um pouco das duas no cano não faz mal. Dados não se misturam assim. Se a caldeira anotasse em um caderno quantos banhos cada andar tomou, trocar de caldeira no meio do mês deixaria dois cadernos incompletos.

**O que esconde.** Os registros ficam. Dez anos depois, há um conjunto de válvulas na parede que ninguém sabe se pode girar. O encanador que as instalou se aposentou. No prédio, válvula velha ocupa espaço. No código, cada uma é um caminho que alguém ainda pode acionar, e uma pergunta que toda pessoa nova precisa fazer.

# preveja
## "Juntou sem conflito, então está certo"
O Git compara linhas. Se duas pessoas mudaram linhas diferentes, ele junta e não reclama. Muita gente lê o silêncio como aprovação.

Rode o caso. Um ramo troca o nome da função `preco` em todos os lugares onde ela é usada. Outro ramo, aberto antes disso, cria um relatório que chama `preco`. Nenhuma linha em comum.

```shell rodar
git init -q -b principal frete && cd frete
printf 'preco() { echo $((10 + 3 * $1)); }\n' > frete.sh
printf '. ./frete.sh\npreco 5\n' > site.sh
git add . && git commit -q -m "preco do frete"
git switch -q -c renomear
sed 's/preco/calcular_preco/' frete.sh > t && mv t frete.sh
sed 's/preco/calcular_preco/' site.sh > t && mv t site.sh
git commit -q -a -m "troca o nome da funcao"
git switch -q principal && git switch -q -c relatorio
printf '. ./frete.sh\npreco 9\n' > relatorio.sh
git add . && git commit -q -m "cria o relatorio"
git switch -q principal
git merge -q renomear && git merge -q -m "junta" relatorio
echo "conflitos: $(git ls-files -u | wc -l | tr -d ' ')"
bash site.sh
bash relatorio.sh 2>&1 | sed 's/.*preco/preco/'
```

Zero conflitos, e o relatório está quebrado. Cada ramo funcionava sozinho. O defeito não estava em nenhum dos dois: nasceu na junção. Martin Fowler chama isso de **conflito semântico** e observa que nem uma junção limpa dispensa rodar os testes depois [@fowler2020, seções sobre conflitos e sobre integração].

A pesquisa brasileira é forte nesse ponto. Um grupo da Universidade Federal de Pernambuco, com colegas da Suécia e da Alemanha, montou uma ferramenta que gera testes sozinha para achar esses conflitos. Em um conjunto de 85 pares de mudanças, tirados de 51 junções reais, havia 28 conflitos; a melhor combinação encontrou nove [@dasilva2023, p. 2 e 4 do manuscrito]. Um terço, com ferramenta de pesquisa. **Achar esse tipo de defeito depois é difícil; dar a ele menos tempo para se formar é mais barato.** Essa segunda parte é a aposta desta aula, e a próxima seção faz a conta.

Há um detalhe no exemplo que vale guardar. A mudança que quebrou o relatório foi uma troca de nome, a mais inocente das refatorações. Luciana Gomes analisou mais de 507 mil junções em 530 projetos Java, na tese dela na Universidade Federal de Campina Grande. Refatorações ficaram fortemente associadas aos conflitos, mesmo depois de descontar o tamanho da mudança, e perto de 43% das junções com conflito no Git podiam ter relação com elas [@gomes2026, resumo]. O passo 2 da técnica, "fazer todos passarem pela abstração", é uma refatoração que toca muitos arquivos. Por isso ele deve ser **rápido, sozinho e direto no principal**. Feito em um ramo de três semanas, é o pior conflito do ano.

## "O ramo só atrapalha no dia de juntar"
A conta do ramo parece vir toda no fim. Christian Bird e Thomas Zimmermann mediram outra parcela no desenvolvimento do Windows: o tempo que uma mudança leva para **chegar** às outras equipes. Uma das maiores queixas das pessoas era essa demora, causada por ramos demais. Os dois simularam o que aconteceria sem os ramos de custo alto e benefício baixo. Cada mudança teria poupado 8,9 dias de atraso, em troca de 0,04 conflito a mais, em média [@bird2012].

Leia os dois números juntos. O isolamento comprava pouquíssimo conflito evitado e cobrava mais de uma semana. Enquanto a mudança espera no ramo, os outros constroem sobre a versão antiga, e o conserto de um defeito não chega a quem precisa dele. É um estudo de uma empresa só, de um produto gigante, lido aqui pelo resumo. O sinal serve para qualquer tamanho: **conte os dias de espera, e não só as linhas em conflito.**

## "No ramo eu não atrapalho ninguém"
Esta é a previsão mais gentil, e por isso a mais difícil de contestar. Quem abre um ramo longo quer proteger o time. O código pela metade fica longe. Ninguém tropeça nele.

O que o ramo protege é o **sistema de hoje**. O que ele esconde é a **informação**. Durante as três semanas, Davi não sabe que Iara está mudando a função que ele usa. A revisão não acontece, porque não há o que revisar. O teste conjunto não acontece. O risco não diminuiu: foi levado para um dia só, e nesse dia ele chega para todo mundo, inclusive para quem nem sabia do ramo.

O DORA descreve a volta do parafuso. Se revisar é pesado e demora dias, as pessoas juntam muitas mudanças em um envio só. O envio grande é mais difícil de revisar, e a revisão demora mais ainda [@dora, seção sobre obstáculos comuns]. Quem está preso nesse ciclo não abre ramo longo por falta de disciplina. Abre porque juntar custa caro. Mandar "juntem todo dia" sem mexer na revisão e na demora dos testes é pedir às pessoas que paguem esse custo dez vezes.

A troca por abstração inverte a proteção. O código pela metade fica à vista, desligado, e **os testes de todo mundo rodam com ele presente**. A equipe perde a sensação de sala fechada. Para muita gente, principalmente quem está começando, isso assusta: o rascunho fica público. Vale combinar que código desligado pode ser feio, e que comentário sobre ele é ajuda, e não julgamento.

## "É só uma flag, a gente tira depois"
Quanto tempo vive uma flag temporária? Xhevahire Tërnava acompanhou duas bases de código abertas por anos. No Kubernetes, metade das flags ainda estava lá depois de 734 dias. No GitLab, depois de 185 [@ternava2026, p. 10 e 11]. São projetos que têm processo, revisão e gente cuidando do assunto.

A mesma pesquisa contou o que entra e o que sai. No Kubernetes, entraram 5,85 por mês e saíram 4,35. No GitLab, entraram 55,52 e saíram 49 [@ternava2026, p. 7]. Os times **limpam**. Limpam um pouco menos do que criam, e a diferença se acumula por anos. É a forma mais comum de dívida: ninguém decidiu deixar, e ela ficou.

# rodar
## O que se disputa cresce com o quadrado do tempo separado
Por que juntar todo dia ajudaria? Uma resposta de senso comum é que o trabalho é o mesmo, só fatiado. A conta mostra que não é.

Iara e Davi trabalham no mesmo projeto de 400 arquivos. Cada um muda, por dia, uns 4 arquivos. Um arquivo está **em disputa** quando os dois mexeram nele sem ter visto a mudança do outro. Nem todo arquivo em disputa vira conflito, mas todo conflito nasce em um.

```python rodar
ARQUIVOS = 400  # tamanho do projeto
POR_DIA = 4  # arquivos que cada pessoa muda por dia
PRAZO = 60  # dias de trabalho


def disputados(janela):
    """Arquivos mudados pelos dois antes de juntar, em média."""
    mexeu = 1 - (1 - POR_DIA / ARQUIVOS) ** janela
    por_encontro = ARQUIVOS * mexeu**2
    encontros = PRAZO / janela
    return por_encontro, encontros * por_encontro


print("junta a cada | no encontro | nos 60 dias")
for janela in (1, 5, 20, 60):
    pior, total = disputados(janela)
    print(f"{janela:>7} dias | {pior:>11.2f} | {total:>11.1f}")
```

Compare a primeira linha com a última. As duas pessoas fazem o mesmo trabalho nos mesmos 60 dias. Juntando todo dia, passam por 2 ou 3 disputas no trimestre, uma de cada vez. Juntando no fim, encontram 82 arquivos no mesmo dia.

::: teorema A disputa e a janela
Em um projeto de $N$ arquivos, suponha que cada uma de duas pessoas muda cada arquivo, a cada dia, com chance $a$, sem relação com a outra. Se elas juntam o trabalho a cada $d$ dias, o número esperado de arquivos em disputa em cada encontro é no máximo $N a^2 d^2$, e o total em $T$ dias é no máximo $N a^2\, T\, d$.
:::

::: demonstracao
A chance de uma pessoa mudar certo arquivo em $d$ dias é $1-(1-a)^d$, que não passa de $a\,d$ (a chance de ao menos um acontecimento é no máximo a soma das chances). As duas são independentes, logo a chance de ambas mudarem o arquivo é no máximo $a^2d^2$. Somando sobre os $N$ arquivos, sai o primeiro limite. Em $T$ dias há $T/d$ encontros. Multiplicando, $\frac{T}{d}\cdot N a^2 d^2 = N a^2 T d$.
:::

O encontro cresce com o **quadrado** da janela. O total cresce com a janela. O desenho mostra por quê.

```svg alt="Dois quadrados iguais. No primeiro, todo pintado, os dois ramos se juntam uma vez. No segundo só seis quadradinhos da diagonal estão pintados" legenda="Cada ponto do quadrado é um dia de A contra um dia de B. Pintado quer dizer: nenhum dos dois viu a mudança do outro. Juntar seis vezes deixa pintado um sexto da área."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="102.0" y="22" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">junta uma vez</text><rect x="20" y="36" width="164" height="164" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><rect x="20.0" y="36.0" width="164.0" height="164.0" fill="#fb8b8b" opacity=".75"/><text x="102.0" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">dias do ramo A</text><text x="298.0" y="22" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">junta seis vezes</text><rect x="216" y="36" width="164" height="164" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><rect x="216.0" y="172.7" width="27.3" height="27.3" fill="#34d399" opacity=".75"/><rect x="243.3" y="145.3" width="27.3" height="27.3" fill="#34d399" opacity=".75"/><rect x="270.7" y="118.0" width="27.3" height="27.3" fill="#34d399" opacity=".75"/><rect x="298.0" y="90.7" width="27.3" height="27.3" fill="#34d399" opacity=".75"/><rect x="325.3" y="63.3" width="27.3" height="27.3" fill="#34d399" opacity=".75"/><rect x="352.7" y="36.0" width="27.3" height="27.3" fill="#34d399" opacity=".75"/><text x="298.0" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">dias do ramo A</text><text x="12" y="118" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 12 118)">dias do ramo B</text></svg>
```

Cada pessoa a mais piora a conta: com $k$ pessoas há $k(k-1)/2$ pares, e cada par tem o seu quadrado.

::: limite O que a conta deixa de fora
Ninguém muda arquivos ao acaso. Há arquivos que todos tocam, e a disputa se concentra neles. As pessoas conversam e se desviam umas das outras, o que diminui a disputa. E juntar tem custo fixo: esperar os testes, pedir revisão. Se cada junção custa uma hora, juntar dez vezes por dia sai caro. A conta diz que o custo de esperar cresce depressa. O tamanho certo da janela depende do custo de juntar, e por isso baratear a junção vem antes de pedir que as pessoas juntem mais.
:::

## O que foi medido em projetos reais
O modelo é um argumento. A evidência aponta na mesma direção, com ressalvas que valem a leitura.

**Tempo e tamanho andam junto dos conflitos.** Klissiomara Dias, Paulo Borba e Marcos Barreto analisaram 73.504 junções em projetos Ruby e Python. Conflitos foram mais prováveis quando a contribuição era maior, tinha mais pessoas e tinha sido desenvolvida por mais tempo. Também quando as duas contribuições mexiam na mesma fatia do sistema. E nenhum fator conseguiu prever *quantos* conflitos apareceriam [@dias2020].

**A frequência depende de onde se olha.** Um estudo de 2.731 projetos Java relata que entre 10% e 20% das tentativas de junção terminam em conflito, citando trabalhos anteriores [@ghiotto2020]. Marcela Cunha, Paola Accioly e Paulo Borba acharam que isso é otimista. Elas e ele examinaram o histórico **local** de 61 pessoas, que não aparece no repositório público. As junções escondidas eram mais frequentes que as visíveis, e a taxa de conflito, maior [@cunha2022]. Quem usa `rebase` reescreve a história, e o conflito some dela.

**Trocar ramos por flags andou junto de menos esforço.** É o estudo mais próximo desta aula, e é da Universidade Federal Fluminense. Eduardo Prutchi, Heleno Campos Junior e Leonardo Murta acharam 949 projetos abertos que adotaram uma biblioteca de flags. Em 158 deles deu para comparar antes e depois. O esforço médio de junção caiu de 87,6 para 18 linhas a cada 100 commits. O número de junções não mudou. Em 97 projetos parecidos que *não* adotaram flags, não houve diferença significativa no esforço de cada junção, o que dá mais peso ao resultado [@prutchi2021, p. 8, 14 a 19 do manuscrito].

Os autores são cuidadosos, e a aula também precisa ser. O efeito é pequeno na escala usual [@prutchi2021, p. 21 do manuscrito]. Em 30% dos projetos o esforço por junção **aumentou** [@prutchi2021, p. 16 do manuscrito]. As médias de defeitos e de tempo para consertá-los também subiram, sem diferença significativa; no grupo de comparação o tempo subiu de forma significativa, o que sugere que ele cresce com a idade do projeto [@prutchi2021, p. 23 e 24 do manuscrito]. O título do artigo fala em correlação. Um time que adota flags costuma estar mudando outras coisas ao mesmo tempo.

## A abstração tem um preço de entrada
O dia da junção cresce com o quadrado. A técnica tem custo de entrada e custo diário. Onde as duas curvas se cruzam? O programa usa o mesmo projeto e números inventados: meia hora para resolver cada arquivo em disputa, 12 horas para criar a abstração e a flag, 15 minutos por dia para manter as duas implementações.

```python rodar
ARQUIVOS, CHANCE = 400, 0.01
HORAS_POR_DISPUTA = 0.5
MONTAR = 12  # horas para criar a abstração e a flag
MANTER = 0.25  # horas por dia com as duas no ar


def ramo(dias):
    mexeu = 1 - (1 - CHANCE) ** dias
    return HORAS_POR_DISPUTA * ARQUIVOS * mexeu**2


def abstracao(dias):
    todo_dia = HORAS_POR_DISPUTA * ARQUIVOS * CHANCE**2
    return MONTAR + dias * (MANTER + todo_dia)


print("dias | ramo | abstração")
for dias in (2, 10, 30, 60, 90):
    a, b = ramo(dias), abstracao(dias)
    print(f"{dias:4} | {a:4.0f} | {b:4.0f}")
vira = next(d for d in range(1, 200) if ramo(d) > abstracao(d))
print("a abstração passa a custar menos no dia", vira)
```

Para uma mudança de dez dias, o ramo custa 2 horas e a abstração, 15. Para uma de três meses, 71 contra 36. **A virada fica no dia 42.** É por isso que a primeira passada diz para trocar direto uma peça de uso único: a técnica é para mudanças longas.

Mexa em dois números antes de acreditar no resultado. Se o arquivo mais disputado do projeto é o que você vai mudar, a chance por dia sobe e a virada vem antes. Se a abstração já existe, como na equipe de Humble, em que todo acesso ao banco já passava por uma camada própria [@humble2011, seção sobre a troca de iBatis por Hibernate], as 12 horas caem quase a zero, e a técnica ganha desde o começo. Falta na conta o que não sabemos medir em horas: o valor de publicar no meio do caminho e o risco de tudo acontecer no mesmo dia. Os dois favorecem a abstração.

## Quantas flags você terá no ar?
Dá para prever sem ferramenta nenhuma. A Lei de Little, que [aula:little] demonstra para filas, vale para qualquer coisa que entra, fica um tempo e sai. Se nascem $\lambda$ flags por mês e cada uma vive $W$ meses, o número médio no ar é

$$ L = \lambda\, W. $$

Teste com os dados do estudo de Tërnava, que publica as três quantidades [@ternava2026, p. 7, 8 e 10].

```python rodar
# (nascem por mês, vida média em dias, vistas no ar, em média)
projetos = {
    "Kubernetes": (5.85, 471.6, 102.6),
    "GitLab": (55.52, 165.7, 394.2),
}
DIAS_NO_MES = 365.25 / 12

print("projeto     previstas  contadas")
for nome, (nascem, vida, contadas) in projetos.items():
    previstas = nascem * vida / DIAS_NO_MES
    print(f"{nome:11}{previstas:>10.0f}{contadas:>10.0f}")

print("flags por mês e vida, para um time com teto de 10:")
for nascem in (2, 4, 8):
    dias = round(10 / nascem * DIAS_NO_MES)
    print(nascem, "por mês: até", dias, "dias")
```

```svg alt="Barras de flags no ar. Kubernetes: a conta diz 91 e foram contadas 103. GitLab: a conta diz 302 e foram contadas 394" legenda="A barra azul sai de uma multiplicação: quantas nascem vezes quanto duram. A amarela foi contada no código. A conta fica abaixo porque a vida média só inclui as flags que já saíram."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="16" y="34" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Kubernetes</text><text x="84" y="60" font-size="15" text-anchor="end" fill="#a9b7c6">conta</text><rect x="92" y="44" width="56.4" height="22" fill="#6aaeff" opacity=".88"/><text x="156.42000000000002" y="61" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">91</text><text x="84" y="90" font-size="15" text-anchor="end" fill="#a9b7c6">contadas</text><rect x="92" y="74" width="63.9" height="22" fill="#facc15" opacity=".88"/><text x="163.86" y="91" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">103</text><text x="16" y="132" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">GitLab</text><text x="84" y="158" font-size="15" text-anchor="end" fill="#a9b7c6">conta</text><rect x="92" y="142" width="187.2" height="22" fill="#6aaeff" opacity=".88"/><text x="287.24" y="159" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">302</text><text x="84" y="188" font-size="15" text-anchor="end" fill="#a9b7c6">contadas</text><rect x="92" y="172" width="244.3" height="22" fill="#facc15" opacity=".88"/><text x="344.28" y="189" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">394</text></svg>
```

A multiplicação chega perto e erra **para baixo** nos dois casos. O motivo ensina a medir. A vida média publicada inclui só as flags que já foram removidas. As que continuam lá, justamente as mais velhas, ficam de fora. Quem calcula "nossas flags duram em média dois meses" olhando para as que saíram se engana do mesmo jeito. Meça também a **idade das que estão no ar hoje**.

As três últimas linhas usam a lei ao contrário. Um time que aceita ter dez flags e cria quatro por mês precisa tirar cada uma em 76 dias, em média. Se cria oito, em 38. Isso transforma "vamos cuidar das flags" em uma escolha entre três números, dos quais só dois são livres. Um teto de dez, com oito novas por mês e vida de 90 dias, é uma promessa que já nasceu quebrada: o resultado seria perto de 24.

# linhas
## Quando a troca é invisível: o que precisa ser verdade
As linhas 9 a 11 escondem uma promessa: quem chama `calcular_frete` não percebe qual motor respondeu. Quando essa promessa é verdadeira? A pergunta é antiga na teoria das linguagens. John Mitchell mostrou em 1986 que, com tipos abstratos, duas implementações são equivalentes quando existe uma **correspondência** entre os comportamentos das operações de uma e de outra [@mitchell1986]. As duas podem guardar os dados de jeitos diferentes. O programa que só usa as operações não consegue distinguir.

Traduza para a flag. Uma *agenda* da flag é a lista que diz, para cada pedido, qual motor responde: antigo, novo, novo, antigo.

::: teorema Troca sem estado
Suponha que (1) os clientes só chamam as implementações pela abstração; (2) cada pedido é respondido inteiro por uma delas; (3) nenhuma guarda informação de um pedido para o outro; e (4) para toda entrada que os clientes usam, as duas dão a mesma resposta. Então as respostas são as mesmas em **qualquer** agenda da flag.
:::

::: demonstracao
Tome os pedidos $x_1, x_2, \dots$ e uma agenda qualquer. Por (1) e (2), a resposta ao pedido $i$ é $f(x_i)$ ou $g(x_i)$. Por (3), ela não depende dos pedidos anteriores nem de quem os respondeu. Por (4), $f(x_i) = g(x_i)$. Logo a resposta $i$ não depende da agenda. Como $i$ é qualquer, vale para a sequência inteira.
:::

A prova é curta, e o valor está na lista de condições. Cada defeito conhecido da técnica quebra uma delas:

| Condição | Como se quebra | Onde a aula trata |
|---|---|---|
| (1) só pela abstração | O relatório chamava a tabela direto | Primeira passada; "Quem ainda usa a antiga?" |
| (2) cada pedido inteiro em uma | A flag é lida duas vezes no mesmo pedido | "Leia a chave uma vez por pedido" |
| (3) sem memória | As duas numeram guias | "A volta que repetiu o número" |
| (4) mesma resposta | A fórmula aceita 7 kg, e a tabela dá erro | "Um teste para as duas" |

A condição (4) diz "para toda entrada que os clientes usam", e não "para toda entrada". A tabela só conhece 1, 5 e 9 quilos. A fórmula responde a todos. Elas não são iguais, e a troca é segura enquanto ninguém pedir 7. No dia em que a flag ligada permitir vender 7 quilos, **a volta deixa de ser invisível**: desligar a flag derruba esse cliente. Toda função a mais que a peça nova oferece durante a convivência encurta a sua volta.

E quando há estado? A condição passa a exigir mais.

::: teorema Troca com estado
Suponha que existe uma relação $R$ entre os estados da antiga e os da nova tal que, partindo de estados relacionados, qualquer operação dá a mesma resposta nas duas e leva a estados ainda relacionados. Se, a cada mudança da flag, o estado de quem assume for posto em um estado relacionado ao de quem sai, as respostas são as mesmas em qualquer agenda.
:::

::: demonstracao
Compare a execução com uma execução imaginária em que só a antiga responde. Mostre, por indução no número de pedidos, que o estado de quem está respondendo é sempre igual ou relacionado ao estado da antiga imaginária. No começo, é igual. Se vale antes de um pedido, a resposta é a mesma, e a relação continua valendo depois, pela propriedade de $R$. Se a flag muda, a hipótese sobre a mudança recompõe a relação. Portanto todas as respostas coincidem com as da antiga imaginária, que não depende da agenda.
:::

O teorema diz o preço de trocar algo que guarda dados: alguém precisa **recompor o estado a cada giro da chave, nos dois sentidos**. Gravar nas duas o tempo todo é um jeito. Converter na hora é outro. Os dois são difíceis de fazer certo, e [aula:migrarbanco] cuida disso. Se ninguém escreveu esse código, a flag só tem ida.

## Um teste para as duas
A condição (4) se verifica com um teste escrito uma vez e aplicado às duas implementações. Ele chama a antiga, chama a nova e compara. Trate o erro como uma resposta: se a antiga recusa um peso, isso também é comportamento.

```python rodar
def tabela_antiga(peso):
    return {1: 13, 5: 25, 9: 37}[peso]


def formula_nova(peso):
    return 10 + 3 * peso


def responde(motor, peso):
    try:
        return motor(peso)
    except Exception as erro:
        return type(erro).__name__


def comparar(pesos):
    iguais, diferentes = 0, []
    for peso in pesos:
        antes = responde(tabela_antiga, peso)
        depois = responde(formula_nova, peso)
        if antes == depois:
            iguais += 1
        else:
            diferentes.append((peso, antes, depois))
    return iguais, diferentes


print("pesos que vendemos:", comparar([1, 5, 9]))
print("pesos do dia a dia:", comparar([1, 5, 7, 9, 0]))
```

Com os pesos que a tabela conhece, tudo igual. Com os pesos do dia a dia aparecem duas diferenças, e elas são de tipos opostos. Aos 7 quilos a nova é **melhor**: responde onde a antiga quebrava. Aos 0 quilo a nova é **pior**: cobra 10 por um pacote que não existe, e a antiga, sem querer, barrava o engano com um erro.

Nenhum teste decide isso por você. Ele lista as diferenças, e cada uma pede uma frase: *aceitamos*, *consertamos* ou *não importa, e por quê*. Preste atenção especial aos erros da antiga em que alguém confia sem saber. Comparar com pedidos reais, em volume, sem afetar ninguém, é o passo seguinte, e mora em [aula:sombra].

## Leia a chave uma vez por pedido
A flag vive fora do programa e pode mudar a qualquer instante, até no meio de um pedido. O frete novo custa um pouco mais e promete entrega em dois dias. Uma função lê a flag para calcular o preço. Outra, escrita por outra pessoa, lê de novo para informar o prazo.

```python rodar
ligado = {"site": True}


def preco(novo):
    return 40 if novo else 37


def prazo(novo):
    return "2 dias" if novo else "5 dias"


def pedido_lendo_duas_vezes(no_meio):
    valor = preco(ligado["site"])
    no_meio()  # outra pessoa mexe na chave agora
    return valor, prazo(ligado["site"])


def pedido_lendo_uma_vez(no_meio):
    novo = ligado["site"]
    valor = preco(novo)
    no_meio()
    return valor, prazo(novo)


def desligar():
    ligado["site"] = False


print("lê duas vezes:", pedido_lendo_duas_vezes(desligar))
ligado["site"] = True
print("lê uma vez:   ", pedido_lendo_uma_vez(desligar))
```

A pessoa pagou o preço novo e recebeu o prazo antigo. Nenhuma versão do sistema daria essa resposta.

```svg alt="Duas linhas de tempo de um pedido. Na de cima a chave é lida antes e depois de mudar; na de baixo só antes" legenda="A linha azul é um pedido, da esquerda para a direita. A tracejada é a mudança da chave. Quem lê duas vezes pode responder com metade de cada mundo."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="20" y="44" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">lê duas vezes</text><path d="M40 66H360" stroke="#6aaeff" stroke-width="5" stroke-linecap="round"/><circle cx="110" cy="66" r="9" fill="#fb8b8b"/><circle cx="290" cy="66" r="9" fill="#fb8b8b"/><text x="200" y="98" font-size="15" text-anchor="middle" fill="#e6edf3">preço novo, prazo antigo</text><text x="20" y="144" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">lê uma vez</text><path d="M40 166H360" stroke="#6aaeff" stroke-width="5" stroke-linecap="round"/><circle cx="110" cy="166" r="9" fill="#34d399"/><text x="200" y="198" font-size="15" text-anchor="middle" fill="#e6edf3">preço novo, prazo novo</text><path d="M200 30V80M200 112V180" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="200" y="22" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">alguém desliga a chave</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">cada círculo: uma leitura da chave</text></svg>
```

Iulian Neamtiu e colegas estudaram o problema em outro lugar: programas que são atualizados sem parar de rodar. Deram o nome de **consistência de versão** à garantia de que um trecho escolhido parece executar inteiro na mesma versão, mesmo que a atualização chegue no meio [@neamtiu2008]. A flag de lançamento é uma atualização desse tipo, com menos cerimônia. A regra prática é a mesma: **decida na entrada do pedido, guarde a decisão e passe-a adiante.**

Isso tem um segundo ganho. Se a decisão viaja com o pedido, ela pode ir para o registro. "Pedido 8812, motor novo" responde em segundos à pergunta que, sem isso, consome uma tarde: *quem foi atendido pelo quê?*

Quando o pedido atravessa vários serviços, cada um com a sua leitura da flag, o problema volta maior. Mande a decisão junto com a chamada. E uma pessoa que faz três pedidos seguidos talvez deva ver o mesmo motor nos três: a escolha por pessoa, e não por pedido, é assunto de [aula:coorte].

## A decisão mora em um lugar só
A linha 10 da previsão guarda a decisão em uma linha. Hodgson recomenda dar mais um passo: separar o **ponto** em que o código se divide da **lógica** que decide [@hodgson2017, seção sobre técnicas de implementação]. O ponto pergunta "uso a fórmula nova?". A lógica sabe que isso depende do canal, do dia ou de um sorteio. Quando a regra muda, muda em um lugar.

Compare as duas formas de escrever a mesma troca:

- **Espalhada.** `if ligado("formula_nova", canal):` em nove arquivos. Apagar a flag é uma caça.
- **Na montagem.** Quem monta o programa escolhe o motor e o entrega pronto. Os nove arquivos recebem algo que sabe calcular frete, e não sabem que existe escolha. Apagar a flag é trocar uma linha.

A segunda tem um limite: se o motor é escolhido quando o programa começa, mudar a flag exige reiniciar, ou montar por pedido. Escolha pelo tempo de volta de que você precisa.

## Quem gira a chave, e o que acontece quando ela some
Hoje `ligado` é um dicionário. Quando vira um serviço, consultado pela rede, ele ganha dois problemas que a primeira passada não mostrou.

**O serviço pode cair.** O programa precisa decidir sem resposta. Há uma ordem sensata: tentar o serviço; se ele não responder, usar a última resposta conhecida; se não houver nenhuma, usar um padrão escrito no código.

```python rodar
class SemResposta(Exception):
    pass


def servico_de_flags(nome, no_ar):
    if not no_ar:
        raise SemResposta(nome)
    return {"formula_nova": True, "cobrar_seguro": True}[nome]


PADRAO = {"formula_nova": False, "cobrar_seguro": True}
ultima = {}


def ligado(nome, no_ar=True):
    """Tenta o serviço; depois a última resposta; depois o padrão."""
    try:
        ultima[nome] = servico_de_flags(nome, no_ar)
        origem = "serviço"
    except SemResposta:
        origem = "última" if nome in ultima else "padrão"
    return ultima.get(nome, PADRAO[nome]), origem


print("fórmula, serviço no ar:  ", ligado("formula_nova"))
print("fórmula, serviço caiu:   ", ligado("formula_nova", False))
print("seguro, nunca perguntado:", ligado("cobrar_seguro", False))
ultima.clear()  # o programa reiniciou durante a queda
print("fórmula, após reiniciar: ", ligado("formula_nova", False))
```

Olhe a última linha. O serviço caiu, o programa reiniciou no meio da queda, e a fórmula voltou para a tabela sem que ninguém pedisse. Para o frete, que não guarda nada, tudo bem. Para uma peça com estado, essa volta automática é a repetição de guias da parte "Quebre de propósito", na pior hora possível. **O padrão é uma decisão de projeto, e muda durante a troca:** enquanto poucos usam a nova, o padrão é a antiga; quando todos usam, passa a ser a nova, antes de a antiga ser apagada. No levantamento de Mahdavi-Hezaveh e colegas, definir o padrão foi uma das práticas mais comuns: 17 de 20 pessoas que responderam disseram usá-la [@mahdavi2021, p. 25 do manuscrito].

**Alguém pode girar a chave errada.** Uma flag muda o comportamento em produção em segundos. É poder de publicar, sem a revisão de uma publicação. Três cuidados resolvem o caso da maioria dos times: uma lista curta de quem pode mudar cada flag; um registro com quem, quando, de que valor para qual; e o mesmo aviso no canal da equipe que uma publicação faria. No mesmo levantamento, 12 de 20 registram as mudanças [@mahdavi2021, p. 25 do manuscrito]. Os outros oito, no dia do incidente, vão perguntar de mesa em mesa.

## Quem ainda usa a antiga?
O desafio da primeira passada procurou texto. A explicação avisou que isso tem limite. Dá para ir mais longe com o módulo [ast](https://docs.python.org/3/library/ast.html) do próprio Python, que lê o programa como uma árvore, e não como letras.

```python rodar
import ast

projeto = {
    "site.py": "from frete import calcular\ncalcular(5)",
    "mes.py": "from frete import tabela_antiga as t\nt(5)",
    "lote.py": "import frete\nr = frete.tabela_antiga\nr(9)",
    "nota.py": "# antes chamava tabela_antiga(\nprint('ok')",
}


def usa(texto, nome):
    """O código, e não um comentário, cita o nome?"""
    for no in ast.walk(ast.parse(texto)):
        if isinstance(no, ast.Name) and no.id == nome:
            return True
        if isinstance(no, ast.Attribute) and no.attr == nome:
            return True
        if isinstance(no, ast.alias) and no.name == nome:
            return True
    return False


print("arquivo   busca de texto   leitura do código")
for arquivo, texto in projeto.items():
    no_texto = "tabela_antiga(" in texto
    no_codigo = usa(texto, "tabela_antiga")
    print(f"{arquivo:9} {no_texto!s:16} {no_codigo}")
faltam = sum(usa(t, "tabela_antiga") for t in projeto.values())
LIMITE = 2
print("faltam", faltam, "| limite", LIMITE, "|", faltam <= LIMITE)
```

A busca de texto errou três vezes em quatro. Perdeu `mes.py`, que importou a função com outro nome. Perdeu `lote.py`, que a guardou em uma variável. E acusou `nota.py`, onde só havia um comentário. A leitura do código acertou as quatro. Ela também tem um ponto cego: um nome montado durante a execução, como `getattr(frete, "tabela_" + tipo)`. Para esse, só o registro das chamadas em produção, por um ciclo completo do negócio.

A última linha do programa é uma **catraca**. O limite vale 2 hoje, e só pode diminuir. Se alguém escrever um uso novo da antiga, o número sobe para 3 e a esteira reprova. Humble conta que a equipe dele tinha essa disciplina: nada de acrescentar ao jeito velho, mesmo quando fosse mais rápido, com a sugestão de fazer a montagem falhar se o número de usos subisse [@humble2011, seção sobre a troca de iBatis por Hibernate]. A catraca transforma "por favor, não usem mais" em uma regra que não depende de memória. Outras regras que se testam assim estão em [aula:fitness].

## A data de saída, verificada por um programa
A decisão da primeira passada diz: a flag nasce com dona e data. Uma frase em uma ata não cobra ninguém. Um programa cobra.

```python rodar
from datetime import date

flags = [
    # nome, tipo, dona, nasceu, deve sair até
    ("formula_nova", "troca", "Iara", "2026-10-05", "2026-11-30"),
    ("aviso_natal", "teste", "Davi", "2026-12-01", "2026-12-26"),
    ("parar_email", "freio", "Iara", "2025-03-10", None),
    ("rota_noturna", "troca", None, "2026-12-10", "2027-01-31"),
]
hoje = date(2026, 12, 29)


def problemas(flag):
    nome, tipo, dona, nasceu, sai = flag
    if dona is None:
        yield f"{nome}: sem dona"
    if sai is None and tipo != "freio":
        yield f"{nome}: sem data"
    if sai and date.fromisoformat(sai) < hoje:
        atraso = (hoje - date.fromisoformat(sai)).days
        yield f"{nome}: venceu há {atraso} dias"


achados = [p for flag in flags for p in problemas(flag)]
print(*achados, sep="\n")
print("a esteira passa:", not achados)
```

A data de hoje está escrita no programa para a saída ser igual em qualquer dia; na esteira, use a data real. Repare no freio de emergência, `parar_email`. Ele não tem data, e o programa aceita, porque o tipo dele permite. A regra sabe a diferença entre as famílias.

Hodgson descreve a versão mais dura, a **bomba-relógio**: um teste que falha, ou um programa que se recusa a começar, se a flag passou da data [@hodgson2017, seção sobre o custo de manter]. O levantamento de Rezvan Mahdavi-Hezaveh, Jacob Dremann e Laurie Williams reuniu 17 práticas a partir de 99 textos de profissionais e 10 artigos, e achou a bomba descrita e também criticada: uma das pessoas citadas a considera extrema e não a recomenda [@mahdavi2021, p. 1 e a seção sobre práticas de limpeza].

A crítica tem razão em um ponto. Recusar-se a **começar** pune quem usa o sistema por um atraso da equipe. Reprovar na **esteira** pune quem pode resolver. E há um meio-termo: avisar a dona sete dias antes, reprovar só no dia.

## Apagar também se automatiza
Retirar uma flag parece trabalho de dois minutos. É preciso achar os pontos, escolher o lado que fica, apagar o outro e apagar tudo o que só o outro usava. O programa abaixo faz as três primeiras partes em um caso pequeno.

```python rodar
import ast

antes = """
def calcular_frete(canal, peso):
    if ligado("formula_nova", canal):
        valor = formula_nova(peso)
    else:
        valor = tabela_antiga(peso)
    aviso = "novo" if ligado("formula_nova", canal) else "antigo"
    return valor, aviso
"""


class Limpar(ast.NodeTransformer):
    """Troca a pergunta sobre a flag pela resposta definitiva."""

    def __init__(self, flag):
        self.flag = flag

    def pergunta(self, no):
        return (
            isinstance(no, ast.Call)
            and getattr(no.func, "id", "") == "ligado"
            and no.args[0].value == self.flag
        )

    def visit_If(self, no):
        self.generic_visit(no)
        return no.body if self.pergunta(no.test) else no

    def visit_IfExp(self, no):
        self.generic_visit(no)
        return no.body if self.pergunta(no.test) else no


arvore = Limpar("formula_nova").visit(ast.parse(antes))
print(ast.unparse(arvore))
```

A ideia vem da indústria. A Uber construiu o Piranha, que recebe o nome da flag e o lado vencedor e prepara a mudança para a dona revisar. Entre dezembro de 2017 e maio de 2019, ele gerou a limpeza de 1.381 flags, 17% do total. Cerca de 65% das mudanças entraram sem nenhum retoque [@ramanathan2020, p. 1]. A média esconde uma diferença enorme: 94% em Objective-C e perto de 28% em Java e em Swift [@ramanathan2020, p. 6]. Entre os motivos que os autores apontam estão o estilo com que as flags eram escritas e a informação confiável sobre quais já tinham vencido [@ramanathan2020, p. 7]. **O jeito de escrever a flag no primeiro dia decide se um programa consegue apagá-la no último.**

A frente atual usa modelos de linguagem. Um relato da DoorDash descreve um sistema que tentou retirar 50 flags vencidas e conseguiu 45, a um custo médio de 4,79 dólares e 13,8 minutos cada, contra uma estimativa interna de uma a duas horas de trabalho manual [@chandratre2026, p. 1 e 4]. Das 45, 14 precisaram de uma revisão. É um texto da própria empresa, sem revisão independente que tenhamos encontrado, e a estimativa manual não foi medida. A lição que ele repete é a do Piranha: sem saber qual valor está no ar, qualquer automação arrisca apagar o lado errado [@chandratre2026, p. 5].

# quebre
## A volta que repetiu o número
A primeira passada avisou: a flag troca o cálculo na hora, e não devolve dados gravados no lugar novo. Veja o defeito inteiro. A Correio do Campo também troca a peça que numera as guias de transporte. Cada implementação guarda o último número que emitiu.

```python rodar
class Caderno:
    """Guarda o último número de guia que emitiu."""

    def __init__(self, ultimo):
        self.ultimo = ultimo

    def proxima(self):
        self.ultimo += 1
        return self.ultimo


antigo, novo = Caderno(100), Caderno(100)
usar_novo = False
guias = []


def emitir():
    guias.append((novo if usar_novo else antigo).proxima())


emitir()
usar_novo = True
emitir()
emitir()
usar_novo = False
emitir()
print("guias:", guias)
print("repetidas:", len(guias) - len(set(guias)))
```

Quatro guias, dois números. A primeira repetição veio na **ida**: a nova começou do 100, sem saber da guia 101. A segunda veio na **volta**: a antiga continuou de onde tinha parado. Dois pacotes com a guia 102 vão se encontrar em um depósito.

Os testes de cada peça passavam. Nenhuma tem defeito. É a condição (3) do teorema que falhou: as duas têm memória, e ninguém recompôs o estado na troca. Três consertos possíveis, do mais barato para o mais caro:

1. **Tirar o estado de dentro das duas.** Um contador só, que as duas consultam. A peça volta a ser cálculo.
2. **Separar as faixas.** A nova numera a partir de 500.000. Os números pulam, e ninguém repete. Precisa que o negócio aceite o salto.
3. **Converter a cada giro.** Funciona, e é preciso ensaiar os dois sentidos.

A pergunta para fazer antes de criar a flag: **o que esta peça vai lembrar amanhã que não lembrava hoje?** Se a resposta não for "nada", a flag precisa de um plano para os dados antes de ter um botão.

## Cinco flags são trinta e duas versões do sistema
Cada flag que liga e desliga dobra o número de sistemas possíveis. Com cinco, são 32. Com 20, mais de um milhão. No Microsoft Office, Michael Schröder e colegas relatam cerca de **12 mil** flags ativas, e contam que interações entre flags, sem documentação nem teste, já causaram comportamento indesejado [@schroder2022, p. 1419 e 1420].

Ninguém testa tudo. A pergunta é o que se perde com cada atalho. Richard Kuhn, Dolores Wallace e Albert Gallo examinaram falhas de sistemas de várias áreas e concluíram que elas vinham de combinações de **poucas** condições [@kuhn2004]. Isso sugere mirar nos pares. O programa considera todo defeito possível entre duas flags, de um total de cinco, e conta quantos cada plano de teste faria aparecer.

```python rodar
from itertools import combinations, product

FLAGS = 5
pares = [
    (i, j, a, b) for i, j in combinations(range(FLAGS), 2) for a, b in product((0, 1), repeat=2)
]


def pega(testes):
    """Quantos defeitos de par estes testes fariam aparecer."""
    return sum(any(t[i] == a and t[j] == b for t in testes) for i, j, a, b in pares)


def gulosa():
    """Escolhe sempre o teste que pega mais pares novos."""
    todos = list(product((0, 1), repeat=FLAGS))
    escolhidos = []
    while pega(escolhidos) < len(pares):
        melhor = max(todos, key=lambda t: pega(escolhidos + [t]))
        escolhidos.append(melhor)
    return escolhidos


def uma_diferente(base):
    return [tuple(1 - base if k == i else base for k in range(FLAGS)) for i in range(FLAGS)]


planos = {
    "tudo desligado": [(0,) * 5],
    "tudo ligado e tudo desligado": [(0,) * 5, (1,) * 5],
    "uma ligada, uma desligada": uma_diferente(0) + uma_diferente(1),
    "escolha por pares": gulosa(),
}
print("defeitos possíveis entre duas flags:", len(pares))
for nome, testes in planos.items():
    print(f"{nome:30}{len(testes):>3} testes{pega(testes):>4}")
```

Leia de cima para baixo. Testar só o sistema com tudo desligado, que é o que muitas esteiras fazem, encontra um em cada quatro. Tudo ligado e tudo desligado, metade. Os defeitos perdidos são os do tipo "a nova ligada **enquanto** a outra está desligada", que é a situação de quase todo dia em produção.

::: teorema Ligar uma e desligar uma cobre todos os pares
Com $n \ge 3$ flags, os $2n$ testes formados por "só uma ligada" e "só uma desligada" exercitam todas as combinações de duas flags.
:::

::: demonstracao
Escolha duas flags, $i$ e $j$. Ligada e desligada: use o teste em que só $i$ está ligada. Desligada e ligada: só $j$ ligada. As duas desligadas: como $n \ge 3$, há uma terceira flag $k$; use o teste em que só $k$ está ligada. As duas ligadas: use o teste em que só $k$ está desligada. São as quatro combinações possíveis.
:::

São dez testes para cinco flags; uma escolha mais esperta faz com seis. Flávio Medeiros e colegas, em um trabalho com participação das universidades federais de Campina Grande e de Alagoas, compararam dez algoritmos de escolha. Os conjuntos grandes acharam mais defeitos. Os pequenos, como o que testa quase tudo ligado e quase tudo desligado, foram os mais **eficientes** na maioria dos contextos, em defeitos por teste [@medeiros2016, p. 1 do manuscrito]. E a receita do teorema se saiu bem: só uma ligada, só uma desligada e os dois extremos, juntos, acharam 133 dos 135 defeitos conhecidos, com menos de cinco configurações por arquivo [@medeiros2016, figura 7]. Os sistemas eram outros, com opções escolhidas na compilação. A leitura para a esteira: os dois testes extremos a cada envio, e a cobertura de pares uma vez por noite.

Duas providências diminuem a conta antes de qualquer teste. **Menos flags no ar**, porque o número de pares cresce com o quadrado. E **flags que não se encontram**: se a do frete e a do texto do botão nunca aparecem no mesmo pedido, o par delas não existe. No Office, a equipe descobre quem depende de quem lendo os registros de consulta às flags, com mais de 90% de precisão [@schroder2022].

## O interruptor velho com função nova
Existe um atalho tentador: aproveitar uma flag que já está no sistema e não é mais usada. Em 2012, a corretora Knight Capital fez isso. A flag antes ligava um código abandonado havia anos, que continuava nos servidores. O programa novo não chegou a um dos servidores. Quando a flag foi ligada, ele acordou o código antigo. A empresa perdeu mais de 460 milhões de dólares [@sec2013, p. 4 a 6]. [aula:reversivel] conta a manhã inteira, inclusive a volta que piorou tudo.

Para esta aula ficam duas regras: **nome de flag não se reaproveita**, nunca; e código morto atrás de uma flag não está morto, está dormindo.

## O meio do caminho que virou endereço
A falha mais comum da técnica não derruba nada. A equipe cria a abstração, move os usos, escreve a nova, passa 80% e para. A parte que faltava era a difícil. Chegou outra prioridade.

Humble alerta para isso com todas as letras: como é possível parar a qualquer momento, é tentador parar no meio, assim que o mais urgente foi resolvido. Ter duas tecnologias para a mesma coisa deixa o sistema mais difícil de manter, e essa escolha pode até ser aceitável, desde que seja **visível para o time inteiro** [@humble2011, seção sobre como funciona]. No próprio relato, a troca dele já durava mais de um ano.

A maior virtude da técnica produz o maior vício dela. Um ramo longo dói e obriga a terminar. A troca por abstração não dói.

O que ajuda, da experiência publicada e da lógica da aula:

- **Comece pelo uso mais difícil**, ou pelo menos o experimente cedo. Se a interface não serve para ele, é melhor saber com dois usos movidos do que com vinte. É o mesmo raciocínio de escolher a primeira jornada em [aula:primeirajornada].
- **Mostre o número da catraca** onde o time vê o trabalho. "Faltam 3" incomoda mais do que "em andamento".
- **Escreva a condição de desistência.** Se em 60 dias faltarem mais de cinco usos, o time decide por escrito: terminar, voltar atrás e apagar a nova, ou aceitar as duas e dizer quem cuida.

Na Uber, a primeira grande limpeza foi em abril de 2018. Em poucos meses a dívida tinha voltado, e foi preciso repetir em outubro. Foi isso que levou a equipe a montar um processo contínuo [@ramanathan2020, p. 8]. Mutirão resolve o estoque. Quem resolve a entrada é a rotina.

## Quando quem usa mora em outro repositório
O passo 2 manda mover todos os usos. Isso supõe que você **enxerga** todos e pode mudá-los. A função da previsão vive no mesmo projeto que o site e o balcão. Se ela fosse uma biblioteca usada por outras cinco equipes, três coisas mudariam.

**A catraca fica cega.** Ela conta os usos no seu repositório. Os outros não aparecem. É preciso um registro de chamadas, ou uma busca que atravesse os repositórios da empresa.

**A interface vira promessa.** Dentro do projeto, dá para corrigir `calcular_frete` na terça e ajustar os três usos no mesmo envio. Fora dele, cada mudança na interface pede uma versão nova e tempo para os outros migrarem. Uma interface mal desenhada custa muito mais, e vale prová-la com dois usos internos antes de oferecê-la.

**O calendário deixa de ser seu.** As outras equipes têm as prioridades delas. A dona da peça pode fazer o trabalho por elas, enviando a mudança pronta para cada repositório. Dá mais trabalho no começo e costuma terminar. Pedir por mensagem que cada equipe "migre quando puder" é o caminho mais curto para ter as duas implementações por anos.

A saída, quando nada disso é possível, é descer o desvio: a biblioteca antiga continua com o mesmo nome e passa a chamar a nova por dentro. Quem usa não muda uma linha. A abstração, nesse caso, já existia. Era a própria biblioteca.

### "Já mandei a mudança pronta", e a porta se fechou
A dona da peça pode fazer o trabalho pelos outros. O conselho está certo e tem um buraco: ele não diz o que a outra pessoa sente quando abre o computador e encontra a própria pasta mudada. A cena é composta e fictícia, com números inventados.

Um estúdio de jogos troca o motor de som. Nilza criou a abstração, moveu 23 dos 26 usos e ligou o motor novo. Os três que faltam moram nas fases, um repositório que é de Tomé. O lançamento é em sete semanas. Enquanto os dois motores convivem, o time de Nilza gasta 5 horas por semana testando em dobro.

Na segunda-feira, ela envia a mudança completa, com testes, e escreve: "Tá pronto, é só aprovar :)". Trabalhou nisso um domingo. Tomé recusa em quatro minutos: "ninguém mexe nas fases antes do lançamento".

No canal do time, cada um tem a sua plateia. Para Nilza, ele recusou sem ler. Para Tomé, ela decidiu a semana dele sem perguntar. Wanda, a produtora, lê os dois e escreve: "gente, vamos resolver isso logo".

### O estudo que os dois podiam citar
Christian Bird e colegas olharam quem mexia em quê no Windows Vista e no Windows 7. Componentes com muitas pessoas de passagem, cada uma com menos de 5% das mudanças, tinham mais falhas, mesmo descontando tamanho, complexidade e volume de mudança [@bird2011, p. 3 e 7]. Uma das recomendações vai contra o domingo de Nilza. Em vez de fazer a mudança direto, quem é de fora deve procurar quem conhece a peça e dizer o que precisa, para que ela seja feita por essa pessoa [@bird2011, p. 10]. Ponto para Tomé.

Só que os autores avisam que a regra pode não caber quando muita gente precisa mudar a mesma peça [@bird2011, p. 10]. E Matthieu Foucault e colegas repetiram a análise em sete projetos livres. A relação foi fraca: no melhor caso, menos da metade dos projetos mostrou correlação, e o tamanho do módulo pesava mais [@foucault2014]. Deste lemos o resumo. Ponto para Nilza. Um estúdio pequeno não é a Microsoft nem um projeto aberto. O que os dois estudos autorizam é modesto: **pronto não quer dizer combinado**, e "a pasta é minha" também não é um argumento sobre qualidade.

### Uma hora na mesma tela
Nilza apaga a mensagem seguinte antes de enviar e escreve outra: "Mandei sem perguntar, na pior época. Desculpa. Você teria uma hora para olhar os três usos comigo? Quero saber o que quebra na sua semana, e não só no código".

Eles abrem os três. Dois são troca de nome, e Tomé aprova na hora. O terceiro é uma cena em que a porta se abre **quando** o rangido termina. O motor novo devolve o fim do som 80 milésimos de segundo antes. A porta atravessaria o personagem. Nenhum teste de Nilza via isso, porque ela não sabia que a imagem dependia do som. Tomé sabia, e a recusa de quatro minutos não dizia.

Havia duas saídas razoáveis. Ajustar a cena agora fecharia a troca e arriscaria o lançamento. Esperar mantém os dois motores por sete semanas, 35 horas do time de Nilza, com uma chave a mais no jogo que vai para as lojas. Eles esperam. A data de saída da chave muda, e a nova ganha **dois** nomes: Nilza apaga, e Tomé ajusta a cena na primeira semana depois do lançamento. Se ele não puder, avisa até a véspera.

**Um degrau acima.** Uma principal escreve, já no passo 2, quais usos moram na casa de outra pessoa, e marca essa conversa antes de escrever a peça nova. Wanda pode reler o próprio "resolver logo". Foi ela que deu a Nilza uma meta de troca encerrada no trimestre e a Tomé uma de zero risco nas fases, sem contar a um a meta do outro. O canal do time só mostrou o encontro das duas.

::: exercicio A mensagem antes do código
A sua mudança depende de três arquivos de outra equipe, em uma semana ruim para ela. Escreva a primeira mensagem, em até seis frases, **antes** de tocar no código deles. Diga também o que faria se a resposta fosse um não sem explicação.
:::
::: solucao
Uma versão: "Tomé, estamos aposentando o motor de som antigo, e três usos ficam nas fases. Eu posso escrever a mudança, ou você prefere fazer? Nos dois casos preciso de uma hora sua para saber o que depende do som ali. Se antes do lançamento for ruim, dá para esperar: custa 5 horas por semana ao meu time, e a gente aguenta até dezembro. Qual dos três você acha mais arriscado?"

Diante de um não seco: perguntar "o que quebraria?", uma vez, em particular. Se continuar sem motivo, registrar o custo da espera e levar a escolha de data, e não a pessoa, a quem dirige as duas metas.

**Correção, de 0 a 5.** Oferece duas formas de fazer, e as duas são verdadeiras (1). Diz quanto custa esperar, sem ameaça (1). Pergunta algo que só o outro sabe (2). Diante do não, procura o motivo antes de subir o assunto, e sobe com o custo (1).
:::

## O lado apagado também precisa de teste
Com a flag em 80%, os testes da esteira costumam rodar com ela ligada, porque é o futuro. A antiga deixa de ser testada e continua sendo a volta. Três semanas depois, alguém muda uma tabela que só ela usa. No dia em que a volta é chamada, ela não funciona.

Enquanto as duas existirem, **rode o conjunto de testes duas vezes**, uma com cada lado. O tempo da esteira cresce, e esse custo é honesto: é o preço da convivência, cobrado todo dia, à vista. Quando alguém reclamar que os testes demoram, a resposta está pronta: faltam três usos para apagar a antiga.

## Todo mundo cria, menos da metade limpa
As práticas de limpeza são conhecidas, e são as menos usadas. Nas respostas de 20 pessoas de pelo menos 17 empresas, todas usavam uma ferramenta para gerir as flags. As práticas de criar e configurar tinham uso médio de 72%. As de limpar, 39%. Metade tinha algum limite para o número de flags; 45% acompanhavam as que não eram mais usadas; 20% já criavam, junto com a flag, a mudança que a apagaria [@mahdavi2021, p. 24 e 25 do manuscrito].

Quatro das pessoas contaram que **toda** novidade recebe uma flag, sem discussão [@mahdavi2021, p. 26 do manuscrito]. Lembre a conta do estoque: entrada vezes vida. Um time que põe flag em tudo escolheu a entrada máxima, e só lhe resta mexer na vida. Pergunte antes de criar: *o que eu faria com esta flag desligada?* Se a resposta for "nada, eu consertaria e publicaria de novo", ela não precisa existir.

O mesmo desenho aparece no Chrome. Md Tajmilur Rahman e colegas seguiram as flags por 39 versões, em cinco anos, e estudaram a planilha que os próprios desenvolvedores usavam para cuidar delas. A conclusão tem dois lados: as flags conciliam versões rápidas com funções demoradas, e trazem dívida e manutenção [@rahman2016].

## Uma ferramenta de junção melhor resolveria?
Se o problema do ramo é a junção, por que não melhorar a junção? A pergunta é justa, e há décadas de trabalho nela. O Git compara linhas. Outras ferramentas entendem a estrutura do programa: sabem que duas funções novas no mesmo lugar não brigam.

A tese de Luciana Gomes compara três: o Git e duas ferramentas de pesquisa para Java, uma que lê parte da estrutura e outra que reconhece refatorações. A parte dos conflitos que podia ter relação com refatorações caiu de perto de 43% no Git para 32% e 37% nas outras duas [@gomes2026, resumo]. Melhora, e não resolve. A associação entre refatorar e entrar em conflito continuou forte nas três.

E há um limite que nenhuma melhora de texto alcança. O relatório que chamava `preco` tinha uma junção perfeita. Para acusar o defeito, a ferramenta precisa saber o que o programa **faz**, e não o que ele diz. Nessa fronteira trabalham os testes gerados por máquina que encontraram nove de 28 conflitos [@dasilva2023, p. 2 do manuscrito]. Pode ser que melhorem muito. Enquanto isso, a defesa mais barata continua sendo rodar os testes de verdade logo depois de juntar, e juntar cedo.

## O que os estudos não deixam dizer
Quem defende a técnica gosta de citar números. Vale conhecer os que atrapalham.

**Dá para crescer publicando direto do principal, em pelo menos dois lugares.** Tony Savor e colegas descrevem o Facebook e a OANDA, uma empresa de câmbio. A equipe do primeiro cresceu 20 vezes e o código 50 vezes, sem queda de produtividade nem de qualidade, nas medidas deles [@savor2016]. Vários autores trabalhavam nas empresas. É uma prova de que é possível, e não de que acontece com todos.

**Integração contínua não acelera tudo.** João Helis Bernardo e colegas, da Universidade Federal do Rio Grande do Norte e de outras, analisaram 162.653 contribuições em 87 projetos. Só em 51,3% deles as contribuições aceitas chegaram mais depressa a quem usa depois da adoção de um serviço de integração contínua [@bernardo2023, p. 3]. É cara ou coroa. O ganho que as pessoas relataram foi outro: decidir melhor sobre cada contribuição, com mais confiança [@bernardo2023, p. 1].

**A literatura é favorável, e parte dela é frágil.** A revisão de Eliezio Soares e colegas, também da UFRN, partiu de 479 estudos e ficou com 101. A maior parte aponta efeitos positivos. Há também efeitos negativos, como mais complexidade técnica e de processo, e resultados que se contradizem, em parte porque cada estudo decide de um jeito quem "usa" integração contínua [@soares2022, p. 1, 21 e 38 do manuscrito]. Quase tudo é correlação em projetos abertos.

**Projeto aberto não é a sua empresa.** Os números de conflito vêm de repositórios públicos, muitos deles de pessoas que não se conhecem. Na dissertação de Ruben Silva, na Universidade Federal do Ceará, o ambiente foi industrial: dois projetos, dez pessoas respondendo. Entre as más práticas mais citadas, com sete menções cada, estavam usar ramos de funcionalidade no lugar de flags e deixar ramos divergirem [@silva2023, p. 46 a 49]. São dez respostas, a maioria de gente com conhecimento básico de integração contínua. Vale como descrição de um lugar.

**E o guia mais citado resume uma associação.** Os números do DORA sobre três ramos e junção diária descrevem o que equipes de melhor entrega têm em comum. A página não mostra a amostra nem o tamanho do efeito, e uma associação não prova que diminuir ramos melhora a entrega.

O que sobra em pé? O argumento da janela, que é uma conta. O atraso medido no Windows. A associação entre tempo, tamanho e conflito. E o estudo da UFF, com grupo de comparação. É o bastante para preferir a técnica, e pouco para tratá-la como dogma.

## Quando o ramo é a escolha certa
Pedro Lopes, Paola Accioly, Paulo Borba e Vitor Menezes ouviram desenvolvedoras e desenvolvedores do Brasil: 22 entrevistas e 50 respostas válidas a um questionário. No questionário, 84% usavam fluxos com vários ramos e 12% trabalhavam direto no principal. As pessoas associaram o trabalho direto no principal a times pequenos e experientes, com ritmo rápido; e os ramos, a times maiores ou com menos experiência [@lopes2025, p. 1, 3 e 5]. São percepções de uma amostra pequena, e os próprios autores evitam conclusões estatísticas porque só seis pessoas usavam o segundo fluxo [@lopes2025, p. 6].

A leitura preguiçosa seria "ramo é coisa de iniciante". A útil é outra: juntar todo dia **exige** testes em que se confia, revisão rápida e alguém por perto quando algo quebra. Faltando isso, o ramo é uma proteção razoável. Tirar a proteção sem construir o resto piora a vida do time. A escolha do fluxo inteiro é de [aula:trunk].

Fique com um ramo, sem culpa, quando:

- a ideia é um **experimento para jogar fora**; Humble também aceita esse caso;
- a peça tem um uso só, e a troca cabe em um dia;
- quem contribui é **de fora** e ninguém ainda conhece o trabalho da pessoa;
- a convivência das duas é proibida, por norma ou por segurança: um algoritmo de cifra com falha conhecida não deve continuar acessível atrás de uma flag.

E desconfie da flag quando o custo de um erro na escolha é alto. Uma flag é uma configuração que muda o comportamento em produção sem passar pelos testes daquela combinação. Ela merece o mesmo cuidado de uma publicação: quem pode mudar, registro de quem mudou, e a volta ensaiada.

## Quem limpa, e quem fica do lado velho
Apagar flags não aparece em demonstração. Os autores do Piranha citam, entre as causas da dívida, a **falta de incentivo** para limpar e a troca de pessoas, que deixa a flag sem dona [@ramanathan2020, p. 1 e 2]. No período estudado, quatro pessoas tinham processado mais de 30 limpezas cada, em um grupo de 197 [@ramanathan2020, p. 8]. Em todo time há alguém assim. Se a avaliação de desempenho só conta o que foi entregue, o time está pedindo a essa pessoa que trabalhe de graça. Ponha a retirada no mesmo cartão da criação: **a mudança só termina quando a flag sai.**

Há também quem fica do lado velho. A flag da primeira passada liga o site antes do balcão. No balcão compra quem não tem internet em casa, ou não se sente à vontade com ela. Se a fórmula nova for melhor, essa gente espera. Se for pior, foi poupada. As duas coisas podem ser justas por duas semanas, e nenhuma por um ano. Uma flag esquecida em 80% é também uma decisão sobre os outros 20%, tomada por ninguém.

## O que não encontramos
Procuramos um estudo que medisse a **troca por abstração** em si: quantas começam, quantas chegam ao passo de apagar, quanto tempo leva a convivência. **Não encontramos nesta busca**, em português nem em inglês. O que existe estuda as vizinhas: ramos, integração contínua e flags. Os relatos sobre a técnica vêm de quem a inventou ou a ensina. Trate a sequência de passos como um bom ofício, apoiado por um argumento e por evidência indireta.

# agora
## Na segunda-feira: o plano de uma troca em uma página
Escolha uma peça que o time quer trocar há meses e preencha isto. O exemplo é o da Correio do Campo.

| Pergunta | Resposta |
|---|---|
| O que vai ser trocado? | O cálculo do frete: tabela por fórmula |
| Quem usa hoje, e como você sabe? | Site, balcão e relatório do mês; leitura do código e duas semanas de registro |
| Qual é a interface? | `calcular_frete(canal, peso)` |
| A peça guarda dados? | Não. Se guardar, parar aqui e planejar os dados |
| Como se comparam as duas? | O mesmo teste, com 40 pesos reais e os erros incluídos |
| Precisa de flag? | Sim, por canal, para voltar em segundos |
| Quem pode mudar a flag? | Iara e a pessoa de plantão; fica registrado |
| Quando ela sai? | 30 de janeiro. Dona: Iara |
| Qual é a catraca? | Usos diretos da tabela: 3 hoje, só pode cair |
| Quando desistimos? | Se em 45 dias restar algum uso, decidimos por escrito |

Depois, a ordem dos envios ao ramo principal. Cada linha é um dia ou menos, e o sistema pode ser publicado no fim de qualquer uma:

1. Escrever o teste contra a tabela, como ela é hoje.
2. Criar `calcular_frete`, que só chama a tabela.
3. Mover o site. Mover o balcão. Mover o relatório. Um envio para cada.
4. Ligar a catraca na esteira.
5. Escrever a fórmula e passar o mesmo teste nela. Ninguém a usa ainda.
6. Criar a flag, desligada, com dona e data.
7. Ligar no site. Esperar um ciclo. Ensaiar a volta. Ligar no balcão.
8. Apagar a tabela, a flag e o teste de comparação.
9. Perguntar se `calcular_frete` ainda merece existir.

Oito dos nove passos não mudam nada para quem compra. Avise isso a quem acompanha o projeto, para que o silêncio não pareça falta de trabalho.

**Quando não usar.** Uso único, mudança de menos de duas semanas, peça com estado sem plano para os dados, ou uma implementação antiga que não pode continuar acessível por segurança.

## Exercícios
::: exercicio 1. Que tipo de flag é?
Classifique em lançamento, experimento, operação ou permissão, e diga se precisa de data de saída: (a) uma escola de música libera aulas gravadas só para quem tem o plano anual; (b) uma padaria testa duas fotos na página de encomendas; (c) um hospital pode desligar o envio de lembretes quando o sistema fica lento; (d) uma biblioteca liga a busca nova para os funcionários antes do público.
:::

::: solucao
(a) Permissão. Sem data: é parte do produto, e melhor seria tratá-la como regra de negócio, com teste próprio. (b) Experimento. Tem data, a do fim da coleta, e uma decisão marcada para o dia seguinte. (c) Operação. Pode ficar, se for um freio que alguém ensaia; precisa de dona e de um teste periódico, porque freio que ninguém usa pode não funcionar. (d) Lançamento. Tem data. Se seis meses depois os funcionários ainda veem uma busca e o público outra, virou permissão sem ninguém decidir.
:::

::: exercicio 2. A janela
Em um projeto de 1.000 arquivos, duas pessoas mudam 5 por dia cada uma. Use os limites do teorema. (a) Quantos arquivos em disputa por encontro, se juntam a cada 2 dias? E a cada 20? (b) Qual o total em 40 dias nos dois casos? (c) Entra uma terceira pessoa, com o mesmo ritmo. O que muda?
:::

::: solucao
$a = 5/1000 = 0{,}005$. (a) $N a^2 d^2 = 1000 \times 0{,}000025 \times 4 = 0{,}1$; com 20 dias, $1000 \times 0{,}000025 \times 400 = 10$. (b) $N a^2 T d$: $1000 \times 0{,}000025 \times 40 \times 2 = 2$, e $20$ com a janela de 20 dias. (c) Os pares passam de 1 para 3, e tudo triplica. A equipe cresceu 50% e a disputa, 200%.
:::

::: exercicio 3. O teto que não fecha
Um time diz: "no máximo 12 flags no ar, criamos 6 por mês, e cada uma dura uns três meses". (a) O que a Lei de Little responde? (b) Dê três ajustes possíveis. (c) A pessoa que disse "três meses" olhou as flags já removidas. Por que o número real pode ser pior?
:::

::: solucao
(a) $L = 6 \times 3 = 18$, acima do teto de 12. (b) Criar 4 por mês; ou reduzir a vida a dois meses; ou admitir 18 e testar para isso. Combinações também servem. (c) As que ainda não saíram ficaram fora da média, e entre elas estão as mais velhas. É o mesmo desvio que fez a conta errar para baixo no Kubernetes e no GitLab.
:::

::: exercicio 4. Conserte a leitura
Um serviço de frete recebe o pedido, chama o serviço de prazo e o de seguro. Os três leem a flag "formula_nova" cada um por si, com cópia local renovada a cada 30 segundos. (a) Descreva uma resposta impossível em qualquer das versões. (b) Proponha a mudança mínima. (c) O que ela não resolve?
:::

::: solucao
(a) Logo depois da mudança, o frete já viu a flag ligada, e o seguro ainda não: preço novo com seguro calculado pela regra antiga. Dura até 30 segundos por mudança, e aparece como um punhado de pedidos estranhos que ninguém consegue repetir. (b) O frete lê uma vez e envia a decisão junto com as chamadas. Os outros obedecem ao que receberam. (c) Duas chamadas seguidas da mesma pessoa podem cair em lados diferentes. E um serviço de versão antiga, que não conhece o campo, vai ignorá-lo: a mudança nos outros dois precisa ir ao ar antes.
:::

::: exercicio 5. Demonstração: quantos testes, no mínimo?
Mostre que, com duas ou mais flags, nenhum conjunto com menos de quatro testes exercita todas as combinações de pares.
:::

::: solucao
Tome duas flags quaisquer, $i$ e $j$. Elas têm quatro combinações: 00, 01, 10 e 11. Cada teste fixa um valor para $i$ e um para $j$, e portanto exercita exatamente uma dessas quatro. Três testes cobrem no máximo três. Logo são precisos ao menos quatro.

Com duas flags, quatro testes são todos os testes possíveis. Com cinco, o programa da aula achou um conjunto de seis; a prova garante que com três não dá, e não diz se quatro ou cinco bastariam. A distância entre o que se prova e o que se encontra é comum nesse assunto.
:::

::: exercicio 6. Demonstração: a convivência encurta a volta
Suponha que a nova implementação $g$ aceita todas as entradas da antiga $f$, com a mesma resposta, e mais algumas. Enquanto a flag está ligada, chega ao menos um pedido $x$ que só $g$ aceita, e o cliente vai repetir $x$ amanhã. Mostre que não existe volta invisível depois disso. O que o time pode fazer *antes*?
:::

::: solucao
Desligar a flag faz $f$ responder. Amanhã chega $x$. Como $f$ não aceita $x$, a resposta é um erro, diferente da que $g$ deu hoje. Pela definição, a troca deixou de ser invisível para esse cliente, e nenhum estado que se recomponha muda isso: o problema está na função, e não nos dados.

Antes: restringir $g$ às entradas de $f$ enquanto durar a convivência, e liberar as novas só depois de apagar a antiga. O preço é adiar a melhoria que motivou a troca. Outra saída é ensinar a antiga a aceitar $x$, o que raramente compensa. A terceira é aceitar que a volta tem prejuízo e escrever quem será avisado.
:::

## Um caso de qualificação: as duas agendas da Clínica Boa Vista
A Clínica Boa Vista, fictícia, trocou parte do sistema que marca consultas. Todos os números são inventados.

A troca começou há 14 meses. Existe uma abstração, `marcar`, usada por 31 dos 38 lugares que marcam consulta. A agenda nova guarda os horários em outra tabela. Um programa copia da antiga para a nova a cada hora, e não o contrário. A flag é por unidade: 9 das 12 estão na nova.

A equipe tem 46 flags no ar. Vinte e duas estão ligadas para todo mundo há mais de seis meses. Doze não têm dona. Um relatório interno diz que "a troca reduziu os erros de marcação em 40%", comparando as 9 unidades de agora com as mesmas 9 há 14 meses. No mesmo período a clínica passou a confirmar consultas por mensagem.

Na terça passada, a unidade Centro teve lentidão. A pessoa de plantão desligou a flag da unidade. A agenda antiga não tinha as marcações da última semana. Trinta e quatro pessoas chegaram para consultas que não existiam.

A diretora quer saber três coisas: se deve terminar a troca, voltar para a antiga ou manter as duas; por que o botão piorou as coisas; e se as flags são um problema.

**Pedido.** Em até três páginas: responda às três perguntas; diga que dado falta e como obtê-lo em uma semana; escreva o plano dos próximos 30 dias com uma condição de desistência; e escreva o que dizer às 34 pessoas.

::: solucao Uma resposta defensável, com critérios
**Por que o botão piorou.** A flag trocava o cálculo e não os dados. A cópia ia só em um sentido. Pelo teorema com estado, faltava recompor o estado na volta. O botão nunca foi uma volta: foi uma ida para uma agenda de uma semana atrás. Ninguém tinha ensaiado. A pessoa de plantão usou o que lhe disseram que existia; a falha é de quem ofereceu o botão.

**Terminar, voltar ou manter.** Terminar é a opção mais defensável: 9 unidades e 31 usos já estão do lado novo, e voltar exigiria converter meses de marcações. Mas terminar vem **depois** de duas coisas. Primeiro, retirar o botão, ou construir a cópia no outro sentido e ensaiá-la. Segundo, olhar os 7 usos que faltam: 14 meses sugerem que são os difíceis. Se um deles for impossível, a resposta muda. Manter as duas é defensável só com dona, orçamento e uma data de revisão.

**Os 40%.** A comparação mistura três causas: a agenda nova, as mensagens de confirmação e o tempo. As 3 unidades que ficaram na antiga são o grupo de comparação que ninguém usou. Se nelas os erros também caíram, a agenda explica menos. Com três unidades, isso é indício, e não prova.

**As flags.** São 46, e 22 já cumpriram a função. Doze sem dona. O problema é real e não é urgente como o primeiro. Comece pelas que mudam onde o dado é gravado.

**O dado que falta em uma semana.** A lista dos 7 usos, com o motivo de cada um. O número de marcações que existem em uma tabela e não na outra, unidade por unidade. O erro de marcação nas 3 unidades antigas.

**Às 34 pessoas.** Uma ligação de alguém da clínica, com o pedido de desculpas, a informação de que o erro foi do sistema e uma data nova oferecida na hora. Sem explicar flags.

**Critérios (10 pontos).** Identifica o estado como causa, e não a lentidão: 3. Não culpa a pessoa de plantão: 1. Usa as 3 unidades como comparação e reconhece o limite: 2. Decide entre terminar, voltar e manter com condição de desistência: 2. Separa as flags perigosas das esquecidas: 1. Cuida das 34 pessoas antes do código: 1. Perde 2 pontos quem propõe "mais testes" sem dizer de quê.
:::

## Uma pesquisa pequena e viável
**Pergunta.** Trocas por abstração chegam ao fim? Quanto dura a convivência das duas implementações?

**Método.** Escolha de 30 a 50 projetos abertos em Python. Procure, no histórico, interfaces que em algum momento tiveram duas implementações e, antes, uma. Para cada caso, anote quatro datas: criação da interface, primeiro uso da nova, último uso da antiga, remoção da antiga. Use análise de sobrevivência, porque muitas não terão a quarta data. É o mesmo cuidado que Tërnava teve com as flags [@ternava2026, p. 10].

**Dado.** Público e gratuito. O módulo `ast` da aula já faz metade da busca.

**Ameaças à validade.** Uma interface com duas implementações pode ser um plug-in, feito para ter várias: leia à mão uma amostra e publique o critério. Projetos abertos não têm a pressão de prazo de uma empresa. Uma troca abandonada e revertida some do código atual; procure nos commits.

**Viabilidade.** Uma pessoa, oito semanas, com metade do tempo na leitura manual.

**O que mudaria o conselho desta aula.** Se a maioria das trocas nunca apagar a antiga, a condição (d) da definição é um desejo, e a aula deveria recomendar a técnica só para quem já tem rotina de limpeza.

# lembrar
## O que está firme e o que é aposta
**Firme, porque se demonstra.** Sem estado e com respostas iguais, a flag pode girar à vontade. Com estado, alguém precisa recompô-lo a cada giro. A disputa em um encontro cresce, no máximo, com o quadrado do tempo separado. O estoque de flags é a entrada vezes a vida.

**Bem apoiado.** Mudanças maiores e mais demoradas aparecem junto de mais conflitos, em dezenas de milhares de junções. Refatorações também. Conflitos semânticos existem, são silenciosos, e as ferramentas de pesquisa ainda perdem a maioria deles.

**Apoiado com ressalva.** Adotar flags andou junto de menos esforço de junção, com efeito pequeno e grupo de comparação. Integração contínua ajuda em várias coisas, e acelerar a entrega não é garantido.

**Ofício.** A sequência de passos, a catraca, a bomba-relógio e a escolha das famílias de flags vêm de profissionais respeitados. Nenhuma foi medida de forma que se possa citar um efeito.

## Três discussões abertas
**Ramo curto conta como ramo?** Muita gente que diz trabalhar direto no principal usa ramos de um dia, com revisão antes de juntar. Hammant era contra até os curtos [@hammant2007]. O guia do DORA aceita ramos de poucas horas [@dora]. O teorema da janela fica do lado de quem mede **horas**, e não do lado de quem discute nomes. **Como investigar:** relacionar a idade do ramo na hora de juntar com o que acontece depois, dentro do mesmo time. **Ameaça:** a mudança difícil demora mais *e* dá mais problema.

**Que combinações de flags testar?** Schröder e colegas discordam da ideia, comum entre profissionais, de que flags quase nunca interagem: no Office há centenas que dependem umas das outras [@schroder2022, p. 1420]. A saída deles é descobrir as dependências nos registros. Falta saber se isso funciona em sistemas menores, com menos registros. **Como investigar:** repetir o método em um projeto de porte médio e comparar com a leitura do código. **Ameaça:** o registro só mostra os pares que já aconteceram.

**A máquina pode apagar sozinha?** Os números da DoorDash são animadores, vêm da própria empresa, e uma pessoa revisou cada mudança [@chandratre2026, p. 1 e 4]. Se apagar ficar barato, talvez os times criem mais flags, e o estoque fique igual. **Como investigar:** medir entrada, vida e estoque antes e depois da automação. **Ameaça:** quem adota a ferramenta está em campanha de limpeza.

## O que faria esta aula mudar de conselho
- Medidas de que a convivência média das duas implementações passa de um ano na maioria dos casos. A técnica continuaria útil, e a recomendação viria com mais avisos.
- Ferramentas que detectassem a maior parte dos conflitos semânticos na junção. O ramo longo ficaria mais barato, e a virada da conta iria para depois do dia 42.
- Um estudo com sorteio, dentro de uma empresa, em que juntar todo dia não mudasse nem defeitos nem atraso.

## Se você guardar quatro frases
- **Uma entrada, todos por ela**, e só então a peça nova.
- **Se a peça lembra de alguma coisa, a flag não é uma volta.**
- **Leia a chave uma vez por pedido** e leve a decisão junto.
- **A troca termina quando a antiga e a flag saem.** Antes disso, você tem duas.
