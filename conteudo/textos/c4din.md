# ideia
## O mesmo autor recomenda uma destas visões e desaconselha a outra
As duas visões desta aula moram na mesma prateleira do C4, a das que complementam os níveis principais. O conselho sobre cada uma é oposto.

Sobre o **diagrama dinâmico**, a documentação responde "não" à pergunta "é recomendado?". Pede uso com parcimônia, para padrões que se repetem ou para operações com muitas interações [@c4dynamic]. Sobre o **diagrama de implantação**, a resposta é "sim", sem ressalva [@c4deployment].

A diferença faz sentido quando se olha a quantidade. Um sistema tem poucas dezenas de lugares e centenas de operações. Desenhar todos os lugares de um ambiente é uma tarefa que termina. Desenhar todas as operações é uma tarefa que nunca termina, e cada desenho envelhece quando um passo muda. O motivo é leitura desta aula. A documentação dá o conselho, e não a justificativa.

Nem todo mundo concordou com essa economia. Philippe Kruchten, que em 1995 propôs descrever a arquitetura em quatro visões mais uma, dizia que os **cenários** servem em qualquer circunstância, e que a visão física é que pode ser dispensada quando há um processador só [@kruchten1995, p. 13]. Para ele, alguns cenários bem escolhidos são o que costura as outras visões e o que primeiro testa se elas funcionam juntas [@kruchten1995, p. 9].

::: debate Cenário é a cola ou é o enfeite?
Kruchten escrevia sobre sistemas de telefonia e controle de tráfego aéreo, em que a ordem e o tempo são o produto. O C4 nasceu para equipes que não desenhavam quase nada, e cada figura a mais era uma chance de desistir. As duas posições cabem em uma regra: escolha **de três a cinco** operações que, se falharem, param o negócio ou confundem o cliente, e desenhe só essas. O intervalo é sugestão desta aula.
:::

## Em 1995, um telefone tirado do gancho já tinha setas numeradas
As duas visões são mais velhas que o C4, e o artigo de Kruchten traz exemplos que ainda ensinam. O caso dinâmico é uma ligação local. Alguém chamado Joe tira o telefone do gancho; o controlador percebe e avisa o terminal; o terminal manda dar o tom de discagem; os dígitos chegam; quando formam um número válido, abre-se uma conversa. As mensagens vão numeradas entre os objetos [@kruchten1995, p. 9-10]. É um diagrama dinâmico completo, com o começo na pessoa.

O caso físico é ainda melhor. O mesmo software de telefonia aparece em **dois** mapas: uma central pequena, em que quase tudo mora no mesmo computador, e uma grande, com processadores separados e nós de reserva [@kruchten1995, p. 8-9]. Kruchten esperava várias configurações, algumas para desenvolver e testar, outras para cada cliente, e tirava daí uma exigência: mudar o mapa deveria mexer o mínimo possível no código [@kruchten1995, p. 8].

Essa frase explica por que a implantação merece figura própria. Se o lugar de cada peça estivesse amarrado no código, o diagrama de contêineres já diria tudo. Como o mesmo contêiner pode rodar de um jeito em cada ambiente, a informação "onde" precisa morar em outra folha.

## O dinâmico reaproveita as caixas e acrescenta a ordem
Um diagrama dinâmico não inventa peças. Ele pega caixas que já existem em outro nível, de sistemas, contêineres ou componentes, e mostra como colaboram em **uma** operação. A base é o diagrama de comunicação da UML, com setas numeradas. A documentação mostra também o estilo de sequência, com o tempo descendo na página, e diz que os dois trazem a mesma informação [@c4dynamic].

A equivalência tem um limite, e ele está na especificação da UML. O diagrama de comunicação corresponde a diagramas de sequência **simples**, sem os recursos que estruturam repetição, alternativa e reúso. Ele também supõe que uma mensagem não ultrapassa outra no caminho, ou que isso não importa [@uml251, p. 599]. Em uma rede de verdade, mensagens se ultrapassam. Se a sua dúvida é sobre ultrapassagem, o estilo de comunicação esconde a resposta.

```svg alt="A mesma operação de três passos em dois estilos. Em cima, três caixas ligadas por setas numeradas. Embaixo, três colunas com linhas que descem e as mesmas setas, uma abaixo da outra" legenda="As três setas são as mesmas. Em cima você vê quem se liga a quem; embaixo, o que vem depois."
<svg viewBox="0 0 400 386" font-family="system-ui"><rect width="400" height="386" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">comunicação: as ligações saltam à vista</text><rect x="12" y="44" width="104" height="44" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="64" y="72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Aplicativo</text><rect x="204" y="44" width="64" height="44" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="236" y="72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">API</text><rect x="284" y="122" width="104" height="44" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="336" y="150" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pedidos</text><path d="M116 58L195.0 58.0" stroke="#a9b7c6" stroke-width="2.5"/><path d="M204 58L194.1 53.2L194.1 62.8z" fill="#a9b7c6"/><circle cx="138" cy="58" r="12" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="138" y="63" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">1</text><path d="M262 88L302.7 116.8" stroke="#a9b7c6" stroke-width="2.5"/><path d="M310 122L304.7 112.4L299.2 120.2z" fill="#a9b7c6"/><circle cx="282" cy="108" r="12" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="282" y="113" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2</text><path d="M204 78L125.0 78.0" stroke="#a9b7c6" stroke-width="2.5"/><path d="M116 78L125.9 82.8L125.9 73.2z" fill="#a9b7c6"/><circle cx="184" cy="78" r="12" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="184" y="83" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">3</text><path d="M12 184H388" stroke="#334155" stroke-width="1.5"/><text x="200" y="210" font-size="15" text-anchor="middle" fill="#a9b7c6">sequência: o tempo desce</text><rect x="12" y="224" width="104" height="34" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="64" y="246" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Aplicativo</text><path d="M64 258V372" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 5"/><rect x="168" y="224" width="104" height="34" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="220" y="246" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">API</text><path d="M220 258V372" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 5"/><rect x="284" y="224" width="104" height="34" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="336" y="246" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pedidos</text><path d="M336 258V372" stroke="#34d399" stroke-width="2" stroke-dasharray="5 5"/><path d="M64 286L211.0 286.0" stroke="#a9b7c6" stroke-width="2.5"/><path d="M220 286L210.1 281.2L210.1 290.8z" fill="#a9b7c6"/><circle cx="142" cy="286" r="12" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="142" y="291" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">1</text><path d="M220 320L327.0 320.0" stroke="#a9b7c6" stroke-width="2.5"/><path d="M336 320L326.1 315.2L326.1 324.8z" fill="#a9b7c6"/><circle cx="278" cy="320" r="12" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="278" y="325" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2</text><path d="M220 354L73.0 354.0" stroke="#a9b7c6" stroke-width="2.5"/><path d="M64 354L73.9 358.8L73.9 349.2z" fill="#a9b7c6"/><circle cx="142" cy="354" r="12" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="142" y="359" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">3</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M64 286H220V320H336M220 354H64"/></circle></svg>
```

O número também tem gramática. Na UML, 3.1.3 vem antes de 3.1.4, dentro da chamada 3.1. Já 3.1a e 3.1b são **concorrentes**: acontecem sem ordem combinada entre si [@uml251, p. 600]. Quase ninguém usa a letra, e por isso muita figura afirma uma ordem que o sistema não garante. A parte "Veja acontecer" trata do estrago que isso faz.

## A mesma operação cabe em três alturas, e só uma responde à dúvida
O diagrama dinâmico não tem nível próprio. A documentação deixa a escolha com você: sistemas, contêineres ou componentes [@c4dynamic]. A abertura de conta de Helena pode ser desenhada nas três alturas.

- **Entre sistemas.** O banco recebe o pedido, consulta um serviço de crédito de outra empresa e responde. Serve para a conversa com o fornecedor ou com o jurídico: quem recebe o dado dela, e quando?
- **Entre contêineres.** É a figura do caso: Aplicativo, API, Pedidos, Sistema Central. Serve ao plantão, porque cada seta atravessa uma rede e cada caixa pode cair sozinha.
- **Entre componentes.** Dentro da API, quem confere o código único antes de gravar? Serve a quem vai mudar o código. As setas são chamadas dentro do mesmo processo, e o tempo delas quase sempre é desprezível.

O erro comum é misturar as alturas na mesma figura, com uma seta que vai de um sistema inteiro a uma parte interna de outro. O leitor deixa de saber o que uma seta custa. Um teste rápido resolve: aponte duas setas quaisquer e pergunte se as duas podem falhar pelo mesmo motivo. Se uma pode se perder na rede e a outra é uma chamada dentro do programa, elas estão em alturas diferentes. O tratamento completo desse defeito está em [aula:diagramaruim].

## O de implantação troca a caixa única por cópias dentro de lugares
No diagrama de contêineres, a API é uma caixa. No de implantação, aparece uma **instância** para cada cópia, dentro de um **nó**. O nó é o lugar onde a cópia roda: uma máquina, uma máquina virtual, um servidor de banco, um serviço de nuvem. Nós podem conter nós. Cada figura mostra um ambiente só, como produção ou testes [@c4deployment].

::: definicao Domínio de falha
Um conjunto de cópias que se espera ver falhar juntas, porque dividem uma fonte de problema. Máquinas que usam o mesmo cabo de energia ou o mesmo equipamento de rede formam um domínio. A definição segue o estudo do Google sobre armazenamento distribuído [@ford2010, p. 5].
:::

Aqui está a leitura que dá valor ao desenho: **cada nó é um candidato a domínio de falha**. A borda de uma caixa de contêineres diz "isto é uma aplicação". A borda de um nó diz "isto cai junto". O aninhamento responde à pergunta do alcance em vários tamanhos: o que para se cai a máquina, a sala, o prédio, a região?

A leitura tem uma armadilha. Nem todo domínio de falha é um lugar. Duas cópias em prédios diferentes que recebem a mesma versão defeituosa às dez da noite caem juntas. O desenho de lugares não mostra isso, e a parte "Quebre de propósito" volta ao assunto.

## Sequência, estados, tempo: qual figura para qual pergunta
Procuramos no mapa do curso uma aula própria de diagrama de sequência ou de estados e **não há**. O que existe são aulas em que o assunto aparece por dentro. A própria documentação do C4 avisa que ele cuida da estrutura estática e sugere completá-lo com diagramas de estado e de tempo da UML quando for preciso [@c4faq]. Esta tabela serve de mapa.

| Pergunta | Figura | Onde continua no curso |
|---|---|---|
| Quem fala com quem, e em que ordem? | Dinâmico, em qualquer dos dois estilos | Aqui |
| Em que situações um pedido pode estar, e como muda? | Diagrama de estados | [aula:statusopen] |
| O que acontece se a resposta não chega? | Dinâmico com o passo que falhou | [aula:falhaparcial] |
| Como desfazer passos já feitos? | Dinâmico com as compensações | [aula:sagatempo] |
| A seta espera resposta ou só avisa? | Convenção de setas | [aula:assincc4] |
| O que para junto? | Implantação | Aqui, e [aula:regiao] para os nomes da nuvem |
| O que aconteceu com **este** pedido, ontem às 14h? | Um rastro gravado, e não um desenho | [aula:sinais] |

