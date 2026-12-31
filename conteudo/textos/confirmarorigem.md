# ideia
## Acesso, acordo e confirmação são três coisas
**Acesso** é uma permissão técnica: a consulta roda. **Acordo** é uma promessa sobre o futuro: o arquivo virá às 7h, e uma mudança será avisada. **Confirmação** é uma afirmação sobre o presente, feita por quem pode fazê-la: a coluna `valor` é o que falta pagar, em centavos.

A confusão entre as três custa caro porque cada uma parece trazer as outras. Quem recebe a senha acha que recebeu o sentido. Quem tem um contrato assinado acha que o conteúdo foi conferido.

::: definicao Dependência confirmada
Um processo **depende** de um dado de origem quando o resultado dele muda se o dado mudar. A dependência está **confirmada** quando, para cada propriedade que o processo usa, existe um registro com cinco partes:

1. a afirmação, escrita de um jeito que possa ser falso;
2. a pessoa ou o papel que a fez, com autoridade sobre aquela propriedade;
3. a data;
4. até quando vale, ou o fato que a derruba;
5. como a mudança será avisada, e a quem.
:::

A primeira parte tem uma exigência discreta. "Os dados são confiáveis" não confirma nada, porque nenhum fato a desmente. "Cada linha é uma mensalidade, e não um aluno" pode ser conferida amanhã de manhã.

A segunda exige olhar para o papel, e não para a boa vontade. Elias, do Financeiro, atendeu o telefone e foi honesto: precisava perguntar a quem montou. Se ele tivesse respondido de memória, a ficha teria um nome, uma data e uma afirmação errada.

## Entender o suficiente para quê?
Herbert Clark e Susan Brennan estudaram como duas pessoas chegam a acreditar que se entenderam. Elas não buscam entendimento perfeito. Buscam o **suficiente para o propósito do momento**, e chamam isso de critério [@clark1991, p. 129].

A ideia resolve uma discussão comum. "Precisa mesmo de confirmação para olhar um dado?" Depende do propósito. Para explorar, um palpite rotulado é suficiente. Para ligar cobrando uma família, o critério sobe. O dado é o mesmo, e a mesma ficha pode estar pronta para um uso e longe de pronta para outro. Por isso a ficha de uma origem precisa dizer **para que uso** foi confirmada. Um painel de estudo que vira lista de cobrança mudou de critério sem mudar uma linha de código.

## Quem reusa dado prefere falar com quem o criou
A ciência tem décadas de experiência com dados alheios. Irene Pasquetto, Christine Borgman e Morgan Wofford estudaram dois grandes consórcios de pesquisa. Quando alguém queria usar dados de outros para comparar, resolvia-se com pouco. Quando queria **juntá-los aos seus**, o que era raro, a maioria preferia trabalhar com quem os tinha criado [@pasquetto2019]. Elas chamam de vantagem de quem cria o conhecimento íntimo, e em parte não escrito, que essa pessoa tem do próprio dado. Lemos o resumo.

Isso contraria uma esperança do nosso ofício: a de que um bom catálogo dispense a conversa. O catálogo diminui a conversa. O que está na cabeça de quem montou só vai para o papel se alguém perguntar, e a boa pergunta costuma vir de quem vai usar.

## A regra federal brasileira mudou em dezembro de 2026
Em 9 de dezembro de 2026, o Decreto nº 13.201 instituiu a Política de Governança de Dados do Poder Executivo Federal e revogou o decreto de 2019 que tratava do compartilhamento [@decreto13201, art. 1º e 54]. Vale para órgãos da administração federal, e não para empresas nem escolas particulares. Interessa a todos por uma razão: ele escreve, em português claro, os dois lados desta aula.

| Papel no decreto | O que lhe cabe |
|---|---|
| **Cedente**, que decide sobre o pedido | avaliar e decidir com fundamento, zelar pela qualidade, avaliar os avisos de problema que receber [@decreto13201, art. 33] |
| **Recebedor**, que usa | usar conforme a finalidade informada e **avisar o cedente** sobre indícios de problema de qualidade [@decreto13201, art. 2º e 32] |
| **Curador de dados** | manter o catálogo e apoiar a correta interpretação dos dados [@decreto13201, art. 19] |

Repare na segunda linha. Quem recebe também tem dever. Descobrir um erro e consertar em silêncio do seu lado deixa todos os outros recebedores com o erro.

Repare também no que não encontramos na leitura do texto: um dever explícito de avisar **antes** de mudar o significado ou o formato. As normas de operação ainda serão editadas por um comitê [@decreto13201, art. 29 e 50]. Até lá, e fora do governo, esse item continua dependendo de alguém pedir. Esta é uma leitura da aula, e não orientação jurídica.

## Vizinhas que dividem o assunto
- [aula:contrato] transforma o que foi confirmado em um arquivo que uma máquina testa. Aqui estamos antes do arquivo.
- [aula:acordoescrito] trata de escrever um combinado entre pessoas; [aula:sla], de prometer um nível de serviço.
- [aula:evolucao] cuida do que fazer quando a mudança chega sem aviso.
- [aula:donos] e [aula:papeldado] discutem quem deveria ser dono. Aqui o dono já existe, ou alguém precisa descobrir que não existe.
- [aula:fatofonte] guarda de onde veio cada afirmação, ao longo do tempo.

# imagine
## O bilhete não limpa a água
A cena do poço acerta no principal: a torneira aberta não responde às perguntas. Ela esconde três coisas.

**O vizinho talvez não saiba.** Ele usa a água para lavar o quintal há dez anos. Nunca precisou saber se serve para alface. A sua pergunta é a primeira do tipo, e a resposta honesta é "não sei, vamos ver".

**O bilhete diz o que ele acredita.** Assinar que a água é tratada não a trata. Um copo levado ao laboratório confere o que o bilhete afirma. Confirmação e teste são trabalhos diferentes, e você quer os dois.

**O vizinho ganha um problema.** Antes do bilhete, ele tinha um poço. Depois, tem um poço e uma horta que depende dele. Se resolver esvaziar o poço em agosto, alguém vai reclamar com um papel na mão. Antes de estranhar a demora dele em assinar, olhe para o que está pedindo.

# preveja
## "Vi chegar às 7h em dois dias"
Noemi escreveu "parece ser 7h" com base em duas observações. Quanto valem duas?

::: teorema O que $n$ acertos seguidos permitem afirmar
Suponha que o arquivo chegue até as 7h com a mesma chance $p$ em cada dia, de forma independente. Se ele chegou no horário em $n$ dias de $n$, o menor $p$ que não fica descartado com 95% de confiança é $0{,}05^{1/n}$.
:::
::: demonstracao
Se a chance verdadeira é $p$, a probabilidade de $n$ acertos seguidos é $p^n$. Um valor de $p$ fica descartado quando ele tornaria o que vimos raro demais, isto é, quando $p^n < 0{,}05$. A fronteira é $p^n = 0{,}05$, ou $p = 0{,}05^{1/n}$.
:::

| Dias seguidos no horário | Chance que ainda não dá para descartar |
|---|---|
| 2 | 22% |
| 10 | 74% |
| 30 | 90% |
| 59 | 95% |

