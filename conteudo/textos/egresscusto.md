# ideia
## Uma seta tem quatro números
A primeira passada deu a cada seta do desenho um volume e um preço. Faltam dois números para decidir com ela.

::: definicao Movimento de dado, nesta aula
Um **movimento** é a passagem de bytes de um lugar para outro, por um caminho que alguém pode cobrar. Ele se descreve por quatro números: o **volume** por mês, o **preço** por GB em cada trecho do caminho, o **tempo** que leva e a **frequência** com que se repete. O custo do mês é a soma, trecho por trecho, de volume vezes preço.
:::

A palavra que muda tudo é *trecho*. Um byte que sai do banco, passa por uma porta de rede, troca de zona e vai para a internet é cobrado em cada pedaço que tiver tarifa. O desenho mostra uma seta. A fatura mostra três linhas, em nomes que não combinam com o desenho.

A cobrança de saída tem nome em inglês, *egress*, e a de entrada, *ingress*. A entrada em geral é gratuita. A segurança da saída, que decide **para onde** o dado pode ir, é outro assunto e está em [aula:egress]. Aqui a pergunta é quanto custa ir.

## Em 2003 alguém já tinha feito a conta
Jim Gray, da Microsoft Research, escreveu em 2003 um texto de seis páginas sobre a economia da computação distribuída. Ele pôs tudo na mesma moeda. Um dólar comprava, naquele ano, cerca de 1 GB enviado pela rede de longa distância, ou oito horas de processador, ou 1 GB de disco [@gray2003, p. 4]. A conclusão virou regra de ofício: **ponha a computação perto do dado** [@gray2003, p. 6].

A regra tem uma condição, que costuma ser esquecida. Gray calculou o ponto em que viajar compensa. Se a tarefa gasta dez mil instruções de processador para cada byte transportado, ou perto de um minuto de cálculo por MB, tanto faz. Acima disso, vale levar o dado até a máquina barata [@gray2003, p. 5]. Procurar sinais de vida extraterrestre em gravações de rádio compensava muito: meio MB de entrada para doze horas de cálculo. Copiar um arquivo grande não compensava nunca.

Refaça com os preços públicos de hoje. Um dólar paga 11 GB para a internet saindo da Virgínia e perto de 7 GB saindo de São Paulo [@precosrede]. A rede ficou dez vezes mais barata em mais de vinte anos. Para saber para onde a fronteira andou, falta o outro lado da conta: quanto o processador barateou no mesmo tempo. Se foi mais de dez vezes, hoje compensa mover *menos* do que em 2003. Gray avisou no fim do texto que a conta inteira dependia do preço da rede, que caía mais devagar que o resto da tecnologia [@gray2003, p. 6].

## A pergunta das fábricas, noventa anos antes
Quase um século antes de Gray, o economista alemão Alfred Weber fez a mesma pergunta sobre fábricas. Onde pôr uma usina: perto da mina ou perto de quem compra? O livro é de 1909. Ele propôs um número, o **índice de material**: o peso da matéria-prima que vem de um lugar certo, dividido pelo peso do produto.

A regra que sai dali cabe em uma linha. Se o índice não passa de 1, a fábrica fica junto de quem consome. Se a produção perde muito peso, ela é puxada para junto da mina e do combustível [@weber1909, introdução do tradutor]. Ninguém carrega pedra por mil quilômetros para jogar fora nove décimos no destino.

Troque peso por bytes. O índice de um programa é o que ele lê dividido pelo que ele entrega.

| Programa | Lê | Entrega | Índice | Onde fica melhor |
|---|---|---|---|---|
| relatório da Jardim Norte | 100 GB | 0,01 GB | 10.000 | junto dos arquivos |
| copiar um acervo | 100 GB | 100 GB | 1 | tanto faz para o transporte |
| gerar vídeo a partir de um texto | quase nada | 2 GB | perto de zero | junto de quem assiste |

A comparação é desta aula, e ela organiza a discussão melhor do que a palavra "gravidade". Um relatório é uma usina que perde peso: transforma cem gigabytes em uma página. Levar esse trabalho para longe dos arquivos é carregar minério.

A teoria de Weber também avisa onde a comparação para. Ele somou à conta do transporte o custo do trabalho, que pode puxar a fábrica para outro lugar, e a vantagem de ficar perto de outras fábricas. Na nuvem, os três existem: a taxa de rede, o preço da máquina e a companhia dos outros sistemas. E falta um que Weber não tinha. Minério transportado sai da mina. **Dado transportado continua na origem.** A cópia que chega é uma segunda versão, que alguém vai precisar manter certa.

## O dado pesa, e o peso tem preço
Cientistas da computação de Berkeley descrevem a mesma ideia com outra imagem. As nuvens cobram muito mais para o dado sair do que para entrar, e disso nasce uma **gravidade**: o trabalho vai para onde o dado está, porque trazer o dado até o trabalho custa caro. A tese de doutorado de Zhanghao Wu põe essa gravidade ao lado das interfaces proprietárias como as duas causas da prisão ao fornecedor [@wu2024, p. 1].

A imagem é boa e tem um defeito. Gravidade é lei da natureza. O preço de saída é uma decisão. A parte sobre o que dá errado volta a isso com números. O aprisionamento como um todo é assunto de [aula:lockin].

## Por que a saída é cobrada e a entrada não
Quem cobra tem três explicações, e elas não são iguais. A autoridade de concorrência do Reino Unido, a CMA, perguntou às três maiores nuvens durante a sua investigação e registrou as respostas [@cma2025, p. 342].

- A AWS disse que a rede é construída para a direção mais carregada, a de saída, e a conta segue essa direção.
- O Google disse que cobrar na entrada *e* na saída seria cobrar duas vezes, e que medir a saída é mais prático.
- A Microsoft disse que antes se cobravam as duas, e que a concorrência derrubou a entrada, porque entrada grátis atrai quem está chegando.

A CMA observou que os dois sentidos usam os mesmos equipamentos. Concluiu também que, feito o investimento, cada transferência a mais tem custo mínimo [@cma2025, p. 341-342].

Existe uma quarta explicação, que nenhuma empresa daria. A economia estuda há tempos o preço que o comprador não vê na hora de escolher. Xavier Gabaix e David Laibson o chamaram de atributo encoberto, e o exemplo deles é a tinta da impressora: a máquina é barata, e o cartucho não. O resultado mais incômodo é que o mercado não corrige isso sozinho. Mesmo com muita concorrência, nenhuma empresa ganha dinheiro avisando o cliente da outra [@gabaix2006]. Quem aprende a evitar o cartucho caro continua comprando a impressora barata.

O paralelo é desta aula. A entrada grátis e a máquina barata são a impressora. A saída é a tinta. O texto dos autores trata de consumidores, e uma empresa tem equipe para ler tabela. Ainda assim, a pergunta da primeira passada, "transferência de quê?", é a de quem descobriu o cartucho depois.

```svg alt="Um balcão de entrada com a palavra grátis e uma porta de saída com catraca e preço por GB; no meio, as caixas da empresa" legenda="O ponto amarelo entra sem pagar e para na catraca. A decisão de comprar é tomada na porta da esquerda; a conta chega pela da direita."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><rect x="110" y="40" width="180" height="150" rx="12" fill="#17202c" stroke="#64748b" stroke-width="3"/><text x="200" y="66" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">sua nuvem</text><rect x="136" y="84" width="38" height="36" rx="4" fill="#5b4a3a" stroke="#d8a15c" stroke-width="2"/><path d="M136 96h38" stroke="#d8a15c" stroke-width="2"/><rect x="182" y="84" width="38" height="36" rx="4" fill="#5b4a3a" stroke="#d8a15c" stroke-width="2"/><path d="M182 96h38" stroke="#d8a15c" stroke-width="2"/><rect x="228" y="84" width="38" height="36" rx="4" fill="#5b4a3a" stroke="#d8a15c" stroke-width="2"/><path d="M228 96h38" stroke="#d8a15c" stroke-width="2"/><rect x="158" y="128" width="38" height="36" rx="4" fill="#5b4a3a" stroke="#d8a15c" stroke-width="2"/><path d="M158 140h38" stroke="#d8a15c" stroke-width="2"/><rect x="204" y="128" width="38" height="36" rx="4" fill="#5b4a3a" stroke="#d8a15c" stroke-width="2"/><path d="M204 140h38" stroke="#d8a15c" stroke-width="2"/><rect x="103" y="160" width="14" height="28" fill="#0f1419"/><rect x="283" y="160" width="14" height="28" fill="#0f1419"/><path d="M20 174L93.0 174.0" fill="none" stroke="#34d399" stroke-width="3"/><path d="M104 174L93.0 181.1L93.0 166.9z" fill="#34d399"/><path d="M296 174L373.0 174.0" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M384 174L373.0 181.1L373.0 166.9z" fill="#fb8b8b"/><path d="M290 156V194M278 174h24" stroke="#fb8b8b" stroke-width="5"/><text x="54" y="150" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">entrada</text><text x="54" y="204" font-size="15" text-anchor="middle" fill="#34d399">grátis</text><text x="346" y="150" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">saída</text><text x="342" y="204" font-size="15" text-anchor="middle" fill="#fb8b8b">por GB</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M20 174H274"/></circle></svg>
```

## Quem vende rede também não cobra por distância
Por que a nuvem cobra o mesmo por GB para um vizinho e para o outro lado do mundo, quando os dois são "internet"? A pergunta é velha entre operadoras. Elas vendem trânsito em faixas: um preço para o tráfego local, outro para o distante.