A diferença entre a primeira e a segunda linha causa muita figura ruim. O diagrama dinâmico conta **uma história**: um pedido, do começo ao fim. O de estados conta **todas as histórias possíveis de um objeto**: pendente pode virar aberta, recusada ou vencida. Se você se pega desenhando cinco versões do mesmo dinâmico, uma para cada final, a pergunta era de estados.

Os defeitos de desenho que atingem qualquer uma dessas figuras têm aulas próprias: [aula:diagramaruim], [aula:umponto], [aula:cruzamentos] e [aula:notacao].

# imagine
## A lousa da técnica conta uma jogada, e a sala das malas conta outra coisa
**Onde acerta.** A técnica não desenha o campeonato inteiro. Desenha o gol sofrido, com três números. E ela sabe que a lousa não responde onde estão as malas. São duas perguntas e duas figuras.

**Onde engana.** No futebol há uma bola só. O passe 2 não começa antes de o 1 terminar, e a numeração é honesta. Em um sistema há muitas bolas ao mesmo tempo. Dois passos podem acontecer juntos, e escrever 3 e 4 inventa uma fila que não existe.

**O que esconde.** A lousa mostra uma jogada que **aconteceu**. A maioria dos diagramas dinâmicos mostra a jogada **esperada**. As duas se parecem no papel. Uma equipe que investiga uma falha com o desenho da jogada esperada procura o erro em um jogo que não foi jogado.

# preveja
## Sequência ou comunicação? Os experimentos discordam, e isso é uma resposta
A discussão sobre o melhor estilo consome reuniões. Quem prefere o de sequência diz que ele mostra o tempo. Quem prefere o de comunicação diz que ele mostra as ligações. Foi testado várias vezes.

Maria Kutar, Carol Britton, Trevor Barker e Jeni Swan, da Universidade de Hertfordshire, esperavam vantagem para o de sequência. Fizeram três estudos com estudantes. No primeiro, com 124 pessoas e seis situações do cotidiano, a média foi 3,16 em um tipo e 3,18 no outro. No segundo, sem perguntas prontas, também não houve diferença. No terceiro, com 133 pessoas e o funcionamento de um elevador, de novo nada [@kutar2003, p. 4-5, 10-13]. O que fazia diferença era a situação desenhada e a própria pessoa: quem ia bem em um tipo ia bem no outro [@kutar2003, p. 5, 10].

Chanan Glezer, Mark Last, Efrat Nahmani e Peretz Shoval, da Universidade Ben-Gurion, encontraram uma diferença. Em um sistema administrativo, os dois empataram. Em um sistema de tempo real, de monitoramento de segurança, o de comunicação foi mais bem compreendido: 3,3 contra 2,3 acertos em cinco perguntas [@glezer2005, p. 8]. Eles mesmos avisam que isso contradiz o trabalho anterior de Otero e Dolado, que tinha achado o de sequência melhor em tempo real [@glezer2005, p. 12].

| Estudo | Pessoas | Resultado |
|---|---|---|
| Kutar e colegas, estudos A e C | 124 e 133 estudantes | Nenhuma diferença |
| Glezer e colegas, sistema administrativo | Estudantes, em prova | Nenhuma diferença |
| Glezer e colegas, tempo real | Estudantes, em prova | Comunicação melhor |
| Otero e Dolado, como citado por Glezer | Estudantes | Sequência melhor em tempo real |

Há um segundo achado que merece mais fama que o primeiro. A nota que as pessoas davam à facilidade do diagrama **não tinha relação confiável** com o quanto elas acertavam: a correlação foi de 0,21, sem significância [@glezer2005, p. 11]. Perguntar "ficou claro?" em uma reunião mede conforto. Para medir compreensão, pergunte "o que acontece depois do passo 3?".

::: limite O que esses estudos não cobrem
Todos usaram estudantes, situações pequenas e desenhos certos. Nenhum testou quem investiga uma falha às duas da manhã. A conclusão prudente é que o estilo pesa pouco, e que vale escolher pelo que se quer destacar: tempo, ou ligações.
:::

## Quem mantém sistemas dá valor à sequência e quase nenhum à implantação
Na pesquisa com 76 profissionais de manutenção no Brasil, feita em 2004, a comparação entre as três figuras é direta. Entre os que conheciam o Processo Unificado, a pergunta era a importância de cada documento para entender um sistema [@souza2006, p. 39].

| Documento | Nenhuma ou pouca | Alguma | Muita | Respostas |
|---|---|---|---|---|
| Diagrama de sequência | 5 | 30 | 18 | 53 |
| Diagrama de distribuição (implantação) | 20 | 26 | 3 | 49 |
| Diagrama de colaboração | 20 | 28 | 1 | 49 |

Uma pessoa em 49 deu nota máxima ao diagrama de colaboração, que é o antigo nome do estilo adotado pelo C4 dinâmico. Nos experimentos, ele empata ou ganha. Na preferência de quem trabalha, perde feio. Costume pesa.

O artigo chama de "distribuição" o que esta aula lê como implantação. O lugar dele também diz algo sobre a época. Em 2004, o sistema típico rodava em um ou dois servidores que todo mundo conhecia pelo nome. Hoje a mesma aplicação pode ter quarenta cópias em três prédios, e ninguém as conhece. A pergunta "onde isto roda?" ficou mais difícil, e o autor do C4 a colocou entre as recomendadas. Uma pesquisa nova poderia dar outro resultado. Não encontramos uma nesta busca.

## A intuição sobre falhas supõe que elas não se conhecem
A equipe do caso contou duas cópias e ficou tranquila. O erro tem uma forma matemática que quase todo mundo comete: multiplicar chances como se as falhas fossem independentes.

Daniel Ford e colegas mediram o que acontece de verdade durante um ano no armazenamento do Google. Cerca de 37% das quedas de máquinas faziam parte de uma **rajada**, em que pelo menos duas caem com menos de dois minutos de intervalo [@ford2010, p. 5]. Nas rajadas grandes, de dez máquinas ou mais, só 3% tinham todas as vítimas em armários diferentes [@ford2010, p. 6]. As quedas se conhecem, e moram perto.

A mesma medida derruba outra intuição. Em uma das instalações analisadas, a maior parte do tempo fora do ar vinha de reinícios **planejados**, e não de defeito [@ford2010, p. 4]. Quem lê o diagrama de implantação perguntando só "e se quebrar?" esquece a pergunta mais frequente: "e quando nós mesmos desligarmos esta caixa para atualizar?".

## "Deu erro" é lido como "não aconteceu"
A última previsão que falha é a da própria tela. Helena leu "erro, tente de novo" e concluiu que não havia conta. A conclusão é razoável e errada. O prazo termina a espera, e não o trabalho. A teoria disso está em [aula:falhaparcial].

Aqui interessa o que o desenho pode fazer. Um diagrama dinâmico que termina no passo 4 conta a história do banco. Para contar a de Helena, falta uma seta: a resposta que não chegou. Quase nenhuma figura desenha a seta que **não** acontece. Desenhe-a, tracejada e cortada, com a frase que a pessoa viu na tela. É a seta mais importante da figura.

# rodar
## Bruna fez três coisas no quadro, e só uma foi desenhar
Olhe de novo o último passo do caso. Bruna escreveu os quatro passos, somou o tempo ao lado e marcou 2.000 entre o 2 e o 4. O desenho é o que aparece. O que mudou a conversa foi a **marca**: um instante de outro relógio, posto dentro da linha do banco.

Toda investigação de falha em sistema com mais de uma parte tem essa estrutura. Existem vários relógios, e cada pessoa conta a história do seu. A figura útil é a que põe dois deles na mesma escala. Um diagrama dinâmico sem tempo mostra a ordem dentro do banco e deixa Helena de fora.

## Numerar é afirmar uma ordem, e muita ordem é invenção
Suponha que o banco acrescente um passo: conferir a foto do documento, que leva 800 ms. A foto não depende da criação da conta, nem a criação depende da foto. As duas só precisam vir depois de "anotar pendente" e antes de "marcar aberta". Que número a foto recebe?

Se a figura usa 3 e 4, ela afirma que um vem antes do outro. Em 1978, Leslie Lamport mostrou por que essa afirmação é mais forte do que parece. Em um sistema com várias máquinas, a relação "aconteceu antes" é uma **ordem parcial**: para alguns pares de eventos não existe resposta, porque nenhum influenciou o outro. Ele observou que os problemas costumam surgir porque as pessoas não percebem isso [@lamport1978, p. 558].

Ivan Beschastnikh e colegas dizem o mesmo sobre registros de sistemas: pôr tudo em uma fila única engana, mesmo com relógios perfeitos, porque esconde que os eventos podiam ter acontecido ao contrário [@beschastnikh2020, p. 2]. Um diagrama com 1, 2, 3, 4, 5 é exatamente essa fila.

::: definicao Ordem de uma operação
Um conjunto de passos com uma relação de dependência: $a \prec b$ quando $b$ só pode começar depois que $a$ termina. Dois passos são **concorrentes** quando nem $a \prec b$ nem $b \prec a$. Um diagrama numerado em fila escolhe **uma** das ordens compatíveis com a relação.
:::

O tempo total também muda. Em fila, somam-se todos. Com passos concorrentes, vale outra regra.

::: teorema A operação dura o caminho mais longo
Se cada passo começa assim que terminam todos os de que ele depende, e não há disputa por recursos, a duração total é a maior soma de tempos ao longo de um caminho de dependências.
:::

::: demonstracao
Seja $T(p)$ o instante em que o passo $p$, de duração $d(p)$, termina. Pela hipótese, $T(p) = d(p) + \max_{a \prec p} T(a)$, com máximo zero se $p$ não depende de ninguém. Mostremos que $T(p)$ é o peso $L(p)$ do caminho mais pesado que termina em $p$, por indução no número de passos anteriores a $p$. Sem anteriores, os dois valem $d(p)$. Com anteriores, todo caminho que termina em $p$ é $p$ sozinho ou um caminho que termina em algum $a \prec p$ seguido de $p$. O mais pesado pesa $d(p) + \max_a L(a)$, que por hipótese de indução é $d(p) + \max_a T(a) = T(p)$. A operação termina no maior $T(p)$.
:::

```python rodar
from functools import cache
from itertools import permutations

ms = {"pedir": 100, "anotar": 50, "criar conta": 2500, "conferir foto": 800, "marcar aberta": 50}
depois_de = {
    "pedir": [],
    "anotar": ["pedir"],
    "criar conta": ["anotar"],
    "conferir foto": ["anotar"],
    "marcar aberta": ["criar conta", "conferir foto"],
}


@cache
def fim(p):
    return ms[p] + max((fim(a) for a in depois_de[p]), default=0)


def valida(ordem):
    return all(ordem.index(a) < ordem.index(p) for p in ordem for a in depois_de[p])


print("um por vez:", sum(ms.values()), "ms")
print("caminho mais longo:", max(map(fim, ms)), "ms")
print("ordens possíveis:", sum(map(valida, permutations(ms))))
ms["conferir foto"] = 0
fim.cache_clear()
print("foto instantânea:", max(map(fim, ms)), "ms")
```

