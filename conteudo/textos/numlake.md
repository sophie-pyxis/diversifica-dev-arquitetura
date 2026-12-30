# ideia
## O volume é o primeiro número que se diz e o último que decide
Peça a alguém que descreva um lakehouse e a resposta começa por "são 500 terabytes". O número é verdadeiro, vistoso e fácil de achar no painel do fornecedor. Também é o que menos ajuda a decidir. Ele não diz quantos arquivos existem, quanto tempo alguém espera, quem está trabalhando para manter aquilo de pé nem para onde vai o dinheiro.

Esta aula trata só das contas: volume, arquivos, tempo de leitura e gasto. O desenho para trinta domínios, com regras, donos e autonomia, está em [aula:sdlake]. Aqui, a cooperativa Raízes já escolheu. Falta mostrar que os números fecham, e dizer quais deles a pessoa que entrevista pode derrubar.

::: definicao Folha de contas de um lakehouse
É uma lista curta de grandezas, cada uma com quatro coisas ao lado: o **valor**, a **unidade**, a **origem** (informada, medida ou suposta) e a **decisão que muda** se ela estiver errada por um fator de dois.
:::

A definição é desta aula. A quarta coluna é a que separa uma folha de contas de uma coleção de números. Se um valor pode dobrar sem que nada mude no desenho, ele não merece os seus minutos. O volume da Raízes costuma cair nesse caso.

## Quatro grandezas, e cada uma nasce de outra
As contas parecem independentes porque aparecem em painéis diferentes. Elas formam uma corrente.

| Grandeza | De onde vem | Cresce com | Quem decide |
|---|---|---|---|
| volume | o que chega, vezes o prazo, vezes as cópias | tempo | quem define a retenção |
| arquivos | tabelas, vezes cargas por dia, vezes escritores | pressa de publicar | quem prometeu o atraso |
| tempo de leitura | bytes percorridos, tamanho do pedaço, quantos pedidos ao mesmo tempo | uso e arranjo da tabela | quem desenha a tabela |
| gasto | bytes, segundos de máquina e horas de gente | as três de cima | quase sempre ninguém, sozinho |

Repare na segunda linha: **o volume não aparece nela**. Uma tabela de dez gigabytes publicada a cada minuto cria mais arquivos do que uma de dez terabytes publicada uma vez por dia. Essa é a primeira surpresa que vale levar para a sala.

```svg alt="Corrente de quatro caixas. Volume de 500 TB leva a 548 GB por dia. As cargas levam a 345.600 arquivos por dia. O tamanho médio de 1,6 MB leva a uma leitura 8 vezes mais lenta. A leitura e as pessoas levam ao gasto de 600 mil por mês" legenda="Leia de cima para baixo. À direita de cada caixa está a escolha que a move. A pressa de publicar entra no meio da corrente, e não no começo."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="10" y="10" width="224" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="122" y="32" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">volume</text><text x="122" y="52" font-size="15" text-anchor="middle" fill="#e6edf3">500 TB, +548 GB por dia</text><path d="M262 36L244 36" stroke="#94a3b8" stroke-width="2"/><polygon points="236,36 245,31 245,41" fill="#94a3b8"/><text x="268" y="32" font-size="15" text-anchor="start" fill="#a9b7c6">quanto tempo</text><text x="268" y="52" font-size="15" text-anchor="start" fill="#a9b7c6">guardar</text><path d="M122 62L122 78" stroke="#94a3b8" stroke-width="2"/><polygon points="122,86 117,77 127,77" fill="#94a3b8"/><rect x="10" y="86" width="224" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="122" y="108" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">arquivos</text><text x="122" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">345.600 por dia, 1,6 MB</text><path d="M262 112L244 112" stroke="#94a3b8" stroke-width="2"/><polygon points="236,112 245,107 245,117" fill="#94a3b8"/><text x="268" y="108" font-size="15" text-anchor="start" fill="#a9b7c6">de quanto em</text><text x="268" y="128" font-size="15" text-anchor="start" fill="#a9b7c6">quanto publicar</text><path d="M122 138L122 154" stroke="#94a3b8" stroke-width="2"/><polygon points="122,162 117,153 127,153" fill="#94a3b8"/><rect x="10" y="162" width="224" height="52" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="122" y="184" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">leitura</text><text x="122" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">até 8 vezes mais lenta</text><path d="M262 188L244 188" stroke="#94a3b8" stroke-width="2"/><polygon points="236,188 245,183 245,193" fill="#94a3b8"/><text x="268" y="184" font-size="15" text-anchor="start" fill="#a9b7c6">como arrumar</text><text x="268" y="204" font-size="15" text-anchor="start" fill="#a9b7c6">a tabela</text><path d="M122 214L122 230" stroke="#94a3b8" stroke-width="2"/><polygon points="122,238 117,229 127,229" fill="#94a3b8"/><rect x="10" y="238" width="224" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="122" y="260" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">gasto</text><text x="122" y="280" font-size="15" text-anchor="middle" fill="#e6edf3">600 mil por mês</text><path d="M262 264L244 264" stroke="#94a3b8" stroke-width="2"/><polygon points="236,264 245,259 245,269" fill="#94a3b8"/><text x="268" y="260" font-size="15" text-anchor="start" fill="#a9b7c6">máquina ligada</text><text x="268" y="280" font-size="15" text-anchor="start" fill="#a9b7c6">e gente</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M122 62V238"/></circle></svg>
```

A corrente também mostra onde uma pergunta rende. Perguntar "quantos terabytes?" informa a primeira caixa. Perguntar "de quanto em quanto tempo isto precisa estar atualizado?" informa as três de baixo.

## O que o artigo de 2021 prometia sobre dinheiro
O texto que deu nome à ideia lista quatro problemas da arquitetura anterior, com um lago e um armazém lado a lado: dados pouco confiáveis, dados velhos, pouco apoio à análise avançada e custo total. Sobre o último, o argumento é preciso. A empresa paga a carga contínua entre os dois e paga duas vezes a guarda do que foi copiado [@armbrust2021, seção 1].

Leia com atenção o que está escrito ali. O ganho anunciado vem de **eliminar uma cópia e a carga que a mantém**. Nada no argumento promete máquina mais barata, consulta mais curta ou time menor. Quem apresenta "lakehouse reduz custo" em uma entrevista precisa dizer qual cópia deixou de existir. Se a resposta for "nenhuma", o ganho não aconteceu.

Um estudo de caso alemão mostra a mesma troca pelo lado de quem opera. Jan Schneider e colegas entrevistaram uma pessoa arquiteta e uma engenheira de uma fábrica de grande porte que usava um lakehouse havia meses. Duas decisões foram justificadas por preço. As tabelas eram repetidas de propósito, porque guardar custa menos do que processar. E os trabalhos de fluxo não ficavam ligados: rodavam em intervalos, por exemplo uma vez por dia, porque ninguém precisava do dado antes [@schneider2024, p. 4 e 5]. São dois depoimentos de um só departamento, então servem como exemplo e não como medida. A direção coincide com a da Raízes: **gastar disco para poupar máquina, e gastar atraso para poupar máquina**.

## A média de 1,7 TB por produto não descreve produto nenhum
Divida 500 TB por 300 produtos e sai 1,7 TB. O número está certo e não serve para dimensionar nada.

Alexander van Renen e colegas publicaram a distribuição do tamanho das tabelas em toda a frota do Amazon Redshift. Somando as seis primeiras faixas da tabela deles, cerca de 76% das tabelas não vazias têm até um milhão de linhas. Só 1,8% passam de um bilhão [@vanrenen2024, p. 3701]. No mesmo período de um mês, 87% das tabelas não receberam nem perderam nenhuma linha [@vanrenen2024, p. 3702].

A frota é de um fornecedor só, e o artigo foi escrito por quem trabalha nele ou trabalhou. Ainda assim, a forma da distribuição ensina duas perguntas para o caso da Raízes, onde a média esconde as duas respostas:

- **Quais dez tabelas somam a maior parte dos 500 TB?** É nelas que o arranjo e a compressão valem o esforço.
- **Quantas tabelas mudam todo dia?** É nelas que nascem os arquivos.

As duas listas quase nunca são a mesma. Juntá-las em "trezentos produtos" faz a equipe tratar uma tabela de municípios, que muda uma vez por ano, com o mesmo rito da tabela de entregas.

## O que fica com as aulas vizinhas
- Como partir uma tabela e por que 8 a 16 MiB é um bom pedido estão em [aula:particao]. O formato por coluna está em [aula:colunar].
- O custo de um conjunto de dados isolado, com o intervalo ideal de atualização e a prova dele, está em [aula:custodados]. Classes de armazenamento estão em [aula:classearmaz].
- Mostrar ou cobrar o gasto de cada área está em [aula:showback]. O que fazer com horas poupadas está em [aula:casodados].
- Como dar faixa de erro a uma estimativa está em [aula:ordemgrandeza].
- A divisão dos quarenta e cinco minutos está em [aula:metodosd], e a abertura, em [aula:abrircaso].

O que sobra, e que nenhuma delas faz, é **a conta inteira de uma plataforma, dita em voz alta, por alguém que vai ser interrompido**.

# imagine
## O que as pilhas da viagem ensinam e o que escondem
A imagem acerta em cheio no ponto principal: antes de discutir a tesoura, olhe a altura da pilha. Ela também mostra por que a ideia errada aparece primeiro. O lanche é a despesa que todo mundo viu acontecer. A passagem foi paga em um clique, meses antes.