Vytautas Valancius e colegas estudaram, em 2011, dados reais de três redes grandes para saber quantas faixas valem a pena. Mais faixas aproximam o preço do custo, e complicam a vida de quem vende e de quem compra. O resultado do resumo: **três ou quatro faixas já dão um lucro quase ótimo**, desde que sejam montadas olhando o custo *e* a procura [@valancius2011]. Separar só pelo custo do trajeto pode ser pior para quem vende.

Leia a tabela da Jardim Norte outra vez: entre zonas, entre regiões, NAT, internet. Quatro preços. A coincidência de número não prova nada, e a lógica ajuda. A tarifa que você vê foi desenhada para ser simples e lucrativa. Ela não é um mapa do custo. Por isso existem trechos caros que não são longos, e caminhos indiretos que saem mais baratos que o direto.

## O custo que não está em dólar
Mover também gasta tempo. Cem terabytes por uma ligação de 1 gigabit por segundo, cheia o tempo todo, levam mais de nove dias. Uma tese de doutorado da UFRJ, de 2012, tratou os gargalos de transferência como um dos problemas sem solução da ciência em nuvem, e lembrou que o envio da máquina de quem pesquisa até a nuvem, pela internet comum, podia inviabilizar o experimento [@oliveira2012, p. 7, 25].

E mover gasta **liberdade**, em um sentido preciso. Se tirar os dados custa três meses de orçamento, a ameaça de sair não assusta ninguém na mesa de negociação. O valor de poder ir embora existe mesmo para quem fica. O plano para sair de verdade está em [aula:saida].

## Vizinhas que dividem o assunto
**Custo de dados** soma guardar, transformar, ler e mover, e pergunta qual das quatro pesa. Está em [aula:custodados]. Esta aula abre só a quarta.

**Classe de armazenamento** cobra por ler do lugar frio. Está em [aula:classearmaz]. As duas taxas se somam: um arquivo frio que sai da região paga a leitura e o transporte.

**Rede de distribuição de conteúdo** guarda cópias perto de quem lê. Ela muda o preço e o caminho da seta para a internet, e aparece aqui como uma das saídas possíveis.

# imagine
## Onde a estrada ajuda
A imagem das duas estradas acerta no ponto que mais surpreende: o destino é o mesmo, e a placa decide a conta. Ela acerta também na frota. Um pedágio de centavos é invisível para quem passa uma vez e domina o orçamento de quem passa trinta vezes por dia.

## Onde ela engana
**Na estrada, você vê a cabine.** Na nuvem ninguém para o dado e pede moeda. O pedágio aparece um mês depois, somado, com outro nome.

**O pedágio cobra por carro.** A nuvem cobra por peso. Mandar o mesmo relatório compactado muda o preço da viagem. Nenhuma cabine dá desconto a quem dobra a roupa.

**A estrada custa igual na ida e na volta.** Na nuvem, não. Um exemplo real aparece adiante: o mesmo trecho custa sete vezes mais em um sentido.

**O caminho sem pedágio não é sempre o melhor.** Juntar tudo no mesmo quarteirão tira a tarifa e junta também o risco. Quem mora ao lado do trabalho perde a casa e o emprego no mesmo incêndio.

# preveja
## A internet leva a culpa porque tem o maior número
Quem olha a tabela da Jardim Norte aposta nas fotos. O número 9 é o maior, e a internet é a única seta que uma pessoa de fora consegue imaginar. Os dois sinais apontam para o lugar errado.

A pergunta que corrige a aposta é sobre a **ordem de grandeza do volume**, e não sobre o preço. Os preços da folha vão de 1 a 9: nove vezes. Os volumes vão de 400 a 3.000: sete vezes e meia. Nas nuvens reais, a faixa de preços continua estreita, e a de volumes vai de megabytes a petabytes. Quem não sabe o volume não sabe nada, por melhor que conheça a tabela.

## Preço dividido é preço esquecido
Há uma razão a mais para a linha passar despercebida, e ela foi testada. Vicki Morwitz, Eric Greenleaf e Eric Johnson compararam pessoas que viam um preço único com pessoas que viam o mesmo valor dividido em preço base e taxa. Segundo o resumo do estudo, quem via o preço dividido lembrava de um total **menor** e queria comprar mais [@morwitz1998].

Uma arquitetura de nuvem é um preço dividido em dezenas de partes. A proposta diz "máquina, 70". A taxa de rede, se alguém lembrar, vem no rodapé. A ata da Jardim Norte registrou exatamente isso.

O experimento é de 1998, com consumidores e compras pequenas. Ele não prova que uma equipe de arquitetura erra do mesmo jeito. Ele sugere um remédio barato: **apresente o total com a rede dentro**, em um número só, e deixe as partes para a segunda linha.

## Gente preparada também esqueceu
**A agência espacial.** Em 2020, a auditoria interna da NASA examinou o plano de levar para a nuvem o acervo de observação da Terra. O acervo já era aberto a qualquer pessoa. No centro de dados próprio, um download não custava nada a mais. Na nuvem, cada download passaria a ser cobrado da agência. Os modelos de custo tinham sido feitos sem dados reais de uso e de saída. Uma única missão poderia gerar cerca de 6 milhões de dólares por ano em saída, e o acervo, até 9 milhões [@nasaoig2020, p. 15-16].

**Os auditores.** Em fevereiro de 2025, a inspetoria do GAO, o órgão que audita o governo dos Estados Unidos, auditou o próprio GAO. A estimativa de custo de um sistema de 9,4 milhões de dólares não citava a taxa de saída, nem dizia que a tinha deixado de fora [@gaooig2025, p. 1-3].

O segundo caso tem uma virada. A taxa daquele sistema era de uns 480 dólares por ano, e o órgão inteiro tinha gastado 7.300 em doze meses [@gaooig2025, p. 1, 3]. O dinheiro era pequeno. A inspetoria não reclamou do valor: reclamou de ninguém ter **escrito** que era pequeno.

Guarde os dois juntos. O mesmo esquecimento custou milhões em um lugar e quase nada em outro. Só quem faz a conta sabe em qual dos dois está. E, às vezes, a conta cabe em uma frase: "estimamos a saída em 480 por ano e não vamos cuidar dela".

## Estime o volume antes de medir
"Não temos os volumes" é a resposta que encerra a conversa em muitas equipes. Quase sempre dá para chegar perto o bastante com três números que alguém sabe de cor.

| Seta | Conta de guardanapo | Estimativa |
|---|---|---|
| fotos para clientes | 20 mil visitas × 40 fotos × 500 KB | 400 GB |
| relatório | 100 GB de arquivos × 30 dias | 3.000 GB |
| banco e aplicação | 40 pedidos por segundo × 20 KB × 2,6 milhões de segundos | 2.080 GB |

Os números são inventados e reproduzem a folha da loja. A segunda linha é a que revela o segredo. O relatório lê os mesmos 100 GB **todo dia**. Quem conhece o tamanho do acervo pensa em 100. A frequência multiplica por trinta.

Quanta precisão é preciso? Suponha que cada estimativa possa estar errada por duas vezes, para cima ou para baixo. O relatório custaria entre 75 e 300. As fotos, entre 18 e 72. As faixas não se encostam: a ordem está decidida, e medir melhor não a mudaria. Banco e cópia, com 10 a 40 e 9 a 36, se misturam. Se a decisão fosse entre esses dois, aí sim seria preciso medir.

Essa é a utilidade de uma estimativa grosseira. Ela não substitui a medição. Ela diz **qual medição vale o trabalho**.

## Três previsões que falham
**"Está tudo na mesma região, então é de graça."** Entre zonas há tarifa, e ela é cobrada nos dois lados da conversa.

**"Vai comprimido, então não importa."** Importa menos. Falta saber quanto menos.

**"O serviço é gerenciado, a rede é problema deles."** A rede entre os seus programas e o serviço continua na sua conta, salvo quando a página do serviço diz o contrário.

# rodar
## O byte que atravessa a rua dez vezes
A conversa da Jardim Norte achou uma seta escondida. Há um tipo de arquitetura em que a mesma mensagem passa por muitas setas, e nenhuma delas aparece no desenho.

Pense em uma fila de mensagens espalhada em três zonas, para aguentar a queda de uma. É o desenho comum do Kafka, um programa muito usado para isso. Cada mensagem tem uma máquina **líder**, que a recebe, e duas máquinas que guardam cópias nas outras zonas. Acompanhe um GB.

1. **Quem escreve** está em uma zona qualquer, e a líder, em outra qualquer. A chance de estarem em zonas diferentes é de 2 em 3. Em média, 0,67 GB atravessa.
2. **As cópias** vão para as duas outras zonas. São mais 2 GB.
3. **Quem lê** também está em zona qualquer. Mais 0,67 GB por grupo de leitura.

Somando, cada GB escrito vira 3,33 GB entre zonas, com um grupo de leitura. Na lista pública da AWS, o tráfego entre zonas custa 0,01 dólar por GB de cada lado, ou 0,02 por GB que atravessa [@precosrede]. O GB da mensagem paga 0,067 de rede. É quase o preço de mandá-lo para a internet, sem que ele tenha saído do bairro.

Com dois grupos de leitura, a conta vai a 4 GB e a 0,08. A cada painel novo ligado na fila, o custo de rede sobe, e o projeto do painel não fica sabendo.