```svg alt="Barras no tempo. Em vermelho, pedir, anotar, criar conta e marcar somam 2.700 ms. Em azul, conferir foto ocupa 800 ms em paralelo e tem 1.700 ms de folga. Uma linha amarela marca 2.000 ms, quando a tela desiste" legenda="Tempo em milissegundos, inventado. Tornar a barra azul instantânea não move o fim da operação."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="20" y="60" width="13" height="34" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="14" y="50" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">pedir e anotar</text><rect x="33" y="60" width="7" height="34" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="0" y="60" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700"></text><rect x="40" y="60" width="333" height="34" rx="4" fill="#4a2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="172" y="83" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">criar conta, 2.500</text><rect x="373" y="60" width="7" height="34" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="392" y="50" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">marcar</text><rect x="40" y="122" width="107" height="34" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="40" y="176" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">conferir foto, 800</text><path d="M147 139H373" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 5"/><text x="215.951" y="132" font-size="15" text-anchor="middle" fill="#6aaeff">folga: 1.700 ms</text><path d="M373 98V152" stroke="#6aaeff" stroke-width="2"/><path d="M287 34V200" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="286.6" y="26" font-size="15" text-anchor="middle" fill="#facc15">a tela desiste: 2.000</text><path d="M20 206H384" stroke="#94a3b8" stroke-width="2"/><text x="24" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="153.3" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">1.000</text><text x="286.6" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">2.000</text><text x="379.91" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">2.700</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#fb8b8b">vermelho: encurtar aqui encurta o total</text></svg>
```

Leia a última linha da saída. Tornar a conferência da foto **instantânea** não tira nem um milissegundo da espera de Helena. A foto não está no caminho mais longo. Ela tem 1.700 ms de folga. Uma equipe que olha a figura em fila vê cinco passos e escolhe acelerar o segundo mais lento. É trabalho jogado fora.

O engano é comum em empresas grandes. Zhizhou Zhang e colegas construíram na Uber uma ferramenta para achar o caminho crítico em rastros de cerca de 40 mil pontos de entrada. Com ela, encontraram chamadas que esperavam umas pelas outras sem motivo e podiam correr juntas [@zhang2022, p. 655, 657]. Eles resumem a regra: para acelerar o serviço, é preciso mexer no que está no caminho crítico [@zhang2022, p. 658].

::: limite Onde o teorema não vale
Passos que disputam o mesmo processador, o mesmo banco ou a mesma conexão não correm de verdade em paralelo. Tempos também variam: o caminho mais longo de terça pode não ser o de quarta. Por isso a figura deve dizer de onde saiu cada tempo, "mediana de novembro" ou "um pedido lento de 12/11", e nunca misturar os dois.
:::

## Os tempos de cada passo não se somam quando são percentis
Há uma tentação forte ao preencher uma figura: pegar, em cada passo, o tempo que 95% dos pedidos respeitam, e somar. O resultado parece o tempo que 95% das operações respeitam. Não é. A soma de percentis não é o percentil da soma, em geral. A aula [aula:cauda] demonstra isso e mostra o tamanho do erro.

Para a figura, a regra prática é curta. Escreva nos passos o tempo de **um** pedido real, ou a mediana, e diga qual. Escreva o percentil alto só no total, medido de ponta a ponta.

## Um diagrama dinâmico escrito por um regulador
O melhor exemplo brasileiro que encontramos de operação descrita com ordem e tempo não está em um livro de software. Está no Manual de Tempos do Pix, do Banco Central. A versão 7.0 descreve o ciclo de uma transferência com instantes nomeados, ilustra o ciclo em uma linha do tempo e fixa limites para trechos dela.

O limite total é de 40 segundos no canal principal. A contagem começa quando a instituição de quem paga recebe a ordem e termina quando o dinheiro troca de conta no sistema do Banco Central. Se passar disso, a transação é rejeitada [@pixtempos, p. 3].

```svg alt="Três colunas: quem paga, Banco Central e quem recebe. A ordem sai de quem paga em t1, chega ao Banco Central em t1 linha, segue em t2 a quem recebe, volta em t3 linha; em t4 o dinheiro troca de conta, em t5a o aviso fica disponível e em t6a a pessoa é avisada" legenda="O tempo desce. O apóstrofo marca o instante visto do outro lado. Desenho desta aula, a partir da lista de instantes do Manual de Tempos do Pix 7.0."
<svg viewBox="0 0 400 396" font-family="system-ui"><rect width="400" height="396" fill="#0f1419"/><rect x="4" y="12" width="124" height="34" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="66" y="34" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">quem paga</text><path d="M66 46V330" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 5"/><rect x="138" y="12" width="124" height="34" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="34" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Banco Central</text><path d="M200 46V330" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><rect x="272" y="12" width="124" height="34" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="334" y="34" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">quem recebe</text><path d="M334 46V330" stroke="#34d399" stroke-width="2" stroke-dasharray="5 5"/><path d="M74 104L183.1 120.6" stroke="#a9b7c6" stroke-width="2.5"/><path d="M192 122L182.9 115.8L181.5 125.2z" fill="#a9b7c6"/><path d="M208 152L317.1 168.6" stroke="#a9b7c6" stroke-width="2.5"/><path d="M326 170L316.9 163.8L315.5 173.2z" fill="#a9b7c6"/><path d="M326 204L216.9 220.6" stroke="#a9b7c6" stroke-width="2.5"/><path d="M208 222L218.5 225.2L217.1 215.8z" fill="#a9b7c6"/><path d="M192 278L82.8 303.9" stroke="#a9b7c6" stroke-width="2.5"/><path d="M74 306L84.7 308.4L82.5 299.1z" fill="#a9b7c6"/><circle cx="66" cy="70" r="6" fill="#6aaeff"/><text x="54" y="75" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">t0'</text><circle cx="66" cy="104" r="6" fill="#6aaeff"/><text x="54" y="109" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">t1</text><circle cx="200" cy="122" r="6" fill="#facc15"/><text x="212" y="127" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">t1'</text><circle cx="200" cy="152" r="6" fill="#facc15"/><text x="188" y="157" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">t2</text><circle cx="334" cy="170" r="6" fill="#34d399"/><text x="346" y="175" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">t2'</text><circle cx="334" cy="204" r="6" fill="#34d399"/><text x="346" y="209" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">t3</text><circle cx="200" cy="222" r="6" fill="#facc15"/><text x="188" y="227" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">t3'</text><circle cx="200" cy="250" r="6" fill="#facc15"/><text x="212" y="255" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">t4</text><circle cx="200" cy="278" r="6" fill="#facc15"/><text x="212" y="283" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">t5a</text><circle cx="66" cy="310" r="6" fill="#6aaeff"/><text x="54" y="315" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">t6a</text><text x="200" y="356" font-size="15" text-anchor="middle" fill="#facc15">t4: o dinheiro troca de conta</text><text x="200" y="380" font-size="15" text-anchor="middle" fill="#e6edf3">limite de t0' a t4: 40 segundos</text></svg>
```

| Trecho | O que mede | Metade das vezes, até | Limite alto |
|---|---|---|---|
| t0' a t1 | A instituição de quem paga prepara a ordem | 0,9 s | 1,5 s em 95% |
| t2 a t3' | A instituição de quem recebe aceita | 1,4 s | 2,3 s em 95% |
| t0' a t6a | O que a pessoa que paga espera | 6,0 s | 10,0 s em 99% |

Os valores são os da versão 7.0, lida em 29 de dezembro de 2026 [@pixtempos, p. 10-11]. Quatro escolhas desse documento valem para qualquer figura.

**Cada instante tem dono.** O manual usa t2 para o momento visto por um lado e t2' para o mesmo acontecimento visto pelo outro. A diferença entre os dois mistura a viagem da mensagem com o desacordo dos relógios [@pixtempos, p. 8].

**Relógios de casas diferentes não se misturam.** O texto proíbe usar relógios de instituições diferentes na mesma conta, porque uma pequena diferença distorceria o resultado [@pixtempos, p. 8]. Veja a tabela: os três trechos começam e terminam em instantes de **um mesmo** relógio, ou em marcas gravadas por ele. É a versão regulatória do aviso de Lamport.

**A espera da pessoa é um trecho próprio.** De t0' a t6a, conta-se o que Helena vive, e não o que o sistema central vive.

**Metade e quase todos são números diferentes.** Seis e dez segundos convivem na mesma linha, e ninguém soma os dos trechos para obter o total.

## Quem investiga acidente de avião começa acertando os relógios
Um avião leva dois gravadores: o das vozes da cabine e o dos dados do voo. Eles são independentes e muitas vezes não têm uma escala de tempo comum. Antes de dizer que o alarme tocou **antes** da frase do piloto, alguém precisa alinhar os dois. William Tuccio e Harold Townsend descrevem o método: achar acontecimentos que aparecem nos dois gravadores, como o aperto do botão do microfone, e usá-los para ajustar uma escala à outra [@tuccio2012]. A agência que investiga acidentes nos Estados Unidos usa também as gravações do controle de tráfego, que trazem código de tempo, para fixar a hora local de um ou mais acontecimentos [@ntsbcvr].

O botão do microfone é uma boa ideia para levar ao plantão. Em um sistema, o acontecimento comum é uma mensagem: ela sai de um lado e chega ao outro. O código do pedido, gravado pelas duas partes, faz o papel do botão. Com um punhado de mensagens nos dois sentidos, você descobre se o relógio da API está adiantado em relação ao do Sistema Central, e em quanto, mais ou menos.

Dois cuidados vêm da mesma comparação. O alinhamento precisa de **vários** pontos em comum, porque um só não mostra se um relógio também anda mais depressa. E o resultado deve ser escrito com a margem dele. "O alarme tocou cerca de um segundo antes, com meio segundo de incerteza" é uma frase de perícia. "Tocou às 14:03:07,412" finge uma certeza que o método não deu. A teoria do acerto de relógios está em [aula:relogio].

::: experimento Faça a sua linha do tempo com um pedido só
Escolha uma operação que gerou reclamação no último mês. Ache **um** pedido e anote, dos registros, o instante em que cada parte o recebeu e respondeu. Escreva ao lado de cada instante de qual relógio ele veio. Se dois instantes vizinhos vêm de relógios diferentes e a diferença é menor que alguns décimos de segundo, escreva "ordem desconhecida" entre eles. Só então numere. Quase sempre aparece um passo que ninguém da sala sabia que existia.
:::

## A decisão da equipe pede duas histórias, e não uma
A equipe decidiu responder "recebido" depois do passo 2 e deixar o aplicativo consultar a situação. Muita gente tenta desenhar isso acrescentando setas à figura antiga. Fica confuso, porque agora existem **duas operações** que correm em paralelo e se encontram em um registro.

