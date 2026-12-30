# ideia
## Três ajudantes têm o mesmo corpo e olham para lados diferentes
Os nomes desta aula foram fixados em 2016, em um artigo de Brendan Burns e David Oppenheimer, do Google. Eles observaram contêineres que viviam aos pares, na mesma máquina, e separaram três papéis [@burns2016, p. 2-4]. O **sidecar** estende o programa: recolhe os registros que ele grava, atualiza os arquivos que ele serve. O **ambassador** fica no caminho da comunicação do programa e lhe mostra um mundo externo simplificado. O **adapter** faz o contrário: mostra ao mundo externo uma versão padronizada do programa, por exemplo com as medidas no formato que o monitoramento espera.

::: definicao Ajudante de saída, nesta aula
Um processo separado que (1) roda na mesma máquina, ou na mesma unidade de implantação, que o programa atendido; (2) nasce e morre com ele; e (3) recebe as chamadas que o programa faria para fora e as faz em seu lugar. As duas primeiras condições definem um sidecar. A terceira o transforma em ambassador.
:::

O exemplo do artigo é um programa que conversa com um servidor de cache e acredita que há um só, no endereço local. Quem atende é um ajudante que reparte os pedidos entre muitos servidores. Os autores listam três ganhos: o programa é escrito como se houvesse um servidor; pode ser testado sozinho, com um cache de verdade no lugar do ajudante; e o mesmo ajudante serve a programas em outras linguagens [@burns2016, p. 3].

```svg alt="Três linhas. O sidecar recebe dados do programa e não fala com fora; o ambassador recebe do programa e chama um serviço externo; o adapter é consultado pelo painel externo e lê o programa" legenda="Olhe a direção das setas. No sidecar elas param ao lado. No ambassador saem. No adapter vêm de fora para dentro."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><path d="M262 30V312" stroke="#475569" stroke-width="2" stroke-dasharray="6 5"/><text x="134" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">mesma máquina</text><text x="332" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">mundo externo</text><rect x="12" y="44" width="92" height="48" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="58" y="73" font-size="15" text-anchor="middle" fill="#e6edf3">programa</text><rect x="146" y="44" width="104" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="198" y="73" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">sidecar</text><text x="130" y="114" font-size="15" text-anchor="middle" fill="#e6edf3">guarda os registros</text><rect x="12" y="134" width="92" height="48" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="58" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">programa</text><rect x="146" y="134" width="104" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="198" y="163" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">ambassador</text><text x="130" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">faz as chamadas</text><rect x="12" y="224" width="92" height="48" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="58" y="253" font-size="15" text-anchor="middle" fill="#e6edf3">programa</text><rect x="146" y="224" width="104" height="48" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="198" y="253" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">adapter</text><text x="130" y="294" font-size="15" text-anchor="middle" fill="#e6edf3">padroniza a vista</text><path d="M106 68L133.0 68.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M142 68L133.0 62.5L133.0 73.5z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M106 68L142 68"/></circle><path d="M106 158L133.0 158.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M142 158L133.0 152.5L133.0 163.5z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M106 158L142 158"/></circle><path d="M252 158L291.0 158.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M300 158L291.0 152.5L291.0 163.5z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M252 158L300 158"/></circle><rect x="302" y="136" width="86" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="345" y="164" font-size="15" text-anchor="middle" fill="#e6edf3">serviço</text><path d="M302 248L263.0 248.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M254 248L263.0 253.5L263.0 242.5z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M302 248L254 248"/></circle><path d="M144 248L117.0 248.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M108 248L117.0 253.5L117.0 242.5z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M144 248L108 248"/></circle><rect x="304" y="226" width="84" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="346" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">painel</text></svg>
```

O laboratório da primeira passada usa o ganho que o artigo não destacou: o ajudante serve a um programa que ninguém consegue mudar. A documentação da Microsoft coloca esse caso no centro. Ela recomenda o padrão para aplicações antigas ou difíceis de modificar, e também para quando várias linguagens precisam das mesmas funções de rede [@azureamb2026].

## A prática é mais velha que o nome
Dez anos antes, o Google já tinha um ambassador sem chamá-lo assim. Mike Burrows conta que o Chubby, o serviço de travas da empresa, dependia de uma biblioteca de cliente em C++ com 7 mil linhas e um protocolo delicado. Quando começaram a aparecer sistemas em Java, ninguém quis reescrever a biblioteca, e ligar as duas linguagens era lento e incômodo. A saída foi rodar cópias de um servidor que falava um protocolo simples com o programa Java e o protocolo difícil com o Chubby. Burrows não comemora: escreve que, mesmo olhando para trás, não era óbvio como evitar o custo de escrever, rodar e manter esse servidor a mais [@burrows2006, p. 12 do PDF].

O Facebook ofereceu as duas formas ao mesmo tempo. A lógica de cliente do seu cache existia como biblioteca, embutida no programa, e como um processo separado, o mcrouter, que se apresentava como se fosse o próprio servidor de cache [@nishtala2013, p. 387]. Em produção, a escolha dependia da operação. As leituras iam direto do servidor web ao cache, sem passar pelo mcrouter, e a medição mostrou cerca de 20% menos tempo para atendê-las. Já as conexões que precisavam ser mantidas abertas passavam por ele, porque juntá-las em um ponto poupava memória e rede [@nishtala2013, p. 387].

Os dois casos contam a mesma coisa. A pergunta útil não é "sidecar ou biblioteca?" para a empresa inteira. É "onde esta função deve morar, para este tipo de chamada?".

## Em 1992, a restrição já era "não temos o código"
A história mais parecida com a do laboratório veio da Universidade de Tecnologia de Eindhoven, nos Países Baixos. Um invasor entrava repetidas vezes nos computadores e apagava tudo. Wietse Venema percebeu que ele espiava as máquinas por serviços de rede que quase nunca guardavam registro de uso. Para anotar de onde vinham as conexões, seria preciso mudar esses programas. Só que eles eram do fabricante, e a universidade não tinha licença nem acesso ao código-fonte [@venema1992, p. 85-86].

A solução foi uma troca de lugar. O programa original foi movido para outra pasta, e no endereço antigo ficou um programa minúsculo, que anotava o nome da máquina de origem e em seguida iniciava o verdadeiro [@venema1992, p. 86]. Ninguém percebeu diferença, e o registro mostrou de onde vinha o invasor. O TCP Wrapper olhava para o que **entra**, e por isso é primo do ambassador, e não irmão. A ideia central é a mesma: quando o código não pode mudar, mude **quem atende no endereço**.

Há nele uma decisão que os ajudantes modernos abandonaram. Depois de anotar e de chamar o programa verdadeiro, o TCP Wrapper saía de cena. Ele não trocava nenhum dado com as duas pontas, e o autor cita isso como razão para o risco de defeito ser muito pequeno [@venema1992, p. 91]. O ambassador da aula fica no meio o tempo todo, porque precisa ver a resposta para decidir se repete. A capacidade nova veio com um risco novo.

## Um processo é uma fronteira, e cada fronteira separa cinco coisas
Por que pagar por outro processo se a função cabe em uma biblioteca? Burns e Oppenheimer respondem com cinco benefícios, e cada um corresponde a algo que a fronteira separa [@burns2016, p. 2-3]:

| A fronteira separa | O que se ganha | O que se paga |
|---|---|---|
| Recursos | Limite próprio de CPU e memória | Uma reserva por cópia, usada ou não |
| Autoria | Outra equipe escreve e testa | Duas equipes para uma falha |
| Linguagem | O mesmo ajudante serve a muitos programas | As mensagens são montadas e desmontadas de novo |
| Falha | O programa pode seguir quando o ajudante cai | Só vale se o programa souber viver sem ele |
| Implantação | Atualizar e voltar atrás sem tocar no programa | Mais combinações de versões para testar |

A terceira coluna é, em parte, da aula. O último preço, porém, está no próprio artigo: como os contêineres de um grupo em geral não são atualizados no mesmo instante, os testes precisam cobrir todas as combinações de versões que podem aparecer em produção [@burns2016, p. 3].

A linha da falha merece atenção. O exemplo dos autores é um coletor de registros: se ele cai, o servidor web continua atendendo. Com um ambassador isso não acontece. Se ele está no caminho de toda chamada para fora e cai, o programa fica sem saída. O **sidecar que observa** isola falhas. O **sidecar que está no caminho** acrescenta uma.

::: exemplo A mesma fronteira, dois efeitos
No Laboratório Vitória, um sidecar que copia registros pode parar por uma hora e nenhuma etiqueta deixa de sair. O ambassador, se parar por um minuto, para a impressão naquela cópia por um minuto. Os dois são "um processo ao lado". A diferença está em quem espera por eles.
:::

## Uma biblioteca mora no calendário do programa
A biblioteca faz o mesmo trabalho dentro do processo. Ela conhece o que o programa conhece: o motivo da chamada, o prazo que resta, se a operação pode ser repetida. Não há segunda montagem da mensagem nem segundo processo para vigiar. Em troca, ela só muda quando o programa muda. Corrigir a biblioteca é compilar, testar e publicar cada programa que a usa.

Essa é a diferença que decide quase tudo, e ela não aparece no desenho. A equipe do Envoy, o ajudante de rede mais usado nas malhas, a apresenta como uma das duas vantagens da sua arquitetura: em uma organização grande, atualizar bibliotecas pode ser muito doloroso, enquanto o processo ao lado é trocado sem que os programas percebam [@envoywhat2026]. É a versão de quem fez o produto. As seções seguintes procuram dados independentes.

## As fontes discordam sobre dois pontos
**Um por cópia, ou um por máquina?** Para Burns e Oppenheimer, o ajudante e o programa são agendados juntos, como uma unidade [@burns2016, p. 2]. A Microsoft aceita um ambassador compartilhado: se vários processos da mesma máquina o usam, ele pode ser um serviço do sistema, e a documentação manda decidir entre uma instância comum e uma por cliente [@azureamb2026]. Compartilhar economiza memória e aumenta o alcance de uma falha. Nossa definição exige que ele viva junto com o programa, e por isso trata o serviço por máquina como vizinho.

