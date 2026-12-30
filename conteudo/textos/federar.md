# ideia
## "Centralizar" esconde quatro escolhas
Na reunião da rede de lojas, Teresa defende o centro e Hugo defende as áreas. Os dois usam a mesma palavra para coisas que se decidem em separado.

| Escolha | No centro | Nas áreas |
|---|---|---|
| **Onde a pessoa senta** | Ao lado de Teresa | Ao lado de Hugo |
| **Quem decide** | Teresa fixa o número da loja | Hugo escolhe o que a rota mede |
| **Onde o dado mora** | Um repositório | Um sistema por área |
| **Quem paga** | Uma verba da empresa | A verba de Entregas |

As quatro linhas não precisam cair do mesmo lado. Uma pessoa pode sentar em Entregas e aplicar uma regra escrita por Teresa. O dado pode morar em um lugar só e ter dona em oito áreas. Boa parte das brigas sobre centralizar é sobre a segunda linha, e boa parte das soluções propostas mexe na primeira ou na terceira.

Esta aula trata da segunda. O desenho dos times está em [aula:topologies], a relação entre organograma e sistema está em [aula:conway], e a proposta de data mesh inteira está em [aula:mesh2].

::: definicao Federar, nesta aula
Um desenho em que cada área decide os assuntos dela **por direito**, e não por favor, e em que as regras comuns são decididas **com as áreas** e valem para todas. Precisa das duas metades. Autonomia sem regra comum são ilhas. Regra comum sem autonomia é o centro com filiais.
:::

A definição segue a fórmula de Daniel Elazar para os países federais, governo próprio mais governo compartilhado, como a apresenta o cientista político Fernando Abrucio [@abrucio2005, p. 43]. Ele acrescenta uma diferença que as empresas costumam pular. Em um Estado unitário que descentraliza, o poder local vem do centro, e o centro pode tomá-lo de volta. Em uma federação, as partes têm direitos próprios, garantidos por um pacto escrito [@abrucio2005, p. 43].

Aplique o teste à sua organização. Se a diretoria pode desfazer a autonomia das áreas com um e-mail, o que existe é **delegação**. Pode ser um ótimo desenho. Chamar de federação cria uma expectativa que o primeiro corte de verba vai desmentir.

## Cinco palavras parecidas, cinco promessas diferentes
| Palavra | O que muda de mãos | Quem pode desfazer |
|---|---|---|
| Desconcentrar | A pessoa muda de endereço; a decisão fica no centro | O centro, a qualquer hora |
| Delegar | Uma decisão, dentro de um limite | Quem delegou |
| Descentralizar | Um conjunto de decisões, com verba | O centro, com algum custo político |
| Federar | Decisões por direito, mais voto nas regras comuns | Só o pacto, pelo caminho que ele prevê |
| Separar | Tudo, inclusive a regra | Ninguém: agora são duas empresas |

A escada é da aula, e os nomes variam de autor para autor. Ela serve para uma conversa de cinco minutos. Peça a Hugo e a Teresa que apontem, em separado, o degrau que cada um imagina. É comum que os dois digam "federar" e apontem degraus vizinhos. Hugo pensa em separar. Teresa pensa em desconcentrar.

A opção escolhida pela rede, um núcleo com pessoas nas áreas, pode ser qualquer um dos quatro primeiros degraus. O que decide é a segunda coluna.

## Monarquia, feudalismo e federação já eram a comparação em 1998
Kristin Weber escreveu em St. Gallen, na Suíça, uma das primeiras teses de doutorado sobre a organização da governança de dados. Ela recupera três nomes que Thomas Davenport e colegas tinham dado aos modos de governar informação [@weber2009tese, p. 156-158]. Na **monarquia**, uma ponta decide tudo. No **feudalismo**, cada área reina sobre os seus dados. No **federalismo**, poucas decisões são de todos, e o resto é local.

| Critério | Monarquia | Feudalismo | Federalismo |
|---|---|---|---|
| Vocabulário comum | muito alto | muito baixo | muito alto |
| Acesso aos dados | baixo | muito baixo | muito alto |
| Qualidade do dado | baixa | baixa | média |
| Eficiência da gestão | muito alta | média | média |

As notas são da comparação de 1998 que a tese adapta [@weber2009tese, p. 157]. Leia com dois cuidados. Primeiro, são julgamento de autores, e não medida. Segundo, a coluna da direita não vence em tudo: perde em eficiência para a monarquia e só chega a "média" em qualidade. Quem apresenta a federação como a soma das vantagens dos outros dois deixou essas duas linhas de fora.

## Três teorias explicam a mesma tensão por caminhos diferentes
**O saber está espalhado.** Friedrich Hayek argumentou, em 1945, que o conhecimento das circunstâncias de tempo e lugar não cabe em um centro, e que decidir bem pede deixar a decisão com quem as conhece [@hayek1945, p. 524]. É o argumento de Hugo. Ninguém no centro sabe que a rua da loja 12 fecha nas quartas-feiras por causa da feira.

**As preferências diferem, e as decisões vazam.** A economia dos governos locais olha para dois números: quanto os lugares diferem entre si e quanto a decisão de um afeta os outros. Timothy Besley e Stephen Coate mostram que o peso relativo dos dois sistemas depende mesmo dessas duas coisas, e por uma razão menos bonita que a do livro-texto: com a conta dividida entre todos, cada representante puxa o gasto para o seu lugar [@besley2003]. A regra central não cai do céu. Ela é negociada por gente com interesse.

**As pessoas exageram.** Ricardo Alonso, Wouter Dessein e Niko Matouschek montaram um modelo em que os gerentes sabem mais sobre a própria divisão e puxam para ela. Se o centro decide, eles exageram o caso para arrastar a decisão. Quanto mais o centro busca o meio-termo, mais vale exagerar, e pior fica a informação que sobe [@alonso2008, p. 2-4]. A próxima parte mostra o resultado, que contraria a intuição.

As três fazem perguntas diferentes a Yara. O que só a área sabe? Quanto a escolha de uma atrapalha as outras? E quanto cada área ganha ao distorcer o que conta ao centro?

## Tamanho e maturidade são duas entre várias condições
O objetivo desta aula fala em tamanho e maturidade. A tese de Weber lista sete condições externas que empurram o desenho, tiradas de estudos sobre gestão de TI [@weber2009tese, p. 50]. O artigo que ela publicou com Boris Otto e Hubert Österle, a partir de um projeto com seis empresas internacionais, leva essa ideia de contingência para a governança de dados [@weber2009].

| Condição | Puxa para o centro | Puxa para as áreas |
|---|---|---|
| Estratégia da empresa | Lucro | Crescimento |
| Tamanho | Pequena | Grande |
| Variedade de produtos e mercados | Parecidos | Diferentes |
| Estrutura que já existe | Centralizada | Descentralizada |
| Postura no mercado | Defende posição | Explora novidade |
| Processos | Iguais no mundo todo | Locais |
| Regulação | Forte | Ausente |

A maturidade aparece à parte, entre as condições **internas**: as capacidades e a motivação das pessoas, e a disposição para mudar. Empresas muito hierárquicas têm mais dificuldade com coordenação horizontal e decisão descentralizada [@weber2009tese, p. 51].

A tabela é útil, e não decide. Na mesma tese, a DB Netz, empresa que cuida da infraestrutura ferroviária alemã, aparece com três condições puxando para o centro e outras três para as regiões. O texto chama isso de *contradição ainda não resolvida*, e o resultado foi uma mistura que gerou tensão entre as regiões e a sede [@weber2009tese, p. 191]. A maioria das empresas de verdade é assim. A sua rede de lojas também: é grande, tem processos locais, e mexe com dado pessoal.

## Sem confiança, a autonomia não dura
Falta uma condição na tabela. Nicholas Bloom, Raffaella Sadun e John Van Reenen mediram quanto a sede deixa os gerentes de fábrica decidirem sobre investimento, contratação, produção e vendas, em quase 4 mil empresas de 12 países. Empresas com sede em regiões de **confiança alta** descentralizam bem mais. Para chegar mais perto de causa, olharam para dentro de multinacionais: a confiança entre o país da matriz e o da filial acompanha a autonomia da filial [@bloom2012, p. 1663-1665].

O estudo trata de fábricas e de confiança medida por região, e não de equipes de dados. Mesmo assim, traz uma pergunta que organograma nenhum responde. Quando Hugo errar um número pela primeira vez, a diretoria vai ajudar a corrigir ou vai recolher a autonomia? Se for a segunda, melhor não prometer a federação.

# imagine
## O condomínio acerta no cano e esconde a assembleia
**Onde acerta.** A cor da sala não atravessa a parede. O cano atravessa. Essa é a pergunta que separa os assuntos: o que eu faço aqui chega ao vizinho? E a história mostra que o vizinho de baixo descobre tarde, pelo teto. Um identificador diferente também pinga devagar.

**Onde engana.** No prédio, o cano foi instalado por uma construtora, antes de qualquer morador. Em uma empresa, os canos já existem, cada um de um jeito, e as pessoas estão morando ali enquanto a reforma acontece. Padronizar tem o custo de quebrar parede ocupada.

**O que esconde.** A história tem síndica e não tem **assembleia**. Quem decidiu que o elevador para à meia-noite? Se foi a síndica sozinha, quem trabalha de madrugada não foi ouvida. Uma regra comum decidida por poucas pessoas é uma regra do centro com nome de todos. Um segundo silêncio: os apartamentos não são iguais. O térreo não usa o elevador e paga por ele. Nas regras comuns de dados, a área pequena costuma pagar o mesmo esforço da grande por um benefício menor.

# preveja
## Prevemos que mais coordenação pede mais centro
Parece lógico. Se é muito importante que as áreas combinem, ponha uma pessoa acima delas. Alonso, Dessein e Matouschek mostram que o raciocínio falha quando quem sabe também tem interesse. Conforme combinar fica mais importante, os gerentes passam a precisar uns dos outros, conversam melhor e exageram menos **entre si**. Com o centro acontece o inverso: cada um sabe que virá um meio-termo e exagera para puxá-lo. O resultado do modelo é que descentralizar pode ganhar **mesmo quando coordenar é muito importante** [@alonso2008, p. 3-4].

