# ideia
## Um artigo técnico prova que foi possível, uma vez, ali
Rosana já tem cinco perguntas na parede. Antes de aplicá-las, vale decidir que tipo de coisa ela está lendo, porque o texto da Andorinha faz quatro trabalhos ao mesmo tempo:

- **Prova de possibilidade.** "Alguém fez, e funcionou." Uma ocorrência é suficiente para isso.
- **Relato de caso.** "Nestas condições, com este preço, deu isto." Aqui já é preciso contexto.
- **Recomendação.** "Faça também." Agora falta um argumento de que o caso se parece com o seu.
- **Vitrine.** "Olhe como trabalhamos bem." O público é quem pode vir trabalhar, comprar ou investir.

O artigo costuma ser ótimo no primeiro trabalho, razoável no segundo e silencioso no terceiro. O erro de Bento foi ler uma prova de possibilidade como recomendação. O texto não recomendou nada. Ele completou a frase sozinho.

::: definicao Relato transferível, nesta aula
Um relato técnico ajuda outra equipe a decidir quando permite reconstruir cinco coisas: o **contexto** (tamanho, equipe, restrição), o **mecanismo** (por que funcionou), a **medida** (o que foi medido, e contra o quê), a **conta** (o que custou montar e manter) e o **limite** (onde deixou de servir).

Falta de contexto impede comparar. Falta de mecanismo impede adaptar. As outras três impedem decidir.
:::

As cinco perguntas da parede cobrem quase tudo isso. O que a definição acrescenta é o **mecanismo**. A Andorinha ganhou porque muitos pedidos liam a mesma resposta. Se cada escola da Rio Fundo vê um cardápio diferente, a cópia pronta é usada poucas vezes, e o ganho some mesmo com o mesmo número de pedidos. Quem entende o porquê sabe o que perguntar sobre a própria casa.

## Quem escreve os textos que você lê
Quem procura "cache" ou "microsserviços" em um buscador recebe uma mistura. Mohamed Soliman, Kirsten Gericke e Paris Avgeriou classificaram 718 textos de blog sobre arquitetura que o Google devolvia. Plataformas abertas respondiam por 43%. Blogs de **fornecedores de tecnologia**, por 25%. Blogs pessoais, por 15%, e os de empresas de serviços, por 11% [@soliman2023, p. 5].

Uma equipe brasileira olhou para o que a pesquisa acadêmica aproveita desse tipo de material, chamado de literatura cinza. Fernando Kamei e colegas, de instituições públicas do país, examinaram nove revisões e as 384 fontes desse tipo que elas usaram. Profissionais assinavam 32%. Consultorias e empresas, 21%. Fornecedores de ferramentas, outros 21% [@kamei2021b, p. 7]. Sem essas fontes, vários achados das revisões teriam sumido ou enfraquecido [@kamei2021b, p. 1].

Os dois resultados cabem juntos, e é bom segurar os dois. Uma fatia grande do que você lê foi escrita por quem vende algo. E esse material traz conhecimento que não existe em outro lugar.

## Por que uma empresa conta o que aprendeu
Parece estranho dar de graça a solução que custou meses. Oliver Alexy, Gerard George e Ammon Salter trataram disso como uma escolha: a empresa **revela uma parte** do que sabe, de propósito, para mudar o comportamento de quem está em volta, em parceiros, fornecedores e concorrentes [@alexy2013]. Se outros adotam a sua ferramenta, você ganha gente que já sabe usá-la e correções que não pagou.

O verbo que importa é revelar **uma parte**. Quem escolhe o que mostrar escolhe o que calar, e isso não exige má-fé. Paula, a autora do artigo da Andorinha, tinha 1.500 palavras, um chefe que revisava e uma semana de preço velho na tela que ninguém pediu para contar. Tratar cada lacuna como mentira é tão errado quanto não vê-la.

## O que fica com as aulas vizinhas
Levar uma solução de um tamanho para outro, com ficha de transferência, é de [aula:transferir]. Decidir se vale separar ou juntar serviços é de [aula:micro] e [aula:monolito]. Avaliar uma fonte qualquer, com a pergunta de quem e quando, é de [aula:avaliarfonte]. O funcionamento do cache está em [aula:cache]. O anúncio de produto, escrito para vender, é de [aula:anuncioia]. Aqui, o texto foi escrito por gente da área, para gente da área, e quase sempre com vontade de ajudar.

# imagine
## O guia da cidade acerta nas condições e esconde os outros viajantes
**Onde acerta.** Nada no guia é mentira, e mesmo assim ele não serve para quem leva um carrinho de bebê. As condições que faltam são as que a autora nem notou: ela tinha carro, e quem tem carro não escreve "é preciso ter carro".

**Onde engana.** No passeio, dá para corrigir no meio do dia. Um cache em produção, um banco novo ou doze serviços separados não se desfazem na hora do almoço. O preço de copiar errado é maior, e chega mais tarde.

**O que esconde.** O guia existe porque o dia deu certo. Quem tentou a cidade em um dia e terminou às três da tarde, com bolha no pé, não escreveu nada. A história do guia faz pensar em uma viajante só. Faltam na estante os outros vinte.

# preveja
## Prevemos que os artigos mostram o que costuma acontecer
Na estante de Rosana há onze textos sobre cache. Os onze terminam bem. A conclusão natural é que cache costuma dar certo.

Jerker Denrell estudou essa conclusão em administração. Quem aprende olhando os outros vê uma amostra torta: as organizações que sobraram, e os casos de sucesso de que livros e revistas gostam. As que falharam sumiram ou mudaram de caminho [@denrell2003]. Em conversa com alunos, ele usa um exemplo de propósito absurdo: toda pessoa bem-sucedida escova os dentes, e ninguém acha que foi a escova [@krakovsky2004].

O artigo dele vai mais longe do que "falta ver os fracassos". Uma prática **arriscada**, que não melhora o resultado médio, pode parecer melhor do que uma prática estável quando só os sobreviventes são vistos [@denrell2003]. A próxima parte faz essa conta com números. O efeito tem uma consequência incômoda para a nossa área: aquilo que mais rende artigos pode ser aquilo que mais varia, e não aquilo que mais ajuda.

David Strang e Michael Macy mostraram o passo seguinte com simulações. Quando empresas que se sentem mal imitam as de maior sucesso, surgem ondas de adoção parecidas com as modas reais, **mesmo que a prática não valha nada** [@strang2001].

::: limite O que esses dois trabalhos são
Lemos os resumos, e uma entrevista com Denrell na página da universidade em que ele trabalhava. São modelos e simulações sobre empresas, e não medições de blogs de engenharia. A passagem para artigos técnicos é inferência da aula.
:::

## Prevemos que a nossa experiência corrige o que lemos
Bento diria: "eu conheço o nosso sistema". Premkumar Devanbu, Thomas Zimmermann e Christian Bird perguntaram a pessoas da Microsoft no que elas acreditavam sobre programação e compararam com os dados dos projetos em que trabalhavam. As crenças eram fortes, vinham sobretudo da experiência pessoal e **não coincidiam necessariamente** com o que os dados do próprio projeto mostravam [@devanbu2016].

Na Rio Fundo, a crença era "a consulta é o problema". Ninguém tinha medido. O artigo não criou essa crença: ele a confirmou, e por isso pareceu tão bom.

## Prevemos que especialistas concordam sobre o que é um bom texto
Seria cômodo ter uma régua pronta. Austen Rainer e Ashley Williams analisaram as respostas de 44 pesquisadoras e pesquisadores sobre a credibilidade de blogs técnicos. Não encontraram consenso, nem sobre o valor dos textos, nem sobre os critérios. E notaram algo com graça: parte das respostas fazia o que se critica nos blogs, com afirmação forte, pouca justificativa e nenhuma fonte [@rainer2021, p. 1].

Se quem estuda o assunto discorda, desconfie de listas que prometem nota final. A sua régua precisa sair da **decisão** que você tem na mão.

## Prevemos que o texto estará lá amanhã
Outro trabalho de Kamei e colegas mediu algo que ninguém costuma medir. Em 126 revisões, havia 1.246 fontes de literatura cinza. O resumo do artigo diz que 49% dos endereços já não funcionavam [@kamei2021a, p. 1]. O corpo traz a conta aberta: 24,8% das fontes **não tinham endereço nenhum**, 23,7% tinham endereço com problema, e 51,5% continuavam disponíveis [@kamei2021a, p. 12].