Dois dias não descartam um arquivo que atrasa em quase quatro de cada cinco. E a conta é generosa. Ela supõe dias iguais, e o dia que importa para uma mensalidade é o do vencimento, quando o Financeiro reprocessa tudo.

A pergunta "que horas chega?" se responde em um minuto por quem agenda o envio. Observar por dois meses dá uma resposta pior. **Pergunte o que alguém decidiu. Observe o que ninguém decide.**

## "Se estivesse errado, alguém teria avisado"
A segunda previsão trata o silêncio como resposta. Timothy Vines e colegas mediram o silêncio. Pediram os dados de 516 artigos de biologia, publicados entre 1991 e 2011. Entre os que tinham um e-mail que parecia funcionar, metade respondeu, e essa metade não mudava com a idade do artigo [@vines2014, p. 4 e 5 do manuscrito]. O que mudava era outra coisa: a cada ano, a chance relativa de os dados ainda existirem caía 17%, e a de achar um e-mail que funcionasse, 7% [@vines2014, p. 3 do manuscrito].

São pesquisadores respondendo a desconhecidos, e não colegas de escola. Duas lições atravessam mesmo assim. Metade do silêncio não quer dizer nada sobre o dado. E um contato com nome de pessoa envelhece: guarde o **papel** e a equipe, com o nome ao lado.

O Código Civil brasileiro também recusa o ditado "quem cala consente" como regra geral. O silêncio vale como anuência quando as circunstâncias ou os usos o autorizam e a lei não exige declaração expressa [@codigocivil, art. 111]. Entre equipes, dá para criar esse uso de propósito: "sem resposta até sexta, publico com o rótulo provisório" é uma regra combinada. "Sem resposta, entendi que estava certo" não é.

## "Quem cuida do dado sabe o que ele significa"
Amy Heger e colegas pediram a 14 profissionais que documentassem um conjunto de dados deles. Quando não sabiam responder, muitos deixavam em branco ou escreviam que não tinham certeza, e não iam investigar [@heger2022, p. 340:18]. É uma empresa só, com dados de aprendizado de máquina. Combina com Elias ao telefone.

O branco deles é uma informação. Noemi estava certa em não preencher por conta própria.

# rodar
## A semana de Noemi, relida como uma conversa com duas metades
Na sexta-feira da primeira passada, o pedido saiu. Falta ver o que acontece quando a resposta chega. Imagine que Elias escreva: "é o que falta pagar, pode usar".

Parece o fim. Clark e Brennan diriam que é a metade. Uma contribuição tem duas fases: alguém apresenta, e a outra parte mostra que entendeu [@clark1991, p. 129 e 130]. Eles observam que as pessoas mudam de técnica quando a palavra exata importa. Ao receber um número de telefone, a pessoa o **repete**. Nas ligações britânicas ao serviço de informações que eles citam, isso acontecia em mais de 70% dos casos [@clark1991, p. 138 e 139].

Noemi faz o mesmo, e repete com um exemplo que possa falhar:

*"Entendi assim: a família da matrícula 118 teve mensalidade de R\$ 400, pagou R\$ 150, e a coluna deve mostrar 25000, em centavos. É isso?"*

Elias olha a linha. Aparece 40000. "Ué. Então é o cobrado." A afirmação que ele fez de boa-fé, por escrito e com nome, estava errada. Foi o exemplo que a derrubou.

::: exemplo O que mudou na ficha em três mensagens
**Sexta.** Significado: em branco.

**Terça, 9h.** Significado: "o que falta pagar", dito por Elias. Parece pronto.

**Terça, 9h40.** Significado: valor **cobrado**, em centavos, conferido na matrícula 118 por Elias e Noemi. O que falta pagar exige descontar a tabela de pagamentos, que é outra origem e pede outra ficha.
:::

Repetir custa pouco, e há uma medida disso em outro ofício. Em três instituições de saúde dos Estados Unidos, o laboratório passou a pedir que quem recebia um resultado crítico por telefone o repetisse. Em 822 ligações, apareceram 29 erros, 3,5%, todos corrigidos na hora. O tempo médio, contando pedir os dados e repetir, foi de 12,8 segundos por ligação [@barenfanger2004]. Lemos o resumo. O estudo conta erros de escuta, e o nosso é de significado. O gesto é o mesmo: **a confirmação só vale depois que volta**. [aula:pedido] mostra a mesma alça em equipes de emergência, com um caso em que confirmar demais atrapalha.

```svg alt="Noemi pergunta, Elias responde, Noemi devolve com um exemplo e Elias percebe que a resposta estava errada" legenda="Leia de cima para baixo. As duas primeiras setas parecem uma confirmação completa. O erro só aparece na terceira, quando a resposta volta com números."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><circle cx="52" cy="62" r="20" fill="#facc15"/><path d="M22 112q30-34 60 0z" fill="#facc15"/><circle cx="348" cy="62" r="20" fill="#34d399"/><path d="M318 112q30-34 60 0z" fill="#34d399"/><text x="52" y="134" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">Noemi</text><text x="348" y="134" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">Elias</text><path d="M94 42H306M297 36l9 6 -9 6" fill="none" stroke="#6aaeff" stroke-width="3"/><text x="200" y="33" fill="#6aaeff" font-size="15" text-anchor="middle">1. o que é valor?</text><path d="M306 76H94M103 70l-9 6 9 6" fill="none" stroke="#34d399" stroke-width="3"/><text x="200" y="67" fill="#34d399" font-size="15" text-anchor="middle">2. o que falta pagar</text><path d="M94 110H306M297 104l9 6 -9 6" fill="none" stroke="#facc15" stroke-width="3"/><text x="200" y="101" fill="#facc15" font-size="15" text-anchor="middle">3. então 118 dá 25000?</text><path d="M306 144H94M103 138l-9 6 9 6" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="135" fill="#fb8b8b" font-size="15" text-anchor="middle">4. não, dá 40000!</text><rect x="20" y="172" width="360" height="80" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="197" fill="#fb8b8b" font-size="15" text-anchor="middle">pare no passo 2: a ficha fica errada</text><text x="200" y="222" fill="#34d399" font-size="15" text-anchor="middle">vá até o 4: valor é o cobrado,</text><text x="200" y="242" fill="#34d399" font-size="15" text-anchor="middle">em centavos</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M94 110H306"/></circle></svg>
```

## Quanto vale esperar três dias
Jonas pergunta quanto custa a demora. É uma boa pergunta, e merece conta. Os valores são inventados.

São 240 ligações. Uma em cada quatro famílias já pagou. Se `valor` for o cobrado, 60 famílias em dia recebem uma cobrança. Cada ligação errada custa à escola R\$ 40, entre atender a queixa e pedir desculpa. Cada dia de espera custa R\$ 150 em pagamentos que entram mais tarde. A resposta leva três dias.

Chame de $p$ a chance de o palpite estar errado. Começar agora custa, em média, $p \times 60 \times 40 = 2400\,p$. Esperar custa $3 \times 150 = 450$. Esperar compensa quando
$$ 2400\,p > 450, \quad \text{isto é,} \quad p > 0{,}1875. $$

Quem está mais de 81% seguro do palpite começaria hoje. Até aqui, só entrou o bolso da escola. A família que pagou em dia e foi cobrada na hora do almoço também perde, e não estava na sala. Se esse incômodo valer R\$ 60, cada erro custa 100, e o limite cai:
$$ 6000\,p > 450, \quad \text{isto é,} \quad p > 0{,}075. $$