O resultado tem condição. Se cada gerente só pensa na própria divisão e coordenar importa, o centro ganha [@alonso2008, p. 26]. A pergunta prática para Yara, então, é sobre o bônus de Hugo. Se ele é avaliado só por Entregas, a autonomia dele vai custar caro a Vendas. O modelo em detalhe aparece em [aula:ea]; aqui interessa o conselho: **antes de mudar o organograma, olhe o que cada chefe ganha com o acerto do vizinho**.

## Prevemos que empresa grande descentraliza
A tabela da parte anterior diz isso. Kristina McElheran examinou quem decidia a compra de sistemas em cerca de 6.700 fábricas de mais de 3 mil empresas dos Estados Unidos. Achou o contrário para o tamanho puro: mais vendas, mais gente e mais fábricas andavam com decisão **mais central**. O que andava com autonomia era a **diversidade** das operações e o peso da fábrica nas vendas da empresa [@mcelheran2010, p. 3-4 e 34].

Já no estudo de Bloom e colegas, as empresas maiores são mais descentralizadas [@bloom2012, p. 1665]. Os dois podem estar certos. Um mede a compra de tecnologia, em que comprar junto dá desconto e evita sistemas que não conversam. O outro mede investimento, contratação, produção e vendas.

A lição para o caso é trocar a variável. "Temos 8 áreas" diz pouco. "Temos 8 áreas que fazem 8 coisas diferentes" diz muito. Oito lojas iguais pedem um centro. Oito negócios pedem outra coisa.

## Prevemos que as áreas querem a autonomia
Hugo quer. As outras sete áreas talvez não. Kathrine Vestues e colegas acompanharam a NAV, o órgão norueguês de trabalho e bem-estar, quando ela passou a entregar às equipes de desenvolvimento a responsabilidade pelos dados. Uma pessoa da equipe central previu o que aconteceria: dado fica *lá embaixo na lista* de quem desenvolve sistemas, que pensa em quem usa a tela [@vestues2022, p. 9]. Na indústria alemã chamada Alpha, estudada por Philipp Kernstock e colegas, preencher o catálogo dava um trabalho que não beneficiava quem o fazia [@kernstock2024, p. 9].

A previsão melhor é desigual. Uma ou duas áreas abraçam, algumas aceitam se vier gente junto, e outras recebem a responsabilidade como castigo. Conte quantas são de cada tipo antes de desenhar.

## Prevemos que o centro é neutro
Nas conversas sobre federação, as áreas têm interesses e o centro tem princípios. É uma previsão gentil com Teresa e errada. O núcleo também ganha e perde: mais regras comuns pedem mais núcleo, e mais dados em um lugar só dão mais importância a quem cuida do lugar.

Besley e Coate acham algo parecido nos governos. O sistema central deles não é uma pessoa sábia olhando do alto. É uma assembleia de representantes, cada um com a sua região, dividindo a conta entre todos [@besley2003]. A regra que sai dali carrega o acordo, e não a melhor resposta.

A correção é barata. Quando o núcleo propuser uma regra, peça que ele responda à mesma pergunta que faz às áreas: **o que vocês ganham com isso, e o que perdem?** Teresa, na primeira passada, respondeu sem que ninguém pedisse. Perde controle, ganha tempo.

## Prevemos que o desenho escolhido fica
A reunião de Yara termina com uma decisão, e todo mundo prevê que ela valerá por anos. O desenho certo de hoje foi escolhido para 8 áreas, cinco pessoas e a confiança que existe agora. As três coisas mudam. A organização que a NAV tinha servia a poucos sistemas que mudavam devagar, e deixou de servir em dois ou três anos [@vestues2022, p. 8].

Uma previsão mais útil é escrever, junto com a decisão, **o fato que a derrubaria**. "Voltamos a discutir se a espera das áreas sem pessoa própria passar de 15 dias por dois meses." A primeira passada já fez isso no quadro da decisão, com três condições. Falta dar a cada uma um número, uma dona e uma data no calendário.

## Prevemos que o identificador é um detalhe técnico
Na Alpha, o mesmo cliente podia ter identidades diferentes em departamentos diferentes, e juntar os dados exigia muito trabalho manual [@kernstock2024, p. 8]. Na NAV, a dúvida era com que chave identificar uma pessoa: o número de nascimento para todo mundo, ou uma chave por domínio? Havia várias em uso [@vestues2022, p. 10-11].

Duas organizações grandes, dois países, e o mesmo lugar do vazamento. O caso das lojas 007 e 7 parece bobo no papel, e é o problema mais comum da lista. Ele passa despercebido porque nenhuma área o sente sozinha. Só dói em quem cruza.

# rodar
## A lista de Yara é uma conta de dois números
Yara pediu duas colunas: o que custa caro divergir e o que só a área sabe decidir. O desafio da primeira passada comparou duas notas. Dá para ir mais fundo e descobrir **quando** o centro ganha, com um modelo pequeno.

São $n$ áreas. Para uma regra qualquer, a área $i$ tem um valor ideal $\theta_i$. Pode ser, por exemplo, quantos dias esperar antes de chamar um pedido de atrasado. Ela escolhe $d_i$. Ficar longe do ideal incomoda, com peso $a$. Ficar longe das outras também, porque os dados se cruzam, com peso $c$ por par de áreas:

$$ L = a\sum_i (d_i-\theta_i)^2 + c\sum_{i<j}(d_i-d_j)^2 $$

Chame de $S$ o quanto as áreas diferem: $S = \sum_i(\theta_i-\bar\theta)^2$, em que $\bar\theta$ é a média.

::: teorema Quando a regra única vence
Entre os dois extremos, cada área no seu ideal ou todas na média, a regra única custa menos exatamente quando $c\,n > a$.
:::
::: demonstracao
Com regra única, $d_i=\bar\theta$. O segundo termo zera, e a perda é $aS$. Com cada área no ideal, o primeiro termo zera, e a perda é $c\sum_{i<j}(\theta_i-\theta_j)^2$. Falta calcular essa soma. Some $(\theta_i-\theta_j)^2$ sobre todos os pares ordenados: $\sum_i\sum_j(\theta_i^2-2\theta_i\theta_j+\theta_j^2) = 2n\sum\theta_i^2-2(\sum\theta_i)^2 = 2nS$. Cada par foi contado duas vezes, então a soma por pares é $nS$, e a perda é $c\,n\,S$. A regra única vence quando $aS < c\,n\,S$, isto é, $c\,n > a$.
:::

Duas surpresas saem daí.

**O tamanho entra pelo cruzamento.** Quanto mais áreas trocam dados, mais a regra única compensa. Com 3 áreas, divergir ainda pode sair barato. Com 8, a mesma divergência incomoda 28 pares. A frase "crescemos, vamos descentralizar" vale para decisões que ninguém cruza, e se inverte para as que todo mundo cruza.

**A diferença entre as áreas some da conta.** $S$ multiplica os dois lados. Áreas muito diferentes tornam a escolha mais **cara**, qualquer que ela seja. Não dizem qual fazer. Quem argumenta "somos muito diferentes, logo cada um por si" esqueceu metade do termo.

## O meio-termo combinado nunca perde, e economiza no máximo metade
Entre os extremos existe um terceiro caminho: cada área se aproxima da média, sem chegar nela.

::: teorema O ganho da faixa combinada
A menor perda possível é $\dfrac{a\,c\,n}{a+c\,n}\,S$. Ela nunca passa da perda do melhor extremo, e nunca é menor que a metade dela.
:::
::: demonstracao
Escreva $e_i=\theta_i-\bar\theta$ e tente $d_i=\bar\theta+x\,e_i$, com $x$ entre 0 e 1. A perda vira $a(1-x)^2S + c\,n\,x^2S$. Derivando e igualando a zero, $x = a/(a+c\,n)$. Substituindo, chega-se a $\frac{a\,c\,n}{a+c\,n}S$. Esse ponto é mínimo entre todas as escolhas: $L$ é convexa, e em $d_i=\bar\theta+x\,e_i$ a derivada em cada $d_i$, $2a(d_i-\theta_i)+2c\sum_j(d_i-d_j) = 2e_i[-a(1-x)+c\,n\,x]$, é zero. Agora chame $p=a$, $q=c\,n$ e suponha $p\le q$. Como $\frac{q}{p+q}$ está entre $\frac12$ e 1, a perda $p\cdot\frac{q}{p+q}S$ está entre metade e o total de $pS$, que é a perda do melhor extremo. O caso $q\le p$ é igual.
:::

O resultado põe um preço na reunião de negociação. Combinar uma faixa, "entre 2 e 4 dias, e cada área declara o seu", é sempre pelo menos tão bom quanto os extremos, e o ganho **tem teto**: metade do custo do melhor deles. O maior ganho aparece quando $a = c\,n$, o empate. Longe do empate, a faixa quase não ajuda. Gaste reunião nas regras divididas e decida depressa as claras.

::: limite Onde este modelo não vale
Ele mede distância, e muita regra não tem meio. O número da loja é 007 ou é 7: uma média entre os dois não existe. Para identificador, código e definição legal, a divergência custa quase o mesmo se for pequena ou grande. Aí só existem os extremos, e o primeiro teorema decide. O modelo também supõe que todos dizem o próprio $\theta_i$ com sinceridade. A parte anterior mostrou por que não dirão.
:::

```svg alt="Barras com três desenhos para a mesma regra: cada área no seu ideal, 120; todas iguais, 40; faixa combinada, 30" legenda="Barra menor é melhor. Aqui o custo de divergir é o triplo do custo de se adaptar. A regra única já resolve quase tudo, e a faixa tira mais um pouco."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="14" y="30" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">cada um por si</text><rect x="14" y="36" width="312" height="24" rx="4" fill="#fb8b8b"/><text x="336" y="54" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">120</text><text x="14" y="88" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">regra única</text><rect x="14" y="94" width="104" height="24" rx="4" fill="#6aaeff"/><text x="128" y="112" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">40</text><text x="14" y="146" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">faixa combinada</text><rect x="14" y="152" width="78" height="24" rx="4" fill="#34d399"/><text x="102" y="170" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">30</text><text x="14" y="204" font-size="15" text-anchor="start" fill="#a9b7c6">perda de cada desenho</text></svg>
```

