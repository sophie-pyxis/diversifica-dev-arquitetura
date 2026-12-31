# ideia
## Um caminho é uma afirmação sobre o que aconteceria
"Existe caminho do Servidor A até o alvará" parece uma constatação sobre um desenho. Ela só interessa a alguém porque diz algo sobre o mundo: *se o Servidor A parar, o alvará pode atrasar*. O caminho é a forma curta. A frase no condicional é o conteúdo.

::: definicao Rastreio de uma promessa, nesta aula
Três coisas escritas juntas:
1. a **promessa**, com quem promete, a quem, o quê, em que prazo;
2. as **peças** de que ela precisa, sejam pessoas, decisões, informações ou máquinas;
3. as **ligações**, cada uma com o significado, quem confirmou e quando.

O rastreio está **certo** se, para cada peça, a resposta que o desenho dá à pergunta "o que acontece se isto parar?" é a que as pessoas daquele ponto dariam.
:::

Por essa definição, um desenho bonito pode estar errado, e uma folha com seis linhas pode estar certa. Ela também diz como conferir: tire uma peça no papel e pergunte a quem trabalha ali.

[aula:archimate] tratou das frases, uma por uma. Aqui interessa o que se ganha e o que se perde quando elas se encadeiam. O elo entre a tarefa e o código, dentro de uma equipe, está em [aula:rastrearmudanca]; o que acontece quando um requisito muda no meio do caminho, em [aula:requisitos].

## "Sustenta" quer dizer pelo menos três coisas
A folha de Vale do Ipê juntou todas as relações em uma palavra. Foi uma boa decisão para uma sexta-feira. Para usar a folha de novo, separe os sentidos:

- **Precisa de.** Sem o Cadastro Único, a consulta de endereço não acontece.
- **É ajudado por.** Sem o aviso por mensagem, a vistoria acontece do mesmo jeito, com mais gente fora de casa.
- **Pode usar no lugar de.** O Servidor C cobre o A.

Três setas iguais no papel, três respostas diferentes quando a peça para: *para*, *piora*, *continua*. A maior parte dos erros de leitura de um rastreio nasce daqui, e a seção "Veja acontecer" mostra o tamanho da diferença com os números da prefeitura.

## A promessa também tem letra miúda
"Alvará em 2 dias" cabe em um cartaz. Um rastreio precisa de mais. Dois dias contados de quando? Úteis? Para todo pedido ou para os de baixo risco? O que conta como resposta: um "sim", um "não", um "falta documento"?

No Brasil, boa parte dessas perguntas tem endereço na lei. A Lei 13.460, de 2017, manda os órgãos públicos divulgarem uma **Carta de Serviços ao Usuário**. Para cada serviço, ela deve trazer, entre outras coisas, os documentos exigidos, as **principais etapas** do processamento e a previsão do **prazo máximo** [@lei13460, art. 7º, § 2º]. Leia de novo. A lei pede a promessa e o esqueleto do rastreio na mesma folha. Quem trabalha em órgão público talvez já tenha metade do trabalho feito e publicado, com o nome de outra coisa.

O prazo pode ter outro peso. O Decreto 10.178, de 2019, trata da liberação de atividades econômicas no governo federal: vencido o prazo sem resposta conclusiva, o pedido é aprovado pelo silêncio, com exceções [@dec10178, art. 10]. A contagem começa quando todos os elementos necessários foram apresentados [@dec10178, art. 12]. Para municípios, a regra só vale em certas condições, como a de o próprio município decidir se vincular a ela [@dec10178, art. 1º, § 1º]. Se Vale do Ipê tiver feito isso, uma peça parada não atrasa o alvará: ela o **concede** sem que Ivone tenha olhado. A promessa quebra para o outro lado. Quem responde se a regra se aplica é a procuradoria do município. O que cabe à arquitetura é perguntar antes de desenhar.

## De onde veio a ideia de ligar a meta à máquina
A linguagem ArchiMate nasceu descrevendo produtos, serviços, processos e aplicações. O **porquê** ficava de fora. Dick Quartel, Wilco Engelsman e colegas propuseram em 2009 uma linguagem para metas e requisitos, alinhada a ela, argumentando que havia pouco apoio para registrar a motivação por trás de uma arquitetura [@quartel2009]. É dessa linha de trabalho que vêm as caixas de objetivo que hoje ficam no alto do quadro.

Adina Aldea e colegas levaram a ideia ao planejamento: da meta à capacidade, da capacidade às peças que a realizam, das peças aos projetos. As próprias autorias avisam que a proposta precisava de mais validação [@aldea2015, p. 358]. Fotis Kitsios e colegas modelaram a estratégia de uma pequena empresa e concluíram que o desenho ajudou a gerência a decidir. O material veio de entrevistas com o presidente da empresa, e o artigo reconhece que as outras camadas não foram desenhadas [@kitsios2022]. São demonstrações de que dá para fazer. Nenhuma das duas mede se quem fez decidiu melhor do que quem não fez.

Há uma lacuna mais antiga, na outra ponta. Julia Mucha e colegas revisaram 77 artigos sobre a ligação entre um requisito e a sua **origem**: a conversa, a ata, a lei. Essa metade foi muito menos estudada do que a que vai do requisito ao código [@mucha2024]. Para a prefeitura, a origem é a pergunta: quem prometeu dois dias, em que reunião, e olhando para que número? Sem isso, ninguém sabe se a promessa pode mudar.

## Um rastreio é um argumento, e argumentos têm dois tipos de passo
Outra comunidade trabalha há décadas com cadeias que sobem até uma afirmação: a de quem precisa convencer um regulador de que um avião ou um marca-passo é seguro. Ela chama a peça de *caso de garantia*. No alto, a afirmação. Embaixo, a evidência. No meio, os passos.

John Rushby, do SRI International, faz uma distinção que serve inteira para a folha da prefeitura. Há passos de **evidência**, que ligam uma ideia a algo observado no mundo, e que se pesam: a evidência é boa o suficiente? E há passos de **raciocínio**, que ligam afirmações a outra afirmação, e que se conferem pela lógica: se todas as de baixo são verdadeiras, a de cima **tem** de ser? [@rushby2015, p. 7]

Olhe a folha com esses óculos. "O Cadastro Único roda no Servidor A" é evidência: alguém foi ver. "Se o endereço e a vistoria estão prontos, a análise acontece em cinco horas" é raciocínio, e tem um buraco: e se Ivone estiver de férias? O rastreio comum desenha os dois tipos com a mesma seta. Resultado: discute-se se o servidor é mesmo aquele, o que se resolve em um minuto, e ninguém discute se as peças de baixo são **suficientes**.

Daí sai a melhor pergunta para uma revisão, e ela cabe em qualquer encontro de setas: *"suponha que tudo o que está embaixo funcionou. O que ainda poderia impedir o que está em cima?"*. Cada resposta é uma peça que falta.

Rushby lembra também por que isso precisa de gente de fora: temos a tendência de procurar o que confirma a nossa ideia, e o melhor contrapeso que ele conhece é submeter o argumento a vários leitores com pontos de vista diferentes [@rushby2015, p. 7]. Quem desenhou a folha é a última pessoa que vai achar o que falta nela.

## O que cabe às vizinhas
| Pergunta | Aula |
|---|---|
| Que lacunas entre hoje e a meta merecem dinheiro? | [aula:lacuna] |
| Como abrir um número em partes que somam? | [aula:arvore] |
| Quem espera por quem, sem ter combinado? | [aula:dependencia] |
| Como uma falha se espalha e se alimenta? | [aula:cascata] |
| Quanto tempo a organização aguenta sem cada coisa? | [aula:bia] |

Esta aula fica com uma promessa e o caminho até ela: o que as setas permitem concluir, com que força, e o que acontece quando alguém percebe que uma seta vale dinheiro.

# imagine
## O fio elétrico acerta no caminho e engana na certeza
**Onde a imagem acerta.** O mesmo fio responde a duas perguntas. Da lâmpada para o disjuntor: *por que apagou?* Do disjuntor para a lâmpada: *o que apago se desligar?* São investigações diferentes sobre o mesmo desenho, e quase todo rastreio útil serve às duas.

**Onde engana.** A eletricidade não mente. Se a lâmpada acende, o fio está inteiro. Em uma organização, a luz às vezes acende porque alguém correu com uma vela. O alvará sai no prazo, e ninguém nota que Ivone ligou para o cartório por conta própria. O resultado bom não prova que o caminho do papel funcionou.

**O que esconde.** A geladeira da vizinha está na mesma linha, e a vizinha não sabe. Quem desliga o disjuntor não a avisa, porque não a vê. Em todo rastreio há alguém que depende do ponto e não participou do desenho. A pergunta mais barata desta aula é: **quem perceberia a falta disto antes de nós?**