O número bate com uma medição publicada. Em um teste de duas horas, com a mesma carga, duas montagens de Kafka gastaram 6 dólares em rede entre zonas. Na montagem com discos, isso era um sexto do total. Na montagem que manda o histórico para o armazenamento barato, era **metade** [@merli2025, p. 11]. Repare: quem barateou o disco descobriu a rede. A comparação foi feita pela empresa que vende o concorrente do Kafka, e ela escolheu a carga. A estrutura do custo é a que se calcula à mão.

```svg alt="Três zonas lado a lado. Quem escreve está na zona A e manda para a líder na zona B; a líder manda cópias para A e C; quem lê está na zona C. Cada travessia de fronteira está em vermelho" legenda="Conte as setas que cruzam as linhas tracejadas. Um GB escrito atravessa zonas mais de três vezes, em média, antes de alguém usá-lo."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="68" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">zona A</text><text x="200" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">zona B</text><text x="332" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">zona C</text><path d="M134 12V252" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="6 6"/><path d="M266 12V252" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="6 6"/><rect x="16" y="44" width="104" height="44" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="68.0" y="71.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">escreve</text><rect x="148" y="116" width="104" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200.0" y="145.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">líder</text><rect x="16" y="196" width="104" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="68.0" y="223.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">cópia</text><rect x="280" y="196" width="104" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="332.0" y="223.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">cópia</text><rect x="280" y="44" width="104" height="44" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="332.0" y="71.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">lê</text><path d="M120 76L143.4 107.2" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M150 116L137.7 111.5L149.1 102.9z" fill="#fb8b8b"/><path d="M148 156L119.4 187.8" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M112 196L114.1 183.1L124.6 192.6z" fill="#fb8b8b"/><path d="M252 156L282.4 188.0" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M290 196L277.3 192.9L287.6 183.1z" fill="#fb8b8b"/><path d="M250 116L274.2 91.8" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M282 84L279.2 96.8L269.2 86.8z" fill="#fb8b8b"/><text x="200" y="82" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">0,67</text><text x="200" y="102" font-size="15" text-anchor="middle" fill="#a9b7c6">cada ponta</text><text x="200" y="206" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">1 + 1</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">cópias</text><text x="200" y="276" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">1 GB escrito, 3,33 GB cruzados</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M112 66L160 122L110 200"/></circle></svg>
```

A saída tem três graus. Ler da cópia que está na própria zona tira o terceiro item. Fazer quem escreve procurar uma máquina na própria zona tira o primeiro. Os 2 GB das cópias ficam: são o preço de sobreviver.

## O programa tagarela
A seta entre banco e aplicação custa 20 e protege a loja. Dá para baixá-la sem perder a proteção? Olhe para o que passa nela.

São 40 pedidos por segundo, com 20 KB cada um. A tela do catálogo mostra nome, preço e foto. O banco devolve cinquenta campos, com descrição longa, histórico e notas internas, e a aplicação joga fora quarenta e sete. Pedindo só os três campos, a resposta cai para 2 KB. O volume vai de 2.080 para 208 GB, e a conta, de 20 para 2.

A mudança não mexe em zona, rota nem contrato. Ela mexe em uma consulta. E melhora outra coisa: a resposta chega antes.

Procure o tagarela em três lugares: consultas que pedem todas as colunas, listas que buscam cada item em uma chamada separada, e verificações de saúde que trazem um relatório inteiro a cada segundo. Nenhum aparece no desenho, porque o desenho mostra *que* as peças conversam, e não *quanto*. O volume na seta denuncia os três.

## Uma peça de cada vez, tudo piora
A primeira passada recusou levar o relatório para a região barata, porque os arquivos ficariam para trás. E se tudo fosse junto? A pergunta parece fácil de testar: mude uma peça por vez e veja se melhora.

O programa abaixo faz isso com cinco peças. O site fica onde está. As outras quatro podem ir para a região barata. O tráfego entre regiões custa 2 centavos, como na folha. Os volumes e os preços de máquina são inventados.

```python rodar
from itertools import product

aqui = {"arquivos": 60, "relatório": 100, "modelo": 200, "painel": 40, "site": 80}
la = {"arquivos": 55, "relatório": 70, "modelo": 190, "painel": 40}
gigas = {
    ("arquivos", "relatório"): 3000,
    ("arquivos", "modelo"): 1000,
    ("modelo", "relatório"): 200,
    ("relatório", "painel"): 50,
    ("arquivos", "site"): 400,
}


def conta(longe):
    maquina = sum(la[p] if p in longe else aqui[p] for p in aqui)
    rede = sum(g * 2 for (a, b), g in gigas.items() if (a in longe) != (b in longe)) / 100
    return maquina + rede


print("tudo aqui:", conta(set()))
for peca in la:
    print("só", peca, "lá:", conta({peca}))
nomes = list(la)
opcoes = [
    {n for n, vai in zip(nomes, escolha) if vai} for escolha in product([0, 1], repeat=len(nomes))
]
melhor = min(opcoes, key=conta)
print("melhor grupo:", ", ".join(sorted(melhor)))
print("conta:", conta(melhor))
```

Leia a saída com atenção. **Cada mudança sozinha aumenta a conta.** As quatro juntas a diminuem em 37. Quem testa peça por peça conclui, com dados, que o melhor é não mexer em nada. O erro não está nos dados. Está em testar uma peça de um grupo que conversa muito entre si.

Essa é a gravidade do dado em forma de conta. O grupo só se solta inteiro. E explica uma cena comum: três times fazem três estudos honestos, os três concluem "não compensa", e a soma dos três estaria errada.

O número esconde o que falta. A mudança tem um custo de uma vez, que é transportar o acervo, testar e manter os dois lados por um tempo. Com 37 por mês de ganho, seis meses de duas estruturas a 480 levariam anos para se pagar. O custo de manter dois mundos está em [aula:dualrun].

## O mesmo trecho, dois preços
Nas folhas de exercício, o preço entre duas regiões é um só. Na vida real, ele depende do sentido. Estes são os preços da AWS, em dólar por GB, na publicação de 16 de dezembro de 2026 [@precosrede]:

| De | Para | Por GB |
|---|---|---|
| Virgínia | São Paulo | 0,02 |
| São Paulo | Virgínia | 0,138 |
| Virgínia | internet, primeira faixa | 0,09 |
| São Paulo | internet, primeira faixa | 0,15 |
| Virgínia | NAT, por GB processado | 0,045 |
| São Paulo | NAT, por GB processado | 0,093 |
| qualquer das duas | outra zona, de cada lado | 0,01 |

A primeira linha e a segunda usam o mesmo caminho. Uma custa sete vezes a outra. As duas do NAT vêm da lista de preços do EC2, lida no mesmo dia [@precosnat].

O efeito sobre o desenho é grande. Uma empresa brasileira que guarda tudo em São Paulo e manda uma cópia de segurança para a Virgínia paga 138 por TB. Uma empresa americana que faz o contrário paga 20. O padrão de arquitetura é o mesmo, o guia em inglês é o mesmo, e a conta não é.

E o relatório da Jardim Norte? Refeito com preços reais, os 3.000 GB pelo NAT custam 135 na Virgínia e 279 em São Paulo. **O erro de rota é duas vezes mais caro aqui.**

## Quanto tempo leva a viagem
Preço por GB não diz nada sobre pressa. Uma ligação de 1 gigabit por segundo entrega, na prática, uns 80% disso, um número redondo que esta aula adota. O tempo para levar um volume é:

| Volume | A 1 gigabit por segundo | A 10 gigabits por segundo |
|---|---|---|
| 1 TB | perto de 3 horas | 17 minutos |
| 10 TB | 1 dia | perto de 3 horas |
| 100 TB | 11 dias e meio | pouco mais de 1 dia |

Três decisões mudam com a tabela.

**A cópia de segurança.** Se a cópia de 10 TB está em outra região, trazê-la de volta leva um dia, mesmo com tudo dando certo. Se a empresa prometeu voltar em quatro horas, a cópia existe e a promessa é falsa. O assunto continua em [aula:classesdr].

**A mudança de casa.** Durante os onze dias de transporte, o dado de origem continua mudando. A segunda viagem leva o que mudou na primeira. Planeje pelo menos duas.

**A saída de emergência.** Um contrato que dá trinta dias para retirar 1 PB por uma ligação de 1 gigabit pede o impossível: seriam uns quatro meses. O prazo de saída do contrato se confere com esta conta, e não com o jurídico sozinho.

## Antes de tirar, descubra de onde vem
A linha "transferência de dados" é uma soma. Separá-la segue uma ordem, e cada passo elimina suspeitos.

1. **Separe por tipo de uso.** A fatura detalhada distingue internet, região, zona e NAT. Quatro números já mudam a conversa.
2. **Ache o par.** O registro de fluxo da rede diz quem falou com quem e quantos bytes. Some por par e ordene.
3. **Dê nome aos dois lados.** Endereço não tem dono. O trabalho de ligar endereço a sistema é o de [aula:alocar].
4. **Pergunte quem escolheu.** Cópia em outra região: alguém escolheu. NAT: quase nunca.
5. **Teste uma hora.** Se o tráfego do relatório some quando o relatório para, a suspeita virou prova.

O passo 5 costuma ser pulado. Uma correlação entre dois gráficos convence uma reunião. Desligar por uma hora, com aviso, convence a fatura.