São duas perdas diferentes, somadas em uma frase. Entre as fontes que tinham endereço, as que falharam foram 31%, na conta desta aula. Ainda é muito. E o exemplo ensina duas coisas de uma vez: guarde cópia do que sustentar uma decisão, e leia o corpo mesmo quando o resumo é bom e de gente séria.

# rodar
## Um relato feliz diz pouco quando muita gente tentou
Quanto o artigo da Andorinha deveria mudar a opinião de Rosana? Depende de algo que o artigo não pode contar: **quantas equipes tentaram a mesma coisa e não escreveram**.

Suponha duas possibilidades com a mesma chance de saída. Na primeira, a prática é boa, e cada equipe que tenta tem 60% de chance de sair contente. Na segunda, é ruim, e só 10% saem contentes, por sorte. Você encontra **um** artigo contente. O programa calcula quanto isso informa, conforme o número de equipes que tentaram.

```python rodar
from statistics import NormalDist


def alguem_acerta(chance, tentaram):
    return 1 - (1 - chance) ** tentaram


print("chance de a prática ser boa, dado um relato feliz")
for tentaram in (1, 5, 10, 50):
    boa = alguem_acerta(0.60, tentaram)
    ruim = alguem_acerta(0.10, tentaram)
    print(f"{tentaram:3} tentaram: {boa / (boa + ruim):.0%}")

print("ganho acima de 20%, que vira artigo")
for nome, desvio in (("morna", 10), ("arriscada", 30)):
    ganho = NormalDist(0, desvio)
    acima = 1 - ganho.cdf(20)
    abaixo = ganho.cdf(-20)
    print(f"{nome}: {acima:.1%} | perda grande {abaixo:.1%}")
```

Se uma equipe tentou e escreveu, o relato vale muito: 86%. Se dez tentaram, 61%. Se cinquenta tentaram, você continua em 50%, como se não tivesse lido nada. Com tanta gente tentando, algum artigo contente apareceria de qualquer jeito.

::: teorema Por que a existência de um sucesso informa cada vez menos
Se cada uma de $n$ equipes tem sucesso com chance $q > 0$, independente das outras, a chance de existir ao menos um sucesso é $1-(1-q)^n$, que tende a 1 quando $n$ cresce, qualquer que seja $q$.
:::

::: demonstracao
A chance de uma equipe falhar é $1-q$, menor que 1. Como são independentes, a chance de **todas** falharem é $(1-q)^n$. Um número entre 0 e 1 multiplicado por ele mesmo muitas vezes tende a zero. Logo $1-(1-q)^n$ tende a 1. Isso vale para $q = 60\%$ e para $q = 10\%$: os dois mundos passam a produzir o artigo com quase a mesma certeza, e vê-lo não ajuda a saber em qual você está.
:::

```svg alt="Linha que desce: um relato feliz vale 86% se uma equipe tentou, 71% com cinco, 61% com dez e 50% com cinquenta" legenda="A linha tracejada é a opinião de antes de ler. Com cinquenta equipes tentando, um relato feliz não move nada. Números inventados."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">chance de a prática ser boa</text><path d="M30 174H376" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 5"/><path d="M60 80L150 119L240 145L330 174" fill="none" stroke="#34d399" stroke-width="4"/><circle cx="60" cy="80" r="7" fill="#34d399"/><text x="74" y="66.39999999999999" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">86%</text><text x="60" y="222" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">1</text><circle cx="150" cy="119" r="7" fill="#34d399"/><text x="150" y="105.39999999999999" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">71%</text><text x="150" y="222" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">5</text><circle cx="240" cy="145" r="7" fill="#34d399"/><text x="240" y="131.4" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">61%</text><text x="240" y="222" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">10</text><circle cx="330" cy="174" r="7" fill="#34d399"/><text x="330" y="160.0" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">50%</text><text x="330" y="222" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">50</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M60 80L150 119L240 145L330 174"/></circle><text x="376" y="194.0" font-size="15" fill="#a9b7c6" text-anchor="end">sem ler nada: 50%</text><text x="200" y="246" font-size="15" fill="#facc15" text-anchor="middle">equipes que tentaram</text></svg>
```

A segunda parte da saída refaz o argumento de Denrell. Duas práticas têm ganho médio **zero**. Uma varia pouco; a outra varia muito. Só ganhos acima de 20% viram artigo. A arriscada produz onze vezes mais artigos. Produz também onze vezes mais desastres, e desses ninguém fica sabendo.

::: limite O que o modelo simplifica
Equipes não são independentes: leem os mesmos textos e contratam as mesmas consultorias. Há quem publique fracasso, e são os textos mais úteis. As porcentagens são inventadas. O que fica é a forma: procure o **denominador** antes de se animar com o numerador.
:::

Dá para agir sobre isso. Pergunte à autora quem mais tentou e parou. Procure a mesma técnica com as palavras "removemos", "voltamos atrás", "deixamos de usar". E dê peso maior ao relato que descreve o mecanismo, porque um mecanismo você confere na sua casa sem depender de quantas pessoas tiveram sorte.

## Um relato de desistência pesa mais do que parece
Rosana acha um segundo texto, de uma loja de ferragens: "tiramos o cache depois de três meses". Quanto isso deveria mexer com ela?

Use os mesmos dois mundos. Se a prática é boa, 40% das equipes terminam mal. Se é ruim, 90%. Uma desistência é 2,25 vezes mais provável no segundo mundo. Partindo de 50%, a chance de a prática ser boa cai para **31%**.

Agora junte o que se sabe sobre publicar. Pouca gente escreve sobre o que abandonou. Suponha que só 1 em cada 20 desistências vire texto, contra metade dos sucessos. Isso muda a conta? Para **um** relato, não: a raridade vale igual nos dois mundos e se cancela na divisão. Muda outra coisa. Como desistências quase não são escritas, cada uma que você encontra representa muitas que não encontrou.

Por isso a proporção na estante engana. Onze textos felizes e um triste não querem dizer onze a um. Se os felizes são escritos dez vezes mais, a relação por trás pode ser de onze para dez. Os números são inventados, e a direção não: **corrija a contagem pela vontade de contar**.

## Que peso a consulta precisaria ter para a promessa valer?
A parte curta mostrou que dividir 2.000 por dez estava errado. Vire a conta do avesso, e ela vira ferramenta de conversa. O artigo informa quanto a **parte** acelerou. A promessa fala do **todo**. Que peso a parte precisa ter?

::: teorema O peso que a promessa exige
Uma etapa ocupa a fração $w$ do tempo total e fica $s$ vezes mais rápida, com $s>1$. O todo fica $S$ vezes mais rápido, com $S = \dfrac{1}{1-w+w/s}$. Para alcançar um $S$ prometido, é preciso

$$ w = \frac{1 - 1/S}{1 - 1/s} $$
:::

::: demonstracao
Comece com o tempo total igual a 1. O que não muda continua em $1-w$; a etapa passa de $w$ para $w/s$. O novo total é $1 - w + w/s = 1 - w(1-1/s)$, e $S$ é o inverso dele. Então $1/S = 1 - w(1-1/s)$. Isolando $w$, sai a fórmula. Como $w$ não passa de 1, o maior $S$ possível é $s$: o todo nunca ganha mais que a parte.
:::

Com $s=10$, como no artigo:

| Promessa para a página | A consulta precisa ocupar |
|---|---|
| 1,2 vez mais rápida | 19% do tempo |
| 1,5 vez | 37% |
| 2 vezes | 56% |
| 4 vezes | 83% |
| 10 vezes | 100% |

Na Rio Fundo, o palpite é 15%. A promessa de Bento, "dez vezes", exigia que a página fosse **só** a consulta. A tabela permite uma pergunta sem acusação: "para dar duas vezes, a consulta teria de ser mais da metade da página. A gente sabe quanto ela é?".

O raciocínio é o que Gene Amdahl usou em 1967 para dizer que a parte que não se paraleliza limita o conjunto [@amdahl1967]. O texto dele tem poucas páginas, discute em palavras e não traz a fórmula que leva o seu nome. A versão completa, para máquinas em paralelo, está em [aula:escalar].

## O que a medição de dois dias mostrou
A equipe mediu. O resultado é da nossa história, inventado, e o tipo de surpresa é comum.

| Parte da página | Tempo |
|---|---|
| Fotos do cardápio | 1.100 ms |
| Desenho da tela | 400 ms |
| Consulta ao banco | 300 ms |
| Rede | 200 ms |