E a casa tem mais um segredo: atrás da parede, dois circuitos que parecem separados passam pelo mesmo cano. O exercício da reserva, na primeira passada, tinha dois servidores que se cobriam. Se os dois estão no mesmo cano, a cobertura é um desenho.

# preveja
## "Cada passo é confiável, então o caminho é confiável"
Pergunte a cinco pessoas se a parte delas funciona. Todas dirão que sim, e com razão: cada uma acerta 95 vezes em 100. O caminho inteiro acerta $0{,}95^5 \approx 77$ em 100. Com vinte passos, 36.

Jeffrey Pressman e Aaron Wildavsky ficaram conhecidos por usar essa conta para explicar por que programas de governo com o apoio de todos não saíam do papel. A ideia virou um clássico e atraiu duas respostas que valem mais que a conta.

Elinor Bowen mostrou que o modelo muda quando se admitem outras regras da probabilidade: tentar de novo, juntar várias aprovações em um pacote, aproveitar que um sim puxa o outro. Com isso, a chance de sucesso sobe bastante [@bowen1982]. Ernest Alexander foi mais duro. A "prova" depende das suposições escolhidas, não havia base empírica para as probabilidades usadas, e o modelo descreve um tipo especial de processo [@alexander1989]. Lemos os dois resumos, e não o livro original.

A lição fica melhor com as três vozes. Multiplicar mostra que passos bons podem formar um caminho ruim. Não diz que o seu caminho é ruim. Para isso, é preciso saber quais passos são tentados de novo, quais falham juntos e quais têm alguém atento.

## "Quanto mais perto do objetivo, mais importante"
Analisar pedido está a um passo da promessa; o Servidor A, a quatro. A intuição manda proteger o que está perto. Só que distância é uma propriedade do **desenho**. Se alguém dividir "Consultar endereço" em três caixas, o servidor fica a seis passos, e nada mudou na prefeitura.

O que dá peso a uma peça é outra coisa: o que acontece quando ela some, com que frequência some e quanto tempo leva para voltar. A primeira passada usou "quatro passos" para convencer Otília, e funcionou, porque o contraste era entre quatro e nenhum. Entre quatro e dois, o número de passos não decide nada.

## "Se a média cabe no prazo, a promessa cabe"
A soma das médias dos passos dá 14,5 horas úteis. O prazo é de 16. Parece folga. A seção "Veja acontecer" mostra que, com esses mesmos passos, um pedido em cada quatro atrasa.

## "Quem não tem caminho até a meta pode ser cortado"
É a previsão mais perigosa, porque o desenho parece prová-la. A ausência de caminho tem três explicações: a peça é dispensável; a ligação existe e ninguém anotou; ou ela serve a uma promessa que não está na folha. A folha só cobre três promessas da prefeitura. A cena de "Agora você" começa quando alguém esquece isso com o orçamento na mão.

# rodar
## O mesmo desenho dá cinco pontos críticos ou um
Volte às seis linhas da folha. Tire uma peça de cada vez e pergunte se o alvará ainda sai em dois dias. A resposta depende de como você lê o encontro de duas setas em "Analisar pedido".

| Peça retirada | Se a análise precisa do endereço **e** da vistoria | Se um **ou** outro é suficiente |
|---|---|---|
| Servidor A | para | continua |
| Cadastro Único | para | continua |
| Consultar endereço | para | continua |
| Fila de vistoria | para | continua |
| Analisar pedido | para | para |
| **pontos únicos** | **5** | **1** |

Cinco ou um, com as mesmas caixas e as mesmas setas. Ivone tinha dito que precisa das duas coisas; por isso a primeira coluna é a certa. O desenho não sabia. Se a folha não registrar a frase dela, daqui a seis meses alguém lerá a segunda.

::: teorema O que "existe caminho" garante, e o que não garante
Em um desenho sem círculos, chame de *base* as peças em que nada chega. Uma peça funciona se não foi retirada e se as que chegam a ela satisfazem a sua regra: **todas** funcionam, na regra "e", ou **alguma** funciona, na regra "ou".

1. Se todas as regras são "e", toda peça com caminho até a promessa é um ponto único: retirá-la derruba a promessa.
2. Se todas as regras são "ou", uma peça é ponto único se, e só se, **todo** caminho da base até a promessa passa por ela.
:::
::: demonstracao
**1.** Retire a peça $x$ e siga um caminho dela até a promessa. A peça seguinte tem $x$ entre as que chegam a ela, e a sua regra pede todas; logo, não funciona. A próxima cai pelo mesmo motivo. Passo a passo, a queda chega à promessa.

**2.** Com "ou", uma peça que não é da base funciona exatamente quando alguma das que chegam a ela funciona. Descendo de uma em uma, isso acontece exatamente quando existe um caminho de alguma peça da base até ela só com peças presentes. Retirar $x$ derruba a promessa quando não sobra caminho nenhum sem $x$, isto é, quando todos passavam por $x$.
:::

A primeira passada, no exercício da reserva, ensinou a cobrir uma peça com o dedo e procurar um caminho. O teorema diz quando esse gesto é válido: ele responde à leitura "ou". Na leitura "e", o gesto acha caminhos que não servem para nada. **Antes do dedo, escreva um "e" ou um "ou" ao lado de cada encontro de setas.** São poucos encontros. Na folha da prefeitura, é um só.

```svg alt="Dois desenhos iguais, com a caixa Endereço riscada: no da esquerda o encontro das setas é E, e o alvará para; no da direita é OU, e o alvará continua" legenda="Compare só o círculo. Ele é a frase que Ivone disse na reunião e que a folha não guardou."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="10" y="14" width="180" height="40" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="100.0" y="39.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Alvará: para</text><path d="M100 76L100.0 63.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M100 54L105.0 63.0L95.0 63.0z" fill="#a9bdd3"/><rect x="10" y="78" width="180" height="40" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="100.0" y="103.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Analisar pedido</text><circle cx="100" cy="140" r="19" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="100" y="145" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">E</text><path d="M54 176L80.3 159.7" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M88 155L83.0 164.0L77.7 155.5z" fill="#a9bdd3"/><path d="M146 176L119.7 159.7" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M112 155L122.3 155.5L117.0 164.0z" fill="#a9bdd3"/><rect x="8" y="178" width="90" height="46" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="53.0" y="206.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Endereço</text><rect x="104" y="178" width="90" height="46" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="149.0" y="206.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Vistoria</text><path d="M36 188l34 26M70 188l-34 26" stroke="#fb8b8b" stroke-width="3" opacity=".8"/><rect x="210" y="14" width="180" height="40" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="300.0" y="39.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Alvará: continua</text><path d="M300 76L300.0 63.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M300 54L305.0 63.0L295.0 63.0z" fill="#a9bdd3"/><rect x="210" y="78" width="180" height="40" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="300.0" y="103.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Analisar pedido</text><circle cx="300" cy="140" r="19" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="300" y="145" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">OU</text><path d="M254 176L280.3 159.7" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M288 155L283.0 164.0L277.7 155.5z" fill="#a9bdd3"/><path d="M346 176L319.7 159.7" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M312 155L322.3 155.5L317.0 164.0z" fill="#a9bdd3"/><rect x="208" y="178" width="90" height="46" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="253.0" y="206.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Endereço</text><rect x="304" y="178" width="90" height="46" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="349.0" y="206.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Vistoria</text><path d="M236 188l34 26M270 188l-34 26" stroke="#fb8b8b" stroke-width="3" opacity=".8"/><path d="M200 12V228" stroke="#475569" stroke-width="2"/><text x="200" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">as mesmas caixas, sem o endereço</text></svg>
```

## Os menores estragos que derrubam a promessa
Com a reserva instalada, a lista de pontos únicos encolhe, e fica incompleta: ela não conta que A e C podem cair juntos. Engenheiras de segurança resolvem isso com uma pergunta diferente. Em vez de "que peça derruba?", perguntam: **"que conjuntos de peças derrubam, sem nenhuma sobra?"**. Enno Ruijters e Mariëlle Stoelinga, em uma revisão de mais de 150 artigos sobre árvores de falhas, chamam esses conjuntos de *cortes mínimos*: retire qualquer elemento de um deles, e o que resta já não derruba o sistema. Um conjunto com poucos elementos aponta uma fragilidade [@ruijters2015, p. 6].

Para a prefeitura com reserva, os cortes mínimos são cinco:

$$ \{\text{Cadastro}\},\ \{\text{Consulta}\},\ \{\text{Fila}\},\ \{\text{Análise}\},\ \{\text{A}, \text{C}\} $$