## Divergir também ensina, se alguém comparar
O modelo trata a diferença entre as áreas como puro custo. Falta um benefício. Oito áreas que calculam a rota de oito jeitos são oito tentativas de achar um bom jeito.

Suponha que a qualidade de cada tentativa caia ao acaso entre 0 e 1. O centro escolhe um jeito para todos e tira, em média, 0,5. Se $n$ áreas tentam por conta própria e depois **todas adotam o melhor**, a média do melhor é $n/(n+1)$: 0,75 com 3 áreas, 0,83 com 5 e 0,89 com 8.

::: demonstracao O melhor de n sorteios
O melhor de $n$ sorteios fica abaixo de $x$ só se todos ficarem, com probabilidade $x^n$. O valor médio de uma quantidade entre 0 e 1 é $\int_0^1 (1-x^n)\,dx = 1-\frac{1}{n+1} = \frac{n}{n+1}$.
:::

A economia dos governos chama isso de *federalismo de laboratório*, um dos temas da revisão de Wallace Oates sobre federalismo fiscal [@oates1999]. O nome engana, porque laboratório tem alguém anotando. Se cada área tentar e **ninguém comparar**, a média das oito continua em 0,5, e a empresa pagou o custo da divergência sem levar a lição. Um núcleo que só vigia padrão perde metade da sua utilidade. A outra metade é reunir as áreas, pôr os oito jeitos lado a lado e espalhar o melhor.

A conta também ensina quando parar. Da terceira para a oitava área, o ganho é de 0,14. Da oitava para a vigésima, 0,06. Para aprender, três ou quatro áreas diferentes já rendem a maior parte, e as outras podem esperar o resultado.

## Espalhar as mesmas cinco pessoas faz a espera crescer sete vezes
A primeira passada tratou os pedidos como se chegassem um por um, no ritmo exato. Na vida, três chegam na segunda-feira e nenhum na quinta. A teoria das filas trata disso, e traz uma conta contra Hugo.

Compare dois arranjos com as mesmas cinco pessoas, oito pedidos por mês cada. No primeiro, uma fila única: quem fica livre pega o próximo. No segundo, cinco filas, uma por pessoa, com um quinto dos pedidos em cada.

```python rodar
from math import factorial


def espera_em_dias(chegam, por_pessoa, pessoas):
    carga = chegam / por_pessoa
    livre = sum(carga**k / factorial(k) for k in range(pessoas))
    topo = carga**pessoas / factorial(pessoas)
    cheio = topo * pessoas / (pessoas - carga)
    chance = cheio / (livre + cheio)
    return 30 * chance / (pessoas * por_pessoa - chegam)


print("pedidos  fila unica  cinco filas")
for mes in (24, 32, 36, 38):
    junta = espera_em_dias(mes, 8, 5)
    solta = espera_em_dias(mes / 5, 8, 1)
    print(f"{mes:>7}  {junta:>8.1f} d  {solta:>9.1f} d")

print("seis pessoas, 40 pedidos:", end=" ")
print(f"{espera_em_dias(40, 8, 6):.1f} dias")
```

Com 32 pedidos por mês, a fila única espera cerca de 2 dias. As cinco filas esperam 15. O motivo é visível em qualquer banco: com filas separadas, uma pessoa fica parada enquanto outra tem seis na frente. O custo de espalhar aparece **antes** de qualquer discussão sobre padrão.

A conta traz ainda um aviso sobre o caso. Cinco pessoas atendem 40, e chegam 40. A primeira passada disse que a fila *para de crescer*, e isso vale se tudo for regular. Com chegadas irregulares e **nenhuma** folga, a espera desse modelo não tem limite: os dias parados não voltam, e os dias cheios acumulam. Com seis pessoas, a espera cai para cerca de 2 dias. Yara deve pedir seis, ou combinar com as áreas que chegam menos de 40. O raciocínio está em [aula:little].

## Por que, então, a pessoa ao lado ainda pode ganhar
A fila separada só empata se a pessoa trabalhar mais rápido por estar perto. Com 32 pedidos por mês, o tempo total, espera mais trabalho, fica igual quando ela é cerca de **44%** mais rápida. Com 36, cerca de 30%. É muito. E às vezes acontece.

Hummy Song, Anita Tucker e Karen Murrell acharam um caso assim onde ninguém esperava. Em um pronto-socorro, compararam a fila única, com cada paciente entregue a um médico na vez, com o sistema em que cada médico tinha os **seus** pacientes desde a chegada. A teoria manda preferir a fila única. O tempo de permanência foi 17% **menor** com os pacientes de cada um, 39 minutos a menos para um caso de gravidade média. As entrevistas sugerem o motivo: sentindo-se responsáveis, os médicos passaram a cuidar do fluxo, a cobrar exame, a liberar leito [@song2015].

É um hospital, com médicos que controlam parte do próprio fluxo. Não prova que analistas farão igual. Prova que a conta da fila tem uma hipótese escondida, a de que a pessoa trabalha do mesmo jeito nos dois arranjos. Hugo tem razão **se** a proximidade mudar o trabalho. Teresa tem razão se mudar só a cadeira.

::: experimento Meça antes de mover alguém
Pegue 20 pedidos de uma área, já resolvidos. Para cada um, separe o tempo em três: esperando a vez, entendendo o assunto, fazendo. Se a maior parte for **espera**, falta gente, e mudar de cadeira piora. Se for **entendimento**, a pessoa ao lado pode ganhar os 44%. Se for trabalho, nenhum dos dois ajuda, e a pergunta é o que automatizar.
:::

## O número comum fica mais caro a cada mês de espera
Teresa quer padronizar já. Hugo pede para esperar a próxima reforma do sistema. Ponha os dois em uma conta. Trocar o código em um sistema custa $k$ horas, e a rede tem $m$ sistemas, com um novo a cada dois meses. Enquanto o código não é comum, cada mês cobra $h$ horas de conserto e conferência.

Com números inventados, $k = 30$, $m = 12$ e $h = 40$:

| Quando padronizar | Troca dos sistemas | Conserto acumulado | Total |
|---|---|---|---|
| Agora | 12 × 30 = 360 | 0 | 360 h |
| Em 6 meses | 15 × 30 = 450 | 6 × 40 = 240 | 690 h |
| Em 12 meses | 18 × 30 = 540 | 12 × 40 = 480 | 1.020 h |

Cada mês de espera custa 55 horas: 40 de conserto e 15 porque a cada dois meses nasce mais um sistema com o código velho. A segunda parcela é a que Hugo não vê, e ela some com uma regra pequena: **sistema novo nasce com o número novo**, mesmo que os velhos esperem. Com essa regra, adiar a reforma dos velhos custa só o conserto. Foi o que a lei do CPF e a mudança do CNPJ fizeram, como a próxima parte mostra: o novo primeiro.

Esperar pode ser certo. Se o sistema de Entregas for trocado em três meses de qualquer jeito, reformar o antigo joga 30 horas fora. A conta mostra o tamanho do que se paga pela espera, e não que ela é sempre um erro.

## Sem número comum, cada par de áreas precisa de uma tradução
Quando cada área tem o seu código, cruzar dados exige uma tabela de equivalência por par. Com $n$ áreas são $n(n-1)/2$. Com um código comum, cada área mantém uma só tradução, a da sua língua para a comum: $n$.

| Áreas | Traduções por par | Com código comum |
|---|---|---|
| 3 | 3 | 3 |
| 5 | 10 | 5 |
| 8 | 28 | 8 |
| 12 | 66 | 12 |

```svg alt="À esquerda, cinco áreas ligadas duas a duas por dez linhas; à direita, as mesmas cinco ligadas por cinco linhas a um código comum no centro" legenda="Conte as linhas. Cada uma é uma tabela de equivalência que alguém precisa manter: dez de um lado, cinco do outro."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M172 78L104 28" stroke="#fb8b8b" stroke-width="2.5"/><path d="M146 158L104 28" stroke="#fb8b8b" stroke-width="2.5"/><path d="M146 158L172 78" stroke="#fb8b8b" stroke-width="2.5"/><path d="M62 158L104 28" stroke="#fb8b8b" stroke-width="2.5"/><path d="M62 158L172 78" stroke="#fb8b8b" stroke-width="2.5"/><path d="M62 158L146 158" stroke="#fb8b8b" stroke-width="2.5"/><path d="M36 78L104 28" stroke="#fb8b8b" stroke-width="2.5"/><path d="M36 78L172 78" stroke="#fb8b8b" stroke-width="2.5"/><path d="M36 78L146 158" stroke="#fb8b8b" stroke-width="2.5"/><path d="M36 78L62 158" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="104" cy="28" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="172" cy="78" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="146" cy="158" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="62" cy="158" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="36" cy="78" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="104" y="204" font-size="18" text-anchor="middle" fill="#fb8b8b" font-weight="700">10 tabelas</text><text x="104" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">par a par</text><path d="M296 28L296 100" stroke="#34d399" stroke-width="2.5"/><path d="M364 78L296 100" stroke="#34d399" stroke-width="2.5"/><path d="M338 158L296 100" stroke="#34d399" stroke-width="2.5"/><path d="M254 158L296 100" stroke="#34d399" stroke-width="2.5"/><path d="M228 78L296 100" stroke="#34d399" stroke-width="2.5"/><circle cx="296" cy="100" r="20" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="296" y="106" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">007</text><circle cx="296" cy="28" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="364" cy="78" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="338" cy="158" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="254" cy="158" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="228" cy="78" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="296" y="204" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">5 tabelas</text><text x="296" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">código comum</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M296 28V80"/></circle></svg>
```

Com 3 áreas dá empate, e por isso ninguém liga. Com 8, são 28 tabelas para alguém manter, e nenhuma delas tem dona. A linha da empresa de 3 áreas explica por que o problema chega sem aviso: o arranjo que funcionou no começo não quebrou, ele encareceu.

# linhas
## Cada regra responde a quatro perguntas antes de escolher um lado
As duas notas da primeira passada continuam boas para uma reunião curta. Para as regras que doem, faça quatro perguntas, nesta ordem.