```svg alt="Três barras do tempo da página. Hoje, 2.000 ms, com 1.100 em fotos. Cache na consulta: 1.730. Cache nas fotos: 1.000" legenda="Compare o comprimento total. A mesma ideia, aplicada na etapa azul, quase não muda a barra; na rosa, corta pela metade."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="20" y="28" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">hoje: 2.000 ms</text><rect x="20" y="38" width="196" height="34" rx="4" fill="#f472b6"/><text x="119" y="61" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1.100</text><rect x="218" y="38" width="70" height="34" rx="4" fill="#c084fc"/><text x="254" y="61" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">400</text><rect x="290" y="38" width="52" height="34" rx="4" fill="#6aaeff"/><text x="317" y="61" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">300</text><rect x="344" y="38" width="34" height="34" rx="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 80H380"/></circle><text x="20" y="108" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">cache na consulta: 1.730 ms</text><rect x="20" y="118" width="196" height="34" rx="4" fill="#f472b6"/><text x="119" y="141" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1.100</text><rect x="218" y="118" width="70" height="34" rx="4" fill="#c084fc"/><text x="254" y="141" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">400</text><rect x="290" y="118" width="3" height="34" rx="4" fill="#6aaeff"/><rect x="295" y="118" width="34" height="34" rx="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 160H331"/></circle><text x="20" y="188" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">cache nas fotos: 1.000 ms</text><rect x="20" y="198" width="16" height="34" rx="4" fill="#f472b6"/><rect x="38" y="198" width="70" height="34" rx="4" fill="#c084fc"/><text x="74" y="221" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">400</text><rect x="110" y="198" width="52" height="34" rx="4" fill="#6aaeff"/><text x="137" y="221" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">300</text><rect x="164" y="198" width="34" height="34" rx="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 240H200"/></circle><rect x="20" y="258" width="14" height="14" rx="3" fill="#f472b6"/><text x="40" y="271" font-size="15" fill="#f472b6" text-anchor="start">fotos</text><rect x="106" y="258" width="14" height="14" rx="3" fill="#c084fc"/><text x="126" y="271" font-size="15" fill="#c084fc" text-anchor="start">tela</text><rect x="192" y="258" width="14" height="14" rx="3" fill="#6aaeff"/><text x="212" y="271" font-size="15" fill="#6aaeff" text-anchor="start">consulta</text><rect x="308" y="258" width="14" height="14" rx="3" fill="#a9b7c6"/><text x="328" y="271" font-size="15" fill="#a9b7c6" text-anchor="start">rede</text></svg>
```

O palpite de Bento sobre a consulta estava certo: 300 ms. O erro era achar que ela era **o problema**. Mais da metade do tempo ia em fotos, baixadas de novo a cada visita. E foto de cardápio muda uma vez por semana, é igual para todo mundo e pode ficar guardada no próprio aparelho de quem abre a página.

Ou seja: a Rio Fundo precisava de um cache. Em outro lugar, de outro tipo, sem peça nova para manter. As fotos caíram para 100 ms, e a página, para 1.000. O artigo da Andorinha acertou o mecanismo, que é não refazer o que não mudou. Errou o endereço, que ele nem tinha como saber. O índice, que a equipe escolheria sem medir, continua barato e com volta. Só passou para o segundo lugar da fila.

É o melhor argumento a favor de ler esses textos. A equipe que não tivesse lido talvez não procurasse por cópia guardada. A que tivesse copiado teria gasto dez dias nos 300 ms errados.

## O mecanismo vira uma previsão que dá para conferir em casa
"Funcionou porque muitos pedidos liam a mesma resposta." Uma frase dessas parece vaga e pode virar número antes de qualquer programação.

::: teorema Quanto um cache pode acertar
Em um período de validade chegam $N$ pedidos, com $d$ respostas diferentes. A cópia pronta atende no máximo a fração $1 - d/N$ deles.
:::

::: demonstracao
A primeira vez que cada resposta diferente aparece, não há cópia, e o pedido vai ao banco. São ao menos $d$ idas. Sobram, no máximo, $N-d$ pedidos atendidos pela cópia, que é a fração $(N-d)/N = 1-d/N$.
:::

Na Andorinha, com validade de 1 minuto, chegam 300 mil pedidos no pico, para uns 2 mil preços. A cópia atende 99%. O tempo médio cai para perto de 30 ms, como diz o artigo.

Na Rio Fundo, 90 mil pedidos por mês dão uns 4.090 por dia de aula, quase todos em duas horas. São 34 por minuto, espalhados por 120 escolas, cada uma com o seu cardápio. Em um minuto, aparecem perto de 30 cardápios diferentes. A cópia atende uns **12%**, e o tempo médio vai de 300 para 268 ms.

Bento propõe aumentar a validade para um dia. A cópia passa a atender 97%. E um cardápio trocado às oito da manhã continua errado até amanhã.

| Casa | Validade | Pedidos no período | Respostas diferentes | Atendidos pela cópia |
|---|---|---|---|---|
| Andorinha | 1 minuto | 300.000 | 2.000 | 99% |
| Rio Fundo | 1 minuto | 34 | cerca de 30 | 12% |
| Rio Fundo | 1 dia | 4.090 | 120 | 97% |

A semana de preço velho, que Paula contou por mensagem, estava escondida nessa última coluna o tempo todo. Quem tem pouco volume compra acerto com **demora em corrigir**. A Andorinha pode ter validade curta porque é grande. O tamanho não era um detalhe do caso: era a peça que fazia a solução funcionar sem dor. Os números são inventados, e supõem escolas pedindo com a mesma frequência.

## A conta que Paula mandou estava incompleta
Paula respondeu: 8.000 por mês e 0,002 poupados por pedido. O ponto de equilíbrio deu 4 milhões de pedidos. É a conta da **peça**. Falta a de quem cuida dela.

Suponha que manter o cache peça 12 horas de uma pessoa por mês, a 150 a hora: 1.800. O equilíbrio sobe para 4,9 milhões. Suponha uma semana de preço velho por ano, como a que Paula contou, com um prejuízo de 24.000: mais 2.000 por mês, e 5,9 milhões. Os valores são inventados.

$$ n^* = \frac{8.000 + 1.800 + 2.000}{0{,}002} = 5.900.000 $$

Para a Andorinha, com 900 milhões de pedidos, nada disso muda a decisão. Para uma empresa com 5 milhões, muda tudo. **O tamanho de quem escreve decide quais custos parecem pequenos demais para mencionar.** Quando um artigo de uma empresa enorme diz que o custo de manter foi desprezível, leia "desprezível para eles".

::: experimento Meça antes de abrir o próximo artigo
Escolha a página ou o relatório de que mais reclamam. Antes de procurar solução, anote o tempo de cada etapa, em três momentos do dia. Escreva o seu palpite do lado, antes de medir. Guarde as duas colunas. Na próxima vez que um artigo prometer "dez vezes", você terá o $w$ pronto.
:::

# linhas
## Linha 1: "trocamos a consulta por um cache" é a conclusão sem o caminho
A primeira frase diz o que foi feito, e é a que mais viaja. Falta nela o verbo que veio antes: a equipe **escolheu**. Entre o quê? Com que prazo? O que já tinham tentado?

Um truque de leitura ajuda. Troque a afirmação por três perguntas: que problema apareceu primeiro, que saída foi recusada e o que faria a equipe voltar atrás. Se o texto responde às três, você está lendo uma decisão. Se não responde a nenhuma, está lendo uma notícia.

Ashley Williams tentou automatizar parte disso. Procurou, em textos de profissionais, palavras que costumam marcar raciocínio, como "porque" e "portanto", para achar os mais rigorosos em meio a muitos. Quando o método apontava raciocínio, acertava em cerca de nove de cada dez vezes. E deixava passar a maior parte: achava menos de quatro em dez [@williams2018]. Para você, a versão manual serve: conte os "porque" antes de contar os números.

## Linha 2: 5.000 por segundo é o tamanho do problema, e também um convite
O número dá escala, e quem lê se compara com ele. Cíntia fez a conta certa: em 18 segundos de pico, a Andorinha recebe o mês da cantina.

Pergunte ainda **a forma** do volume. Cinco mil por segundo durante o dia inteiro é um problema. Cinco mil por dez minutos, às sextas, é outro. E quantas perguntas diferentes havia ali dentro? Cinco mil pedidos da mesma promoção cabem em uma resposta guardada. Cinco mil pedidos de cinco mil clientes pedem cinco mil respostas. O volume diz se vale a pena. A repetição diz se funciona.