**Visível ou invisível?** O ambassador do artigo é um endereço que o programa chama de propósito. Nas malhas, a regra de rede da máquina desvia o tráfego, e o programa nem sabe que há alguém no meio [@zhu2022, p. 3]. O modo visível pode ser ligado e desligado pela configuração do programa. O invisível serve a quem não tem nem essa configuração, e é mais difícil de enxergar quando algo dá errado.

## Vizinhos que se confundem
| Ideia | Pergunta a que responde | Aula |
|---|---|---|
| Ambassador | Quem faz por este programa as chamadas que saem? | esta |
| Malha de serviços | Quem comanda centenas de ajudantes ao mesmo tempo? | [aula:mesh] |
| Porta de entrada | Quem recebe o que chega de fora para muitos serviços? | [aula:gateway] |
| Camada anticorrupção | Quem traduz o significado entre dois modelos? | [aula:acl] |
| Disjuntor | Quando parar de chamar quem está falhando? | [aula:breaker] |

A fronteira com a camada anticorrupção é a que mais escorrega. O ambassador cuida do **caminho**: prazo, repetição, cifra, registro. Quando ele começa a trocar códigos de situação ou nomes de campo, passou a cuidar do **conteúdo**, e precisa de alguém que entenda do negócio. Os dois podem morar no mesmo processo. Não deveriam morar na mesma lista de responsáveis.

# imagine
## A neta acerta na divisão do trabalho e esconde três custos
**Onde acerta.** A avó escreve, a neta entrega. Cada uma muda no próprio ritmo. Se o correio trocar de endereço, a carta continua igual.

**Onde engana.** A neta sabe o que está fazendo. Se o correio perde o recibo, ela pergunta se a carta foi registrada antes de mandar outra. O ajudante da aula não tem esse bom senso. Ele vê silêncio e repete, a menos que alguém tenha escrito a regra.

**O que esconde.** Primeiro, a neta também adoece, e nesse dia nenhuma carta sai. Segundo, a avó deixa de saber que o correio piorou: as cartas chegam, e ninguém lhe conta que foram três viagens. Terceiro, a neta trabalha de graça na história. Em uma empresa, alguém é dono do ajudante, atualiza, atende de madrugada e aparece no orçamento. Se esse alguém não tem nome, a conta existe do mesmo jeito.

# preveja
## "O ajudante resolveu a falha": ele mudou quem a vê
O programa mostrou a etiqueta, e a previsão natural é que o problema acabou. A transportadora continua falhando igual. O que mudou foi o ponto de observação: duas falhas viraram linhas em um registro que alguém precisa abrir.

Esse erro de leitura tem nome na literatura de falhas. Nathan Bronson e colegas descrevem a repetição como um dos mecanismos mais comuns entre os que sustentam uma pane: ela esconde problemas passageiros e, ao fazer isso, multiplica o trabalho de quem já está no limite [@bronson2021, p. 222]. A aula [aula:cascata] mostra como isso derruba um sistema. Aqui interessa o começo da história, quando tudo ainda parece bem.

A psicologia do trabalho encontrou o mesmo efeito bem antes, em usinas e aviões. Lisanne Bainbridge escreveu em 1983 que o controle automático pode camuflar a falha de um sistema: ele compensa cada desvio, e a tendência só aparece quando já passou do ponto em que se podia controlá-la. A recomendação dela serve palavra por palavra para um ajudante de rede: o automatismo também deve vigiar movimentos fora do comum, e não só corrigi-los [@bainbridge1983, p. 776].

Ela trata de operadores diante de um painel, e nós, de uma equipe diante de um registro. A transposição é da aula. O que se mantém é a estrutura: quem corrige em silêncio retira da pessoa a chance de perceber.

## "É local, então não custa nada"
Rodar na mesma máquina elimina o fio, e só. O pedido ainda é escrito pelo programa, atravessa o sistema operacional, é lido e interpretado pelo ajudante, e faz o caminho de volta. Três previsões costumam sair erradas:

- **O tamanho.** O custo de um ajudante se mede em dezenas ou centenas de microssegundos por chamada, não em dezenas de milissegundos. Para uma transportadora que responde em 300 ms, desaparece.
- **A causa.** Muita gente culpa a passagem entre os dois processos. No modo HTTP, medições com o Envoy atribuíram 70% do atraso à interpretação do protocolo [@zhu2022, p. 9].
- **O recurso.** Quem olha só o atraso esquece a CPU. Em chamada rápida e frequente, ela pesa antes.

## "Outro processo, outra falha"
A separação sugere independência. Mas o ajudante divide com o programa a máquina, a energia, a rede e, muitas vezes, a configuração enviada a todas as cópias no mesmo minuto. Um erro de configuração não respeita a fronteira entre processos. A seção "Quebre de propósito" faz a conta.

::: experimento Pergunte antes de mostrar
Desenhe um programa, um ajudante e um servidor. Pergunte a três colegas, em separado: "o ajudante caiu; o que a pessoa na tela vê?". Anote as respostas. Se elas divergirem, a equipe ainda não decidiu se o ajudante está no caminho ou ao lado dele, e essa decisão vem antes da escolha do produto.
:::

# rodar
## Três tentativas tiram a falha da tela muito antes de tirá-la do mundo
Suponha que cada tentativa falhe com chance $p$, sem relação com a anterior. O programa só vê falha quando as três falham, com chance $p^3$. A transportadora recebe em média $1 + p + p^2$ tentativas por pedido, porque a segunda só existe se a primeira falhou, e a terceira se as duas falharam.

```python rodar
print("falha em cada tentativa   o programa vê   tentativas por pedido")
for p in (0.02, 0.10, 0.20, 0.50, 0.80):
    visto = p**3
    tentativas = 1 + p + p * p
    print(f"{p:15.0%} {visto:18.3%} {tentativas:16.2f}")
```

Leia a segunda linha devagar. A transportadora falha uma vez em cada dez, e o programa antigo vê uma falha em mil. Um fornecedor pode piorar cinco vezes, de 2% para 10%, e a tela muda de quase nada para quase nada. Quando a tela finalmente reclama, na linha dos 50%, a equipe tem a impressão de uma queda repentina. Foi um declínio longo, com testemunha e sem leitor.

::: limite A independência é otimista
Falhas de rede vêm em grupos. Se a transportadora ficou fora por um minuto, três tentativas no mesmo segundo falham juntas, e o programa vê muito mais que $p^3$. O modelo serve para mostrar o que as repetições **podem** esconder. Quanto elas de fato escondem, só o registro diz.
:::

Daí sai uma regra de operação: o alarme fica na **taxa de primeira tentativa que falha**, medida pelo ajudante, e não na taxa de erro que o programa mostra. A primeira mede o fornecedor. A segunda mede o fornecedor depois da maquiagem.

### A tela limpa que custou um desconto
Esse testemunho sem leitor também muda quem tem razão em uma reunião. Uma fábrica de papel, fictícia como as pessoas e os números daqui, pesa 640 caminhões de aparas por dia. O programa da balança é de 2007 e consulta o serviço de um fornecedor antes de abrir o portão.

O contrato prevê desconto de 3.800 reais no mês em que mais de 2% das consultas falharem. Quem media era a tela: todo mês, Hélcio, de compras, anotava as falhas e cobrava. Rendia, porque a taxa andava em 3%. Então Marinês, da equipe de redes, instalou um ajudante com três tentativas.

| | Falha por tentativa | Falhas na tela, por dia | Desconto cobrado |
|---|---|---|---|
| Antes do ajudante | 3% | 19 | sim |
| Sete meses depois | 9% | uma a cada dois dias | não |

A última linha usa a conta acima, com falhas independentes. O fornecedor ficou três vezes pior. A tela ficou quarenta vezes melhor. Em sete meses, a fábrica deixou de pedir 26.600 reais e renovou o contrato pelo mesmo preço.

**Quem tinha percebido.** Quirino opera a balança. Na reunião em que Marinês mostrou o gráfico, com aplausos, ele disse: "para mim, piorou. O caminhão fica mais tempo parado". Era verdade: cada nova tentativa segura o portão. Alguém respondeu que os dados mostravam o contrário, e a ata registrou "percepção do operador". Ele não insistiu. Marinês não mentiu. Mostrou o número que todos usavam havia anos, no mês em que ele mudou de significado.

**O que ela perde se contar.** No sétimo mês, ela abre o registro do ajudante para outra coisa e vê os 9%. O gráfico aplaudido era dela. Hélcio assinou a renovação com base nele. Há três caminhos:

- **Acertar o alarme em silêncio.** O fornecedor passa a ser vigiado, e ninguém fica constrangido. A renovação segue cara, e Quirino, na ata, como quem se enganou.
- **Mostrar as duas taxas a partir de agora, como novidade.** É verdade pela metade. Alguém vai perguntar desde quando, e a resposta chegará pior.
- **Contar o que o gráfico escondia, às mesmas pessoas.** Marinês perde parte do crédito de março, e Hélcio, a tranquilidade de um assunto encerrado.

Charalambos Iacovou e dois colegas ouviram 561 gerentes de projeto sobre o que contavam a quem os patrocinava. Relatar com otimismo demais piorava a qualidade do relato, e um relato melhor acompanhava projetos com melhor desempenho. O poder de quem recebia a notícia e a confiança que inspirava influíam no quanto se escondia [@iacovou2009]. Lemos o resumo, e ele trata de relatos de projeto. O caso daqui tem algo que o estudo não descreve: o relato saiu errado sem que ninguém quisesse.

Marinês escolhe o terceiro. Hélcio passa uma semana difícil: reabre uma conversa que tinha encerrado, com um contrato assinado na mão da outra parte. O fornecedor encontra um bom argumento, porque o ajudante manda 9,8% de chamadas a mais. No fim, aceita medir a primeira tentativa dali em diante. Os sete meses não voltam.