Leia a lista como um retrato. Quatro cortes de tamanho um: a compra do Servidor C deixou quatro pontos únicos intactos. Dois deles são gente, a fila e a análise. O dinheiro foi para o único lugar que já aparecia em um relatório de equipamentos.

## Quanto vale mexer em cada peça?
Suponha que cada peça falhe em cumprir a sua parte em uma pequena fração dos pedidos. Os números são inventados, e as falhas, independentes.

| Peça | Cumpre | Promessa inteira, se esta peça **nunca** falhasse | Ganho |
|---|---|---|---|
| Servidor A | 98% | 90,3% | 1,8 ponto |
| Cadastro Único | 99% | 89,4% | 0,9 |
| Consultar endereço | 99% | 89,4% | 0,9 |
| Fila de vistoria | 95% | 93,2% | **4,7** |
| Analisar pedido | 97% | 91,2% | 2,7 |
| **como está hoje** | | **88,5%** | |

Os 88,5% são o produto das cinco frações: $0{,}98 \times 0{,}99 \times 0{,}99 \times 0{,}95 \times 0{,}97$. A coluna da direita mostra o teto do que se pode ganhar em cada lugar. Um servidor perfeito, sem falha até o fim dos tempos, renderia menos de dois pontos. A fila, quase cinco.

Isso não contradiz a decisão da primeira passada. A pergunta de sexta-feira era **qual servidor vigiar no sábado**, e a resposta era o A. A pergunta de agora é onde investir o ano, e a resposta é a fila. O mesmo rastreio serve às duas, e quem levar a primeira resposta para a segunda pergunta compra o equipamento errado.

::: limite O que essa tabela supõe
Falhas independentes, e uma fração estável. Também supõe que alguém mediu. Na maioria das organizações, os números das máquinas existem e os da fila de vistoria não. A tabela tende a puxar o dinheiro para onde há medida. Se precisar chutar a fila, chute em voz alta, com uma faixa, e veja se a ordem muda.
:::

## De baixo para cima: quem deve saber antes de você desligar
Descer da promessa responde a "do que dependemos?". Subir a partir de uma peça responde a outra pergunta, que chega sempre com pressa: "vou desligar isto; quem aviso?". A folha dá as duas listas, e elas não têm o mesmo tamanho.

| Peça que vai parar | Quem está acima dela | Quem sente primeiro |
|---|---|---|
| Servidor A | cadastro, consulta, análise, alvará | Ivone, na primeira consulta |
| Cadastro Único | consulta, análise, alvará | Ivone |
| Fila de vistoria | análise, alvará | o comerciante que espera a visita |
| Servidor B | portal | quem lê notícias, e Otília |

A última coluna não sai do desenho. Alguém precisa perguntar. Ela muda o aviso: avisar "todo mundo acima" gera uma mensagem que ninguém lê; avisar quem sente **primeiro** gera uma conversa. E a pessoa que sente primeiro costuma ser quem mais sabe contornar a falta. Ivone pode adiantar na sexta as consultas da segunda. Nenhum servidor faria isso por ela.

Repare no que a subida pelo Servidor A deixa de fora. O Cadastro Único talvez sirva também ao posto de saúde e à escola. A folha só tem o alvará, e por isso a lista diz "alvará". Antes de desligar uma peça de base, a pergunta "quem mais usa?" não pode ser respondida por um rastreio de três promessas. É para isso que existe o inventário de [aula:catalogos], ou uma mensagem para a casa inteira.

## Dois dias, somados pela média e pela realidade
Um caminho também gasta tempo. Suponha três etapas, em horas úteis, com chances inventadas.

| Etapa | Costuma levar | Às vezes | Raramente | Média |
|---|---|---|---|---|
| esperar a vistoria | 6 h (70%) | 10 h (20%) | 20 h (10%) | 8,2 h |
| analisar | 3 h (60%) | 6 h (30%) | 9 h (10%) | 4,5 h |
| conferir o endereço | 1 h (80%) | 5 h (20%) | | 1,8 h |
| **total** | | | | **14,5 h** |

O prazo é de 16 horas úteis. A média cabe, com hora e meia de folga. Combine agora todas as possibilidades, uma etapa depois da outra: o total fica em até 16 horas em **74%** dos casos. Um pedido em quatro quebra a promessa.

A média não erra. Ela responde a outra pergunta. Quem promete "em 2 dias" é cobrado por **cada** pedido, e não pelo pedido médio. Duas consequências práticas. Uma promessa honesta traz a fração: "em 2 dias, em 9 de cada 10 pedidos". E o rastreio do prazo precisa de uma coluna a mais: quanto tempo cada peça pode gastar. Se a vistoria tem 10 horas, a análise 5 e o endereço 1, a soma dá 16, e cada equipe sabe quando está comendo o tempo da outra.

## Seguir as setas sem olhar a ponta
Uma ferramenta de 2026 guarda modelos ArchiMate em arquivos de texto e responde "o que esta mudança afeta?". Vahid Tavakkoli e colegas descrevem com franqueza como ela faz: parte da peça alterada e junta tudo o que estiver ligado, **nos dois sentidos**, seja qual for a relação. Os próprios autores apontam, como trabalho futuro, respeitar a direção, filtrar por tipo de relação e limitar a distância [@tavakkoli2026, p. 12].

Aplique isso à folha com a linha "mesma sala". Uma mudança no Servidor B, seguindo só "sustenta" e na direção da seta, afeta uma coisa: o portal. Nos dois sentidos e com qualquer relação, afeta **tudo**: a sala liga B a A, e A liga ao resto. As duas respostas estão certas para perguntas diferentes. A segunda diz "com quem B tem alguma coisa a ver". A primeira diz "o que pode parar".

A ferramenta acertou os dez cenários do teste em que foi comparada com outro programa que fazia a mesma busca [@tavakkoli2026, p. 1]. O acerto prova que ela faz o que se propôs. Se o que ela se propôs é o que você precisa, só você sabe. Antes de confiar em um botão de "análise de impacto", faça três perguntas: ele respeita a seta? Que relações segue? Trata "e" e "ou" de modo diferente?

# linhas
## Linha 1: do servidor ao cadastro, a ligação mais registrada e a menos discutida
"O servidor sustenta o cadastro." É a linha que as ferramentas preenchem sozinhas, porque há registro de que programa roda em que máquina. Por isso ela costuma ser a mais correta do rastreio, e a que cria mais confiança indevida no resto. Um mapa com 200 ligações de máquina e três de trabalho humano parece 99% completo. As três que importam para o prazo foram as que ninguém descobriu automaticamente.

Vale perguntar a essa linha o que ela não diz: *se o servidor voltar, o cadastro volta sozinho?* Na segunda opção da decisão da primeira passada, o A reiniciou no sábado e ninguém conferiu. A ligação "sustenta" fala da queda. A volta é outra ligação, com outra pessoa.

## Linha 2: o que o cadastro oferece não é o cadastro
"O cadastro sustenta a consulta." A caixa "Consultar endereço" existe para separar o que se usa de quem o fornece. Se amanhã o endereço vier de outra base, a análise de Ivone não muda, desde que a resposta venha no mesmo formato e no mesmo tempo. Trocar a peça de baixo sem mexer na de cima é o ganho dessa caixa a mais.

A divisão tem um uso prático na crise. Quando o cadastro cai, a pergunta deixa de ser "quando ele volta?" e passa a ser "de que outro jeito consigo **o endereço**?". Um carnê de imposto na mão do comerciante pode ser suficiente. Quem desenhou só o sistema procura o sistema. Quem desenhou o serviço procura o serviço.

## Linha 3: a passagem para o trabalho das pessoas
"A consulta sustenta a análise." É aqui que a maior parte dos rastreios feitos pela tecnologia termina, um passo antes do que interessa. A linha 3 exige uma conversa com quem analisa, e a conversa produz surpresas: Ivone confere o endereço em **todos** os pedidos, ou só nos de rua nova? Se for em um de cada dez, a ligação continua verdadeira e pesa um décimo.

Registre a frequência ao lado da seta. "Em todo pedido", "em um de cada dez", "só em dezembro". Com ela, a pergunta do fim de semana ganha uma resposta melhor do que sim ou não: *se o A ficar fora na segunda, uns quatro pedidos atrasam*.

## Linha 4: gente também é ponto único
"A fila de vistoria também sustenta a análise." Jurema quase apagou essa linha. Apagá-la é o erro mais caro do rastreio, e o mais compreensível: ninguém quer transformar uma colega em caixa.

Há um jeito respeitoso. A caixa é o **papel**, e a pergunta é sobre o trabalho, e não sobre o desempenho: "quantas vistorias cabem em uma semana?" e "quem faz quando alguém está de férias?". O nome da pessoa não entra. O que entra é o fato, se for um fato, de que só uma pessoa pode fazer aquilo. Esse fato protege quem o carrega: ele mostra a quem dirige que a falta de cobertura é uma escolha da casa, e não um detalhe da agenda de alguém.