1. **Alguém de fora se machuca se cada área fizer do seu jeito?** Dado pessoal, dinheiro, lei. Se sim, a regra é comum, e a conversa é sobre como.
2. **Dá para traduzir depois?** Um horário em formatos diferentes se converte sem perda. "Cliente ativo" com dois sentidos não se converte, porque a informação que falta não foi guardada.
3. **Quantas áreas cruzam isto?** Regra que duas áreas usam é assunto das duas, e não da empresa.
4. **O que a área sabe que ninguém mais sabe?** Peça um exemplo concreto do mês passado. Se não vier nenhum, talvez seja costume, e não saber.

| Regra da rede de lojas | Machuca? | Traduz? | Quem cruza | Onde fica |
|---|---|---|---|---|
| Número da loja | não | mal | todas | comum, sem exceção |
| Quem acessa telefone de cliente | sim | não se aplica | todas | comum, sem exceção |
| Definição de "pedido entregue" | não | não | Vendas, Entregas, Finanças | combinada entre as três |
| Dias para chamar de atrasado | não | sim, se guardar as datas | duas | faixa, com valor declarado |
| Moeda e fuso horário | não | sim | todas | comum, por ser barato |
| Nome das colunas internas | não | sim | nenhuma | área |
| Ferramenta de painel | não | não se aplica | nenhuma | área, dentro da verba |
| Prazo de guarda | sim | não | jurídico e donas | comum, com exceção escrita |
| Meta de estoque | não | não se aplica | compra central | área, com compra ouvida |

A terceira e a quarta linhas são as que os desenhos de "centro contra áreas" não sabem escrever. Entre comum e local existem dois degraus: **combinada** entre quem cruza, e **faixa** com valor declarado. Boa parte do federalismo mora neles.

```svg alt="Quatro degraus de cima para baixo: comum, combinada, faixa e livre, com um exemplo de cada um" legenda="Comece pelo degrau de baixo e suba só com motivo. Quanto mais alto, mais gente precisa concordar para mudar."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="14" y="14" width="210" height="50" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="28" y="45" font-size="17" text-anchor="start" fill="#c084fc" font-weight="700">comum</text><text x="212" y="45" font-size="15" text-anchor="end" fill="#e6edf3">número da loja</text><rect x="14" y="76" width="264" height="50" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="28" y="107" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">combinada</text><text x="266" y="107" font-size="15" text-anchor="end" fill="#e6edf3">"pedido entregue"</text><rect x="14" y="138" width="318" height="50" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="28" y="169" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">faixa</text><text x="320" y="169" font-size="15" text-anchor="end" fill="#e6edf3">dias até o atraso</text><rect x="14" y="200" width="372" height="50" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="28" y="231" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">livre</text><text x="374" y="231" font-size="15" text-anchor="end" fill="#e6edf3">nome das colunas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M8 252V24"/></circle></svg>
```

Comece pelo degrau de baixo e suba só quando uma das perguntas obrigar. É o que a tese de Weber chama de **subsidiariedade**: só o que é importante para todos sobe, e as áreas agem com independência no resto [@weber2009tese, p. 158].

## O pacto cabe em uma página, e tem direitos dos dois lados
::: exemplo O pacto de dados da rede, preenchido
**1. O que é de cada área.** Relatórios, métricas próprias, nomes internos, prioridade do trabalho. O núcleo não veta.

**2. O que é de todos.** Número da loja; quem acessa dado pessoal; prazo de guarda; as seis métricas da diretoria.

**3. Como uma regra comum nasce.** Qualquer área propõe. O texto diz que problema resolve e quem paga a adaptação. As áreas que cruzam o dado têm dez dias úteis para responder. Decide a mesa: uma pessoa por área e uma do núcleo. Sem acordo, Yara decide em cinco dias e escreve a razão.

**4. Como uma regra comum morre.** Toda regra vale por um ano. Sem renovação, cai.

**5. Exceção.** Com motivo, prazo e nome. Mais de três exceções à mesma regra abrem a revisão da **regra**.

**6. O que o núcleo deve às áreas.** O número de uma loja nova em um dia útil. Uma conferência automática que avisa antes de quebrar. Ajuda para adaptar o que existe.

**7. O que as áreas devem ao núcleo.** Usar o número comum em tudo o que sai da área. Uma pessoa com tempo reservado, quatro horas por semana.

**8. Quem não tem gente.** Áreas sem pessoa de dados ficam com o núcleo, sem perder o voto.
:::

O item 6 é o que diferencia um pacto de um regulamento. O item 4 impede que as regras só se acumulem. O item 8 protege quem costuma sumir da conversa: em uma mesa de oito, as duas áreas com pessoas de dados falam mais.

Compare com um pacto de verdade em formação. Na NAV, a equipe da plataforma decidiu começar com poucas regras, para não virar o grande decisor, e buscava um fórum em que quem produz e quem consome combinasse as próximas [@vestues2022, p. 10-11]. É o item 3 nascendo na prática. O risco dessa escolha aparece na mesma página: a pergunta sobre a chave de identificação continuava aberta.

## A regra comum que a máquina confere não depende de Teresa
"Vou ter de escrever regras que se entendam sem mim", disse Teresa. Zhamak Dehghani leva a frase ao limite: no desenho federado dela, a governança é **computacional**, e as regras globais são aplicadas de forma automática pela plataforma em cada produto de dados [@dehghani2020].

Veja o tamanho mínimo disso. A regra do número da loja, "três dígitos, com zeros à esquerda, e a loja existe", cabe em uma consulta que roda antes de publicar.

```sql rodar
create table lojas (loja text primary key);
insert into lojas values ('007'), ('012'), ('031');

create table chegou (area text, loja text, pedidos integer);
insert into chegou values
  ('Vendas', '007', 120),
  ('Vendas', '012', 80),
  ('Entregas', '7', 110),
  ('Entregas', '012', 79),
  ('Entregas', '099', 4);

select c.area, c.loja,
  case
    when not regexp_full_match(c.loja, '[0-9]{3}')
      then 'formato: use tres digitos'
    when l.loja is null
      then 'loja nao existe no cadastro'
    else 'ok'
  end as conferencia
from chegou c left join lojas l on l.loja = c.loja
order by c.area, c.loja;
```

A mensagem importa tanto quanto a trava. "Use três dígitos" ensina o que fazer. "Erro 14" manda a pessoa de volta para a fila do centro, e o ganho some.

Nem tudo vira consulta. Bode e colegas entrevistaram quinze pessoas envolvidas em implantações de data mesh. A mudança para a governança federada foi o principal desafio apontado, e a execução automática das regras ainda tinha limites, sobretudo em segurança, regulação e privacidade [@bode2024, p. 10]. "Esta finalidade é compatível?" não tem expressão regular. Essas ficam com pessoas, e o assunto está em [aula:papeldado].

## Uma objeção à regra precisa de uma razão que se possa testar
O item 3 do pacto dá dez dias para as áreas responderem. Se a mesa exigir que todas aprovem, uma área calada trava as outras sete, e o assunto está em [aula:quemdecide]. Se a maioria decidir, as cinco áreas parecidas vencem sempre as três diferentes, que são as que mais sofrem com uma regra errada.

Um caminho entre os dois é decidir por **objeção**. A regra passa, a menos que alguém apresente um dano. Para contar, a objeção responde a três perguntas: o que deixa de funcionar, para quem, e que mudança no texto resolveria.

- "Não gosto de três dígitos" não conta.
- "Temos 1.200 pontos de entrega, e três dígitos só chegam a 999" conta, e muda a regra.

O segundo exemplo mostra o que se perde quando a regra é escrita sem quem a usa. Também mostra por que a área precisa de alguém com tempo para ler o texto. Silêncio por falta de gente parece concordância na ata.

## Um número comum é uma promessa de longo prazo: o caso do CNPJ
O Brasil fez, em 2026, a experiência que toda rede de lojas teme. O número que identifica empresas passou a aceitar **letras**. A Receita Federal explicou que a procura por novos números crescia e que era preciso aumentar as combinações. As inscrições novas a partir de julho de 2026 podem ter letras nas doze primeiras posições. As antigas não mudam, os dois formatos convivem, e o tamanho continua em 14 [@receita2026, perguntas 2 a 7].

Um centro decidiu, e o país inteiro adaptou. A própria Receita avisa que haverá **custo** para as empresas, que precisam ler o formato novo e recalcular o dígito verificador [@receita2026, pergunta 16].

```sql rodar
create table empresas (cnpj text);
insert into empresas values
  ('00530352000159'),
  ('12ABC34501DE35');

select cnpj,
       try_cast(cnpj as bigint) as guardado_como_numero,
       length(cnpj) as posicoes
from empresas
order by cnpj;
```

Quem guardou o CNPJ como número já perdia os zeros da esquerda no primeiro caso, o mesmo defeito da loja 7. No segundo, perde tudo. Três lições para o número da loja. Guarde identificador como **texto**, mesmo que só tenha dígitos. Não ponha significado dentro dele: a Receita fez as letras aleatórias, sem ligação com estado ou natureza da empresa [@receita2026, pergunta 18]. E escolha um formato que aguente crescer, porque a segunda mudança custa mais que a primeira.

## Um número só não junta os cadastros sozinho
A Lei nº 14.534, de 2023, fez do CPF o número *único e suficiente* para identificar o cidadão nos bancos de dados de serviços públicos. O artigo 1º manda incluí-lo em uma lista longa de documentos, da certidão de nascimento ao Cartão Nacional de Saúde. O artigo 9º deu **12 meses** para adaptar sistemas e atendimento e **24 meses** para que os cadastros conversassem por esse número [@lei14534, arts. 1º e 9º].

Os prazos são a parte instrutiva. A lei resolve a regra em uma frase. Dá o dobro do tempo para a **interoperabilidade**, porque adotar um número é um trabalho e ligar as bases por ele é outro. Não verificamos quanto disso foi cumprido. Para a rede de lojas, o conselho é copiar a forma: uma data para usar o número no que é novo, outra para corrigir o que é velho.

Uma pessoa sem o número não pode virar uma pessoa sem serviço. Toda regra comum de identificação precisa dizer o que acontece com quem ainda não cabe nela.