::: exercicio Conte que o seu número escondia uma piora
Você apresentou o gráfico da tela em março. Escreva a mensagem a quem estava na reunião, em até seis frases.
:::
::: solucao
Uma versão: "O gráfico que mostrei em março está certo sobre a tela e não serve para avaliar o fornecedor. O ajudante tenta até três vezes; a falha por tentativa subiu de 3% para 9%, e a tela quase não a mostra mais. O Quirino disse naquele dia que tinha piorado, e ele estava certo. Isso afeta a renovação que o Hélcio assinou: por sete meses não cobramos um desconto de 3.800 reais. A partir de hoje o painel traz as duas taxas, e a do fornecedor é a da primeira tentativa. Hélcio, posso levar os registros à sua conversa com eles na quinta."

**Correção, de 0 a 5.** Diz o que o número media e o que deixou de medir (1). Traz as duas taxas (1). Devolve a razão a quem avisou, pelo nome e diante das mesmas pessoas (1). Diz a consequência, inclusive para quem decidiu com base nele (1). Muda a medida e oferece ajuda (1). "Identificamos uma oportunidade de melhoria no indicador" vale zero.
:::

**Um degrau acima.** Uma principal exige que toda camada que corrige em silêncio publique o que corrigiu, e pergunta que contrato ou meta usava o número antigo. Guiomar, a diretora, tinha pedido "um número só por slide" e puxou os aplausos. O gráfico limpo era o que ela premiava. Quirino precisaria de coragem para insistir, e a ata mostrou a ele quanto isso rendia.

## O preço do salto depende do que está dos dois lados dele
Xiangfeng Zhu e colegas decompuseram o custo de um ajudante Envoy em partes. Usaram um servidor de eco, mensagens de 100 bytes, 30 mil pedidos por segundo e máquinas de 2,6 GHz [@zhu2022, p. 7-9]. O programa abaixo refaz as contas com os totais publicados na tabela 2 do estudo.

```python rodar
# um ajudante: atraso em µs e núcleos a 30 mil pedidos/s
modos = {
    "TCP": (38.63, 3.25),
    "HTTP": (167.25, 9.65),
    "gRPC": (194.79, 13.79),
}
print("modo   atraso   CPU por pedido   5 saltos em série")
for modo, (atraso, nucleos) in modos.items():
    cpu_ms = nucleos / 30_000 * 1000
    serie = 5 * atraso / 1000
    print(f"{modo:5} {atraso:4.0f} µs {cpu_ms:13.2f} ms {serie:16.2f} ms")

print()
for dura_ms in (0.2, 1, 5, 50):
    peso = 0.16725 / dura_ms
    print(f"HTTP sobre chamada de {dura_ms:>4} ms: +{peso:.1%}")
```

O mesmo ajudante acrescenta 84% a uma leitura de cache de 0,2 ms e um terço de um por cento a uma chamada de 50 ms. A frase "sidecar é lento" não tem valor de verdade enquanto não disser **sobre qual chamada**. Para o laboratório, que espera a transportadora por centenas de milissegundos, o atraso não decide nada.

A coluna da CPU conta outra história. No modo HTTP, cada pedido gasta 0,32 ms de processador. Parece pouco, e com dez mil pedidos por segundo são três núcleos inteiros só para passar mensagens adiante.

::: experimento Meça o seu salto
Escrevemos um servidor de eco em Python e comparamos três caminhos, com 20 mil chamadas cada e o servidor em outro processo da mesma máquina. Em um Mac com processador ARM, em três repetições, tratar a mensagem dentro da função levou perto de 2 microssegundos na mediana. Atravessar para o outro processo e ler a mensagem lá levou de 16 a 24. No percentil 99, de 29 a 70. Os números são da nossa máquina, com um servidor de brinquedo, e servem para a ordem de grandeza: dezenas de microssegundos, com cauda bem maior que a mediana. Repita com o seu programa e com carga, porque é a carga que alonga a cauda, como mostra [aula:cauda].
:::

## O ponto em que a biblioteca volta à conversa tem fórmula
O exercício da primeira passada comparou memória. A conta completa tem quatro parcelas. A biblioteca custa $L$ por linguagem e por ano. O ajudante tem um custo fixo $F$, de quem o mantém; um custo por cópia, $m$; e um custo por pedido, $k$. Com $\ell$ linguagens, $c$ cópias e $r$ pedidos por segundo em média, os dois empatam quando
$$ \ell L = F + m\,c + k\,r \quad\Longrightarrow\quad r^{*} = \frac{\ell L - F - m\,c}{k} . $$

Abaixo de $r^{*}$, o ajudante sai mais barato. Acima, a biblioteca. Se o numerador for negativo, o ajudante não se paga com tráfego nenhum.

```python rodar
FIXO, POR_LINGUA = 50_000, 60_000  # reais por ano, inventados
NUCLEO, GIGA = 300, 40  # reais por ano, inventados
CPU_MS, MEMORIA_GB = 0.32, 0.05  # por pedido e por cópia


def empate(linguas, copias):
    folga = linguas * POR_LINGUA - FIXO
    folga -= copias * MEMORIA_GB * GIGA
    return folga / (CPU_MS / 1000 * NUCLEO)


for linguas in (1, 2, 4, 8):
    r = empate(linguas, 400)
    print(f"{linguas} linguagem(ns), 400 cópias: {r:>10,.0f} pedidos/s")
for copias in (4_000, 40_000, 100_000):
    r = empate(4, copias)
    print(f"4 linguagens, {copias:>7,} cópias: {r:>10,.0f} pedidos/s")
```

Todos os preços são inventados; só o gasto de 0,32 ms por pedido vem do estudo. Três leituras sobrevivem à troca dos preços. O número de linguagens empurra o empate para longe com força. O número de cópias o puxa de volta devagar, até que a memória parada, sozinha, vence: com cem mil cópias e quatro linguagens, a conta fica negativa. E o tráfego necessário para derrotar o ajudante é enorme para a maioria das empresas.

Este último ponto explica por que empresas sensatas chegam a respostas opostas. A Meta roteia dezenas de bilhões de pedidos por segundo. Com o gasto divulgado pelo projeto Istio, de 0,35 núcleo por mil pedidos por segundo, os autores calculam que mandar 10 bilhões de pedidos por ajudantes exigiria o equivalente a 1,75 milhão de máquinas virtuais pequenas [@saokar2023, p. 970]. Ela escolheu a biblioteca. Um laboratório com doze cópias e um código intocável não aprende nada com essa escolha, a não ser a fórmula.

::: limite O que a fórmula deixa de fora
Ela supõe que a biblioteca é **possível**. Para o programa de 2009, $L$ é infinito: não há código para alterar. Também não põe preço em um incidente, na demora para corrigir uma falha de segurança nem no aprendizado de uma equipe pequena. A próxima conta cuida de um desses três.
:::

## A correção chega no ritmo do serviço mais parado
Uma falha grave é corrigida na biblioteca. A correção só protege um serviço quando ele for publicado de novo. Quanto isso demora?

::: teorema Espera pela próxima publicação
Um serviço é publicado em intervalos $d_1, \dots, d_n$, que se repetem. Se a correção sai em um instante qualquer do ciclo, com a mesma chance para todos, a espera média até a próxima publicação é
$$ E[W] = \frac{\sum_i d_i^2}{2 \sum_i d_i} = \frac{\bar d}{2}\,(1 + v^2), $$
em que $\bar d$ é o intervalo médio e $v$ é o desvio padrão dos intervalos dividido pela média.
:::

::: demonstracao
A chance de a correção cair dentro do intervalo $i$ é $d_i / \sum_j d_j$, porque intervalos longos ocupam mais tempo. Dentro dele, o instante é uniforme, e a espera até o fim é em média $d_i / 2$. Somando os casos, $E[W] = \sum_i \frac{d_i}{\sum_j d_j} \cdot \frac{d_i}{2}$, que é a primeira forma. Para a segunda, divida numerador e denominador por $n$: a média dos quadrados é $\bar d^{\,2} + s^2$, com $s$ o desvio padrão. Logo $E[W] = (\bar d^{\,2} + s^2)/(2 \bar d) = \frac{\bar d}{2}(1 + s^2/\bar d^{\,2})$.
:::

```python rodar
def espera_media(intervalos):
    return sum(d * d for d in intervalos) / (2 * sum(intervalos))


regular = [7] * 52
irregular = [1] * 40 + [36] * 9
for nome, serie in (
    ("regular", regular),
    ("irregular", irregular),
):
    media = sum(serie) / len(serie)
    print(
        f"{nome:9} {sum(serie)} dias, {len(serie)} publicações,",
        f"uma a cada {media:.1f};",
        f"espera {espera_media(serie):.1f} dias",
    )

frota = [
    ("toda semana", 0.90, 3.5),
    ("todo mês", 0.07, 15),
    ("duas vezes ao ano", 0.03, 91),
]
total = sum(parte * espera for _, parte, espera in frota)
print(f"\nespera média da frota: {total:.1f} dias")
for nome, parte, espera in frota:
    print(
        f"{nome:17} {parte:4.0%} dos serviços,",
        f"{parte * espera / total:3.0%} da exposição",
    )
```

As duas primeiras linhas têm quase a mesma média de dias entre publicações, e uma espera quatro vezes e meia maior. A segunda equipe publica todo dia durante algumas semanas e depois some por mais de um mês, várias vezes. A média de publicações por ano, que costuma aparecer no painel, não enxerga a diferença.

O segundo bloco, com proporções inventadas, mostra a frota. Os 3% de serviços que quase ninguém toca carregam 39% da exposição. É para eles que o ajudante faz mais diferença, e são eles que ninguém se lembra de pôr na conta. O programa do laboratório é o caso extremo: intervalo infinito.

# linhas
## Linha 8: "até três" só é três se mais ninguém repetir
O limite de três tentativas é uma decisão sobre o ajudante. A carga que chega à transportadora depende de todos os que repetem no caminho. Se a pessoa clica em imprimir duas vezes, o ajudante tenta três e uma malha por baixo tenta outras três, um pedido pode virar $2 \times 3 \times 3 = 18$ chamadas.