## Linha 5: o último passo é uma decisão
"A análise sustenta a promessa." Entre a análise e o alvará existe um "sim" que alguém assina. Se a pessoa que assina vai à prefeitura às terças e quintas, um pedido pronto na terça à tarde espera dois dias parado, e nenhuma peça falhou.

Passos de decisão costumam faltar porque não têm sistema, nem fila visível, e às vezes porque têm chefia. Procure-os com uma pergunta: *entre o trabalho pronto e a pessoa avisada, quem precisa dizer sim, e quando essa pessoa está?*

## Linha 6: a falta de caminho precisa de assinatura
"O Servidor B sustenta o portal." A primeira passada chamou a ausência de caminho de resposta. Ela só vira resposta quando alguém procurou. Uma ligação ausente pode querer dizer *perguntamos e não há*, ou *não perguntamos*. As duas aparecem no papel como nada.

Escreva o nada. "Portal até alvará: sem ligação. Perguntado a Ivone e a Otília, 6 de março." Uma linha dessas parece burocracia no dia. Ela é o que permite, em agosto, saber se o portal passou a receber pedidos ou se sempre recebeu e ninguém contou.

## A ligação completa cabe em sete campos
| Campo | Exemplo da linha 3 |
|---|---|
| De | Consultar endereço |
| Para | Analisar pedido |
| Sentido | precisa de |
| Encontro | "e", com a fila de vistoria |
| Frequência | em um de cada dez pedidos |
| Se parar | pedido manual, com carnê de imposto, mais um dia |
| Confirmado por, em | análise de alvarás, 6 de março |

O sexto campo é o que transforma um desenho em plano. "Se parar" pede o que acontece **e** o que se faz. Quando a resposta é "não sabemos", o rastreio acabou de pagar o próprio custo: você achou o próximo ensaio.

Sete campos em cada ligação é muito? Para a prefeitura inteira, seria inviável. Para três promessas, com umas cinco ligações cada, são quinze fichas. É por isso que a decisão da primeira passada, de rastrear só as promessas públicas, vem **antes** da ficha.

## Até onde descer
O Servidor A depende de energia. A energia, de uma distribuidora. A distribuidora, de chuva. O rastreio pode descer para sempre, e a folha, não. Três critérios para parar, e o primeiro que aparecer vence:

1. **Ninguém na sala pode agir dali para baixo.** A prefeitura não muda a chuva. Pode ter um gerador, e aí a peça é "energia no prédio", com o gerador ao lado e um "ou".
2. **Existe uma promessa de alguém de fora.** Se o provedor promete religar em quatro horas, pare nele e anote a promessa. A folha dele é problema dele, até a primeira vez em que ele a quebrar.
3. **A resposta não mudaria a decisão.** Para escolher que servidor vigiar no sábado, quatro passos foram suficientes. Saber o modelo do disco não moveria ninguém.

O critério errado, e o mais usado, é parar onde acabam os sistemas que a equipe conhece. Ele deixa de fora justamente as bordas, que foi onde a padaria da parte seguinte perdeu a sexta-feira.

## O teste que o passado oferece de graça
Há um jeito de avaliar o rastreio sem esperar pelo próximo susto. Pegue os últimos doze incidentes que atrasaram a promessa e tente seguir cada um na folha **como ela estava antes do incidente**. Anote quatro coisas:

| O incidente | O que fazer com a folha |
|---|---|
| seguiu um caminho desenhado | nada; ela previu |
| passou por uma peça que falta | acrescente a peça e pergunte quem mais ela atinge |
| passou por peças que existem, sem ligação entre elas | acrescente a ligação, com a confirmação de quem sofreu |
| derrubou duas coisas que se cobriam | procure o que elas têm em comum |

A primeira linha dividida pelo total é uma nota para a folha. Com sete em doze, ela explica 58% do que aconteceu. A margem é larga com tão poucos casos: a mesma folha poderia tirar algo entre 30% e 85% em outro ano. Não use a nota para comparar equipes. Use a lista do que faltou.

O teste tem um ponto cego. Ele só conhece o que **já** falhou. A reserva que nunca foi usada, a pessoa que nunca adoeceu e o contrato que vence em setembro não aparecem em doze incidentes. Para esses, só a pergunta "suponha que tudo embaixo funcionou".

## A volta tem o próprio caminho, e ele é mais lento
Todo o rastreio até aqui falou da queda. A volta segue as mesmas setas em outra ordem, e gasta tempo em cada uma. Se o Servidor A leva 1 hora para religar, o cadastro só pode começar depois, e leva 2 para conferir os dados, e a consulta mais meia hora para ser testada. São 3 horas e meia em fila, porque cada passo precisa do anterior.

A vistoria, que também parou por falta do sistema de agenda, volta em 2 horas **ao mesmo tempo**. No encontro "e", a análise espera pelo mais demorado: 3 horas e meia, e não 5 e meia. Em fila, soma-se; lado a lado, vale o maior. Quem soma tudo assusta a diretoria sem motivo. Quem olha só o servidor promete 1 hora e entrega 3 e meia.

E o alvará? Durante a parada chegaram pedidos. Quando tudo volta, há uma fila para esvaziar, e a promessa de 16 horas já estava contando para cada um. O serviço está "no ar" às 11h30, e os pedidos da manhã ainda atrasam na quarta. Por isso a pergunta "quando volta?" tem duas respostas, e convém dar as duas: quando a peça volta a funcionar, e quando a **promessa** volta a ser cumprida. [aula:littleproc] ensina a calcular a segunda.

Quem anota na ficha só o que acontece quando a peça para descobre a ordem da volta no pior dia possível. Acrescente ao campo "se parar" uma linha: *o que precisa estar de pé antes, e quem confere*.

## Duas reservas na mesma sala
A linha "mesma sala" foi afastada do caminho do alvará, com razão, e guardada para outra pergunta. Ela volta agora.

O Servidor C foi comprado para cobrir o A. Suponha que cada um falhe em 2% dos dias. Se as falhas forem independentes, os dois caem no mesmo dia em $0{,}02 \times 0{,}02 = 0{,}04\%$ dos dias: um a cada sete anos. É o número que está no pedido de compra.

Agora ponha os dois na mesma sala, com a mesma tomada e o mesmo ar-condicionado, e suponha que a sala falhe em 0,5% dos dias. A chance de ficar sem nenhum passa a ser

$$ 0{,}005 + 0{,}995 \times 0{,}0004 \approx 0{,}54\% $$

Mais de treze vezes a do pedido de compra, ou uns dois dias por ano.

::: teorema A causa comum põe um piso
Se duas peças que se cobrem compartilham algo que falha com chance $c$, a chance de ficar sem as duas é de pelo menos $c$, por melhores que elas sejam.
:::
::: demonstracao
Quando a parte compartilhada falha, as duas caem. Logo, o evento "as duas fora" contém o evento "a parte comum falhou", e a chance de um conjunto nunca é menor que a de um pedaço dele.
:::

Trocar os servidores por outros dez vezes melhores não muda o piso de 0,5%. Mudar um deles de sala, muda. A revisão de Ruijters e Stoelinga dá o exemplo equivalente da peça e da sua sobressalente feitas pelo mesmo fabricante, com o mesmo defeito, e observa que essas causas comuns muitas vezes **não estão na árvore** [@ruijters2015, p. 8]. São justamente as linhas que alguém tirou do desenho por não querer dizer "sustenta".

A sala não é o único cano compartilhado. Procure também: a mesma conta de acesso, o mesmo contrato, a mesma pessoa que sabe religar, a mesma atualização aplicada nos dois na mesma noite. O último caso é o mais frequente em sistemas que foram duplicados com capricho.

```svg alt="Servidores A e C sustentam o Cadastro Único e estão dentro do mesmo contorno tracejado, a sala; embaixo, a chance de ficar sem os dois: 0,04% no pedido de compra e 0,54% com a sala na conta" legenda="As setas mostram a reserva. O contorno mostra o que ela não cobre. Números inventados."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="120" y="12" width="160" height="44" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200.0" y="39.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Cadastro Único</text><path d="M110 96L153.0 61.6" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M160 56L156.1 65.5L149.8 57.7z" fill="#a9bdd3"/><path d="M290 96L247.0 61.6" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M240 56L250.2 57.7L243.9 65.5z" fill="#a9bdd3"/><rect x="20" y="78" width="360" height="136" rx="14" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="8 6"/><rect x="44" y="98" width="132" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="110.0" y="121.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Servidor A</text><text x="110.0" y="141.0" font-size="15" text-anchor="middle" fill="#b9c5d2">falha 2%</text><rect x="224" y="98" width="132" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="290.0" y="121.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Servidor C</text><text x="290.0" y="141.0" font-size="15" text-anchor="middle" fill="#b9c5d2">falha 2%</text><text x="200" y="130" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">ou</text><text x="200" y="184" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">mesma sala, falha 0,5%</text><text x="200" y="204" font-size="15" text-anchor="middle" fill="#b9c5d2">mesma tomada, mesmo ar</text><text x="20" y="242" font-size="15" text-anchor="start" fill="#a9b7c6">no pedido de compra</text><text x="380" y="242" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">0,04%</text><text x="20" y="266" font-size="15" text-anchor="start" fill="#a9b7c6">com a sala na conta</text><text x="380" y="266" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">0,54%</text></svg>
```

