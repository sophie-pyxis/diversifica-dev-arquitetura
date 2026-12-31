# ideia
## Um modo de interação é uma promessa sobre como conversar
Dizer que dois times "trabalham juntos" descreve coisas muito diferentes. Podem passar a manhã no mesmo quadro. Podem nunca ter se falado e depender um do outro mil vezes por dia, por meio de um serviço. Podem ter uma relação de aula. O nome do modo serve para que os dois lados esperem a mesma coisa.

::: definicao Os três modos
Seja uma relação entre dois times com um propósito. Ela está em **colaboração** quando os dois trabalham juntos, por um período definido, para descobrir algo que nenhum sabe sozinho. Está em **serviço** (*X-as-a-Service*) quando um oferece e o outro usa, com pouca conversa e uma fronteira clara. Está em **facilitação** quando um ajuda o outro a vencer um obstáculo ou a aprender, e depois sai. O modo diz quem faz o trabalho, quanta conversa se espera e o que encerra a relação.
:::

A primeira parte da definição segue o que os autores do Team Topologies publicam: colaborar é próximo, de muita troca e alto custo; servir é de pouca interação e baixo custo; facilitar é temporário e focado [@keyconcepts]. A última frase é da aula. Ela acrescenta o que mais falta na prática, o encerramento.

O modo pertence à **relação**, e não ao time. O mesmo time de Mapas pode servir Licenças de manhã e colaborar com Obras à tarde. Também pertence a um **assunto**: Mapas e Obras podem colaborar sobre terrenos inclinados e, ao mesmo tempo, ter uma relação de serviço para os terrenos planos. Que tipos de time existem, e quanto cada um consegue carregar, é o tema de [aula:topologies].

## A pergunta é mais velha do que o software
Faz tempo que quem estuda organizações pergunta por que algumas dependências se resolvem com uma regra escrita e outras exigem gente na mesma sala. Uma formulação influente é a de Van de Ven, Delbecq e Koenig, de 1976, usada até hoje em pesquisas sobre times de software. Ela separa três formas de coordenar: **impessoal**, por planos, regras e documentos; **pessoal**, de uma pessoa para outra; e **em grupo**, por reuniões. E liga a escolha a três condições: a incerteza da tarefa, a interdependência e o tamanho da unidade. Quando a incerteza cresce, as regras cedem lugar à conversa direta e às reuniões, segundo o relato de Dingsøyr, Moe e Seim [@dingsoyr2018].

Ponha os três modos ao lado dessa lista. Serviço é coordenação impessoal: o contrato fala no lugar das pessoas. Colaboração é coordenação em grupo. A facilitação não tem par exato, porque o objetivo dela é outro: mudar o que o time aprendiz sabe, para que ele precise de menos coordenação depois. A correspondência é uma leitura da aula.

A consequência é útil. Se a teoria de 1976 estiver certa, **o modo certo depende da incerteza**, e a incerteza muda com o tempo. Um modo fixo estará errado em algum momento.

## O que falta entre os dois times decide o modo
Paul Carlile estudou como pessoas de áreas diferentes trocam conhecimento no começo do desenvolvimento de um veículo. Ele descreve três fronteiras, cada vez mais complexas, e um processo para cada uma [@carlile2004]. A explicação de cada termo, abaixo, é da aula:

- Na fronteira **sintática**, o conhecimento só precisa ser **transferido**. As palavras já querem dizer a mesma coisa para os dois lados.
- Na **semântica**, é preciso **traduzir**. A mesma palavra tem significados diferentes.
- Na **pragmática**, é preciso **transformar**. Há interesses em jogo, e aceitar o conhecimento do outro obriga alguém a mudar o próprio trabalho.

```svg alt="Três faixas numeradas. Falta um formato, e um contrato resolve. Falta um significado, e é preciso ensinar e perguntar. Falta um acordo, e é preciso criar juntos" legenda="Leia de cima para baixo. A cada degrau a conversa fica mais cara, e o que resolvia o degrau de cima já não resolve."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><rect x="10" y="14" width="380" height="64" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><circle cx="42" cy="46" r="20" fill="#6aaeff"/><text x="42" y="52" font-size="18" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><text x="76" y="41" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Falta um formato</text><text x="76" y="64" font-size="15" fill="#a9b7c6" text-anchor="start">transferir: um contrato resolve</text><rect x="10" y="90" width="380" height="64" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><circle cx="42" cy="122" r="20" fill="#facc15"/><text x="42" y="128" font-size="18" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><text x="76" y="117" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Falta um significado</text><text x="76" y="140" font-size="15" fill="#a9b7c6" text-anchor="start">traduzir: ensinar e perguntar</text><rect x="10" y="166" width="380" height="64" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2"/><circle cx="42" cy="198" r="20" fill="#f472b6"/><text x="42" y="204" font-size="18" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><text x="76" y="193" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Falta um acordo</text><text x="76" y="216" font-size="15" fill="#a9b7c6" text-anchor="start">transformar: criar juntos</text></svg>
```

Isso dá um teste melhor do que "precisamos nos alinhar". Pergunte o que falta.

| O que você ouve | O que falta | Modo provável |
|---|---|---|
| "Preciso do número do lote no formato certo" | Um formato | Serviço |
| "Eles chamam de lote o que nós chamamos de gleba" | Um significado comum | Facilitação, ou colaboração curta |
| "Se a regra deles mudar, refazemos seis meses de trabalho" | Um acordo que mexe com os dois | Colaboração |
| "Sabemos o que fazer, mas nunca fizemos" | Prática | Facilitação |

A ligação entre as fronteiras de Carlile e os três modos é nossa. O artigo dele é anterior ao Team Topologies, e dele lemos só o resumo. O ponto que carregamos é prudente: usar um contrato para resolver uma briga de interesses equivale a mandar um formulário para uma discussão.

## Um serviço custa pouco onde a fronteira é estreita
Por que um serviço pode durar anos quase sem conversa? Carliss Baldwin oferece uma explicação vinda da economia. Imagine o trabalho de uma organização como uma rede de tarefas ligadas por transferências de material, energia e informação. Em alguns pontos a rede é densa: tudo depende de tudo. Em outros passa pouca coisa, bem definida. Baldwin chama estes últimos de **pontos de passagem estreitos** e observa que coincidem com as fronteiras dos módulos [@baldwin2007, p. 155].

Transformar uma transferência em uma troca formal exige três trabalhos: **definir** o que passa, **contar** e **compensar** [@baldwin2007, p. 164]. No ponto estreito, isso é barato. No meio do emaranhado, custa mais do que vale. A conclusão dela é que as regiões densas devem ficar em zonas sem transação, em que as pessoas trabalham sem cobrar cada favor [@baldwin2007, p. 155].

Traduzido para times: colaboração é a zona sem transação, e serviço é a transação no ponto estreito. "Vamos virar um serviço" só funciona se a fronteira já afinou. Quando ela ainda é grossa, forma-se uma fila em que cada pedido precisa de três reuniões para ser entendido. Tem nome de serviço, custo de colaboração e o prazo de nenhum dos dois.

::: exemplo Definir, contar e compensar o desenho de um lote
**Definir:** entram o endereço e a matrícula; sai o polígono com precisão de meio metro. **Contar:** pedidos por semana e tempo de resposta. **Compensar:** entre times da mesma prefeitura não há preço, mas há contrapartida: Obras avisa com duas semanas quando um projeto vai pedir mais de vinte lotes. Se Mapas não consegue escrever a primeira linha, ainda não é hora de servir.
:::

## Uma tese brasileira chegou perto do mesmo mapa por outro caminho
O vocabulário do Team Topologies não é o único. Em 2022, Leonardo Leite defendeu na USP uma teoria construída a partir de entrevistas com 37 profissionais, sobre como times de desenvolvimento e de infraestrutura se dividem. Ele encontrou quatro estruturas [@leite2022, p. 27 e 43-44]. Duas interessam aqui, porque descrevem interações:

- **Departamentos que colaboram**: os dois grupos trabalham próximos, com conversa aberta e tarefas compartilhadas.
- **Departamentos mediados por API**: o time de infraestrutura oferece uma plataforma, e o outro a usa sozinho.

São primos da colaboração e do serviço. A diferença está no que cada autor queria. O livro propõe um caminho. A tese pergunta o que acontece com quem está em cada situação. Na amostra dela, os quatro casos que tinham adotado a plataforma por inteiro eram de alto desempenho de entrega. Entre os dez de colaboração, três eram [@leite2022, p. 51 e 57]. Nas entrevistas, a colaboração sem fim apareceu ligada a duas queixas que se repetiam: gente de infraestrutura sobrecarregada e responsabilidades borradas, em que ninguém sabe o que esperar do outro [@leite2022, p. 76].

Não leia isso como prova de que servir é melhor. São poucos casos, escolhidos para dar variedade, e nenhuma das organizações com plataforma tinha menos de 200 pessoas [@leite2022, p. 57]. Empresas maiores e mais maduras podem ter, ao mesmo tempo, plataforma e bom desempenho. O que a tese acrescenta ao nosso assunto é o retrato do custo de uma colaboração que ninguém encerrou: cansaço e dúvida sobre quem faz o quê.

## Três vizinhos que se confundem com os modos
**Consultoria não é facilitação.** Quem presta consultoria pode resolver o problema e ir embora com o conhecimento. Quem facilita mede o próprio sucesso pelo que o outro faz depois.

**Fila de pedidos não é serviço.** Se cada uso exige que alguém do outro lado leia, interprete e responda, há uma pessoa no caminho, e a espera dela é a sua. Um serviço no sentido do Team Topologies se usa com interação mínima [@keyconcepts].

**Reunião frequente não é colaboração.** Dois times que se reúnem toda terça para trocar notícias estão se informando. Colaborar é produzir algo juntos, com um resultado que nenhum faria só.

# imagine
## O quebra-cabeça tem figura na caixa, e o trabalho não tem
As três imagens acertam o fim de cada modo. A mesa se desfaz quando a figura aparece, a água segue correndo, a professora solta a mão. Elas também escondem coisas importantes.

**No quebra-cabeça, dá para ver quanto falta.** Em uma colaboração entre times, a figura não vem na caixa. É possível trabalhar semanas e descobrir que as peças eram de dois jogos. Por isso a data de fim precisa vir com uma pergunta de saída, como veremos.