# linhas
## Linhas 1 e 2: o preço zero é uma escolha de lugar
"Dentro da mesma zona, não há cobrança." É a única linha gratuita da folha, e por isso ela atrai. Colocar tudo na mesma zona zera a tarifa entre peças. O que se compra com a tarifa é a independência entre falhas, e a linha 6 volta a isso.

Há um detalhe de implementação que muda contas grandes. Na AWS, o endereço usado conta. Duas máquinas na mesma zona que se chamam pelo endereço *público* podem pagar como se estivessem longe. Procure na página do serviço que tipo de endereço a tarifa zero exige. Na página de preços do EC2, o tráfego por endereço público ou elástico é cobrado a 0,01 por GB em cada sentido [@ec2precos]. É a tarifa de quem está em outra zona, paga por quem está ao lado.

## Linha 3: para a internet, há três jeitos de pagar menos
As fotos custam 36. Existem três caminhos, e cada um tem uma conta própria.

**Mandar menos bytes.** Seja $p$ o preço por GB, $q$ quantas vezes o arquivo encolhe e $c$ o custo de processar um GB para encolhê-lo. Comprimir compensa quando

$$ p\left(1 - \frac{1}{q}\right) > c $$

Com $p = 0{,}09$ e $q = 4$, o lado esquerdo é 0,0675 por GB. Um GB de texto se comprime por muito menos que isso. Uma foto já comprimida tem $q$ perto de 1, e o lado esquerdo vai a zero: comprimir de novo gasta processador e não poupa nada. Para as fotos da loja, o ganho vem de mandar o **tamanho certo** para a tela, que é outra coisa.

**Mandar uma vez e repetir de perto.** Uma rede de distribuição guarda cópias. Se uma fração $h$ dos pedidos é atendida pela cópia, só $1-h$ volta à origem. O ganho depende do preço da rede de distribuição, que também cobra por GB entregue. Compare os dois preços antes de contar o $h$.

**Mandar só o que foi pedido.** Um relatório que baixa a tabela inteira para somar uma coluna move mil vezes o necessário. Gray chamou isso de levar o filtro até o dado [@gray2003, p. 6]. É a economia maior e a mais barata, e pertence ao assunto de [aula:custodados].

## Linha 4: copiar ou ler de longe?
A cópia em outra região existe por segurança. A mesma pergunta aparece com outro motivo: um time lá longe precisa do dado. É melhor manter uma cópia perto dele, ou deixá-lo ler de longe?

::: teorema Quando a cópia compensa
Um conjunto de $D$ GB fica na região A. Um time na região B lê o conjunto inteiro $r$ vezes por mês. A cada mês, uma fração $u$ do conjunto muda. Transportar de A para B custa $p$ por GB, e guardar em B custa $g$ por GB e por mês. Manter uma cópia em B é mais barato do que ler de longe se, e somente se,
$$ r > u + \frac{g}{p} $$
:::

::: demonstracao
Ler de longe custa $D\,r\,p$ por mês. Manter a cópia custa a atualização, $D\,u\,p$, mais a guarda, $D\,g$. A leitura local não paga transporte. A cópia ganha quando $u\,p + g < r\,p$. Divida por $p > 0$.
:::

Agora os preços reais, com guarda a 0,023 por GB na Virgínia [@s3precos] e os transportes da tabela anterior.

| Sentido | $g/p$ | A cópia compensa quando se lê, por mês, mais que |
|---|---|---|
| Dublin para Virgínia, a 0,02 | 1,15 | a parte que mudou, mais 1,15 vez |
| São Paulo para Virgínia, a 0,138 | 0,17 | a parte que mudou, mais 0,17 vez |

Saindo de São Paulo, uma leitura completa a cada seis meses já paga a cópia. O transporte caro empurra o desenho para **mais cópias**, e mais cópias trazem outro custo, o de mantê-las iguais. Quem decide só pela rede espalha versões do mesmo dado pela empresa.

O preço também manda na **árvore** de cópias. Mande o mesmo arquivo de São Paulo para três regiões dos Estados Unidos: Virgínia, Ohio e Oregon.

- Direto para as três: $3 \times 0{,}138 = 0{,}414$ por GB.
- Para a Virgínia, e de lá para as outras duas: $0{,}138 + 0{,}01 + 0{,}02 = 0{,}168$ por GB.

São 59% a menos, com os mesmos arquivos nos mesmos lugares. A regra é atravessar o trecho caro **uma vez**. Pesquisadores de Berkeley transformaram isso em um planejador para muitas regiões e nuvens, e registram diferenças de até 23 vezes entre pares de regiões [@wooders2024, p. 283]. Sem prazo, achar a árvore mais barata com paradas livres é um problema clássico e intratável no caso geral; na prática há boas aproximações [@wooders2024, p. 284].

```svg alt="À esquerda, três setas grossas saem de São Paulo para três regiões, somando 0,414. À direita, uma seta grossa vai de São Paulo à Virgínia e duas finas saem dali, somando 0,168" legenda="A grossura é o preço por GB. Os dois desenhos entregam as mesmas três cópias. O da direita atravessa o trecho caro uma vez só."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M200 16V262" fill="none" stroke="#334155" stroke-width="2"/><rect x="14" y="18" width="104" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="66.0" y="41.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">São Paulo</text><rect x="270" y="18" width="112" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="326.0" y="41.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">São Paulo</text><rect x="90" y="82" width="96" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="138.0" y="105.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Virgínia</text><rect x="90" y="134" width="96" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="138.0" y="157.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Ohio</text><rect x="90" y="186" width="96" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="138.0" y="209.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Oregon</text><path d="M34 54V204" fill="none" stroke="#fb8b8b" stroke-width="7"/><path d="M34 100L75.0 100.0" fill="none" stroke="#fb8b8b" stroke-width="7"/><path d="M90 100L75.0 109.9L75.0 90.1z" fill="#fb8b8b"/><path d="M34 152L75.0 152.0" fill="none" stroke="#fb8b8b" stroke-width="7"/><path d="M90 152L75.0 161.9L75.0 142.1z" fill="#fb8b8b"/><path d="M34 204L75.0 204.0" fill="none" stroke="#fb8b8b" stroke-width="7"/><path d="M90 204L75.0 213.9L75.0 194.1z" fill="#fb8b8b"/><path d="M326 54L326.0 81.0" fill="none" stroke="#fb8b8b" stroke-width="7"/><path d="M326 96L316.1 81.0L335.9 81.0z" fill="#fb8b8b"/><rect x="270" y="96" width="112" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="326.0" y="119.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Virgínia</text><path d="M300 132L268.2 175.5" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M262 184L262.7 171.5L273.6 179.5z" fill="#34d399"/><path d="M350 132L350.0 173.5" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M350 184L343.2 173.5L356.8 173.5z" fill="#34d399"/><rect x="212" y="184" width="84" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="254.0" y="207.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Ohio</text><rect x="304" y="184" width="88" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="348.0" y="207.0" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Oregon</text><text x="100" y="250" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">0,414 por GB</text><text x="300" y="250" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">0,168 por GB</text></svg>
```

O caminho indireto também pode ser mais **rápido**. O sistema Skyplane manteve o prazo e o preço na mesma conta e achou, entre uma região da Azure no Canadá e uma do Google no Japão, um desvio duas vezes mais veloz por 1,2 vez o preço. Outro desvio era ainda mais rápido e custava 1,9 vez [@jain2023, p. 1375-1376]. A mesma pesquisa mostra o tamanho relativo das coisas: uma máquina de 1,50 dólar por hora, enviando a 1 gigabit por segundo para a internet, gera 40,50 dólares de saída na mesma hora [@jain2023, p. 1377]. Quem otimiza a máquina está olhando para 4% da conta.

## Linha 5: o pedágio que ninguém escolheu
O relatório passa pelo NAT porque a tabela de rotas manda para lá tudo o que não reconhece. O erro não é de ninguém em particular. É o **padrão**.

A correção usada pela loja, a rota direta até o serviço de arquivos, não tem cobrança adicional e vale só para dois serviços, na mesma região [@awsgateway]. Para outros serviços há uma porta privada com preço por hora e por GB [@awscomuns]. Ela compensa a partir de certo volume. Se a porta custa $F$ por mês e $e$ por GB, e o NAT cobra $n$ por GB, a porta ganha quando o volume passa de $F/(n - e)$. Se o NAT puder ser desligado, some o preço fixo dele ao ganho.

A lição serve além da AWS. **Toda peça que fica no meio do caminho e cobra por GB precisa de uma razão escrita.** Inspeção de segurança, tradução de endereço, concentrador de redes: cada uma faz um trabalho legítimo e cobra pelo que passa. O dado do relatório passava por ali sem precisar de nenhum desses trabalhos.

## Linha 6: qual é o preço certo da segunda zona?
"Banco e aplicação, em zonas diferentes: 2.000 GB." A tarifa é de 20 por mês. Vale?

Escreva a pergunta como uma aposta. Seja $q$ a chance de a zona cair em um mês, $h$ quantas horas a loja ficaria fora sem a segunda zona e $L$ a perda por hora. A segunda zona compensa quando $q\,h\,L$ passa do seu custo. Com 20 por mês, e supondo uma queda de quatro horas a cada cinco anos, a loja só deveria dispensar a zona se perdesse menos de 300 por hora:

$$ \frac{4\,L}{60} = 20 \;\Rightarrow\; L = 300 $$

O número é um exemplo, e a forma é útil. Ela mostra que a tarifa de rede é pequena perto do que protege na maioria dos negócios. E mostra quando não é: um processamento noturno que pode ser refeito perde quase nada por hora, e pode viver em uma zona só.