## Que estimativas dá para fazer com um rastreio e meia semana?
Uma dúvida honesta: dá para passar do desenho ao número sem virar um projeto de pesquisa? Per Närman e colegas testaram um método que combina árvore de falhas e elementos de ArchiMate, com dados colhidos em entrevistas, em bancos e empresas de energia. Nos cinco casos em que havia registro confiável para comparar, a estimativa de tempo parado por ano ficou a até oito horas do valor real, e nenhum estudo passou de vinte horas de trabalho [@narman2012].

São cinco casos, escolhidos por terem bons registros, e lemos o resumo. Oito horas podem ser muito ou pouco, conforme a promessa. Ainda assim, é um bom sinal para quem tem três promessas e pouco tempo: perguntar às pessoas certas chega perto.

No outro extremo, Hector Florez e colegas juntaram os métodos de análise automática publicados para modelos de empresas e os organizaram em dezesseis tipos, de desempenho a custo. Um deles é o do nosso dedo: retirar um elemento e listar os que seriam atingidos, com os intermediários [@florez2016]. O próprio artigo lembra a condição: o método só funciona se o modelo tiver a informação de que ele precisa. Quase sempre, o que falta não é o método.

# quebre
## A operadora em que tudo passava pelo mesmo lugar
Na madrugada de 8 de julho de 2022, uma atualização no núcleo da rede da Rogers, uma das maiores operadoras do Canadá, deu errado e derrubou o resto. Pararam o celular **e** a internet fixa. Fora da empresa, ficaram sem funcionar meios de pagamento, serviços do governo e o acesso ao número de emergência durante boa parte do dia [@cbc2022b].

Em agosto, a empresa informou ao regulador que gastaria 261 milhões de dólares canadenses para separar fisicamente a rede móvel da rede fixa [@cbc2022a]. A frase é um rastreio lido depois do fato. Para quem assinava os dois serviços, um parecia a reserva do outro. Os dois tinham o mesmo cano atrás da parede.

Faça a leitura de baixo para cima. Uma caixeira de padaria em outra cidade não aceitou cartão naquela sexta. Ela não é cliente da operadora. No desenho da padaria, se houvesse um, estaria "maquininha". No da empresa da maquininha, "conexão". Cada um dos desenhos estaria certo até a própria borda. O que faltou não cabia em nenhum.

E há uma segunda lição na mesma carta. Perguntada sobre o prejuízo causado à economia, a empresa respondeu que não tinha os dados necessários para calculá-lo [@cbc2022a]. Quem está no fundo da cadeia raramente sabe o que segura lá em cima. Por isso o rastreio precisa começar na promessa, com quem a faz. De baixo, a vista é curta.

::: limite O que não verificamos
Usamos a imprensa canadense. O relatório técnico independente, encomendado pelo regulador, não abriu para a nossa leitura, e por isso não afirmamos nada sobre a cadeia de decisões dentro da empresa.
:::

## Onde o rastreio é obrigatório, ele também fica incompleto
Alguém pode pensar que o problema é falta de cobrança. Patrick Rempel e colegas olharam para o lugar com mais cobrança: sete sistemas críticos para a segurança, em setores em que normas exigem rastreabilidade para demonstrar que o produto pode ser usado. Compararam o que cada norma pedia com o que cada projeto tinha. **Nenhum** dos sete cumpria inteiramente a sua norma. Faltavam caminhos, sobravam dados repetidos ou contraditórios [@rempel2014].

A amostra é pequena, e lemos o resumo. Serve de medida de humildade. Se projetos com auditoria e consequência legal têm buracos, o da prefeitura também terá. A pergunta útil deixa de ser "está completo?". Passa a ser "sabemos **onde** não está?".

O que a pesquisa diz do outro lado, o do benefício, pede a mesma cautela. Um mapeamento de 63 estudos sobre rastreabilidade em manutenção de software classificou a força das evidências. Mais da metade, 57%, se apoiava em demonstrações e exemplos pequenos. Só 3% vinham de uso pela indústria no dia a dia [@tian2021, p. 14]. Reduzir o esforço das mudanças foi o benefício mais citado; criar e manter as ligações, o principal custo [@tian2021, p. 1]. É software, e não prefeitura. A assimetria deve ser parecida: muita gente mostrou que dá para fazer, e pouca mediu se valeu.

## Quinze ligações hoje, dez verdadeiras no ano que vem
Um rastreio estraga sem que ninguém mexa nele. Suponha que, a cada mês, uma ligação tenha 3% de chance de deixar de ser verdadeira: troca-se um fornecedor, uma regra, uma pessoa. O número é inventado. Depois de 14 meses, a chance de uma ligação continuar certa é $0{,}97^{14} \approx 65\%$. De quinze, umas dez.

O problema maior está no caminho. Um caminho de quatro ligações só está inteiro se as quatro estiverem: $0{,}65^4 \approx 18\%$. A folha com dois terços das linhas certas tem menos de um quinto dos caminhos longos certos. É por isso que um mapa "quase todo atualizado" decepciona tanto na hora do aperto.

A conta sugere onde gastar as duas horas por mês que a primeira passada reservou. Rever tudo um pouco é o pior uso. Confira por inteiro **um** caminho por vez, do alto até o fundo, começando pela promessa que mais dói quebrar. E ligue a revisão ao que muda o mundo: contrato novo, pessoa que sai, sistema trocado. [aula:catalogos] calcula o que conferir primeiro em listas maiores.

Uma ligação velha pode ser pior do que nenhuma. Sem ligação, alguém pergunta. Com uma ligação falsa, alguém age.

## A caixa que mudou de tamanho no meio do caminho
Um rastreio pode ter todas as ligações e perder o fio. Wilco Engelsman e colegas observaram isso quando profissionais passaram de um modelo de negócio para um de arquitetura: a empresa, no primeiro, virou os departamentos dela, no segundo [@engelsman2020, p. 5]. Cada desenho fazia sentido. A ponte entre os dois não ligava a mesma coisa.

Na prefeitura, o risco mora na palavra "Alvará". No alto do quadro, ela quer dizer *todos os alvarás*. Na sala de Ivone, *os que chegam completos*. No Cadastro Único, *os de imóveis com número*. Uma pessoa pode descer do alto até o servidor, sem erro nenhum, e ter trocado de assunto duas vezes. O antídoto é ler o caminho inteiro em uma frase só: "para responder a um pedido **completo**, de imóvel **com número**, em dois dias, Ivone precisa...". Os adjetivos que aparecem na frase são a parte da promessa que ficou de fora.

## Metas que descem viram outra coisa
Rastrear também se faz ao contrário: a meta do alto é repartida e desce, e cada área recebe um pedaço. Parece o mesmo caminho com a seta virada. Não é.

Gwyn Bevan e Christopher Hood examinaram o período em que o serviço público de saúde da Inglaterra foi dirigido por metas com ameaça. Governar assim, escrevem, supõe que a parte representa o todo e que os problemas de medida e de manipulação não importam. O artigo põe as duas suposições à prova [@bevan2006]. Lemos o resumo.

Se a vistoria recebe "10 horas" como meta, em vez de "o alvará sai em 2 dias com a vistoria bem feita", ela pode cumprir a parte e quebrar o todo: vistoria marcada, visita de dez minutos, e um restaurante aberto com a saída de emergência trancada. O rastreio bem lido evita isso, se quem recebe o pedaço recebe também **o caminho até o topo**. Wendy Boswell chama de *linha de visão* a compreensão que alguém tem dos objetivos da organização e de como contribui para eles. Em um estudo de campo, essa compreensão variou entre as pessoas e se associou a atitudes no trabalho e à saída delas [@boswell2006]. Também só lemos o resumo, e associação não é causa.

[aula:goodhart] trata do assunto inteiro. Para esta aula, fica um cuidado: a mesma folha pode ser um mapa que a pessoa consulta ou uma coleira que alguém puxa. A folha não muda. O que muda é quem a tem na mão na hora da cobrança.