## Linha 3: "de 300 para 30" merece as perguntas de um laboratório
Torsten Hoefler e Roberto Belli examinaram 120 artigos de três conferências de supercomputação, gente que mede desempenho por profissão. Em 95 deles as perguntas se aplicavam. Dos 39 que falavam em aceleração, 15 não diziam o desempenho do ponto de partida. Só 2 dos 95 traziam intervalo de confiança em torno da média [@hoefler2015, p. 2-4].

Vale o alívio: se especialistas esquecem, o blog da Andorinha está em boa companhia. E vale a lista, que adaptamos das regras deles para um artigo de empresa:

| Regra, em uma frase | O que a frase da Andorinha oferece |
|---|---|
| Todo "x vezes" vem com os valores absolutos | Sim: 300 e 30 |
| Diga o que foi medido e por quanto tempo | Não |
| Se varia, mostre a variação, e não só um número | Não |
| Conte o que mudou no ambiente além da solução | Não |
| Se mostrou só parte dos resultados, explique por quê | Não |

A terceira linha costuma esconder o que mais dói. "30 ms" pode ser a média, com 1 pedido em cada 20 demorando 300 porque a cópia venceu. Para quem está naquele pedido, nada melhorou. Por que a média engana nesse tipo de medida está em [aula:cauda].

## Linha 4: "o time está muito feliz" pode virar informação
Rosana ia riscar a frase. Dá para fazer melhor. Felicidade de equipe costuma ter motivo concreto: menos chamado de madrugada, entrega sem medo, código que uma pessoa nova entende. Pergunte: "feliz com o quê, e desde quando?". Se a resposta for "faz três semanas", a novidade ainda está falando.

## O que o artigo cala também conta uma história
Em 2016, a Uber explicou por que trocou o banco PostgreSQL pelo MySQL. O endereço do texto recusou a nossa leitura; o que segue vem da reportagem de Jake Edge no LWN, que resume o artigo e a reação [@edge2016].

A discussão que se seguiu é uma aula de leitura. O argumento central era que, no PostgreSQL, atualizar uma linha obriga a mexer em todos os índices dela. Markus Winand notou que existe um recurso do próprio PostgreSQL que evita isso em certos casos, e que o artigo **não o mencionava**. Em vez de acusar, deduziu: supondo que a equipe conhecesse o recurso, a omissão indicava que as atualizações dela mexiam em colunas indexadas. E, como o texto tratava por alto uma desvantagem conhecida do MySQL, deduziu também que quase todas as consultas usavam a chave principal [@edge2016].

Repare no método. Ele usou as lacunas para reconstruir o **contexto** que faltava, e chegou a uma conclusão equilibrada: para aquele uso, o MySQL podia mesmo ser a melhor escolha. Gente da comunidade do PostgreSQL reconheceu que o problema era real e sem boa solução na época. Também apontou erros e omissões. A reportagem menciona ainda, como possibilidade, que outros fatores tenham pesado, como a chegada de uma direção técnica que preferia o MySQL [@edge2016].

Você pode fazer o mesmo com a Andorinha:

| O artigo não diz | Uma dedução cuidadosa | Pergunta que a confirma |
|---|---|---|
| Quando a cópia vence | Talvez tenham tido trabalho com isso | "O que acontece quando o preço muda?" |
| O que tentaram antes | Pode ter sido a primeira ideia | "Vocês chegaram a testar um índice?" |
| O custo | Ou é pequeno para eles, ou ninguém somou | "Quanto custa por mês, com gente?" |

Dedução a partir de silêncio é hipótese, e assim deve ser dita. A pergunta existe para derrubá-la.

## Escrever para a autora funciona, e há medida disso
Mandar pergunta a quem escreveu parece perda de tempo. Na medicina, alguém contou. Tammy Hoffmann, Chrissy Erueti e Paul Glasziou pegaram 137 tratamentos sem remédio, como exercício e orientação, testados em estudos de seis das principais revistas. Perguntaram: dá para **repetir** isto com o que está escrito? Só em 39% dava. O que mais faltava era o material usado.

Então escreveram para as autorias. De 88 procuradas, 63 responderam. A parcela que dava para repetir subiu para **59%** [@hoffmann2013]. Quem não ajudou explicou por quê: sigilo, material perdido, ou não ter percebido que aquilo importava.

Guarde a última razão. Parte das lacunas de um texto técnico não é segredo nem vergonha. É alguém que esteve perto demais do assunto para notar o que você não sabe. Eram pesquisas revisadas por pares, em revistas exigentes, com mais espaço e mais regra que um blog. A passagem para artigos de empresa é da aula, e a tentativa custa seis linhas.

## Uma régua pronta tem vinte critérios. A parede tem cinco. Qual usar?
Vahid Garousi, Michael Felderer e Mika Mäntylä propuseram uma lista para avaliar literatura cinza em engenharia de software: autoridade de quem produz, método, objetividade, data, posição diante de outras fontes, novidade, impacto e tipo de veículo. São vinte critérios somados em uma nota [@garousi2019, p. 19 do manuscrito]. No tipo de veículo, relatórios e livros ganham 1, e blogs ganham **0**.

Aplique ao texto da Andorinha e ele perde pontos por ser blog, por não citar ninguém e por não declarar método. Um relatório pago por fornecedor, bem encadernado, ganha pontos no veículo. A lista foi feita para outra pessoa: quem faz uma revisão de pesquisa e precisa decidir, igual para centenas de textos, o que entra. Somar critérios tem defeitos conhecidos, discutidos em [aula:avaliarfonte].

Rosana tem **uma** decisão. Para ela, uma resposta honesta sobre o que deu errado vale mais que nove pontos de autoridade. Da lista longa, compensa roubar três perguntas que faltavam na parede: a afirmação cita outras fontes? Há interesse em jogo? A data é próxima o bastante para a tecnologia ainda ser a mesma?

## A ficha da Andorinha, depois da resposta de Paula
::: exemplo Ficha de leitura, uma página
**Texto.** "Como aceleramos a consulta de preços", Andorinha, março. Lido em 12 de julho. Cópia guardada.

**O que prova.** Um cache na memória reduziu uma consulta de 300 para 30 ms, com 5.000 pedidos por segundo no pico.

**Por que funcionou.** Muitos pedidos liam os mesmos preços. Confirmado por Paula.

**O que custa.** 8.000 por mês, sem contar gente. Uma semana de preço velho na tela, dita por Paula e ausente do texto.

**No que somos diferentes.** 90 mil pedidos por mês. A consulta é 15% da nossa página. Fotos são 55%.

**O que aproveitamos.** Não refazer o que não mudou: vale para as fotos. Medir antes e depois.

**O que nos faria reabrir.** Passar de 4 milhões de pedidos por mês, ou a consulta passar da metade da página.

**Quem leu.** Bento e Rosana. Discordância: Bento acha que o volume cresce em dois anos. Reler em janeiro.
:::

O penúltimo campo protege Bento. A ideia dele não foi jogada fora: tem condição e data para voltar. O último protege a decisão, porque registra que alguém competente pensava diferente. Onde guardar esse tipo de registro está em [aula:adr].

## Levar o artigo para quem decide, em cinco linhas
Cíntia não vai ler o texto da Andorinha, e não deveria precisar. O erro comum é mandar o link com "vale a leitura". Quem dirige lê o título, e o título é a parte menos confiável. Mande isto:

::: exemplo Para Cíntia
**O que queremos:** a página do pedido abrir em 1 segundo até 1º de agosto.

**O que lemos:** uma empresa muito maior acelerou uma etapa com uma cópia guardada. Funcionou lá porque muita gente pede a mesma coisa.

**O que medimos aqui:** mais da metade do nosso tempo são fotos.

**O que propomos:** aplicar a ideia nas fotos. Oito dias, sem gasto mensal.

**O que ainda não sabemos:** se as escolas com internet ruim ganham o mesmo.
:::

O artigo ocupa uma linha de cinco. É o tamanho certo: ele deu a ideia, e a medida da casa dá a decisão. Quando o texto de fora ocupa a página inteira, costuma faltar a terceira linha.

## A mensagem para a autora
::: exemplo Seis linhas
Paula, obrigada pelo texto: foi por causa dele que medimos a nossa página pela primeira vez.