A terceira parcela não é hipótese. A documentação do Istio informa que, para pedidos HTTP, o comportamento de fábrica é repetir duas vezes depois da primeira falha [@istiotm2026]. Quem instala um ambassador com repetição dentro de uma malha herda essa multiplicação sem escrever uma linha. Marc Brooker, da Amazon, faz a conta com cinco camadas e três tentativas em cada: 243 vezes a carga no banco de dados, no pior momento. A prática que ele recomenda é repetir em um único ponto da pilha [@brooker2019].

Para o laboratório, o único ponto possível é o ajudante. Então a decisão completa tem duas frases: o ajudante repete até três vezes, **e** a repetição da malha fica desligada para esse destino.

O número fixo ainda protege mal contra uma queda longa: com tudo falhando, três tentativas por pedido triplicam a carga. O projeto do gRPC propõe um freio que cabe em um contador. O cliente começa com 10 fichas; cada falha tira uma ficha, cada sucesso devolve um décimo; com metade das fichas ou menos, ele para de repetir [@grpca6]. Em que taxa de falha o freio pega?

::: exemplo A taxa escondida no contador
Se a parte $f$ das chamadas falha, o saldo muda em média $0{,}1\,(1-f) - f = 0{,}1 - 1{,}1 f$ por chamada. Ele cai de modo sustentado quando $f > 0{,}1/1{,}1 \approx 9{,}1\%$. Com os valores do exemplo, o cliente aceita repetir enquanto as falhas são raras e desiste quando passam de uma em cada onze. A conta é da aula, e é ela que se leva para a reunião: "a partir de que taxa de falha paramos de insistir?" é uma pergunta que uma pessoa da operação consegue responder.
:::

Falta um detalhe que doze cópias revelam e uma cópia esconde. Se a transportadora cai às 14h02 e todas as cópias esperam exatamente um segundo antes de repetir, as doze repetem juntas, no mesmo instante, e juntas de novo na vez seguinte. Se cada uma sorteia uma espera entre zero e um segundo, chegam em média 1,2 chamadas a cada décimo de segundo, em vez de doze de uma vez. O sorteio não diminui o total. Ele desfaz a fila de pessoas que saem do elevador ao mesmo tempo. Brooker recomenda somar essa parte aleatória às esperas pelo mesmo motivo [@brooker2019]. Na configuração do ajudante, procure a palavra *jitter*.

O que acontece dentro da sobrecarga está em [aula:cascata]. O disjuntor, que para de chamar por completo, está em [aula:breaker].

## Linha 9: o prazo de dentro precisa caber no prazo de fora
O código da aula não tem relógio, e o sistema real tem dois. O programa de 2009 espera um certo tempo e desiste. Ninguém pode mudar esse número, e talvez ninguém o conheça. O ajudante escolhe o prazo de cada tentativa. Com $n$ tentativas de prazo $\tau$, esperas $b_1, \dots, b_{n-1}$ entre elas e uma folga $g$ para o trabalho do próprio ajudante, tudo precisa caber no prazo $T$ do programa:
$$ n\,\tau + \sum_{i=1}^{n-1} b_i + g \;\le\; T \quad\Longrightarrow\quad \tau \le \frac{T - g - \sum b_i}{n} . $$

Suponha que alguém mediu e descobriu $T = 30$ segundos. Com três tentativas, esperas de 1 e 2 segundos e folga de 1, sobra $\tau \le 26/3$, ou seja, 8 segundos com arredondamento seguro. Se o ajudante usar 15 segundos por tentativa, a segunda termina no segundo 31. O programa já desistiu no 30, e a pessoa já clicou de novo.

```svg alt="Duas linhas do tempo. Três tentativas de 8 segundos terminam no segundo 27, antes de o programa desistir aos 30. Três tentativas de 15 segundos passam dos 30 e continuam até 48" legenda="Cada caixa é uma tentativa. O que passa da linha tracejada é trabalho para quem já foi embora, e pode criar uma etiqueta que ninguém espera."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">cabe: 27 s com as esperas</text><rect x="14" y="40" width="60.8" height="34" rx="5" fill="#34d399" opacity=".28" stroke="#34d399" stroke-width="2"/><text x="44.4" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">8 s</text><rect x="82.4" y="40" width="60.8" height="34" rx="5" fill="#34d399" opacity=".28" stroke="#34d399" stroke-width="2"/><text x="112.8" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">8 s</text><rect x="158.4" y="40" width="60.8" height="34" rx="5" fill="#34d399" opacity=".28" stroke="#34d399" stroke-width="2"/><text x="188.8" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">8 s</text><text x="14" y="116" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">não cabe: 48 s</text><rect x="14" y="130" width="114" height="34" rx="5" fill="#fb8b8b" opacity=".28" stroke="#fb8b8b" stroke-width="2"/><text x="71" y="153" font-size="15" text-anchor="middle" fill="#e6edf3">15 s</text><rect x="135.6" y="130" width="114" height="34" rx="5" fill="#fb8b8b" opacity=".28" stroke="#fb8b8b" stroke-width="2"/><text x="192.6" y="153" font-size="15" text-anchor="middle" fill="#e6edf3">15 s</text><rect x="264.8" y="130" width="114" height="34" rx="5" fill="#fb8b8b" opacity=".28" stroke="#fb8b8b" stroke-width="2"/><text x="321.8" y="153" font-size="15" text-anchor="middle" fill="#e6edf3">15 s</text><path d="M242 34V196" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="242" y="216" font-size="15" text-anchor="middle" fill="#facc15">30 s: o programa desiste</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M14 182H363.6"/></circle><text x="313.44" y="190" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">sem dono</text></svg>
```

O lado de baixo do desenho é o pior dos mundos. O ajudante continua trabalhando para quem foi embora, e o próximo clique chega como um pedido novo. Por isso a primeira tarefa com um programa intocável é **medir o prazo dele**: ponha no lugar da transportadora um servidor que nunca responde e cronometre.

## Linha 11: quem está no meio não sabe distinguir repetição de pedido novo
A linha 11 separa resposta de silêncio, e só o silêncio volta para o laço. O conserto da primeira passada acrescentou uma chave. Falta decidir **quem** a cria, e essa escolha tem uma resposta que se demonstra.

::: teorema O ajudante sozinho não elimina duplicatas
Suponha que o programa não ponha no pedido nada que diferencie uma repetição de um pedido novo com o mesmo conteúdo. Então nenhuma regra, por mais esperta que seja, permite ao ajudante criar uma etiqueta quando a pessoa repetiu o pedido e duas quando ela quis duas.
:::

::: demonstracao
Compare duas histórias. Na primeira, o programa manda o pedido, não recebe resposta a tempo e o manda de novo. Na segunda, a pessoa quer duas etiquetas iguais, a primeira resposta se perde do mesmo modo, e o segundo pedido sai no mesmo instante em que sairia na primeira história. As mensagens que chegam ao ajudante são iguais, byte a byte e no mesmo horário. Uma regra só pode usar o que chega. Logo ela faz a mesma coisa nas duas histórias (ou, se sorteia, faz com as mesmas chances). Criar uma etiqueta erra na segunda; criar duas erra na primeira.
:::

O argumento é uma versão do que Jerome Saltzer, David Reed e David Clark publicaram em 1984. Eles observaram que uma rede pode suprimir as duplicatas que ela mesma cria, mas não as que a aplicação cria ao repetir, porque para a rede são mensagens diferentes. Só a aplicação sabe reconhecê-las [@saltzer1984, p. 6 do PDF]. O ajudante está exatamente no lugar da rede.

O programa abaixo põe as duas escolhas lado a lado. A pessoa pede a etiqueta, o ajudante tenta duas vezes, nenhuma resposta volta, e a pessoa pede de novo.

```python rodar
from itertools import count


def rodar(quem_da_a_chave):
    criadas, novas = [], count(1)

    def transportadora(chave, perde):
        if chave not in criadas:
            criadas.append(chave)
        return None if perde else criadas.index(chave) + 1

    def ajudante(pedido, perdas):
        propria = quem_da_a_chave == "ajudante"
        chave = next(novas) if propria else pedido
        for perde in perdas:
            if etiqueta := transportadora(chave, perde):
                return etiqueta

    ajudante("exame 12", [True, True])
    ajudante("exame 12", [True, False])
    return len(criadas)


for quem in ("ajudante", "programa"):
    print(f"chave dada pelo {quem}: {rodar(quem)} etiqueta(s)")
```

A chave criada pelo ajudante protege contra as repetições do ajudante, e só contra elas. A chave que vem do programa protege contra todas. O padrão que o IETF está escrevendo segue essa linha: a chave é um valor único gerado pelo **cliente**, e o servidor a usa para reconhecer novas tentativas do mesmo pedido [@jena2026]. É um rascunho, na versão 09 de 21 de novembro de 2026, com validade até 25 de maio de 2027. Pode mudar.

E quando o programa não pode ser alterado? Restam três saídas, em ordem de preferência:

1. **Usar uma chave que já existe no pedido.** O número do exame identifica o pacote. O ajudante o usa como chave, e alguém do laboratório confirma, por escrito, que nunca se pedem de propósito duas etiquetas para o mesmo exame. O teorema não foi derrotado: foi a regra de negócio que tornou impossível a segunda história.
2. **Perguntar antes de repetir.** Se a transportadora tem uma consulta por número de exame, o ajudante consulta depois do silêncio e só cria se nada existir. Ainda há uma janela: a primeira criação pode estar em andamento quando a consulta responde "não".
3. **Parar na primeira falha.** Avisar uma pessoa é uma resposta correta quando as duas anteriores não existem.