A primeira história é "pedir": Helena toca, a API anota "pendente", a tela diz "recebemos". Dura 150 ms no caso, e termina. A segunda é "criar", e ninguém espera por ela: a API pega o pendente, manda criar a conta, marca "aberta". Dura 2.550 ms. Uma terceira, curtinha, se repete: o aplicativo pergunta a situação e recebe "pendente" ou "aberta".

Desenhe cada uma em separado e marque o ponto de encontro, que é o registro em Pedidos. A figura fica honesta sobre o que mudou: nada ficou mais rápido. Os mesmos 2.700 ms existem. O que mudou é **quem espera por eles**. Também fica visível a obrigação nova. Se a segunda história parar no meio, há um pendente que ninguém está olhando. Alguém precisa procurar pendentes antigos, e esse alguém é uma quarta história, que quase sempre falta no desenho e no sistema.

## O que ficou de fora do caso, e por quê
O caso tem quatro passos em fila de propósito. Uma abertura de conta de verdade consulta cadastros, listas de restrição e sistemas de crédito, e vários desses passos correm juntos. Se você acrescentasse tudo, a marca de Bruna sumiria no meio. O recorte de uma figura dinâmica é a **dúvida**: ficam os passos sem os quais a dúvida não se explica. O resto vira uma caixa com um tempo.

# linhas
## Anatomia de uma seta numerada
A folha do caso é uma lista de frases. Cada frase tem as peças que uma seta precisa ter, e vale separá-las.

| Peça | No passo 3 | Se faltar |
|---|---|---|
| Número | 3 | Não se sabe o que veio antes |
| Quem começa | a API | A culpa vai para a caixa errada |
| Quem recebe | o Sistema Central | Não se sabe quem está trabalhando |
| Verbo e assunto | manda criar a conta | A seta vira "integra" |
| Espera ou não? | espera | Não se sabe se o tempo conta |
| Tempo, e de onde saiu | 2.500 ms, inventado | O prazo não pode ser comparado |
| O que fica gravado | a conta, no Sistema Central | Não se sabe o que sobrou se parar aqui |

As três últimas são as que mais faltam em figuras reais, e são as que respondem a perguntas de falha. A última merece um costume: marque na figura os pontos em que algo **fica gravado**. São os pontos de retorno. Se tudo parar entre os passos 2 e 3, existe um "pendente" e nenhuma conta. Se parar entre 3 e 4, existe uma conta e um "pendente". O segundo caso é o de Helena, e é o que exige conferência entre os dois registros.

O C4 pede que a descrição da seta combine com o sentido dela e seja específica, e recomenda dizer a tecnologia nas ligações entre contêineres [@c4notation]. O tempo e o ponto de retorno são acréscimos desta aula.

## Um exemplo não é uma regra
Um diagrama dinâmico mostra que uma história **pode** acontecer. Quem lê costuma entender que ela **sempre** acontece. A diferença parece filosófica até alguém programar a partir da figura.

Werner Damm e David Harel atacaram esse problema em 2001. Eles estenderam uma linguagem clássica de diagramas de mensagens para que cada diagrama declare se é existencial, um cenário possível, ou universal, uma exigência, e para que se possa desenhar também o que é proibido [@damm2001].

Você não precisa da notação deles para aproveitar a ideia. Escreva uma destas três frases no título:

- **"Exemplo:** abrir conta quando tudo dá certo." Mostra um caminho.
- **"Sempre:** nenhuma conta é criada sem um pendente gravado antes." É uma regra, e merece um teste.
- **"Nunca:** a tela mostra erro enquanto o pedido está em andamento." É uma proibição, e também merece um teste.

A terceira é a decisão da equipe do Banco Alameda, dita em uma linha. Repare que nenhum exemplo a prova. Cem diagramas de histórias felizes não mostram que a história proibida não existe.

::: exemplo A mesma figura, lida de dois jeitos
A figura mostra: 1, pedir; 2, anotar; 3, criar; 4, marcar aberta.

**Lida como exemplo:** "já vi isto acontecer". Verdade.

**Lida como regra:** "todo pedido anotado termina aberto". Falso: a criação pode ser recusada, e o pendente fica para sempre se ninguém cuidar.

A pessoa que escreveu o atendimento leu do segundo jeito, e por isso Paulo não tinha resposta para Helena.
:::

## O alcance da falha é uma conta que o desenho deixa fazer com o dedo
A dica da primeira passada foi tampar uma máquina com a mão. Isso tem uma forma exata. Um diagrama de implantação é uma **árvore de lugares**, com cópias nas folhas. Derrubar um nó apaga todas as cópias dentro dele. Uma operação precisa de um conjunto $R$ de contêineres. Ela sobrevive se cada um de $R$ ainda tem pelo menos uma cópia de pé.

::: teorema Quando uma operação aguenta a perda de qualquer lugar de um nível
Considere a queda de um único lugar do nível $\ell$ (por exemplo, uma sala). A operação que precisa dos contêineres em $R$ sobrevive a **qualquer** queda desse tipo se e somente se cada contêiner de $R$ tem cópias em pelo menos dois lugares diferentes do nível $\ell$. Supõe-se que uma cópia de pé atende sozinha.
:::

::: demonstracao
Se cada contêiner de $R$ tem cópias em dois lugares do nível $\ell$, a queda de um deles deixa a cópia do outro, porque lugares diferentes do mesmo nível não têm cópias em comum. A operação sobrevive. Reciprocamente, se algum contêiner $c \in R$ tem todas as cópias dentro de um só lugar $x$ do nível $\ell$, a queda de $x$ apaga todas. Então $c$ para, e a operação para com ele.
:::

O "para cada" é o que as equipes esquecem. Ter duas cópias da API em prédios diferentes não ajuda se Pedidos mora em um só. A sobrevivência da operação é a do contêiner **mais mal distribuído**.

O programa percorre todos os lugares de uma implantação. O banco comprou uma segunda máquina e copiou tudo nela, na mesma sala:

```python rodar
copias = [
    ("API", "prédio 1/sala 1/máquina A"),
    ("Pedidos", "prédio 1/sala 1/máquina A"),
    ("API", "prédio 1/sala 1/máquina B"),
    ("Pedidos", "prédio 1/sala 1/máquina B"),
    ("Sistema Central", "prédio 2/sala 9/máquina Z"),
]
preciso = {"API", "Pedidos", "Sistema Central"}


def lugares(copias):
    todos = set()
    for _, onde in copias:
        partes = onde.split("/")
        for n in range(1, len(partes) + 1):
            todos.add("/".join(partes[:n]))
    return sorted(todos)


def derruba(copias, lugar):
    vivos = {quem for quem, onde in copias if not (onde + "/").startswith(lugar + "/")}
    return sorted(preciso - vivos)


for lugar in lugares(copias):
    faltam = derruba(copias, lugar)
    print(f"{lugar:27}", "para: " + ", ".join(faltam) if faltam else "continua")
```

```svg alt="Prédio 1 contém sala 1, que contém as máquinas A e B, cada uma com API e Pedidos. Prédio 2 contém a máquina Z, com o Sistema Central. As máquinas A e B estão em verde; sala 1, prédio 1, prédio 2 e máquina Z em vermelho" legenda="A segunda máquina tornou verdes só as bordas de dentro. Comprar mais máquinas na sala 1 não muda nenhuma borda vermelha."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="8" y="10" width="268" height="196" rx="9" fill="#231619" stroke="#fb8b8b" stroke-width="2.5"/><text x="20" y="32" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">prédio 1</text><rect x="20" y="42" width="244" height="152" rx="9" fill="#2b1a1e" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="32" y="64" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">sala 1</text><rect x="30" y="74" width="106" height="108" rx="9" fill="#12241f" stroke="#34d399" stroke-width="2.5"/><text x="83" y="94" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">máquina A</text><rect x="40" y="102" width="86" height="30" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="83" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">API</text><rect x="40" y="142" width="86" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="83" y="162" font-size="15" text-anchor="middle" fill="#e6edf3">Pedidos</text><rect x="148" y="74" width="106" height="108" rx="9" fill="#12241f" stroke="#34d399" stroke-width="2.5"/><text x="201" y="94" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">máquina B</text><rect x="158" y="102" width="86" height="30" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="201" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">API</text><rect x="158" y="142" width="86" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="201" y="162" font-size="15" text-anchor="middle" fill="#e6edf3">Pedidos</text><rect x="286" y="10" width="106" height="196" rx="9" fill="#231619" stroke="#fb8b8b" stroke-width="2.5"/><text x="339" y="32" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">prédio 2</text><rect x="294" y="74" width="90" height="108" rx="9" fill="#2b1a1e" stroke="#fb8b8b" stroke-width="2.5"/><text x="339" y="94" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">máquina Z</text><rect x="302" y="118" width="74" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="339" y="141" font-size="15" text-anchor="middle" fill="#e6edf3">Central</text><rect x="24" y="222" width="18" height="16" rx="3" fill="none" stroke="#34d399" stroke-width="3"/><text x="52" y="235" font-size="15" text-anchor="start" fill="#34d399">cai uma destas: continua</text><rect x="24" y="248" width="18" height="16" rx="3" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="52" y="261" font-size="15" text-anchor="start" fill="#fb8b8b">cai um destes: para tudo</text></svg>
```

A segunda máquina resolveu a queda de uma máquina. Não resolveu nada acima. E o Sistema Central, de outro time, continua com uma cópia só: a operação inteira depende da máquina Z, que nem aparece nos desenhos da equipe. Inclua no diagrama, mesmo como caixa fechada, tudo de que a operação precisa.

::: limite Duas suposições escondidas no teorema
"Uma cópia de pé atende sozinha" é falso se cada cópia já trabalha com 70% da capacidade: perder metade derruba o resto. E o teorema trata de **uma** queda por vez. Lugares que caem juntos por outro motivo contam como um só, e é disso que trata uma seção adiante. Distribuir cópias de modo ótimo quando os lugares formam uma árvore é um problema estudado, com algoritmos próprios [@mills2017].
:::

## Uma cópia de pé só atende se sobrar espaço nela
A primeira suposição escondida merece conta própria, porque o desenho pode carregá-la. Suponha $n$ cópias iguais, cada uma ocupada em uma fração $\rho$ da capacidade, com a carga dividida por igual. Um lugar com $k$ delas cai.

::: teorema A folga que a perda exige
As cópias restantes dão conta da mesma carga se e somente se
$$ \rho \le 1 - \frac{k}{n} $$
:::

::: demonstracao
A carga total, medida em cópias cheias, é $n\rho$. Depois da queda restam $n-k$ cópias, cuja capacidade total é $n-k$. A carga cabe quando $n\rho \le n-k$, e dividir por $n$ dá o resultado.
:::

| Desenho | Perde-se | Ocupação máxima antes da queda |
|---|---|---|
| 2 cópias em 2 lugares | 1 de 2 | 50% |
| 3 cópias em 3 lugares | 1 de 3 | 67% |
| 6 cópias em 3 lugares | 2 de 6 | 67% |
| 6 cópias em 2 lugares | 3 de 6 | 50% |