**A água da torneira tem gente atrás.** O sossego de quem abre a torneira é o trabalho de quem acorda quando a bomba falha. Um serviço bom faz esse trabalho sumir da vista de quem usa, e muitas vezes também da vista de quem aprova o orçamento.

**A professora de natação já sabe nadar, e a aluna quer aprender.** Entre times, nem sempre. Às vezes quem ensina só conhece a própria piscina. Às vezes quem deveria aprender foi inscrito por outra pessoa.

# preveja
## Achamos que falta vontade, e quase sempre falta base
Um time não adota a prática que outro ensinou. A explicação que surge primeiro é a motivação: "eles não querem mudar". Gabriel Szulanski testou essa intuição em um estudo de 1996 que virou referência. Ele reuniu 271 questionários sobre 122 transferências de boas práticas dentro de oito empresas, ouvindo quem ensinava, quem recebia e uma terceira pessoa [@szulanski1996, p. 27 e 32].

As três barreiras que mais pesaram eram de conhecimento. Primeiro, a falta de **capacidade de absorção** de quem recebe: sem uma base mínima, a pessoa não reconhece o valor do que ouve nem consegue aplicá-lo. Depois, a **ambiguidade causal**: ninguém sabe dizer por que a prática funciona. Por fim, uma **relação difícil** entre os dois lados. A falta de motivação de quem recebia pesou bem menos: 0,18, contra 0,53 da absorção [@szulanski1996, p. 35-36].

::: limite O tamanho real da amostra
Os pesos vêm de uma técnica que precisa de respostas completas, e só 87 das 271 observações entraram na conta principal. O autor refez a análise com 142 e a ordem das três primeiras se manteve; avisou também que só elas são estáveis [@szulanski1996, p. 36]. As empresas se ofereceram para participar e foram orientadas a preferir transferências em que houve dificuldade [@szulanski1996, p. 32], então o estudo descreve bem o que trava, e não com que frequência trava. Tudo foi medido por opinião.
:::

Para o seu plano, a consequência é concreta. Antes de marcar uma facilitação, pergunte o que o time já sabe fazer sozinho. Se a resposta for "quase nada disso", o prazo de quatro semanas é um desejo.

## Documento economiza tempo, e conversa melhora a qualidade
Outra previsão comum: um bom documento substitui a conversa. Martine Haas e Morten Hansen examinaram 182 times de vendas de uma consultoria que preparavam propostas para clientes. Usar documentos prontos **economizou tempo** e não melhorou a qualidade. Receber conselho de colegas experientes **melhorou a qualidade** e não economizou tempo. As duas formas de conhecimento faziam trabalhos diferentes [@haas2007, p. 1133].

E havia um custo escondido. Documento que exigia muito retrabalho anulava a economia: o ganho da qualidade do documento e a perda do retrabalho tinham quase o mesmo tamanho, 0,36 e −0,40 [@haas2007, p. 1148]. São dados de uma empresa, medidos em um só momento e pela percepção dos times.

A tradução para os modos é nossa. Serviço é a forma organizada do documento: ótimo para ir mais rápido em algo já entendido. Se a sua dor é qualidade em um problema novo, um portal melhor não a resolve.

## Quem oferece costuma achar que vai melhor do que quem usa acha
Pergunte aos dois lados de uma relação se ela funciona. A previsão razoável é que as respostas sejam parecidas, porque os fatos são os mesmos. Em uma dissertação da Universidade Técnica de Munique, Niklas Reiter fez uma pergunta desse tipo sobre o trabalho de arquitetura corporativa em quatro empresas alemãs. No índice de recomendação, que vai de −100 a 100, as próprias pessoas arquitetas se deram 91. Os times que recebiam o apoio deram −29 [@reiter2019, p. 141].

São 21 pessoas, e o número exato tem pouco valor. A distância, porém, é do tamanho que muda uma decisão. Uma explicação modesta é que quem oferece vê o esforço, e quem usa vê o resultado. Outra é que os dois avaliam relações diferentes: um pensa que está facilitando, e o outro queria um serviço. Por isso a revisão de um cartão começa por quem usa, e quem oferece fala depois.

## Achamos que as relações acabam sozinhas
Marthe Berntzen e colegas acompanharam por um ano e meio um programa de software norueguês na área de transporte público. Fizeram 37 entrevistas e observaram 118 reuniões. Entre os eventos que mapearam, contaram o que aconteceu com as formas de coordenação entre times: reuniões, papéis e ferramentas [@berntzen2023, p. 1 e 27].

```svg alt="Treze formas de coordenação criadas, quatro ajustadas e duas encerradas em um ano e meio" legenda="Cada bloco é uma reunião, um papel ou uma ferramenta. Para cada uma que acabou, nasceram mais de seis."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="14" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">formas de coordenação em um ano e meio</text><text x="14" y="70" font-size="15" fill="#e6edf3" text-anchor="start">criadas</text><rect x="112" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="131" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="150" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="169" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="188" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="207" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="226" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="245" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="264" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="283" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="302" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="321" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="340" y="50" width="14" height="28" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="373" y="71" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">13</text><text x="14" y="126" font-size="15" fill="#e6edf3" text-anchor="start">ajustadas</text><rect x="112" y="106" width="14" height="28" rx="3" fill="#facc15" stroke="none" stroke-width="0"/><rect x="131" y="106" width="14" height="28" rx="3" fill="#facc15" stroke="none" stroke-width="0"/><rect x="150" y="106" width="14" height="28" rx="3" fill="#facc15" stroke="none" stroke-width="0"/><rect x="169" y="106" width="14" height="28" rx="3" fill="#facc15" stroke="none" stroke-width="0"/><text x="202" y="127" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">4</text><text x="14" y="182" font-size="15" fill="#e6edf3" text-anchor="start">encerradas</text><rect x="112" y="162" width="14" height="28" rx="3" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="131" y="162" width="14" height="28" rx="3" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="164" y="183" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">2</text></svg>
```

Foram 13 criadas, quatro ajustadas e duas encerradas. As autoras explicam o acúmulo pelo crescimento do programa, que ganhava clientes e times [@berntzen2023, p. 27]. Elas citam também o caminho contrário: em outro programa, que passou a ter times autônomos, as formas de coordenação caíram de 27 para 14 [@berntzen2023, p. 27].

O estudo fala de mecanismos, e não dos três modos, e é um caso só. A pista serve mesmo assim. Criar uma reunião tem dono, motivo e aplauso. Encerrar não tem nenhum dos três, a menos que alguém tenha marcado a data no dia em que ela nasceu.

## O meio do prazo vale mais do que o fim
Se um grupo tem seis semanas para um trabalho, a intuição imagina um avanço contínuo. Connie Gersick observou oito grupos reais, com prazos de sete dias a seis meses. Cada um partiu de uma ideia fixada logo na primeira reunião e seguiu nela, sem grandes mudanças, até a **metade exata** do prazo. Ali houve uma virada: o grupo largou a abordagem antiga, procurou ajuda de fora e montou o plano que levaria até o fim [@gersick1988, p. 16-17].

A leitura dela é que o meio funciona como um despertador: faz notar que o tempo é limitado [@gersick1988, p. 34]. O próprio artigo se apresenta como gerador de hipóteses, com uma única pessoa analisando os dados [@gersick1988, p. 36]. Trinta e seis anos depois, Fisher, Jang e Hackman publicaram um experimento em que mexeram no relógio da sala, fazendo-o andar mais rápido ou mais devagar. Grupos que mudaram de fase muito cedo ou muito tarde foram pior do que os que mudaram perto do meio. Os que se saíram bem paravam por instantes para conversar sobre o uso do tempo [@fisher2024].

```svg alt="Linha do tempo da colaboração entre Obras e Mapas: começo na semana 14, revisão na semana 17, fim na semana 20" legenda="A revisão cai no meio do prazo. É quando ainda há tempo de mudar de caminho e já se aprendeu algo."
<svg viewBox="0 0 400 196" font-family="system-ui"><rect width="400" height="196" fill="#0f1419"/><path d="M30 96H370" stroke="#a9b7c6" stroke-width="6" stroke-linecap="round"/><circle cx="30" cy="96" r="13" fill="#6aaeff"/><text x="12" y="60" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">semana 14</text><text x="12" y="138" font-size="15" fill="#e6edf3" text-anchor="start">começo</text><circle cx="200" cy="96" r="13" fill="#facc15"/><text x="200" y="60" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">semana 17</text><text x="200" y="138" font-size="15" fill="#e6edf3" text-anchor="middle">revisão</text><circle cx="370" cy="96" r="13" fill="#f472b6"/><text x="388" y="60" font-size="16" fill="#f472b6" text-anchor="end" font-weight="700">semana 20</text><text x="388" y="138" font-size="15" fill="#e6edf3" text-anchor="end">fim</text><text x="200" y="176" font-size="15" fill="#a9b7c6" text-anchor="middle">na metade, o plano ainda pode mudar</text><circle class="pulso" r="6" fill="#ffffff"><animateMotion dur="5s" repeatCount="indefinite" path="M30 96H370"/></circle></svg>
```

Daí a linha do cartão que diz "revisão em 15 minutos na semana 17". A colaboração vai da semana 14 à 20, e a 17 é a metade. Uma colaboração sem data de fim não tem metade, e por isso não tem despertador.

# rodar
## O momento de trocar de modo aparece no ritmo das mudanças
A parte curta comparou custos quando já se sabe o que construir. O caso interessante é o anterior: o contrato ainda muda. Trocar cedo demais obriga a refazer o serviço a cada descoberta. Trocar tarde demais paga reuniões que já não ensinam nada. Existe um ponto no meio, e ele pode ser observado.

Chame de $c$ as horas semanais de colaborar, $m$ as de manter o serviço, $K$ as de construí-lo e $r$ as horas para acomodar **uma** mudança no contrato depois de pronto. Seja $\lambda(t)$ o número esperado de mudanças por semana, que cai conforme os times aprendem. Se a troca acontece na semana $s$, o custo até o horizonte $H$ é

$$ T(s) = c\,s + K + m\,(H-s) + r\int_{s}^{H}\lambda(t)\,dt $$

::: teorema A regra do ritmo
Se $\lambda$ é contínua e decrescente e se $\lambda(0) > (c-m)/r > \lambda(H)$, existe um único melhor momento $s^{*}$, e nele
$$ \lambda(s^{*}) = \frac{c-m}{r} $$
O custo de construir $K$ não muda o momento. Ele só decide se vale a pena trocar.
:::