## Duas chefias, uma tabela
A opção escolhida pela rede põe uma pessoa de dados em Entregas, com dois chefes. A frase "precisa ser escrito" merece o texto.

| Assunto | Hugo, da área | Teresa, do núcleo |
|---|---|---|
| O que fazer esta semana | decide | é informada |
| Como modelar o dado da rota | opina | opina; decide a pessoa |
| Usar o número comum | cumpre | decide |
| Férias e horário | decide | é informada |
| Avaliação anual | escreve sobre o resultado | escreve sobre o ofício |
| Formação e plano de carreira | libera o tempo | decide com a pessoa |
| Discordância entre os dois | sobe a Yara em cinco dias | sobe a Yara em cinco dias |

A última linha é a que se esquece. Sem ela, quem resolve a briga dos chefes é a pessoa com menos poder na sala. As linhas de avaliação e carreira também importam: longe do núcleo, essa pessoa perde colegas de ofício, e uma [aula:comunidade] ajuda.

## Três maneiras de pôr a pessoa na área
"Uma pessoa em Entregas" pode ser três contratos diferentes, com efeitos diferentes.

**Emprestada.** Ela é do núcleo e passa um trimestre em Entregas. Leva o padrão, traz o assunto e volta. Bom para começar e para um problema com fim. O risco é sair quando começava a entender.

**Dividida.** Ela é das duas, com a tabela de cima. Bom quando metade do trabalho depende do assunto e metade do ofício. O risco é ter dois trabalhos inteiros em uma semana só. Escreva a proporção, 60 e 40, e confira na agenda, e não no discurso.

**Da área.** Ela é de Entregas, e o pacto é o único laço com o núcleo. Bom quando a área já tem mais de uma pessoa de dados. O risco é a solidão técnica: sem colegas de ofício, ninguém revisa o que ela faz, e ela vai embora.

A rede escolheu a segunda sem dizer. Se Entregas tiver uma pessoa só, a primeira ou a segunda protegem melhor. A terceira pede pelo menos duas.

## Quem paga pelo que é de todos
O número comum beneficia oito áreas e dá trabalho a uma equipe. Sem resposta sobre dinheiro, o núcleo vira o lugar em que toda área quer menos gente.

| Arranjo | Efeito bom | Efeito ruim |
|---|---|---|
| Verba central, fora das áreas | Ninguém hesita em usar o que é comum | As áreas pedem sem limite, porque não veem o preço |
| Rateio fixo por área | Previsível | A pequena paga como a grande, ou discute-se o critério todo ano |
| Cobrança por uso | Mostra quanto cada pedido custa | Usar o padrão passa a custar, e a área volta à planilha |

Uma combinação costuma funcionar: verba central para o que é **comum**, com cobrança só do que é **encomenda** de uma área. Cobrar pelo uso do identificador seria cobrar pedágio na rua que você quer que todos usem. O estudo das formas de repartir está em [aula:showback].

## Dar nome às áreas não é dar dono aos dados
Na segunda semana do núcleo, Teresa publica o mapa das áreas de dados da rede. Nove assuntos, cada um com uma cor e uma coluna "dono". Onde não sabia, ela pôs a chefia da área que mais usa o dado. Yara quer levar a folha à diretoria na quinta.

Hugo abre o mapa e descobre que é dono do **endereço do cliente**. Ninguém lhe perguntou. "Eu uso o endereço. Quem escreve é a loja, no balcão. Se vier errado, vão me cobrar por uma coisa que eu não consigo consertar."

Teresa tinha pressa boa: um mapa sem nomes parece inacabado, e ela sabia que Yara seria cobrada. Hugo viu trabalho novo, sem verba, aparecer ao lado do nome dele. Ele também sabia, e disse, que alguém precisava cuidar daquele dado, e que por enquanto ninguém cuidava.

| o que levar na quinta | a favor | contra |
|---|---|---|
| os nove nomes, e acertar depois | uma folha completa | seis pessoas são donas sem saber, e a primeira cobrança acaba com a confiança |
| o mapa sem a coluna de dono | ninguém reclama | a falta some, e com ela o motivo para resolver |
| duas colunas: *área que o mapa indica* e *pessoa que aceitou, com data* | mostra o que existe e o que falta | seis espaços em branco diante da diretoria |

Yara fica com a terceira. O pedaço do mapa que interessa aqui:

| assunto | pessoa que aceitou | área que o mapa indica | ligação |
|---|---|---|---|
| pedido entregue | Hugo, 3 de junho | Entregas | confirmada |
| endereço do cliente | | Vendas, que registra no balcão | suposta |
| preço da prateleira | | Vendas | confirmada |
| estoque da loja | Compras, 5 de junho | Compras | confirmada |

**Três de nove com nome aceito.** O número é feio e verdadeiro. E a linha do endereço mudou de área, porque a pergunta passou a ser *quem consegue corrigir na origem?*, e não *quem mais precisa?*.

### Um sistema serve a várias áreas, e isso não é defeito
O sistema do caixa aparece em três assuntos: pedido, preço e estoque. Na primeira versão, Teresa tentou dar o sistema inteiro a Vendas, para ter "um dono só". Não funcionou, porque quem mantém o programa não decide o que o preço quer dizer.

Martin Fadler e Christine Legner estudaram o assunto em quatro casos de empresas e separaram três responsabilidades: pelo **dado**, pela **plataforma** e pelo **produto de dados** feito com ele [@fadler2021]. Lemos o resumo. Na rede, são três conversas de aceite. A equipe do caixa responde pelo programa. Vendas responde pelo que "preço" significa. E o painel de preços da diretoria tem ainda outra pessoa. O organograma muda, o sistema é trocado, e o assunto fica: por isso o mapa se organiza por assunto. A linha do sistema vai em outra folha.

A mesma cena, no tamanho de quatro times, está em [aula:mapa]. Lá, a correção linha por linha melhora o desenho. Aqui, ela também distribui trabalho, e por isso o "certo" de uma pessoa vale menos do que o "aceito" dela.

### O que se diz a quem está sendo convidada a ser dona
Bode e colegas ouviram que assumir um dado é visto como trabalho a mais, sem compensação [@bode2024, p. 10]. Um convite honesto começa por aí. Teresa refaz a mensagem para a gerente de Vendas:

- "O que muda na sua semana: umas duas horas, para responder o que o campo quer dizer e aprovar mudanças."
- "O que você passa a poder: dizer não a um uso, e exigir que a tela do balcão peça o número da casa."
- "O que não vem junto: consertar o sistema. Isso é da equipe do caixa."
- "O que eu ofereço: uma pessoa do núcleo nos dois primeiros meses."
- "Você pode recusar. Então levo à Yara a pergunta de quem deve ser, com o seu motivo."

A última frase precisa ser verdadeira. A gerente aceitou o preço e recusou o endereço até a tela mudar. O preço da escolha: o endereço ficou mais um mês sem dona, com essa palavra escrita no mapa, e a diretoria viu.

::: exercicio Leia o mapa de outra pessoa
Um mapa de dados de uma rede de escolas traz doze assuntos e doze donos, todos diretores de área. O mapa foi publicado há oito meses, e três desses diretores já mudaram de cargo. Escreva quatro perguntas que você faria antes de confiar na coluna de donos.
:::
::: solucao
Uma versão: "Quem destas doze pessoas aceitou, e quando? O que cada uma já decidiu sobre o dado neste ano? Quem consegue corrigir o erro na origem? Quem assumiu no lugar das três que mudaram?"

**Correção, de 0 a 5.** Pergunta pelo aceite, com data (2). Pede um fato que mostre a responsabilidade em uso, como uma decisão ou um não (1). Separa quem usa de quem corrige (1). Trata a mudança de cargo (1). Perguntas sobre cores, ferramenta ou formato do mapa não contam.
:::

**Um degrau acima.** Quem é principal acompanha uma medida só: quantos assuntos têm um nome aceito **e** uma decisão tomada por ele no trimestre. Uma diretora lê seis espaços em branco como um pedido de verba e de tempo que ainda não lhe tinham feito. Preencher a coluna em uma tarde teria economizado essa conversa, e a rede só a teria no primeiro erro.

## Cinco condições antes de entregar o assunto a uma área
"Maturidade" costuma virar nota em uma escala. Para esta decisão, servem cinco fatos que se conferem em uma tarde. O diagnóstico completo está em [aula:maturdados].

1. **Alguém com nome e tempo.** Quatro horas por semana na agenda, e não "quando der".
2. **Um pedido real resolvido** pela área, do começo ao fim, com o núcleo só olhando.
3. **O identificador comum em uso** no que a área publica.
4. **Um erro já corrigido** por ela, com aviso a quem usou o número.
5. **Saída combinada.** O que acontece se a pessoa for embora.

Faltando uma ou duas, federe com data para completar. Faltando quatro, a autonomia será só no papel, e o núcleo vai trabalhar escondido.

A volta também precisa existir e não pode ser castigo. "Se a cadeira ficar vazia por dois meses, o núcleo assume os pedidos, a área mantém as decisões, e revemos em 90 dias."

## Do centro à federação em cinco movimentos
A ordem importa mais que a velocidade. Cada movimento só começa quando o anterior deixou um fato conferível.

1. **Limpar a fila.** Reler os 96 pedidos com quem pediu. Fechar os que já não importam. O fato: uma fila que alguém defende item por item.
2. **Um identificador.** O número da loja, com a conferência automática ligada em modo de aviso, sem bloquear. O fato: duas semanas sem erro novo.
3. **Uma área voluntária.** De preferência com um problema que ela sente, e não a mais avançada, que ensinaria pouco às outras. O fato: um pedido resolvido do começo ao fim sem o núcleo.
4. **O pacto, escrito depois da primeira área.** Escrever antes produz um texto sobre problemas imaginados. O fato: uma exceção pedida e respondida pelo caminho previsto.
5. **A segunda área, com a primeira ajudando.** Aqui se descobre o que era regra e o que era jeito daquela pessoa. O fato: a segunda leva menos tempo que a primeira.

Se a segunda demorar mais que a primeira, pare. O que funcionou foi uma pessoa, e não um desenho, e a aula [aula:pessoachave] trata disso.