Estamos decidindo se um cache serve para uma cantina com 90 mil pedidos por mês. Três perguntas, e uma linha para cada já ajuda. O que acontece quando o preço muda antes de a cópia vencer? Vocês testaram algo mais barato antes? Se fossem dez vezes menores, fariam de novo?

Se houver algo que você prefere não escrever, tudo bem. E, se quiser, conto no fim o que decidimos.
:::

A última pergunta costuma render mais que as outras. Ela pede que a autora pense no **seu** tamanho, e não no dela. E a oferta de contar o resultado é justa: quem publica quase nunca fica sabendo o que o texto causou.

# quebre
## Um artigo que responde quase tudo ainda pode errar a causa
Em 2018, Alexandra Noonan contou por que a Segment juntou mais de 140 serviços em um só. A decisão em si está discutida em [aula:micro]. Aqui, leia o **texto** como Rosana leria [@segment2018].

| Pergunta | O que o artigo oferece |
|---|---|
| Tamanho | Centenas de milhares de eventos por segundo, mais de 140 serviços, uma equipe pequena |
| Ponto de partida | Três pessoas gastando a maior parte do tempo em manter o sistema de pé |
| O que deu errado | A separação dos repositórios trouxe uma vantagem falsa, dita com essas palavras |
| O que ficou pior | Três perdas, com nome: falha que derruba tudo, memória menos eficiente, versão que quebra vários destinos |
| Alternativa | Automatizar a atualização; citada e descartada em uma frase |
| Preço da mudança | Não diz quanto tempo nem quanta gente custou |

É um dos relatos mais honestos do gênero. E tem um ponto que passa na primeira leitura. A empresa fez **duas** mudanças no mesmo período: juntou os serviços e reescreveu os testes, gravando as respostas dos parceiros em vez de chamá-los pela internet. Os testes, que podiam levar até uma hora, passaram a milissegundos.

A demora dos testes vinha das chamadas, e o próprio texto diz isso. Gravá-las teria funcionado também com os repositórios separados. Quanto da melhora veio de juntar, e quanto de gravar? O artigo não separa, e a prova que oferece, 46 melhorias em bibliotecas compartilhadas contra 32 no período anterior, mistura as duas coisas. Esta leitura é da aula. Ela não diz que a decisão foi errada: diz que uma equipe com testes lentos poderia começar pela metade barata.

**A regra que sobra:** quando um artigo conta duas mudanças e uma melhora, pergunte qual das duas você conseguiria fazer sozinha, na semana que vem.

## O título viajou, e o artigo ficou em casa
Em março de 2023, uma equipe do Prime Video contou que trocou uma arquitetura distribuída por uma aplicação única, em um serviço que monitora a qualidade de áudio e vídeo, e que o custo de infraestrutura caiu mais de 90%. Sete semanas depois, o texto virou briga mundial sobre o fim dos microsserviços [@ramel2023].

O escopo se perdeu no caminho. Era **um** serviço, e não a plataforma. O diretor de tecnologia da Amazon, dona das duas pontas da conversa, respondeu que nenhum estilo serve para tudo e que as equipes não são obrigadas a seguir um. Um arquiteto que passou pela AWS e pela Netflix disse que o resultado **nem era um monólito**, e que a equipe tinha feito o recomendado: começar rápido com peças prontas e otimizar depois a parte que cresceu [@ramel2023].

Uma frase com "90%" e uma palavra da moda bastaram. Quem leu só o título aprendeu "microsserviços são caros". Quem leu o texto aprendeu algo menos vistoso: guardar cada quadro de vídeo em um depósito remoto, entre uma etapa e outra, custa muito.

Em 30 de dezembro de 2026, o endereço original que as notícias citam abriu para nós uma página geral de entretenimento da empresa, sem o artigo. O que está aqui vem da cobertura da época. É o problema de Kamei, ao vivo.

## Dez vezes mais rápido do que uma coisa mal feita
Em 2015, Frank McSherry, Michael Isard e Derek Murray pegaram resultados publicados de vários sistemas de processamento em paralelo e fizeram uma pergunta mal-educada: quanto disso um programa comum, em **um** núcleo de um computador portátil, consegue [@mcsherry2015, p. 1]?

| Sistema | Núcleos | Vinte rodadas de PageRank, grafo do Twitter |
|---|---|---|
| Spark | 128 | 857 s |
| GraphX | 128 | 419 s |
| GraphLab | 128 | 249 s |
| Programa de um núcleo, lendo do disco | 1 | 300 s |
| O mesmo, com os dados em ordem melhor, na memória | 1 | 110 s |

```svg alt="Cinco barras de tempo: Spark 857 segundos, GraphX 419 e GraphLab 249, com 128 núcleos; um núcleo 300 e, na versão caprichada, 110" legenda="Barra curta é melhor. Em cinza, resultados publicados com 128 núcleos. Em cor, um núcleo de um computador portátil de 2014."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">segundos para a mesma tarefa</text><text x="20" y="55" font-size="15" fill="#a9b7c6" text-anchor="start">Spark, 128 núcleos</text><rect x="20" y="61" width="300" height="16" rx="5" fill="#a9b7c6"/><text x="328" y="75" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">857</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="5.0s" repeatCount="indefinite" path="M20 69H320"/></circle><text x="20" y="101" font-size="15" fill="#a9b7c6" text-anchor="start">GraphX, 128 núcleos</text><rect x="20" y="107" width="147" height="16" rx="5" fill="#a9b7c6"/><text x="175" y="121" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">419</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="2.5s" repeatCount="indefinite" path="M20 115H167"/></circle><text x="20" y="147" font-size="15" fill="#a9b7c6" text-anchor="start">GraphLab, 128 núcleos</text><rect x="20" y="153" width="87" height="16" rx="5" fill="#a9b7c6"/><text x="115" y="167" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">249</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="1.5s" repeatCount="indefinite" path="M20 161H107"/></circle><text x="20" y="193" font-size="15" fill="#facc15" text-anchor="start">1 núcleo, versão comum</text><rect x="20" y="199" width="105" height="16" rx="5" fill="#facc15"/><text x="133" y="213" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">300</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="1.8s" repeatCount="indefinite" path="M20 207H125"/></circle><text x="20" y="239" font-size="15" fill="#34d399" text-anchor="start">1 núcleo, versão caprichada</text><rect x="20" y="245" width="38" height="16" rx="5" fill="#34d399"/><text x="66" y="259" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">110</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="1.2s" repeatCount="indefinite" path="M20 253H58"/></circle></svg>
```

Os números dos sistemas vieram de publicações, e os de um núcleo, dos autores [@mcsherry2015, p. 2-3]. Eles avisam que a comparação não é perfeita nem sempre justa, e que os sistemas mudaram desde então. Um grafo que não cabe em uma máquina também muda tudo.

A lição é sobre a **base**. Todos aqueles artigos mostravam, com gráficos corretos, que mais máquinas aceleravam o sistema. Nenhum gráfico precisava estar errado para que o ponto de partida fosse ruim. Diante de "ficou dez vezes mais rápido", pergunte como seria a versão bem-feita da solução **antiga**. Trezentos milissegundos por consulta podem ser um índice que alguém esqueceu.

## Três anos dentro de um caso, e o que um artigo não teria contado
Compare com uma dissertação. Caio Henrique Bos Loureiro acompanhou por três anos, de dentro, a troca de um sistema antigo por microsserviços em uma grande empresa brasileira [@loureiro2018, p. 33 e 41].

Um artigo de blog diria "migramos em etapas". A dissertação conta que parte do código velho **não foi removida** depois que o novo entrou, porque ninguém fechou a última etapa [@loureiro2018, p. 111]. Conta que as equipes quase todas mudaram no caminho, e que poucas pessoas viram o começo e o fim. E lista o que atrapalha a própria conclusão: funções novas criadas no meio, defeitos corrigidos, código morto apagado, tecnologia diferente. Nada disso dá para separar do efeito da migração [@loureiro2018, p. 112].

É o parágrafo que falta em quase todo texto de empresa. E mesmo a dissertação dá um passo largo: por não ter divergido da literatura, considera que os resultados podem valer para outros contextos [@loureiro2018, p. 112]. Concordar com o que já se publicou é um bom sinal. Se o que se publica já escolhe os casos felizes, como vimos em Preveja, o sinal pesa menos. Quem lê com cuidado também lê assim o texto cuidadoso.