::: demonstracao Derivar e olhar o sinal
A derivada é $T'(s) = c - m - r\,\lambda(s)$, porque a derivada da integral em relação ao limite inferior é $-\lambda(s)$. Como $\lambda$ decresce, $T'$ cresce. Em $s=0$ ela é negativa, pela primeira desigualdade; em $s=H$ é positiva, pela segunda. Uma função contínua e crescente que vai do negativo ao positivo se anula em um só ponto, $s^{*}$. Antes dele o custo cai, depois dele sobe, logo é o mínimo. $K$ desaparece ao derivar. Trocar compensa se $T(s^{*}) < c\,H$, o custo de colaborar até o fim, e só nessa comparação $K$ pesa. $\blacksquare$
:::

A conta é da aula. O raciocínio de esperar enquanto a informação ainda vale é conhecido em economia. O que ela acrescenta é um sinal que os times conseguem **contar**: quantas vezes, na última quinzena, a definição combinada precisou mudar.

Com 20 horas de colaboração, 1 de manutenção e 40 horas por mudança, o corte é $19/40 = 0{,}475$ por semana. Quase uma mudança a cada duas semanas. Suponha que o ritmo comece em duas mudanças por semana e caia pela metade a cada certo número de semanas, a "meia-vida" da descoberta. O horizonte é de um ano, 52 semanas, e construir custa 120 horas.

Com meia-vida de quatro semanas, dá para achar a resposta sem fórmula: o ritmo é 2 no começo, 1 na semana 4 e 0,5 na semana 8, já perto do corte. A tabela traz três velocidades, comparando troca por troca, em semanas inteiras.

| Meia-vida da descoberta | Melhor semana para trocar | Mudanças por semana nesse momento | Horas no ano, trocando ali | Horas no ano, servindo já |
|---|---|---|---|---|
| 2 semanas | 4 | 0,50 | 306 | 403 |
| 4 semanas | 8 | 0,50 | 439 | 634 |
| 8 semanas | 17 | 0,46 | 696 | 1.085 |

Nunca trocar custa $20 \cdot 52 = 1{.}040$ horas, em qualquer das três linhas.

```svg alt="Curva azul que cai de duas mudanças por semana até quase zero em vinte semanas. Ela cruza a linha vermelha do corte, em 0,475, perto da semana 8, onde está escrito trocar aqui" legenda="Siga a curva azul. Acima da linha vermelha, colaborar sai mais barato do que refazer. Abaixo dela, servir sai mais barato."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">mudanças no contrato por semana</text><path d="M46 34V196H392" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M46 158.0H390" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 6"/><polyline points="46.0,36.0 63.0,61.5 80.0,82.9 97.0,100.9 114.0,116.0 131.0,128.7 148.0,139.4 165.0,148.4 182.0,156.0 199.0,162.4 216.0,167.7 233.0,172.2 250.0,176.0 267.0,179.2 284.0,181.9 301.0,184.1 318.0,186.0 335.0,187.6 352.0,188.9 369.0,190.1 386.0,191.0" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M187.0 158.0V196" stroke="#facc15" stroke-width="2.5"/><circle cx="187.0" cy="158.0" r="7" fill="#facc15"/><text x="384" y="146.0" font-size="15" fill="#fb8b8b" text-anchor="end">corte: 0,475</text><text x="112" y="86" font-size="15" fill="#6aaeff" text-anchor="start">o contrato se acalma</text><text x="46" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">0</text><text x="114" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><text x="182" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><text x="250" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">12</text><text x="318" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">16</text><text x="386" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">20</text><text x="179.03199999999998" y="186" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">trocar aqui</text><text x="218" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">semanas de colaboração</text></svg>
```

Refaça a linha do meio. Trocando na semana 8, colaborar custa $8 \cdot 20 = 160$ horas, construir custa 120, manter por 44 semanas custa 44, e ainda são esperadas 2,9 mudanças a 40 horas, perto de 115. A soma dá 439.

Compare as linhas. Quando a descoberta é rápida, com meia-vida de duas semanas, o melhor é trocar na semana 4. Quando é lenta, com oito, o melhor é esperar até a 17. Nos três casos o ritmo no momento certo é quase o mesmo, perto de meia mudança por semana. A data muda muito, e o sinal quase não muda. É por isso que o cartão da parte curta traz os dois: uma data para ninguém esquecer e uma condição para decidir.

Olhe também a última coluna da tabela, na linha de baixo. Com descoberta lenta, servir **já** custa 1.085 horas, mais do que colaborar o ano inteiro, 1.040. Publicar cedo demais pode ser pior do que nunca publicar.

::: limite Onde a conta engana
Os números são inventados, e três coisas ficaram de fora. O serviço pode atender um terceiro time, o que aumenta muito o valor de trocar. Uma mudança depois de pronto pode custar 4 ou 400 horas, conforme quem já depende dela. E, se ninguém registra as mudanças, o ritmo cai só no papel.
:::

## Duas semanas calmas ainda não provam que o contrato se acalmou
A regra do ritmo pede para contar mudanças, e contagens pequenas enganam. Suponha que o ritmo verdadeiro ainda seja o do corte, 0,475 por semana, e que as mudanças cheguem ao acaso, sem uma puxar a outra. A chance de passar $w$ semanas sem nenhuma é $e^{-0{,}475\,w}$, pelo modelo de Poisson, o mais usado para eventos raros e independentes.

| Semanas sem mudança | Chance de ver isso mesmo no ritmo do corte |
|---|---|
| 2 | 39% |
| 4 | 15% |
| 6 | 6% |

Duas semanas de silêncio, portanto, acontecem com frequência por sorte. Para que o silêncio seja um sinal forte, com menos de 5% de chance de ser acaso, seriam precisas pouco mais de seis semanas. Quase ninguém pode esperar tanto, e nem precisa. A decisão de trocar de modo é reversível, então vale agir com um sinal mais fraco e **manter a contagem depois**: se o serviço nascer e as mudanças voltarem, a relação volta a colaborar.

O modelo tem um furo conhecido. Mudanças de contrato vêm em grupo, porque uma descoberta puxa outra. Com eventos agrupados, o silêncio engana ainda mais. Uma defesa é olhar para o motivo além do número: se a última mudança veio de um caso que nunca tinha aparecido, ainda há casos por aparecer. Outra é provocar o contrato: antes de publicar, os dois times passam uma manhã tentando quebrá-lo com os pedidos mais estranhos do ano anterior.

## Ensinar também tem hora de parar, e ela depende da base
Na facilitação, o benefício vem depois. Suponha que cada semana de aula custe 10 horas, somando os dois times, e que dominar a prática valha 12 horas por semana pelo resto do ano. A habilidade cresce depressa no começo e devagar depois. A velocidade depende do que o time já sabia e de quem está com a mão na massa. Chame de $a$ essa velocidade: depois de $s$ semanas de prática, a habilidade é $1 - e^{-a\,s}$. Com $a = 0{,}25$ e dez semanas, são $1 - e^{-2{,}5}$, ou 92%.

A tabela compara todas as semanas possíveis de parada em um ano e mostra a que deixa mais horas ganhas, já descontadas as horas de aula.

| Time | Quanto aprende por semana | Melhor semana para parar | Habilidade nesse ponto | Saldo no ano |
|---|---|---|---|---|
| Com base | 0,25 | 10 | 92% | 444 horas |
| Sem base | 0,08 | 16 | 72% | 240 horas |
| Só vê fazer | 0,02 | 6 | 11% | 7 horas |

Três retratos. O time **com base** para na semana 10, já com 92% da habilidade, e o ano fecha com folga. O time **sem base** precisa de 16 semanas, chega a 72% e ganha pouco mais da metade: a falta de absorção de Szulanski virou horas. O terceiro time só **vê fazer**: quem facilita resolve, e ele assiste. O modelo manda parar na semana 6 com quase nada aprendido e quase nada ganho.

O terceiro caso é o mais comum quando há pressa. Cada entrega parece um sucesso, porque o problema foi resolvido. A habilidade não se mudou de time.

Repare ainda que o melhor momento de parar vem **antes** de saber tudo. Os 8% que faltam ao primeiro time custam mais em aulas do que valem. O fim de uma boa facilitação deixa a sensação de que daria para continuar.

## Quantas relações cabem em uma semana
Colaborar custa tempo dos dois lados, e o tempo de um time é o mesmo para todas as relações. Se $n$ times precisam se entender aos pares, há $n(n-1)/2$ pares. Com quatro times são 6; com oito, 28; com doze, 66. Dobrar os times mais que quadruplica as conversas possíveis.

Por isso o limite útil é sobre **quantas colaborações ao mesmo tempo** um time aceita. Se cada uma pede dez horas semanais de duas pessoas, três colaborações levam trinta horas, e o time de cinco pessoas perdeu quase uma pessoa inteira para conversas que, isoladas, pareciam razoáveis. O assunto geral do trabalho em andamento está em [aula:wip]. Aqui a regra de bolso da aula é uma colaboração por vez, duas em caso declarado, e a terceira só começa quando uma termina.

## Um serviço com gente no meio fica lento antes de ficar cheio
Falta olhar o caso mais comum de serviço que não é serviço: o pedido por fila, respondido por uma pessoa. Suponha que os pedidos cheguem sem hora marcada e que cada resposta demore ora mais, ora menos, em média $1/\mu$. Se chegam $\lambda$ pedidos por dia, a ocupação é $\rho = \lambda/\mu$. No modelo de fila mais conhecido, com uma pessoa atendendo e tempos de chegada e de resposta exponenciais, a espera média antes de ser atendido é

$$ W_q = \frac{\rho}{1-\rho}\cdot\frac{1}{\mu} $$

Com metade do tempo ocupada, o pedido espera o equivalente a uma resposta inteira. Com 80%, quatro. Com 95%, dezenove. O time de Mapas pode responder cada pedido em meia hora e, ainda assim, entregar em mais de um dia de trabalho, sem que ninguém esteja parado.