Agora só começa hoje quem tem mais de 92% de certeza. **Os números são discutíveis, e a mudança do limite é o ponto.** A decisão virou porque uma parte que não falava entrou na conta. É a pergunta da primeira passada, "quem paga pelo palpite?", com um sinal de maior no meio.

A conta também diz quando **não** esperar. Se o painel serve para Jonas planejar a semana, o erro custa uma planilha refeita. O limite sobe, e o provisório é a escolha certa.

## Confirmação tem prazo de validade, e dá para calcular
A resposta de março vale em setembro? Se o Financeiro avisa toda mudança, sim. Se só avisa às vezes, você precisa reconfirmar de tempos em tempos. De quanto em quanto?

::: teorema O intervalo que equilibra perguntar e errar
Suponha que mudanças **sem aviso** aconteçam ao acaso, à taxa $\lambda$ por dia; que, depois da primeira, o dado fique errado até a próxima reconfirmação; que cada dia errado custe $L$; e que cada reconfirmação custe $c$. Com intervalo $T$, o custo médio por dia é
$$ C(T) = \frac{1}{T}\left( c + L\left( T - \frac{1 - e^{-\lambda T}}{\lambda} \right) \right). $$
Para $\lambda T$ pequeno, o melhor intervalo é cerca de $T^{*} = \sqrt{2c / (\lambda L)}$.
:::
::: demonstracao
No instante $t$ depois de uma confirmação, a chance de já ter havido mudança sem aviso é $1 - e^{-\lambda t}$. O tempo errado esperado no intervalo é a integral disso de $0$ a $T$, que vale $T - (1 - e^{-\lambda T})/\lambda$. Some $c$ uma vez por intervalo e divida por $T$.

Para $x = \lambda T$ pequeno, $1 - e^{-x} \approx x - x^2/2$, e o tempo errado fica perto de $\lambda T^2 / 2$. O custo por dia passa a ser $c/T + \lambda L T / 2$. A derivada, $-c/T^2 + \lambda L / 2$, é zero em $T^2 = 2c/(\lambda L)$, e a segunda derivada, $2c/T^3$, é positiva.
:::

::: experimento Quanto vale um aviso
Duas mudanças por ano, R\$ 200 por reconfirmação, R\$ 50 por dia de dado errado. Valores inventados.
```python rodar
from math import exp


def custo(dias, taxa, pergunta=200, erro=50):
    errado = dias - (1 - exp(-taxa * dias)) / taxa
    return (pergunta + erro * errado) / dias


for avisadas in (0, 0.75):
    taxa = 2 / 365 * (1 - avisadas)
    melhor = min(range(1, 400), key=lambda d: custo(d, taxa))
    print(f"mudanças avisadas: {avisadas:.0%}")
    for dias in (7, melhor, 365):
        print(f"  a cada {dias:3} dias: {custo(dias, taxa):.2f}")
```
:::

Sem aviso nenhum, o melhor é reconfirmar a cada 41 dias. Perguntar toda semana custa quase o mesmo que perguntar uma vez por ano: um exagera na conversa, o outro no erro. Quando três de cada quatro mudanças são avisadas, o intervalo quase dobra, e o custo cai pela metade.

Leve o resultado para a negociação. O aviso de mudança costuma ser o último item da ficha, e é o que mais economiza conversa **para os dois lados**. A equipe dona que avisa recebe menos perguntas suas.

## Um relógio para o silêncio, combinado antes
Noemi pôs um prazo no pedido. Falta dizer o que acontece em cada dia do silêncio, porque decidir isso com raiva, no décimo dia, sai pior. A tabela é prática da autora, e os prazos são para ajustar.

| Dia | O que Noemi faz | O que escreve no painel |
|---|---|---|
| 0 | pede, com exemplo e prazo | "provisório; pedido enviado ao Financeiro" |
| 3 | muda de canal: passa na sala ou liga, uma vez | o mesmo |
| 5 | oferece uma saída: "se for melhor, me diz quem responde" | "sem resposta até aqui" |
| 8 | leva **a decisão**, e não a queixa, a quem decide o uso | "a direção escolhe até o dia 10" |
| 10 | cumpre o que avisou no dia 0 | o uso que foi autorizado, e por quem |

Duas palavras fazem diferença. No relato, "resposta pendente" descreve um fato, e "o Financeiro não coopera" descreve uma pessoa que talvez esteja fechando o mês. E no dia 8 a pergunta a Paula é "podemos ligar com esta dúvida?", que é dela. "Pode mandar o Elias responder?" transforma a diretora em cobradora e não resolve se Elias também não souber.

O relógio só é justo se o Financeiro o conhece desde o dia 0. Um prazo revelado no fim é uma armadilha.

# linhas
## Linhas 1 a 4: as nove perguntas, e a marca que faltava
A ficha de Noemi tinha quatro campos. Uma origem que vai decidir algo pede mais alguns. A lista abaixo é prática da autora, na ordem em que uma resposta costuma abrir a seguinte.

| Pergunta | O que uma boa resposta traz |
|---|---|
| 1. Para que uso, e quem é afetado se errar? | a decisão que o dado alimenta |
| 2. Quem responde pelo sentido, e quem pela técnica? | dois papéis, com nome ao lado |
| 3. O que cada linha representa, e em que unidade? | uma frase que possa ser falsa |
| 4. O que fica de fora? | casos que a origem não registra |
| 5. Quando chega, e o que acontece quando atrasa? | horário decidido, e não observado |
| 6. O que não pode sair dali, por lei ou contrato? | campos e motivo |
| 7. Como se obtém acesso ao teste e à produção? | dois pedidos separados |
| 8. Como uma mudança é avisada? | canal, prazo e quem recebe |
| 9. Quem confere que o número bate, e contra o quê? | um total calculado por outro caminho |

A quarta é a mais esquecida, porque a origem não mostra o que não tem. Na escola, seriam as famílias com bolsa integral: não geram mensalidade, não aparecem, e o painel de "alunos sem dívida" as ignora sem dizer.

Cada resposta leva uma de três marcas: **confirmada**, com quem e quando; **deduzida**, com o raciocínio; ou **lacuna**. "Parece ser 7h" é deduzida. A regra da linha 5 da primeira passada, em branco ou preenchido, tinha duas gavetas para três coisas, e a dedução caiu na gaveta das respostas.

O padrão aberto de contrato de dados tem seções para esquema, qualidade, suporte, equipe e nível de serviço [@bitol2026]. É um bom destino para o que for confirmado. A marca de dedução precisa entrar por sua conta.

## A matriz mostra o que uma resposta destrava
Com várias origens, a ficha vira linha de uma matriz. Veja a de um parque natural fictício, que quer um painel de lotação para decidir quando fechar uma trilha. O levantamento levou três dias.