Ela engana em três pontos. Na viagem, as pilhas são separadas: comer menos não encarece o hotel. Em um lakehouse, as pilhas conversam. Cortar disco pode aumentar máquina, e cortar gente pode aumentar as duas.

A viagem também acabou. A conta dela é um retrato, e a do lakehouse é um filme: a pilha de hoje cresce em ritmos diferentes, e a menor pode ser a maior daqui a alguns anos. Mais adiante calculamos em quantos.

E falta uma pergunta que a imagem nem sugere. Na viagem, todo mundo sabe quem comeu. No lakehouse, quase um terço da conta de máquina não tem nome ao lado.

# preveja
## A porcentagem fala mais alto do que o dinheiro
Wagner não errou a conta. Ele escolheu a ação pelo 30%. Esse tropeço tem literatura própria, e ela não é unânime.

Em 1981, Amos Tversky e Daniel Kahneman mostraram que a mesma decisão muda quando o mesmo problema é apresentado de outro jeito [@tversky1981]. Em 1994, Dhruv Grewal e Howard Marmorstein testaram por que as pessoas pesquisam pouco o preço de bens caros. A explicação que os dados apoiaram lembra uma lei antiga da percepção: poupar uma quantia fixa parece valer menos quanto mais caro é o item [@grewal1994]. Trocando em miúdos, a mente pesa a economia **em relação** ao preço, mesmo quando o que vai para o bolso é o valor absoluto.

Ofer Azar levou a ideia para uma lanchonete de verdade. O complemento do pão custava sempre 20 centavos; o preço do pão variava entre 5 e 30. Se as pessoas pensassem em proporção, comprariam mais complemento quando o pão fosse caro. Não compraram. A diferença foi para o outro lado e não foi estatisticamente significativa. Quando ele repetiu a mesma situação como pergunta hipotética, o efeito voltou [@azar2011].

::: debate O viés some quando o dinheiro é de verdade?
**A leitura otimista** é a do próprio Azar: com dinheiro real, o raciocínio em proporção pode enfraquecer.

**A leitura prudente** nota que uma reunião de orçamento parece mais com a pergunta hipotética do que com o balcão. Wagner não paga os 55 mil nem recebe os 15. Ele responde a um cenário.

Os três resultados foram lidos no resumo. A ponte entre uma lanchonete e um orçamento de plataforma é desta aula.
:::

A defesa prática não depende de quem tem razão: **nunca diga uma porcentagem de corte sem dizer, na mesma frase, a pilha e o valor**. "Trinta por cento de cinquenta mil, quinze mil por mês."

## "Se os dados crescem 40%, a conta cresce 40%"
Antes de ler adiante, arrisque: os dados da Raízes crescem 40% em um ano e o resto não muda. Quanto cresce a conta?

A guarda vai de 50 para 70 mil. O total vai de 600 para 620 mil. São **3,3%**. A frase da reunião superestimou o efeito doze vezes, porque aplicou a taxa de uma pilha ao total das três.

O contrário também engana. Se a pressa de publicar triplicar, o volume quase não se mexe, e a pilha de máquina pode subir muito. O crescimento que importa quase nunca é o que está no gráfico de terabytes.

## "Em cinco anos, uns 1.500 terabytes"
Peça um palpite rápido para o volume da Raízes em cinco anos, a 40% ao ano. Muita gente soma 200 TB por ano e chega perto de 1.500. A conta dá 2.689.

Victor Stango e Jonathan Zinman dão nome a esse erro: tratar uma curva que se multiplica como se fosse uma reta. Nas famílias que eles estudaram, quem erra mais nessa direção poupa menos e toma mais empréstimos [@stango2009]. Lorenzo Ciccione e colegas pediram a 521 pessoas que continuassem gráficos. Retas foram continuadas com precisão. Curvas exponenciais com ruído foram subestimadas de forma consistente, e o erro diminuiu com escala logarítmica e com mais conhecimento de matemática [@ciccione2022]. Os dois foram lidos no resumo.

Junte essa previsão com a anterior e aparece uma dupla estranha. A mesma pessoa que exagera o efeito do crescimento **na conta de hoje** subestima o tamanho dele **daqui a cinco anos**. O remédio serve para as duas: diga em quantos anos o volume dobra. A 40% ao ano, são pouco mais de dois. "Dobra a cada dois anos" qualquer pessoa da sala consegue continuar sozinha.

## "Arquivo pequeno sai caro porque se paga por pedido"
Essa é uma explicação comum, e ela confunde o preço com o prejuízo. Vamos calcular na próxima parte: gravar 345.600 arquivos por dia custa 73 dólares por mês em pedidos. Ler uma vez os 126 milhões de arquivos de um ano custa 71. Em uma plataforma desse tamanho, isso some.

O arquivo pequeno cobra em outro lugar: na máquina que fica ligada esperando, no plano da consulta que precisa carregar milhões de nomes e na pessoa que passa a tarde investigando. **A linha da fatura que tem o nome do problema raramente é a linha que paga por ele.**

## "A consulta típica é a que devo acelerar"
Na frota do Redshift, metade das consultas leva até 0,1 segundo [@vanrenen2024, p. 3699]. As que passam de um minuto são menos de 1% do total e consomem cerca de 77% do tempo de execução somado [@vanrenen2024, p. 3696]. A soma das faixas é nossa.

A previsão que falha é a de que experiência e gasto moram na mesma consulta. A pessoa que abre o painel vive na mediana. A fatura vive na cauda. São duas listas de trabalho, com metas diferentes, e a entrevista fica mais clara quando você diz de qual está falando.

# rodar
## De 500 terabytes a 126 milhões de arquivos, em quatro linhas
Lúcia aceitou a ordem das pilhas. Agora ela quer ver a máquina por dentro: "quantos arquivos isso dá?". Wagner tem o volume e o crescimento da aula anterior, e precisa de mais três números. Ele os supõe em voz alta: três tabelas por produto, uma carga a cada quinze minutos e quatro escritores em paralelo. Todos inventados, e todos ditos como suposição.

```python rodar
TB_HOJE, CRESCE = 500, 0.40
TABELAS, CARGAS, ESCRITORES = 300 * 3, 96, 4
MIL_PUT, MIL_VIGIA = 0.007, 0.025  # dólares, São Paulo

gb_dia = TB_HOJE * 1000 * CRESCE / 365
arquivos_dia = TABELAS * CARGAS * ESCRITORES
print(f"chegam {gb_dia:.0f} GB por dia")
print(f"nascem {arquivos_dia:,} arquivos por dia")
print(f"tamanho médio: {gb_dia * 1000 / arquivos_dia:.1f} MB")

no_ano = arquivos_dia * 365
juntos = TB_HOJE * CRESCE * 1e6 / 512
print(f"em um ano: {no_ano / 1e6:.0f} milhões de arquivos")
print(f"os mesmos dados em 512 MB: {juntos:,.0f}")

gravar = arquivos_dia * 30 / 1000 * MIL_PUT
vigiar = no_ano / 1000 * MIL_VIGIA
print(f"gravar: {gravar:.0f} dólares por mês")
print(f"vigiar os do ano: {vigiar:,.0f} dólares por mês")
```

Percorra a corrente. O crescimento de 40% ao ano vira 200 TB, ou 548 GB por dia. As cargas criam 345.600 arquivos por dia, com 1,6 MB cada. Em um ano, 126 milhões. Os mesmos 200 TB em arquivos de 512 MB seriam 390.625. A diferença é de 323 vezes, e **nenhum byte a mais foi guardado**.

Duas ressalvas entram na mesma frase, para ninguém achar por você. O crescimento é líquido: se a plataforma também apaga ou reescreve dados, a gravação diária é maior do que 548 GB. E o cálculo supõe que as novecentas tabelas recebem carga o dia inteiro, o que a frota do Redshift sugere ser raro. Se só 13% mudarem, são 46 mil arquivos por dia, cada um com 12 MB. A suposição errada mudou o problema de tamanho. É por isso que ela precisa aparecer.

Os preços são da lista pública da Amazon para São Paulo, lida em 30 de dezembro de 2026: 0,007 dólar por mil gravações e, em um serviço gerenciado de tabelas, 0,025 dólar por mês para vigiar cada mil objetos [@awsprecos2026]. Veja o contraste: os pedidos somam 73 dólares, e a vigilância de um ano de arquivos soltos passa de três mil por mês. Juntar os arquivos nesse mesmo serviço custaria cerca de 114 dólares por mês, com 0,005 dólar por GB e 0,0028 por mil objetos. A conta de juntar é uma fração da conta de não juntar.

## O mesmo dado, lido de três jeitos
Quanto tempo se perde? Use o modelo medido por Dominik Durner, Viktor Leis e Thomas Neumann no S3: cada pedido espera cerca de 30 ms e depois leva 20 ms por MiB [@durner2023, seção 2.8]. Uma consulta precisa de 100 GB e faz 200 pedidos ao mesmo tempo.

```python rodar
ESPERA, POR_MIB, JUNTOS = 30, 20, 200  # ms, ms, pedidos


def segundos(gb, mb_por_pedido):
    pedidos = gb * 1000 / mb_por_pedido
    mib = mb_por_pedido * 1e6 / 2**20
    return pedidos * (ESPERA + POR_MIB * mib) / JUNTOS / 1000


grande = segundos(100, 16)
for nome, mb in (
    ("pedaços de 16 MB", 16),
    ("arquivos de 1,6 MB, inteiros", 1.6),
    ("1,6 MB, um oitavo das colunas", 0.2),
):
    s = segundos(100, mb)
    print(f"{nome}: {s:.0f} s, {s / grande:.1f} vezes")
```