## Quem sustenta o resultado raramente assina o texto
Releia um relato técnico procurando gente. Costuma haver um "nós" que decide, constrói e comemora. Procure quem ficou de plantão na semana da virada, quem respondeu às clientes com preço errado, quem mantém a peça hoje, dois anos depois. Na Andorinha, a semana de preço velho caiu sobre o atendimento, e Paula só soube quando perguntaram.

A ausência é uma questão de justiça e também de **informação**. O preço de manter está na cabeça dessas pessoas. Um artigo que não as menciona provavelmente não as ouviu, e então a frase sobre custo baixo foi escrita por quem não paga o custo. O texto da Segment é uma exceção que mostra o valor disso: fala de quem era acordado de madrugada, e agradece pelo nome a quem fez a mudança [@segment2018].

Uma pergunta resolve metade: "quem cuida disso hoje, e o que essa pessoa diria?". Vale mandar para a autora. Vale mais ainda fazer dentro da sua casa, antes de publicar.

## "Nós não somos a Andorinha" também é um jeito de não pensar
Há equipes que aprenderam a primeira metade desta aula e pararam. Todo texto de fora recebe a mesma resposta: "o contexto deles é outro". É sempre verdade, e por isso não informa nada.

Lionel Briand e colegas defendem que soluções de engenharia dependem do contexto e que buscar resultados universais é uma ilusão cara. E completam com o lado que o cético esquece: organizações se parecem dentro de um mesmo domínio, e por isso o que se aprende em um contexto costuma servir **em alguns outros** [@briand2017, p. 1, 3]. O trabalho é comparar, caso a caso, o que é comum e o que muda.

Um teste curto separa crítica de preguiça. Complete a frase: "não serve para nós **porque** ____, e serviria se ____". Se faltar a segunda parte, você recusou sem ler.

## Bento tinha um motivo que não estava na mesa
Quinta-feira, fim da tarde. Cíntia já escreveu para as escolas: "em agosto, a página ficará dez vezes mais rápida". Ela confiou em Bento, que confiou no artigo. A medição saiu hoje. Rosana está com o papel na mão quando Bento a procura, no corredor.

::: exemplo O que Bento diz
"Eu sei que são as fotos. Vi antes de você. É que eu nunca pus um cache no ar, Rosana. Toda vaga pede. Faz quatro anos que eu conserto a mesma página. Se não for agora, vai ser quando?"
:::

Não há vilão nessa conversa. Bento é bom, está ficando para trás no que o mercado pergunta e foi sincero, o que não é pouco. Cíntia prometeu às escolas com base na palavra de quem entende. Rosana precisa que a página funcione na volta às aulas, e gosta de Bento.

Jonas Fritzsch, Marvin Wyrich, Justus Bogner e Stefan Wagner deram nome ao que Bento sente: **desenvolvimento guiado pelo currículo**. Ouviram 591 pessoas. Entre quem programa, 82% acham que usar tecnologia em alta no dia a dia as deixa mais atraentes para futuros empregadores. Entre quem contrata, 60% admitem que a moda influencia as vagas. E só 42% de quem programa acha que essas tecnologias a tornam melhor no ofício [@fritzsch2021, p. 1, 5]. O nome parece uma acusação às pessoas. Os dados mostram uma **dança**: a vaga pede, o currículo responde, a vaga seguinte pede mais.

```svg alt="Ciclo de três caixas: a vaga pede, a pessoa aprende, o projeto recebe a técnica da moda, e a próxima vaga pede mais" legenda="Siga as setas. As porcentagens são do estudo alemão; a terceira caixa é possibilidade levantada pelos autores, e não medida."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><rect x="118" y="16" width="164" height="62" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="42" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">a vaga pede</text><text x="200" y="64" font-size="15" fill="#6aaeff" text-anchor="middle">60% seguem a moda</text><rect x="208" y="150" width="164" height="62" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="290" y="176" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">a pessoa aprende</text><text x="290" y="198" font-size="15" fill="#facc15" text-anchor="middle">82%: atrai emprego</text><rect x="28" y="150" width="164" height="62" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="110" y="176" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">o projeto recebe</text><text x="110" y="198" font-size="15" fill="#f472b6" text-anchor="middle">a técnica da moda</text><path d="M250 80L284 140" stroke="#a9b7c6" stroke-width="3"/><path d="M289 148l-11 -7l10 -5z" fill="#a9b7c6"/><path d="M290 214Q200 262 116 222" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M108 216l12 1l-5 10z" fill="#a9b7c6"/><path d="M112 148L146 88" stroke="#a9b7c6" stroke-width="3"/><path d="M151 80l-10 7l10 5z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M250 80L284 140"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M290 214Q200 262 116 222"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M112 148L146 88"/></circle></svg>
```

::: limite De quem são esses 591
Cerca de 90% moravam na Alemanha [@fritzsch2021, p. 4]. É uma pesquisa de opinião, e atração percebida não é contratação medida. Não achamos nesta busca um equivalente brasileiro. O estudo não diz que projetos pioram por causa disso: os autores tratam como possibilidade.
:::

Rosana tem três caminhos, e nenhum sai de graça.

**Dizer não, com a medição.** Está certa, e a página melhora. O preço: Bento aprende que contar o motivo verdadeiro é um erro. Da próxima vez, ele vai argumentar com desempenho, e ela não saberá.

**Deixar passar.** Ele põe o cache na consulta. Aprende, a página ganha 270 ms, e a cantina ganha uma peça para manter por anos, paga pelo currículo de uma pessoa. O preço cai sobre quem vier depois, e sobre Cíntia, que vai explicar às escolas onde foram parar as dez vezes.

**Pôr o motivo na mesa.** As fotos primeiro, com Bento à frente, porque é cache também, e do tipo que quase toda empresa usa. Depois, dois dias por mês, com data, para ele montar o cache da consulta em um ambiente de estudo e medir com carga de verdade. Se um dia forem 4 milhões de pedidos, a cantina já tem quem saiba. O preço: são 24 dias por ano que alguém precisa autorizar, e o risco de Bento aprender e ir embora.

A terceira custa mais do que parece, e continua sendo a melhor, por um motivo que não é bondade. **O desejo de aprender vai entrar no projeto de qualquer jeito.** A escolha é se entra pela porta, com nome e orçamento, ou disfarçado de requisito.

Falta a promessa. Quem corrige com as escolas é Cíntia, porque a mensagem foi dela, com os números de Rosana e Bento ao lado: "Prometi dez vezes. Medimos, e o certo é a metade do tempo, a partir de 1º de agosto". De dois segundos para um é bom. Vai soar pequeno por dois dias, e parar de doer.

::: exercicio A resposta de Rosana, no corredor
Escreva até seis frases que Rosana diria a Bento ali mesmo. Ela não pode fingir que não ouviu, não pode prometer o que não decide sozinha e precisa deixar combinado o que acontece amanhã.
:::

::: solucao
Uma resposta possível: "Obrigada por me dizer o motivo de verdade. Na consulta, agora, eu não consigo defender: são 270 milissegundos e uma peça a mais para nós dois cuidarmos. As fotos são cache, dão metade da página, e eu queria que fosse você. O outro, eu quero que você aprenda sem depender de um projeto que não pede isso. Não decido sozinha: amanhã às dez falo com a Cíntia sobre dois dias por mês. Você vem comigo?"

**Como corrigir, de 0 a 5.** Um ponto por item: reconhece a sinceridade; diz o não com a medida, e não com autoridade; oferece trabalho real que ensina parte do que ele quer; separa o que ela decide do que precisa pedir; marca hora. Se a resposta usa a confidência dele como argumento diante de outra pessoa, zero.
:::

**Um degrau acima.** Quem é principal deixa de discutir cache e olha a fila de aprendizado da equipe: que técnicas as vagas do setor pedem, quem nunca encostou nelas e onde dá para treinar sem pôr em produção. Quem dirige olha para a conta que criou. Quatro anos na mesma página, sem uma hora prevista para estudar, foi uma decisão de alguém, mesmo que ninguém a tenha tomado em voz alta. Se o único jeito de aprender ali é contrabandear tecnologia para dentro de um projeto, a diretoria está pagando pelo aprendizado de todo modo, na forma mais cara: sistemas que ninguém pediu. E há uma pergunta para levar às próprias vagas da empresa: quantas das dez tecnologias que o anúncio exige alguém usa de verdade?

## Quando o link vem de cima
Às vezes o artigo chega pela diretoria, às onze da noite, com uma frase: "vi isto, por que não fazemos assim?". A equipe costuma ler uma ordem. Metade corre para obedecer, e a outra metade prepara uma defesa. Quase sempre era uma pergunta.