```svg alt="Matriz de seis origens por cinco condições: 19 confirmadas, 3 deduzidas e 8 lacunas. A coluna dono está vazia em contador, vagas e clima" legenda="Cada linha é uma origem; cada coluna, uma condição. A coluna marcada é a que bloqueia: sem dono, ninguém responde pelo sentido nem pelo aviso."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="118" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">sentido</text><text x="180" y="26" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">dono</text><text x="242" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">hora</text><text x="304" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">acesso</text><text x="366" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">aviso</text><rect x="150" y="34" width="60" height="222" rx="8" fill="none" stroke="#facc15" stroke-width="3"/><text x="8" y="61" fill="#e6edf3" font-size="15" text-anchor="start">contador</text><rect x="92" y="40" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="118" y="61" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><rect x="154" y="40" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="180" y="61" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><rect x="216" y="40" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="242" y="61" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="278" y="40" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="304" y="61" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="340" y="40" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="366" y="61" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><text x="8" y="97" fill="#e6edf3" font-size="15" text-anchor="start">portaria</text><rect x="92" y="76" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="118" y="97" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="154" y="76" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="180" y="97" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="216" y="76" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="242" y="97" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="278" y="76" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="304" y="97" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="340" y="76" width="52" height="30" rx="5" fill="#3b3413" stroke="#facc15" stroke-width="1.5"/><text x="366" y="97" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">~</text><text x="8" y="133" fill="#e6edf3" font-size="15" text-anchor="start">vagas</text><rect x="92" y="112" width="52" height="30" rx="5" fill="#3b3413" stroke="#facc15" stroke-width="1.5"/><text x="118" y="133" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">~</text><rect x="154" y="112" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="180" y="133" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><rect x="216" y="112" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="242" y="133" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="278" y="112" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="304" y="133" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="340" y="112" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="366" y="133" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><text x="8" y="169" fill="#e6edf3" font-size="15" text-anchor="start">ônibus</text><rect x="92" y="148" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="118" y="169" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="154" y="148" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="180" y="169" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="216" y="148" width="52" height="30" rx="5" fill="#3b3413" stroke="#facc15" stroke-width="1.5"/><text x="242" y="169" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">~</text><rect x="278" y="148" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="304" y="169" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><rect x="340" y="148" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="366" y="169" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><text x="8" y="205" fill="#e6edf3" font-size="15" text-anchor="start">reservas</text><rect x="92" y="184" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="118" y="205" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="154" y="184" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="180" y="205" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="216" y="184" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="242" y="205" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="278" y="184" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="304" y="205" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="340" y="184" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="366" y="205" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><text x="8" y="241" fill="#e6edf3" font-size="15" text-anchor="start">clima</text><rect x="92" y="220" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="118" y="241" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="154" y="220" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="180" y="241" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><rect x="216" y="220" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="242" y="241" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="278" y="220" width="52" height="30" rx="5" fill="#123a2e" stroke="#34d399" stroke-width="1.5"/><text x="304" y="241" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="340" y="220" width="52" height="30" rx="5" fill="#4b1f24" stroke="#fb8b8b" stroke-width="1.5"/><text x="366" y="241" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">?</text><text x="70" y="284" fill="#34d399" font-size="15" text-anchor="middle">✓ confirmada</text><text x="205" y="284" fill="#facc15" font-size="15" text-anchor="middle">~ deduzida</text><text x="325" y="284" fill="#fb8b8b" font-size="15" text-anchor="middle">? lacuna</text><text x="200" y="314" fill="#facc15" font-size="15" text-anchor="middle">3 donos abrem caminho para 8 das 11 falhas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M180 36V254"/></circle></svg>
```

O resumo tentador é "19 de 30 células confirmadas, 63% pronto". Ele engana de dois jeitos. Uma origem com quatro células boas e a do significado vazia não está 80% pronta: não serve. E as células vazias não têm o mesmo peso.

Leia as colunas. Falta dono em três origens: o contador da trilha, o estacionamento e a estação do clima. As três são equipamentos. Sem dono, ninguém pode responder pelo significado nem pelo aviso de mudança. Das 11 células que não estão confirmadas, 3 são de dono e outras 5 dependem dele. **Uma nomeação abre caminho para 8 das 11.** É a primeira pergunta a levar para a direção, antes das outras três.

O método cabe em uma frase: ordene as lacunas pelo que cada uma impede de perguntar, e não pela facilidade da resposta. Responder dez itens fáceis dá sensação de avanço e deixa o painel parado no mesmo lugar.

Um cuidado com a matriz: ela envelhece como qualquer fotografia. Ponha a data no título e, ao lado, o que mudou desde então.

## Linha 5: uma regra que aceita palpite convida a palpitar
A regra dizia "campo em branco é pendência". Pense no que ela ensina. Quem deixa em branco, com honestidade, ganha uma cobrança. Quem escreve "parece ser 7h" passa. A regra premiou o palpite.

A correção tem duas partes. A conferência passa a exigir fonte e data em cada campo preenchido. E "não sei" vira uma resposta aceita, que não conta contra quem a deu. Os 14 profissionais do estudo de Heger deixavam em branco ou anotavam a dúvida [@heger2022, p. 340:18]. Uma ficha que trata os dois do mesmo jeito perde a segunda informação, que é a melhor.

## Confirmado ainda não é verdadeiro
A confirmação diz o que a equipe dona **acredita**. O dado diz o que **é**. Os dois podem discordar, e as quatro combinações pedem ações diferentes.

| | O dado bate com a afirmação | O dado não bate |
|---|---|---|
| **Há confirmação** | use, e marque a próxima revisão | volte com um exemplo; um dos dois mudou |
| **Só dedução** | sorte ou acerto: peça a confirmação antes de depender | a dedução caiu, e cedo |

A célula de cima, à direita, é a de Elias. Ela é a mais valiosa, porque ensina algo às duas equipes.

Como conferir sem conhecer a origem por dentro? Peça **um total calculado por outro caminho**. Se o Financeiro fecha o mês em R\$ 96.000 no sistema dele, a soma da sua coluna precisa explicar esse número, com a unidade certa. Um total que sai do mesmo arquivo não serve: ele repete o erro.

Ayoung Yoon entrevistou 38 pesquisadores que reusam dados de outros, em saúde pública e serviço social. A confiança deles passava por fases. A inicial vinha da reputação e de gente conhecida, **antes** de abrir o arquivo. A segunda, provisória, vinha de examinar valores e documentação [@yoon2017, p. 949 a 952]. Quando algo não batia, o que restaurava a confiança era a resposta de quem criou o dado. Uma pessoa contou que confiava mais em quem admitia o erro [@yoon2017, p. 953].

São pesquisadores, falando da própria memória. Para a sua próxima origem, o estudo sugere uma ordem: a boa fama da equipe dona serve para começar, e não para terminar.

## Duas fontes que concordam podem ser uma só
Uma cooperativa fictícia de mel quer publicar o preço médio pago às apicultoras. Encontra o número no cadastro de clientes, R\$ 31,40, e o confere com a planilha da diretoria: R\$ 31,40. Confirmado? Ninguém perguntou quem escreve no cadastro. Todo mês, um programa copia para lá o valor da planilha. A comparação pôs a planilha diante do espelho.

::: teorema A concordância de uma cópia não informa nada
Seja $A$ uma fonte e $B$ uma cópia de $A$. Qualquer que seja a chance de $A$ estar certa, observar $A = B$ não a altera.
:::
::: demonstracao
Se $B$ é cópia, $A = B$ acontece sempre, esteja $A$ certa ou errada. Então $\Pr[A = B \mid \text{certa}] = \Pr[A = B \mid \text{errada}] = 1$. Pela regra de Bayes, a chance de $A$ estar certa depois da observação é igual à de antes.
:::