A norma do HTTP apoia essa cautela com linguagem forte. Um cliente não deveria repetir sozinho uma operação não idempotente sem um meio de saber que é seguro. Para um proxy, o texto sobe o tom: ele **não deve**, em nenhum caso, repetir automaticamente esses pedidos [@rfc9110, seção 9.2.2]. A diferença faz sentido pelo teorema: o cliente pode saber algo que quem está no meio não sabe. Se o ajudante conta como cliente ou como proxy é discutível; a leitura prudente, da aula, é que ele é proxy até que alguém lhe dê o conhecimento que falta.

As quatro promessas possíveis de uma chamada e a guarda das chaves estão em [aula:falhaparcial].

## Linha 13: desistir com clareza exige falar a língua do programa
Depois de três falhas, o ajudante devolve "avise a operação". Olhe agora a linha 16. O programa antigo põe o que recebeu depois da palavra "imprimir". O resultado seria `imprimir avise a operação`, e uma etiqueta com esse texto sairia da impressora, colada em uma amostra.

É um defeito de verdade no exemplo, deixado à vista porque é o defeito mais comum desse padrão. O ajudante inventou uma resposta que o programa não conhece. A regra correta: **a resposta de desistência precisa ser uma que o programa já sabia receber**. Para descobrir quais são, use o mesmo servidor de teste do prazo e responda com cada erro que a transportadora documentava em 2009. Anote o que o programa faz.

| Resposta do ajudante | O que o programa de 2009 pode fazer | Serve? |
|---|---|---|
| Um texto novo, com sucesso | Imprime o texto | Não |
| O erro que ele já trata | Mostra a mensagem de sempre e não imprime | Sim |
| Um erro moderno, mais preciso | Trava, ou trata como sucesso | Só depois de testar |
| Nada, até o prazo dele vencer | Mostra "sem conexão" | Aceitável, e lento |

A informação rica (três tentativas, qual falhou, por quê) vai para o registro e para o alarme. O programa recebe a versão que entende.

## Linha 10: o registro vê a chamada, e não a história dela
O ajudante sabe que houve três tentativas às 14h02. Não sabe qual pessoa, qual tela ou qual lote as causou, a não ser que o pedido diga. A documentação do Istio reconhece esse limite: o ajudante vê o que entra e o que sai do programa, e não tem como ligar uma saída à entrada que a provocou. Quem pode ligar é a aplicação, copiando um identificador de uma para a outra [@istiotrace2026].

Para um programa intocável, a ligação completa não virá. O que dá para anotar com proveito é isto: horário, destino, número da tentativa, resultado, duração e a chave do pedido. E o que **não** se anota também é decisão: em um laboratório, o corpo do pedido pode trazer o nome de quem fez o exame. Registre a chave e deixe o conteúdo de fora.

## Sair do ajudante também é um projeto
Quase todo texto sobre o padrão ensina a pôr o ajudante. O dia de tirá-lo chega, porque o programa foi trocado, porque a malha chegou ou porque a biblioteca ficou possível. A dificuldade não está em desligar um processo. Está em descobrir o que ele passou a fazer sem que ninguém anotasse.

Cinco passos, propostos pela aula, reduzem a surpresa:

1. **Liste as intenções.** Prazo, repetição, chave, cifra, registro, e qualquer exceção acrescentada em um incidente. Cada linha com a data e o motivo.
2. **Dê destino a cada uma.** Vai para a biblioteca, para a malha ou deixa de existir. "Deixa de existir" também precisa de motivo.
3. **Ligue o destino antes de desligar a origem, menos na repetição.** Dois registros convivem bem. Dois repetidores multiplicam. A repetição passa de um para o outro na mesma mudança.
4. **Troque uma cópia e compare por uma semana**, incluindo um dia de movimento alto. Olhe a taxa da primeira tentativa, e não só a tela.
5. **Apague a credencial.** O ajudante desligado com uma chave válida no disco é o resto mais perigoso do padrão.

O mesmo roteiro serve ao contrário, na chegada. Quem escreve a lista de intenções no primeiro dia paga pouco por ela. Quem a reconstrói anos depois faz arqueologia.

## Sete provas que o par precisa passar antes de ir para o ar
Testar o ajudante sozinho mostra que ele repete. O defeito da etiqueta impressa só aparece quando os dois rodam juntos. Esta lista é da aula e cabe em uma tarde, com um servidor de mentira no lugar da transportadora:

1. **Servidor que responde bem.** O programa se comporta igual com e sem o ajudante? Compare a etiqueta byte a byte.
2. **Servidor mudo.** Quem desiste primeiro? Tem de ser o ajudante.
3. **Servidor que cria e não responde.** Depois da repetição, quantas etiquetas existem do outro lado? Conte lá, e não na tela.
4. **Servidor que devolve cada erro conhecido.** O programa mostra o quê, em cada um?
5. **Ajudante desligado com o programa no ar.** O que a pessoa vê, e quem é avisado?
6. **Ajudante trocado de versão durante um pedido.** O pedido termina, falha com clareza ou some?
7. **Certificado vencido.** O alarme toca antes do vencimento ou depois da fila?

As provas 3 e 5 são as que mais encontram surpresa, porque pedem para olhar fora da tela. Repita a lista a cada versão nova do ajudante: é a combinação das duas versões que vai para a produção, como lembram Burns e Oppenheimer.

## Nascer junto e morrer junto dá mais trabalho do que parece
A definição diz que o ajudante vive junto com o programa. Durante anos, o Kubernetes não sabia o que isso queria dizer. A proposta que criou o suporte oficial lista os problemas [@kep753]:

- **No começo.** O programa podia iniciar antes do ajudante e perder as primeiras chamadas.
- **No fim.** O ajudante podia encerrar primeiro, e as últimas chamadas do programa caíam no vazio.
- **Na tarefa que termina.** Um processamento de fim de dia acabava, e o grupo ficava ligado para sempre, porque o ajudante não acabava.
- **Na falta de memória.** O ajudante costuma reservar menos memória e, por isso, era o primeiro escolhido para ser encerrado.

O texto conta que mais de uma empresa mantinha sua própria versão modificada do Kubernetes para resolver isso. O recurso apareceu na versão 1.28 e é estável desde a 1.33 [@k8ssidecar2026]. A sintaxe é discreta. Este trecho é para leitura e não foi executado:

```yaml
spec:
  initContainers:
    - name: ambassador
      image: exemplo/ambassador:1.4.2
      restartPolicy: Always      # marca o ajudante
      startupProbe:              # o programa espera por isto
        tcpSocket:
          port: 8080
  containers:
    - name: etiquetas
      image: exemplo/etiquetas:2009
```

A palavra que muda tudo é `restartPolicy: Always` dentro de `initContainers`. Com ela, o ajudante começa antes, é reiniciado se cair e não impede uma tarefa de terminar.

::: limite O que a plataforma continua sem prometer
A mesma proposta declara o que está fora do seu alcance: ela não serve como controle de segurança que garanta que o programa só rode enquanto o ajudante está saudável, e a reinicialização é feita na medida do possível [@kep753]. Se passar pelo ajudante é obrigatório por segurança, a rede precisa recusar quem tentar sair por outro caminho.
:::

O programa de 2009 talvez nem rode em contêiner. As quatro perguntas valem igual para um serviço do sistema operacional: quem sobe primeiro, quem desce por último, quem religa e quem morre quando falta memória. Escreva as quatro respostas antes de instalar.

# quebre
## Dentro da mesma máquina, o ajudante é uma porta sem porteiro
Um ajudante de saída costuma guardar o que o programa não sabe guardar: o certificado, a senha, a chave de acesso à transportadora. Ele recebe pedidos simples no endereço local e acrescenta a credencial. Pense no que isso significa. Quem alcançar o endereço local fala com a transportadora **em nome do laboratório**, sem senha nenhuma.

No Kubernetes, quem alcança são todos os contêineres do mesmo grupo, porque eles dividem a rede [@k8ssidecar2026]. E a ferramenta comum de bloqueio não ajuda: a documentação das políticas de rede registra que não é possível, hoje, impedir o acesso local [@k8snetpol2026]. Em um servidor antigo, são todos os programas da máquina.

Há uma segunda porta, menos lembrada. O Envoy tem uma tela de administração, útil para diagnóstico. O modelo de ameaças do projeto diz que problemas explorados só por ela não são tratados como falhas de segurança, e que protegê-la é responsabilidade de quem opera [@envoythreat2026]. Uma porta de administração aberta em todas as cópias é um presente para quem entrar em uma delas.

A biblioteca tem o risco oposto. A regra roda dentro do programa, e um programa invadido pode pular a regra. Os autores do Meshlib, que levam a verificação de acesso para dentro do processo, reconhecem isso com clareza: é uma fronteira mais fraca que a de um processo separado [@mostafaei2026, p. 12].

| Pergunta de segurança | Biblioteca | Ajudante |
|---|---|---|
| Um programa invadido consegue pular a regra? | Sim, ela está na memória dele | Mais difícil, se a rede obrigar a passagem |
| Outro processo da máquina consegue usar a credencial? | Só se ler a memória ou o arquivo | Sim, se o endereço local não pedir nada |
| Quantos lugares guardam a credencial? | Um por programa | Um por ajudante |

Três cuidados cabem em qualquer tamanho de empresa: um ajudante por programa, e nunca um para a máquina toda quando há credencial; comunicação por um arquivo de soquete com permissão restrita, quando o programa aceitar; porta de administração fechada ou presa a uma conta de operação. [aula:menorpriv] trata do resto.

## Ao lado ou no centro: a indisponibilidade média é a mesma
A primeira passada recusou a peça central porque a falha dela para todos. O argumento está certo e pede uma precisão. Suponha que qualquer uma das peças, central ou ao lado, fique fora 0,1% do tempo, e que haja 20 cópias do programa.

```python rodar
from math import comb


def pelo_menos(n, u, k):
    return sum(comb(n, i) * u**i * (1 - u) ** (n - i) for i in range(k, n + 1))


n, u = 20, 0.001
print(f"tempo médio fora do ar, nos dois: {u:.1%}")
print(f"peça central: tudo parado         {u:.3%}")
print(f"ao lado: alguma cópia parada      {pelo_menos(n, u, 1):.3%}")
print(f"ao lado: 2 ou mais paradas        {pelo_menos(n, u, 2):.3%}")

print("\nparte das falhas que vem de causa comum, e tudo parado:")
for comum in (0, 0.01, 0.1, 0.5):
    print(f"{comum:4.0%}  {comum * u:.4%}")
```