Compare a terceira linha com a quarta. O número de cópias é o mesmo, e o que muda a folga é o número de **lugares**. A conta é um limite otimista: perto de 100% de ocupação as filas crescem muito antes de a capacidade acabar, como mostra [aula:cauda]. Na prática, escreva ao lado de cada nó a ocupação no pior horário. Uma figura com "duas cópias, 70%" conta uma história bem diferente de "duas cópias".

## Uma causa comum pequena manda no resultado
A dissertação de Gervásio Teixeira, na Universidade Federal de Pernambuco, dá números para brincar. Ele modelou a disponibilidade de uma plataforma de ensino Moodle. Com um servidor, 99,75%, ou 21,89 horas fora do ar por ano. Duplicando tudo, o modelo chega a 99,9994%, ou 0,055 hora, uns três minutos [@teixeira2025, p. 80-81].

O salto é enorme, e é bom saber de onde vem. O modelo de blocos usado para a versão duplicada supõe que os blocos falham de modo independente, como o próprio autor explica ao falar das limitações da técnica [@teixeira2025, p. 54]. Dá para refazer a conta de cabeça: a chance de uma cópia estar fora é 0,0025, e a de as duas estarem, se não se conhecem, é o quadrado disso.

A engenharia de usinas nucleares aprendeu a desconfiar desse quadrado. O modelo mais antigo e simples para isso, o do **fator beta**, supõe que uma fração $\beta$ das falhas vem de uma causa que atinge todas as cópias de uma vez [@nureg5485, p. A-5]. Com $U$ para a indisponibilidade de uma cópia e $n$ cópias:

$$ U_n \approx \beta\,U + \big((1-\beta)\,U\big)^n $$

::: teorema Cópias têm piso
Para todo $n$, $U_n > \beta\,U$ quando $0 < \beta < 1$ e $U > 0$. Acrescentar cópias nunca leva a indisponibilidade abaixo de $\beta U$.
:::

::: demonstracao
O segundo termo é a potência de um número positivo, logo é positivo, e $U_n = \beta U + (\text{positivo}) > \beta U$. Como $(1-\beta)U < 1$, esse termo vai a zero quando $n$ cresce, e $U_n$ se aproxima de $\beta U$ sem alcançá-lo.
:::

Aplicando ao Moodle, com frações escolhidas por esta aula:

```python rodar
fora = 1 - 0.997503
print("uma cópia:", f"{fora * 8760:.1f} h por ano")
for comum in (0, 0.01, 0.05, 0.10):
    linha = []
    for copias in (2, 3, 4):
        juntas = comum * fora + ((1 - comum) * fora) ** copias
        linha.append(f"{juntas * 8760 * 60:6.1f}")
    print(f"causa comum {comum:4.0%}:", *linha, "min")
```

```svg alt="Barras de minutos fora do ar por ano para causa comum de 0, 1, 5 e 10%. Com duas cópias: 3, 16, 69 e 134. Com três: 0, 13, 66 e 131" legenda="Compare azul e verde em cada par: a terceira cópia quase não ajuda. Compare os pares entre si: a causa comum é que manda. O ponto de partida é um servidor fora 21,9 horas por ano."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">minutos fora do ar por ano</text><text x="58" y="66" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">0%</text><rect x="68" y="40" width="7" height="16" rx="2" fill="#6aaeff"/><text x="80.93" y="53" font-size="15" text-anchor="start" fill="#6aaeff">3</text><rect x="68" y="59" width="2" height="16" rx="2" fill="#34d399"/><text x="76" y="72" font-size="15" text-anchor="start" fill="#34d399">0</text><text x="58" y="118" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">1%</text><rect x="68" y="92" width="34" height="16" rx="2" fill="#6aaeff"/><text x="108.23" y="105" font-size="15" text-anchor="start" fill="#6aaeff">16</text><rect x="68" y="111" width="28" height="16" rx="2" fill="#34d399"/><text x="101.51" y="124" font-size="15" text-anchor="start" fill="#34d399">13</text><text x="58" y="170" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">5%</text><rect x="68" y="144" width="144" height="16" rx="2" fill="#6aaeff"/><text x="218.06" y="157" font-size="15" text-anchor="start" fill="#6aaeff">69</text><rect x="68" y="163" width="138" height="16" rx="2" fill="#34d399"/><text x="211.76" y="176" font-size="15" text-anchor="start" fill="#34d399">66</text><text x="58" y="222" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">10%</text><rect x="68" y="196" width="281" height="16" rx="2" fill="#6aaeff"/><text x="355.19" y="209" font-size="15" text-anchor="start" fill="#6aaeff">134</text><rect x="68" y="215" width="276" height="16" rx="2" fill="#34d399"/><text x="349.52" y="228" font-size="15" text-anchor="start" fill="#34d399">131</text><rect x="68" y="256" width="16" height="14" fill="#6aaeff"/><text x="92" y="268" font-size="15" text-anchor="start" fill="#6aaeff">2 cópias</text><rect x="196" y="256" width="16" height="14" fill="#34d399"/><text x="220" y="268" font-size="15" text-anchor="start" fill="#34d399">3 cópias</text><text x="200" y="294" font-size="15" text-anchor="middle" fill="#a9b7c6">à esquerda: falhas de causa comum</text></svg>
```

Com só 5% de causa comum, os três minutos viram mais de uma hora. A terceira e a quarta cópias não mudam quase nada. O dinheiro delas renderia mais se gasto em separar: outro prédio, outra rede, outro horário de atualização. É essa a pergunta que o diagrama de implantação deve provocar: **o que estas duas cópias têm em comum?**

O guia da comissão nuclear dos Estados Unidos chama as respostas de **fatores de acoplamento** e as organiza em três famílias: características físicas iguais, operação igual e ambiente igual [@nureg5485, p. 18]. Traduzidas para software, por conta desta aula:

| Família | Na usina | No sistema |
|---|---|---|
| Física | Mesmo projeto, mesmo lote de peças | Mesma versão, mesma biblioteca, mesmo certificado |
| Operação | Mesma equipe, mesmo procedimento | Mesma esteira, mesmo horário, mesma senha de administração |
| Ambiente | Mesma sala, mesma umidade | Mesmo prédio, mesma rede, mesma conta na nuvem |

Só a terceira aparece sozinha em um desenho de lugares. As duas primeiras precisam ser escritas, e uma anotação ao lado do nó resolve: "mesma versão, publicada junto".

::: limite O que não fazer com este modelo
Os valores de $\beta$ usados aqui são ilustrativos. O guia nuclear tira os dele de décadas de registros de bombas e geradores, e não valem para servidores. O modelo também exagera quando há mais de três ou quatro cópias, porque supõe que a causa comum derruba todas [@nureg5485, p. A-6]. Use-o para comparar opções, e não para prometer minutos a um cliente.
:::

# quebre
## O desenho dizia dois prédios, e os dois servidores estavam no mesmo
Em março de 2021, um incêndio destruiu o prédio SBG2 da empresa de nuvem OVHcloud em Estrasburgo, na França. Dois casos julgados depois em Lille mostram dois jeitos de um diagrama de implantação falhar. O relato é da imprensa especializada, que resume as sentenças. A empresa disse que recorreria das duas [@blocks2023].

**Primeiro caso: ninguém perguntou onde.** Uma empresa de corretagem pagava por um servidor e por uma opção de cópia de segurança. As cópias ficavam no mesmo prédio do servidor, e tudo se perdeu. O contrato, porém, falava em cópia **fisicamente isolada** do servidor, e em nenhum lugar dizia que ela seria local. O tribunal condenou o fornecedor a pagar 101.102 euros [@blocks2023].

**Segundo caso: o desenho existia e estava errado.** Uma empresa de software fez tudo certo no papel. Mantinha a produção em um servidor do prédio SBG1 e a cópia em outro, do SBG2. Os dados do cliente e os diagramas do próprio fornecedor confirmavam. Depois do incêndio, soube que os **dois** estavam no SBG2. O fornecedor alegou que a localização não era obrigação contratual. O tribunal decidiu que era, e a condenação foi de 153.837 euros [@blocks2023].

```svg alt="À esquerda, o desenho: produção no prédio SBG1 e cópia no SBG2, com fogo só no SBG2. À direita, o que existia: SBG1 vazio e os dois servidores no SBG2, em chamas" legenda="O mesmo incêndio, com o mesmo contrato. A diferença é uma informação que ninguém tinha testado."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="100" y="26" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">no desenho</text><text x="300" y="26" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">no mundo</text><path d="M200 12V214" stroke="#334155" stroke-width="2"/><rect x="8" y="48" width="88" height="120" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="52" y="72" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">SBG1</text><rect x="14" y="96" width="76" height="42" rx="9" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="52" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">produção</text><rect x="104" y="48" width="88" height="120" rx="9" fill="#2b1a1e" stroke="#fb8b8b" stroke-width="2.5"/><text x="148" y="72" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">SBG2</text><rect x="110" y="96" width="76" height="42" rx="9" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="148" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">cópia</text><rect x="208" y="48" width="84" height="120" rx="9" fill="#17202c" stroke="#64748b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="250" y="72" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">SBG1</text><text x="250" y="122" font-size="15" text-anchor="middle" fill="#a9b7c6">vazio</text><rect x="300" y="48" width="92" height="120" rx="9" fill="#2b1a1e" stroke="#fb8b8b" stroke-width="2.5"/><text x="346" y="72" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">SBG2</text><rect x="306" y="82" width="80" height="36" rx="9" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="346" y="105" font-size="15" text-anchor="middle" fill="#e6edf3">produção</text><rect x="306" y="124" width="80" height="36" rx="9" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="346" y="147" font-size="15" text-anchor="middle" fill="#e6edf3">cópia</text><path d="M148 172c-14 14 -10 24 0 32c10 -8 14 -18 0 -32z" fill="#fb923c"/><path d="M346 172c-14 14 -10 24 0 32c10 -8 14 -18 0 -32z" fill="#fb923c"/><text x="100" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">o fogo leva a cópia</text><text x="300" y="236" font-size="15" text-anchor="middle" fill="#fb8b8b">o fogo leva tudo</text></svg>
```

O primeiro cliente não tinha o diagrama. O segundo tinha, com dois nós separados, e o teorema da parte anterior dizia que a perda de um prédio deixaria o outro de pé. A conta estava certa, e o desenho não correspondia ao mundo.

Há um detalhe final que serve de aviso. O servidor de cópia do segundo cliente foi recuperado do prédio queimado. Ao ser religado, um programa automático de limpeza apagou os dados que restavam [@blocks2023]. A cópia sobreviveu ao fogo e não sobreviveu à rotina. A ordem dos passos da recuperação também merecia um diagrama dinâmico.

Três lições, que são leitura desta aula:

- O nó de um diagrama de implantação é uma **afirmação sobre um terceiro**. Anote de onde ela veio: contrato, tela, resposta por escrito, teste.
- Cópia de segurança também é uma instância. Desenhe-a, com o lugar dela. Muita figura mostra as cópias que atendem e esquece as que salvam.
- A prova mais forte é desligar. Uma volta ensaiada a partir da cópia, em outro lugar, vale mais que qualquer figura.