Com fontes que nasceram separadas, a mesma igualdade vale muito. Dois erros independentes raramente caem no mesmo número. Por isso a nona pergunta da ficha diz "contra o quê?", e a resposta precisa mostrar o caminho dos dois números até o ponto em que se separam. Se eles nunca se separam, você tem uma fonte. É prática da autora perguntar **quem escreveu** antes de perguntar **quem tem**.

## A origem também tem origem
Elias confirma `valor`. Mas `valor` vem de uma tabela de descontos, mantida por quem cuida das bolsas. Se cada elo de uma corrente está certo com chance $q$, e os elos falham de forma independente, a corrente inteira está certa com chance $q^k$. Com $q = 0{,}95$ e três elos, $0{,}95^3 \approx 0{,}86$. Com oito, cerca de $0{,}66$.

A conta é grosseira, porque elos costumam falhar juntos. Serve para decidir **até onde ir**. Confirmar todos os elos paralisa. Confirmar só o último deixa o risco escondido em outro. Uma regra desta aula: vá até o elo em que uma pessoa digita ou decide o valor, e confirme ali. Os elos do meio, em que uma máquina copia, se conferem por contagem e soma. [aula:catalogo] mostra como achar esse caminho.

# quebre
## A definição estava publicada, e envelheceu
Em julho de 2020, os números diários de mortes por COVID-19 na Inglaterra não caíam como nos países vizinhos. Dois professores, Yoon Loke e Carl Heneghan, foram ler **como** o órgão de saúde pública contava. A lista de quem testara positivo era comparada, todo dia, com o registro central de pacientes. Se a pessoa tinha morrido, entrava na conta. O tempo desde o teste não importava, nem a causa. Por aquela definição, escreveram, ninguém jamais se recuperava da doença na Inglaterra [@loke2020].

O governo pediu uma revisão urgente. Em 12 de agosto, os quatro países do Reino Unido adotaram uma medida comum: mortes em até 28 dias do teste positivo. O anúncio cita as preocupações de acadêmicos do centro que publicou o texto [@dhsc2020].

O caso é bom porque ninguém escondeu nada, e quase todos os vícios desta aula aparecem.

- **O significado estava escrito.** Quem usava o número todo dia não o tinha lido. Ter documentação e ter entendido são coisas diferentes.
- **A definição tinha motivo.** O diretor do órgão explicou que ela foi escolhida para não subestimar as mortes no começo da epidemia [@dhsc2020]. Em março, com poucos recuperados, contar demais era um erro pequeno. Em julho, com muitos, deixou de ser. A definição ficou igual, e o mundo mudou em volta dela.
- **A nova medida também escolhe.** Pela análise oficial, 88% das mortes ocorriam em até 28 dias e 96% em até 60 ou com a doença no atestado [@dhsc2020]. O corte perde gente, e o anúncio criou uma segunda série, de 60 dias, para mostrar isso.

O texto dos dois professores avisa que não passou por revisão de pares, e o anúncio é de quem corrigiu a si mesmo. Para a sua ficha, tiramos uma linha: em "vale até", escreva também **que mudança no mundo derruba esta definição**. "Enquanto houver poucos casos antigos" teria chamado alguém em maio.

## O dado nasceu para outra coisa
William Hersh e colegas reuniram os cuidados para reaproveitar prontuários eletrônicos em pesquisa. Um deles serve a qualquer origem: muitos dados foram transformados para um fim que não é o seu, e o caso mais comum é a **cobrança**. Eles citam um centro no Texas em que os dados de faturamento identificavam 22,7% das pacientes com um tipo de câncer e 52,2% das com outro. Com outras fontes e um classificador, subia para 59,1% e 88,6% [@hersh2013, advertência 3].

A cobrança não estava errada. Ela responde "o que faturar". Ninguém perguntou a ela quem está doente.

Volte à escola. A tabela de mensalidades existe para emitir boletos. É por isso que `valor` guarda o cobrado: o boleto precisa dele. Se Noemi tivesse começado por "para que vocês usam esta tabela?", a resposta sobre o significado quase viria sozinha. É a pergunta mais barata da ficha, e a que menos parece técnica.

## Três mensagens sem resposta
*3 de novembro. Damaris para Igor:* "Oi, Igor! Preciso confirmar por escrito o que o contador da trilha registra. Pode responder às nove perguntas da ficha?"

*9 de novembro:* "Oi, Igor, conseguiu ver? Sem isso não consigo publicar o painel."

*13 de novembro, com cópia para o diretor:* "Igor, terceira tentativa. Preciso da confirmação formal até segunda."

O Parque da Pedra Fina, as pessoas e os números são inventados. No feriado de 20 de novembro, a trilha do mirante enche. O limite é de 220 pessoas ao mesmo tempo. No ano anterior, com gente demais na passarela, uma visitante caiu e quebrou o braço. Tadeu, chefe dos guarda-parques, quer o painel para saber quando fechar o portão.

Damaris já tem uma explicação para o silêncio: Igor não coopera.

### O que o silêncio dizia
Ela vai até a oficina na segunda-feira, sem levar a ficha. Igor está com um portão desmontado no chão. A conversa rende quatro fatos que nenhuma das mensagens tinha pedido.

- **O contador não é dele.** Ele o instalou há três anos, como favor, em um computador de teste. Nunca apareceu na lista de tarefas de ninguém.
- **Ele não sabe a resposta.** Acha que o aparelho conta cada passagem, nos dois sentidos. "Mas eu não vou escrever *acho* em uma confirmação formal."
- **Escrever tem preço.** Se o painel errar e alguém se machucar, o papel terá o nome dele, com uma data. A cópia ao diretor confirmou o receio.
- **A chefe dele, Marilda, tem duas pessoas para 60 equipamentos.** Ela pediu que ninguém assumisse compromisso novo.

Catherine Connelly e colegas estudaram o ato de esconder conhecimento de quem pede. Acharam três formas: esquivar-se, dar uma razão para não contar e fazer-se de desentendido. As três cresciam com a **desconfiança** [@connelly2012]. Lemos o resumo. De longe, Igor parecia caber na primeira. De perto, nem escondia: faltava saber, faltava tempo e sobrava risco. Um dos entrevistados por Heger descreveu o mesmo medo pelo avesso. Ele queria a documentação para que ninguém tivesse receio de usar dados e acabar em uma comissão disciplinar por um erro [@heger2022, p. 340:14]. O papel que protege quem lê pode expor quem escreve.