O tempo médio fora do ar, somando todas as cópias, é igual. O que muda é a **forma** da falha. No centro, ela é rara e total. Ao lado, é vinte vezes mais frequente e pequena: em 2% do tempo alguma cópia está parada, e quase nunca duas. Se o laboratório puder imprimir em outra cópia enquanto uma se recupera, o desenho distribuído ganha com folga. Se cada setor depende da sua própria cópia, o setor parado não acha graça nenhuma na média.

O segundo bloco mostra o que estraga a vantagem. Se um décimo do tempo parado vem de uma causa comum (o certificado de todos venceu, a configuração errada foi para todos), a chance de tudo parar volta a existir. A independência entre as cópias precisa ser **mantida**, publicando a mudança do ajudante em etapas: uma cópia, depois algumas, depois o resto.

::: limite A comparação favorece um lado
Uma peça central séria também roda com várias cópias, e aí a diferença encolhe. O que não encolhe é o custo de coordenação: todos os times passam a depender do calendário e das prioridades de quem cuida do centro. [aula:gateway] discute esse arranjo.
:::

## Bibliotecas envelhecem, e isso está medido
O melhor argumento a favor do ajudante é a correção rápida. Há dados independentes sobre o outro lado, e eles são ruins para as bibliotecas.

Raula Kula e colegas acompanharam mais de 4.600 projetos no GitHub e 2.700 bibliotecas. O resumo diz que 81,5% dos sistemas mantinham dependências desatualizadas, e que 69% das pessoas consultadas não sabiam que usavam uma versão vulnerável [@kula2017, p. 1]. O segundo número pede lupa: eram 11 de 16 respostas, vindas de 64 projetos que puderam ser contatados [@kula2017, p. 27]. O primeiro também: no corpo do artigo, 81,5% é a média, entre as bibliotecas estudadas, da parte dos usuários que ficou na versão antiga [@kula2017, p. 19]. A direção é clara. A precisão, nem tanto.

Antonio Nappa e colegas mediram o que acontece quando dois produtos embutem o mesmo código com falha. Em 80 vulnerabilidades desse tipo, o intervalo entre a correção em um produto e no outro teve mediana de 11 dias e chegou a 118. Muitas máquinas ficavam corrigidas em um programa e expostas no outro [@nappa2015]. É a fotografia do problema da biblioteca: uma falha, muitos calendários. Do trabalho, lemos o resumo.

No Brasil, Wagner Ferreira analisou 585 projetos Java em produção em uma grande instituição financeira, em 2024. Encontrou vulnerabilidades conhecidas em 99,53% deles. A parte animadora: das dependências diretas, 92,40% tinham versão mais nova, e a troca era compatível em 86,3% dos casos avaliados [@ferreira2025, p. vii do resumo]. O autor avisa que, por sigilo, ninguém de fora pode repetir a análise [@ferreira2025, p. 45]. O obstáculo, nesses números, é menos técnico do que parece. A correção existia e cabia. Faltava alguém publicar.

::: debate Então o ajudante resolve?
Resolve metade. Trocar o ajudante não exige compilar nenhum programa. Mas exige que alguém o troque, e ele também envelhece. O Envoy lança uma versão por trimestre e mantém cada uma por cerca de doze meses [@envoyrel2026]. Um ambassador instalado e esquecido fica sem correções um ano depois. A diferença é que há **uma** peça para atualizar, por **uma** equipe. Se essa equipe não existe, o ajudante é mais uma dependência desatualizada, e agora com a credencial dentro.
:::

## A maior frota publicada escolheu a biblioteca, e o motivo não é exportável
O caso contrário mais forte vem da Meta. O ServiceRouter roteia 99% dos pedidos com uma biblioteca embutida e deixa 1% para ajudantes e peças dedicadas. Os autores estimam que levar tudo para ajudantes pediria centenas de milhares de máquinas a mais [@saokar2023, p. 970]. No experimento deles, passar por um intermediário mais que dobrou o gasto de CPU em relação à biblioteca, e a demora foi 107% maior que a da chamada direta, sem recursos de malha [@saokar2023, p. 978]. Um detalhe raramente citado: o intermediário desse teste ficava em **outra** máquina. O número não mede um processo ao lado.

O artigo é franco sobre o preço. Publicar uma versão nova da biblioteca é mais difícil que trocar um ajudante, porque ela está compilada em dezenas de milhares de serviços. A Meta paga esse preço com três coisas que poucas empresas têm: 97% dos serviços são publicados sem intervenção manual; existe uma obrigação, para a empresa inteira, de publicar com regularidade; e toda mudança grande na biblioteca nasce atrás de uma chave que se desliga em segundos, sem publicar nada [@saokar2023, p. 981]. E nem lá a biblioteca serve a todos: os serviços em Erlang não conseguem usá-la [@saokar2023, p. 970].

A pergunta que o caso deixa para outra empresa não é "somos grandes como a Meta?". É "que parte dos nossos serviços foi publicada nos últimos trinta dias?". Se a resposta for 97%, a biblioteca é uma opção séria em qualquer tamanho. Se for 40%, ela é uma promessa.

## Os estudos concordam que há custo e discordam sobre a causa
| Estudo | O que mediu | O que apontou como causa | Cuidado ao ler |
|---|---|---|---|
| Zhu e colegas, 2022 | Envoy, por componente | Interpretar o protocolo: 62% a 73% em HTTP e gRPC | Deixa memória e cauda para depois |
| Song e colegas, 2026 | Envoy e Linkerd, pedido a pedido | Tempo de espera na fila interna: 55% na mediana, até 88% na cauda | Preprint de dezembro de 2026 |
| Bremler-Barr e colegas, 2024 | Quatro malhas com cifra ligada | O trabalho extra que vem ligado de fábrica | Um dos autores é da Red Hat |

Os números vêm de [@zhu2022, p. 8], [@song2026, p. 1-2] e [@bremlerbarr2024, p. 2]. A discordância entre os dois primeiros importa para quem vai otimizar. Se a causa é a interpretação do protocolo, vale a pena simplificar o protocolo ou levar a função para dentro do programa. Se é a fila interna, o remédio é outro: o segundo grupo relata que uma mudança de uma linha no Envoy reduziu o atraso mediano em 20% [@song2026, p. 1]. Os dois podem ter razão em cargas diferentes, já que o primeiro soma tempos médios de trabalho e o segundo segue cada pedido, inclusive parado.

O terceiro mostra o peso da configuração. Com a cifra obrigatória, o aumento da demora foi de 166% no Istio com ajudante, 33% no Linkerd, também com ajudante, e 8% no Istio sem ajudante por cópia [@bremlerbarr2024, p. 2]. Dois produtos com o mesmo desenho ficaram muito mais distantes entre si do que o nome "sidecar" faria supor. **O desenho não determina o custo.** Meça o produto, com a sua configuração e a sua mensagem.

## Existem lugares entre os dois
Se o custo vem de montar e desmontar a mensagem duas vezes, a saída é fazer isso uma vez só, onde for. O mRPC tira a montagem de dentro do programa e a põe em um serviço da máquina, com memória compartilhada; a regra é aplicada antes de a mensagem ser montada, e o serviço pode ser atualizado sem parar os programas [@chen2023, p. 1-4]. O Meshlib faz o caminho inverso: a regra vai para uma biblioteca opcional, e quem não a usa continua passando pelo ajudante [@mostafaei2026, p. 1]. O gRPC sem ajudante de rede é a versão em produto dessa ideia, e ainda assim mantém um pequeno agente ao lado para buscar configuração e certificados [@landow2021].

```svg alt="Quatro lugares empilhados para a mesma regra: no programa, ao lado, na máquina e na rede, com uma seta para baixo indicando menos peças e falhas maiores" legenda="Leia de cima para baixo. A cada degrau há menos peças para atualizar e mais programas parados quando uma delas cai."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">onde a regra é aplicada</text><rect x="14" y="40" width="150" height="46" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="89" y="69" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">no programa</text><text x="180" y="60" font-size="15" text-anchor="start" fill="#e6edf3">biblioteca</text><text x="180" y="80" font-size="15" text-anchor="start" fill="#a9b7c6">sem salto</text><rect x="14" y="98" width="150" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="89" y="127" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">ao lado</text><text x="180" y="118" font-size="15" text-anchor="start" fill="#e6edf3">um por cópia</text><text x="180" y="138" font-size="15" text-anchor="start" fill="#a9b7c6">um salto local</text><rect x="14" y="156" width="150" height="46" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="89" y="185" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">na máquina</text><text x="180" y="176" font-size="15" text-anchor="start" fill="#e6edf3">um por máquina</text><text x="180" y="196" font-size="15" text-anchor="start" fill="#a9b7c6">dividido</text><rect x="14" y="214" width="150" height="46" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="89" y="243" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">na rede</text><text x="180" y="234" font-size="15" text-anchor="start" fill="#e6edf3">peça central</text><text x="180" y="254" font-size="15" text-anchor="start" fill="#a9b7c6">dividido por todos</text><path d="M356 48V248" stroke="#a9b7c6" stroke-width="3"/><path d="M356 260L349 246H363z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M356 48V250"/></circle><text x="386" y="290" font-size="15" text-anchor="end" fill="#e6edf3">para baixo: menos peças, falha maior</text></svg>
```

Repare no que sobra em todos os desenhos: **alguma coisa** fica ao lado. Dá para tirar o tráfego do ajudante. É mais difícil tirar dele a tarefa de buscar chaves e configuração, porque ela tem calendário próprio e não pertence ao programa.