O bloqueio automático do movimento 2 vem só depois do aviso. Ligar a trava no primeiro dia ensina as pessoas a contorná-la.

## Cinco sinais de que a federação está de pé
- **Tempo para cruzar.** Quantos dias leva uma pergunta que precisa de duas áreas? Se cair, as regras comuns funcionam. É a medida mais reveladora, e a menos medida.
- **Regras que morreram.** Se em um ano nenhuma venceu, o item 4 do pacto é enfeite.
- **Exceções por regra.** Muitas em uma regra só apontam a regra, e não as áreas.
- **Diferença entre a melhor e a pior área.** A média esconde as que ficaram para trás.
- **Quem propôs as últimas cinco regras.** Se todas vieram do núcleo, a mesa virou plateia.

Nenhuma delas é "número de áreas federadas". Essa sobe sozinha, com um organograma novo.

## Quem escreve a regra comum também precisa de regra
Falta a pergunta mais política. A mesa que decide pelo conjunto é de quem?

O Supremo Tribunal Federal enfrentou essa pergunta em 2022, ao julgar o decreto federal sobre compartilhamento de dados. Além das condições para compartilhar, estudadas em [aula:papeldado], o tribunal examinou o **Comitê Central de Governança de Dados**. Declarou inconstitucional o artigo que definia a composição dele, com efeito para o futuro, e deu 60 dias para o governo corrigir. O comitê deveria ter perfil *independente e plural*, com participação de outras instituições, e os integrantes deveriam ter garantias mínimas contra influências indevidas [@stf2022, decisão e ementa, item 9].

Tire do caso a pergunta, e não a regra jurídica, que vale para o poder público. Uma mesa formada só por quem quer juntar os dados decidirá juntar. Na rede de lojas, quem fala por quem tem o telefone na tabela de clientes? E quem fala pelas duas áreas sem pessoa de dados?

# quebre
## Inglaterra: um prontuário nacional que voltou a ser local
Em 2002, o governo inglês lançou o Programa Nacional de TI do seu sistema público de saúde, com previsão de 11,4 bilhões de libras. A peça central era um registro detalhado e integrado de cada paciente, em sistemas entregues por poucos fornecedores contratados pelo centro, um por região [@nao2011, p. 4].

O National Audit Office, o tribunal de contas britânico, acompanhou. Em 2011, a contagem: quatro fornecedores tinham virado dois. O número de hospitais de agudos que receberiam o sistema caiu de 171 para 122. Em Londres, a entrega encolheu tanto que os 1.243 consultórios de clínica geral saíram do programa. A economia com essa redução foi de 73 milhões em um contrato de 1.021 milhões, porque a abordagem original **não tinha funcionado**, e foi preciso pagar mais para ajustar os sistemas às necessidades de cada hospital [@nao2011, p. 6 e 9].

Em 2009, o ministério anunciou a mudança: sistemas conduzidos mais localmente, aproveitando o que cada hospital já tinha. A mudança trouxe outra conta. Com mais sistemas diferentes, cresceu o risco de os hospitais não se entenderem. O ministério passou a escrever padrões, e estimou em pelo menos 220 milhões de libras o custo de fazer as partes conversarem [@nao2011, p. 8].

O caso costuma ser contado como prova de que centralizar falha. O mesmo relatório atrapalha a moral. Os sistemas **nacionais** do programa, como a rede de banda larga e a troca de radiografias, estavam quase completos e, na maioria, funcionando [@nao2011, p. 4]. O centro acertou no cano e errou na cor da sala. Fio, rede e troca de imagem são parecidos em todo hospital. O jeito de trabalhar de uma enfermaria não é.

::: limite O que o relatório não examinou
Ele avaliou entrega, contrato e custo. Avisa que não mediu os benefícios dos sistemas nem ouviu a equipe de saúde [@nao2011, p. 7]. Atribuir o fracasso à centralização é uma leitura. Contrato mal feito, ambição técnica e fornecedor em dificuldade também estão no texto.
:::

## Noruega: o centro que funcionava deixou de funcionar sem piorar
A história de Teresa aconteceu em escala nacional. Na NAV, um departamento de conhecimento juntava os dados de todos os serviços em um só armazém. Funcionou enquanto os sistemas eram poucos e mudavam pouco. Quando o desenvolvimento passou a equipes autônomas, as mudanças foram de quatro por ano para cerca de 1.300 por **semana**, nas palavras de uma pessoa entrevistada [@vestues2022, p. 8]. O armazém central quebrava a cada mudança que ninguém avisava.

Ninguém errou no centro. O que mudou foi o entorno. É a linha dos 25 pedidos da primeira passada, com outro número.

A saída federada criou medos legítimos. A equipe do armazém perguntou quem veria o conjunto. O exemplo dela é excelente: a taxa de desemprego não vem de sistema nenhum. Uma pessoa desempregada é quem *não* está estudando, *não* está de licença e *não* está afastada, e isso só se sabe cruzando muitos domínios [@vestues2022, p. 11]. Nenhuma área é dona desse número, porque ele nasce **entre** elas.

```svg alt="Três domínios, educação, saúde e folha, com setas que se encontram em um círculo no meio, o desemprego, que não pertence a nenhum deles" legenda="Leia de fora para dentro. Cada área sabe uma parte. O número do meio só existe quando as três se encontram."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="14" y="22" width="112" height="48" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="70" y="52" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">educação</text><rect x="274" y="22" width="112" height="48" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="330" y="52" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">saúde</text><rect x="144" y="212" width="112" height="48" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="242" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">folha</text><circle cx="200" cy="130" r="50" fill="#2a2140" stroke="#c084fc" stroke-width="3"/><text x="200" y="126" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">desem-</text><text x="200" y="145" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">prego</text><path d="M110 71L158 102" stroke="#94a3b8" stroke-width="2.5"/><path d="M158 102L152.8 92.3L147.0 101.2z" fill="#94a3b8"/><path d="M290 71L242 102" stroke="#94a3b8" stroke-width="2.5"/><path d="M242 102L253.0 101.2L247.2 92.3z" fill="#94a3b8"/><path d="M200 211L200 184" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 184L194.7 193.7L205.3 193.7z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M110 71L158 102"/></circle></svg>
```

Guarde a pergunta: que números da sua empresa nascem entre as áreas? Eles precisam de alguém no núcleo, mesmo na federação mais convicta. O estudo teve 18 entrevistas e pegou a mudança no começo. Não diz como terminou.

## Alemanha: responsabilidade que ninguém quer e que todo mundo disputa
Na Alpha, a indústria estudada por Kernstock e colegas em 25 entrevistas, a equipe central de TI estava sobrecarregada havia anos. A federação veio com um grupo autônomo, um manifesto e uma plataforma [@kernstock2024, p. 6, 8 e 10-11].

Apareceram dois problemas opostos ao mesmo tempo. Alguns dados não tinham ninguém que os assumisse. Outros viraram disputa, com mais de uma área dizendo que eram seus [@kernstock2024, p. 10]. Uma pessoa resumiu: uns precisam assumir responsabilidade, outros precisam entregá-la, e isso é sempre difícil [@kernstock2024, p. 11].

A frase tem duas metades, e os planos costumam cuidar só da primeira. Teresa também perde alguma coisa. Quem passou dez anos sendo a resposta para toda pergunta precisa de um papel novo com o mesmo respeito, ou vai defender o antigo com argumentos técnicos. O caso traz outro detalhe útil: a equipe da Alpha ficou sob a diretoria de pesquisa e desenvolvimento, e não sob a de TI [@kernstock2024, p. 10]. Escolher o endereço foi uma decisão sobre poder.

O texto trata a transformação com simpatia, e a empresa ainda estava no meio dela. Trate as "melhores práticas" do artigo como relato de um caminho em andamento.

## Austrália: autonomia legítima que vira doze meses de espera
A federação também falha quando dá certo para cada parte. Na saúde australiana, a responsabilidade é dividida entre o governo nacional e os estaduais, e cada um tem as suas leis. Os 11 custodiantes ouvidos por Varhol e colegas descrevem regras de consentimento diferentes, processos diferentes e pedidos complexos que chegam a levar 12 meses. As pessoas que participaram apoiaram, sem exceção, processos padronizados [@varhol2025].

Cada estado protege os seus cidadãos com cuidado. Quem precisa de resposta sobre todos eles, como uma pesquisa sobre uma doença rara, espera oito vezes. É o pedágio por par da parte anterior, pago em meses.

## Alemanha outra vez: uma regra central sem ninguém que a faça valer
A DB Netz mostra o defeito mais discreto. As curadoras de dados ficavam na sede. Quem digitava os dados ficava nas regiões. O texto da tese é direto: as curadoras **não tinham autoridade** sobre quem digitava, e por isso as regras centrais eram difíceis de impor [@weber2009tese, p. 191].

Tinha comitê, papéis e uma regra. Faltava a ligação. Um pacto federado precisa de uma de duas coisas: autoridade para cobrar, ou uma conferência que a pessoa não consegue pular, com ajuda para acertar. Sem nenhuma, a regra comum é um conselho.

## Estados Unidos: na General Motors, o bônus fez metade do serviço
A história de empresas tem um caso anterior ao computador. Antes de 1918, os gerentes de divisão da General Motors recebiam uma parte do lucro da **própria** divisão, qualquer que fosse o resultado da companhia. Cada um cuidava do seu, às vezes contra o conjunto. O artigo de Alonso e colegas conta a saída, com base nas memórias de Alfred Sloan, que dirigiu a empresa. Ele não recolheu as decisões para o centro. Criou comitês em que os engenheiros das divisões trocavam informação, sem perder autoridade, e um plano de bônus ligado também ao resultado de **todos**. Sloan atribuiu ao bônus um papel quase tão grande quanto ao da coordenação [@alonso2008, p. 1-2 e 27-28].

O mesmo texto traz a petroleira BP nos anos 1990. A divisão de exploração foi partida em quase cinquenta unidades com autonomia, e os chefes olharam só para as próprias metas. A correção foi parecida: grupos de pares e promoção que dependia de ajudar as outras unidades [@alonso2008, p. 28].