```svg alt="Três barras com o tempo para ler os mesmos 100 GB: 10 segundos em pedaços de 16 MB, 19 segundos em arquivos de 1,6 MB lidos inteiros e 85 segundos quando a consulta usa um oitavo das colunas dos arquivos pequenos" legenda="Barras mais curtas são melhores. A última é a surpresa: escolher poucas colunas, que deveria ajudar, deixa cada pedido minúsculo. Modelo com 30 ms de espera e 20 ms por MiB, 200 pedidos ao mesmo tempo."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Tempo para ler os mesmos 100 GB</text><text x="14" y="60" font-size="15" text-anchor="start" fill="#a9b7c6">pedaços de 16 MB</text><rect x="14" y="68" width="37" height="22" rx="4" fill="#34d399"/><text x="59" y="85" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">10 s</text><text x="14" y="118" font-size="15" text-anchor="start" fill="#a9b7c6">arquivos de 1,6 MB, inteiros</text><rect x="14" y="126" width="70" height="22" rx="4" fill="#facc15"/><text x="92" y="143" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">19 s</text><text x="14" y="176" font-size="15" text-anchor="start" fill="#a9b7c6">1,6 MB, um oitavo das colunas</text><rect x="14" y="184" width="314" height="22" rx="4" fill="#fb8b8b"/><text x="336" y="201" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">85 s</text></svg>
```

A segunda linha decepciona quem esperava 323 vezes: ler arquivos de 1,6 MB inteiros demora 1,8 vez mais. A terceira é a que dói. Em um formato por coluna, a consulta pede só as colunas que usa. Se elas são um oitavo do arquivo, cada pedido traz 0,2 MB e quase todo o tempo é espera. São **8,1 vezes**.

O formato por coluna foi escolhido para ler menos. Com arquivos pequenos, o mesmo recurso multiplica os pedidos e desfaz parte do próprio ganho. Leve essa frase para a entrevista: ela mostra que você sabe onde duas boas ideias brigam.

::: limite O que este modelo deixa de fora
Ele não conta a leitura do rodapé de cada arquivo, que acrescenta pelo menos um pedido, nem o plano da consulta, nem pedidos lentos fora da curva. Também supõe que a máquina consegue manter 200 pedidos no ar e processar o que chega. O armazenamento aguenta: o pior caso faz 5,9 mil pedidos por segundo, e a documentação da Amazon fala em ao menos 11 mil leituras por segundo para cada partição de prefixo [@awss32026]. Os números de latência foram medidos em 2022, em uma região da Europa. Serve para comparar jeitos de guardar, e não para prometer segundos.
:::

## Três segundos, divididos antes de começar
Uma promessa de tela costuma ser curta. A equipe do Redshift relata que clientes com painéis ao vivo pedem, com frequência, 95% das respostas em menos de três segundos [@vanrenen2024, p. 3695]. O jeito de defender uma promessa assim é repartir o tempo antes de desenhar.

| Parte | Tempo | Quanto cabe nela |
|---|---|---|
| fila | 0,5 s | se a máquina já estiver ligada |
| plano da consulta | 0,5 s | se os metadados forem poucos ou já estiverem em memória |
| leitura | 1,0 s | cerca de 10 GB em pedaços de 16 MB; pouco mais de 1 GB em pedaços de 0,2 MB |
| cálculo e tela | 1,0 s | depende da consulta |

A divisão é uma proposta da aula. A terceira linha saiu do programa: 100 GB em 10,5 segundos dá 9,5 GB por segundo, e em 85 segundos dá 1,2.

Essa tabela responde à pergunta sobre volume melhor do que qualquer gráfico. **Os 500 TB não atrapalham os três segundos; o que atrapalha é uma consulta que não consegue descartar 499,99 deles.** Ler tudo, em uma máquina que receba 10 GB por segundo, levaria catorze horas. Ninguém precisa disso em uma tela, e um desenho que dependa disso está errado antes da primeira conta.

## Doze minutos de defesa, com as interrupções
Esta é uma conversa inventada, no trecho de aprofundamento de uma entrevista. Repare em como cada número chega acompanhado.

**Wagner:** "Tenho quatro contas: volume, arquivos, tempo e gasto. Começo pelo gasto, porque é o que o conselho perguntou. São 600 mil por mês: 330 de gente, 220 de máquina, 50 de disco. Os três são informados por vocês; o que eu supuser, aviso."

**Lúcia:** "Por que não começou pelo volume?"

**Wagner:** "Porque, se os 500 TB fossem 1.000, a conta subiria 50 mil, e o desenho seria o mesmo. Se a máquina dobrasse, subiria 220."

**Lúcia:** "E os arquivos?"

**Wagner:** "Aqui o volume não ajuda. Supondo três tabelas por produto, carga a cada quinze minutos e quatro escritores, nascem 345 mil arquivos por dia, de 1,6 mega. A suposição mais frágil é a de que todas mudam. Vocês sabem quantas mudam?"

**Lúcia:** "Umas cento e vinte."

**Wagner:** "Então são 46 mil arquivos por dia, de uns 12 megas. O problema ficou mais de sete vezes menor. Eu ainda juntaria os arquivos das tabelas mais lidas, uma vez por noite, e deixaria as outras quietas."

**Lúcia:** "Todas não?"

**Wagner:** "Não. Juntar gasta máquina, que é a pilha de 220. Só compensa onde alguém lê muito."

**Lúcia:** "Quanto demora a consulta da diretoria?"

**Wagner:** "Não sei, e não vou inventar. Sei o que ela pode demorar: para caber em três segundos, a leitura tem de ficar perto de um segundo, uns dez gigas. Se hoje ela percorre mais do que isso, o conserto é de arranjo, e não de máquina maior."

**Lúcia:** "E se eu cortar o time pela metade?"

**Wagner:** "A conta cai 165 no papel. Eu perguntaria quem passa a conferir as exceções dos trinta domínios. Se ninguém responder, o gasto mudou de lugar."

O que Wagner fez quatro vezes: disse o valor, disse de onde veio, disse qual suposição o derruba e pediu o dado. Quando Lúcia deu o dado, ele **refez a conta na frente dela** e mudou de recomendação. Esse foi o momento mais forte da conversa, e só existiu porque a suposição tinha sido dita.

## A folha que ficou na mesa
| Número | Valor | Origem | Se estiver errado por dois |
|---|---|---|---|
| gente | 330 mil | informado | muda a prioridade de tudo |
| máquina | 220 mil | informado | muda o tamanho do primeiro corte |
| disco | 50 mil | informado | nada muda neste ano |
| tabelas que mudam | 900, depois 120 | suposto, depois informado | muda se vale juntar arquivos |
| arquivos por dia | 345 mil, depois 46 mil | calculado | muda a rotina da noite |
| leitura que cabe em 1 s | 10 GB | modelo público | muda o arranjo da tabela |
| máquina sem dono | 70 mil | informado | muda se dá para cobrar |

Sete linhas. Cabem em um canto do quadro e respondem a quase tudo o que vem depois. Quem entrevista leva essa folha na memória, e não os terabytes.

# linhas
## Linha 1: cinquenta mil de disco escondem três multiplicações
"São 500 TB" pode querer dizer três coisas: o dado como a empresa o entende, o dado comprimido em uma cópia ou tudo o que está ocupando espaço hoje. A fatura cobra a terceira.

$$ \text{ocupado} = \underbrace{D}_{\text{dado bruto}} \times \underbrace{\frac{1}{c}}_{\text{compressão}} \times \underbrace{k}_{\text{cópias entre camadas}} \times \underbrace{(1 + w\,p)}_{\text{versões antigas}} $$

Aqui $w$ é a fração da tabela reescrita por dia e $p$ é o prazo, em dias, em que as versões antigas ficam guardadas. O último fator surpreende. Uma tabela que reescreve 10% de si por dia, com trinta dias de histórico, ocupa quatro vezes o próprio tamanho, se a tecnologia regrava o arquivo inteiro a cada mudança. O recurso de voltar no tempo, de [aula:viagem], tem preço, e ele é este.

Confira a ordem de grandeza com um preço público. Em São Paulo, 500 TB na classe padrão da Amazon custam cerca de 20 mil dólares por mês. Na Virgínia, 11 mil [@awsprecos2026]. O primeiro degrau de preço é 76% maior aqui. A pilha de 50 mil da Raízes é inventada e não tem moeda, então não a compare com esses valores. Use-os para o seu caso, e escreva a região ao lado do preço.

Antes de fechar a linha, confira a unidade. Três tropeços custam credibilidade:

- **Terabyte de mil ou de 1.024.** O preço por "GB" da Amazon usa blocos de 1.024: os degraus da lista mudam em 51.200 GB, que são 50 vezes 1.024. Em 500 TB, confundir os dois sistemas na escala inteira desvia 10%.
- **Bit ou byte.** Uma rede de 10 Gbit por segundo entrega 1,25 GB por segundo. Quem esquece o oito promete uma tela oito vezes mais rápida.
- **Estoque ou fluxo.** 500 TB é quanto existe. 548 GB por dia é quanto chega. O disco cobra o primeiro, e a máquina das cargas trabalha pelo segundo.

## Linha 2: 25% da máquina parada, de quantas horas?
"Desligar o que está parado corta 25% da computação." Lúcia pode perguntar se isso é possível. A conta de conferência leva um minuto.