## Quando o programa passa a saber do ajudante, o acordo muda
O ambassador da aula é discreto: o programa acha que fala com a transportadora. Existe outra família, em que o programa chama o ajudante de propósito e lhe pede serviços. O Dapr é o exemplo mais conhecido. O processo ao lado oferece, em um endereço local, operações para guardar estado, publicar mensagens, ler segredos e chamar outros serviços [@daprdoc2026].

O ganho é real: qualquer linguagem que faça uma chamada HTTP usa tudo isso sem biblioteca. O preço também. No ambassador discreto, tirar o ajudante é mudar um endereço. Na segunda família, o código do programa está escrito na língua do ajudante, e tirá-lo é reescrever essas chamadas. A própria documentação avisa que, durante a inicialização, o programa ainda não consegue usar os componentes [@daprdoc2026]. O ajudante entrou na ordem de partida do programa.

| Pergunta | Ajudante discreto | Ajudante com serviços próprios |
|---|---|---|
| O programa sabe que ele existe? | Não | Sim, e depende dele |
| Serve a código intocável? | Sim | Não |
| Como se sai? | Muda-se o endereço | Reescrevem-se as chamadas |
| O que ele se tornou? | Um caminho | Uma plataforma |

Nenhuma das duas colunas é a errada. O erro é entrar na segunda com o argumento da primeira: "é só um processo ao lado, a gente tira quando quiser".

## O produto do ajudante também pode acabar
Em setembro de 2024, a AWS anunciou o encerramento do App Mesh, seu serviço de malha com ajudantes, para 30 de setembro de 2026, e indicou como sucessor um serviço em que a própria nuvem cuida dos ajudantes [@awsappmesh2024]. Quem tinha posto prazo, repetição e cifra na configuração daquele produto precisou traduzir tudo para outra configuração.

O programa não mudou, e essa é a vantagem do padrão. Mas as regras de rede de dezenas de programas estavam escritas na língua de um produto. A lição prática: mantenha, fora da ferramenta, uma folha com a **intenção** de cada regra. "Etiquetas: três tentativas, 8 segundos, só com chave, porque o programa desiste em 30."

A Slack viveu a falta dessa folha ao trocar de intermediário de rede, de HAProxy para Envoy, em uma migração de seis meses. A equipe conta que gastou muito tempo para separar o que era importante na configuração antiga do que era sobra, que precisou reproduzir um erro porque outros programas dependiam dele e que, por um tempo, quebrou uma métrica de usuários ativos [@slack2021]. É o relato de quem fez, e um relato generoso. O caso é de uma peça na entrada, não de um ajudante por cópia, e o ensinamento vale para os dois.

## Um caso brasileiro na saúde
Jacyana Nunes, em dissertação de mestrado profissional na UFRN, propôs uma malha com ajudantes para o SigSaúde, uma plataforma de prontuário eletrônico para clínicas-escola. O problema dela era enxergar: as ferramentas tradicionais de monitoramento não davam conta de seguir uma transação entre vários serviços [@nunes2019]. A escolha combina com esta aula em um ponto: a observação foi acrescentada pela infraestrutura. Lemos o resumo, que anuncia testes em ambiente controlado e não traz resultado numérico. Não encontramos, nesta busca, um estudo brasileiro que meça o custo de ajudantes em produção.

Do Sri Lanka vem outra variação. Na Universidade de Moratuwa, Y. M. V. M. Yapa propôs pôr no ajudante a própria **escolha da forma de comunicação**, para que ela mude com o programa no ar, sem alterar o código [@yapa2024]. Também lemos o resumo. A ideia é atraente e perigosa: trocar uma chamada por uma mensagem muda o que o programa pode supor sobre a resposta, como discute [aula:sincassinc].

## A camada que resolve um problema de pessoas
Por que tantas empresas escolhem o ajudante quando a biblioteca seria mais rápida? Os artigos falam de linguagens. As conversas costumam falar de acesso. A equipe de rede não pode mudar o código das outras, e pedir a quarenta times que atualizem uma biblioteca é uma negociação de meses. O ajudante transforma quarenta pedidos em uma publicação. Os autores do mRPC dizem isso por outro ângulo: muitas políticas são obrigatórias, e a equipe que opera a rede pode não ter como confiar na biblioteca que está dentro de cada programa [@chen2023, p. 2].

É um motivo legítimo, e ele traz uma transferência de poder que merece ser dita em voz alta. Depois do ajudante, a equipe de rede muda o comportamento de um programa **sem que o time dono saiba**. Um prazo reduzido de 10 para 5 segundos, em uma terça à tarde, vira um incidente na aplicação de outra pessoa, que abre o próprio código e não encontra mudança nenhuma.

O remédio é um combinado de três linhas. Toda mudança de regra aparece no mesmo canal em que o time dono vê as próprias publicações. O time dono pode voltar atrás na regra do seu programa sem pedir licença. E o prazo, a repetição e a chave de cada destino são decididos pelo time dono; a cifra, o certificado e a versão do ajudante, pela equipe de rede. [aula:resolvidorisco] ajuda a escrever essa divisão.

## Quem paga quando o programa intocável ganha sobrevida
O ambassador deu ao programa de 2009 mais alguns anos. Isso é um benefício e uma dívida, e as duas partes caem em pessoas diferentes. O laboratório adia uma compra cara. Quem está no plantão ganha mais uma peça que falha de madrugada. Quem trabalha na bancada continua com a tela de sempre, com os defeitos de sempre. E a próxima pessoa contratada para cuidar daquilo aprende um programa que ninguém pode consertar.

Nada disso condena a decisão. Pede três linhas a mais nela: até quando o ajudante sustenta o programa antigo, o que precisa acontecer para a troca começar e quem é chamado quando ele cai. Um remendo com prazo é engenharia. Um remendo sem prazo é uma decisão de não decidir, tomada em nome de quem está no plantão.

## Quando não usar
- **O programa pode mudar, há uma linguagem e as publicações são frequentes.** A biblioteca faz melhor, com menos peças.
- **A chamada é local, muito rápida e muito repetida.** Um salto de 0,17 ms sobre uma leitura de 0,2 ms quase dobra o tempo.
- **A função precisa saber o motivo da chamada.** Prioridade de paciente urgente é regra de negócio, e o ajudante só a conhece se o programa contar.
- **Não há dono.** Sem equipe que atualize e atenda, o ajudante envelhece com a credencial dentro.
- **A malha já faz.** Um segundo repetidor multiplica pedidos. Acrescente só o que ela não cobre.

# agora
## Um roteiro para a segunda-feira
Escolha uma chamada para fora de um programa que você conhece. Preencha a ficha em uma hora, com quem opera e quem usa.

| Pergunta | Laboratório Vitória (fictício) | O seu caso |
|---|---|---|
| O código pode ser alterado e publicado? | Não | |
| Quando foi a última publicação? | 2009 | |
| Quanto tempo o programa espera antes de desistir? | 30 s, medido com servidor mudo | |
| Quanto dura a chamada, na mediana e no percentil 99? | 300 ms e 2 s | |
| Repetir pode criar algo em dobro? | Sim, etiqueta cobrada | |
| Que chave já existe no pedido? | Número do exame, uma etiqueta por exame | |
| Quem mais repete no caminho? | A pessoa, ao clicar de novo | |
| O que o programa faz com cada erro? | Trata "sem conexão"; imprime o resto | |
| Quem atualiza e atende o ajudante? | Equipe de operação, com substituto | |
| Quando ele deve sair? | Na troca do programa, revisão em 12 meses | |

Se a primeira resposta for "sim" e a segunda for "semana passada", comece pela biblioteca. Se a linha da duplicação ficar em branco, a repetição fica desligada até alguém preencher.

## Exercícios
::: exercicio 1. Sidecar, ambassador ou adapter?
Classifique: (a) um processo que transforma as medidas do programa no formato do monitoramento; (b) um processo que baixa o certificado novo e o grava em uma pasta; (c) um processo que recebe a consulta no endereço local e escolhe entre dois bancos; (d) um processo único por máquina que cifra o tráfego de todos os programas.
:::

::: solucao
(a) Adapter: padroniza o que o mundo vê do programa. (b) Sidecar: acompanha o programa e não está no caminho das chamadas. (c) Ambassador: simplifica o mundo externo para o programa. (d) Nenhum dos três na nossa definição, porque não vive junto com um programa; é um serviço da máquina. Pela documentação da Microsoft, ainda pode ser chamado de ambassador compartilhado. O critério vale mais que o nome: quantos programas param quando ele para?
:::

::: exercicio 2. O prazo que cabe
Um programa antigo desiste em 12 segundos. Você quer três tentativas, com esperas de 0,5 e 1 segundo e folga de 0,5. Qual é o maior prazo por tentativa? O fornecedor responde em até 5 segundos em 99% das vezes. O que você faz?
:::

::: solucao
$\tau \le (12 - 0{,}5 - 1{,}5)/3 \approx 3{,}3$ segundos. Esse prazo cortaria respostas boas que levariam entre 3,3 e 5 segundos, e cada corte criaria uma repetição desnecessária. Com duas tentativas e uma espera de 0,5, o prazo sobe para $(12 - 0{,}5 - 0{,}5)/2 = 5{,}5$ segundos e cobre o percentil 99. Duas tentativas pacientes são melhores aqui que três apressadas.
:::

::: exercicio 3. O freio de fichas
Um cliente usa o freio descrito em "Linha a linha", com 20 fichas no máximo e devolução de 0,25 por sucesso. Ele para de repetir com 10 fichas ou menos. A partir de que taxa de falha ele tende a parar? Saindo de 20 fichas, quantas chamadas leva para parar quando tudo falha? E quando metade falha?
:::

::: solucao
O saldo médio por chamada é $0{,}25(1-f) - f = 0{,}25 - 1{,}25 f$, negativo quando $f > 20\%$. Com tudo falhando, perde uma ficha por chamada: 10 chamadas. Com metade falhando, perde $0{,}375$ em média, e leva perto de $10/0{,}375 \approx 27$ chamadas. O freio é rápido na queda total e lento na parcial. Se a parcial preocupa, diminua a devolução.
:::