Duas ressalvas. A fonte do primeiro caso é o próprio dirigente, contando décadas depois o que fez bem. E as duas empresas podiam pagar bônus grandes, o que uma prefeitura não pode. O mecanismo viaja melhor que o instrumento: se ajudar o vizinho não aparece em lugar nenhum da avaliação de Hugo, o pacto depende de gentileza.

## Goiás: a centralização que rendeu, e o que ainda não se sabe
Seria injusto contar só fracassos do centro. Gizelle Andrade de Aguiar comparou, na Universidade de Brasília, as compras de tecnologia do Estado de Goiás em dois períodos, antes e depois de centralizá-las, de 2015 a 2018 e de 2019 a 2022. Encontrou economia e processos mais curtos, em um modelo que ela descreve como **parcialmente** centralizado [@aguiar2023, p. 7 e 85].

Faz sentido com a teoria. Computador de mesa é parecido em toda secretaria, e comprar junto dá força. A própria autora avisa dos limites: não havia dado consolidado sobre a qualidade do que foi comprado nem sobre quantas pessoas trabalharam em cada fase [@aguiar2023, p. 88]. E antes e depois não é experimento: entre um período e outro houve uma pandemia, que mexeu com preço e com prazo. Esta última ressalva é da aula.

## Na crise, quem estava descentralizado aguentou melhor
Philippe Aghion e colegas perguntaram o que acontece em tempos ruins. Uma visão diz que crise pede comando central, para tomar decisões duras. Outra diz que, na turbulência, a informação local vale mais. Com dados de empresas de dez países da OCDE e de fábricas americanas, viram que as empresas que davam mais poder aos gerentes locais **antes** da Grande Recessão tiveram desempenho melhor que as centralizadas nos setores mais atingidos [@aghion2021].

Os autores não concluem que descentralizar é sempre bom. Escrevem que será ruim em muitos ambientes. O resultado serve contra um reflexo: cortar a autonomia das áreas no primeiro trimestre difícil, quando ela talvez valha mais.

## Quando "federar" quer dizer "agora o problema é de vocês"
O defeito mais feio não é de desenho. A empresa tem uma fila de 96 pedidos e nenhuma vontade de contratar. Alguém lê sobre federação. As áreas recebem a responsabilidade, um curso de duas horas e nenhuma pessoa. A fila central some do painel e reaparece espalhada em oito listas que ninguém soma.

Bode e colegas registram as duas faces disso. Quem assume o dado o vê como trabalho a mais, sem compensação. E há empresas que adotam a ideia pela moda, para *não perder o barco*, ou que chamam de *mesh* o armazém de sempre [@bode2024, p. 10-11].

Uma pergunta separa a federação do despejo: **quanto da verba do centro foi junto com a responsabilidade?** Se a resposta for zero, a palavra certa é outra.

Repare ainda em quem perde em cada desenho. No centro, perdem as áreas com voz fraca, que ficam no fim da fila. Na federação, perdem as áreas sem gente, que recebem o dever sem os meios. Em um terceiro lugar, nos dois casos, estão os clientes, que não têm cadeira em desenho nenhum e aparecem como linhas na tabela.

::: debate O desenho importa tanto assim?
**Sim.** Os estudos com milhares de empresas encontram relação entre quem decide e as condições da empresa, e, na crise, entre quem decide e o resultado [@mcelheran2010; @bloom2012; @aghion2021].

**Menos do que parece.** Clay Williams e Elena Karahanna acompanharam dois esforços de coordenação **dentro da mesma** estrutura federada. O que ajudou a explicar os resultados foram dois mecanismos do próprio processo: construir consenso e alinhar as unidades [@williams2013]. A mesma caixa no organograma abrigou processos diferentes.

**O que a aula conclui.** O desenho decide que conversas são possíveis. Não garante que aconteçam. Trocar a estrutura sem mudar a conversa produz a mesma briga em outra sala.
:::

## Como ler a próxima história de sucesso
Você vai ouvir uma palestra sobre uma empresa que federou os dados e multiplicou resultados. Seis perguntas ajudam a separar o que ela ensina do que ela vende.

1. **Quem conta?** A pessoa que liderou a mudança raramente é a que perdeu com ela.
2. **Quando?** O primeiro ano mostra entusiasmo. Os estudos lidos aqui, da NAV e da Alpha, pegaram as organizações no meio do caminho.
3. **Quantas áreas entraram, de quantas?** Três de oito, escolhidas entre as mais prontas, não falam pelas outras cinco.
4. **O que o centro continuou fazendo?** Quase sempre a resposta é "bastante". Uma pessoa entrevistada por Bode e colegas conta que a equipe central da sua empresa assumiu os vinte conjuntos de dados mais críticos [@bode2024, p. 12].
5. **Quanto custou, com as horas das áreas?** O orçamento do núcleo cai, e o trabalho aparece em outro lugar.
6. **O que melhorou para quem não é da equipe de dados?** Se a resposta for "a arquitetura", ainda não melhorou nada.

Nenhuma delas acusa quem fala. Uma boa palestrante responde às seis em dois minutos, e as respostas valem mais que os slides.

## O que não encontramos
Procuramos um estudo que comparasse organizações com dados centralizados e federados, com medida de resultado e algum controle. Não encontramos nesta busca. Os trabalhos sobre federação de dados que lemos são estudos de caso e entrevistas, com início recente e gente que apostou na mudança. As evidências com muitas empresas tratam de **outras** decisões, como compra de sistemas, investimento e contratação. Levar a conclusão delas para dados é uma inferência desta aula.

A própria Kristin Weber avisa que os efeitos de uma mudança organizacional podem levar anos para aparecer, e que é difícil provar que vieram dela [@weber2009tese, p. 206].

# agora
## Exercícios, da regra ao desenho
::: exercicio 1. Em que degrau?
Ponha cada regra em um degrau, comum, combinada, faixa ou livre: (a) a lista de feriados de cada cidade; (b) o que é "cliente novo", usado por Vendas e Marketing; (c) a senha do banco de dados; (d) a cor dos gráficos; (e) quantos meses o relatório de vendas compara.
:::
::: solucao
(a) **Comum** no lugar em que mora, **local** no conteúdo: uma tabela só, preenchida por quem está na cidade. Regra e dado podem ter donos diferentes.

(b) **Combinada** entre as duas. As outras seis não precisam opinar.

(c) **Comum**, por segurança: alguém de fora se machuca.

(d) **Livre**, com uma exceção: a escolha precisa funcionar para quem não distingue cores, e isso é comum.

(e) **Livre**, até a diretoria comparar áreas. Nesse dia vira faixa ou comum.
:::

::: exercicio 2. O ponto de virada
Em uma regra, cruzar dados divergentes custa 1 ponto por par, e adaptar-se custa 6 pontos por unidade de distância. (a) A partir de quantas áreas a regra única vence cada uma por si? (b) Com 8 áreas e $S = 10$, calcule as três perdas.
:::
::: solucao
(a) A regra única vence quando $c\,n > a$, ou $n > 6$. Com 6 há empate. Com 7, vence a regra única.

(b) Regra única: $6 \times 10 = 60$. Cada uma por si: $1 \times 8 \times 10 = 80$. Faixa combinada: $\frac{6 \times 8}{6+8} \times 10 \approx 34{,}3$. Perto do empate, a faixa economiza muito: 43% sobre o melhor extremo. Vale a reunião.
:::

::: exercicio 3. Refaça a conta de Hugo
Entregas pede 5 dos 40 pedidos por mês. Hugo quer uma pessoa só dele, que atende 8. (a) Qual a ocupação dessa pessoa? (b) A espera média de uma fila com uma pessoa é $\frac{\rho}{1-\rho}$ vezes o tempo de um pedido, em que $\rho$ é a ocupação. Quantos dias? (c) O que acontece com as outras sete áreas se a pessoa sair das cinco do centro?
:::
::: solucao
(a) $5/8 = 62{,}5\%$.

(b) O tempo de um pedido é $30/8 = 3{,}75$ dias. A espera é $\frac{0{,}625}{0{,}375} \times 3{,}75 = 6{,}25$ dias. Para Hugo, que esperava dois meses, é ótimo.

(c) Ficam 35 pedidos para quatro pessoas, que atendem 32. A fila do centro volta a crescer 3 por mês. Hugo melhora porque a pessoa dele tem folga de 37,5%, e essa folga saiu das outras. Se a pessoa de Entregas ajudar o centro quando estiver livre, o conjunto ganha de novo. Isso precisa estar no pacto.
:::

::: exercicio 4. Traduções
Uma empresa com 6 áreas compra outra com 5. Cada uma tinha o seu código comum. (a) Quantas traduções por par existiriam entre 11 áreas sem código nenhum? (b) Qual o menor número de tabelas novas para as duas empresas conversarem? (c) Qual o risco dessa solução barata?
:::
::: solucao
(a) $11 \times 10/2 = 55$.

(b) Uma: do código comum da primeira para o da segunda.

(c) Ela vira permanente sem que ninguém decida. Todo número da nova empresa passa a depender de uma tabela, que precisa de dona, teste e data de revisão. É uma boa ponte e uma má fundação. A escolha entre manter e unificar está em [aula:dualrun].
:::

::: exercicio 5. Demonstre
Mostre que, no modelo da aula, a economia da faixa combinada sobre o melhor extremo é máxima, em proporção, quando $a = c\,n$.
:::
::: solucao
Escreva $p = a$, $q = c\,n$ e $r = q/p$, com $r \ge 1$ sem perder generalidade. O melhor extremo custa $pS$. A faixa custa $\frac{pq}{p+q}S = p\,\frac{r}{1+r}S$. A economia proporcional é $1-\frac{r}{1+r} = \frac{1}{1+r}$, que decresce com $r$. O maior valor, em $r \ge 1$, é $\frac12$, em $r = 1$, isto é, $p = q$. Trocar os papéis de $p$ e $q$ cobre o outro caso.
:::

::: exercicio 6. Oito jeitos ou um
Oito áreas calculam de modos diferentes o prazo prometido ao cliente. Manter a diferença custa 60 horas por mês em conferência. Unificar custa 200 horas, uma vez. O núcleo propõe três meses de comparação antes de escolher o melhor modo. (a) Quanto custa a comparação? (b) O que precisa acontecer nesses três meses para o gasto valer? (c) Que sinal mandaria unificar já?
:::
::: solucao
(a) A diferença custa $3 \times 60 = 180$ horas a mais do que unificar no primeiro dia. As 200 da unificação são pagas nos dois casos.