Quem trabalha dez horas por dia, cinco dias por semana, usa a máquina em 50 das 168 horas. Se metade dos 220 mil for máquina de consulta que fica ligada direto, são 110 mil, e o teto do corte é $110 \times 118/168 = 77$ mil. Wagner prometeu 55, ou 71% do teto. É ambicioso e possível. Se a parte de consulta fosse um quarto do total, o teto seria 39 mil, e a promessa seria impossível. **O 25% depende de um número que não está na folha: que parte da máquina espera por gente.** Pergunte.

Há medida pública na mesma direção. Em 14 dias de operação do Snowflake, com cerca de 70 milhões de consultas, o uso médio de processador ficou perto de 51%, e o de memória, perto de 19% [@vuppalapati2020, seção 1 e 3]. O texto foi publicado em 2020, por gente da empresa e de universidades, e a média mistura clientes muito diferentes.

Falta a pergunta mais fina: **quanto tempo esperar antes de desligar?** Desligar logo poupa a folga e obriga a religar. Esperar muito paga por nada.

::: teorema Sem padrão nas folgas, o prazo do meio nunca é o melhor
Suponha que o intervalo entre uma consulta e a próxima seja exponencial com média $m$, isto é, que o tempo já esperado não diga nada sobre o que falta. A máquina ligada custa $a$ por minuto, e religar custa $r$, contando dinheiro e espera. Desligando após $\tau$ minutos parada, o custo esperado por folga é
$$ C(\tau) = a m + (r - a m)\, e^{-\tau/m} $$
Se $r < a m$, o melhor é desligar na hora. Se $r > a m$, o melhor é nunca desligar.
:::

::: demonstracao
O tempo pago em uma folga $G$ é $\min(G, \tau)$. Sua média é $\int_0^\tau \Pr[G > t]\,dt = \int_0^\tau e^{-t/m}\,dt = m(1 - e^{-\tau/m})$. A chance de religar é $\Pr[G > \tau] = e^{-\tau/m}$. Então $C(\tau) = a m (1 - e^{-\tau/m}) + r e^{-\tau/m}$, que é a expressão do enunciado. O fator $e^{-\tau/m}$ só diminui com $\tau$. Se $r - am$ é negativo, $C$ é mínimo em $\tau = 0$; se é positivo, quando $\tau \to \infty$.
:::

```python rodar
from math import exp
from random import Random

MEDIA = 10  # minutos entre o fim de uma consulta e a próxima


def simula(limite, sorteios=20_000):
    sorteio = Random(7)
    pago = religou = 0
    for _ in range(sorteios):
        folga = sorteio.expovariate(1 / MEDIA)
        pago += min(folga, limite)
        religou += folga > limite
    return pago / sorteios / MEDIA, religou / sorteios


for limite in (1, 5, 10, 30):
    conta = 1 - exp(-limite / MEDIA)
    pago, religou = simula(limite)
    print(
        f"desliga após {limite:>2} min: paga {conta:.0%} da folga"
        f" (simulado {pago:.0%}), religa em {religou:.0%}"
    )
```

O resultado parece contradizer a prática, em que quase todo produto oferece um prazo intermediário. A contradição está na hipótese. Folga de verdade tem padrão: é curta entre duas perguntas da mesma pessoa e longa quando ela vai embora. Quem já esperou dez minutos aprendeu algo. É esse aprendizado que torna o prazo do meio útil, e um exercício no fim da aula mostra o caso.

A equipe do banco de dados sem servidor da Microsoft mediu as pausas reais. Metade das folgas dura poucas horas, e só uma parcela desprezível dos bancos segue um padrão diário ou semanal rígido [@poppe2022, p. 1279]. Esperar um pouco antes de tirar os recursos evitou até metade das pausas inúteis [@poppe2022, p. 1280]. Quando ninguém conhece o futuro, há ainda uma regra com garantia de pior caso, explicada em [aula:classearmaz].

## Dobrar as máquinas quase não muda a conta, até o ponto em que muda
"Se está lento, ponho mais máquinas." Em um serviço cobrado por segundo, essa resposta é melhor do que parece, e tem limite.

::: teorema O preço da pressa
Uma consulta tem uma parte $s$ que não se divide, como o plano e a junção final, e uma parte $p$ que se divide entre $N$ máquinas. O tempo é $T(N) = s + p/N$ e o gasto, em segundos de máquina, é $N\,T(N) = p + N s$. Dobrar as máquinas acrescenta $N s$ ao gasto, e nada mais.
:::

::: demonstracao
$N(s + p/N) = Ns + p$. Com $2N$, o gasto é $2Ns + p$. A diferença é $Ns$.
:::

Faça a conta com $s = 1$ e $p = 100$ segundos. Uma máquina leva 101 segundos e gasta 101. Dez levam 11 e gastam 110: nove vezes mais rápido por 9% a mais. Cem levam 2 e gastam 200. O primeiro salto é quase de graça. O segundo quase dobra a conta para poupar nove segundos.

Leis e Kuschewski põem a mesma ideia no modelo deles. Se 90% do trabalho se divide, o ganho máximo é de dez vezes, por mais máquinas que se somem; com 95%, o gasto já sobe de forma visível conforme o conjunto cresce [@leis2021, seção 4.4].

Na entrevista, isso muda a ordem da conversa. **Primeiro reduza o que não se divide**, e o plano com milhões de arquivos mora aí. Depois escolha quantas máquinas. Quem faz o contrário paga $N$ vezes pela parte que não anda.

## Linha 3: 330 mil de gente, e a armadilha dos 2 mil por produto
Seiscentos mil por trezentos produtos dá 2 mil por produto. Lúcia vai perguntar: "então, se eu tirar cem produtos, economizo 200 mil?".

Não. Dois mil é o custo **médio**. O que some com um produto é o custo **marginal**: o disco dele, a máquina das cargas dele e nenhuma pessoa. Se disco e máquina fossem repartidos por igual, seriam 900 por produto. Como 87% das tabelas daquela frota estavam paradas, o mais provável é que os cem produtos menos usados economizem bem menos do que isso. A gente custa em degraus: onze pessoas para trezentos produtos, e onze para duzentos, até que alguém mude de trabalho.

A média volta a ser útil em outra pergunta, a de longo prazo: a plataforma consegue crescer em produtos sem crescer em pessoas? Se em um ano forem quatrocentos produtos com o mesmo time, o custo por produto cai de 2.000 para 1.725, mesmo com um terço a mais de disco e de máquina. A diferença entre média e margem está em [aula:unitario] e [aula:margemunit].

## Linha 4: comprimir custa quanto, afinal?
A resposta curta "reescrever 500 TB pode custar caro" merece uma conta, porque a intuição exagera aqui.

A economia é de 15 mil por mês, 180 mil em um ano. A plataforma inteira gasta 220 mil de máquina por mês, ou 7,3 mil por dia. Para a reescrita comer um ano de economia, ela teria de ocupar o equivalente a **vinte e cinco dias da máquina de toda a cooperativa**. É muito para percorrer cada byte uma vez. No serviço gerenciado da Amazon em São Paulo, processar 500 TB para juntar arquivos sai por 2,6 mil dólares, a 0,005 dólar por GB [@awsprecos2026]. Recomprimir com mais força custa mais do que juntar, e quanto mais só um teste diz.

Há uma parcela que quase todo mundo esquece. Durante o prazo de histórico, a cópia velha e a nova convivem. Com sete dias, são 350 TB a mais por uma semana: cerca de 8 mil, uma vez só, nos preços da Raízes.

Então por que a compressão não é a primeira ação? Porque rende 15 e a outra rende 55, porque compressão forte pode deixar a leitura mais lenta, e a leitura mora na pilha de 220, e porque um teste com uma amostra de cada tabela grande responde em um dia o que a reunião discutiria em um mês. É uma ação **adiada com motivo**, e não ruim. Os limites da compressão estão em [aula:custodados].

## Linha 5: nenhuma ação vale mais do que a pilha onde mora
Existe um teto que dispensa detalhe técnico.

::: teorema Teto de um corte
Se uma pilha é a fração $f$ do gasto total, uma ação que age só nela, por melhor que seja, reduz o total em no máximo $f$. Uma ação que corta a fração $q$ da pilha reduz o total em $f q$.
:::

::: demonstracao
O total é $T = fT + (1-f)T$. Depois do corte, é $fT(1-q) + (1-f)T = T(1 - fq)$. Como $q \le 1$, a redução $fq$ não passa de $f$.
:::

É quase uma obviedade, e muda reuniões. O disco é 8,3% do gasto da Raízes. Uma tecnologia mágica que levasse a guarda a zero pouparia menos do que desligar a máquina parada. Diante de qualquer proposta, faça primeiro esta pergunta: **se funcionar perfeitamente, quanto vale?** Se o teto for menor do que o corte de que você precisa, a proposta sai da mesa sem que ninguém precise discutir se ela funciona.

O teto supõe que as pilhas não conversam. Quando uma ação mexe em duas, some os dois efeitos antes de comparar.

## Que número perguntar primeiro
Você tem tempo para uma ou duas perguntas sobre a folha. Escolha pelo estrago que cada erro faria.

| Se este número estiver 30% errado | A conta muda | A ordem das ações muda? |
|---|---|---|
| disco | 15 mil | não |
| máquina | 66 mil | não: desligar continua à frente de comprimir |
| gente | 99 mil | não: a ação continua valendo horas |
| fração da máquina que dá para desligar | 16,5 mil | não sozinha; se cair de 25% para menos de 7%, sim |

A última coluna traz a parte boa: a **recomendação** é mais firme do que o **total**. Com a conta de máquina errada em 30% para baixo, desligar rende 38 mil e ainda ganha de 15. Diga isso. "O total pode estar errado em cem mil; a primeira ação continua a mesma." Poucas frases mostram tanta segurança com tanta dúvida à vista.