A fórmula é da teoria das filas, e o assunto pertence a [aula:little]. Interessa aqui o que ela diz sobre os modos. Um serviço automático tira a pessoa do caminho do pedido comum, e a ocupação dela deixa de aparecer na espera de quem usa. Um serviço por fila mantém a dependência e esconde a conversa. Por isso a pergunta "quantos pedidos precisaram de gente?" separa um serviço de verdade de uma colaboração feita por escrito, em câmera lenta.

# linhas
## O cartão de relação, campo por campo
O cartão que Mapas e Obras escreveram tem cinco linhas. Cada uma responde a uma pergunta que, sem resposta, vira conflito mais tarde.

| Campo | Pergunta que responde | Resposta fraca | Resposta que serve |
|---|---|---|---|
| Modo | Que conversa vamos ter? | "Parceria" | Colaboração |
| Para quê | O que nenhum de nós sabe hoje? | "Alinhar expectativas" | Como desenhar lote em área de encosta |
| Quem e quanto | Quanto isso custa por semana? | "Quem puder" | Duas pessoas de cada lado, dez horas no total |
| Fim | Quando paramos, e o que nos faria parar antes? | "Quando terminar" | Semana 20, ou três lotes seguidos sem mudar a regra |
| Saída | O que existe depois? | "Seguimos juntos" | Mapas oferece o desenho como serviço |

A linha **Fim** merece demora. Ela tem uma data e uma condição, e as duas fazem trabalhos diferentes. A condição diz quando a descoberta acabou. A data garante que alguém pergunte. Só a condição permite adiar para sempre; só a data obriga a parar no meio de algo bom. É a regra do ritmo em linguagem de time: três lotes sem mudar a regra é um jeito de medir que o contrato se acalmou.

A linha **Saída** é a que mais falta. Uma colaboração pode terminar de quatro maneiras, e todas são legítimas:

1. **Vira serviço**, porque o contrato ficou estável e mais gente quer usar.
2. **Vira conhecimento**, porque um dos lados aprendeu e segue sozinho.
3. **Vira um time só**, porque a troca nunca afinou. A fronteira estava no lugar errado, e a discussão continua em [aula:conway].
4. **Acaba**, porque se descobriu que o assunto não valia a pena. Isso é um resultado, e não um fracasso.

## O contrato de um serviço diz também o que ele não faz
Quando a saída é um serviço, a relação passa a morar em um documento. Um bom contrato cabe em uma página.

::: exemplo Contrato do serviço de desenho de lotes, versão 1 (fictício)
**O que faz.** Recebe endereço e matrícula. Devolve o polígono do lote com precisão de meio metro.

**O que não faz.** Áreas de encosta com inclinação acima de 30%. Para elas, abra uma conversa.

**Promessa.** Nove em cada dez pedidos respondidos em um minuto, das 7h às 19h.

**Mudança.** Campo novo pode aparecer sem aviso. Campo que sai é anunciado com oito semanas.

**Quando algo falha.** Canal de incidentes, resposta em trinta minutos no horário.

**Quem cuida.** Time de Mapas. Revisão a cada trimestre com quem usa.
:::

A segunda linha é a mais valiosa. Um serviço sem limite escrito convida todo mundo a trazer o caso estranho, e cada caso estranho é uma colaboração disfarçada. A linha manda o caso para o modo certo. A quinta linha reconhece algo que a pesquisa de campo encontrou: mesmo com uma plataforma automática, os times se falam para resolver incidentes, pedir novidades e tirar dúvidas. Leonardo Leite observou isso em sua tese na USP e concluiu que o desacoplamento entre os times não significa ausência de colaboração [@leite2022, p. 56]. Como escrever a promessa em números está em [aula:slo].

O contrato descreve o serviço. Skelton e Pais estendem a ideia ao time inteiro e chamam o resultado de API do time: o que ele possui, como avisa uma mudança, onde se pergunta, como prefere trabalhar, no que está trabalhando agora e no que vem depois [@skelton2019, cap. 3]. O serviço de lotes tem documentação. O time de Mapas tem? Uma página resolve, e o teste é barato: Zuleica pede a Obras que use a página por uma semana sem telefonar para ninguém de Mapas. Cada ligação que acontecer mesmo assim é uma linha que falta. É proposta de quem escreveu o livro, e não resultado medido.

## O direito já viu que o contrato explica só uma parte
A palavra contrato vem do direito, e o direito tem uma surpresa sobre ela. Em 1963, Stewart Macaulay foi perguntar a empresas como usavam contratos de verdade. Encontrou gente que descrevia bem **o que** seria entregue e planejava pouco o que fazer se algo desse errado. Encontrou também que as empresas raramente recorriam à lei para ajustar a relação ou resolver disputas [@macaulay1963].

Uma cena do estudo é quase a do nosso caso de Mapas e Obras. O comprador manda o pedido com as suas regras impressas no verso. O vendedor aceita em um formulário próprio, com outras regras no verso. Ninguém lê os versos. Os dois arquivam o papel e acreditam ter combinado tudo. Dez dos doze compradores entrevistados disseram que isso era frequente [@macaulay1963, p. 7 da reimpressão]. Professores de direito chamam a situação de batalha dos formulários.

O estudo é antigo, de um estado dos Estados Unidos, com a indústria no centro. Ele não diz que contratos são inúteis. Aponta que eles funcionam apoiados em algo que não está escrito: o interesse de continuar fazendo negócio e o hábito de telefonar antes de brigar.

Macaulay oferece ainda uma régua que serve para revisar qualquer cartão. Cada assunto de um acordo pode estar em quatro graus de planejamento [@macaulay1963, p. 4 da reimpressão]:

| Grau | Como aparece entre Mapas e Obras |
|---|---|
| Combinado de forma explícita | O prazo de resposta está escrito |
| Entendido pelos dois, sem estar escrito | Ninguém pede desenho na véspera de feriado |
| Cada um supõe uma coisa, e não disse | Mapas acha que encosta está fora; Obras acha que está dentro |
| Ninguém pensou no assunto | O que acontece se a pessoa que sabe sair de férias |

O terceiro grau é o perigoso, porque parece o segundo. Para achá-lo, peça a cada time que escreva sozinho a resposta de três perguntas: o que está fora, o que acontece quando atrasa e quem avisa quem. Compare as folhas.

Para serviços entre times, saem daí dois cuidados. O primeiro é ler juntos a parte de trás, ou seja, o que o serviço não faz e o que acontece quando falha. É ali que mora a discordância, porque a frente sempre parece boa. O segundo é não trocar relação por documento. Um contrato perfeito entre times que nunca se falaram quebra no primeiro caso que ele não previu.

## Facilitar bem é retirar a ajuda no ritmo certo
A educação estuda há décadas o que os times chamam de facilitação. O termo usado é **andaime** (*scaffolding*), o apoio que se monta ao redor de uma obra e que se desmonta quando ela para em pé. Janneke van de Pol, Monique Volman e Jos Beishuizen revisaram dez anos dessa pesquisa e encontraram três características comuns às várias definições [@vandepol2010, p. 274-275]:

- **Ajuste ao momento.** A ajuda se adapta ao que a pessoa sabe agora. Por isso começa com um diagnóstico.
- **Retirada gradual.** O apoio diminui com o tempo, no ritmo de quem aprende.
- **Passagem da responsabilidade.** No fim, quem aprende responde pela tarefa.

As autoras e o autor avisam que uma técnica isolada, como demonstrar ou fazer perguntas, só vira andaime quando as três estão presentes. Os poucos estudos sobre eficácia sugerem que funciona, e o maior obstáculo da área é medir [@vandepol2010, p. 271]. A pesquisa é sobre estudantes em sala de aula. Usá-la para times é uma analogia, e é mais precisa do que "vamos dar um treinamento".

O roteiro abaixo aplica as três ideias. É uma sugestão da aula, no caso de Acessibilidade e Obras.

| Semanas | Quem faz | Quem ajuda | Como saber que dá para avançar |
|---|---|---|---|
| 1 | Obras revisa um projeto sozinha | Acessibilidade só observa | O diagnóstico existe: três erros que se repetem |
| 2 e 3 | Acessibilidade e Obras revisam juntas | Alternam quem segura a caneta | Obras explica o motivo de cada correção |
| 4 e 5 | Obras revisa | Acessibilidade comenta depois | Menos de dois comentários por projeto |
| 6 | Obras revisa e ensina outro time | Acessibilidade só responde perguntas | Duas semanas sem pergunta nova |

A primeira linha costuma causar estranhamento: começar deixando errar. Sem ela, quem facilita ensina o que gosta de ensinar.

## A pessoa emprestada que ninguém devolveu
A colaboração entre Obras e Mapas terminou na semana 20, como o cartão mandava. O contrato saiu, e o serviço de encostas está no ar. Falta uma coisa que o cartão não previa: **Ciro**.

Ele é de Mapas e passou seis semanas na sala de Obras. Na 26, ainda está lá. Davi, de Obras, explica que é "por causa de uns casos finais". Zuleica, que chefia Mapas, abre chamados para o próprio funcionário.

Perguntaram a Ciro. A resposta dele é a melhor descrição do problema:

"Em Obras, eu resolvo encosta e vejo a escola ficar de pé. Em Mapas, volto para a fila de lote plano. O Davi me chama de 'nosso Ciro'. A Zuleica me chama de 'o Ciro que está em Obras'. Às terças tenho a reunião de equipe dos dois. Minha avaliação é da Zuleica, que não vê o que eu faço, e quem vê é o Davi, que não avalia. Se eu disser que quero voltar, Obras acha que abandonei. Se eu disser que quero ficar, Mapas acha que eu já fui."

### Todo mundo tem um bom motivo para não falar
Davi ganhou uma pessoa ótima sem pedir vaga, e a escola do morro abre em agosto. Zuleica está com quatro pessoas para o trabalho de cinco. Ela não cobrou, porque "Ciro estava feliz" e porque cobrar parece mesquinho entre colegas da mesma prefeitura. Nádia, que coordena os times, tirou a relação do registro quando o modo terminou, e a pessoa saiu junto. Nenhum quadro mostra Ciro.

A pesquisa olha para pessoas que vivem na fronteira. Andreas Richter e colegas estudaram 53 grupos de trabalho em cinco organizações de saúde. Quando quem fazia a ponte se identificava muito com o próprio grupo **e** com a organização inteira, a relação entre os grupos era mais produtiva; a primeira ligação sem a segunda não tinha o mesmo efeito [@richter2006]. Jennifer Marrone, Paul Tesluk e Jay Carson acharam o outro lado: atravessar fronteiras aumentava a sobrecarga de papel da **pessoa** que atravessava. No nível do time, onde muita gente dividia essa tarefa, a sobrecarga era menor [@marrone2007].