## Redundância que existe no desenho e falha na hora
Haryadi Gunawi e colegas leram 1.247 notícias e relatórios públicos sobre 597 paradas de 32 serviços de internet, de 2009 a 2015. A pergunta deles é a desta aula: se há cópias em toda parte, por que tudo ainda para? A resposta é que ter cópias é só o começo. É preciso que funcione a corrente inteira de recuperação: perceber a falha, trocar para a reserva sem erro e a reserva estar mesmo pronta [@gunawi2016, p. 1-2, 5].

Eles descrevem também falhas que atravessam as cópias, porque todas rodam a mesma lógica. Certificados que venceram juntos. O mesmo vazamento de memória em vários servidores. O mesmo defeito no equipamento principal e no reserva [@gunawi2016, p. 6]. É a causa comum da parte anterior, em casos reais. Entre as paradas com causa conhecida, atualização foi a mais frequente, com 54 casos, ou 16% [@gunawi2016, p. 6].

Nada disso aparece em um diagrama de implantação comum. Duas caixas iguais em dois prédios parecem a definição de segurança. Três anotações corrigem a figura:

1. **Quem percebe a queda, e em quanto tempo?** Ponha o verificador no desenho. Ele também mora em algum lugar, e pode cair junto.
2. **Quem faz a troca?** Uma pessoa acordada às três da manhã é uma resposta válida, e tem um tempo.
3. **Quando a reserva foi usada pela última vez?** Escreva a data. "Nunca" é a resposta mais comum e a mais útil.

::: limite O retrato vem de notícias
A amostra de Gunawi e colegas só contém paradas que viraram notícia ou relatório público, e 355 das 597 não tinham causa conhecida [@gunawi2016, p. 6]. As porcentagens descrevem o que as empresas contaram, e não a frequência verdadeira.
:::

## O desenho da jogada esperada na investigação de uma falha
Quando algo dá errado, a primeira figura que alguém abre é o dinâmico do projeto. Ele mostra como a operação **deveria** correr. A investigação passa a procurar onde a realidade saiu do trilho, e deixa de ver o que nunca esteve no desenho: a segunda tentativa automática, o processo noturno que mexe na mesma tabela, a chamada que alguém acrescentou no mês passado.

O remédio técnico é o rastro: cada pedido leva um código, e cada parte registra quando o recebeu e respondeu. O sistema Dapper, do Google, tornou essa ideia conhecida. Ele monta uma árvore de trechos de trabalho, cada um com início e fim, e usa um fato simples para lidar com relógios diferentes: o cliente sempre envia antes de o servidor receber [@dapper2010, p. 3-4]. É a relação de Lamport em uso.

Um rastro responde à pergunta sobre **um** pedido melhor que qualquer desenho. Mas ele traz os seus próprios enganos.

- **Amostra.** No Dapper, guardar um pedido em cada milhares era suficiente para muitos usos [@dapper2010, p. 2]. Para investigar o caso de Helena, ou o pedido dela foi guardado ou não foi. Quem toma o rastro disponível como o caso dela desenha a história de outra pessoa.
- **Buraco.** Uma parte que não registra não aparece. A figura gerada fica limpa, e a parte muda vira suspeita de nada.
- **Um caminho só.** Um rastro mostra a volta que aquele pedido deu. Não diz quais outras são possíveis.

Francisco Gomes, em tese de 2026 na Universidade Federal do Ceará, catalogou 37 antipadrões de observabilidade e mapeou 84 estudos. O ponto de partida dele é que a prática costuma ser mal implantada por falta de padrão [@gomes2026, p. 7-8]. Vale lembrar disso antes de prometer que "o rastro mostra tudo".

## Mesmo com o rastro na mão, ver é difícil
Gerar o desenho a partir de dados parece encerrar o assunto. Quem usa essas telas discorda. Thomas Davidson, Emily Wall e Jonathan Mace entrevistaram seis profissionais de duas grandes empresas de internet, em duas rodadas. A conclusão é que a visualização recebeu pouca atenção, e que quem opera tem dificuldade para tirar proveito das ferramentas [@davidson2023].

Há sinais de que o desenho certo ajuda muito. Beschastnikh e colegas construíram uma ferramenta que mostra a ordem parcial, com linhas de tempo por máquina, e a testaram com 39 estudantes. Quem usou a ferramenta acertou bem mais perguntas sobre o sistema, com efeito muito grande, de 1,56 desvio padrão [@beschastnikh2020, p. 3, 18]. Raja Sambasivan, na tese defendida na Carnegie Mellon, foi por outro lado: em vez de mostrar um rastro, comparar os de antes e os de depois de uma piora. Ele testou três formas de mostrar a diferença com 26 pessoas, e a melhor forma dependia do tipo de problema [@sambasivan2013, p. 4].

A leitura conjunta, que é desta aula: em uma investigação, a figura mais útil raramente é "como funciona". É "o que está **diferente** entre o pedido que deu certo e o que deu errado". Bruna faria melhor ainda se pusesse, ao lado dos quatro passos de Helena, os quatro passos de um cliente que não reclamou.

## Pedir a figura a um modelo de linguagem devolve a história plausível
Alessio Ferrari, Sallam Abualhaija e Chetan Arora pediram a um modelo de linguagem diagramas de sequência a partir de 28 documentos de requisitos. As figuras saíram compreensíveis e dentro do padrão. O problema estava em completude e correção, e piorava quando o requisito era ambíguo ou contraditório [@ferrari2024, p. 1-2]. O modelo tendia a **resumir**, deixando de fora condições e mensagens, e a contradição do texto sumia dentro de um desenho bonito [@ferrari2024, p. 6-7].

Pense no que isso faz com o caso de Helena. O texto do projeto diz "o aplicativo abre a conta e mostra o resultado". O modelo desenha quatro setas e uma resposta. O prazo de dois segundos, que não está no texto, não aparece. A figura gerada confirma a crença que causou o problema.

Uma defesa barata é pedir à máquina a lista do que **falta**, em vez da figura: "para cada seta, o que acontece se ela não chegar? O texto não diz em quais?". As perguntas sem resposta são o produto. A figura vem depois, com alguém do time.

## O lugar também é uma obrigação legal
Para um banco brasileiro, "onde isto roda?" não é só uma pergunta técnica. A Resolução CMN nº 4.893 manda informar ao Banco Central a contratação de serviços relevantes de processamento e nuvem. Se o serviço for prestado no exterior, a comunicação inclui os **países e as regiões de cada país** onde os serviços poderão ser prestados e os dados poderão ser armazenados, processados e gerenciados [@cmn4893, art. 15, § 1º, III]. A escolha desses lugares tem de ser feita antes da contratação, e a instituição precisa prever como continuar se o contrato acabar [@cmn4893, art. 16, III e IV].

Um diagrama de implantação com a região escrita em cada nó responde a isso em uma página. Um que diz só "nuvem" não responde. O texto da norma muda, e a redação deve ser conferida no dia do uso. O que cada contrato exige é assunto para a área jurídica, e não para o desenho.

## A produção e o ambiente de testes são desenhos diferentes, e a diferença é a notícia
Cada diagrama de implantação mostra um ambiente. A tentação é desenhar só a produção e supor que o resto é "igual, menor". Ponha os dois lado a lado e leia só o que muda.

| O que olhar | Produção | Testes | O que o teste deixa de provar |
|---|---|---|---|
| Cópias da API | 2 | 1 | Que duas cópias não brigam pelo mesmo registro |
| Sistema Central | O verdadeiro | Um imitador que responde em 20 ms | Que o aplicativo aguenta 2.500 ms |
| Rede | Dois prédios | Uma máquina | Que mensagens atrasam e se ultrapassam |
| Dados | Milhões de pedidos | Cem | Que a busca continua rápida |

A segunda linha explica como o defeito de Helena passou por todos os testes. O imitador respondia depressa. Ninguém escondeu nada: a diferença nunca foi escrita. Uma figura por ambiente, com as diferenças marcadas, transforma "funcionava nos testes" em uma lista de coisas que ninguém testou. A tabela é inventada, e o padrão é conhecido de quem publica software. As maneiras de publicar aos poucos, que reduzem o risco dessas diferenças, estão em [aula:canario].

## As duas figuras envelhecem em ritmos diferentes
O diagrama dinâmico envelhece quando um passo muda de ordem, de dono ou de tempo, e nada no código avisa. O de implantação envelhece quando alguém acrescenta uma cópia ou muda de região, e hoje isso costuma estar escrito em um arquivo de configuração. O autor do C4 sugere ler esses arquivos para gerar o desenho [@c4diagramfaq].

A consequência é prática. Gere o de implantação e gaste o seu tempo conferindo a origem. Escreva o dinâmico à mão e prenda-o a algo que grite: um teste que execute a operação e falhe se a ordem combinada mudar. A conta de quanto custa um desenho velho, com a exatidão mínima para ele valer, está em [aula:c4comp] e serve igual aqui. Só o preço do erro é maior, porque estas são as figuras que se abrem durante uma falha.

## Quem fica de fora destas duas figuras
O diagrama dinâmico costuma começar no aplicativo. Helena não aparece, nem Paulo, nem o tempo que ela esperou no telefone. A figura chama de fim o instante em que o banco terminou. Para ela, o fim foi três dias depois, quando a segunda conta foi encerrada. Uma linha a mais no topo, com a pessoa e o que ela vê em cada momento, custa pouco e muda a prioridade do conserto.

O de implantação tem outra ausência. "Máquina B" esconde quem é acordado quando ela cai. Às vezes é uma pessoa só, terceirizada, sem adicional. Se a recuperação depende de gente, a gente faz parte da implantação, e a figura que a omite faz o sistema parecer mais automático e mais barato do que é.

As duas figuras também servem para achar culpados, e isso as estraga. Um dinâmico com o passo 3 em vermelho e o nome de outro time vira acusação. Na próxima vez, aquele time não entrega os tempos. Mostre a figura primeiro a quem aparece nela, e pergunte o que está errado. Quase sempre há algo.

## O passo 3 estava em vermelho, e o relógio era de outra equipe
O último parágrafo merece uma cena inteira, porque uma figura com tempos parece incapaz de mentir. Tudo aqui é fictício e composto.

Decida antes de ler o resto. Uma carga de remédios refrigerados chegou a um aeroporto e saiu tarde. Três caixas se perderam. Às 18h, a gerência escreveu: "quem atrasou?". Otília, do terminal de cargas, montou o diagrama com o que tinha:

| Passo | Quem | Início | Fim | Minutos |
|---|---|---|---|---|
| 1. Entrega o manifesto | Companhia aérea | 14:00 | 14:00 | 0 |
| 2. Prepara e envia à Conferência | Terminal | 14:00 | 14:06 | 6 |
| **3. Confere** | **Conferência** | **14:06** | **14:47** | **41** |
| 4. Libera a carga | Terminal | 14:47 | 14:50 | 3 |

O passo 3 foi para a tela em vermelho. De quem é o atraso? Escreva um nome.

Agora abra o passo 3 com o registro da outra equipe, que Jairo, da Conferência, tinha anotado em papel:

| Dentro do passo 3 | Minutos |
|---|---|
| Na fila da Conferência | 2 |
| Primeira olhada: falta um documento, pedido ao Terminal | 1 |
| **Esperando a resposta do Terminal** | **34** |
| Conferência final | 4 |

A soma continua 41. Só que 34 deles são do Terminal. A Conferência trabalhou 5 minutos e esperou 2 de fila própria. A figura de Otília estava certa em cada número e errada no dono.

### Ela mentiu?
Não. O sistema do Terminal grava quando o pedido sai e quando volta. Tudo o que acontece no meio aparece com o nome de quem recebeu. **Quem desenha com um relógio só atribui ao vizinho a própria espera.** Otília tinha duas horas, uma gerência impaciente e nenhum acesso ao registro de Jairo.

Jairo, por sua vez, ficou calado na reunião. Já tinha ouvido, em outra ocasião, que a Conferência "sempre tem desculpa". Preferiu mostrar o papel a uma colega, no estacionamento, e foi ela quem contou a Otília.

E os 34 minutos? O pedido caiu em uma caixa de mensagens geral. Em maio, o Terminal passou de seis pessoas para quatro, e a caixa passou a ser lida de meia em meia hora. Trocar "Conferência" por "Terminal" no vermelho seria o mesmo erro com outro alvo.

### O que fazer com uma figura que já circulou
Otília descobre isso na quinta de manhã. A gerência já respondeu a todos com um "obrigado, vamos falar com a Conferência". Ela pode corrigir o arquivo em silêncio, e o vermelho segue na memória das pessoas. Pode esperar que Jairo reclame, e ele não vai. Pode escrever no mesmo grupo, antes do almoço:

*"A figura de ontem estava incompleta, e o erro foi meu. Dos 41 minutos do passo 3, 34 foram espera por uma resposta nossa, do Terminal. A Conferência trabalhou 5. O pedido ficou em uma caixa que lemos a cada meia hora desde maio. Peço que a conversa com a Conferência não aconteça com base naquela versão. Mando a nova até as 15h, conferida com o Jairo."*

Ela manda, e sabe o que está comprando. O chefe dela pergunta por que não falou com ele primeiro, e tem um ponto: ele soube pelo grupo que a área errou. Otília poderia ter ligado cinco minutos antes, e não ligou. Reparar o dano a Jairo custou um dano menor a outra relação, que ela também terá de cuidar.

A figura nova tem uma cor para trabalho, outra para espera, e em cada espera a frase "esperando **por** quem". Ninguém aparece em vermelho.

### Por que o nome vem antes da causa
Maurizio Catino comparou, em uma revisão, dois modos de investigar um acidente. Um procura a pessoa culpada; o outro, as condições da organização que favoreceram o ocorrido. O segundo tem a preferência de quem pesquisa e, na vida real, costuma perder para o primeiro [@catino2008]. Raoni Rocha Simões, Francisco Lima e Francisco Duarte refizeram a sequência de um acidente em uma indústria de processo a partir do trabalho como ele acontecia, com documentos, entrevistas e observação. A reconstrução apontou condições de organização e de projeto que a investigação oficial não tinha destacado [@rocha2026]. Lemos os dois resumos. Um é revisão, e o outro, um caso só. Eles não dizem que ninguém nunca responde por nada: negligência e fraude têm caminho próprio. Dizem que parar no nome sai barato e ensina pouco.

::: exercicio Troque o título e a coluna
Um painel mostra: "Aprovação de crédito: média de 3 dias (Risco)". Você descobre que, em média, 2 dias são espera por um documento que a loja esqueceu de pedir ao cliente. Escreva o novo título, as linhas do passo aberto e a mensagem à equipe da loja, que ainda não sabe, em até quatro frases.
:::
::: solucao
Título: "Do pedido à resposta de crédito: 3 dias, sendo 2 à espera de documento". Linhas: "Risco analisa: 1 dia"; "esperando o documento que faltou no pedido: 2 dias". Mensagem: "Abrimos os 3 dias da aprovação de crédito e vimos que 2 são espera por documento. Antes de publicar, queria entender com vocês: a tela avisa quais documentos pedir? Se não avisa, o conserto é na tela. Podem me mostrar um atendimento amanhã?"

**Correção, de 0 a 5.** O título mostra trabalho e espera separados (1). As linhas somam 3 (1). A espera diz por quem ou pelo quê, sem apontar culpa (1). A loja é ouvida antes da publicação (1). A mensagem procura a causa no processo, com uma pergunta que pode dar outra resposta (1).
:::

**Um degrau acima.** Quem é principal exige os registros das duas pontas antes de pôr um tempo ao lado de um nome. A gerente fez algo que não percebeu: às 18h, perguntou "quem?", e recebeu um quem. Se tivesse perguntado "onde a carga ficou parada?", a mesma Otília, com a mesma pressa, teria ido atrás dos 41 minutos. E o corte de maio, que ela assinou, teria aparecido no primeiro dia.

# agora
## Escolha as operações em vinte minutos
Um sistema tem centenas de operações, e esta aula defende desenhar de três a cinco. Este filtro ajuda a escolher.

1. **Liste dez** que doem quando falham: dinheiro, saúde, prazo legal, telefone tocando.
2. **Marque um ponto** para cada item verdadeiro: passa por três ou mais contêineres; tem uma espera por outro time ou empresa; já gerou uma investigação de mais de uma hora; grava em mais de um lugar.
3. **Desenhe as que têm três ou quatro pontos.** As de dois ganham uma frase. As de um ou zero, nada.
4. **Marque a data de rever.** Uma operação que não dói há um ano perde o desenho.

Os pesos são desta aula. Discuta-os com quem atende o telefone, e não só com quem programa.

## A figura dinâmica de Helena, em texto e completa
Uma boa figura cabe em uma lista. Se a lista está clara, desenhar é o de menos.

| Nº | Quem | Faz o quê, para quem | Total | Fica gravado | Se não chegar |
|---|---|---|---|---|---|
| 0 | Helena | toca em "abrir conta" no Aplicativo | 0 | nada | ela toca de novo |
| 1 | Aplicativo | envia o pedido à API e espera | 100 | nada | tela de erro; nada foi feito |
| 2 | API | anota "pendente" em Pedidos | 150 | pendente | nada foi feito |
| 3 | API | manda criar a conta no Sistema Central e espera | 2.650 | conta | **não se sabe** |
| 3½ | Aplicativo | desiste e mostra "erro" | **2.000** | nada | é este o engano |
| 4 | API | marca "aberta" em Pedidos | 2.700 | aberta | conta existe, e Pedidos diz pendente |

Título: "Exemplo: abrir conta quando o Sistema Central demora 2,5 s. Tempos inventados, em milissegundos". A última coluna é o que transforma a figura em ferramenta de plantão. Ela mostra dois passos em que a falta de resposta deixa dúvida, e é neles que entra a consulta à situação.

## Dez minutos com as duas figuras durante uma falha
Quem está de plantão não tem tempo de admirar diagramas. Este roteiro usa as duas figuras na ordem em que as dúvidas aparecem. Ele é sugestão da aula, e precisa ser ensaiado em um dia calmo.

1. **O que a pessoa viu?** Escreva a frase da tela e a hora, no topo da figura dinâmica.
2. **Qual foi o último ponto gravado?** Percorra a coluna "fica gravado" de baixo para cima e confira cada registro. O primeiro que existir diz até onde a operação chegou.
3. **A dúvida está em qual seta?** É a seguinte ao último ponto gravado. Se ela é uma espera por outro sistema, não repita nada ainda.
4. **O que mais mora no lugar que falhou?** Abra a implantação e tampe o nó suspeito. Outras operações podem estar quebradas sem que ninguém tenha ligado.
5. **O que mudou há pouco nesse lugar?** Versão, configuração, certificado. Procure nas anotações do nó.
6. **Risque na figura o que não bateu.** Cada diferença entre desenho e realidade vira um conserto depois, e é o melhor momento para achá-las.

O passo 6 paga os outros. Uma equipe que corrige a figura depois de cada falha tem, em um ano, dois desenhos em que confia. Como conduzir a conversa que vem depois está em [aula:aposincidente].

## A implantação, com as perguntas que a figura precisa responder
| Lugar | O que roda | Versão e horário de atualização | De onde sei que está ali | Se este lugar cair |
|---|---|---|---|---|
| Prédio 1, sala 1, máquina A | API, Pedidos | 4.12, junto com B | Painel, 29/12 | Continua |
| Prédio 1, sala 1, máquina B | API, Pedidos | 4.12, junto com A | Painel, 29/12 | Continua |
| Prédio 1 inteiro | tudo acima | | Contrato, cláusula 7 | **Para** |
| Prédio 2, outro time | Sistema Central | não sabemos | Conversa com o time | **Para** |
| Prédio 1, sala 3 | cópia de segurança de Pedidos | noturna | **Não conferido** | Perde-se a cópia junto com o original |

A tabela inventada mostra três problemas que o desenho limpo esconderia. As duas máquinas são atualizadas juntas, e uma versão ruim derruba as duas. A cópia de segurança está no mesmo prédio. E ninguém sabe a versão nem o horário do Sistema Central. Cada "não sabemos" é uma tarefa.

A coluna "de onde sei" tem hierarquia. Do mais fraco ao mais forte: alguém disse; está no contrato; está no painel; foi lido da configuração que cria o ambiente; foi testado desligando. O autor do C4 sugere extrair o diagrama de implantação dessa configuração [@c4diagramfaq]. É uma ótima fonte para **o que pedimos**. O caso de Estrasburgo lembra que pedir e receber são coisas diferentes.

## Exercícios
::: exercicio Aquecimento: qual figura?
Para cada pedido, diga se a resposta é um diagrama dinâmico, de estados, de implantação ou nenhum. (a) "O que o cliente pode fazer com um pedido que está em análise?" (b) "Se perdermos a sala 2, ainda vendemos?" (c) "Por que o relatório de ontem demorou?" (d) "Em que ordem avisamos o estoque e a cobrança?"
:::

::: solucao
(a) Estados: a pergunta é sobre o que é permitido em cada situação. (b) Implantação, lida junto com a lista de contêineres de que a venda precisa. (c) Nenhum: é sobre um acontecimento, e a resposta está no registro daquela execução. Um dinâmico pode ajudar a organizar o que se achou. (d) Dinâmico, e a primeira coisa a descobrir é se existe ordem. Se os dois avisos são independentes, escreva 2a e 2b.
:::

::: exercicio Conta: onde investir 500 ms de melhoria?
Uma operação tem os passos P (200 ms), depois Q (600 ms) e R (900 ms) em paralelo, depois S (300 ms), que espera os dois. (a) Quanto dura? (b) Um time oferece tirar 500 ms de Q ou 500 ms de R. O que cada opção rende? (c) E tirar 500 ms de R e, depois, 500 ms de Q?
:::