O limite de 7% sai de uma divisão: 15 mil sobre 220. Abaixo dele, comprimir passaria à frente. É a pergunta que vale fazer, e já sabíamos por outro caminho: que parte da máquina espera por gente? Como combinar vários erros em uma faixa só está em [aula:ordemgrandeza].

## Em que ano a ordem das ações vira
A pilha pequena de hoje cresce 40% ao ano. Em algum momento Wagner terá razão.

```python rodar
GUARDAR, MAQUINA, GENTE = 50, 220, 330  # mil por mês
CRESCE = 1.40

print("ano  guardar  parte do total  comprimir  desligar")
for ano in range(5):
    g = GUARDAR * CRESCE**ano
    parte = g / (g + MAQUINA + GENTE)
    print(f"{ano:>3}  {g:7.0f}  {parte:14.0%}  {0.30 * g:9.0f}  {0.25 * MAQUINA:8.0f}")
```

Com máquina e gente paradas, a guarda chega a 20% do gasto no terceiro ano. É o gatilho de revisão que a decisão da primeira passada já trazia, e agora ele tem data. No quarto ano, comprimir rende 58 mil e passa à frente de desligar. O volume, nessa hora, estará perto de 1.900 TB.

A suposição de que máquina e gente ficam paradas favorece a compressão. Se a máquina também crescer, a virada demora mais. Isso torna a frase segura: "não antes de quatro anos, a menos que o crescimento acelere". Uma decisão recusada com data de reabertura soa muito diferente de uma decisão recusada.

## A fronteira de publicação, medida em minutos
A história das duas tabelas em versões diferentes também tem conta. Quanto tempo, por dia, alguém pode ver a mistura?

::: teorema Janela de mistura
Durante uma carga de duração $W$, cada uma de $k$ tabelas troca de versão em um instante uniforme e independente. O tempo médio em que algumas já trocaram e outras não é
$$ E = W\,\frac{k-1}{k+1} $$
:::

::: demonstracao
Tome $W = 1$. A mistura vai da primeira troca, o mínimo, até a última, o máximo. O máximo de $k$ uniformes tem $\Pr[M \le x] = x^k$, então $E[M] = \int_0^1 (1 - x^k)\,dx = 1 - \frac{1}{k+1} = \frac{k}{k+1}$. Por simetria, o mínimo tem média $\frac{1}{k+1}$. A diferença é $\frac{k-1}{k+1}$, e a escala $W$ multiplica tudo.
:::

```svg alt="Linha do tempo de uma carga de 60 minutos com três tabelas. Cada tabela troca da versão 1 para a versão 2 em um momento diferente: aos 15, aos 30 e aos 45 minutos. Entre 15 e 45, quem lê vê a mistura. Com publicação conjunta, a troca acontece uma vez, aos 45" legenda="O trecho vermelho é o tempo em que os números não fecham. A última linha mostra o preço do conserto: a primeira tabela espera 30 minutos pela última."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="14" y="22" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">cada uma quando quer</text><rect x="165.0" y="34" width="138.0" height="106" fill="#3f2529" stroke="#fb8b8b" stroke-dasharray="5 4"/><text x="88" y="58" font-size="15" text-anchor="end" fill="#a9b7c6">safra</text><rect x="96.0" y="42" width="69" height="22" fill="#2b3f5c"/><rect x="165" y="42" width="207" height="22" fill="#34d399"/><text x="130" y="58" font-size="15" text-anchor="middle" fill="#e6edf3">v1</text><text x="268" y="58" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">v2</text><text x="88" y="90" font-size="15" text-anchor="end" fill="#a9b7c6">entregas</text><rect x="96.0" y="74" width="138" height="22" fill="#2b3f5c"/><rect x="234" y="74" width="138" height="22" fill="#34d399"/><text x="165" y="90" font-size="15" text-anchor="middle" fill="#e6edf3">v1</text><text x="303" y="90" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">v2</text><text x="88" y="122" font-size="15" text-anchor="end" fill="#a9b7c6">pesagem</text><rect x="96.0" y="106" width="207" height="22" fill="#2b3f5c"/><rect x="303" y="106" width="69" height="22" fill="#34d399"/><text x="200" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">v1</text><text x="338" y="122" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">v2</text><text x="234.0" y="160" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">mistura: 30 min</text><text x="14" y="190" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">as três de uma vez</text><text x="88" y="218" font-size="15" text-anchor="end" fill="#a9b7c6">junta</text><rect x="96.0" y="202" width="207" height="22" fill="#2b3f5c"/><rect x="303" y="202" width="69" height="22" fill="#34d399"/><text x="200" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">v1</text><text x="338" y="218" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">v2</text><text x="96.0" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="165.0" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="234.0" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="303.0" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">45</text><text x="372.0" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="234.0" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">min</text></svg>
```

Com três tabelas e uma hora de carga, são trinta minutos de mistura por dia. Parece pouco dividido por 24 horas: 2%. Só que ninguém abre o painel ao acaso. Se a carga roda das oito às nove e a diretoria abre às oito e meia, a chance não é 2%. **Conte leitores na janela, e não minutos no dia.**

```python rodar
from random import Random

JANELA = 60  # minutos entre o começo e o fim da carga


def misturado(tabelas, sorteios=20_000):
    sorteio = Random(3)
    soma = 0
    for _ in range(sorteios):
        t = [sorteio.uniform(0, JANELA) for _ in range(tabelas)]
        soma += max(t) - min(t)
    return soma / sorteios


for k in (2, 3, 6, 12):
    conta = JANELA * (k - 1) / (k + 1)
    print(
        f"{k:>2} tabelas: {misturado(k):.0f} min misturados,"
        f" conta {conta:.0f}; todas prontas com 2% de falha:"
        f" {0.98**k:.0%}"
    )
```

## O tamanho certo da fronteira
A última coluna do programa traz o outro lado. Publicar em conjunto quer dizer que a falha de uma segura todas. Com 2% de falha em cada tabela, duas publicam juntas em 96% dos dias; doze, em 78%. Mais de seis dias por mês com o número de ontem.

Uma fronteira pequena demais mistura versões. Uma grande demais atrasa todo mundo. O critério que propomos é este: desenhe um ponto para cada tabela e uma linha entre duas tabelas **quando existe uma soma, na mesma tela, que precisa bater entre elas**. Cada grupo ligado é uma fronteira. O resumo da safra e as entregas estão ligados, porque as toneladas precisam conferir. A tabela de municípios não está, porque nenhum total depende dela na mesma tela.

O método tem uma consequência prática. Se doze tabelas ficaram no mesmo grupo, procure a linha que sustenta a união. Muitas vezes é um único indicador, e publicá-lo já calculado junto com a tabela de origem parte o grupo em dois.

## Setenta mil sem dono: o que dá para afirmar assim mesmo
"Quem gasta mais?" A resposta honesta, com 32% sem etiqueta, é um intervalo.

```python rodar
MARCADO = {"safra": 80, "fretes": 50, "cooperados": 20}
SEM_DONO, TOTAL = 70, 220

for nome, valor in MARCADO.items():
    baixo, alto = valor / TOTAL, (valor + SEM_DONO) / TOTAL
    print(f"{nome}: entre {baixo:.0%} e {alto:.0%}")

ordem = sorted(MARCADO.values(), reverse=True)
folga = ordem[0] - ordem[1]
print(f"primeiro lugar certo só com sem dono abaixo de {folga}")
```

::: teorema Quando o primeiro lugar é certo
Sejam $x_1 \ge x_2 \ge \dots$ os gastos com etiqueta e $U$ o gasto sem etiqueta, que pode ser de qualquer um. O primeiro da lista é com certeza o maior se, e só se, $U < x_1 - x_2$.
:::

::: demonstracao
O pior caso para o primeiro é todo o $U$ pertencer ao segundo. Se $x_2 + U < x_1$, nem assim ele é alcançado, e os outros partem de mais baixo. Se $x_2 + U \ge x_1$, existe uma repartição em que o segundo empata ou passa.
:::

```svg alt="Três faixas horizontais. Safra vai de 36% a 68% do gasto de máquina, fretes de 23% a 55% e cooperados de 9% a 41%. As faixas se sobrepõem" legenda="A parte cheia é o gasto com etiqueta; a parte vazada é o que pode ser dela e ninguém sabe. Enquanto as faixas se cruzam, nenhuma ordem é certa."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">parte do gasto de máquina</text><text x="96" y="60" font-size="15" text-anchor="end" fill="#e6edf3">safra</text><rect x="104" y="40" width="144" height="28" fill="#6aaeff"/><rect x="248" y="40" width="128" height="28" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 4"/><text x="176.0" y="60" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">36%</text><text x="312.0" y="60" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">68%</text><text x="96" y="106" font-size="15" text-anchor="end" fill="#e6edf3">fretes</text><rect x="104" y="86" width="92" height="28" fill="#facc15"/><rect x="196" y="86" width="128" height="28" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="150.0" y="106" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">23%</text><text x="260.0" y="106" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">55%</text><text x="96" y="152" font-size="15" text-anchor="end" fill="#e6edf3">cooperados</text><rect x="104" y="132" width="36" height="28" fill="#c084fc"/><rect x="140" y="132" width="128" height="28" fill="none" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 4"/><text x="122.0" y="152" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">9%</text><text x="204.0" y="152" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">41%</text><rect x="104" y="184" width="16" height="14" fill="#94a3b8"/><text x="126" y="196" font-size="15" text-anchor="start" fill="#a9b7c6">com etiqueta</text><rect x="236" y="184" width="16" height="14" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3"/><text x="258" y="196" font-size="15" text-anchor="start" fill="#a9b7c6">pode ser dela</text></svg>
```