::: exercicio 4. Por que a regularidade vence
Prove que, com $n$ publicações em $D$ dias, a espera média pela próxima publicação é no mínimo $D/(2n)$, e diga quando esse mínimo é atingido.
:::

::: solucao
Pela primeira forma do teorema, $E[W] = \sum d_i^2 / (2D)$. A desigualdade de Cauchy-Schwarz dá $(\sum d_i)^2 \le n \sum d_i^2$, ou seja, $\sum d_i^2 \ge D^2/n$. Logo $E[W] \ge D/(2n)$, com igualdade só quando todos os $d_i$ são iguais. Consequência para a gestão: com o mesmo número de publicações por ano, a agenda regular é a que menos expõe. Uma meta de "50 publicações por ano" pode ser cumprida com uma espera quatro vezes maior.
:::

::: exercicio 5. A conta que muda de dono
Três linguagens, biblioteca a 80 mil por linguagem e por ano, ajudante com custo fixo de 90 mil, mil cópias a 2 por ano cada, e 0,096 por ano para cada pedido por segundo de média. Ache o empate. O tráfego real é de 5 mil pedidos por segundo: quem ganha e por quanto? O que acontece se o custo fixo verdadeiro for 400 mil, porque o plantão precisa de mais gente?
:::

::: solucao
Empate em $(240.000 - 90.000 - 2.000)/0{,}096 \approx 1{,}54$ milhão de pedidos por segundo. No tráfego real, o ajudante custa $90.000 + 2.000 + 480 = 92.480$ contra 240.000. Com custo fixo de 400 mil, ele perde com qualquer tráfego. A sensibilidade está quase toda no custo fixo, que é gente, e é justamente a parcela que as comparações de produto deixam de fora.
:::

## Um caso de qualificação: o hemocentro e as três equipes
::: exercicio 6. Decida e defenda
O Hemocentro Serra Azul, fictício, tem três programas que chamam o mesmo serviço estadual de bolsas de sangue. Os números são inventados.

- **Triagem**, em Java, publicada toda semana. Faz 900 consultas por segundo a um cache local, de 0,4 ms cada, e poucas chamadas ao serviço estadual.
- **Reserva**, sem código-fonte, 12 cópias. Faz 2 reservas por segundo, de 400 ms. Desiste em 10 segundos. Uma reserva dobrada bloqueia uma bolsa que outro hospital poderia usar.
- **Relatórios**, em Python, publicado três vezes por ano. Só faz consultas.

A direção quer "um padrão só". A equipe de rede oferece um ajudante para todos. A de Java oferece a biblioteca dela. A auditoria exige que uma falha de cifra seja corrigida em até 15 dias. O serviço estadual aceita uma chave de idempotência opcional, e o número da solicitação aparece no pedido da Reserva. Uma enfermeira avisa: às vezes ela pede duas bolsas para o mesmo paciente, na mesma solicitação.

Escreva a decisão em uma página: o que cada programa usa, por quê, o que você recusa e o que ainda precisa descobrir.
:::

::: solucao
**Uma resposta defensável.** Decidir por tipo de chamada, com uma política comum e duas realizações.

- **Triagem usa a biblioteca.** Um ajudante no modo HTTP somaria perto de 0,17 ms a uma consulta de 0,4 ms, 42% a mais. A CPU não é o argumento: 900 consultas por segundo gastariam 0,3 núcleo. A correção em 15 dias cabe em quem publica toda semana.
- **Relatórios usam o ajudante.** Com três publicações por ano, a espera média seria de uns 61 dias, se elas fossem regulares. A biblioteca só cumpre os 15 dias se o time mudar o ritmo, e essa também é uma saída legítima. Como só há consultas, repetir é seguro.
- **Reserva usa o ajudante, por falta de opção, com a repetição de criação desligada no começo.** O prazo permite três tentativas: com esperas de 0,5 e 1 segundo e folga de 1, sobram 2,5 segundos para cada, bem acima dos 400 ms. O que falta é a chave. O número da solicitação **não serve sozinho**: a enfermeira contou que uma solicitação pode valer duas bolsas. É a segunda história do teorema, acontecendo de verdade.

**O que recusar.** O padrão único. O que se padroniza é a política: prazos, chave obrigatória para repetir criação, registro, cifra corrigida em 15 dias. O mecanismo varia.

**O que descobrir.** Se o pedido traz a quantidade de bolsas ou um número de item, a chave vira solicitação mais item. Se não traz, a saída é consultar antes de repetir, ou avisar uma pessoa. O que a Reserva faz quando recebe cada erro. Se existe outro programa na máquina capaz de alcançar o endereço local.

**Outra resposta defensável.** Ajudante para os três, com a consulta ao cache da Triagem fora dele. Ganha uma só equipe para atualizar e uma só configuração para auditar. Perde se a Triagem depender de regras por tipo de paciente.

**Critérios de correção.** (1) Usou o aviso da enfermeira para rejeitar a chave ingênua: 3 pontos. (2) Separou atraso de CPU com contas: 2. (3) Ligou o prazo da auditoria ao ritmo de publicação: 2. (4) Encaixou as tentativas nos 10 segundos: 1. (5) Nomeou um dono e uma data de saída para o ajudante da Reserva: 1. (6) Distinguiu política de mecanismo ao responder à direção: 1. Quem escolheu um produto sem tocar no item 1 não passa, porque o erro dele tira uma bolsa de alguém.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quanto da piora de um fornecedor fica escondida pelas repetições antes que alguém perceba?

**Método.** Em um laboratório de máquinas próprias, ponha um ambassador com registro diante de um servidor simulado. Aumente a falha devagar, em dois regimes: falhas independentes e falhas em rajada. Compare quando um alarme na taxa vista pelo programa dispara e quando dispara um alarme na primeira tentativa.

**Dado.** O atraso entre os dois alarmes, em minutos e em pedidos, com pelo menos trinta repetições por regime e semente registrada.

**Ameaças à validade.** O servidor simulado não tem a memória de um real; o limite de cada alarme precisa ser ajustado para o mesmo número de alarmes falsos, ou a comparação é injusta; e o resultado vale para a política de repetição testada. Se uma empresa ceder registros, retire os dados de pessoas antes de olhar.

# lembrar
## O que está firme, o que é costume e o que é aposta
**Firme, por prova.** Quem está no meio não separa repetição de pedido novo sem ajuda da ponta. Prazos de dentro que não cabem no de fora criam trabalho sem dono. Publicações irregulares esperam mais pela correção do que a média sugere.

**Firme, por medição, com contexto.** Um ajudante no modo HTTP acrescenta algo na casa das centenas de microssegundos por passagem e gasta CPU em proporção ao tráfego. Dependências embutidas ficam para trás na maioria dos projetos examinados.

**Costume.** Três tentativas. Um ajudante por cópia. Repetir em um só ponto da pilha. São boas escolhas de quem opera sistemas grandes, com pouca comparação controlada por trás.

**Aposta.** Que tirar o ajudante do caminho, e deixar ao lado só a configuração, dará o melhor dos dois mundos. Há protótipos com bons números e pouco tempo de uso relatado.

## O debate: a malha vai engolir o ambassador?
De um lado, a própria documentação da Microsoft recomenda usar a solução da plataforma quando ela já oferece cifra, tráfego e políticas, em vez de criar um ambassador próprio [@azureamb2026]. Do outro, a mesma página lista o que as malhas não cobrem bem: protocolos e formas de conexão fora do comum. O programa de 2009, que fala um protocolo de 2009, mora aí.

A leitura da aula: para o tráfego comum entre serviços modernos, o ambassador feito em casa tende a sumir. Ele fica onde sempre foi mais útil, na borda com o que não pode mudar. O que nos faria mudar de ideia: malhas que aceitem tradução de protocolos antigos com o mesmo suporte que dão ao HTTP.

## Problemas em aberto
::: aberto De onde vem o atraso de um ajudante
Song e colegas afirmam que falta consenso sobre a origem do custo e, por isso, sobre o remédio [@song2026, p. 1]. **Como investigar:** aplicar os dois métodos, por componente e por pedido, à mesma carga e à mesma versão. **Dado:** tempo por pedido, com a fila separada do trabalho. **Ameaça:** o instrumento de medida altera o que mede. **O que mudaria a conclusão:** as duas técnicas atribuírem o custo à mesma parcela.
:::

::: aberto Como construir sistemas que resistam a panes desconhecidas
Bronson e colegas deixam em aberto um método sistemático contra falhas metaestáveis ainda não vistas [@bronson2021, p. 221]. O levantamento seguinte encontrou 22 casos em 11 organizações, e a repetição aparece entre os mecanismos que sustentam vários deles [@huang2022, p. 1, 4]. **A pergunta para ajudantes:** uma frota de repetidores independentes, cada um com seu freio, é estável em conjunto? **Método:** simulação com carga perto do limite, variando o número de ajudantes. **Ameaça:** o modelo esquecer uma repetição escondida, como a da pessoa que clica.
:::

::: aberto Quanto da regra pode morar dentro do programa sem perder a garantia
O Meshlib assume uma fronteira mais fraca em troca de velocidade e hoje serve só a Java com um arcabouço específico [@mostafaei2026, p. 12]. **Como investigar:** definir ataques em que o programa está invadido e verificar que regras continuam valendo em cada desenho. **Dado:** regras burladas por ataque. **Ameaça:** ataques escolhidos por quem criou a defesa.
:::

## O que levar para a próxima decisão
1. Pergunte quem pode mudar, e em que calendário, antes de perguntar o que é mais rápido.
2. Ajudante que observa isola falhas. Ajudante no caminho acrescenta uma. Dê a ele um dono.
3. Conte todos os repetidores e deixe um.
4. Meça o prazo do programa antigo e faça tudo caber nele.
5. Repetir criação exige chave, e a chave vem de quem conhece a intenção.
6. Desista com uma resposta que o programa já conhecia.
7. Ponha o alarme na primeira tentativa.
8. Escreva a data de saída.