Repare no que **não** entra: a segunda zona custa também máquinas duplicadas. A tarifa de rede é a parte que aparece na linha errada da fatura.

## Onde pôr cada peça: um corte em um desenho
O exemplo das cinco peças foi resolvido testando as 16 combinações. Com 40 peças seriam mais de um trilhão. Harold Stone mostrou em 1977 que, para **dois** lugares, não é preciso testar tudo: o problema é o mesmo de achar o corte mais barato em uma rede de canos [@stone1977].

::: teorema Colocar peças em dois lugares é achar um corte mínimo
Cada peça $i$ custa $a_i$ no lugar A e $b_i$ no lugar B. Se $i$ e $j$ ficam em lugares diferentes, o tráfego entre elas custa $w_{ij}$. Monte uma rede com uma origem $S$, um destino $T$ e as peças no meio. Ligue $S$ a $i$ com capacidade $b_i$, ligue $i$ a $T$ com capacidade $a_i$, e ligue $i$ a $j$, nos dois sentidos, com capacidade $w_{ij}$. O custo de cada arranjo é igual à capacidade de um corte entre $S$ e $T$, e o arranjo mais barato é o corte mínimo.
:::

::: demonstracao
Faça corresponder a cada arranjo o corte em que ficam do lado de $S$ as peças do lugar A.
Se $i$ está em A, o cano de $i$ a $T$ é cortado e contribui $a_i$. Se está em B, o cano de $S$ a $i$ é cortado e contribui $b_i$. Em cada caso, é o custo da peça.
Se $i$ e $j$ estão em lados opostos, exatamente um dos dois canos entre elas vai do lado de $S$ para o lado de $T$, e contribui $w_{ij}$. Se estão do mesmo lado, nenhum contribui.
A soma é o custo do arranjo. Todo corte vem de um arranjo, e todo arranjo dá um corte. O menor de um é o menor do outro.
:::

O caminho inverso também vale: se os sentidos têm preços diferentes, como entre São Paulo e a Virgínia, use uma capacidade em cada direção. A prova não muda. Uma peça que não pode sair do lugar, por lei ou por contrato, recebe custo infinito no outro.

Com três lugares ou mais, a facilidade acaba. Dahlhaus e colegas provaram que separar três pontos com o corte mais barato já é um problema NP-difícil, isto é, sem método rápido conhecido para o caso geral [@dahlhaus1994]. É a situação real de quem usa três regiões, ou duas nuvens e um centro de dados.

O teorema serve para mais do que calcular. Ele diz **o que perguntar**: o corte barato passa por onde o tráfego é fino. Antes de discutir preço de máquina, desenhe as setas com a grossura do volume. As fronteiras naturais do sistema aparecem a olho.

## O preço que você poupa é o da última faixa
A tarifa para a internet cai com o volume. Em São Paulo, os primeiros 10 TB do mês custam 0,15 por GB, os 40 TB seguintes 0,138, os 100 TB seguintes 0,126 e o resto 0,114 [@precosrede]. Isso cria dois preços para a mesma pergunta.

O **preço médio** é o total dividido pelo volume. O **preço marginal** é o do último GB. Quem corta tráfego poupa o marginal. Uma empresa que envia 200 TB por mês e reduz 20% deixa de pagar 0,114 por GB, e não a média. Usar a média promete mais do que a fatura vai mostrar.

O efeito aparece também ao somar contas. Se três áreas têm contas separadas e a tarifa é calculada sobre a soma, a área que cresce empurra todas para uma faixa melhor. Se é calculada por conta, juntar as contas é a primeira economia, e não exige mexer em nenhum sistema. Confira no seu contrato qual dos dois é o caso.

## Quando a seta vai para outra empresa
Muitas setas saem da empresa: um parceiro que baixa relatórios, um serviço de fora que recebe registros, uma pesquisadora que pede uma base. Quem paga?

O padrão é que pague quem guarda. Existe a opção contrária. No S3, o dono pode configurar o depósito para que **quem pede pague** a requisição e o download. O dono segue pagando a guarda. A contrapartida é que o acesso anônimo deixa de ser possível, porque é preciso saber a quem cobrar [@s3solicitante].

Volte à NASA com isso. Cobrar de quem baixa resolveria o orçamento e acabaria com o acesso sem cadastro. Cada arranjo protege alguém:

| Quem paga | Protege | Deixa de fora |
|---|---|---|
| quem guarda, sem limite | quem lê | o orçamento de quem guarda |
| quem guarda, com teto | o orçamento | quem chega depois do teto |
| quem pede | o orçamento | quem não tem conta ou cartão |
| um terceiro, por convênio | os dois | quem não está no convênio |

Entre empresas, a tabela vira cláusula. Quando assinar uma troca de dados, escreva o volume esperado, quem paga acima dele e o que acontece no fim. Um parceiro que decide ler tudo de hora em hora muda a sua fatura sem pedir licença.

Os serviços de observação de sistemas são o caso mais comum. Cada GB de registro enviado a um serviço de fora pode pagar o NAT, a internet e a entrada no serviço. Pela folha da loja, os dois primeiros somam 14 centavos por GB, antes de o fornecedor cobrar o dele. Um programa em modo de depuração, esquecido por um mês, aparece em três faturas ao mesmo tempo.

## O preço da porta de saída, medido em meses
Existe um número curto que descreve o quanto a taxa prende você: o custo de levar tudo embora, dividido pela conta mensal de guarda. Em São Paulo, 200 TB na classe padrão custam 8.100 dólares por mês [@s3precos]. Tirá-los pela internet, a preço de tabela, custa:

$$ 10.240 \times 0{,}15 + 40.960 \times 0{,}138 + 102.400 \times 0{,}126 + 46.400 \times 0{,}114 = 25.380 $$

São pouco mais de **três meses** de guarda. Na Virgínia, a mesma conta dá 13.891 sobre 4.600, também perto de três meses. O número da saída é quase igual nos dois lugares, medido assim, embora o preço em dólar seja quase o dobro.

Três meses é muito ou pouco? Depende do que se compara. É pouco perto do trabalho de reescrever o que usa serviços exclusivos. É muito para um laboratório com orçamento anual fechado. Anote o número uma vez por ano. Se ele cresce, é porque o acervo cresce mais depressa que o uso, e vale reler [aula:classearmaz].

## Mover uma vez ou pagar todo mês
Falta juntar o custo de uma vez. Levar $D$ GB para uma região em que a guarda é $\Delta g$ mais barata custa $D\,p$ e se paga em $p/\Delta g$ meses.

De São Paulo para a Virgínia, a guarda cai de 0,0405 para 0,023, e a diferença é de 0,0175. O transporte custa 0,138. Divida: quase **oito meses** só para recuperar a passagem. No sentido contrário, a passagem é barata e a estadia é cara, então a mudança nunca se paga pela guarda.

Oito meses parecem pouco para um acervo de dez anos. Antes de decidir, some o que a conta não tem: a distância até quem usa, as regras sobre onde o dado pode ficar, o trabalho de mudar. A tarifa é a parte visível de uma decisão que é, quase sempre, sobre outra coisa.

# quebre
## A agência que planejou fechar a torneira
O caso da NASA merece uma segunda leitura, porque a solução proposta ensina mais do que o esquecimento.

A auditoria conta que a equipe pretendia controlar o custo limitando o acesso. Ao chegar a um teto de gasto, o serviço poderia ser desligado até o mês seguinte. O relatório compara com o pacote de dados de um celular. E registra o risco: dados científicos ficarem indisponíveis para quem os usa [@nasaoig2020, p. 15].

Pense em quem fica do lado de fora no dia 25. Não é a equipe com máquinas na mesma nuvem, que lê sem gerar saída. É quem baixa para o próprio computador: uma professora em uma universidade pequena, um grupo de outro país, quem está aprendendo. O plano da agência era ensinar as pessoas a processar dentro da nuvem [@nasaoig2020, p. 15]. É uma boa solução técnica, e ela passa a conta para quem tem conta.

**Uma tarifa de saída transforma o acesso aberto em um orçamento com fim.** Quem publica dados precisa decidir, antes, quem paga pela leitura e o que acontece quando o dinheiro acaba.

O que não sabemos: quanto foi gasto de verdade. O número de 9 milhões era uma projeção. Não encontramos nesta busca uma auditoria posterior com o valor realizado.

## Um grupo que comprou o próprio caminho
Em novembro de 2020, uma equipe de física alugou poder de cálculo em três nuvens ao mesmo tempo, para simular um detector de neutrinos. A tarefa gerou 130 TB de saída. A preço de tabela, a rede custaria perto de 11 mil dólares. Eles contrataram ligações dedicadas e gastaram uns 5.500, dentro de um total de 31 mil [@sfiligoi2021, p. 7].

A economia foi de metade. O preço dela aparece em outra parte do mesmo texto: 21 ligações, com trabalho conjunto de quem usa a nuvem e de quem cuida da rede local, e regiões em que não havia capacidade suficiente para contratar [@sfiligoi2021, p. 6]. Compensou para um dia de 130 TB. Para a Jardim Norte, seria um trator para um vaso.

Uma ligação dedicada tem preço por hora e preço menor por GB. É a mesma forma da classe fria: paga-se um fixo para baratear o variável. O ponto de empate se calcula igual.