```svg alt="Uma balança pende para o lado de responder, que pesa com virar dono, assinar o risco e perder tempo; calar quase não pesa" legenda="Para Igor, responder pesa mais do que calar. Damaris não empurrou o prato: tirou peso dele, com uma hora juntos e uma assinatura dividida."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M200 60v170M150 232h100" stroke="#a9b7c6" stroke-width="5"/><path d="M70 92L330 62" stroke="#a9b7c6" stroke-width="5"/><circle class="pulso" cx="200" cy="77" r="7" fill="#facc15"/><path d="M70 92l-52 92h104zM330 62l-52 92h104z" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M14 184h112q-14 24-56 24t-56-24z" fill="#4b1f24" stroke="#fb8b8b" stroke-width="2"/><path d="M274 154h112q-14 24-56 24t-56-24z" fill="#123a2e" stroke="#34d399" stroke-width="2"/><text x="76" y="24" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">se responder</text><text x="322" y="24" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">se calar</text><text x="8" y="228" fill="#fb8b8b" font-size="15" text-anchor="start">vira dono</text><text x="8" y="247" fill="#fb8b8b" font-size="15" text-anchor="start">assina o risco</text><text x="8" y="266" fill="#fb8b8b" font-size="15" text-anchor="start">perde tempo</text><text x="392" y="202" fill="#34d399" font-size="15" text-anchor="end">espera outra</text><text x="392" y="221" fill="#34d399" font-size="15" text-anchor="end">mensagem</text></svg>
```

### Uma hora no portão
Damaris propõe trocar a ficha por uma hora juntos, com prancheta. Na terça, das 10h às 11h, contam 38 pessoas entrando e 26 saindo. O aparelho marca 64. Igor estava certo: ele conta os dois sentidos.

"Então é dividir por dois", diz Tadeu, aliviado. No sábado anterior, o aparelho marcou 412 até o meio-dia. Metade é 206, abaixo do limite de 220.

Damaris refaz com a proporção que viram. De cada 64 passagens, 38 eram entradas: $412 \times 38/64 \approx 245$ entradas. Falta ainda descontar quem já tinha saído, e parte das pessoas sai por outro portão, sem contador. O número de quem está **na trilha** não sai deste aparelho. O significado foi confirmado, e a confirmação mostrou que o dado não responde à pergunta.

Era uma quarta-feira para um feriado na sexta. Havia três saídas.

**Usar a metade, com o rótulo "estimativa".** Tadeu ganha um número no feriado. O rótulo não segura ninguém em uma passarela, e o número erra para o lado perigoso.

**Subir ao diretor e exigir um dono.** É legítimo, e um dia será preciso. Em dois dias, produziria um nome escolhido às pressas. Igor aprenderia que uma conversa franca vira ordem.

**Contar à mão no feriado e tratar o aparelho como o que é.** Dois guardas, um em cada portão, com rádio. O painel mostra passagens, com esse nome, e não mostra lotação.

Ficaram com a terceira. Dois guardas deixaram de fazer a ronda do lago por um dia, e Tadeu avisou disso a direção por escrito. Damaris atrasou o painel em um mês e ouviu que "dados não entrega". E a ficha do contador saiu assim:

::: exemplo Uma ficha que Igor aceitou assinar
**O que registra:** cada passagem pelo portão 1, nos dois sentidos. Confirmado por Igor e Damaris em contagem conjunta, 17 de novembro, uma hora.

**O que não registra:** quem sai pelo portão 2. Se crianças pequenas são contadas: **não sabemos**.

**Serve para:** ver em que horas o movimento sobe. **Não serve para:** saber quantas pessoas estão na trilha.

**Quem responde:** ninguém ainda. Marilda leva o pedido de duas horas por mês à reunião de dezembro. Até lá, o painel traz este aviso.

**Vale até:** 31 de dezembro, ou até alguém mexer no aparelho.
:::

Compare com o pedido de 3 de novembro. A ficha tem um "não sabemos", um "ninguém ainda" e um "não serve para". São as três coisas que Igor não tinha coragem de escrever em uma confirmação formal, e as três de que Tadeu mais precisava.

### Quem depende tem menos poder, e pode usá-lo bem
Damaris precisa de Igor, e Igor não precisa dela. [aula:inverter] apresenta a teoria que lê poder como dependência. Quem está do lado fraco costuma tentar duas coisas: insistir ou chamar alguém maior. As duas gastam a relação. Há uma terceira, a que funcionou aqui: **baixar o preço de responder**. Ela trocou nove perguntas por uma hora, levou metade do trabalho e dividiu a assinatura.

Isso tem limite. Se Marilda disser não em dezembro, a gentileza acabou, e a pergunta sobe: "o parque quer decidir segurança com um aparelho de que ninguém cuida?". Subir **com** Igor e Marilda, e não por cima deles, é assunto de [aula:escalar2].

::: exercicio A primeira mensagem, de novo
Reescreva a mensagem de 3 de novembro. Você ainda não sabe nada do que Damaris descobriu na oficina. Use até seis frases.
:::
::: solucao
Uma versão: *"Oi, Igor. Estou ajudando o Tadeu a decidir quando fechar a trilha no feriado do dia 20, e soube que você instalou o contador do portão. Não sei se ele é seu ou se você só ajudou; se for de outra pessoa, me diz quem. Queria entender o que ele conta, e 'não sei' já me ajuda. Posso passar na oficina amanhã, por 15 minutos, e eu mesma escrevo o que entendi para você corrigir. Se não der até sexta, eu aviso o Tadeu de que o número não serve para este feriado, sem problema para você."*

**Correção, de 0 a 5.** Diz para que decisão serve e quem é afetado (1). Não supõe que ele é o dono (1). Torna "não sei" uma resposta boa (1). Tira trabalho dele, em vez de mandar uma ficha (1). Diz o que acontece sem resposta, sem ameaça (1). Perde dois pontos quem põe o diretor em cópia na primeira mensagem.
:::

**Um degrau acima.** Uma pessoa especialista percebe que o problema do parque não era um contador, e procura os outros equipamentos instalados "como favor": são eles que alimentam painéis sem que ninguém saiba. Quem dirige lê as três mensagens e a própria cópia na última. O diretor pediu "o painel no ar até o feriado", e ninguém lhe disse que o pedido incluía um dono, duas horas por mês e um aparelho novo no portão 2. Ele descobriu na quarta-feira porque alguém foi à oficina. Da próxima vez, pode perguntar antes: "de que coisas sem dono este painel depende?".

## Do outro lado do balcão
Troque de cadeira. Você cuida da tabela, e este mês chegaram onze pedidos de confirmação. Cada um tem a sua ficha, com nomes diferentes para as mesmas perguntas. Responder a todos leva dois dias. O que parecia cuidado, visto dali, é uma fila.

Um dos profissionais ouvidos por Heger resumiu para que queria a documentação: evitar problema e parar de ser interrompido [@heger2022, p. 340:14]. Os dois motivos são legítimos, e o segundo é o que move quem está cheio.

Três medidas ajudam quem é dono, e cada uma tem um custo.

- **Uma ficha publicada, com data, e um lugar para contestar.** O décimo segundo pedido vira um endereço. Custa manter: uma ficha velha com cara de nova é pior do que nenhuma.
- **Uma lista de quem depende.** Sem ela, você não tem a quem avisar uma mudança, por mais que queira. Custa pedir que as pessoas se registrem, e algumas não vão. O decreto federal manda guardar registro dos pedidos e das decisões [@decreto13201, art. 34], e serve de modelo.
- **O direito de dizer não.** "Esta tabela não serve para decidir segurança" é uma resposta completa. Custa enfrentar quem já anunciou o painel.

Do lado de quem pede, a consequência é procurar antes de perguntar. Se a ficha existe, comece por ela e pergunte só o que falta. E ofereça algo que a dona não tem. Quem usa vê erros que quem produz não vê: um aviso bem feito, com linha e exemplo, paga parte do tempo que você tomou.