(b) Alguém precisa **medir os oito modos com a mesma régua**, por exemplo a fração de prazos cumpridos, com pedidos comparáveis. Sem isso, são 180 horas de divergência sem aprendizado. E é preciso combinar antes que a escolha será pelo número, ou a área mais forte vencerá com qualquer resultado.

(c) Se os clientes já são prejudicados por promessas contraditórias, a pergunta 1 da aula decide: há alguém de fora se machucando. Unifique em um modo aceitável e melhore depois. Outro sinal: se dois modos respondem por quase todos os pedidos, compare só os dois, em um mês.
:::

## Um caso de qualificação: a cooperativa de saúde e as nove unidades
Uma cooperativa fictícia de saúde tem nove unidades em três estados. A presidente pergunta: "centralizamos os dados ou deixamos com as unidades?". Os fatos não combinam entre si.

1. O centro tem quatro pessoas de dados. Três unidades grandes têm duas cada. Seis unidades não têm nenhuma.
2. A fila do centro é de 70 pedidos. Metade veio das três unidades que já têm gente.
3. Cada unidade tem o seu número de paciente. Uma pessoa atendida em duas unidades aparece como duas.
4. A unidade maior tem o melhor painel da cooperativa e se recusa a mudar o número.
5. O regulador pediu um relatório único por paciente em nove meses.
6. No ano passado, uma tentativa de "padrão central" foi abandonada. As unidades dizem que ninguém as ouviu. O centro diz que ninguém respondeu.
7. Os bônus dos diretores dependem só do resultado da própria unidade.
8. Há verba para três contratações, e não para mais.

**Pergunta.** Recomende um desenho, com o que é comum, o que é local, onde vão as três pessoas e o que acontece nos primeiros 90 dias. Defenda diante da diretora da unidade maior.

::: solucao Uma resposta defensável, e onde a banca aperta
**O que os fatos dizem.** O 5 decide o identificador: comum, sem exceção, com data. O 7 é o mais perigoso. Pelo modelo de Alonso e colegas, com diretores que só pensam na própria unidade e muita necessidade de combinar, o centro tende a ganhar [@alonso2008]. Federar tudo sem tocar no bônus seria repetir o fato 6. O 2 surpreende: quem já tem gente é quem mais pede. Talvez falte padrão, e não mãos. Antes de contratar, leia os 35 pedidos.

**Desenho.** Núcleo forte em pouco: número do paciente, acesso a dado de saúde, prazo de guarda e o relatório do regulador. As três unidades grandes ganham autonomia por escrito no resto. As seis pequenas ficam com o núcleo, com voto na mesa. Federação **desigual de propósito**, com data para rever.

**As três pessoas.** Uma no núcleo, para o identificador. Duas dedicadas às seis pequenas, em rodízio, sentadas no centro. Dar uma a cada unidade grande premiaria quem já tem. Outra resposta defensável põe uma na unidade maior, para ganhar aliada. O custo é político com as seis.

**A diretora da unidade maior.** Ela não precisa trocar o número por dentro. Precisa publicar com o número comum, com uma tabela de equivalência mantida pelo núcleo. Ofereça que o painel dela vire o modelo das outras. Peça em troca a presença dela na mesa.

**Os 90 dias.** Mês 1: ler os pedidos, ouvir as nove unidades sobre a tentativa anterior e publicar o que se ouviu. Mês 2: número comum em uma unidade grande e uma pequena. Mês 3: conferência automática e a primeira reunião da mesa, com uma regra a decidir. Em paralelo, a presidente propõe que 20% do bônus dependa do relatório único.

**O que derruba uma resposta.** Dizer "modelo híbrido" sem dizer o que fica onde. Ignorar o bônus. Prometer o relatório sem o identificador. Culpar um dos lados pelo fato 6. Esquecer que juntar cadastros de saúde pode juntar **pessoas erradas**: dois pacientes fundidos em um é pior que um dividido em dois, e alguém precisa conferir os casos duvidosos.

**Outra posição defensável.** Centralizar por nove meses, por causa do prazo, com uma cláusula de devolução. É honesta se a data de devolução tiver consequência. A banca perguntará o que impede a prorrogação.

**Critérios de correção.** Usou o prazo para decidir o identificador (2 pontos). Viu o efeito do bônus (2). Tratou as unidades desiguais de modo desigual, com razão (2). Leu a fila antes de alocar gente (1). Respondeu à diretora com uma troca, e não com uma ordem (2). Falou do risco de juntar pessoas erradas (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** As regras de dados que uma organização centralizou são as que mais áreas cruzam?

**Método.** Liste 40 regras em vigor. Para cada uma, conte quantas áreas usam dados que dependem dela, com o registro de consultas, e anote quem a decide. Duas pessoas classificam em separado se a regra se traduz ou não. Compare a proporção de regras centrais entre as muito cruzadas e as pouco cruzadas, com intervalo de confiança.

**Previsão.** O modelo desta aula diz que as muito cruzadas deveriam ser comuns. Uma teoria rival diz que o centro fica com o que sempre foi dele.

**Ameaças.** O número de áreas que cruzam pode ser **efeito** da centralização: um dado comum passa a ser usado por mais gente. Use o registro de antes da regra, quando existir. Quarenta regras de uma empresa não falam por outras.

**O que mudaria a aula.** Se o cruzamento não separar as regras, a história da organização pesa mais que a economia do modelo.

# lembrar
## O que está firme e o que é escolha
**Firme dentro das hipóteses.** A regra única vence quando o custo de divergir, multiplicado pelo número de áreas que cruzam, passa o custo de se adaptar. A faixa combinada nunca perde para os extremos e economiza no máximo metade. Filas separadas esperam mais, se as pessoas trabalharem do mesmo jeito.

**Medido, em outros assuntos.** Confiança e diversidade das operações andam com autonomia local, e interdependência anda com centralização [@bloom2012; @mcelheran2010]. São estudos sobre investimento, contratação e compra de sistemas.

**Relatado em casos de dados.** Centros que viram gargalo quando o entorno acelera, áreas que não querem o trabalho novo e números que nascem entre as áreas [@vestues2022; @kernstock2024; @bode2024].

**Escolha da aula.** Os quatro degraus e o pacto de uma página.

## Três debates que continuam
**O núcleo some com o tempo?** Bode e colegas sugerem criar uma unidade que cruza os domínios e imaginam que ela possa ficar obsoleta quando a plataforma aplicar as regras sozinha [@bode2024, p. 12]. Há razão para duvidar. A cada ano aparece uma regra nova que ninguém automatizou, e números como a taxa de desemprego continuam nascendo entre áreas. A discussão honesta é sobre o **tamanho** do núcleo, e não sobre o fim dele.

**Desigualdade entre áreas é defeito ou desenho?** Dar autonomia a três áreas e não a seis parece injusto. Dar a todas o mesmo dever, com meios diferentes, também é. A política brasileira conhece bem o problema: Abrucio propõe olhar para a **coordenação** entre governos, em vez de contar pontos para o centro ou para as partes [@abrucio2005, p. 41-42].

**Um centro só ou muitos?** Elinor Ostrom dedicou a conferência do seu Nobel de economia às formas de governo com **muitos** centros de decisão. No trabalho dela com polícias metropolitanas dos Estados Unidos, a mistura de unidades grandes e pequenas aproveitava o ganho de escala em alguns serviços e evitava a perda em outros [@ostrom2009, p. 408-411]. A sugestão para dados é decidir por **serviço**, e não por empresa: guardar em escala, interpretar perto.

## Perguntas em aberto
::: aberto Federar melhora o dado?
**Pergunta.** A qualidade e o tempo de resposta mudam depois que uma área assume os seus dados? **Método.** Entrada das áreas em datas diferentes, de preferência sorteadas, com medida antes e depois em todas. **Dado.** Erros achados pela conferência automática, tempo do pedido à resposta, uso fora da área. **Ameaça.** As áreas prontas entram primeiro, e a diferença vem delas.
:::
::: aberto Quanto vale a proximidade?
**Pergunta.** A pessoa ao lado atende os 44% mais rápido que a fila exige? **Método.** Rodízio: a mesma pessoa, um trimestre no núcleo e outro na área. **Dado.** Tempo de entender o assunto por pedido. **Ameaça.** Ela aprende no primeiro período e leva o ganho para o segundo. Alterne a ordem.
:::
::: aberto Quem fala nas mesas
**Pergunta.** Em uma mesa com um voto por área, as pequenas mudam alguma decisão? **Método.** Ler atas de um ano e comparar a proposta inicial, as objeções e o texto final. **Dado.** Objeções por tamanho da área e destino de cada uma. **Ameaça.** Ata registra o que alguém achou importante registrar.
:::

## Para a segunda-feira
1. Liste os números que a diretoria olhou no último mês. Marque os que nascem **entre** áreas. Eles precisam de dona no núcleo.
2. Escolha uma regra que irrita. Faça as quatro perguntas. Ponha no degrau mais baixo que as respostas permitirem.
3. Conte quantas áreas cruzam o identificador mais importante. Procure alguém guardando-o como número.
4. Pegue 20 pedidos e separe espera, entendimento e trabalho, antes de mover qualquer pessoa.
5. Pergunte a cada chefe o que ele ganha se o vizinho acertar. Se a resposta for "nada", comece por aí.
6. Escreva o pacto em uma página. Se ele só tiver deveres das áreas, é um regulamento: acrescente o que o núcleo deve.
7. Marque a data em que cada regra comum vence.

**Quando não usar.** Com duas ou três áreas e fila zero, fique no centro e gaste a energia no identificador. Com uma pessoa de dados na empresa inteira, a discussão é sobre contratar.

**O que faria esta aula mudar de ideia.** Um estudo que comparasse entradas sorteadas de áreas e mostrasse que o identificador comum não faz diferença, ou que a confiança entre as chefias não importa. O primeiro derrubaria o modelo. O segundo derrubaria o conselho de olhar o bônus antes do organograma.