## Quando mover compensou, contra a intuição desta aula
Uma aula sobre o custo de mover pode ensinar a nunca mover. A tese de Wu testou essa crença e discorda.

Ele construiu um programa que escolhe, para cada tarefa, a nuvem mais vantajosa, com a taxa de saída dentro da conta. Para treinar um modelo de imagens com 150 GB guardados na AWS, o programa preferiu pagar 13 dólares de saída e 44 de cálculo no Google. Ficar custaria 85 [@wu2024, p. 29]. Uma nota de rodapé dá o limite: com quatro vezes mais dado, 600 GB, a decisão se inverte.

Em um encadeamento de tarefas de linguagem, espalhar o trabalho por três nuvens cortou o custo em 80% e o tempo em 62%, em comparação com ficar só na Azure [@wu2024, p. 31]. A tese registra a surpresa: para muitos trabalhos em lote, transportar entre nuvens é menos lento e menos caro do que os autores esperavam [@wu2024, p. 39].

O motivo está na condição de Gray. Treinar um modelo gasta muito cálculo por byte. O dado que saía do primeiro passo, naquele exemplo, tinha 1 GB [@wu2024, p. 30]. Um transporte de poucos centavos abria a porta para uma máquina muito mais barata.

Em outro teste, com consultas a um banco de dados guardado em outra nuvem, mover custava 2,80 dólares. Com mil consultas, a vantagem do serviço de destino já pagava a mudança [@wu2024, p. 35]. **O que decide é quantas vezes você usa o dado depois de movê-lo.**

Os limites: são tarefas em lote, com volumes modestos, medidas pela equipe que fez o programa. Um sistema que conversa com o banco a cada pedido não está nessa lista. A regra não é "não mova". É "divida o que você ganha lá pelo que paga para chegar".

## A tarifa que cada time vê pela metade
O tráfego entre zonas é cobrado de quem envia **e** de quem recebe. Quando os dois lados estão em contas diferentes da mesma empresa, cada time vê uma metade. O time do banco vê 10. O time da aplicação vê 10. Nenhum acha que vale uma reunião, e juntos eles pagam 20.

O mesmo acontece com trechos em série. O NAT mora na conta da equipe de rede. O relatório mora na conta de dados. A linha de 150 aparece no orçamento de quem não causou o tráfego e não sabe pará-lo. Breno via a conta. Omar tinha o poder de mudá-la. A conversa só andou quando os dois se sentaram na mesma mesa.

Duas correções de método evitam o engano. Some sempre os **dois lados** antes de ordenar as setas. E atribua o custo da peça do meio a quem gera o tráfego, na proporção dos bytes. Repartir custo comum tem regras próprias, em [aula:showback].

## O atalho que contorna a portaria
A rota direta poupou 150. Ela também tirou o relatório de um lugar por onde alguém poderia estar olhando.

Em muitas empresas, o tráfego que sai passa por uma inspeção, e a inspeção existe porque alguém pode usar o serviço de arquivos **de outra conta** para levar dados embora. Uma rota direta para o serviço leva a qualquer conta dele, a menos que uma política diga o contrário. A economia de 150 pode abrir uma porta que ninguém pretendia abrir.

Faça as duas coisas juntas: crie a rota e restrinja, na mesma mudança, quais depósitos ela alcança. Peça a revisão de quem cuida da segurança **antes**, com o desenho novo na mão. O assunto está em [aula:egress]. Quem apresenta só a economia, e deixa o risco para a segurança descobrir, ganha uma vez.

## Juntar tudo para zerar a linha
A economia mais perigosa desta aula é a mais fácil de achar. A linha "entre zonas" some se tudo ficar em uma zona. O relatório de economia sai no mês, e a conta da decisão chega no dia da queda.

A primeira passada recusou essa opção para o banco da loja. O engano costuma entrar por um lugar menos óbvio: ninguém decide "sair da segunda zona". Decide-se **fixar a preferência** por máquinas da mesma zona. Funciona por meses. Um dia a zona preferida enche, ou cai, e o sistema descobre que a outra metade não aguenta a carga inteira, porque ninguém a testava.

Se for preferir a mesma zona, faça três coisas: mantenha capacidade nas duas, meça a fração que atravessa e desligue uma delas por uma hora, com data marcada.

## A regra europeia, e o que "grátis" cobre
O regulamento europeu de dados, o *Data Act*, trata a taxa de saída como barreira para trocar de fornecedor. A Comissão Europeia resume assim: de 11 de janeiro de 2024 a 12 de janeiro de 2027, o provedor pode cobrar pela troca só o que ela lhe custa; **a partir de 12 de janeiro de 2027, não pode cobrar nada pela troca**, nem pela saída de dados que ela exige [@comissaodata2026]. A agência reguladora da Alemanha lê do mesmo modo e aponta o artigo 29 [@bnetza2026].

Existe uma proposta de mudança em andamento. A Comissão apresentou em novembro de 2025 um pacote que, entre outras coisas, cria exceções às regras de troca para empresas pequenas. Na página do Parlamento Europeu atualizada em 13 de dezembro de 2026, ela ainda estava em tramitação [@parlamento2026]. Lido em 28 de dezembro de 2026. Se você ler isto depois, confira.

Três leituras apressadas aparecem em toda reunião.

**"A saída vai ser grátis."** A regra trata de **trocar** de provedor. As fotos da loja, indo todo dia para quem compra, não são uma troca.

**"Vale para nós, a nuvem é a mesma."** A regra é europeia. Os provedores estenderam parte dela. A AWS oferece, desde março de 2024, saída sem taxa a clientes de qualquer região que levem embora todos os seus dados, ou todos os de um serviço. É preciso pedir, e fora da União Europeia o prazo é de 180 dias [@awssaida]. É um programa da empresa, com condições dela, e pode mudar.

**"Então o aprisionamento acabou."** A taxa é uma das travas. No Reino Unido, menos de 1% dos clientes troca de provedor por ano [@cma2025, p. 15]. Pouco mais de um ano depois do relatório, e com programas de saída gratuita no ar, a mesma autoridade escreveu que o uso deles era limitado e que clientes ainda encontravam barreiras materiais para mudar [@cma2026].

No Brasil, instituições financeiras têm regra própria. A Resolução CMN 4.893 exige que o contrato de nuvem preveja a transferência dos dados ao novo prestador, ou à instituição, quando ele acaba [@cmn4893, art. 17]. O trecho não diz quem paga a passagem. Leia o seu contrato procurando essa frase. Isto não é orientação jurídica.

## Proibir a taxa é bom para quem?
Parece que a resposta é óbvia: para quem paga. Um estudo de 2026 da Escola de Economia de Toulouse montou um modelo e chegou a algo mais fino.

O modelo tem dois provedores e dois períodos. As pessoas escolhem um, as necessidades mudam, e algumas gostariam de trocar. Sem regra, os provedores cobram barato no começo e caro depois, porque a taxa de saída segura quem entrou [@biglaiser2026, p. 8]. Com um limite na taxa, os usuários ganham e os provedores perdem [@biglaiser2026, p. 13].

O que surpreende é o bem-estar **somado** dos dois lados. Ele é maior quando a taxa é igual ao custo real de transportar o dado, e não quando é zero [@biglaiser2026, p. 11]. Com taxa zero, quem troca não sente um custo que alguém paga, e troca demais.

Ponha números nas fórmulas deles, com os valores que o próprio artigo usa em um dos gráficos.

| Regra | Taxa | Fração que troca |
|---|---|---|
| sem limite | 0,70 | 12,5% |
| limite igual ao custo | 0,20 | 37,5% |
| proibição | 0 | 47,5% |
| o melhor para a soma | 0,20 | 37,5% |

A conta é desta aula, sobre as expressões do artigo. O número absoluto não descreve nenhum mercado. O formato descreve o debate: sem regra se troca de menos, e com proibição pode se trocar um pouco demais.

Dois avisos do mesmo artigo valem mais para o seu trabalho. **Limitada a taxa, o provedor pode ganhar dificultando a mudança de outro jeito**, com ferramentas e formatos só dele [@biglaiser2026, p. 15]. E, se houver contrato longo que fixe os preços dos dois períodos, o limite na taxa perde o efeito, porque o preço se rearranja [@biglaiser2026, p. 2].

Leia sabendo de onde vem. O texto agradece o apoio da Microsoft por meio de uma parceria com a escola. Ele também afirma que taxas de saída prejudicam usuários, o que não é a conclusão que uma nuvem encomendaria. É um modelo, com provedores iguais e usuários que se comportam bem. A CMA olhou documentos e preços e achou que a taxa pesa mais para clientes **pequenos** e para quem move grande parte do que guarda [@cma2025, p. 367]. O modelo não tem clientes pequenos.

## O preço não é o da energia
Uma defesa comum da taxa é ambiental: mover dado gasta energia, e o preço ensina a economizar. A primeira metade é verdadeira. A segunda merece uma conta.

Joshua Aslan e colegas revisaram as estimativas e propuseram 0,06 kWh por GB para as redes fixas em 2015, com queda pela metade a cada dois anos, mais ou menos, desde 2000 [@aslan2017]. Tome o valor de 2015, sem a queda, e uma energia a 0,15 dólar por kWh, preço suposto. Dá menos de 1 centavo por GB. A tarifa de tabela para a internet, na Virgínia, é de 9.