Na Raízes, a safra tem 30 mil de vantagem e há 70 mil soltos. Dizer "a safra é quem mais gasta" é um palpite razoável, e não um fato. Para virar fato, o sem dono teria de cair para menos de 30 mil, que são 14% do total.

Isso dá sentido ao limite de 20% combinado na primeira passada. Ele é um acordo da equipe, e não uma lei. A regra que sai do teorema é específica de cada conta: **etiquete até que nenhuma conclusão que você quer tirar possa ser desfeita pelo que falta**. Se a conversa é sobre quem é o maior, 14%. Se é sobre cobrar centavo por centavo, zero, e talvez não valha o trabalho.

# quebre
## "Sumiram 30 toneladas" é um defeito com nome antigo
O painel da Raízes mostrou 130 de um lado e 100 do outro, e cada tabela estava certa. Martin Kleppmann descreve a mesma anomalia com um exemplo bancário: a pessoa olha as duas contas no meio de uma transferência e vê cem dólares a menos no total. O nome é *read skew*, leitura torta, e ele avisa que o caso passageiro incomoda pouco, mas cópias de segurança e consultas analíticas longas não podem conviver com isso [@kleppmann2017, p. 237 e 238].

Bancos de dados resolvem o problema com uma foto única de todas as tabelas. Os formatos abertos nasceram com uma foto **por tabela**. O artigo do lakehouse reconhecia o limite em 2021 [@armbrust2021, seção 3.2], e uma comparação de 2023 o confirmou nos três formatos mais usados [@jain2023, seção 2.1].

O quadro mudou, e é aqui que muita resposta de entrevista envelhece. Tobias Götz, Daniel Ritter e Jana Giceva propuseram em 2025 uma camada que dá transações entre tabelas sem alterar o formato, com cerca de 2% a mais de tempo de gravação e 2,5% a mais de leitura nos testes deles [@gotz2025, resumo]. A documentação da Databricks de dezembro de 2026 já traz transações com várias tabelas. Há condições: as tabelas gravadas precisam ser gerenciadas pelo catálogo do produto e ter um modo específico de confirmação ligado [@databrickstx2026].

A resposta que não envelhece tem três partes. Diga a **exigência**: estas duas tabelas trocam juntas. Diga o **mecanismo que existe hoje** no produto da casa, com a data em que você conferiu. E diga o **plano se ele não existir**: gravar as versões novas ao lado e trocar uma única porta de leitura. O preço da porta continua o mesmo da primeira passada: quem lê a tabela direto ainda vê a mistura.

## Juntar arquivos ajuda, atrapalha ou não muda nada
Dois estudos recentes mediram a mesma manutenção e parecem discordar.

Anja Gruenheid e colegas rodaram um teste padrão de 1 TB em um conjunto de 16 máquinas. Alterar cerca de 3% dos dados deixou as consultas 1,53 vez mais lentas. Juntar os arquivos devolveu o tempo original [@gruenheid2025, seção 2].

Jannic Cutura e Subash Prakash juntaram os arquivos de 52 tabelas bem menores e mediram 104 vezes. A mediana foi de 0,97: a consulta típica ficou um pouco **mais lenta**. Contar linhas melhorou 1,19 vez. Somar a tabela inteira ficou em 0,46 da velocidade anterior, porque trezentos arquivos viraram um e o motor, que distribui trabalho por arquivo, perdeu o paralelismo [@cutura2026, seção III-H].

::: debate Quem tem razão?
**Os dois, em condições diferentes.** No primeiro, os arquivos novos se somavam a uma tabela grande, com muitos pedaços restantes para dividir entre as máquinas. No segundo, as tabelas somavam cerca de 15 GB antes de juntar, e algumas acabaram em um arquivo só.

**O primeiro grupo também achou o caso ruim.** Em outro teste do mesmo artigo, a melhor configuração foi não juntar nada, porque reescrever tabelas sem partição custava mais do que devolvia [@gruenheid2025, seção 6.3].

A leitura da aula: juntar arquivos troca pedidos por paralelismo. Vale onde a espera domina e ainda sobram pedaços para todas as máquinas. O segundo estudo é uma simulação com dados artificiais e ainda não o vimos repetido por outro grupo.
:::

Para a entrevista, isso vira uma frase curta: "eu juntaria as tabelas mais lidas e com muitos arquivos pequenos, e mediria antes e depois; não ligaria em todas".

## O que aconteceu quando uma empresa fez isso de verdade
O LinkedIn tinha 21 mil tabelas em um controle central. Antes da manutenção regular, 83% dos arquivos tinham menos de 128 MB. Escolher à mão quais tabelas juntar levou a 62% [@gruenheid2025, seção 7]. Juntar tudo, sempre, foi calculado e recusado: só as três mil tabelas de dados crus já consumiam, em média, 150 terabytes-hora de memória por dia [@gruenheid2025, seção 2].

A equipe criou um programa que ordena as tabelas por arquivos eliminados e custo de máquina. Tratando dez vezes menos tabelas do que a escolha manual, ele eliminou 7,44 milhões de arquivos, contra 6,59 milhões [@gruenheid2025, seção 7]. São 12% a mais, na conta dos autores. **Escolher bem rendeu mais do que fazer muito.**

Dois detalhes do relato valem tanto quanto o resultado. A previsão errou: em uma tarefa, o custo real ficou 19% acima do estimado, e a queda de arquivos havia sido superestimada em 28%. E, quando uma tabela saía da lista, os arquivos pequenos voltavam, em um gráfico de dentes de serra. A limpeza não é um projeto. É um gasto mensal, e precisa aparecer na pilha de máquina.

Quem conta a história construiu a ferramenta, os gráficos estão normalizados e o armazenamento era próprio, e não o de um provedor de nuvem. O princípio viaja bem. Os números, não.

## Quando a lista de arquivos pesa mais do que os arquivos
Antes de ler, o motor precisa saber o que ler. Com milhões de arquivos, essa lista vira um problema de dados por si só.

Paras Jain e colegas guardaram a mesma tabela em 1.000 e em até 200 mil arquivos de 10 MB. Em consultas que precisavam de pouquíssimos arquivos, o plano passou a ser o gargalo das tabelas grandes. Distribuir o plano por várias máquinas foi de 7 a 12 vezes melhor com 200 mil arquivos, e fazer tudo em uma máquina foi melhor nas tabelas pequenas [@jain2023, seção 3.4]. Os testes usaram versões de 2022, e as duas tecnologias mudaram desde então.

A equipe do BigQuery resolveu tratando o metadado como dado: guarda e consulta a lista com o mesmo motor distribuído, e relata uso com bilhões de objetos [@edara2021, p. 3083]. E quem criou o Delta Lake conta de onde veio a motivação: entre 2014 e 2016, cerca de metade dos chamados graves que chegavam ao suporte tinha a ver com o modo de guardar na nuvem, incluindo consultas que liam dezenas de milhares de objetos. Os próprios autores avisam que é uma lembrança, e não uma medida [@armbrust2020, p. 3411].

Os 126 milhões de arquivos da conta da Raízes não quebram o disco. Quebram o plano.

## Uma economia com dois números no mesmo texto
Em abril de 2026, a New Relic publicou o relato de uma migração de mais de mil conjuntos de dados para um formato aberto [@tahir2026]. É um caso útil, contado por quem o fez, e um ótimo exercício de leitura.

O subtítulo fala em cortar os custos de dados **em mais de 50%**. No começo do texto, a redução é de **35% a 52%** do gasto anual **com a plataforma de dados**. Mais adiante, os mesmos 35% a 52% são do gasto anual **com o fornecedor anterior**. São três frases e três contas. Se a plataforma nova também custa, zerar a fatura antiga não é zerar o gasto. E, se o fornecedor antigo era metade da plataforma, cortar 52% dele corta 26% do todo.

O texto não informa valores, nem o custo dos meses com os dois sistemas ligados, nem as horas da equipe. Isso não o torna falso. Torna impossível usá-lo como previsão. Diante de qualquer economia publicada, faça quatro perguntas: por cento **de quê**, **contra qual alternativa**, **incluindo a gente** e **em que mês**. Depois faça as mesmas quatro ao seu próprio slide.

## O preço por consulta e o piso que ninguém alcança
Viktor Leis e Maximilian Kuschewski fizeram a conta do mínimo. Uma máquina com rede de 100 Gbit por segundo lê 1 TB em cem segundos e custa 0,11 dólar por esse tempo. O serviço que cobra por dado lido pedia 5 dólares pela mesma leitura, quase cinquenta vezes mais [@leis2021, p. 1606].

O número impressiona e pede cuidado. Os 11 centavos são de um motor hipotético, que usa a máquina inteira, sem falha, sem fila, e desliga no segundo cem. Não inclui quem escreve esse motor. Os preços são de 2021. O valor do cálculo é outro: ele dá um **piso**. Se o seu custo está em cinco vezes o piso, há pouco a ganhar com técnica. Se está em quinhentas, há desperdício para procurar antes de negociar desconto.

Tapan Srivastava e Raul Castro Fernandez chegam por outro lado: a mesma consulta é barata em um modelo de preço e cara no outro, e dividir o trabalho entre os dois reduziu o custo de alguns conjuntos em até 56% [@srivastava2024, p. 3524]. No meio do ganho estava a taxa de tirar dados de um provedor, que chegou a 90% do custo de mover [@srivastava2024, p. 3532].