## Cada seta tem dona, e o caminho não tem ninguém
Pergunte na prefeitura quem responde pelo Servidor A. Jurema. Pelo Cadastro Único, a Fazenda. Pela vistoria, a Secretaria de Obras. Pela análise, Ivone. Agora pergunte quem responde pelos **dois dias**. Silêncio, ou cinco vozes ao mesmo tempo.

É o defeito mais comum das promessas que atravessam áreas, e não aparece na folha, porque todas as caixas têm um nome. Cada área cumpre a sua parte e o prazo quebra nos vãos: o pedido ficou pronto às 10h, a área seguinte só olha a caixa de entrada às 15h, e ninguém fez nada de errado. Três passagens assim gastam 15 horas úteis, quase os dois dias inteiros, sem que nenhuma peça tenha falhado.

A tentação é nomear uma pessoa "dona da promessa" e seguir a vida. Funciona se três coisas vierem junto. Ela precisa **ver** o caminho inteiro, com o tempo em cada passagem. Precisa poder **chamar** as áreas para uma conversa sem pedir licença. E precisa de alguém acima que **decida** quando duas áreas discordarem sobre de quem é o vão. Sem as três, criou-se uma pessoa para receber reclamações.

Uma opção com menos cerimônia é combinar as passagens. Em cada seta que cruza áreas, uma frase das duas pontas: *"entregamos completo até as 11h; olhamos a caixa às 11h30"*. A prefeitura tem três setas assim. São três frases, assinadas por quem as cumpre, e não por quem as desenhou. Se uma das áreas não quiser assinar, a folha acabou de achar o vão mais caro.

## Quando não rastrear
- **Ninguém vai decidir nada com isso.** Um rastreio sem pergunta envelhece sem ter sido usado.
- **A promessa muda todo mês.** Ligue as peças a uma necessidade mais estável, ou espere.
- **Todo mundo que importa cabe em uma mesa.** Dez minutos de conversa ganham da folha. Tire uma foto do quadro.
- **O caminho virou prova contra alguém.** Se a primeira pergunta sobre a folha é "de quem é a culpa?", pare e combine para que ela serve. [aula:rastrearmudanca] mostra o que acontece quando o elo vira vigilância.
- **O sistema aprende e muda sozinho.** Em um serviço com partes que entram e saem a cada hora, a ligação escrita à mão é falsa antes do almoço. Observe o tráfego, e use a folha só do serviço para cima.

# agora
## Quatorze setas novas em uma semana
**De:** Valdomiro, Fazenda. **Para:** todas as secretarias. **Assunto:** Orçamento, critério técnico.

*"A folha do Davi é excelente e vamos usá-la. Contratos sem caminho até uma das três promessas públicas terão corte de 15%. Quem discordar mostre o caminho até sexta."*

Na segunda, a folha tinha 11 ligações. Na sexta, tem 25.

Davi lê as novas. "Portal de notícias sustenta Alvará: o comerciante se informa no portal." "Biblioteca Central sustenta Vacinação: há cartazes no saguão." "Manutenção de jardins sustenta Alvará: a praça em frente recebe quem espera." Benedita, da biblioteca, telefona: "Eu sei o que escrevi. Em 2019, cortaram 15% de quem não respondeu". Otília, que na primeira passada mudou de voto por causa do rastreio, agora defende a seta do portal com a mesma energia. Ninguém pôs seta na limpeza noturna nem na portaria. As equipes de lá são terceirizadas e não receberam a mensagem.

O instinto de Davi é apagar tudo. As setas são ruins, e ele sabe explicar por quê. Mas repare no que cada pessoa leu na mensagem. A folha tinha virado a porta do cofre, e só entra quem tem uma seta. **As pessoas não estragaram o rastreio. Responderam à pergunta que lhes fizeram.**

Valdomiro também tem um caso. Precisa cortar 4 milhões até o fim do mês, recebe todo ano quarenta justificativas que dizem "essencial", e viu pela primeira vez uma folha em que a palavra tinha um significado. Quis ser justo: um critério igual para todos, no lugar de quem grita mais alto. O critério é que não serve. A folha cobre **3 das 41** promessas da Carta de Serviços. Usá-la para cortar é procurar a chave só embaixo do poste.

Hanne Nørreklit e colegas criticaram algo parecido em mapas de estratégia: a insistência em causa e efeito leva quem participa a desenhar setas em todas as direções, de modo arbitrário [@norreklit2012]. [aula:arvore] discute essa crítica. A cena acrescenta um motivo que não é de método. Quando a seta vale 15%, desenhá-la é um ato racional.

### O que Davi pode fazer até sexta à noite
Ele monta uma pergunta para cada seta, em três partes: *se isto parar amanhã, a promessa atrasa? Quanto? Quem, no lugar em que o atraso aparece, confirma?* A terceira parte é a que faz diferença: quem confirma a seta do portal até o alvará é **Ivone**, e não Otília.

**Aplicar o teste e devolver a folha limpa.** Das 14, três resistem: uma delas o transporte da equipe de vistoria, que ninguém tinha lembrado. A folha fica correta, e a biblioteca perde 15% por ter sido sincera. O rastreio passa a ser um instrumento de corte com boa aparência, e Davi, o autor.

**Recusar o uso.** "A folha não foi feita para isso." É verdade, e deixa Valdomiro sem nada a três dias do prazo. Ele cortará pelo tamanho do contrato, e na próxima folha ninguém responderá a Davi com franqueza.

**Aplicar o teste e mudar a pergunta do corte.** Davi leva três listas. *Com caminho*: o que atrasa uma das três promessas, com quanto. *Sem caminho, com outra promessa*: biblioteca, portal, jardins, cada um com a linha da Carta de Serviços a que serve. *Sem ninguém que dissesse para que serve*: a única em que a conversa sobre corte pode começar por aqui. E uma frase que ele não queria escrever: "a folha não diz qual promessa vale mais; isso é decisão do prefeito".

```svg alt="À esquerda, quatorze setas novas, das quais três são cheias e as outras tracejadas; à direita, três caixas: três atrasam a promessa, nove servem a outra e duas ninguém soube dizer" legenda="As quatorze setas nasceram na mesma semana. A pergunta as separa em três destinos, e só um deles é candidato a corte."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="100" y="24" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">14 setas novas</text><path d="M34 40H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 40l-12-5v10z" fill="#fb8b8b"/><path d="M34 53H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 53l-12-5v10z" fill="#fb8b8b"/><path d="M34 66H156" stroke="#34d399" stroke-width="3.5"/><path d="M168 66l-12-5v10z" fill="#34d399"/><path d="M34 79H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 79l-12-5v10z" fill="#fb8b8b"/><path d="M34 92H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 92l-12-5v10z" fill="#fb8b8b"/><path d="M34 105H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 105l-12-5v10z" fill="#fb8b8b"/><path d="M34 118H156" stroke="#34d399" stroke-width="3.5"/><path d="M168 118l-12-5v10z" fill="#34d399"/><path d="M34 131H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 131l-12-5v10z" fill="#fb8b8b"/><path d="M34 144H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 144l-12-5v10z" fill="#fb8b8b"/><path d="M34 157H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 157l-12-5v10z" fill="#fb8b8b"/><path d="M34 170H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 170l-12-5v10z" fill="#fb8b8b"/><path d="M34 183H156" stroke="#34d399" stroke-width="3.5"/><path d="M168 183l-12-5v10z" fill="#34d399"/><path d="M34 196H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 196l-12-5v10z" fill="#fb8b8b"/><path d="M34 209H156" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6"/><path d="M168 209l-12-5v10z" fill="#fb8b8b"/><text x="200" y="136" font-size="24" text-anchor="middle" fill="#a9b7c6" font-weight="700">?</text><rect x="222" y="44" width="172" height="50" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="308" y="64" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">3</text><text x="308" y="85" font-size="15" text-anchor="middle" fill="#e6edf3">atrasam a promessa</text><rect x="222" y="106" width="172" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="308" y="126" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">9</text><text x="308" y="147" font-size="15" text-anchor="middle" fill="#e6edf3">servem a outra</text><rect x="222" y="168" width="172" height="50" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="308" y="188" font-size="18" text-anchor="middle" fill="#94a3b8" font-weight="700">2</text><text x="308" y="209" font-size="15" text-anchor="middle" fill="#e6edf3">ninguém soube dizer</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">quem confirma? quem sente a falta</text></svg>
```

A aula fica com a terceira. O preço: Davi trabalha o fim de semana, Valdomiro ainda precisa achar parte dos 4 milhões em outro lugar, e a decisão sobe para quem preferia não a tomar. Também sobra um risco. "Sem ninguém que dissesse para que serve" castiga quem não foi perguntado. Antes de entregar, Davi liga para a portaria e para a limpeza noturna. A portaria recebe os documentos dos comerciantes que chegam depois das 17h.