A resposta que funciona é curta, chega no dia seguinte e tem três partes. **O que há de bom ali**, dito a sério: "a ideia de medir antes serve para nós". **O que é diferente**, com um número da casa: "eles têm 5.000 por segundo; nós, 90 mil por mês". **O que pode vir disso**, com data: "até sexta digo se vale para as fotos". Sem as três, a resposta soa como resistência ou como submissão.

Quem envia o link também tem um trabalho a fazer. Um "vi isto" de quem dirige pesa mais do que parece a quem escreve. Três palavras no começo evitam uma semana de correria: "por curiosidade, sem pressa". E quem recebe pode perguntar, sem medo de parecer lento: "isto é uma ideia, uma pergunta ou um pedido?".

## Quando a semana de preço velho é sua
Um ano depois, é a vez da Rio Fundo publicar. Bento escreve, com gosto, "Como cortamos a página pela metade". No rascunho há um parágrafo sobre os três dias em que as fotos trocadas não apareciam, e uma escola serviu lasanha com o cardápio anunciando peixe. A comunicação pede para tirar: "não ajuda a imagem".

Há dois pedidos legítimos aí. Uma escola não pode ser identificada, e isso sai do texto sem discussão. A falha é outra coisa. Tirá-la deixa o artigo mais bonito, e transforma a cantina na Andorinha: a próxima equipe vai copiar e descobrir sozinha.

Bento pode oferecer uma troca. O parágrafo fica, sem a escola, com o conserto ao lado: "nas primeiras semanas, fotos trocadas demoravam a aparecer; hoje, cada foto nova ganha um endereço novo". Duas linhas. E há um argumento que a comunicação entende: quem lê para decidir onde trabalhar confia mais em quem conta o que deu errado. Isso é aposta da aula. Sobre notícias de saúde e ressalvas há pesquisa, contada em [aula:falarempresa]; sobre blogs de engenharia, não achamos.

## Quando não usar esta aula
**Você está aprendendo o que é um cache.** Leia por curiosidade, sem ficha. As cinco perguntas são para quem vai decidir.

**A mudança se desfaz em uma tarde.** Um índice, uma configuração. Teste e meça. Ler onze artigos custa mais.

**O texto é um aviso de segurança ou de defeito.** Aja primeiro. O contexto da empresa importa pouco quando a falha é da biblioteca que você também usa.

**Você já decidiu, e procura um artigo para anexar.** Ele vai aparecer: com cinquenta equipes tentando, sempre há um. Economize a busca e escreva o motivo verdadeiro.

# agora
## Na segunda-feira: trinta minutos com um artigo que a equipe já citou
Escolha um texto que apareceu em uma reunião para defender uma decisão.

1. **Cinco minutos.** Guarde uma cópia, com a data. Copie a frase que a equipe costuma repetir.
2. **Dez minutos.** Preencha: tamanho, partida, preço, o que deu errado, alternativas, e **por que funcionou**.
3. **Cinco minutos.** Escreva a frase "não serve para nós porque ____, e serviria se ____". As duas metades.
4. **Cinco minutos.** Procure a mesma técnica com "removemos" ou "voltamos atrás" ao lado do nome.
5. **Cinco minutos.** Mande uma pergunta à autora. Uma.

Se o passo 2 ficar quase vazio e a decisão já tiver sido tomada, não procure culpados. Marque a data de reler.

## Exercícios
::: exercicio 1. Qual dos quatro trabalhos?
Diga se cada frase, fictícia, prova possibilidade, relata um caso, recomenda ou faz vitrine. Pode haver mais de uma resposta.

a) "Rodamos o fechamento do mês em 4 minutos, em uma máquina só."

b) "Com três pessoas e 2 milhões de registros por dia, levamos cinco meses e voltamos atrás em uma das filas."

c) "Toda equipe deveria abandonar o banco relacional."

d) "Nosso time de elite resolveu em um fim de semana. Aliás, temos vagas."
:::

::: solucao
a) Possibilidade: uma vez é o suficiente para isso. b) Relato de caso, com tamanho, prazo e algo que deu errado. c) Recomendação sem condição nenhuma. d) Vitrine. "Em um fim de semana" também é um dado sobre como aquela empresa trabalha, e quem lê a vaga deveria anotar.
:::

::: exercicio 2. O peso que a promessa exige
Um relatório leva 1.200 segundos. Um artigo mostra que certa técnica deixa a leitura dos arquivos 8 vezes mais rápida. A leitura ocupa 25% do relatório. (a) Em quanto tempo o relatório fica? (b) Quanto a leitura precisaria ocupar para o relatório ficar 3 vezes mais rápido? (c) Existe alguma técnica de leitura que o deixe 2 vezes mais rápido?
:::

::: solucao
(a) 1.200 × (0,75 + 0,25/8) = 937,5 segundos. Cerca de 22% a menos.

(b) $w = (1-1/3)/(1-1/8) = 0{,}667/0{,}875 \approx 76\%$.

(c) Não. Mesmo com leitura instantânea, sobram 900 segundos, 1,33 vez mais rápido. O limite é $1/(1-w)$, e nenhuma compra o ultrapassa.
:::

::: exercicio 3. Quantas tentaram?
Uma prática boa dá certo em 50% das equipes. Uma ruim, em 10%. Antes de ler, você acha as duas hipóteses igualmente prováveis. Você encontra um relato de sucesso. Qual a chance de a prática ser boa se uma equipe tentou? E se 30 tentaram? O que faria você passar da primeira situação para a segunda?
:::

::: solucao
Com uma: 0,5/(0,5 + 0,1) = 83%. Com trinta: $1-0{,}5^{30}$ é praticamente 1, e $1-0{,}9^{30} = 0{,}958$; a chance fica em 1/(1 + 0,958) = 51%.

A popularidade da técnica faz a passagem. Quanto mais na moda, mais gente tentou, e menos um relato feliz informa. O artigo sobre uma técnica obscura, contado por quem quase desistiu, pode valer mais que o décimo sobre a técnica do ano.
:::

::: exercicio 4. Duas mudanças, uma melhora
Um artigo conta: "em abril, trocamos o banco e também reescrevemos as dez consultas mais lentas. O sistema ficou 4 vezes mais rápido". A sua equipe pensa em trocar o banco. O que você pergunta, o que testa primeiro e por quê?
:::

::: solucao
Pergunta: "alguma das dez consultas foi medida reescrita no banco antigo?". Testa primeiro: reescrever as consultas no banco atual, porque é barato, tem volta e responde à dúvida. Se o ganho vier quase todo daí, a troca de banco perde o argumento de velocidade, e pode continuar de pé por outro motivo. Se não vier, a hipótese do artigo ficou mais forte **na sua casa**, que é onde importa.
:::

::: exercicio 5. Leia o silêncio
Um artigo descreve como uma empresa passou a publicar mudanças 40 vezes por dia. Fala de ferramentas, telas e aprovação automática. Não diz uma palavra sobre testes, sobre quem fica de plantão nem sobre quantas publicações deram errado. Escreva três deduções cuidadosas e a pergunta que derruba cada uma.
:::

::: solucao
**Testes.** Talvez já fossem tão bons que ninguém lembrou de citar. Pergunta: "quantos testes rodavam antes do projeto?". **Plantão.** Talvez cada equipe cuide do que publica, e o texto seja da equipe da ferramenta. Pergunta: "quem acorda quando uma publicação falha às três da manhã?". **Falhas.** Ou são raras, ou ninguém conta. Pergunta: "das 40, quantas voltam atrás?".

**Correção, de 0 a 3.** Um ponto por dedução que ofereça uma explicação inocente **e** uma pergunta de resposta curta. Quem conclui "eles escondem os problemas" transformou silêncio em prova.
:::

::: exercicio 6. Escreva o parágrafo que falta
Pegue um resultado bom do seu trabalho no último ano. Escreva o parágrafo que um artigo sobre ele deixaria de fora: preço em gente, o que deu errado, o que mudou junto, em que tamanho não valeria a pena. Até 120 palavras, sem identificar ninguém.
:::

::: solucao
Não há gabarito, e há critério. Um ponto para cada item presente: horas ou pessoas; uma falha com consequência; uma mudança simultânea que divide o mérito; uma condição em que não compensaria. Quatro pontos: publique. Se escrever custou mais de meia hora, você acabou de descobrir por que os outros não escrevem.
:::