## Quando pedir por escrito estraga
O conselho desta aula tem um estudo contra ele, e vale ouvi-lo. Deepak Malhotra e Keith Murnighan fizeram dois experimentos com contratos. Quando o contrato **obrigava**, as pessoas atribuíam a cooperação da outra parte ao contrato, e não à pessoa. Tirado o contrato, a confiança caía muito. Com contratos que não obrigavam, a cooperação foi considerável e a confiança resistiu melhor [@malhotra2002]. Lemos o resumo. É laboratório, entre desconhecidos.

A ponte para o nosso caso é da aula. Um registro que **descreve** ("entendemos assim, corrija") parece ficar do lado do contrato que não obriga. Um que **cobra** ("confirme formalmente até segunda") parece ficar do outro. O texto pode ser quase o mesmo. Comece pelo primeiro. Guarde o segundo para quando houver prazo, dinheiro ou risco que justifiquem, e diga o motivo.

::: limite Onde esta aula não chega
Não encontramos, nesta busca, estudo que meça quantos erros a confirmação escrita com a equipe dona evita em painéis de empresa. O argumento se apoia em ofícios vizinhos: ciência, saúde, laboratório. Origem comprada de fornecedor segue contrato, e a conversa passa por quem cuida dele. E há dados que você não deveria pedir, por mais que a ficha saia perfeita: [aula:umpedido] trata disso.
:::

# agora
## Exercícios, da ficha à qualificação
::: exercicio 1. Confirmada, deduzida ou lacuna?
Marque cada linha da ficha de um clube de xadrez que recebe inscrições de outra equipe: (a) "a data está no horário de Brasília; todas as inscrições de ontem caíram entre 8h e 22h"; (b) "categoria: sub-14, sub-18, adulto; Lia, da secretaria, 2 de março, olhando três fichas comigo"; (c) "inscrição cancelada some da tabela; o antigo analista me contou"; (d) "aviso de mudança: combinar".
:::
::: solucao
(a) Deduzida, com um raciocínio razoável. Pergunte se o servidor grava em outro fuso e converte.

(b) Confirmada: tem papel, data e exemplo. Falta dizer até quando vale.

(c) Lacuna com uma pista. O antigo analista não responde mais pela origem, e o que ele lembra pode ter mudado. É a mais perigosa das quatro, porque um cancelamento que some muda qualquer contagem sem deixar rastro.

(d) Lacuna. "Combinar" descreve uma intenção.
:::

::: exercicio 2. Escreva de um jeito que possa ser falso
Transforme em afirmações que um exemplo consiga derrubar: "os dados estão atualizados"; "o endereço é confiável"; "a tabela tem todos os sócios".
:::
::: solucao
Uma versão de cada: "às 8h, a tabela contém todo pagamento registrado até as 23h59 da véspera"; "o endereço é o último que a pessoa declarou, e ninguém o confere nos Correios"; "cada linha é um sócio com a mensalidade em dia ou com até 90 dias de atraso; quem saiu não aparece".

A segunda ficou menos bonita do que "confiável", e muito mais útil. Quem vai mandar uma carta registrada agora sabe o que pode dar errado.

Critério: para cada frase, diga que linha você procuraria para provar que é mentira. Se não conseguir, reescreva.
:::

::: exercicio 3. O que levar primeiro para a direção?
Um painel depende de quatro origens. Faltam: o significado de A; o acesso à produção de B; quem é dono de C; quem é dono de D; o aviso de mudança de C; o significado de D; o aviso de mudança de D. O significado de A já tem quem responda, e a pessoa volta de férias em uma semana. O acesso de B depende de um formulário. A direção tem dez minutos. O que você leva?
:::
::: solucao
Os donos de C e de D. São duas lacunas que impedem outras três: o aviso de C e o significado e o aviso de D. Com as duas nomeações, cinco das sete ficam resolvidas ou com alguém para responder.

O acesso de B não precisa da direção: envie o formulário hoje. O significado de A tem data. Levar as sete na ordem em que apareceram gastaria os dez minutos nas duas que já andam.
:::

::: exercicio 4. Quanto vale uma hora de contagem
Na contagem conjunta, 38 das 64 passagens eram entradas. No sábado, o aparelho marcou 412. (a) Estime as entradas com uma faixa de 95%, supondo que cada passagem seja entrada com a mesma chance, de forma independente. (b) A faixa cruza o limite de 220? (c) Que suposição preocupa mais?
:::
::: solucao
(a) A proporção é $38/64 \approx 0{,}594$. O erro padrão é $\sqrt{0{,}594 \times 0{,}406 / 64} \approx 0{,}061$. A faixa da proporção vai de $0{,}474$ a $0{,}714$, e a de entradas, de cerca de 195 a 294.

(b) Cruza. Uma hora confirma **o que** o aparelho conta, e não estima bem **quanto**. São duas perguntas, e a segunda pede mais horas, em dias diferentes.

(c) A de que a proporção é a mesma o dia todo. Das 10h às 11h as pessoas chegam; às 16h, vão embora. A faixa calculada nem enxerga esse erro. Ela supõe que ele não existe.
:::

::: exercicio 5. A partir de quanta dúvida vale esperar?
Uma rede de cinemas vai enviar um cupom a quem "não foi ao cinema neste ano", a partir da base de outra equipe. São 5.000 pessoas. Se a base contar só compras no balcão, 1.500 receberão um cupom de R\$ 8 sem precisar. Esperar a confirmação leva dois dias e atrasa uma campanha que rende R\$ 900 por dia. (a) A partir de que chance de erro vale esperar? (b) O que muda se a mensagem disser "sentimos a sua falta" a quem foi na semana passada? (c) Existe uma terceira saída?
:::
::: solucao
(a) O erro custa $1500 \times 8 = 12000$, e a espera, $1800$. Vale esperar quando $12000\,p > 1800$, isto é, $p > 0{,}15$.

(b) Entra um custo que a rede não vê na planilha: a pessoa percebe que o cinema não a reconhece. Se cada caso valer mais R\$ 4, o limite cai para $1800/18000 = 0{,}10$.

(c) Sim. Enviar hoje só a quem não aparece em **nenhuma** das duas fontes que você já tem, ou enviar a 200 pessoas e olhar as respostas. Reduzir o tamanho do erro muda a conta tanto quanto reduzir a chance dele.
:::

::: exercicio 6. Qualificação: o rio visto por outra empresa
A Defesa Civil de uma cidade fictícia quer mandar um alerta automático por celular quando o rio passar de 4 metros. O nível vem de um sensor de uma empresa de energia, rio acima. Fatos: (1) um documento de 2019 diz que a medida é em metros acima do nível do mar, menos uma constante; (2) um técnico da empresa diz, por telefone, que é a altura acima do fundo do rio; (3) as duas leituras diferem em 1,2 metro; (4) o jurídico da empresa responde por escrito: "dados fornecidos sem garantia"; (5) o mesmo técnico conta, em confiança, que no mês passado o sensor travou duas vezes e repetiu o último valor por horas; (6) as chuvas fortes começam em 20 dias; (7) a prefeitura anunciou o alerta para o mês que vem; (8) há duas pessoas no projeto.