A energia explica uma parte pequena do preço, mesmo com o dado antigo. O resto é equipamento, gente, margem e estratégia, e nenhum provedor publica a divisão. Se o objetivo é ambiental, há um cuidado a mais: parte dos equipamentos gasta quase o mesmo com ou sem tráfego, de modo que mover menos pode baixar a fatura e deixar a energia onde estava. Os autores estimaram a **média** por GB, e média não diz quanto se poupa no próximo GB.

## Por que São Paulo paga mais?
A tabela desta aula mostra São Paulo a 1,67 vez a Virgínia para a internet e a 6,9 vezes entre regiões. Existe uma justificativa de custo? Em parte existiu.

A TeleGeography, que acompanha preços de rede, conta que uma porta de 10 gigabits em São Paulo custava seis vezes a de Miami em 2018. No fim de 2023, custava 1,6 vez. O transporte entre Miami e São Paulo caiu 28% ao ano entre 2020 e 2023 [@telegeography2024]. São preços de atacado, entre operadoras, publicados por uma empresa que vende esses dados.

Compare com o preço de varejo da nuvem. A CMA registrou que os preços de tabela de saída de AWS e Microsoft ficaram parados por cinco anos [@cma2025, p. 341]. O atacado despencou, e a tabela não se mexeu. Isso não prova quanto custa à nuvem, que tem despesas além da ligação. Prova que o preço de tabela **não acompanha** o do mercado de rede.

Para quem decide no Brasil, há uma consequência prática e uma política. A prática: tudo o que este texto diz sobre evitar o trecho caro vale mais aqui. A política: um país paga mais para que seus dados saiam da própria região. A tarifa pesa sobre quem exporta programa, pesquisa e serviço. O tema de onde os dados devem morar é maior do que esta aula, e a tarifa participa dele sem ser convidada.

## O que a evidência sustenta
| Afirmação | O que existe | Confiança |
|---|---|---|
| o volume decide mais que o preço | aritmética, com volumes que variam muito mais | alta |
| equipes esquecem a saída | duas auditorias públicas; experimento de preço dividido, por analogia | média |
| evitar cruzar zonas corta até metade do custo de uma fila | medição do fornecedor, e a conta à mão concorda | média |
| a taxa de saída está muito acima do custo | conclusão de reguladores europeus, resumida em [@biglaiser2026, p. 1], com dados em parte sigilosos | média para alta |
| sem a taxa, as pessoas trocam de nuvem | programas gratuitos com pouco uso até outubro de 2026 | baixa, por enquanto |

# agora
## O desenho com números nas setas
Pegue o desenho de um sistema que você conhece e preencha uma linha por seta. O exemplo é a Jardim Norte, antes da correção.

| Seta | GB por mês | Trechos cobrados | Por mês | Quem escolheu | Se cortar |
|---|---|---|---|---|---|
| fotos, para clientes | 400 | internet | 36 | produto | o site perde imagem |
| cópia, outra região | 900 | entre regiões | 18 | risco | sem recuperação em desastre |
| relatório, dos arquivos | 3.000 | NAT | 150 | **ninguém** | nada, há outro caminho |
| banco e aplicação | 2.000 | entre zonas | 20 | arquitetura | a loja cai com a zona |

A coluna "quem escolheu" é a mais útil. Uma seta cara que alguém escolheu é uma decisão a rever. Uma seta cara que ninguém escolheu é um defeito a corrigir. Comece pelas segundas.

**Quando não preencher.** Se a linha de transferência inteira custa menos do que duas horas de trabalho por mês, faça como o relatório do GAO recomendou: escreva em uma frase que ela é pequena, com o valor e a data, e siga em frente.

## Cinco perguntas para a revisão de arquitetura
Leve estas perguntas a toda proposta que acrescenta uma caixa ao desenho.

1. Onde está o dado que esta caixa lê, e quantos GB por mês ela puxa?
2. Que peças o dado atravessa no caminho, e quais cobram por GB?
3. Se o uso dobrar, qual seta dobra junto?
4. O preço total da proposta inclui a rede, em um número só?
5. Se quisermos tirar esta caixa daqui a dois anos, quanto custa levar o dado embora?

A quinta não serve para impedir ninguém. Serve para a resposta existir por escrito no dia em que o contrato for negociado.

## A mesma loja, em São Paulo, com preço de verdade
A folha da Jardim Norte usou preços inventados e redondos. Refaça com os da tabela real de São Paulo, em dólares.

| Seta | GB | Preço real | Por mês |
|---|---|---|---|
| relatório, pelo NAT | 3.000 | 0,093 | 279 |
| cópia, para a Virgínia | 900 | 0,138 | 124 |
| fotos, para a internet | 400 | 0,15 | 60 |
| banco e aplicação, duas zonas | 2.000 | 0,02 | 40 |
| **total** | | | **503** |

A ordem mudou. A cópia de segurança era a menor linha e passou a ser a segunda. Na folha, ninguém olharia para ela. Em São Paulo, ela pede uma pergunta: a cópia precisa ficar fora do continente, ou outra região atende à mesma meta? E ela é incremental, ou manda tudo de novo todo mês?

O relatório continua no topo, e a rota direta continua sendo o primeiro conserto. **O método sobreviveu à troca de preços. As conclusões, só em parte.** É o motivo para refazer a tabela com os números da sua região antes de copiar a conclusão desta aula.

## Uma semana para achar e consertar a primeira seta
**Segunda.** Baixe a fatura separada por tipo de uso. Some as linhas de transferência e de NAT. Se o total for pequeno, escreva a frase e pare aqui.
**Terça.** Ligue o registro de fluxo na rede que mais gasta, por 24 horas. Ele também custa, por GB de registro: ligue, meça e desligue.
**Quarta.** Ordene os pares por bytes. Dê nome aos dez primeiros. Quase sempre três explicam a maior parte.
**Quinta.** Leve os três nomes aos donos, com uma pergunta só: "você sabia que passa por aqui?".
**Sexta.** Escolha uma correção que se desfaz em minutos. Escreva como voltar, avise e faça de manhã.
**Um mês depois.** Compare a fatura com a previsão. Se a economia não apareceu, a seta era outra, ou o tráfego achou um caminho novo.

O último passo é o que transforma um conserto em aprendizado. Tráfego é como água: tapado um furo, ele pode sair pelo seguinte. Um aviso por seta, com limite e dono, é assunto de [aula:operarcusto].

## A mesma linha em quatro conversas
**Com Sueli, a dona.** "Pagávamos 150 por mês por um caminho torto. Está consertado. Os 38 que ficam compram duas proteções: aguentar a queda de uma zona e ter cópia em outra região."
**Com Omar, dos dados.** "O relatório não mudou, só o caminho. Se você passar a ler arquivos de outra região, me avise antes: a rota direta não cobre."
**Com Breno, da rede.** "Coloque um aviso se o NAT passar de 500 GB em um dia. Hoje o normal é perto de zero."
**Com quem vende a região barata.** "O preço da máquina é bom. Refaça a proposta com o grupo inteiro, o transporte do acervo e a saída em um número só."

## Exercícios, do básico à qualificação
::: exercicio 1. Ache a seta
Preços da folha da Jardim Norte. Um sistema tem: painel para clientes, 1.500 GB para a internet; registros enviados pelo NAT a um serviço de fora, 2.500 GB; cópia entre zonas, 9.000 GB. Qual custa mais? O que você perguntaria primeiro?
:::
::: solucao
Painel: $1.500 \times 9 = 135$. Registros: passam pelo NAT *e* vão para a internet, $2.500 \times (5 + 9) = 350$. Zonas: $9.000 \times 1 = 90$.
Os registros ganham com folga, porque pagam dois trechos. A primeira pergunta: alguém lê esses 2.500 GB? A segunda: eles vão comprimidos? Quem somou só um dos trechos chegou a 225 ou a 125, e no segundo caso apontou a seta errada.
:::

::: exercicio 2. Comprimir vale?
O transporte custa 0,02 por GB. Comprimir custa 0,012 por GB de entrada, e os arquivos encolhem três vezes. Vale? E se o transporte custar 0,138?
:::
::: solucao
Ganho: $0{,}02 \times (1 - 1/3) = 0{,}0133$. É maior que 0,012, por pouco: em 10 TB, 13 por mês. Provavelmente não paga o trabalho de manter.
Com 0,138: $0{,}138 \times 2/3 = 0{,}092$. O ganho líquido é de 0,08 por GB, ou 800 em 10 TB. O mesmo programa é um capricho em um sentido e uma prioridade no outro.
:::

::: exercicio 3. Copiar ou ler de longe
Um conjunto de 5 TB muda 10% por mês. Um time em outra região o lê inteiro duas vezes por mês. Transporte a 0,02 e guarda a 0,023. Vale copiar? Quanto se poupa?
:::
::: solucao
O limite é $u + g/p = 0{,}1 + 1{,}15 = 1{,}25$. Duas leituras passam do limite: vale.
De longe: $5.000 \times 2 \times 0{,}02 = 200$. Com cópia: $5.000 \times (0{,}1 \times 0{,}02 + 0{,}023) = 125$. A diferença é 75 por mês.
Falta perguntar o que acontece quando a cópia atrasa. Se o time decide preço com base nela, um dia de atraso pode custar mais que 75.
:::