## Uma questão de qualificação: a editora e a plataforma de dados
::: exercicio 7. O caso
A editora Pé de Manga, fictícia, publica 300 livros por ano. O relatório de vendas leva 6 horas e sai de madrugada. A diretora comercial, Iracema, leu um artigo e quer a mesma "plataforma de dados em tempo real". A sua mesa tem quatro textos.

**A.** Artigo de uma rede de streaming: relatórios de 5 horas passaram a 3 segundos. 40 bilhões de eventos por dia, 60 pessoas na equipe de dados. Não fala em custo.

**B.** Texto de um fornecedor, com o caso de uma livraria: "de horas para minutos". O fornecedor vende a plataforma. O texto diz que o relatório antigo rodava "em planilhas".

**C.** Relato pessoal de uma engenheira que trabalhou em uma distribuidora de tamanho parecido com o da editora: montaram a plataforma, usaram por oito meses e desligaram. "Ninguém abria os painéis antes das nove."

**D.** Anotação do seu colega Tomé: 80% das 6 horas são a espera por um arquivo que a gráfica manda às três da manhã.

Escreva até uma página para Iracema: o que cada texto permite concluir, o que você faria em duas semanas, o que recomenda e o que faria você mudar de ideia.
:::

::: solucao Uma resposta defensável, comentada
**O que cada um permite.** O A prova que é possível, em um tamanho sem relação com o da editora. Diz pouco sobre o preço, e as 60 pessoas são o preço. O B está mais perto no ramo e compara com planilhas: parte do ganho pode vir de sair da planilha, e não da plataforma. O interesse é declarado pela assinatura. O C é o único de tamanho parecido e o único que conta um fim. É uma pessoa só, e o motivo de desligar foi falta de uso, e não falha técnica. O D não é um artigo e vale mais que os três: 4,8 das 6 horas são espera.

**A conta.** Se todo o resto ficasse instantâneo, sobrariam 4,8 horas. A plataforma mais rápida do mundo entrega, no máximo, 20% de melhora.

**As duas semanas.** Pedir à gráfica o arquivo mais cedo, ou em partes. Perguntar a Iracema e a mais três pessoas a que horas abrem o relatório e o que decidem com ele. Escrever à engenheira do C com duas perguntas.

**A recomendação.** Negociar o horário do arquivo e deixar o relatório pronto às cinco. Sem plataforma nova agora. Dizer isso começando pelo que Iracema quer: decidir reimpressões no mesmo dia. Se é isso, talvez ela precise de **uma** consulta rápida sobre estoque, e não de um relatório inteiro em tempo real.

**O que mudaria a ideia.** Uma decisão que se tome várias vezes ao dia e valha dinheiro; vendas diretas pelo site crescendo; a gráfica recusar.

**Critérios, de 0 a 10.** Três pontos por usar o D para limitar o ganho, com a conta. Dois por ler o interesse e a base de comparação do B. Dois por tratar o C como o mais parecido e, ainda assim, um caso só. Um por não ridicularizar o pedido de Iracema. Um por propor algo para esta semana. Um por escrever a condição de reabertura. Quem gasta a página explicando o que é tempo real perde dois.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Artigos de engenharia de empresas brasileiras contam o que deu errado? E os que contam trazem mais contexto que os outros?

**Método.** Escolha dez blogs de engenharia de empresas que atuam no país. Sorteie oito textos de cada, dos últimos três anos, que relatem uma mudança técnica. Duas pessoas marcam em separado a presença de seis itens: tamanho, partida, preço, falha, alternativa, mecanismo. Calcule a concordância e resolva diferenças por escrito.

**Dado extra que vale ouro.** Escreva às autoras e aos autores dos textos sorteados com uma pergunta: "o que ficou de fora?". Conte as respostas e classifique os motivos: espaço, sigilo, imagem, ninguém perguntou.

**Ameaças à validade.** Empresas com blog são diferentes das que não têm. Textos apagados somem da amostra. Quem responde ao e-mail talvez seja quem tem menos a esconder. E a presença de um item não prova que ele é verdadeiro.

**O que mudaria a conclusão.** Se "ninguém perguntou" for o motivo mais comum, o conselho desta aula muda de lugar: em vez de ensinar a ler lacunas, ensinar a perguntar.

# lembrar
## O que está firme, o que é razoável e o que é da aula
**Firme, por demonstração.** O todo nunca acelera mais que a parte. A existência de um sucesso informa cada vez menos conforme mais gente tenta.

**Firme, por medida, dentro do que foi medido.** Artigos de supercomputação costumavam omitir base e variação. Parte grande do que se acha na busca sobre arquitetura vem de fornecedores. Endereços somem.

**Razoável.** Que a amostra torta descrita por Denrell para empresas valha para blogs de engenharia. O mecanismo é o mesmo, e não lemos quem tenha medido.

**Da aula.** Os quatro trabalhos de um artigo, a leitura das duas mudanças da Segment, a proposta de Rosana, a troca oferecida à comunicação.

Até onde lemos. Das 24 obras desta aula, sete foram lidas só no resumo. O artigo original da Uber recusou a leitura, e o do Prime Video não estava mais no endereço: os dois casos vêm de reportagens. A dissertação e os artigos longos foram lidos em parte, e a lista de fontes diz quais.

## O debate: buscar o que vale para todos ou resolver bem um caso?
**De um lado**, a tradição que quer resultado geral: comparar muitos casos, controlar o que varia, dizer o que funciona. Sem isso, cada equipe recomeça do zero, e a vitrine vence.

**Do outro**, Briand e colegas: em engenharia de software, generalizar é uma ideia superestimada, e o caminho é resolver problemas em contexto e juntar semelhanças aos poucos [@briand2017, p. 3]. Tore Dybå, Dag Sjøberg e Daniela Cruzes ficam perto disso, com outra ênfase: o contexto provavelmente responde por boa parte das diferenças entre estudos sobre a mesma técnica, e a pergunta certa é o que funciona, para quem, onde, quando e por quê [@dyba2012].

As duas posições se encontram em um ponto prático. Para generalizar aos poucos, alguém precisa **descrever o contexto**. Kai Petersen e Claes Wohlin propuseram uma lista para isso em 2009, pensando em estudos feitos na indústria [@petersen2009]. O artigo de empresa que diz o tamanho, a equipe e a restrição é um tijolo. O que diz só "10x" é um cartaz.

## Problemas em aberto
::: aberto Quantos fracassos existem para cada artigo feliz?
Ninguém nos mostrou esse número, e ele decide quanto vale um relato. **Como investigar:** acompanhar desde o começo um grupo de equipes que anunciam a adoção de uma técnica, e ver, dois anos depois, quem manteve, quem saiu e quem escreveu. **Ameaça:** quem aceita ser acompanhado já se cuida mais.
:::

::: aberto Dá para medir se um blog merece confiança?
As pesquisas com especialistas não acharam acordo sobre critérios [@rainer2021, p. 1]. As marcas de raciocínio acham pouco do que procuram [@williams2018]. **Como investigar:** pedir a equipes que decidam com base em textos com e sem os cinco itens, e comparar a decisão com a de quem tem o contexto completo. **Ameaça:** uma decisão de laboratório não acorda ninguém de madrugada.
:::

::: aberto O texto escrito por máquina muda a conta?
Parte dos artigos técnicos já é escrita com ajuda de modelos de linguagem, que imitam bem a **forma** de um relato: contexto, número, lição. Li, Bezemer e Hassan usaram esses modelos para ler e classificar mais de mil textos de blogs de empresas [@li2025, p. 1]. Se os dois lados usam a máquina, o que ainda é sinal de que alguém fez? A nossa aposta é o detalhe que custa: a falha com data, a pessoa que responde ao e-mail. **Como investigar:** misturar relatos reais e inventados e ver por quais pistas gente experiente os separa.
:::

## O que faria esta aula mudar de conselho
**Um costume de publicar o preço e a falha.** Se virar regra, a leitura vira comparação, e a parede de Rosana pode encolher.

**Um registro público de tentativas**, como existe para ensaios clínicos, em que a equipe anuncia antes de saber o resultado. O denominador apareceria.

**Prova de que imitar rápido e corrigir ganha de ler com cuidado.** Em mudanças com volta, já é o que recomendamos.

## Frases para levar
"Dez vezes em qual pedaço?"

"Quem mais tentou e não escreveu?"

"Não serve para nós porque isto, e serviria se aquilo."

"O artigo acertou a ideia e errou o endereço."

"O que ficou de fora do seu texto?"