Lemos os resumos. Os grupos não são times de tecnologia, e são associações. Juntos, eles sugerem duas coisas para o cartão: a ponte precisa de um motivo maior do que uma das margens, e uma ponte de uma pessoa só cansa.

### Quem decide sobre Ciro?
Davi e Zuleica podem acertar entre eles, e provavelmente acertarão em silêncio, de novo. Ciro pode escolher sozinho, e a escolha dele vai parecer traição a um dos dois. A chefia pode mandá-lo de volta amanhã, e a escola perde um mês.

Nádia chamou os três para meia hora e pôs a pergunta na ordem certa. Primeiro, o trabalho: o que ainda precisa de Ciro em Obras? Sete casos, até 15 de agosto. Depois, a conta: Mapas está sem 40 horas por semana há seis semanas. Só então, a pessoa: "Ciro, o que você quer fazer depois de agosto? Não precisa responder aqui".

Combinaram três linhas. Ciro fica até 15 de agosto, e essa data está no registro. Nas sextas, alguém de Obras resolve um caso de encosta com ele ao lado, para que a sala não precise mais de um Ciro. Davi escreve, até lá, a parte da avaliação que só ele viu.

**O preço.** Obras pagou com meio dia por semana de uma engenheira. Zuleica descobriu que parte da fila de Mapas existia porque ela tinha evitado uma conversa. E Ciro respondeu dois dias depois que gostaria de mudar para Obras. Virou um pedido de transferência, com vaga e regra, e Mapas pode perdê-lo de vez. Era o que Zuleica temia quando decidiu não perguntar.

::: exercicio Devolver, transferir ou renovar
Uma pessoa do seu time está emprestada há quatro meses, sem data. Escreva a mensagem para a chefia do outro time, em até cinco frases, e a pergunta que faz à pessoa, em particular. Nenhuma das duas pode parecer cobrança de dívida.
:::
::: solucao
À chefia: "A Inara faz bem ao seu time, e eu deixei a data em branco em março. Isso é meu. Hoje a nossa fila tem 60 pedidos, e metade era dela. O que você ainda precisa dela, com nome e prazo? Proponho fechar uma data até sexta e escolher quem aprende o que ela faz". À Inara: "Você não precisa escolher um lado para mim. O que você quer estar fazendo daqui a um ano, e o que o empréstimo lhe deu que aqui não existe?".

**Correção, de 0 a 5.** Começa pelo trabalho que falta, e não pela posse da pessoa (1). Assume a parte própria no silêncio (1). Mostra o custo com número (1). Pergunta à pessoa em particular, sem pedir lealdade (1). Fecha data e quem aprende o trabalho (1).
:::

**Um degrau acima.** Quem é principal acrescenta uma linha ao cartão de colaboração: "quem volta, quando, e quem avalia enquanto isso". Uma diretora olha para o que tornou o empréstimo tão confortável. Pedir uma vaga na prefeitura leva cinco meses e três assinaturas. Pedir "o Ciro por umas semanas" leva um telefonema. Enquanto o caminho honesto for o mais caro, as áreas vão contratar pelo corredor, e as pessoas mais generosas serão a moeda.

## Encerrar é uma passagem, e passagens têm técnica
Na última reunião de uma colaboração, alguém diz "então é isso", e o conhecimento vai embora com as pessoas. Hospitais enfrentam esse momento todos os dias, quando um plantão entrega os pacientes ao outro, e estudaram como fazê-lo melhor.

O programa I-PASS organiza a passagem em cinco partes: gravidade do caso, resumo do paciente, lista de ações, o que pode acontecer e o que fazer se acontecer, e a **síntese de quem recebe**, que repete com suas palavras o que entendeu. Em um estudo com 32 hospitais, com treinamento e dezoito meses de acompanhamento, os eventos adversos ligados à passagem, relatados por residentes, caíram 47%. A presença das cinco partes nas passagens faladas subiu de 20% para 66% [@starmer2022].

::: limite Por que ler com cuidado
O desenho compara antes e depois, sem hospitais sorteados para ficar de fora, e os eventos foram relatados pelas próprias pessoas que faziam as passagens. Alguns autores prestaram consultoria a uma empresa que vende o método, e o artigo declara isso. Plantão médico também não é projeto de software. O que atravessa bem é a estrutura.
:::

A versão para times, com as mesmas cinco perguntas, cabe em meia página:

| No hospital | No fim de uma colaboração |
|---|---|
| Gravidade | O que quebra se isto parar amanhã? |
| Resumo | O que descobrimos, e o que tentamos e não funcionou? |
| Ações | O que ainda falta fazer, com nome e data? |
| E se acontecer | Que sinal diria que o contrato precisa mudar de novo? |
| Síntese de quem recebe | O outro time explica, sem ler, como vai usar |

A última linha é a que os times pulam. Perguntar "ficou claro?" produz um sim. Pedir que o outro time explique produz a dúvida que ninguém tinha percebido. A segunda linha tem uma parte rara: o que **não** funcionou. Sem ela, o próximo time refaz a tentativa.

## Paulo Freire já tinha feito a pergunta incômoda
Há uma tradição brasileira que olha para a facilitação pelo lado de quem a recebe. Em 1968, exilado no Chile, Paulo Freire escreveu *Extensão ou comunicação?* sobre o trabalho de agrônomos com camponeses na reforma agrária. Thelmely Torres-Rego, que analisa a obra, mostra o centro do argumento. A palavra *extensão* supõe que alguém estende o seu saber até quem não o tem. Para Freire, essa ideia carrega transmissão, doação e invasão cultural, e trata o outro como objeto. O trabalho educativo de verdade é **comunicação**: os dois lados se debruçam sobre o mesmo problema, e os dois saem sabendo mais [@torresrego2022, p. 87-88]. Lemos a análise, e não o livro.

O paralelo com times de tecnologia tem limites. Um time de produto não é uma comunidade camponesa, e o poder em jogo é outro. A pergunta, porém, atravessa bem. Muita facilitação chega com a prática pronta, o painel pronto e a meta de adoção. Quem recebe conhece as cheias do bairro, o cidadão que não tem CEP, o motivo da gambiarra que todos querem remover.

Szulanski e Freire discordam de um jeito que ajuda. Para Szulanski, a transferência trava porque falta base em quem recebe. Para Freire, a própria ideia de transferir já nasce torta, porque apaga o que o outro sabe. Se a prática está bem definida e o problema é o mesmo nos dois lugares, a pergunta de Szulanski é a melhor. Se o contexto de quem recebe muda a prática, a de Freire evita um erro caro: ensinar com perfeição a solução de outro problema. Um teste que serve às duas: na semana 3, o que Acessibilidade aprendeu com Obras? Se a resposta for "nada", a facilitação virou entrega.

## A objeção da teoria dos jogos: avisar o fim pode esfriar a cooperação
Esta aula insiste em marcar o fim. Existe um argumento sério contra. Se os dois lados sabem quando a relação acaba, por que se esforçar na última semana? E, sabendo que o outro não vai se esforçar na última, por que se esforçar na penúltima?

::: teorema Com fim conhecido, a cooperação se desfaz de trás para a frente
Dois times repetem $N$ vezes a mesma situação. Em cada vez, poupar esforço rende mais para quem poupa, seja qual for a escolha do outro. Se os dois são racionais, sabem que o outro é, e conhecem $N$, ninguém coopera em nenhuma rodada.
:::

::: demonstracao Da última rodada para a primeira
Na rodada $N$ não há futuro que recompense nada, e poupar esforço rende mais. Os dois poupam. Na rodada $N-1$, o que acontecerá em $N$ já está decidido e não depende do que se faz agora. Então a escolha se reduz à da rodada isolada, e de novo os dois poupam. O mesmo argumento vale para $N-2$, e assim até a primeira. $\blacksquare$
:::

É o argumento da **indução para trás**, clássico no dilema do prisioneiro repetido. Matthew Embrey, Guillaume Fréchette e Sevgi Yuksel reuniram os experimentos anteriores e fizeram um novo para ver se as pessoas agem assim. O retrato é intermediário. No começo muita gente coopera, e coopera mais quando o horizonte é longo e quando cooperar vale muito. Com a experiência, as pessoas aprendem a cooperar **até perto do fim** e a parar cada vez um pouco antes. O desmanche existe e costuma ser lento [@embrey2017].

A teoria também mostra a saída. Se a relação pode continuar, com chance $\delta$ de haver outra rodada, cooperar se sustenta quando o futuro pesa bastante. Chame de $R$ o ganho por rodada quando os dois cooperam, de $D$ o de quem se aproveita uma vez e de $P$ o ganho depois que a confiança acabou, com $D > R > P$. Cooperar sempre rende $R/(1-\delta)$. Trair rende $D + \delta P/(1-\delta)$. A primeira opção ganha quando

$$ \delta \ge \frac{D-R}{D-P} $$

Com $R=3$, $D=5$ e $P=1$, números inventados, o corte é 0,5. Agora leia os termos como times. O fim de **uma** colaboração não é o fim da relação. Mapas e Obras continuam na mesma prefeitura, e haverá outro assunto. O que esfria a cooperação é o fim sem depois. Por isso o cartão tem uma linha de saída ao lado da linha de fim: ela mantém o futuro na conversa.

A objeção deixa duas recomendações práticas. Ponha as tarefas que exigem mais esforço dos dois antes da metade, e reserve o fim para a passagem. E desconfie de colaborações entre grupos que nunca mais se verão, como uma consultoria externa na última semana de contrato. Ali a data sozinha trabalha contra você.

## As passagens entre modos, inclusive as de volta
Os textos sobre o tema costumam desenhar um caminho só: colaborar, depois servir. Na prática, a volta é tão importante quanto a ida.

| De | Para | O sinal | O risco de ignorar |
|---|---|---|---|
| Colaboração | Serviço | O contrato mudou menos do que o corte na última quinzena | Reunião que já não ensina nada |
| Serviço | Colaboração | Pedidos fora do contrato passam de um em cada cinco, por um mês | Fila de exceções tratada como fila de pedidos |
| Serviço | Facilitação | As dúvidas são sempre as mesmas três | Um suporte que responde para sempre |
| Facilitação | Nenhum | Duas semanas sem pergunta nova | Ajuda que vira dependência |
| Colaboração | Um time só | Duas renovações com o mesmo motivo | Dois times pagando por uma fronteira errada |