## O corte que devolve a conta em outra moeda
Desligar a máquina parada é a melhor ação da folha e também pode ser mal feita. Uma equipe que programa religar às oito, quando o primeiro painel abre às sete e meia, criou uma espera diária para quem chega cedo: em geral, quem abre a loja, a turma do campo, a recepção. São as pessoas com menos voz na reunião de orçamento.

Tornar esse custo visível é uma conta pequena. Quarenta pessoas esperando seis minutos, em 22 dias, são 88 horas por mês. Não é dinheiro que sai, e é tempo que alguém perdeu para que a planilha ficasse bonita. A pesquisa sobre o assunto aponta uma saída que não passa por escolher entre os dois: ligar um pouco antes, com base no histórico. Em uma proposta de 2026, tratar o prazo de resposta como meta e ajustar as máquinas a ele custou, em média, 26% menos do que a melhor alternativa de cada cenário [@markakis2026, resumo]. É um texto sem revisão por pares, testado com cargas geradas a partir de registros reais.

O corte de gente tem o mesmo formato e consequência maior. Duas pessoas a menos fecham a meta amanhã. As exceções passam a esperar, os domínios inventam atalhos e, meses depois, alguém calcula o custo de um dado errado sem ligar uma coisa à outra. **Todo corte tem uma pessoa do outro lado da conta. Diga quem é.**

## A conta também pode dizer que você não precisa disto
Três bibliotecas de um consórcio, fictício, têm 2 TB de dados, 10% de crescimento ao ano, três analistas e quarenta consultas por hora. Alguém propõe um lakehouse, porque é o que se usa.

Refaça a folha. Uma consulta que use um oitavo das colunas percorre 250 GB no pior caso, e uma máquina que leia 10 GB por segundo faz isso em 25 segundos. Com o dado arrumado por data, a consulta comum percorre 1% disso e termina em uma fração de segundo. Uma máquina alugada de 16 processadores custava 1,49 dólar por hora no estudo de Srivastava e Fernandez [@srivastava2024, p. 3532]. Ligada o mês inteiro, dá cerca de 1.090 dólares. Ligada no expediente, um terço disso. Não há equipe de plataforma na conta, porque ninguém precisaria dela.

O próprio estudo reforça a possibilidade: em cargas que mais leem do que calculam, trocar o serviço cobrado por dado lido por uma máquina comum com um banco analítico embutido reduziu a conta em até 55%. E avisa do limite, porque nem todas as consultas couberam na memória [@srivastava2024, p. 3533]. A distribuição da frota do Redshift aponta na mesma direção: tabela de até um milhão de linhas é o caso comum.

O que faria a resposta mudar não é o volume. É ter **vários motores** lendo o mesmo dado, **muitos escritores** ao mesmo tempo, **permissões diferentes** para cada pessoa ou uma consulta que não cabe em uma máquina. Se nenhum dos quatro existe, o lakehouse resolve problemas que o consórcio não tem e cobra pela solução, sobretudo em gente. Dizer "aqui eu não usaria" é uma das respostas mais fortes que uma pessoa sênior pode dar, e só convence com a folha na mão.

## Quando esta folha não serve
- **A plataforma ainda não existe.** Sem uso, as linhas de máquina e arquivos são palpites. Prefira um piloto medido a uma planilha com vírgula.
- **O problema é confiança.** Se dois painéis mostram números diferentes, a conta certa não conserta nada. Veja [aula:casepainel].
- **O gasto é pequeno.** Se a plataforma inteira custa menos do que duas pessoas, o tempo desta análise já é parte do problema.
- **A regra manda guardar.** Prazo legal e obrigação de apagar não entram em troca com preço. A conta começa depois deles.

# agora
::: exercicio Aquecimento: a pressa pela metade
A Raízes aceita publicar a cada trinta minutos, com um escritor por tabela em vez de quatro. As novecentas tabelas recebem carga. Quantos arquivos nascem por dia e de que tamanho? O que você perdeu em troca?
:::
::: solucao
São $900 \times 48 \times 1 = 43.200$ arquivos por dia, oito vezes menos. O tamanho médio é $548.000 / 43.200 = \text{12,7}$ MB. Duas perguntas ao negócio, e nenhuma linha de código, fizeram o que uma rotina noturna faria.

O preço: o dado pode ficar quinze minutos mais velho, e cada carga demora mais, porque um escritor faz o trabalho de quatro. Se alguma tabela grande não couber em trinta minutos com um escritor, ela mantém os quatro. A regra geral vale para a maioria, e as exceções têm nome.
:::

::: exercicio Os 5 mil que faltaram
A diretoria pediu 60 mil por mês. Desligar a máquina parada dá 55. Mostre como conseguir os outros 5 sem mexer em gente, e diga o que você verificaria antes de prometer.
:::
::: solucao
Comprimir tudo rende 15 mil. Para 5, um terço do volume chega: cerca de 170 TB. Se as dez maiores tabelas somarem isso, são dez trabalhos, e não novecentos.

Verificar antes: (1) o ganho de 30% em uma amostra **dessas** tabelas, porque a taxa muda com o conteúdo; (2) o tempo das consultas que as usam, antes e depois; (3) o prazo do histórico, porque durante ele as duas cópias ocupam espaço, e no primeiro mês a economia pode não aparecer.

A frase para a diretoria: "55 em trinta dias, e os 5 restantes em sessenta, depois de um teste de uma semana".
:::

::: exercicio Seis tabelas e uma diretoria pontual
Uma carga dura noventa minutos e troca seis tabelas em momentos quaisquer. O painel que as usa é aberto trinta vezes por hora nesse período. (a) Quantas aberturas mostram números misturados, em média? (b) Com publicação conjunta e 1% de falha por tabela, em quantos dias de um mês de trinta o painel mostra o dia anterior? (c) O que você escolhe?
:::
::: solucao
*(a)* A mistura dura $90 \times 5/7 = 64$ minutos. São $30 \times 64/60 = 32$ aberturas por dia.

*(b)* As seis passam em $\text{0,99}^6 = 94\%$ dos dias. Em trinta dias, 1,8 dia com o número anterior.

*(c)* Trinta e duas pessoas por dia vendo uma conta que não fecha, ou menos de dois dias por mês com um número antigo e datado. A publicação conjunta ganha se a tela mostra a data. Sem a data, o segundo caso também engana. Há uma terceira saída, que é perguntar por que a carga roda no horário da diretoria.
:::

::: exercicio Depois da campanha das etiquetas
Um mês depois, a conta de 220 mil mostra safra 95, fretes 70, cooperados 30 e 25 sem dono. Já dá para dizer que a safra é quem mais gasta?
:::
::: solucao
A vantagem é $95 - 70 = 25$, e o sem dono é 25. O teorema pede menos do que a vantagem, e aqui é igual: no pior caso, fretes empata. Dá para afirmar que **ninguém gasta mais do que a safra**. Não dá para afirmar que ela gasta mais do que todos.

O sem dono caiu para 11%, bem abaixo dos 20% combinados. O combinado autoriza começar a cobrar. A conclusão sobre o primeiro lugar pede um pouco mais. Cada afirmação tem o seu próprio limite.
:::

::: exercicio Conserte a fala
Reescreva em até três frases: "São muitos dados, uns 500 terabytes, crescendo rápido, então a gente vai precisar comprimir bastante, compactar os arquivos e colocar autoescala para otimizar custo."
:::
::: solucao
Uma versão: "Dos 600 mil por mês, 50 são disco; por isso eu não começo pela compressão, que renderia 15. Começo por desligar a máquina parada: 25% de 220, 55 mil, se ao menos metade dela esperar por gente, e isso eu preciso confirmar com vocês. Juntaria arquivos em umas 120 tabelas, as que mudam todo dia, e reabriria a compressão quando o disco passar de 20% do gasto."

O que mudou: cada ação ganhou uma pilha, um valor e uma condição. "Muitos", "rápido", "bastante" e "otimizar" saíram, porque nenhuma das quatro palavras pode ser conferida. Repare que a versão nova admite uma dúvida e soa mais segura.
:::

::: exercicio Quando o prazo do meio ganha
As folgas da máquina têm dois tipos: 90% duram 1 minuto, entre duas perguntas da mesma pessoa, e 10% duram 600, quando ela vai embora. A máquina ligada custa 1 por minuto, e religar custa 5. Calcule o custo médio por folga ao desligar na hora, ao desligar logo depois de 1 minuto e ao nunca desligar. Por que o teorema desta aula erraria aqui?
:::
::: solucao
- Na hora: religa sempre. Custo 5.
- Depois de 1 minuto: 90% das folgas custam 1 e não religam; 10% custam $1 + 5 = 6$. Média $\text{0,9} + \text{0,6} = \text{1,5}$.
- Nunca: $\text{0,9} \times 1 + \text{0,1} \times 600 = \text{60,9}$.

O prazo do meio é mais de três vezes melhor do que desligar na hora. A média das folgas é 60,9 minutos. Quem olhasse só a média e usasse o teorema veria $r = 5 < am = \text{60,9}$ e desligaria na hora, pagando 5.

O teorema supõe folgas sem memória. Aqui, passar de um minuto parado **revela** que a pessoa foi embora. A lição vai além desta conta: a média de uma mistura não descreve nenhum dos dois grupos. Peça a distribuição das folgas, e não a média.
:::