::: exercicio A nota para Valdomiro
Escreva, em até 130 palavras, a nota que acompanha as três listas. Ela precisa agradecer sem bajular, dizer o que a folha pode e não pode fazer, com número, apontar onde o corte pode começar e pedir uma decisão. Não use "alinhamento", "essencial" nem "infelizmente".
:::
::: solucao
"Valdomiro, um critério igual para todos é melhor do que quarenta cartas, e quero que ele funcione. A folha cobre 3 das 41 promessas da Carta. Se cortarmos por ela, a biblioteca perde verba porque não olhamos para a promessa dela, e não porque não serve a ninguém.

Mandei três listas. Na primeira, sete contratos que atrasam uma das três promessas se pararem, com o tempo de cada um. Na segunda, onze que servem a outras. Na terceira, cinco para os quais ninguém soube dizer o motivo: 600 mil. Eu começaria por ela, com uma visita antes.

Faltam 3,4 milhões, e a folha não ajuda a achá-los: é uma escolha entre promessas. Podemos levar as duas primeiras listas ao prefeito na quarta? Preciso saber até segunda, ao meio-dia."

**Correção, um ponto cada.** Reconhece o que ele quis fazer? Diz o limite com número? Dá a ele algo que pode usar hoje? Nomeia a decisão que não é técnica, e de quem é? Tem prazo e pedido claros? Tire um ponto se a nota se defende mais do que ajuda.
:::

**Um degrau acima.** Quem é principal passa a perguntar, antes de publicar qualquer mapa: *o que alguém com pressa e poder faria com isto?* E escreve a resposta na própria folha: "cobre 3 de 41; não usar para corte". Quem dirige pode olhar para a mensagem de segunda. Ela tinha menos de quarenta palavras, um prazo e uma ameaça, e transformou 14 pessoas honestas em autoras de setas. O corte de 2019, feito em cima de quem não respondeu, foi o que as ensinou. Critério técnico não tira a política do orçamento. Ele muda o lugar da disputa: sai da conversa e entra no desenho.

## Noventa minutos para rastrear uma promessa
1. **10 min. A promessa por extenso.** Para quem, o quê, desde quando se conta, em quantos de cada dez casos. Se existe uma carta de serviços, comece dela.
2. **25 min. Descer com quem trabalha.** "Do que você precisa para isso?" Uma pergunta, repetida em cada ponto. Pare em cada pessoa quando ela disser "daí para baixo não sei", e escreva quem sabe.
3. **10 min. "E" ou "ou".** Em cada encontro de setas.
4. **15 min. Tirar uma peça de cada vez.** Em voz alta. Escreva o que para, o que piora e o que continua.
5. **10 min. O cano atrás da parede.** O que as peças que se cobrem têm em comum: sala, contrato, senha, pessoa.
6. **10 min. O relógio.** Quantas horas cada peça pode gastar.
7. **10 min. As bordas.** O que não perguntamos, para que esta folha não serve, até quando vale.

Leve no máximo seis pessoas. Uma delas precisa ser quem ouve a reclamação quando a promessa quebra.

## A folha, preenchida
| Item | Vale do Ipê |
|---|---|
| Promessa | resposta a pedido completo de alvará de baixo risco, em 16 horas úteis, em 9 de cada 10 |
| Hoje, medido | em 74 de cada 100 |
| Pontos únicos | cadastro, consulta, fila de vistoria, análise, assinatura |
| Reservas, e o que têm em comum | Servidores A e C: mesma sala e mesma senha de religar |
| Relógio | vistoria 10 h, análise 5 h, endereço 1 h |
| Ligação menos certa | frequência da consulta de endereço |
| Sem ligação, perguntado | portal, 6 de março |
| Não serve para | escolher o que cortar; avaliar pessoas |
| Rever | a cada mudança de sistema, e em 6 de junho |

## O que dizer à diretoria, em quatro frases
Um rastreio inteiro na tela perde a sala em um minuto. A pergunta de entrevista da primeira passada pedia isso. Um modelo:

*"Prometemos alvará em dois dias e cumprimos em 74 de cada 100. O maior atraso está na fila de vistoria, e não nos sistemas. O segundo servidor protege contra uma falha rara, e está na mesma sala que o primeiro. Peço para mudar um deles de sala, que custa pouco, e para testar uma segunda dupla de vistoria por dois meses."*

Uma promessa, um número, uma surpresa, um pedido. O desenho fica no bolso, para quando alguém perguntar "como você sabe?".

## Exercícios
::: exercicio 1. Precisa, ajuda ou cobre?
Para a merenda de uma escola, classifique cada ligação: (a) o fogão e o preparo da comida; (b) o cardápio colorido no mural; (c) o botijão de gás reserva; (d) a merendeira; (e) o aviso ao fornecedor por mensagem, que também aceita telefonema.
:::
::: solucao
(a) Precisa, a não ser que haja um cardápio frio combinado; nesse caso, o cardápio frio cobre o fogão. (b) Ajuda. (c) Cobre o botijão em uso. (d) Precisa, e pergunte quem cobre. (e) A mensagem ajuda; **pedir** ao fornecedor é que é necessário, e mensagem e telefonema se cobrem. O caso (e) mostra que a caixa certa muitas vezes é a ação, e não o meio.
:::

::: exercicio 2. Cortes mínimos
A promessa P precisa de X e de Y. X pode ser feito por X1 ou X2. Y precisa de Y1 e Y2. X2 e Y1 dependem da mesma conta de acesso, K. Liste os cortes mínimos, com K entre as peças.
:::
::: solucao
Y1 e Y2 são cortes de tamanho um. K também: derruba Y1, que derruba Y, que derruba P. O par X1 e X2 é um corte. X1 com K não é **mínimo**, porque K sozinha já derruba. Resposta: $\{Y1\}$, $\{Y2\}$, $\{K\}$, $\{X1, X2\}$. Quem desenhasse sem K diria que há dois pontos únicos. São três, e o terceiro não aparece no organograma dos sistemas.
:::

::: exercicio 3. Onde pôr o próximo real
Um caminho em que tudo é necessário tem três peças, que cumprem 99%, 90% e 97% das vezes. (a) Quanto cumpre o conjunto? (b) Há dinheiro para levar **uma** peça a 99,9%. Qual? (c) E se a segunda só puder chegar a 92%?
:::
::: solucao
(a) $0{,}99 \times 0{,}90 \times 0{,}97 = 86{,}4\%$. (b) A segunda: $0{,}99 \times 0{,}999 \times 0{,}97 = 95{,}9\%$. A primeira daria 87,2%, e a terceira, 89,0%. (c) A segunda a 92% dá 88,3%, menos que os 89,0% da terceira levada a 99,9%. O pior ponto é o melhor lugar para investir só quando ele pode melhorar bastante. Pergunte pelo que é possível, e não só pelo que é ruim.
:::

::: exercicio 4. O piso
Duas centrais de atendimento se cobrem. Cada uma fica fora do ar em 1% das horas. Elas usam o mesmo provedor de telefonia, fora em 0,3% das horas. Qual a chance de nenhuma atender? Quanto melhora se cada central cair para 0,1%? E com dois provedores independentes, um para cada central?
:::
::: solucao
Com um provedor: $0{,}003 + 0{,}997 \times 0{,}01^2 \approx 0{,}31\%$. Com centrais dez vezes melhores: $0{,}003 + 0{,}997 \times 0{,}001^2 \approx 0{,}30\%$. Quase nada. Com dois provedores e as centrais de sempre, cada lado falha com chance $1 - 0{,}99 \times 0{,}997 \approx 1{,}3\%$, e os dois juntos, cerca de $0{,}017\%$. Dezoito vezes melhor, sem mexer nas centrais. Falta conferir se os dois provedores usam o mesmo cabo na rua.
:::

::: exercicio 5. Leia o silêncio
Um rastreio mostra o "Relatório mensal de obras" sem ligação com objetivo nenhum. Escreva três perguntas, na ordem em que as faria, e o que faria se ninguém respondesse.
:::
::: solucao
Uma ordem boa: "quem recebe?", "o que essa pessoa fez da última vez que o leu?", "há lei, contrato ou financiador que o exija?". Quem produz costuma saber a primeira e não a segunda. Se ninguém responder, avise que o próximo sairá com uma semana de atraso, e espere. É um teste barato e que se desfaz. Exceção: se a terceira pergunta ficar sem resposta, procure antes no contrato. Alguns relatórios só fazem falta quando chega a auditoria.
:::

## Um caso de qualificação: a água que volta em 24 horas
A companhia de água de Cedro Alto, fictícia, promete religar o serviço em até 24 horas depois do pagamento. Um incidente recente deixou 300 casas sem água por três dias. Pedem a você um parecer de duas páginas. O material:

- **O rastreio oficial**, feito há 14 meses: Banco avisa pagamento → Sistema comercial baixa a dívida → Ordem de serviço → Equipe de campo → Religação. Todas as setas dizem "suporta". Ao lado de "Equipe de campo", uma nota: "2 equipes, uma cobre a outra".
- **O registro de 12 falhas** no último ano: 4 por atraso na baixa do banco; 3 porque o sistema comercial parou; 5 em que a ordem saiu e ninguém foi. Dessas cinco, quatro foram em dias de rompimento de adutora.
- **Fala da chefe de campo**, Marluce: "quando estoura adutora, vão as duas equipes. Religação espera. Sempre foi assim, e avisei".
- **O contrato** com a agência reguladora: multa por casa acima de 24 horas; interrupção por emergência é tratada à parte.
- A diretoria já decidiu comprar um segundo servidor para o sistema comercial, por 400 mil.

Escreva: o que o rastreio oficial esconde, quanto da história recente ele explica, se a compra resolve, o que você recomenda e o que pergunta antes.

::: solucao
**O que esconde.** Primeiro, a reserva é falsa: as duas equipes são chamadas pelo mesmo acontecimento, a adutora. É uma causa comum, e está fora do desenho. Segundo, há uma decisão sem caixa: alguém escolhe a adutora em vez da religação. Pode ser a escolha certa. Ela não está escrita. Terceiro, "suporta" não diz se há outro jeito: o comprovante do cliente pode substituir o aviso do banco?

**Quanto explica.** Das 12 falhas, 7 estão em peças do desenho. As 5 últimas passam por "Equipe de campo", que está lá, com uma nota que garante o contrário do que aconteceu. Dizer "o modelo explica 7 de 12" é defensável; "explica as 12, e a nota está errada" também. O que não se sustenta é dizer que o modelo está certo.

**A compra.** O segundo servidor trata, no máximo, 3 das 12 falhas. Não teria evitado o incidente, se ele foi em dia de adutora; é a primeira coisa a confirmar. E falta perguntar por que o sistema parou: se foi por uma atualização, o segundo pararia junto.

**Recomendação.** Uma defensável: suspender a compra por 30 dias; combinar com uma terceirizada uma equipe para dias de adutora; aceitar comprovante do cliente quando o banco atrasar; escrever a regra de prioridade e quem a aciona. Outra: manter a compra, se a parada do sistema afeta também promessas que não estão nesta folha, e fazer o resto do mesmo jeito.

**Perguntas antes.** O dia do incidente foi de adutora? Quantos dias de adutora há por ano? O contrato considera emergência a falta de equipe para religar? Essa é para o jurídico. E a Marluce: a quem você avisou, e o que respondeu?

**Correção, de 0 a 10.** Identifica a causa comum (3). Trata a escolha pela adutora como uma decisão que precisa de dono, sem acusar Marluce (2). Mostra que a compra alcança no máximo 3 de 12 (2). Oferece saída para o banco que não dependa do banco (1). Separa o que é para o jurídico (1). Percebe que Marluce avisou, e que isso também é uma ligação que falta: a do campo até a diretoria (1).
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Entre os incidentes de um ano em um serviço público, que fração seguiu um caminho que estava no rastreio, e que tipo de ligação faltava nos outros?

**Método.** Dois serviços com rastreio escrito e registro de incidentes. Para cada incidente, duas pessoas, sem conversar, tentam seguir o caminho no desenho. Classifiquem o que faltou: peça, ligação, "e" ou "ou" errado, causa comum, decisão humana. Meçam a concordância entre as duas.

**Ameaças à validade.** Depois de saber o fim, tudo parece ter um caminho: use o rastreio **anterior** ao incidente, sem retoques. O registro de incidentes também tem buracos, e favorece o que derruba sistema. Dois serviços ilustram; não estimam.

**O que mudaria esta aula.** Se as causas comuns forem raras e as ligações simples faltarem quase sempre, a ficha de sete campos é um luxo, e o esforço deveria ir para perguntar a mais gente.

# lembrar
## O que está provado, o que foi medido e o que é escolha
**Provado.** Se tudo é necessário, todo ponto com caminho até a promessa é único; se alternativas são suficientes, só os que estão em todos os caminhos. O que duas reservas compartilham põe um piso na chance de perder as duas.

**Medido, com limite.** Em cinco casos com bons registros, estimativas feitas por entrevista e árvore de falhas chegaram perto do tempo parado real. Em sete projetos críticos, nenhum tinha o rastreio que a norma pedia. Em 63 estudos, mais da metade se apoiava em exemplos pequenos.

**Documentado.** Uma falha no núcleo de uma operadora derrubou serviços que pareciam separados, e a separação física foi o conserto anunciado. A lei brasileira pede a carta de serviços com prazo e etapas.

**Inventado para a aula.** As frações, as horas, o orçamento de Vale do Ipê e o caso da água.

**Escolha desta aula.** Os sete campos da ligação, o "e" e o "ou" ao lado das setas, as três listas de Davi, os noventa minutos.

**Até onde lemos.** Das 21 obras, 9 foram lidas só no resumo: Quartel e colegas; Mucha e colegas; Bowen; Alexander; Närman e colegas; Rempel e colegas; Bevan e Hood; Boswell; Nørreklit e colegas. As outras foram lidas em parte ou por inteiro. Leis e decretos, na versão atualizada da Câmara dos Deputados, em 30 de dezembro de 2026.

## O debate de fundo: desenhar o caminho ou observar o caminho?
**Quem desenha** pergunta às pessoas e escreve. Captura intenção, trabalho humano, decisões e reservas que nunca foram usadas. Envelhece no dia seguinte.

**Quem observa** liga os registros dos sistemas e deixa a máquina mostrar quem fala com quem. É atual e completo no que vê. Não vê a vistoria, a assinatura, a sala, nem a promessa.

Os dois erram em lugares diferentes, e é isso que os torna úteis juntos. Compare uma vez por trimestre. Uma ligação observada que não está na folha é uma surpresa para investigar. Uma ligação da folha que nunca foi observada é uma reserva sem ensaio, um caminho morto ou trabalho feito por gente. As três respostas interessam.

Se só der para fazer um, a escolha depende de onde a promessa costuma quebrar. Na prefeitura, a fila de vistoria é o maior atraso, e nenhum registro de sistema a mostraria.

## Perguntas em aberto
::: aberto Quanto vale um rastreio que ninguém usou?
O benefício aparece quando chega a pergunta. O custo é de todo mês. Não encontramos, nesta busca, estudo que meça os dois lados em arquitetura corporativa. O mapeamento de Tian e colegas, em software, já registrava a falta de evidência vinda da prática [@tian2021, p. 1]. **Como investigar:** anotar, por um ano, cada consulta à folha, a decisão que ela mudou e as horas de manutenção. **Ameaça:** quem aceita anotar já valoriza a folha.
:::
::: aberto Como dizer "e", "ou" e "ajuda" sem afastar quem lê?
As árvores de falhas têm símbolos precisos para isso, e uma comunidade treinada para lê-los. A folha da prefeitura tem Otília. **Como investigar:** dar a três grupos a mesma folha, com símbolos, com palavras e com frases, e perguntar "se isto parar, o que acontece?". **Ameaça:** acertar no exercício não garante acertar em uma sexta-feira de crise.
:::
::: aberto Um critério que vale dinheiro pode continuar honesto?
A cena das quatorze setas é inventada. A crítica de Nørreklit e colegas e o estudo de Bevan e Hood apontam na mesma direção, em outros contextos. **Como investigar:** comparar, em organizações que usam mapas no orçamento, o número de ligações antes e depois do anúncio do uso, e quantas resistem à pergunta "quem confirma?". **Ameaça:** ligações novas podem ser ligações que faltavam mesmo.
:::

## O que faria esta aula mudar de conselho
- Se as peças da sua promessa mudam toda semana, observe em vez de desenhar, e escreva só o que a máquina não vê.
- Se a promessa for feita por muitas organizações, uma folha única não terá dono. Combine a borda: o que cada uma promete à seguinte, e o que avisa quando falha.
- Se o orçamento usar a folha, com ou sem o seu consentimento, trate-a como documento público: versão, data, limites e quem confirmou cada linha.

## Quatro frases para levar
1. Um caminho é uma frase no condicional: se isto parar, aquilo atrasa.
2. Escreva "e" ou "ou" onde as setas se encontram. O desenho não sabe.
3. Pergunte o que as duas reservas têm em comum.
4. Quando a seta vale dinheiro, nascem setas. Peça a confirmação a quem sente a falta, e não a quem precisa da seta.