Os números da tabela são pontos de partida da aula, e não medidas de estudo. Troque pelos seus depois de observar um trimestre.

Para a primeira linha da tabela, o livro dá um critério curto: colaborar custa caro, e a colaboração que continua precisa se justificar pelo que descobre, pela capacidade que cria ou pela lacuna que cobre [@skelton2019, cap. 8]. Leve isso à agenda. Diante de cada reunião semanal entre dois times, pergunte: o que ainda estamos descobrindo aqui?

A volta do serviço para a colaboração encontra resistência, porque parece retrocesso. Um modelo de Sendil Ethiraj e Daniel Levinthal ajuda a defendê-la. Eles simularam a adaptação de sistemas divididos em partes. Dividir de menos torna a busca lenta e pode prender o sistema a uma solução ruim. Dividir **demais** é pior: as partes ignoram as ligações que ainda existem, mudam em ciclos e param de melhorar [@ethiraj2004]. É uma simulação, e outros resultados do mesmo artigo mudam quando se permite trocar partes inteiras. Mesmo assim, o recado combina com o que os times vivem: um contrato publicado sobre uma ligação que ninguém entendeu esconde o problema em vez de resolvê-lo.

# quebre
## Um serviço pronto que quase ninguém conseguiu usar
O governo britânico oferece um caso documentado, com números de um auditor independente. O serviço digital central, o GDS, criou o **Verify**: uma forma única de cada pessoa provar quem é para usar serviços públicos pela internet. Era o desenho perfeito de um serviço no sentido desta aula. Um time constrói, todos usam, ninguém repete o trabalho.

Em 2014, a expectativa era ter mais de cem serviços de ministérios ligados até 2016. Em outubro de 2016, a previsão caiu para 43 em abril de 2018. Em fevereiro de 2017 havia **12**, e nove deles mantinham outra porta de entrada aberta [@nao2017, p. 42].

O que deu errado? O National Audit Office lista causas que falam de fronteira. As pessoas nem sempre conseguiam se registrar. Mesmo com o registro certo, alguns ministérios não conseguiam casar a identidade recebida com os cadastros antigos deles. O contrato entregava uma identidade verificada, e o que os ministérios precisavam era reconhecer uma pessoa que já estava nos seus sistemas. Eles acabavam pagando por programas novos de casamento de dados, e o GDS não acompanhava quantas identidades eram aceitas do outro lado [@nao2017, p. 43].

A lição principal do auditor cabe no nosso vocabulário. O GDS poderia ter feito mais no começo para entender como os serviços existentes identificavam e guardavam os dados de seus clientes [@nao2017, p. 45]. Faltou colaboração antes do serviço. A fronteira parecia estreita vista do centro, e era grossa vista dos ministérios.

::: limite O que esse caso não prova
Um caso não mostra que serviços centrais falham. No mesmo relatório aparecem plataformas menores do GDS, como a de envio de mensagens, e o próprio auditor concentrou a análise no Verify por causa do tamanho e do risco. Também houve causas que não são de interação, como o atraso geral dos serviços digitais e os incentivos de preço. E o relatório é de 2017: ele descreve aquele momento, e não o que veio depois.
:::

## Quem se fala pouco acha depressa e leva devagar
A melhor evidência que encontramos sobre distância entre times e tempo de entrega vem de uma pesquisa sobre redes. Morten Hansen estudou 120 projetos de novos produtos em 41 divisões de uma grande empresa de eletrônicos. Mediu quão próximas eram as relações entre as divisões e quanto tempo cada projeto levou até chegar ao mercado [@hansen1999, p. 82].

O resultado tem duas metades. Relações **fracas**, de contato raro, ajudavam a encontrar conhecimento útil em outros lugares. Quando esse conhecimento era pouco complexo, os projetos andavam mais rápido. Quando era muito complexo, relações fracas atrasavam, porque transferir algo difícil de escrever pedia proximidade [@hansen1999, p. 82].

Leia de novo com os três modos na mão. Para o que é pouco complexo e está documentado, manter distância é uma vantagem: ela poupa o tempo de cultivar relações. Para o que é complexo, a distância cobra em meses. O estudo não fala de modos, e a ponte é nossa. Ele oferece o que o livro não tem: medida de tempo e uma condição que inverte o sinal.

A cautela é do próprio autor. O efeito foi medido sobre o tempo de desenvolvimento, e pode ser outro sobre custo ou qualidade do produto [@hansen1999, p. 106]. É uma empresa só, nos anos 1990.

## O livro propõe, e a pesquisa ainda não testou
O Team Topologies é a origem dos três nomes. O livro é de dois consultores experientes, reúne casos de empresas e propõe um vocabulário. O que se sabe sobre a eficácia dele?

Um grupo de pesquisa do Brasil e da Espanha publicou em 2023 um trabalho que se apresenta como teste de uma teoria sobre estruturas de times de DevOps, com resultado positivo: das 34 hipóteses geradas, 11 foram examinadas a fundo. Leia o método com atenção. Os dados da confirmação vieram de capítulos do próprio livro Team Topologies e de uma entrevista com Manuel Pais, um dos autores do livro, que também assina o artigo [@alves2023, p. 1 e 13-14]. É um exercício útil de coerência entre duas teorias. Não é observação de times.

Do artigo vem, por outro lado, uma frase valiosa de Pais: imaginar que todo mundo deve colaborar com todo mundo é ingênuo, porque colaborar é caro, reduz a capacidade dos times e funciona como um investimento, que precisa de participantes, motivo e objetivo mensurável [@alves2023, p. 21-22].

A tese de Leite marca a diferença com cuidado. O livro diz como as coisas **deveriam** ser; a pesquisa dele resume como elas **são**. Nas 37 entrevistas, feitas na maior parte com pessoas em times no Brasil, os times que davam apoio técnico a outros existiam. O que não aparecia era o prazo para sair, que Skelton e Pais recomendam [@leite2022, p. 63]. O fim marcado, que esta aula defende, é portanto uma recomendação com bons motivos, e não um retrato do que as empresas fazem.

Uma revisão publicada em 2026 olhou o campo vizinho, o da engenharia de plataforma. Reuniu 88 fontes e contou menos de uma dúzia de artigos revisados por pares, em veículos de boa reputação, que tratam do tema diretamente. O resto vem de fundações, fornecedores e pesquisas de mercado [@anjum2026]. A revisão tem um único autor, que trabalhava em uma empresa, como o próprio artigo declara, e reconhece o viés de fornecedores nas fontes.

## Doze times que pararam de se reunir porque já se conheciam
Um programa de software para um órgão público, chamado de Omega na pesquisa, durou de 2008 a 2012 e chegou a ter 12 times em paralelo, com 175 pessoas. Dingsøyr, Moe e Seim reconstruíram o que aconteceu com a coordenação [@dingsoyr2018].

No começo havia fóruns e reuniões marcadas de todo tipo: encontros entre líderes, seminários no almoço, discussões técnicas. O principal ganho, contam as pessoas, foi descobrir **quem sabe o quê**. Depois disso, várias reuniões deixaram de ser necessárias. Quem precisava de algo ia direto à pessoa, ou juntava três colegas em frente ao quadro. Os autores leem as reuniões marcadas como condição para as conversas espontâneas que vieram depois.

O caso corrige um exagero possível desta aula. A colaboração do início comprou uma coisa que não aparece no contrato: relações. Se alguém tivesse proibido as reuniões por falta de "produto", o programa teria perdido o mapa das pessoas. Ao mesmo tempo, ele confirma a ideia principal: as reuniões acabaram quando cumpriram a função.

O contexto pesa. Todas as pessoas dividiam um espaço aberto, e a coleta foi feita depois do fim, com entrevistas em grupo sobre um programa escolhido por ser considerado bem-sucedido [@dingsoyr2018]. Em times remotos, a passagem da reunião para a conversa de corredor não acontece sozinha.

## Um caso brasileiro em que os papéis sumiram e voltaram
O Brasil Participativo é a plataforma do governo federal em que qualquer pessoa pode propor e votar políticas públicas. Foi desenvolvida em conjunto por um laboratório da Universidade de Brasília e pela Presidência. Bruna Pinos de Oliveira, que participou do projeto, estudou três fases dele em uma dissertação de 2026 [@oliveira2026].

Na primeira fase, em 2023, o time era pequeno e descobria o que a plataforma podia fazer. Havia um fluxo de trabalho e um mapa de papéis para todos. Na segunda, o projeto cresceu, e esses acordos deixaram de ser aplicados ou ficaram incompletos: cada grupo passou a ter o próprio quadro e o próprio plano. Na terceira, a partir de 2025, o fluxo e o mapa foram refeitos, um quadro único passou a reunir as tarefas de todos os times, e o planejamento voltou a ser conjunto [@oliveira2026, p. 52-56].

Uma pessoa do projeto conta que antes a comunicação corria direto por aplicativo de mensagens, e que com o quadro integrado tudo ficou em sincronia [@oliveira2026, p. 54]. Na mesma fase apareceu um time com papel de habilitador: o de redação técnica, que documentava a plataforma e ajudava órgãos federais a criar os próprios processos. O pedido repetido virou ensino, e outros times ficaram livres para o que só eles faziam.

::: limite O que esse caso permite dizer
A autora avaliou o próprio projeto, embora tenha levado cada resultado a grupos de participantes, que corrigiram várias classificações dela para pior. Muita coisa mudou ao mesmo tempo entre as fases, inclusive o tamanho e o objetivo. O estudo não usa os três modos. A leitura de que a descoberta, o crescimento sem acordo e a volta do acordo contam a história de um modo que mudou sem aviso é nossa.
:::

## A plataforma ajuda a pessoa e atrapalha a entrega?
A pesquisa DORA de 2024 perguntou sobre plataformas internas, a forma mais comum de serviço entre times de software. Quem usava uma tinha produtividade individual 8% maior e desempenho de time 10% maior. No mesmo conjunto de dados, a vazão de entregas era 8% **menor** e a estabilidade das mudanças, 14% **menor** [@dora2024, p. 49].