::: solucao
(a) $200 + \max(600, 900) + 300 = 1400$ ms. (b) Em Q: $200 + \max(100, 900) + 300 = 1400$, nada. Em R: $200 + \max(600, 400) + 300 = 1100$, ganho de 300, e não de 500, porque o caminho mais longo passou a ser o de Q. (c) Depois da melhora de R, tirar 500 de Q dá $200 + \max(100, 400) + 300 = 900$, mais 200. A mesma melhoria em Q valia zero antes e vale 200 depois. O valor de acelerar um passo depende do estado dos outros, e por isso o caminho crítico precisa ser refeito a cada mudança.
:::

::: exercicio Prova: quantas ordens a figura em fila esconde?
Uma operação tem um passo inicial, $k$ passos concorrentes entre si e um passo final que espera todos. Quantas ordens totais são compatíveis? O que isso diz sobre testar "a ordem do diagrama"?
:::

::: solucao
O inicial vem primeiro e o final por último em qualquer ordem compatível. Os $k$ do meio podem aparecer em qualquer permutação, e cada permutação respeita as dependências. São $k!$ ordens. Com $k = 5$, são 120. Um teste que sempre executa na ordem desenhada cobre uma delas. Um defeito que só aparece quando o quinto termina antes do primeiro passa pelo teste e chega ao cliente. A figura com letras, 2a a 2e, avisa que existem outras ordens. A figura com 2, 3, 4, 5, 6 não avisa.
:::

::: exercicio Alcance: a compra que não resolve
Um serviço precisa de A, B e C. A tem cópias nos prédios 1 e 2. B tem cópias nos prédios 1 e 2. C tem duas cópias no prédio 1. A diretoria aprova **uma** cópia nova. (a) Onde pô-la para aguentar a queda de qualquer prédio? (b) Uma pessoa propõe uma terceira cópia de A no prédio 3, "para garantir". O que isso muda? (c) O que mais você perguntaria antes de prometer o resultado?
:::

::: solucao
(a) C no prédio 2. Pelo teorema, cada um dos três precisa estar em dois prédios, e só C não está. (b) Para a queda de um prédio, nada: a operação continua parando com o prédio 1, por causa de C. (c) Se uma cópia sozinha aguenta a carga; se a troca é automática e já foi testada; se os dados de C no prédio 2 estão em dia no momento da queda; se as cópias são atualizadas juntas; e se há algo de que A, B e C precisam e que não está na lista, como o serviço de senhas ou o de nomes.
:::

::: exercicio Causa comum: quanto vale separar?
Uma cópia fica fora 0,5% do tempo. Duas cópias dividem 4% das causas de falha. (a) Qual a indisponibilidade estimada do par? (b) Compare duas propostas: uma terceira cópia igual, ou separar as duas de modo que a causa comum caia para 1%.
:::

::: solucao
(a) $U = 0{,}005$. O par: $0{,}04 \times 0{,}005 + (0{,}96 \times 0{,}005)^2 = 0{,}0002 + 0{,}000023 = 0{,}000223$, cerca de 1,95 hora por ano. (b) Terceira cópia: $0{,}0002 + (0{,}0048)^3 \approx 0{,}0002001$, cerca de 1,75 hora. Separar: $0{,}00005 + (0{,}00495)^2 = 0{,}0000745$, cerca de 0,65 hora. Separar rende bem mais. A resposta vale para o modelo. Na vida, os 4% e o 1% são palpites, e a decisão deve ser testada com outros valores. Ela só vira se a separação quase não reduzir a causa comum.
:::

## Um caso de qualificação: a clínica e as duas verdades
Tudo inventado. Uma rede de clínicas marca exames por aplicativo. Na segunda-feira, 212 pessoas receberam a confirmação de um exame que não estava na agenda. Você recebe quatro peças.

1. O **diagrama dinâmico** do projeto, com 6 passos em fila: receber, reservar a vaga, cobrar, gravar na agenda, enviar confirmação, responder ao aplicativo. O título é "Marcar exame".
2. Um **rastro** de um desses pedidos. Mostra a confirmação enviada às 9h00min04,120s, pelo relógio do serviço de mensagens, e a gravação na agenda **falhando** às 9h00min04,310s, pelo relógio da agenda.
3. O **diagrama de implantação**: agenda com duas cópias, "em zonas diferentes". A anotação de origem diz "conforme proposta comercial, 2023".
4. Uma mensagem do time de mensagens: "o nosso serviço está certo, só enviamos quando nos pedem".

A gerente pergunta: o que aconteceu, e o que mudar primeiro?

::: solucao Uma resposta defensável, com o que ela arrisca
**O que se pode afirmar.** A confirmação saiu em um pedido cuja gravação falhou. Logo, a confirmação não depende da gravação ter dado certo. O diagrama em fila dizia que dependia. Ou o código mudou, ou os dois passos sempre foram concorrentes e o número inventou a ordem.

**O que não se pode afirmar.** Que a mensagem saiu 190 ms **antes** da falha. Os instantes vêm de relógios diferentes. A diferença é pequena, e pode ser erro de relógio. Felizmente a conclusão não precisa dela: tanto faz qual veio primeiro, o defeito é não haver dependência.

**O que o rastro não prova.** Que os 212 casos tiveram a mesma causa. É um pedido. Convém ler mais alguns, escolhidos por sorteio, e um que deu certo.

**A implantação é uma pista separada.** Por que a gravação falhou se há duas cópias em zonas diferentes? A origem da informação é uma proposta comercial de três anos atrás. É preciso conferir onde as cópias estão, e se a troca para a reserva ocorreu.

**O que mudar primeiro.** Fazer a confirmação depender da gravação, e escrever isso como regra: "Nunca: confirmar um exame que não está na agenda". Virar teste. Depois, avisar as 212 pessoas, o que não deve esperar a análise terminar. Só então investigar a agenda.

**A mensagem do outro time** está certa e não resolve. O serviço fez o que pediram. A pergunta é quem pediu, e quando.

**O que essa resposta arrisca.** Criar a dependência aumenta o tempo de resposta. Se a agenda demora, a pessoa espera. A saída é a mesma de Helena: dizer "recebemos, vamos confirmar", que é verdade.

**Outra resposta defensável** é desligar as confirmações automáticas até entender. É mais segura e tem custo alto para as clínicas. Defende-se melhor se os 212 casos continuarem crescendo.

**Critérios de correção.** Percebe que os relógios não são comparáveis (2 pontos). Conclui que falta dependência, e não que falta velocidade (3). Separa o que um rastro prova do que não prova (2). Questiona a origem do "zonas diferentes" (1). Cuida das 212 pessoas antes da análise completa (2).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Numerar passos concorrentes em fila faz as pessoas concluírem que existe uma ordem garantida?

**Por que importa.** Os experimentos comparam estilos de diagrama. Não encontramos nesta busca um que compare **numeração em fila** com **numeração que mostra concorrência**, no mesmo estilo.

**Método.** Duas versões da mesma figura, sorteadas: uma com 1 a 6 e outra com 1, 2, 3a, 3b, 4, 5. Quatro perguntas de previsão, como "o passo 4 pode acontecer sem o 3 ter terminado?". Inclua profissionais e estudantes, e separe os resultados.

**Dado.** Cem respostas por versão permitem estimar a diferença de proporções com margem de cerca de 14 pontos percentuais. Diga a margem no título do gráfico.

**Ameaças à validade.** As letras podem parecer estranhas a quem nunca as viu, e o erro viria do estranhamento, e não da ordem. Ponha uma legenda nas duas versões. O contexto da operação também importa: use dois.

**O que faria mudar de conselho.** Se as pessoas errarem igual nas duas versões, a letra não comunica, e a saída é escrever em palavras: "estes dois passos podem acontecer em qualquer ordem".

# lembrar
## O que está firme, o que é razoável e o que é costume
| Afirmação | De onde vem | Quanto confiar |
|---|---|---|
| Entre máquinas, nem todo par de acontecimentos tem ordem | Prova de Lamport, 1978 | Firme |
| A operação dura o caminho mais longo | Prova, com hipóteses escritas | Firme dentro das hipóteses |
| Duas cópias em um lugar caem juntas | Lógica; medidas do Google | Firme |
| Cópias têm um piso dado pela causa comum | Modelo beta | A forma é boa; o valor de beta precisa de dado seu |
| Sequência é melhor que comunicação, ou o contrário | Experimentos que discordam | Fraco; escolha pelo que quer destacar |
| Use poucos diagramas dinâmicos | Conselho do autor do C4 | Conselho de especialista; Kruchten pesava mais os cenários |
| De três a cinco operações | Sugestão desta aula | Ponto de partida |

## O que ainda se discute
**Desenhar antes ou medir depois?** Uma linha diz que diagramas dinâmicos feitos à mão perderam o sentido, porque o rastro mostra a verdade. Outra responde que o rastro mostra o que aconteceu, e não o que foi **combinado**. Sem o combinado, não há como dizer que o que aconteceu está errado. As duas figuras são necessárias, e o valor está em compará-las. É o mesmo raciocínio dos três cantos, em [aula:c4comp].

**O que conta como lugar?** Em um serviço de nuvem sem servidor visível, a equipe não escolhe a máquina e às vezes nem o prédio. A AWS descreve as suas zonas como centros de dados separados, com energia e rede independentes e distância significativa entre elas [@awsaz]. É uma promessa de fornecedor, coerente com a prática, e continua sendo uma promessa. Quanto mais o lugar é escolhido por outra empresa, mais o diagrama vira um registro de promessas.

**Vale pagar pela separação?** Pôr cópias longe custa dinheiro e tempo de resposta. Para uma agenda de salão, uma tarde parada pode ser aceitável. Quem deve decidir é quem responde pelo prejuízo, com a figura na mão, e não quem desenha.

## Três perguntas em aberto
- **Como desenhar a concorrência para quem não programa?** Os experimentos que lemos usaram estudantes de computação. Falta testar com atendimento, jurídico e operação. Método: tarefas de previsão com duas notações. Ameaça: quem aceita participar já gosta do assunto.
- **Quanto da causa comum é organização?** Mesma versão, mesmo horário, mesma equipe. O estudo de Gunawi e colegas aponta a atualização como a causa conhecida mais frequente [@gunawi2016, p. 6]. Falta uma estimativa pública do beta de sistemas de software, separada por prédio, versão e equipe. Dado: relatórios de incidentes. Ameaça: só as paradas grandes são contadas.
- **Que visualização de rastro serve para qual investigação?** Davidson e colegas terminam com uma lista de problemas abertos [@davidson2023]. Comparar "um rastro" com "a diferença entre dois" em investigações reais seria um passo.

## O que faria esta aula mudar de conselho
Se um experimento com profissionais em situação de falha mostrar vantagem clara de um estilo, a indiferença entre sequência e comunicação cai. Se os fornecedores passarem a provar onde cada cópia está, com evidência que o cliente confere, a coluna "de onde sei" perde peso. Se a sua operação cabe em um contêiner e um lugar, nenhuma das duas figuras se paga.

## Cinco frases para levar
1. Ponha dois relógios na mesma figura: o do sistema e o de quem espera.
2. Se dois passos podem trocar de ordem, não os numere como se não pudessem.
3. Desenhe a resposta que não chegou.
4. O que protege são lugares diferentes, com versões e horários diferentes.
5. Todo nó tem uma origem: disseram, contrataram, vi ou testei.