::: exercicio 4. Por que uma por uma falha
Duas peças, X e Y, custam 50 cada uma aqui e 40 cada uma lá. O tráfego entre elas custa $w$ se ficarem separadas. Para que valores de $w$ cada mudança sozinha piora e as duas juntas melhoram? Generalize para $n$ peças iguais, todas ligadas a todas.
:::
::: solucao
Sozinha: ganha 10 e paga $w$. Piora se $w > 10$. Juntas: ganham 20 e pagam zero. Melhoram sempre. Vale para todo $w > 10$.
Com $n$ peças, mudar $k$ delas ganha $10k$ e paga $w\,k(n-k)$. O saldo é $k\,[10 - w(n-k)]$. Ele é negativo enquanto $n - k > 10/w$. O passo de $k$ para $k+1$ muda o saldo em $10 - w(n - 2k - 1)$: ele só ajuda depois que quase metade já foi. E o saldo total só fica positivo quando faltam menos de $10/w$ peças. Quem avança um passo por vez, medindo, desiste no começo. Quanto mais as peças conversam, mais longe fica o ponto em que melhora.
:::

::: exercicio 5. Prova de qualificação: a rede de farmácias Cacto
Caso fictício, com dados que brigam. Tudo roda na AWS, em São Paulo. O desenho com volumes diz, por mês: 40 TB de imagens e aplicativo para clientes; 8 TB enviados a um serviço de inteligência artificial em outra nuvem, pela internet; 300 TB entre zonas, de uma fila de mensagens; 50 TB pelo NAT; 20 TB de cópia para a Virgínia. A fatura de transferência e NAT soma 26 mil dólares. Uma consultoria propõe levar a fila para uma zona só. A diretora de tecnologia prefere esperar: "em janeiro de 2027 a saída fica grátis". O diretor financeiro quer mudar tudo para a Virgínia, "onde custa um terço". O aplicativo guarda receitas médicas. Escreva a recomendação em uma página, com os preços da aula. Para a internet, use 0,15 até 10.240 GB e 0,138 no restante.
:::
::: solucao
**A conta do desenho.** Internet: são 48 TB somados, $10.240 \times 0{,}15 + 37.760 \times 0{,}138 = 6.747$. Zonas: $300.000 \times 0{,}02 = 6.000$. NAT: $50.000 \times 0{,}093 = 4.650$. Cópia: $20.000 \times 0{,}138 = 2.760$. Total: 20.157.

**O que não fecha.** Faltam 5.800 para a fatura. Mais de um quinto da conta passa por uma seta que ninguém desenhou, ou por preços fixos por hora. Achar essa parte vem antes de qualquer projeto. A fatura separada por tipo de uso dá a resposta em um dia.

**A fila em uma zona só.** Poupa até 6.000 e troca isso por parar quando a zona parar. Há um meio: ler da cópia da própria zona e escrever na zona própria. Isso preserva as cópias. Pela conta da aula, com um grupo de leitura, 60% vêm das cópias e ficam, perto de 3.600, e uns 2.400 podem sair.

**"Em janeiro fica grátis."** A regra é europeia e trata de trocar de provedor. Os 40 TB que vão a clientes não são troca. Os 8 TB para a outra nuvem são uso diário de duas nuvens, e a empresa está no Brasil. Esperar custa 4.650 por mês de NAT, que já tem conserto conhecido.

**A Virgínia.** Um terço é o preço de uma linha. Internet lá: $10.240 \times 0{,}09 + 37.760 \times 0{,}085 = 4.131$, ou 39% a menos. A mudança leva o acervo inteiro a 0,138 por GB e põe a loja longe de quem compra. E receita médica é dado sensível: transferir para outro país tem regra própria, e a resposta é do jurídico.

**Resposta defensável A.** Semana 1: achar os 5.800. Semana 2: rota direta para o que o NAT carrega até o serviço de arquivos, e portas privadas para o resto que compensar. Mês 2: fila com leitura local. Manter a região.
**Resposta defensável B.** Começar pela fila, se a medição mostrar que o NAT carrega tráfego que precisa mesmo de inspeção. O ganho cai para 2.400, com menos risco de segurança.

| Critério | Pontos |
|---|---|
| soma o desenho e nota os 5.800 sem dono | 2 |
| cobra as duas pontas entre zonas e separa cópia de leitura | 2 |
| explica por que a regra europeia não resolve | 2 |
| recalcula a Virgínia, em vez de aceitar "um terço" | 1 |
| trata receita médica como limite, e chama o jurídico | 1 |
| põe ordem e data nas ações | 1 |
| diz o que faria mudar de ideia | 1 |

Perde pontos quem começa pelas imagens porque a internet tem o maior preço.
:::

## Um projeto de pesquisa viável
**Pergunta.** Escrever volume e preço nas setas de um desenho melhora a decisão de quem o lê?

**Método.** Sorteie 60 pessoas que trabalham com sistemas em dois grupos. Os dois recebem o mesmo caso e três propostas. Um vê o desenho comum. O outro vê o desenho com GB por mês e preço em cada seta. Cada pessoa escolhe uma proposta e estima o custo.

**Dado.** Acerto da proposta mais barata, erro da estimativa e tempo gasto. Peça também que marquem a seta mais cara.

**Ameaças.** Um caso só pode favorecer um grupo; use três e varie a ordem. Quem participa gosta do assunto. Decidir em meia hora, sem colegas, difere de decidir em uma empresa.

**O que se aprende em qualquer caso.** Se ajudar, há um hábito barato para adotar. Se não ajudar, talvez o problema esteja em não ter os volumes, e a pesquisa seguinte é sobre medir.

# lembrar
## O debate: a taxa de saída é preço ou é trava?
::: debate É um preço
Rede custa dinheiro, e quem usa mais deve pagar mais. Se a saída fosse gratuita, quem quase não move dado pagaria por quem move muito, dentro do preço da máquina. O modelo de Toulouse dá força parcial a esse lado: a taxa igual ao custo é a melhor para a soma [@biglaiser2026, p. 11].
:::

::: debate É uma trava
Entrada e saída usam os mesmos equipamentos, e só uma é cobrada. Os preços de tabela ficaram parados, e a CMA não viu a AWS repassar aos clientes todo o ganho de eficiência [@cma2025, p. 341, 378]. A CMA concluiu que a taxa reduz a vontade e a capacidade de trocar [@cma2025, p. 15]. O mesmo modelo mostra que, sem regra, a taxa sobe acima do custo e segura gente que trocaria [@biglaiser2026, p. 8].
:::

Os dois lados podem estar certos, porque falam de números diferentes. A pergunta útil é **quanto** da taxa é custo. Reguladores tiveram acesso a parte disso e publicaram com trechos cobertos. Enquanto o número não é público, trate a taxa como um item de negociação, e não como lei da física.

## O que ainda não se sabe
::: aberto Quem troca de nuvem quando a taxa some?
**Por que está aberto.** Programas de saída gratuita existem desde 2024, e a CMA registrou em outubro de 2026 que o uso era limitado [@cma2026]. A proibição europeia começa em janeiro de 2027.
**Como investigar.** Comparar empresas parecidas dos dois lados da fronteira da regra, antes e depois, medindo troca parcial e total.
**Ameaça.** Os provedores estendem programas a outros países, e a comparação perde o contraste.
**O que mudaria a conclusão.** Um salto na troca de clientes pequenos, para quem a taxa mais pesa.
:::

::: aberto Os provedores vão erguer outra barreira?
**Por que está aberto.** É a previsão do modelo de Toulouse quando a taxa é limitada [@biglaiser2026, p. 15]. É teoria, ainda sem dado.
**Como investigar.** Acompanhar por três anos quantos serviços de cada nuvem têm equivalente aberto, e quanto trabalho leva mover uma aplicação de teste.
**Ameaça.** Serviços novos nascem sem equivalente por serem novos, e isso se confunde com estratégia.
:::

::: aberto Qual é o melhor lugar para cada peça, com três ou mais lugares?
**Por que está aberto.** O problema é intratável no caso geral [@dahlhaus1994]. Planejadores como os de Berkeley resolvem o transporte de um arquivo, e não o lugar de um sistema inteiro [@jain2023; @wooders2024].
**Como investigar.** Reunir desenhos reais com volumes e comparar aproximações com a solução exata em casos pequenos.
**Ameaça.** Empresas não publicam os volumes das próprias setas.
:::

::: aberto Quanto da taxa é custo?
**Por que está aberto.** A CMA analisou custos e margens e publicou os números cobertos por sigilo [@cma2025, p. 341]. O modelo de Toulouse precisa desse custo para dizer qual é a taxa certa e o trata como uma letra [@biglaiser2026, p. 11].
**Como investigar.** Comparar a tarifa com o que cobram provedores menores e com o preço de atacado da rede em cada cidade, ano a ano.
**Ameaça.** Provedor pequeno pode vender saída barata para atrair gente e recuperar em outra linha. O preço dele também não é o custo.
:::

## Para quem está começando
Se você só puder guardar uma imagem, guarde a do desenho com números nas setas. Ele cabe em uma folha, pode ser feito com estimativas e melhora toda vez que alguém o corrige. A primeira versão errada, na parede, vale mais que a versão perfeita que ninguém começou.

## Quatro ideias para levar
**Volume primeiro.** O preço por GB varia pouco. O volume varia milhares de vezes.

**Conte os trechos.** Uma seta pode pagar três vezes, e o mesmo trecho pode ter dois preços, um em cada sentido.

**Mova o grupo, ou não mova.** Peças que conversam muito vão juntas. Testar uma por vez dá a resposta errada com dados certos.

**Escreva o que é pequeno.** Uma taxa pequena, registrada com valor e data, deixa de ser surpresa no dia em que cresce.