Dois resultados tocam o nosso assunto. Onde as pessoas conseguiam fazer suas tarefas sem depender de um time de apoio, a produtividade era 5% maior [@dora2024, p. 51]. E onde eram **obrigadas** a usar só a plataforma para tudo, a vazão caía 6% [@dora2024, p. 53]. Serviço que se usa sem conversa ajuda. Serviço que proíbe a conversa e a alternativa, não.

Os próprios autores oferecem mais de uma explicação e não escolhem. Uma delas inverte a seta: times com muita instabilidade e esgotamento podem criar plataformas justamente para tentar sair dessa situação [@dora2024, p. 54]. É um questionário respondido por profissionais, em um só momento, e 89% diziam usar alguma plataforma, com definição ampla [@dora2024, p. 50]. Trate os percentuais como pista de direção.

## O que cada modo faz de ruim quando dá certo
Os riscos mais comentados são os do fracasso. Os menos comentados vêm do sucesso.

**Serviço que dá certo pode deixar quem usa sem saber.** Leite registrou, em três ou mais entrevistas de cada vez, que a plataforma virava mágica para quem desenvolve: confiança demais, culpa na plataforma por qualquer erro e dificuldade para resolver o que era do próprio programa. Também registrou que as pessoas ficavam com conhecimento muito ligado àquela empresa, o que é ruim para elas, e não para a empresa [@leite2022, p. 78]. A estratégia encontrada foi decidir, caso a caso, quanto do funcionamento interno mostrar.

**Colaboração que dá certo cria duas pessoas insubstituíveis.** O conhecimento novo mora na dupla que fez a descoberta. Quando ela se desfaz sem registro, o segundo time que precisa daquilo começa do zero.

**Facilitação que dá certo desaparece dos relatórios.** O resultado aparece no número do outro time. Em avaliações por entrega, quem ensina fica com uma lista vazia. Se a organização quer facilitação, precisa contá-la pelo que o time ajudado passou a fazer, e reconhecer o nome de quem ajudou.

## Quem perde com a escolha do modo
Escolher o modo é também distribuir custo e poder, e a distribuição raramente é discutida.

"Vocês agora são um serviço" pode ser uma forma educada de transferir trabalho sem transferir gente. O time que serve passa a responder por disponibilidade, dúvidas e versões antigas, por tempo indefinido. Se a construção foi orçada e a manutenção não, a conta chega em plantões.

"Vamos colaborar" pode ser imposto por quem tem mais força. Se um lado propõe todas as pautas e o outro refaz o trabalho a cada encontro, o nome correto é encomenda.

"Vamos facilitar" pode soar como um diagnóstico de incapacidade. Inês Goldberg, em dissertação de 2025 com revisão de 106 artigos e 21 entrevistas com gerentes de projeto no Brasil, encontrou, entre os elementos ligados à transferência de conhecimento, poder falar abertamente e pedir ajuda [@goldberg2025]. Onde pedir ajuda conta pontos contra a pessoa, nenhum plano de aula funciona. Lemos o resumo do trabalho.

Uma prática simples de equilíbrio é perguntar aos dois lados, em separado, na revisão do meio: quem está pagando mais por esta relação, e isso foi combinado?

# agora
## Na segunda-feira: uma hora para o mapa de relações
Este roteiro cabe em uma hora, com uma pessoa de cada time.

1. **Dez minutos, em separado.** Cada time lista com quem se relaciona e escreve, para cada relação, o modo, o motivo e o fim. Sem combinar antes.
2. **Dez minutos, juntando.** Coloquem as listas lado a lado. Marquem as relações que só um lado listou e as que têm modos diferentes. São as primeiras a conversar.
3. **Quinze minutos, sobre as colaborações.** Para cada uma: quantas vezes a definição combinada mudou nas últimas duas semanas? Se ninguém sabe, comecem a anotar hoje.
4. **Quinze minutos, sobre os serviços.** Quantos pedidos do último mês precisaram de conversa? Se passou de um em cada cinco, o contrato tem um buraco.
5. **Dez minutos, para os cartões.** Escrevam o cartão das duas relações mais caras. As outras esperam a semana que vem.

O passo 1 em separado importa. Se os times escreverem juntos desde o início, a diferença de modo some da folha e continua na rotina.

**Quando não usar os três nomes.** Dois times que se sentam lado a lado e se resolvem em cinco minutos não precisam de cartão. Em uma crise, primeiro se resolve o incidente; o modo se escreve depois. E se o problema é que um time tem trabalho para o dobro das pessoas, nenhum modo corrige isso: a conversa é sobre capacidade.

## A conversa de quinze minutos quando os modos não batem
O passo 2 quase sempre encontra uma relação em que cada lado escreveu um modo. A tentação é discutir quem está certo. Os dois estão, cada um com a própria folha. Este roteiro ajuda a sair do impasse, e as falas são exemplos.

1. **Leiam em voz alta o que cada um escreveu**, sem comentar. "Nós escrevemos serviço, com fila e cinco dias." "Nós escrevemos colaboração, toda terça."
2. **Cada lado diz o que esperava e não recebeu.** "Esperávamos alguém de vocês na sala." "Esperávamos pedidos completos na fila." A diferença deixa de ser de caráter.
3. **Perguntem o que falta.** Um formato, um significado, um acordo ou prática? Se os dois lados derem respostas diferentes, fiquem com a mais cara: tratar uma dúvida de significado como se fosse de formato custa mais do que o contrário.
4. **Escolham o modo dos próximos trinta dias**, e só deles. Prazo curto diminui o medo de errar.
5. **Digam em voz alta quem paga.** "São dez horas por semana, seis nossas e quatro de vocês." Se a conta não fechar para um dos lados, a reunião seguinte é com quem decide prioridade.

Evite dois finais comuns: "vamos ver como vai", que devolve a relação ao hábito, e o modo escolhido por quem tem o cargo mais alto na sala, que os times vão cumprir na folha e contornar na semana.

## Um registro de relações preenchido
O registro abaixo é o de Santa Aurora, depois da conversa da semana 14. Ele cabe em uma tela, e só uma pessoa precisa mantê-lo. Os dados são fictícios.

| Relação e assunto | Modo | Custo por semana | Data de decisão | O que decide | Saída prevista |
|---|---|---|---|---|---|
| Licenças e Mapas, lote plano | Colaboração vencida | 20 h | Semana 15 | O contrato mudou no último mês? | Serviço de desenho |
| Obras e Mapas, lote em encosta | Colaboração | 10 h | Semana 20, revisão na 17 | Três lotes sem mudar a regra | Serviço, versão 2 |
| Licenças e Nuvem, hospedagem | Serviço | 1 h | Fim do trimestre | Pedidos fora do contrato | Segue |
| Obras e Acessibilidade, projetos | Facilitação | 8 h | Semana 17 | Menos de dois comentários por projeto | Obras segue sozinha |

Leia a tabela pela coluna do custo. Mapas gasta parte de trinta horas semanais em duas colaborações, o que explica por que o time parece lento em tudo o mais. A coluna **data de decisão** existe até para o serviço, que não termina: nessa data se revisa o contrato. E repare no que o registro não tem: cor, nota ou porcentagem de saúde. Quem quiser saber como vai uma relação pergunta aos dois times.

O registro também envelhece. Se em dois trimestres seguidos ninguém tomar uma decisão olhando para ele, encerre-o. Ele é uma relação como as outras.

## Exercícios

::: exercicio 1. Dê o nome
Diga o modo mais provável e o que falta entre os times: (a) Finanças pede toda semana ao time de Dados a mesma lista, com filtros diferentes; (b) Aplicativo e Segurança não sabem ainda como autenticar quem não tem celular próprio; (c) um time novo precisa escrever testes e nunca escreveu; (d) dois times discordam sobre quem deve guardar o endereço do cidadão.
:::

::: solucao
(a) Serviço: falta um formato, com os filtros como parte do pedido. (b) Colaboração: ninguém sabe a resposta. (c) Facilitação: falta prática. (d) Nenhum dos três resolve sozinho. Há interesse em jogo, a fronteira pragmática de Carlile. Uma colaboração curta pode desenhar as opções, e a decisão precisa de alguém com autoridade sobre os dois; veja [aula:board].
:::

::: exercicio 2. O corte da sua equipe
Colaborar custa 12 horas por semana, manter o serviço custará 2, e cada mudança no contrato depois de pronto custa 25 horas. Qual é o corte? Nas últimas quatro semanas a definição mudou 3, 2, 2 e 1 vezes. É hora de trocar?
:::

::: solucao
Corte: $(12-2)/25 = 0{,}4$ mudança por semana. O ritmo observado caiu de 3 para 1, e ainda está acima do corte. Ainda não. Se continuar a cair, uma quinzena com no máximo uma mudança dará 0,5 por semana, perto do limite, e será o momento de escrever o contrato em rascunho. Quatro números são pouco para estimar um ritmo, então combine também uma data para decidir com o que houver.
:::

::: exercicio 3. E se o conserto fosse barato?
No exercício anterior, a equipe encontra um modo de mudar o contrato gastando 5 horas em vez de 25. O que acontece com o corte? O que isso diz sobre técnica e organização?
:::

::: solucao
O corte sobe para $10/5 = 2$ por semana. O ritmo atual, 1, já está abaixo, e servir agora é melhor. Uma melhoria técnica, como aceitar duas versões do contrato ao mesmo tempo, mudou a hora certa de uma decisão organizacional. Quem trata as duas conversas em salas separadas perde essa opção.
:::

::: exercicio 4. O terceiro usuário
Mapas construiu o serviço para Licenças, com 120 horas de construção e 1 hora semanal. A colaboração com Licenças custava 4 horas por semana. Na semana 10, Obras passa a usar o serviço também, e a colaboração com Obras custava 6 horas. Em que semana o serviço se paga? Compare com a situação sem Obras.
:::

::: solucao
Sem Obras, a economia é de 3 horas por semana, e o serviço empata na semana 40. Com Obras, até a semana 10 a economia acumulada é 30. Faltam 90. A partir daí a economia é de $3 + 6 = 9$ por semana, supondo que a manutenção não aumente: mais 10 semanas. Empata na semana 20. O segundo usuário cortou o tempo pela metade. A suposição da manutenção é a mais frágil: cada usuário novo traz dúvidas e pedidos.
:::