::: exercicio Generalize a fronteira
Mostre que, para tabelas que trocam em instantes uniformes e independentes, passar de $k$ para $k+1$ tabelas aumenta a janela média de mistura em $2W/((k+1)(k+2))$. O que isso diz sobre acrescentar uma tabela a um grupo de doze?
:::
::: solucao
$$ \frac{k}{k+2} - \frac{k-1}{k+1} = \frac{k(k+1) - (k-1)(k+2)}{(k+1)(k+2)} = \frac{2}{(k+1)(k+2)} $$

pois $(k-1)(k+2) = k^2 + k - 2$. Multiplique por $W$. $\blacksquare$

De duas para três tabelas, a janela de uma hora ganha 10 minutos. De doze para treze, ganha 40 segundos. O estrago da mistura acontece com as primeiras tabelas; daí em diante, quase toda a carga já está misturada. Já a chance de todas ficarem prontas cai na mesma proporção a cada tabela nova. Por isso grupos grandes devem ser **partidos**, e não deixados sem fronteira.
:::

::: exercicio Nível de qualificação: a economia de 30 que ninguém encontra
A distribuidora de pescados Maré Alta, fictícia, começou em março a desligar a máquina parada e a juntar arquivos toda noite. Em abril, cinco pessoas trouxeram papéis.

| Quem | O que o papel diz |
|---|---|
| Plataforma | A fatura de máquina caiu de 180 para 150 mil. "Economizamos 30." |
| Vendas | O volume processado caiu 10% em abril, como em todo abril, depois da Páscoa. |
| Finanças | A fatura de disco subiu de 40 para 52 mil. |
| Analistas | Quarenta pessoas esperam, em média, seis minutos pela primeira consulta do dia, em 22 dias. |
| Qualidade | Em três dos 22 dias úteis, o painel mostrou o dia anterior, porque uma das nove tabelas falhou. |

A diretora quer uma frase com o valor economizado. (a) Qual é a sua melhor estimativa? (b) O que os papéis não permitem dizer? (c) Que decisões você recomenda? Até uma página.
:::
::: solucao
**Há mais de uma resposta defensável.** Esta é uma.

*(a)* Se a máquina acompanha o volume, abril custaria $180 \times \text{0,9} = 162$ mil sem mudança nenhuma. A queda atribuível é de 12 mil, e não de 30. O disco subiu 12. **A melhor estimativa para o dinheiro de abril é perto de zero.** Além disso, os analistas gastaram $40 \times 6 \times 22 / 60 = 88$ horas de espera.

*(b)* Não sabemos se a máquina é proporcional ao volume: parte dela é fixa. Se só metade variar, abril custaria 171, e a economia seria 21. Não sabemos por que o disco subiu. A causa provável é o histórico, que guarda os arquivos antigos depois de cada junção, e nesse caso o aumento estaciona quando o prazo vence. E não sabemos quanto da máquina foi gasto juntando arquivos. As três respostas existem em registros da própria empresa.

*(c)* Manter o desligamento, que é reversível e tem ganho provável. Religar antes da primeira pessoa chegar, e medir a espera de novo. Limitar a junção às tabelas mais lidas e encurtar o prazo do histórico, se nenhuma regra impedir. Procurar qual das nove tabelas falhou nas três vezes: três falhas em 22 dias podem ter a mesma origem, e partir o grupo pode resolver mais do que refazer a carga.

A frase: "em abril, o saldo em dinheiro foi próximo de zero; esperamos entre 12 e 21 mil por mês quando o disco estabilizar, e confirmamos em junho".

**Critérios de correção.** Uma boa resposta (1) constrói o que teria acontecido sem a mudança, em vez de comparar antes e depois; (2) soma as duas faturas; (3) separa dinheiro de horas; (4) dá uma faixa e diz o que a estreitaria; (5) não culpa a equipe, que acertou a fatura e errou a pergunta. Perde pontos quem soma as 88 horas ao dinheiro sem avisar e quem recomenda desfazer tudo.

**Outra resposta defensável:** separar as duas mudanças. As duas juntas renderam de 12 a 21 mil de máquina, e a junção custou 12 de disco e uma parte da própria máquina, que ninguém mediu. Quem responde assim recomenda suspender a junção até medi-la, e está certo se nenhuma consulta melhorou com ela.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Em uma plataforma real, quais medidas simples preveem melhor o ganho de juntar os arquivos de uma tabela: número de arquivos, tamanho médio ou quantidade de leituras?

**Desenho.** Escolha sessenta tabelas de uma organização que autorize o estudo. Meça as três variáveis. Sorteie metade para juntar os arquivos e deixe a outra como está. Repita, por duas semanas, as mesmas consultas nas duas metades, em horários alternados.

**Medidas.** Mediana e percentil 95 do tempo de consulta; máquina gasta para juntar; dias até os arquivos pequenos voltarem.

**Análise.** Diferença entre os grupos, com intervalo, e uma regressão pequena com as três variáveis. Publique também as tabelas que pioraram.

**Ameaças à validade.** O cache esconde o efeito: limpe-o ou meça a primeira execução à parte. As tabelas de uma empresa se parecem entre si. Quem escolhe as consultas pode, sem querer, escolher as que melhoram. Registre o plano antes de medir.

## Na segunda-feira
Uma hora, sem pedir licença a ninguém:

1. Escreva as três pilhas do mês passado: disco, máquina e gente. Se não achar uma, essa é a primeira descoberta.
2. Liste as dez maiores tabelas e, ao lado, as dez com mais arquivos. Conte quantas aparecem nas duas listas.
3. Some o gasto de máquina sem etiqueta e compare com a distância entre o primeiro e o segundo lugar.
4. Ache uma tela com dois totais que deveriam bater. Descubra se as tabelas publicam juntas.
5. Escreva, ao lado de cada número, se ele foi informado, medido ou suposto.

# lembrar
## O que está firme e o que é aposta
**Firme**, porque se demonstra: o teto de um corte é o tamanho da pilha; o número de arquivos não depende do volume; a mistura de versões tem duração calculável; o primeiro lugar só é certo quando o sem dono é menor do que a vantagem.

**Medido, com limites conhecidos:** a espera por pedido no armazenamento de objetos; a concentração do tempo de execução em poucas consultas; a perda de velocidade com arquivos pequenos em tabelas grandes. Quase tudo isso foi medido por fornecedores ou com cargas artificiais.

**Aposta:** que o crescimento de 40% continua, que gente e máquina ficam paradas enquanto isso, que as horas poupadas viram trabalho útil. Diga essas três em voz alta. São as que a pessoa do outro lado vai cutucar.

## Um debate que continua: juntar sempre ou juntar quando compensa
Os fornecedores caminham para a manutenção automática, feita sem que a equipe decida. O argumento é bom: poucas empresas têm quem escolha tabelas à mão, e a escolha manual do LinkedIn rendeu menos do que a automática [@gruenheid2025, seção 7].

O contra-argumento também tem dado. Se a junção pode deixar mais lentas as somas da tabela inteira [@cutura2026, seção III-H], uma rotina que não conhece as consultas otimiza a contagem de arquivos e não o trabalho das pessoas. Cutura e Prakash propõem usar o tipo de consulta para decidir a prioridade.

A posição desta aula: automatize a execução e mantenha humana a pergunta "para quem isto ficou melhor?". Um contador de arquivos em queda é uma medida de esforço.

## Problemas em aberto
- **Transações entre tabelas sem prender a empresa a um catálogo.** A solução comercial exige o catálogo do fornecedor [@databrickstx2026], e Götz e colegas argumentam que isso pode trazer de volta a dependência que o formato aberto prometia evitar [@gotz2025, seção 1]. *Como investigar:* medir as duas abordagens com leitores de motores diferentes ao mesmo tempo. *Ameaça:* quem testa costuma ser autor de uma delas.
- **Prever quanto custa manter, e não só quanto se ganha.** O estimador do LinkedIn errou o custo em 19% e a queda de arquivos em 28% em uma tarefa relatada [@gruenheid2025, seção 7]. *Como investigar:* publicar pares de previsão e resultado de muitas tarefas, e não de uma.
- **Custo e tempo de lakehouse medidos no Brasil.** Encontramos duas teses próximas. Jaqueline Brito, na USP, reduziu em até 88% o tempo de junções que precisavam de poucas linhas, em um conjunto de 21 máquinas, e mostrou que percorrer tudo prejudica esse tipo de consulta [@brito2017]. Juan Ibanez, na UFMA, propôs um lakehouse para dados de vento e maré no Maranhão e avisa que a avaliação é qualitativa e precisa ser completada com medidas de latência e custo [@ibanez2026, p. 132]. Não encontramos, nesta busca, um estudo brasileiro com a conta inteira. *Como investigar:* três organizações, um ano de faturas, as três pilhas separadas.

## O que faria esta aula mudar de conselho
- Se um estudo com muitas empresas mostrasse que o disco passa de um terço do gasto em plataformas comuns, o volume voltaria para o começo da conversa.
- Se as transações entre tabelas virassem padrão em todos os motores, a fronteira deixaria de ser um desenho e passaria a ser uma linha de código. A pergunta "o que precisa bater?" continuaria sua.
- Se a máquina passasse a ligar e desligar em milissegundos, a segunda ação de Wagner desapareceria, e a pilha de gente ficaria ainda mais sozinha no topo.

## Para uma banca, em quatro frases
"O volume é de 500 TB e não decide nada este ano. O gasto está em gente e máquina, e o primeiro corte é a máquina parada, 55 mil por mês, com volta em minutos. Estas duas tabelas publicam juntas, porque a soma precisa bater. E há 70 mil sem dono: até lá, digo quem gasta em faixas, e não em ordem."