Diga o que você confirma, com quem, em que ordem, e o que põe no ar em 20 dias.
:::
::: solucao
**O que está escondido no pedido.** Um alerta automático tem dois erros possíveis. Não avisar pode matar. Avisar à toa, algumas vezes, ensina a cidade a ignorar. A diferença de 1,2 metro leva a um ou a outro, conforme quem estiver certo.

**A unidade se resolve medindo.** Não escolha entre o documento e o telefone. Peça para ir ao sensor com o técnico e uma régua, e anote a leitura do aparelho e a da régua no mesmo minuto, em dois dias com níveis diferentes. Dois pontos mostram a constante e se ela é constante. Registre com data e as duas assinaturas.

**O sensor que trava muda o desenho.** Um valor idêntico por horas em um rio cheio é suspeito. A regra: sem variação por um tempo definido com o técnico, o sistema diz "sem leitura", e nunca "normal".

**A confidência.** Volte ao técnico: "preciso que essa informação esteja no projeto; você prefere contar, ou eu peço à empresa o histórico de falhas, sem dizer de onde veio a ideia?". Ficar calada não é opção, porque há gente morando na margem.

**"Sem garantia" é uma resposta.** Significa que a empresa não aceita responder pelo uso. Leve à prefeitura: ou se negocia um acordo, com aviso de falha e de mudança, ou a cidade instala um sensor próprio. O texto jurídico é com quem é habilitado.

**Em 20 dias.** Uma pessoa de plantão recebe o aviso do sensor, olha uma segunda fonte, como a régua da ponte ou um telefonema, e decide o alerta. O automático fica para depois de uma estação de comparação. À prefeitura: "o alerta estará no ar, com uma pessoa no meio; o automático sai quando soubermos quanto ele erra".

**Correção, de 0 a 10.** Resolve a unidade por medida, e não por autoridade (2). Trata o valor repetido como falha (2). Põe uma pessoa no caminho e diz por quanto tempo (2). Lida com a confidência sem expor nem calar (2). Lê o "sem garantia" como limite real e leva a quem decide (1). Pesa os dois erros (1). Quem usa a leitura mais prudente, avisa mais cedo e segue sem ir ao rio fica abaixo de 5.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Pedir que a equipe dona corrija um exemplo encontra mais erros de significado do que pedir que ela preencha uma ficha?

**Método.** Escolha 20 tabelas usadas por equipes que não são donas delas. Sorteie dez para a ficha em branco e dez para a "devolução com exemplo": a equipe que usa escreve o que entendeu e um caso com números. Depois, uma terceira pessoa confere cada afirmação contra a origem.

**Dado.** Número de afirmações erradas encontradas, tempo gasto por quem responde, dias até a resposta e quantas voltaram em branco.

**Ameaças à validade.** Vinte tabelas mostram só diferenças grandes. Quem usa pode escolher exemplos que já sabe que funcionam. A equipe dona conversa com a do lado, e os grupos se misturam. O tempo de resposta depende da semana: distribua os pedidos no calendário.

**Cuidado.** O resultado é sobre as tabelas e o jeito de perguntar. Não publique qual equipe errou mais. Com esse ranking, a próxima rodada voltaria toda em branco.

# lembrar
## O que está firme, e o que é aposta
**Provado aqui, com hipóteses escritas.** Quanto $n$ acertos seguidos permitem afirmar. O intervalo que equilibra perguntar e errar. Que concordar com uma cópia não informa nada. As duas primeiras contas supõem dias iguais e independentes, e a vida real tem fechamento de mês.

**Medido por outros, em outros ofícios.** Metade dos pesquisadores com e-mail ativo respondeu a um pedido de dados. Repetir em voz alta achou erro em 3,5% das ligações de um laboratório. Nenhum dos dois mede a sua empresa.

**Relatado em entrevistas.** Nithya Sambasivan e colegas ouviram 53 profissionais de inteligência artificial. Em 20,8% dos casos aparecia uma cadeia de problemas nascida da falta de documentação entre organizações. Um deles perdeu quatro meses de coleta de dados médicos com robôs, porque faltava descrição e colegas mudaram o esquema sem entender o contexto [@sambasivan2021, p. 8 e 9].

**Prática da autora e escolhas desta aula.** As nove perguntas, as três marcas, a ordem pelo que cada lacuna impede, o relógio do silêncio e a devolução com exemplo.

**Até onde lemos.** Das 16 obras desta aula, cinco foram lidas só no resumo. Estão marcadas nas fontes.

## O debate: gerar a descrição ou perguntar às pessoas?
::: debate A documentação deve sair do código ou da conversa?
**Do código.** Stephany Oliveira, na UFSCar, estudou como gerar a documentação de modelos de dados dentro do próprio ciclo de desenvolvimento, e comparou ferramentas que fazem isso. O argumento é forte: o que se escreve à mão envelhece, e o que sai do código acompanha a mudança [@oliveira2024]. Lemos o resumo. Os profissionais ouvidos por Heger também pediram o máximo de automação [@heger2022, p. 340:1].

**Da conversa.** O código sabe que `valor` é um inteiro. Não sabe que ele é o cobrado, nem que bolsistas ficam de fora. A vantagem de quem cria, descrita por Pasquetto, é justamente o que não está escrito [@pasquetto2019].

**Onde cada lado ganha.** Tipo, horário real, dependências e data da última mudança: do código. Sentido, uso para o qual o dado serve e o que ele não conta: de gente. A ficha boa tem as duas partes e mostra qual é qual. Quem automatiza a segunda metade obtém uma frase fluente, com a cara de uma confirmação e a origem de um palpite.
:::

## Perguntas em aberto
::: aberto Quanto tempo uma confirmação continua verdadeira?
O teorema do intervalo pede a taxa de mudanças sem aviso, e quase ninguém a conhece. Para estimá-la, guarde cada confirmação com data e refaça todas a cada três meses, por um ano. A parte que caiu, dividida pelo tempo, dá uma primeira taxa. Ameaça: a segunda pergunta pode ser respondida copiando a primeira.
:::
::: aberto Um rascunho escrito por modelo ajuda ou anestesia?
Uma equipe pode receber um texto pronto, gerado a partir da tabela, e só corrigir. Isso baixa o preço de responder, que era o problema de Igor. Também facilita aprovar sem ler. Um teste viável: plante um erro de significado em cada rascunho e conte quantos são corrigidos, comparando com rascunhos escritos por colegas.
:::

## O que faria esta aula mudar de conselho
- Se a origem já publica contrato testado, com dono e aviso, a ficha vira conferência de cinco minutos.
- Se o dado muda várias vezes por dia e o uso tolera erro, confirme a regra de produção, e não os valores.
- Se um estudo mostrar que a devolução com exemplo não acha mais erros do que a ficha em branco, fique com a mais curta.
- Se as normas do decreto de 2026 trouxerem prazo e forma para avisar mudanças, reveja a seção sobre a lei.

## Cinco perguntas para a segunda-feira
1. De que dado de outra equipe o seu trabalho mais importante depende, e onde está escrito o que ele significa?
2. Quem disse isso, quando, e essa pessoa ainda está lá?
3. Que campo da sua ficha é um palpite bem escrito?
4. A quem você pediu uma confirmação que custa mais para dar do que você imaginava?
5. Quem depende de um dado **seu** sem que você saiba?