::: exercicio 5. Prove a regra ao contrário
Suponha que o ritmo de mudanças **aumente** com o tempo, porque o ambiente está ficando mais instável. O ponto em que $\lambda(s) = (c-m)/r$ ainda é o melhor momento de trocar?
:::

::: solucao
Não. Com $\lambda$ crescente, $T'(s) = c - m - r\lambda(s)$ é decrescente: começa positiva e fica negativa. O ponto em que ela se anula é um **máximo** de custo, o pior momento. O mínimo fica em uma das pontas: trocar já ou nunca. Compare $T(0)$ com $c\,H$. A lição: antes de aplicar a regra, confira se a descoberta está mesmo convergindo. Se as mudanças crescem, o problema é o ambiente ou a fronteira, e esperar não ajuda.
:::

::: exercicio 6. O peso do depois
No jogo repetido da parte "Linha a linha", com $R=3$, $D=5$ e $P=1$, cooperar se sustenta quando $\delta \ge 0{,}5$. (a) O que acontece com o corte se aproveitar-se do outro render 9 em vez de 5? (b) Uma consultoria externa está na última semana de um contrato sem renovação. Que valor de $\delta$ descreve o caso, e o que você mudaria? (c) Por que o mesmo argumento pesa menos entre dois times da mesma empresa?
:::

::: solucao
(a) O corte sobe para $(9-3)/(9-1) = 0{,}75$: a tentação maior exige um futuro mais provável. (b) $\delta$ perto de zero, abaixo de qualquer corte. Duas mudanças ajudam: pagar uma parte depois da passagem, quando o time que recebe conseguir explicar e usar sozinho, ou trazer a passagem para antes do fim, enquanto ainda há trabalho junto. (c) Porque a relação continua em outros assuntos, a reputação circula e há uma chefia comum. O $\delta$ que conta é o da convivência inteira, e não o daquela colaboração. A ressalva: em empresas com muita rotatividade, ele também cai.
:::

::: exercicio 7. Questão de qualificação
O Hospital Jacarandá, fictício, criou um time de Dados que serve oito times clínicos e administrativos. Dados de um semestre, inventados: 420 pedidos; 95 fora do contrato; tempo mediano de resposta de 2 dias dentro do contrato e 19 fora dele. O time de UTI diz que "o serviço não funciona" e responde por 60 dos 95 pedidos fora do contrato. O time de Dados diz que "a UTI não lê a documentação". Uma pessoa da UTI passou quatro semanas com Dados em março; naquele mês, os pedidos fora do contrato vindos da UTI caíram de 12 para 3, e voltaram a 11 em maio. A direção quer obrigar todos a usar só o portal. Escreva uma recomendação de até duas páginas, com o que os dados sustentam, o que falta saber e como você saberia.
:::

::: solucao
**Mais de uma resposta se defende.** O que se avalia é o raciocínio.

*O que os dados mostram.* 23% dos pedidos estão fora do contrato (95 de 420), e 63% desses vêm de um só time. Sem a UTI, seriam 35 pedidos fora do contrato. O portal serve bem a sete times. A média do conjunto esconderia isso.

*O que a passagem de março sugere.* A queda durou enquanto a pessoa estava lá. Duas leituras: houve aprendizado que ela não conseguiu levar ao resto da UTI, ou houve alguém fazendo os pedidos por dentro, sem que fossem contados. A primeira pede facilitação com mais pessoas; a segunda, uma colaboração para mudar o contrato. O número não separa as duas.

*Recomendação defensável A.* Abrir uma colaboração de seis semanas entre Dados e UTI sobre os pedidos fora do contrato, com revisão na terceira, e duas saídas possíveis: contrato novo para leitos críticos, ou um time de dados dentro da UTI. Manter o serviço para os demais.

*Recomendação defensável B.* Classificar primeiro os 60 pedidos por tipo, em uma semana. Se três tipos cobrirem a maioria, mudar o contrato já, sem colaboração longa.

*O que não se sustenta.* Obrigar o uso do portal. A pesquisa DORA associou a exclusividade a menos vazão, e aqui a obrigação só tiraria os 95 pedidos da conta: eles virariam planilhas e telefonemas. Em uma UTI, isso é um risco para pacientes.

*Para saber mais.* Pedir a duas pessoas que classifiquem os 60 pedidos em separado. Perguntar à pessoa que voltou o que ela parou de conseguir fazer. Ver se o tempo fora do contrato mudou em março.

*Critérios de correção (10 pontos).* Isolar o efeito da UTI (2). Dar as duas leituras de março (2). Ligar o modo ao que falta entre os times (2). Marcar fim e saída (1). Rejeitar a obrigação com argumento, e não só com citação (1). Dizer que dado mudaria a recomendação (1). Reconhecer o custo para a UTI e para Dados (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Relações com fim marcado terminam mais, e terminam melhor, do que relações sem fim?

**Método.** Em uma organização com pelo menos vinte colaborações em curso, sorteie metade para receber o cartão com fim, condição e revisão no meio. A outra metade segue como está e recebe o cartão depois. Acompanhe por dezesseis semanas.

**Dados.** Quantas terminaram ou mudaram de modo por decisão registrada; horas semanais declaradas pelos dois lados; mudanças no contrato por quinzena; e, oito semanas após o fim, se o que foi descoberto continua em uso e por quem.

**Ameaças à validade.** Os times conversam, e o cartão se espalha para quem não foi sorteado. A resposta sobre horas muda porque alguém perguntou. Terminar não é o mesmo que terminar bem, e por isso o último dado é indispensável. Vinte relações só mostram diferenças grandes: trate como estudo piloto e diga isso no título.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Apoio | Quanto confiar |
|---|---|---|
| Quando a incerteza cresce, regras cedem lugar à conversa | Pesquisa clássica de organizações, retomada em software | Bom, em geral |
| Transferir prática trava mais por falta de base do que de vontade | Um estudo com oito empresas que escolheram casos difíceis | Médio |
| Documento poupa tempo e conselho melhora a qualidade | 182 times de uma consultoria | Médio, em um setor |
| Distância entre times acelera o que é pouco complexo e atrasa o que é complexo | 120 projetos de uma empresa de eletrônicos, nos anos 1990 | Médio, sobre tempo |
| Formas de coordenação se acumulam | Um caso longo, e outro na direção contrária | Pista |
| Grupos mudam de rumo no meio do prazo | Oito grupos, e um experimento recente que apoia em parte | Médio |
| Os três modos melhoram a entrega | Experiência dos autores e relatos | Em aberto |

A última linha não é motivo para largar o vocabulário. Ele resolve um problema real, que é duas pessoas usarem a mesma palavra para coisas diferentes. É motivo para não prometer resultado.

::: debate Toda colaboração precisa mesmo acabar?
**Sim**, dizem os autores do Team Topologies: colaborar é trabalhar junto por um período definido, para descobrir coisas novas [@keyconcepts]. Manuel Pais trata a colaboração como investimento, com objetivo mensurável [@alves2023, p. 21-22].

**Nem sempre**, responde a teoria de Baldwin. Há regiões em que as trocas são densas e complexas, e ali o melhor é não criar fronteira [@baldwin2007, p. 155]. Uma colaboração permanente e intensa pode ser saudável, desde que se reconheça o que ela é: um time só, com dois nomes.

**Depende de quem conta**, sugere o trabalho de Leite. Ele encontrou times de apoio técnico sem prazo, em organizações reais [@leite2022, p. 63]. Podem ser relações esquecidas. Podem ser consultas de especialista que ninguém tem como internalizar, como uma auditoria de acessibilidade por ano.

A posição da aula: toda colaboração precisa de uma **data de decisão**. A decisão pode ser continuar. O que ela não pode é acontecer sem que ninguém tenha escolhido.
:::

## Problemas em aberto
::: aberto O que sobra depois que quem ensinou vai embora?
Em 2026, Ehikioya Obode e colegas entrevistaram dezesseis pessoas que atuam como agile coaches para entender como elas preparam a continuidade depois da saída. Surgiram três frentes: fixar práticas, passar a posse e ajustar a cultura. Os próprios autores avisam que o modelo descreve o que essas pessoas pensam e pretendem, e não o que aconteceu nas organizações [@obode2026]. Seis anos antes, um estudo norueguês com dezenove coaches já mostrava um trabalho espalhado por motivação, estratégia, conhecimento e estrutura, sem descrever o depois [@stray2020]. **Falta** voltar aos times seis e doze meses mais tarde. **Método:** escolher uma prática observável, como testes escritos por entrega, e comparar a trajetória de times antes, durante e depois. **Ameaça:** quem aceita ser visitado um ano depois costuma ser quem deu certo.
:::

::: aberto Dá para medir o ritmo da descoberta sem perguntar?
A regra desta aula depende de contar mudanças no contrato. Registros de versão, mensagens e pedidos poderiam dar essa conta sozinhos. **Pergunta:** o ritmo de mudanças nos arquivos da fronteira entre dois times prevê o retrabalho depois que vira serviço? **Dado:** histórico de repositórios abertos com dois grupos identificáveis. **Ameaça:** arquivo que muda pouco pode ser estável ou abandonado. **O que mudaria a conclusão da aula:** se o retrabalho dependesse quase todo do número de usuários, a regra deveria trocar o ritmo pela quantidade de quem depende.
:::

::: aberto Como mudam os modos quando um dos lados é um agente de IA?
Um agente responde a qualquer hora, sem fila, e pode fazer um serviço mal documentado parecer bom. Também pode responder com segurança sobre um contrato que já mudou. Não encontramos, nesta busca, estudo que compare os três modos com e sem agentes entre os times. **Pergunta que cabe em um mestrado:** quando a dúvida passa a ser respondida por um agente, o time que oferece o serviço deixa de saber onde o contrato é confuso? **Dado:** dúvidas feitas ao agente e mudanças no contrato, antes e depois. A pesquisa DORA dá um motivo para se preocupar: não coletar retorno de quem usa a plataforma teve efeito negativo [@dora2024, p. 51].
:::

## Leve isto para a próxima conversa entre times
**Que modo é este, na sua cabeça e na minha?** Escrevam em separado antes de responder.

**O que ainda não sabemos?** Se a lista está vazia, a colaboração acabou e ninguém avisou.

**Quem continua carregando isto quando a reunião terminar?** O nome dessa pessoa precisa aparecer no contrato, no orçamento e no agradecimento.
