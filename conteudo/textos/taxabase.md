# ideia
## Uma porcentagem é uma divisão, e o erro mora embaixo
O folheto e o telefone usam o mesmo 9. São as nove fraudes que o alerta pegou. O folheto divide esse 9 por 10, o número de fraudes. O telefone divide por 509, o número de alertas. O numerador não mudou. Mudou o grupo que ficou embaixo da barra.

Escreva $F$ para "é fraude" e $A$ para "o alerta tocou". O folheto fala de $\Pr[A \mid F]$, que se lê "a chance de tocar, **entre** as fraudes". O telefone quer $\Pr[F \mid A]$, "a chance de ser fraude, **entre** os alertas". O traço vertical é a parte mais importante da frase, e é a primeira que some quando alguém resume.

```svg alt="Em cima, dez caixas, nove preenchidas: 90% das fraudes foram marcadas. Embaixo, uma barra longa de 509 alertas com um pedaço mínimo amarelo: 1,8% são fraude" legenda="O amarelo é o mesmo grupo de nove compras nas duas linhas. Compare o tamanho do que está em volta dele."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">O mesmo 9, dividido por dois grupos</text><text x="16" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">das 10 fraudes</text><rect x="16" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="53" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="90" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="127" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="164" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="201" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="238" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="275" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="312" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="349" y="68" width="33" height="26" rx="4" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="16" y="118" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">9 marcadas: 90%</text><text x="16" y="158" font-size="15" fill="#a9b7c6" text-anchor="start">dos 509 alertas</text><rect x="16" y="168" width="368" height="26" rx="4" fill="#475569"/><rect x="16" y="168" width="6.5" height="26" fill="#facc15"/><text x="16" y="218" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">9 são fraude: 1,8%</text><text x="384" y="218" font-size="15" fill="#a9b7c6" text-anchor="end">500 enganos</text></svg>
```

::: definicao Quatro nomes para a mesma folha
**Taxa-base** ($p$): a fração de casos na população em que o alerta trabalha. **Cobertura** ($s$): dos casos, quantos são marcados. **Alarme falso** ($f$): dos que não são casos, quantos são marcados. **Acerto do alerta**: dos marcados, quantos são casos. Na saúde, os três últimos aparecem como sensibilidade, um menos a especificidade, e valor preditivo positivo.
:::

As três primeiras são ingredientes. A quarta é o prato. Com $p$, $s$ e $f$ na mão, a quarta sai de uma conta que tem mais de dois séculos, a **regra de Bayes**:

$$ \Pr[F \mid A] = \frac{p\,s}{p\,s + (1-p)\,f} $$

No banco: $\frac{0{,}001 \times 0{,}90}{0{,}001 \times 0{,}90 + 0{,}999 \times 0{,}05} \approx 0{,}018$. É a folha de Célio, dividida por 10.000.

## Taxa-base e Simpson são o mesmo descuido, visto de dois lados
Esta aula junta dois assuntos que os cursos costumam separar. A ligação é uma linha de álgebra. Todo número total é uma **média ponderada** dos números dos grupos:

$$ \text{total} = \sum_g w_g\, r_g $$

$r_g$ é a taxa do grupo e $w_g$ é o peso, a fatia que o grupo ocupa. No alerta, os grupos são fraude e legítima. A fração de compras marcadas é $p \cdot s + (1-p) \cdot f$: os pesos são a taxa-base. Na livraria, os grupos são perto e longe. A pontualidade de cada transportadora é a média das duas taxas, com a mistura de encomendas como peso.

Nos dois casos, quem fala mostra os $r_g$ ou o total, e cala os $w_g$. **A pergunta que faltou é sempre a mesma: quanto pesa cada grupo?** No alerta, o silêncio faz o banco esperar 90 e receber 2. Na livraria, faz a melhor transportadora perder o contrato.

```svg alt="Duas réguas: a da transportadora A vai de 60 a 90, com o total em 66; a da B vai de 50 a 85, com o total em 78" legenda="As pontas são as taxas de cada grupo. O ponto cheio é o total, e a mistura de encomendas decide onde ele para. A tem as duas pontas melhores e o ponto pior."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">O total desliza entre os dois grupos</text><text x="14" y="92" font-size="18" fill="#6aaeff" text-anchor="start" font-weight="700">A</text><path d="M139.0 86H337.0" stroke="#6aaeff" stroke-width="5" opacity="0.45"/><circle cx="139.0" cy="86" r="8" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="139" y="116" font-size="15" fill="#a9b7c6" text-anchor="middle">longe 60</text><circle cx="337.0" cy="86" r="8" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="337" y="116" font-size="15" fill="#a9b7c6" text-anchor="middle">perto 90</text><circle cx="178.6" cy="86" r="10" fill="#6aaeff"/><text x="178.6" y="68" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">total 66</text><text x="14" y="178" font-size="18" fill="#facc15" text-anchor="start" font-weight="700">B</text><path d="M73.0 172H304.0" stroke="#facc15" stroke-width="5" opacity="0.45"/><circle cx="73.0" cy="172" r="8" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="73" y="202" font-size="15" fill="#a9b7c6" text-anchor="middle">longe 50</text><circle cx="304.0" cy="172" r="8" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="304" y="202" font-size="15" fill="#a9b7c6" text-anchor="middle">perto 85</text><circle cx="257.8" cy="172" r="10" fill="#facc15"/><text x="257.8" y="154" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">total 78</text></svg>
```

A ligação com esse nome é desta aula. As duas literaturas raramente se citam: uma cresceu na psicologia do julgamento e no diagnóstico; a outra, na estatística de tabelas. A parte de Simpson já tem casa em [aula:lermetrica], que mostra quando a mistura consegue inverter uma ordem, por que a direção da seta decide se convém separar, e o que o caso de Berkeley permite dizer. Aqui o paradoxo volta para uma tarefa só: **refazer a conta com pesos iguais**.

## Uma ideia que precisou ser descoberta várias vezes
Em 1955, dois psicólogos de Minnesota, Paul Meehl e Albert Rosen, escreveram um artigo sobre um hábito da própria área. Testes psicológicos eram publicados com a taxa de acerto, e as taxas-base quase nunca apareciam. Sem elas, dizem os autores, não há como saber se o teste ajuda mais do que a simples experiência com a população [@meehl1955].

Um dos exemplos deles é um inventário para achar soldados com dificuldade de adaptação, recontado por Chris Westbury. O teste foi validado com 415 soldados adaptados e 89 não adaptados. Marcou 55% dos segundos e 19% dos primeiros. Parecia bom. Meehl e Rosen supuseram que, na tropa, uns 5% teriam a dificuldade. Com isso, só 13 em cada 100 marcados estariam na situação procurada [@westbury2010, p. 3-4].

Repare no truque involuntário: na amostra de validação, 89 em 504 soldados, quase 18%, eram casos. Na tropa seriam 5%. Quem monta um conjunto de teste com muitos casos, porque casos são raros e caros de achar, fabrica uma taxa-base que não existe lá fora. Times de dados fazem isso toda semana ao equilibrar as classes antes de avaliar um modelo.

A medicina refez a descoberta em 1966, em um artigo de Thomas Vecchio cujo título já traz a questão: o valor preditivo de um teste em populações **não selecionadas** [@vecchio1966]. A segurança de computadores refez em 2000, com Stefan Axelsson: o que limita um detector de invasão é o alarme falso, e a taxa exigida para ele ser útil pode ser baixa a ponto de ninguém alcançar [@axelsson2000]. O aprendizado de máquina refaz agora. Em uma pesquisa com cursos de introdução à área, cerca de um terço dos alunos avaliou mal um algoritmo por esquecer a taxa-base [@mike2022].

Cada área chama os ingredientes por outros nomes, e isso ajuda a explicar por que a lição não viaja.

## Três perguntas que a palavra "taxa-base" esconde
A primeira passada pediu: "pergunte a frequência". A pergunta tem três partes.

**Frequência de quê?** "Fraude" pode ser a contestada pelo cliente, a confirmada por investigação ou a estimada. Cada uma dá um número.

**Em que população?** A taxa de todas as compras não serve para as compras que o alerta examina, se outra regra já filtrou antes.

**Em que unidade?** Por compra, por cartão ou por cliente? Quem compra trinta vezes por mês passa pelo alerta trinta vezes. Com 5% de alarme falso e testes independentes, a chance de ser marcado ao menos uma vez no mês é $1 - 0{,}95^{30} \approx 79\%$. A mesma regra que "erra 5%" incomoda quatro em cada cinco clientes assíduos. A conta supõe independência, e a parte "Linha a linha" mostra por que essa palavra é perigosa.

Uma folha honesta escreve as três: "10 fraudes confirmadas em 10.000 compras **on-line**, em março, contadas por compra".

## Cinco vizinhos com que a taxa-base é confundida
| Ideia | Pergunta | No banco |
|---|---|---|
| Taxa-base | Quantos casos há onde o alerta trabalha? | 10 em 10.000 compras |
| Fração marcada | Quantas vezes o alerta toca? | 509 em 10.000 |
| Taxa de alarme falso | Dos legítimos, quantos são marcados? | 5% |
| Fração de falsos na fila | Dos alertas, quantos são engano? | 98% |
| Risco da pessoa | Qual a chance **desta** compra ser fraude? | Depende do que mais se sabe dela |

As linhas três e quatro são a troca mais cara. As duas aceitam o nome "taxa de falso positivo" em conversas, e uma é vinte vezes a outra. Quando um fornecedor disser "falso positivo de 5%", responda com uma pergunta: "5% **de quê**: das compras boas ou dos alertas?". Se a resposta demorar, você já aprendeu algo sobre o folheto.

A primeira e a segunda também se confundem. Um painel que mostra "5% das compras são suspeitas" fala do comportamento do alerta. Um diretor que lê "5% de fraude" acaba de multiplicar a fraude por cinquenta.

# imagine
## O que o alarme e a torrada ensinam e o que escondem
**Onde acerta.** O alarme não mudou de qualidade entre a casa que pega fogo e a casa da torrada. O que muda é quantas de cada existem na rua. A conta certa começa contando casas.

**Onde engana.** O alarme de cozinha reage à mesma coisa nos dois casos: fumaça. Ele não está errado ao tocar pela torrada. Muitos alertas de empresa são assim. "Alarme falso" é o nome que damos quando o detector mede uma coisa, fumaça, e nós queríamos outra, incêndio. Às vezes vale trocar o que se mede, em vez de afinar o limite.

**O que esconde.** A torrada não perde nada quando o alarme toca. O senhor da farmácia perde o remédio. A analogia trata os dois erros como barulho. Em gente, um dos erros tem rosto, e a fração pequena de um grupo enorme é uma multidão.

**O que ela não mostra.** Depois da décima torrada, alguém tira a pilha. A raridade não estraga só a conta: ela muda quem atende. A parte "Quebre de propósito" volta a isso.

# preveja
## Médicos erram a mesma conta há 35 anos, na mesma direção
Em 1978, uma equipe de Boston perguntou a 60 médicos e estudantes: a doença atinge 1 em 1.000, o teste tem 5% de alarme falso, e a pessoa deu positivo. Qual a chance de ela estar doente? Supondo que o teste nunca perca um doente, a resposta é 2%. Só 11 acertaram. Vinte e sete disseram 95%.

Em 2013, Arjun Manrai e colegas repetiram a pergunta em um hospital da mesma região, com 61 pessoas. Acertaram 14, ou 23%. A diferença para 1978 foi de 5 pontos, com intervalo de 95% de −11 a 21. A resposta mais comum continuou sendo 95%, com as mesmas 27 pessoas. A mediana foi 66%, trinta e três vezes a resposta certa [@manrai2014].

::: limite O que essas duas pesquisas mostram
São amostras de conveniência, de um hospital cada, e com enunciado de papel. Ninguém ali atendia um paciente. Os números sustentam "a conta é difícil mesmo para quem usa testes todo dia". Não sustentam "médicos diagnosticam errado em 77% dos casos".
:::

De onde sai o 95%? De ler "5% de alarme falso" como "erra 5% das vezes que toca". A troca é tão natural que aparece em quem ensina o assunto. O próprio tutorial de Westbury, ao apresentar o exemplo, define a taxa de alarme falso como a fração das vezes em que o teste **diz** que há doença e erra [@westbury2010, p. 3]. Essa é a definição do outro número. As contas do artigo estão certas, e a frase em palavras trocou o denominador. Se acontece ali, acontecerá no seu e-mail.

## Ignoramos a frequência? A pesquisa se dividiu em três
**Primeira resposta: sim, e com força.** Em um relatório de 1977, Maya Bar-Hillel usou o problema dos táxis. Em uma cidade, 85% dos táxis são azuis e 15%, verdes. À noite, um táxi atropela alguém e foge. Uma testemunha diz "verde", e ela acerta a cor 80% das vezes. A chance de o táxi ser verde é 41%. A resposta mais comum é 80%, que repete o crédito da testemunha. O relatório resume testes com cerca de 350 participantes, com ordem trocada, cores trocadas e números trocados, e a resposta central seguiu a testemunha em todas as versões [@barhillel1977, p. 1-1 a 1-6].

**Segunda resposta: depende de parecer importar.** O mesmo relatório traz a virada. Bar-Hillel trocou a história e manteve os números. Agora, duas bombas de água idênticas; uma causou 85% das quebras passadas, a outra, 15%; um aparelho que acerta em 4 de cada 5 aponta para a segunda. A resposta mediana de 39 pessoas foi 40%, quase o valor certo [@barhillel1977, p. 2-17 a 2-19]. "Esta bomba quebra mais" parece uma causa. "Há mais táxis azuis na cidade" parece uma curiosidade. As pessoas usam a frequência quando ela conta algo sobre **aquele** caso. O efeito não saiu igual em todas as versões: em outra história com os mesmos números, a mediana foi 60%, e a resposta mais comum voltou a ser 80% [@barhillel1977, p. 2-22].

**Terceira resposta: a acusação foi exagerada.** Jonathan Koehler revisou a literatura em 1996 e escreveu que a falácia tinha sido vendida além da conta. Segundo ele, as frequências quase sempre são usadas, em grau variável, e a comparação com a regra de Bayes é injusta quando as premissas do problema não foram conferidas ou quando a pessoa tinha outro objetivo [@koehler1996].

Um estudo de 2022 ajuda a conciliar. Elina Stengård e colegas saíram do canto habitual das pesquisas, que usam quase sempre evento raríssimo e teste ótimo, e modelaram cada pessoa em separado. A média do grupo mostra descaso parcial. Por baixo dela há **dois grupos**: gente que quase ignora a frequência e gente que quase a leva inteira em conta [@stengard2022]. A "pessoa média", que usa metade da informação, é rara. É a lição da outra metade desta aula, aplicada à própria pesquisa: a média de dois grupos descreveu alguém que mal existe.

| Quem | O que afirma | Quando ajuda no trabalho |
|---|---|---|
| Bar-Hillel | A frequência é deixada de lado quando parece irrelevante | Mostre por que ela importa **neste** caso |
| Koehler | Ela costuma ser usada, e o padrão de "erro" é discutível | Confira as premissas antes de corrigir alguém |
| Stengård e colegas | Há dois perfis, e não um viés de todos | Não desenhe o painel para a pessoa média |

## Contar ajuda, e ajuda menos do que se conta
Célio dividiu uma folha em compras, e não em porcentagens. Gerd Gigerenzer e Ulrich Hoffrage defenderam esse caminho em 1995. O argumento tem uma parte matemática: com contagens que nascem de uma mesma população, a taxa-base já está dentro dos números, e a conta encolhe para $\frac{9}{9+500}$. Em 15 problemas, o raciocínio certo apareceu em 16% das respostas com probabilidades e em 46% com contagens [@gigerenzer1995, p. 693].

A metanálise de Michelle McDowell e Perke Jacobs, citada na primeira passada, reuniu 35 artigos e 226 estimativas [@mcdowell2017]. Weber e colegas resumem as médias dela: 4% de acerto com probabilidades e 24% com contagens [@weber2018]. Seis vezes mais, e ainda assim três em cada quatro erram.

Por quê? Weber, Binder e Krauss olharam os rascunhos de 180 estudantes alemães. Quase metade, 49%, de quem recebeu contagens **traduziu tudo de volta** para probabilidades antes de calcular. Quem calculou com contagens acertou mais, qualquer que fosse o enunciado. No problema em que a diferença foi maior, o acerto foi de 61% com contagens no enunciado e na conta [@weber2018]. A escola ensinou que contagem não é matemática séria.

::: debate Por que contar funciona?
**Para Gigerenzer e Hoffrage**, a mente aprendeu com experiências em sequência, uma por uma, e está ajustada a contagens [@gigerenzer1995]. **Para Aron Barbey e Steven Sloman**, o que ajuda é ver os conjuntos encaixados: os alertas verdadeiros **dentro** de todos os alertas. Qualquer formato que mostre o encaixe serviria, até com porcentagens [@barbey2007].

A metanálise oferece apoio aos dois lados: mostrar direto os grupos já cruzados e usar figuras melhorou o acerto nos dois formatos [@mcdowell2017]. Para a sua folha, a disputa muda pouco. Dê as contagens **e** o desenho do encaixe. E peça que a pessoa calcule com elas, em vez de só lê-las.
:::

A escolha de como dizer uma chance a quem decide, com faixa e com prazo, está em [aula:probabilidade]. Como contar o mesmo fato a dois públicos está em [aula:doisleitores].

## Ensinar a desenhar dura mais do que ensinar a fórmula
Se a conta é difícil, dá para treinar? Peter Sedlmeier e Gigerenzer compararam dois cursos de computador de menos de duas horas, com estudantes. Um ensinava a encaixar probabilidades na fórmula. O outro ensinava a **construir** a folha: uma grade com 100 ou 1.000 quadradinhos, ou uma árvore de contagens [@sedlmeier2001].

No primeiro estudo, em Chicago, todos começaram quase do zero. Logo depois do treino, a mediana de acertos foi de 60% com a fórmula, 75% com a grade e 90% com a árvore. Cinco semanas mais tarde, quem aprendeu a fórmula tinha caído para 20%. Quem aprendeu a desenhar não caiu [@sedlmeier2001, p. 387-389].

O treino da fórmula tinha começado com 20 pessoas e terminado com 10; a grade, de 14 para 7; a árvore, de 15 para 5. Com perdas assim, o resultado podia ser ilusão. Os autores repetiram o estudo em Berlim, com 56 estudantes e pagamento que fez todos voltarem. Entre quem não tinha promessa de bônus, o padrão se repetiu: a fórmula decaiu e a árvore ficou em 86% por cinco semanas [@sedlmeier2001, p. 390-392].

::: limite O que falta saber
As provas eram problemas escritos, e não decisões de trabalho. Os dois estudos são dos mesmos autores, que defendem as contagens. E cinco semanas é pouco perto de uma carreira.
:::

Um detalhe de Berlim merece uma pausa. O grupo da fórmula que podia ganhar um bônus **não** esqueceu. Os autores desconfiaram e procuraram essas pessoas. Das sete que encontraram, só uma disse ter guardado a fórmula do treino. As outras já a conheciam de um curso e pensaram nela antes do teste; algumas foram aos livros [@sedlmeier2001, p. 393-394]. O prêmio pagou um esforço que o treino, sozinho, não produziu.

Para um programa de letramento, a lição tem duas partes. Ensine o desenho da folha, e não a letra grega. E deixe a folha em branco colada ao alerta, para ninguém precisar lembrar.

## Ninguém pergunta o que o silêncio do alerta quer dizer
Há uma previsão que quase ninguém faz em voz alta: e a compra que **não** foi marcada? A resposta é boa notícia. O alerta deixou passar 1 fraude e cerca de 9.490 legítimas. Entre as não marcadas, a fraude é de 1 em 9.500, contra 1 em 1.000 no começo. O silêncio reduziu a chance quase dez vezes.

O mesmo alerta que erra 98 vezes em 100 quando toca acerta 9.999 vezes em 10.000 quando cala. Isso explica por que duas pessoas sérias discordam sobre ele. Marisa vive do lado em que ele toca. A diretoria vê, no total, que quase nada escapa. Cada uma descreve metade da folha.

A consequência prática é que o alerta serve melhor para **liberar** do que para acusar. Muitas triagens funcionam assim: o resultado negativo encerra o assunto, e o positivo abre outro exame. O erro é usar as duas respostas com a mesma confiança.

## Preveja a sua equipe antes de corrigi-la
::: experimento Quinze minutos, três folhas
Leve a folha do alerta a uma reunião. Dê a um terço das pessoas a versão com porcentagens, a outro terço a versão com contagens e ao terceiro a versão com contagens e um espaço escrito "desenhe os dois grupos". Peça um número, em silêncio e sem nome. Compare as três pilhas. Não anuncie quem errou: mostre a distribuição. Você saberá qual folha usar daqui em diante, e a equipe terá visto o próprio erro sem plateia.
:::

# rodar
## Melhorar a cobertura não ajuda Marisa; reduzir o engano ajuda
Augusto poderia ter proposto outra saída: comprar um alerta melhor. Melhor em quê? O programa calcula a folha de Célio para vários lugares e para quatro versões do alerta.

```python rodar
def acerto(casos, pega=0.90, falso=0.05, total=10_000):
    certos = casos * pega
    enganos = (total - casos) * falso
    return certos, enganos, 100 * certos / (certos + enganos)


print("casos  certos  enganos  de cada 100 alertas")
for casos in (10, 50, 100, 526, 1000, 2000):
    c, e, a = acerto(casos)
    print(f"{casos:5}{c:8.0f}{e:9.0f}{a:12.0f}")

print()
print("10 fraudes em 10.000, mudando o alerta:")
for nome, pega, falso in (
    ("como está", 0.90, 0.05),
    ("pega 100%", 1.00, 0.05),
    ("falso cai para 1%", 0.90, 0.01),
    ("falso cai para 0,1%", 0.90, 0.001),
):
    print(f"{nome:20}{acerto(10, pega, falso)[2]:4.0f}")
```

Leia a segunda tabela. Um alerta que pega **todas** as fraudes continua certo em 2 de cada 100 toques. Um alerta que pega as mesmas nove e reduz o engano de 5% para 0,1% chega a 47. Quando o evento é raro, quase toda a fila vem do grupo grande, e só o que acontece nele muda a fila. É o mesmo limite que Axelsson demonstrou para detectores de invasão [@axelsson2000], e que [aula:operarcusto] usa para avisos de recurso esquecido.

A primeira tabela traz um ponto notável: com 526 fraudes em 10.000, o alerta acerta metade. Esse ponto se calcula sem tentativa.

::: teorema O ponto em que o alerta passa a acertar mais do que erra
Com $0 < p < 1$ e $s > 0$, um alerta tem acerto acima de 50% exatamente quando $\dfrac{p}{1-p} > \dfrac{f}{s}$.
:::

::: demonstracao
O acerto é $\frac{ps}{ps + (1-p)f}$. Ele passa de $\frac12$ quando $2ps > ps + (1-p)f$, isto é, quando $ps > (1-p)f$. Dividir os dois lados por $(1-p)\,s$, que é positivo, dá a condição. Todos os passos valem nos dois sentidos.
:::

A condição está em Meehl e Rosen, na leitura de Westbury [@westbury2010, p. 4]. No banco, $f/s = 0{,}05/0{,}90 = 1/18$. O alerta acerta mais do que erra onde houver mais de uma fraude para cada 18 compras legítimas, ou 5,3%. Escreva esse número na ficha do alerta: "**não use sozinho onde a fraude for menor que 5%**". É a frase que o folheto deveria trazer.

```svg alt="Curva em S: com 0,1% de fraude o alerta acerta 2 em 100; com 5,3%, metade; com 10%, 67 em 100" legenda="Cada passo para a direita multiplica a fraude por dez. O alerta é o mesmo em toda a curva; só o lugar muda. A linha tracejada marca o ponto em que ele passa a acertar mais do que erra."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">De cada 100 alertas, quantos são fraude</text><path d="M50 40V220H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="42" y="225" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="42" y="135" font-size="15" fill="#a9b7c6" text-anchor="end">50</text><text x="42" y="45" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><path d="M50 130H384" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="5 5"/><path d="M50.0 219.7L58.3 219.6L66.5 219.5L74.7 219.4L83.0 219.2L91.2 219.0L99.5 218.7L107.8 218.4L116.0 218.0L124.2 217.5L132.5 216.8L140.8 216.0L149.0 215.0L157.2 213.7L165.5 212.2L173.8 210.3L182.0 207.9L190.3 205.0L198.5 201.5L206.8 197.3L215.0 192.3L223.2 186.4L231.5 179.5L239.8 171.7L248.0 163.0L256.2 153.4L264.5 143.1L272.8 132.3L281.0 121.4L289.2 110.5L297.5 100.0L305.8 90.1L314.0 81.0L322.2 72.8L330.5 65.6L338.8 59.3L347.0 53.9L355.2 49.4L363.5 45.7" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="132.5" cy="216.8" r="7" fill="#fb8b8b"/><text x="132.5" y="202.814" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">hoje: 2</text><circle cx="274.5" cy="130.0" r="7" fill="#facc15"/><text x="260.503" y="120" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">5,3%: metade</text><circle cx="297.5" cy="100.0" r="7" fill="#34d399"/><text x="283.5" y="94" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">67</text><text x="50" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">0,01%</text><text x="132.5" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">0,1%</text><text x="215" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">1%</text><text x="297.5" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">10%</text><text x="217" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">fraude entre as compras examinadas</text></svg>
```

## Um alerta útil pode "acertar" menos do que ninguém
Há um modo de medir em que o alerta do banco perde para um pedaço de papel. O papel diz "legítima" para toda compra e acerta 99,9%. O alerta acerta 95%: 9 fraudes marcadas e cerca de 9.490 legítimas liberadas, em 10.000.

::: teorema Quando o alerta vence o papel
Suponha $p < 1/2$. A fração total de acertos do alerta é maior que a de dizer "não" para todos exatamente quando o acerto do alerta passa de 50%.
:::

::: demonstracao
O papel acerta $1-p$. O alerta acerta $ps + (1-p)(1-f)$. A diferença, alerta menos papel, é $ps - (1-p)f$: ganhos nas fraudes marcadas, perdas nas legítimas marcadas. Ela é positiva quando $ps > (1-p)f$, a mesma condição do teorema anterior.
:::

Duas conclusões, e a segunda costuma faltar. A primeira: "95% de acerto" é uma frase sem conteúdo quando 99,9% dos casos são iguais. A segunda: perder para o papel **não** torna o alerta inútil. O papel nunca acha uma fraude. O total de acertos conta uma fraude perdida e um cliente incomodado como erros do mesmo tamanho, e ninguém no banco acha isso.

Foster Provost e Tom Fawcett transformam o papel em rotina: a regra que sempre responde a classe mais comum é a linha de base contra a qual um modelo deve ser comparado [@provost2013, p. 115, 205]. Cuidado com a palavra ao ler o livro: "taxa-base" é a parte dos casos em um trecho, como nesta aula, e o acerto dessa regra em outro [@provost2013, p. 115, 190]. Quando alguém trouxer "99% de acerto", pergunte quanto acertaria o modelo mais preguiçoso possível.

## Quanto uma fraude precisa valer para justificar o bloqueio
Dê nome aos danos. Seja $D$ o dano de uma fraude que passa e $C$ o dano de uma compra legítima bloqueada. Bloquear em todo alerta vale a pena quando o dano evitado supera o causado: $9D > 499{,}5\,C$, ou $D > 55{,}5\,C$.

Agora a sala discute uma pergunta que ela sabe responder. "Uma fraude média dói 56 vezes mais do que deixar alguém sem pagar no caixa?" Para uma transferência de alto valor, talvez. Para um remédio de 40 reais, não. A regra geral cabe em uma linha: **aja quando a chance de estar certo passar de $C/(C+D)$**.

::: limite O que a conta deixa de fora
Ela soma danos de pessoas diferentes como se fossem do mesmo bolso. O banco evita a fraude; o cliente perde o remédio. Uma soma positiva pode ser injusta. Use a conta para descobrir de quanto se fala, e não para encerrar a conversa.
:::

## Um alerta não precisa falar só sim ou não
Por trás do toque quase sempre há uma nota. Alguém escolheu o corte e jogou a nota fora. Suponha que, entre as marcadas, existam duas faixas, com números inventados que somam os da folha.

| Faixa | Pega das fraudes | Marca das legítimas | Fraudes | Legítimas | De cada 100, fraudes |
|---|---|---|---|---|---|
| Nota alta | 50% | 0,2% | 5 | 20 | 20 |
| Nota média | 40% | 4,8% | 4 | 480 | menos de 1 |
| As duas juntas | 90% | 5% | 9 | 500 | 2 |

O "2 em cada 100" era a média de dois mundos. Na nota alta, uma em cada cinco é fraude, e a fila tem 25 casos: cabe na manhã de Marisa. Na média, a fraude é tão rara que uma pergunta automática já é muito. A regra única, de bloquear ou de perguntar a todos, trata igual o que é diferente.

::: teorema Juntar faixas nunca cria informação
Chame de força de uma faixa a razão entre a fração das fraudes e a fração das legítimas que caem nela. A força das faixas juntas fica sempre entre a menor e a maior força das partes.
:::

::: demonstracao
Sejam $s_1, s_2$ as frações das fraudes e $f_1, f_2 > 0$ as das legítimas. A força conjunta é $\frac{s_1+s_2}{f_1+f_2} = \frac{f_1}{f_1+f_2}\cdot\frac{s_1}{f_1} + \frac{f_2}{f_1+f_2}\cdot\frac{s_2}{f_2}$. É uma média das duas forças, com pesos positivos que somam 1. Uma média fica entre os extremos.
:::

No exemplo, as forças são 250 e 8,3, e a conjunta é 18. Peça a nota ao fornecedor antes de pedir um alerta melhor. Muitas vezes o alerta melhor já existe, escondido atrás do corte. Como escolher o corte é assunto de [aula:limiar].

## O segundo olhar vale pelo que ele separa
O banco escolheu perguntar ao cliente. Por que isso funciona, se é "só mais um passo"? Escreva as chances como razão, na forma da regra de Bayes que [aula:probabilidade] apresenta: razão nova = razão antiga × força do sinal.

Antes de tudo: 10 fraudes para 9.990 legítimas. O alerta multiplica essa razão por $0{,}90/0{,}05 = 18$ e entrega 9 para 499,5. Suponha que 95 em cada 100 clientes honestos confirmem no celular, e que quem fraudou nunca consiga. São números inventados. "Não confirmou" multiplica a razão por $1/0{,}05 = 20$. Ficam 9 fraudes para 25 legítimas. A fila de Marisa cai de 509 para 34, e nela uma em cada quatro é fraude.

| Etapa | Fraudes | Legítimas | De cada 100, fraudes |
|---|---|---|---|
| Todas as compras | 10 | 9.990 | 0,1 |
| O alerta tocou | 9 | cerca de 500 | 1,8 |
| Não confirmou | 9 | cerca de 25 | 26 |

O passo barato fez mais do que qualquer troca de alerta da tabela anterior com o engano em 1%. E sobraram 25 pessoas honestas em cada 10.000. Sem sinal, sem bateria, sem o aplicativo. São as mesmas 25 toda semana? A próxima parte mostra por que essa pergunta decide se a conta vale.

## Refazer por grupo: duas cidades empatadas
Até 30 de janeiro de 2021, Manaus e Rio de Janeiro tinham quase a mesma mortalidade por Covid-19: 253,6 e 253,2 mortes por 100 mil habitantes. Gulnar Azevedo e Silva, Beatriz Jardim e Paulo Lotufo abriram o número por idade [@azevedo2021]. A versão preliminar do artigo traz a tabela completa [@azevedoprev2021, p. 13]. O programa refaz a conta com ela.

```python rodar
idades = ["0-9", "10-19", "20-29", "30-39", "40-49"]
idades += ["50-59", "60-69", "70-79", "80+"]
mortes = {
    "Manaus": [25, 19, 74, 245, 546, 889, 1457, 1342, 1032],
    "Rio": [30, 28, 153, 458, 1038, 1982, 3822, 4451, 5122],
}
gente = {
    "Manaus": [355277, 395462, 405722, 377118, 303661] + [197099, 115258, 49724, 20259],
    "Rio": [806837, 835964, 987608, 1054322, 966380] + [819557, 673903, 382978, 220266],
}


def taxa(cidade, pesos):
    soma = 0
    for m, g, p in zip(mortes[cidade], gente[cidade], pesos):
        soma += m / g * p
    return 100_000 * soma / sum(pesos)


print("idade    Manaus     Rio   (mortes por 100 mil)")
for i, faixa in enumerate(idades):
    a, b = (1e5 * mortes[c][i] / gente[c][i] for c in gente)
    print(f"{faixa:6}{a:9.0f}{b:8.0f}")
print()
print("total, com as idades de cada cidade:")
print({c: round(taxa(c, gente[c]), 1) for c in gente})
for ref in gente:
    print(f"as duas com as idades de {ref}:")
    print({c: round(taxa(c, gente[ref]), 1) for c in gente})
```

Em **todas** as nove faixas de idade, a mortalidade foi maior em Manaus. Acima de 50 anos, cerca do dobro. O empate do total nasceu da mistura: maiores de 60 anos eram 8,4% dos habitantes de Manaus e 18,9% dos do Rio [@azevedoprev2021, p. 6]. Uma cidade jovem com risco alto empatou com uma cidade velha com risco menor.

As duas últimas linhas fazem a **padronização direta**: aplicam às duas cidades as idades de uma só. Com qualquer das duas, Manaus fica com mais do dobro. O estudo usou uma terceira referência, a população do Brasil, e chegou a 412,5 contra 195,7.

```svg alt="Taxa bruta: Manaus 253,6 e Rio 253,2; com as mesmas idades: Manaus 412,5 e Rio 195,7" legenda="Em cima, cada cidade com as próprias idades. Embaixo, as duas com as idades do Brasil. Dados de Azevedo e Silva, Jardim e Lotufo, 2021."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Mortes por Covid-19 por 100 mil habitantes</text><text x="16" y="56" font-size="15" fill="#a9b7c6" text-anchor="start">taxa bruta: um empate</text><rect x="16" y="68" width="177.5" height="28" rx="4" fill="#facc15"/><text x="24" y="88" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">Manaus</text><text x="201.52" y="88" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">253,6</text><rect x="16" y="104" width="177.2" height="28" rx="4" fill="#6aaeff"/><text x="24" y="124" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">Rio</text><text x="201.24" y="124" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">253,2</text><text x="16" y="162" font-size="15" fill="#a9b7c6" text-anchor="start">com as mesmas idades (Brasil, 2020)</text><rect x="16" y="174" width="288.8" height="28" rx="4" fill="#facc15"/><text x="24" y="194" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">Manaus</text><text x="312.75" y="194" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">412,5</text><rect x="16" y="210" width="137.0" height="28" rx="4" fill="#6aaeff"/><text x="24" y="230" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">Rio</text><text x="160.99" y="230" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">195,7</text></svg>
```

Não houve inversão aqui, e por essa razão o exemplo é mais útil que o clássico. Ninguém se espanta com um empate. O número de Manaus já era terrível, e ainda assim **escondia** metade do problema. Entre outras capitais houve troca de ordem: o Rio aparecia bem acima de Porto Velho na taxa bruta, 253,2 contra 173,0, e bem abaixo na padronizada, 195,7 contra 304,8 [@azevedoprev2021, p. 12].

::: exemplo A livraria, padronizada
Dê às duas transportadoras a mesma mistura: metade perto, metade longe. A faz $0{,}5 \times 90 + 0{,}5 \times 60 = 75\%$. B faz $0{,}5 \times 85 + 0{,}5 \times 50 = 67{,}5\%$. Com a mistura que a livraria espera para o ano que vem, digamos 70% perto, A faz 81% e B, 74,5%. Esse último é o número do contrato: responde "o que cada uma faria com **o nosso** trabalho?".
:::

## A ficha do alerta, preenchida
O folheto trouxe dois números. Esta ficha traz os que faltaram e cabe em meia página. Os valores são do caso.

| Campo | Exemplo |
|---|---|
| O que conta como caso | Fraude confirmada por investigação, até 60 dias depois |
| Onde e quando foi medido | Compras on-line, março, 10.000 sorteadas |
| Frequência do caso | 10 em 10.000 |
| De cada 100 casos, marca | 90 |
| De cada 100 legítimos, marca | 5 |
| **De cada 100 alertas, são casos** | **2** |
| Não usar sozinho onde houver menos de | 1 caso para cada 18 legítimos |
| O que o toque autoriza | Perguntar ao cliente; nunca bloquear sem segunda prova |
| Quem foi marcado por engano liga para | (telefone, com horário) |
| Medir de novo em | Três meses, ou antes se mudar o público |

A linha em destaque é a única que quem atende o telefone precisa saber de cor. A penúltima é a que a pessoa do balcão da farmácia procurou e não encontrou.

# linhas
## Primeira linha: de onde vem o "10 em 10.000"?
A folha começa com a frequência já sabida. Na vida, ela é a linha mais incerta. Há quatro caminhos, e cada um erra de um jeito.

| Caminho | Como erra | Para que lado |
|---|---|---|
| Contar as fraudes confirmadas | Só vê o que alguém procurou ou contestou | Para baixo |
| Sortear casos e investigar todos | Poucos positivos na amostra | Para qualquer lado |
| Usar o número de outro lugar | Outro público, outra definição | Desconhecido |
| Deduzir do volume de alertas | Depende de saber $f$ com precisão | Pode errar muito |

O último atrai, porque o volume de alertas é grátis. Se o alerta marca uma fração $a$ das compras, então $a = ps + (1-p)f$. Isole $p$:

$$ p = \frac{a - f}{s - f}, \qquad s \neq f $$

É a correção que Walter Rogan e Beth Gladen publicaram em 1978, com o aviso de que a frequência de testes positivos é uma estimativa ruim da frequência da doença [@rogan1978]. No banco, $a = 5{,}085\%$. Com $f = 5\%$ exatos, sai $p = 0{,}1\%$, o valor certo. Agora suponha que o engano verdadeiro seja 4,5%, e não 5%. A mesma conta dá 0,68%, quase sete vezes mais fraude. **Meio ponto de dúvida no alarme falso vira uma multidão de fraudes imaginárias.** Quando o evento é raro, o volume de alertas mede o alarme falso, e quase nada além dele.

Por essa razão, separe um pedaço pequeno do trabalho da equipe para casos **sorteados**, inclusive entre as compras que o alerta deixou passar. É a única fonte que não depende do próprio alerta. Custa caro e parece desperdício, já que quase tudo será normal. É o preço de saber a primeira linha.

## Segunda linha: qual é o grupo desta pessoa?
"Em geral, 1 em 1.000." E entre compras on-line? À noite? De um valor dez vezes acima do costume? Cada recorte tem a sua taxa-base, e a mesma compra pertence a todos. Escolher o recorte é escolher a resposta.

Duas forças puxam em sentidos opostos. O grupo mais específico parece mais justo com o caso. Só que ele tem menos dados, e a taxa balança. No extremo, "compras desta pessoa, nesta loja, a esta hora" tem um caso e nenhuma frequência.

O estatístico Philip Dawid pôs o critério em um parecer a um tribunal: se uma taxa é relevante, ela deve ser ajustada, tanto quanto possível, a **todas** as características do caso, e não às três que um estudo escolheu. E escolher as características olhando os mesmos dados que darão a taxa exagera a precisão dela [@dawid, par. 7 a 10].

Uma regra de trabalho, desta aula: use o recorte mais estreito que (1) tenha casos suficientes para a taxa não dobrar de um mês para outro, (2) tenha sido escolhido **antes** de ver o resultado e (3) possa ser explicado à pessoa afetada sem constrangimento. A terceira condição elimina recortes que acertam por caminhos que ninguém defenderia em voz alta, como o bairro de moradia.

## Terceira e quarta linhas: 90 e 5 não são propriedades do alerta
A solução do exercício "Agora você" termina com uma ressalva: a conta supõe que 90% e 5% continuam iguais no outro conjunto. A pesquisa mostra que essa suposição costuma falhar.

Mariska Leeflang e colegas examinaram 23 metanálises de testes diagnósticos, com 416 estudos. Dentro de uma mesma revisão, entre o lugar com menos doença e o lugar com mais, a sensibilidade ou a especificidade mudou de 0 a 40 pontos percentuais. A mudança foi estatisticamente clara em 8 das 23 [@leeflang2013]. Dez anos depois, Hassan Murad e colegas repetiram a pergunta com 6.909 estudos de 552 metanálises. Onde havia mais doença, o teste pegava mais doentes **e** marcava mais gente sadia. Entre o quarto de estudos com menos doença e o quarto com mais, a razão entre pegar e perder um doente foi multiplicada por 1,47, com intervalo de 95% de 1,37 a 1,58. A razão entre liberar e marcar um sadio foi multiplicada por 0,47, de 0,44 a 0,51 [@murad2023].

A definição de $s$ e $f$ não menciona $p$. Por que eles andam juntos? Os autores apontam o **espectro**: lugares com muita doença costumam receber casos mais graves, que qualquer teste vê, e pessoas sadias com sintomas parecidos, que qualquer teste confunde [@murad2023]. A frequência não causa a mudança. As duas têm a mesma origem, que é o tipo de gente que chega ali.

Leve isso ao banco. O segundo uso do alerta foi em compras **já suspeitas por outro motivo**. As fraudes desse conjunto talvez sejam as mais gritantes. E as legítimas são as estranhas: a viagem, o presente caro, o pneu de madrugada. São justamente as que o alerta marca. Para ver o tamanho do efeito, aplique ao alerta as duas razões do estudo. É uma ilustração, porque nada garante que fraude se comporte como doença. A cobertura iria de 90% para 93%. O alarme falso iria de 5% para 10%. Em vez de 67 acertos em cada 100 alertas, seriam 51.

::: definicao Validade local
O par $(s, f)$ de um alerta pertence ao conjunto em que foi medido. Mudou o público, o canal, a época ou o filtro anterior, o par é uma **suposição** até ser medido de novo.
:::

## A palavra que falta na folha: "independente"
O alerta tocou duas vezes para o mesmo cliente. A prova dobrou?

Se os dois toques fossem independentes, sim. Entre 9.990 legítimas, só $0{,}05 \times 0{,}05 = 0{,}25\%$ seriam marcadas duas vezes, umas 25. As fraudes marcadas duas vezes seriam 8,1 em 10. O acerto saltaria para 24 em cada 100.

Agora suponha que 4% dos clientes legítimos sejam **sempre** marcados: quem viaja toda semana, quem compra para uma equipe, quem tem um padrão que a regra estranha. Os outros são marcados ao acaso, em proporção que mantém os 5% no total. Contas feitas, cerca de 401 legítimas são marcadas duas vezes, e não 25. O acerto do segundo toque é 2 em cada 100. **O mesmo de antes.** O segundo alerta não trouxe nada, porque perguntou a mesma coisa à mesma pessoa.

::: teorema Repetir a pergunta não substitui uma pergunta nova
Seja $f_2$ a fração de casos legítimos marcados nas duas vezes. Então $f_2 \ge f^2$ sempre que a chance de ser marcado varia de pessoa para pessoa e os toques são independentes **dadas** as características de cada uma. A igualdade só ocorre se todas tiverem a mesma chance.
:::

::: demonstracao
Seja $X$ a chance de uma pessoa legítima, sorteada, ser marcada em um toque. Então $f = E[X]$ e, pela independência dentro de cada pessoa, $f_2 = E[X^2]$. A variância $E[X^2] - E[X]^2$ nunca é negativa, logo $f_2 \ge f^2$. Ela é zero só quando $X$ é constante.
:::

A confirmação no celular funciona porque pergunta **outra coisa**. Um segundo modelo treinado com os mesmos dados pergunta quase a mesma. Antes de somar provas, pergunte: "se a primeira errou com esta pessoa, a segunda tem motivo próprio para acertar?".

## A mistura que você escolhe muda o tamanho e, às vezes, a ordem
Refazer por grupo pede uma mistura comum. Qual? Quando um lado ganha em todos os grupos, a escolha não muda o vencedor.

::: teorema Mesmos pesos preservam quem ganha em tudo
Se $a_g \ge b_g$ em todo grupo, com $a_g > b_g$ em ao menos um grupo de peso positivo, então $\sum w_g a_g > \sum w_g b_g$ para os mesmos pesos $w_g \ge 0$.
:::

::: demonstracao
A diferença das somas é $\sum w_g (a_g - b_g)$. Nenhuma parcela é negativa, e ao menos uma é positiva.
:::

Quando não há vencedor em tudo, a mistura decide. Suponha uma terceira transportadora, C, com 95% perto e 45% longe. Contra A, que faz 90% e 60%, C ganha perto por 5 pontos e perde longe por 15. Com $w$ de entregas perto, a vantagem de C é $5w - 15(1-w)$, positiva só se $w > 0{,}75$. Quem entrega 80% perto deve contratar C. Quem entrega metade, A. **As duas respostas estão certas**, e publicar uma delas sem dizer o $w$ engana metade dos leitores.

Por essa razão, um número padronizado sempre carrega o nome da referência: "com a população do Brasil de 2020", "com a nossa mistura prevista". Sem a referência, ele não significa nada. E ele não é a mortalidade de lugar nenhum: é a resposta a uma pergunta imaginária. Para planejar leitos, use a taxa bruta. Para comparar o risco, a padronizada.

## O alerta melhorou em cada canal e piorou no total
Agora as duas metades da aula se encontram no mesmo número. Em abril, Célio ajusta o alerta. No site, o acerto sobe de 15 para 16 em cada 100. No aplicativo, sobe de 2 para 3. O relatório mensal mostra que o acerto geral **caiu**, de 12,4 para 5,6. A diretoria pergunta o que ele estragou.

| | Site: certos de alertas | Aplicativo: certos de alertas | Total |
|---|---|---|---|
| Março | 60 de 400 (15%) | 2 de 100 (2%) | 62 de 500 (12,4%) |
| Abril | 16 de 100 (16%) | 12 de 400 (3%) | 28 de 500 (5,6%) |

Ele não estragou nada. As compras migraram para o aplicativo, onde a fraude é mais rara. O acerto de um alerta é uma média ponderada pelos canais, e cada canal carrega a sua taxa-base. Quando a mistura anda, o acerto anda com ela, e um painel de uma linha só acusa quem trabalhou direito.

O conserto é o de sempre: mostre por canal, com contagens, e padronize se precisar de um número único. Com metade dos alertas em cada canal, março teria 8,5% e abril, 9,5%. Os números são inventados, e a situação é comum toda vez que um produto muda de lugar.

Vale também o contrário. Um alerta pode "melhorar" sem que ninguém o tenha tocado, porque a fraude aumentou. Em mês de golpe novo, o acerto sobe, o fornecedor comemora, e o banco está pior. **Não premie nem puna ninguém pelo acerto do alerta sem olhar a taxa-base do mês.**

## A direção mudou, e a certeza não veio junto
A primeira passada concluiu que a transportadora A é melhor nos dois casos. Olhe os tamanhos: 40 entregas em um dos grupos de cada lado. Quanto disso é acaso?

Com a aproximação normal para a diferença de duas proporções, os intervalos de 95% ficam assim:

| Comparação | A menos B | Intervalo de 95% |
|---|---|---|
| Total | −12 pontos | de −21 a −3 |
| Perto | +5 | de −6 a +16 |
| Longe | +10 | de −7 a +27 |
| Padronizado, meio a meio | +7,5 | de −3 a +18 |

Há uma ironia aqui. O total, que responde à pergunta errada, é o único com aparência de certeza. As comparações certas ainda aceitam um empate. Dividir em grupos corrige o viés e paga com precisão, porque cada pedaço tem menos casos.

O que a livraria deve fazer? Desistir da frase "ficamos com a B" está justificado: o motivo dela desapareceu. Afirmar "A é melhor" ainda não. O próximo passo é barato: por dois meses, sorteie qual transportadora recebe cada encomenda, dentro de perto e dentro de longe. O sorteio iguala as misturas sem conta nenhuma e responde também às diferenças que ninguém anotou.

# quebre
## Um tribunal ouviu "1 em 73 milhões"
Na Inglaterra, no fim dos anos 1990, uma mãe foi julgada pela morte de dois filhos bebês. Um médico, como perito, disse que a chance de duas mortes súbitas naturais em uma família como aquela era de 1 em 73 milhões. Ela foi condenada, e a primeira apelação manteve a condenação. Em janeiro de 2002, o presidente da Real Sociedade de Estatística escreveu ao Lord Chancellor, o ministro responsável pelos tribunais, para dizer que a conta era inválida [@rss2002].

O caso reúne os três erros desta aula em uma frase.

**Independência inventada.** O número veio de elevar ao quadrado uma taxa de 1 em 8.543. Isso só vale se a segunda morte não tiver relação com a primeira. Irmãos dividem genes, casa e hábitos. A carta diz que há fortes razões para supor que a premissa é falsa [@rss2002, p. 1]. É o caso dos clientes sempre marcados, com vidas no lugar de compras.

**Grupo escolhido depois.** As características que definiam "uma família como aquela" foram tiradas dos mesmos dados que deram a taxa [@rss2002, p. 1].

**Denominador trocado.** Parte da imprensa leu o número como a chance de as mortes terem sido acidentais. O nome disso é **falácia do promotor**: usar a raridade do que se viu, supondo inocência, como se fosse a chance de inocência. A carta lembra o que faltou: duas mortes naturais são muito raras, e dois assassinatos na mesma família também são. O que importa é a comparação entre as duas raridades [@rss2002, p. 1].

O parecer de Dawid à defesa mostra o absurdo com a mesma receita. Em 1996, 14 bebês foram classificados como assassinados no primeiro ano de vida, entre 649.489 nascidos vivos. Eleve ao quadrado, como fez o perito, e a chance de duas mortes por assassinato sai 1 em 2,15 bilhões [@dawid, par. 16]. Pela lógica do tribunal, o assassinato estaria "excluído" com mais força ainda. Refizemos a conta: ela fecha com 14, embora uma linha do parecer traga 4 por engano de digitação.

A saída dele são contagens. Com números declarados como **ilustração**, imagine 150 milhões de famílias iguais: 30 teriam duas mortes naturais e 10, dois assassinatos. Sem outra prova, das 40 famílias, três em cada quatro são inocentes. As provas médicas entram depois, multiplicando essa razão [@dawid, par. 18 a 21].

::: limite O que esta seção não diz
Ela trata da estatística do julgamento, e não de como as crianças morreram. A mãe foi libertada em nova apelação, em 2003 [@fenton2016]. Norman Fenton e colegas fazem uma ressalva a quem expôs os erros: comparar só duas explicações, mortes naturais ou assassinatos, também simplifica, porque elas não esgotam o que pode ter acontecido [@fenton2016]. Aplicar estas contas a um processo real é trabalho de perícia e de advogado.
:::

## O erro oposto também existe
William Thompson e Edward Schumann deram nome, em 1987, ao erro do promotor e ao seu espelho, a **falácia do advogado de defesa**. Ela soa assim: "o tipo de sangue da cena existe em 1% das pessoas; em uma cidade de um milhão, são 10 mil suspeitos; logo, a prova não vale nada". O engano é jogar fora as outras provas. Antes do exame, o réu era um entre os poucos com motivo e oportunidade, e não um entre um milhão. A prova multiplicou essa chance por cem.

Em dois experimentos com estudantes, a maioria deixou passar o erro em pelo menos um dos dois argumentos. O formato virou o lado: probabilidades condicionais favoreceram a acusação; porcentagens de incidência, a defesa [@thompson1987].

O espelho aparece em empresa como desculpa. "98% dos alertas são falsos, então vamos ignorar todos." Um alerta de 2% multiplicou a suspeita por 18. É pouco para bloquear. É suficiente para fazer uma pergunta barata.

## Dois números verdadeiros sobre a mesma câmera
A polícia de Londres publicou um relatório sobre reconhecimento facial ao vivo, de setembro de 2024 a setembro de 2025. As câmeras examinaram 3.147.436 rostos, deram 2.077 alertas, e 10 foram falsos. A corporação divulgou uma taxa de falha de 0,0003%, que divide 10 por todos os rostos. A reportagem que lemos fez a outra divisão: 10 por 2.077, ou 0,48% dos alertas [@register2025].

Os dois números estão certos, e respondem a duas pessoas. Quem passa pela rua quer o primeiro: "qual a chance de a câmera me acusar à toa?". Quem está parado ao lado do policial quer o segundo: "agora que ela tocou, qual a chance de ser engano?". A distância entre eles é de mais de mil e quinhentas vezes.

Compare com os testes anteriores da mesma polícia. Dois pesquisadores da Universidade de Essex acompanharam seis operações entre 2018 e 2019 e contaram 42 correspondências, das quais puderam confirmar 8 [@register2019]. É 19%, contra mais de 99% agora. A tecnologia mudou, os limites mudaram, e o modo de contar também. Dá para dizer uma coisa com a conta desta aula. Houve cerca de 6,6 alertas confirmados a cada 10 mil rostos. Com uma base dessas, um alarme falso de 5% daria uns 157 mil enganos em um ano. O que tornou o uso possível foi derrubar o alarme falso, como previa a teoria.

Três perguntas continuam sem resposta nessas divisões. **Quantos procurados passaram sem alerta?** Nenhum dos dois números diz. **O engano cai igualmente sobre todos?** Dos 10 alertas falsos, 8 foram com pessoas negras; a polícia diz que a diferença não é estatisticamente significativa [@register2025]. Com dez casos, quase nada seria: a amostra é pequena demais para acusar e pequena demais para tranquilizar. **Vale a pena vigiar três milhões de rostos?** Essa não é uma pergunta de taxa-base. No Brasil, uma dissertação sobre o projeto da Bahia concluiu que a política é útil e registrou, ao mesmo tempo, a falta de regra específica e o desrespeito à privacidade e à proteção de dados [@santosfilho2024].

## Examinar todo mundo parece cuidado e fabrica suspeitos
Some dinheiro do caixa de uma rede de lojas. Alguém sugere passar os 1.000 empregados por um teste de honestidade "com 90% de precisão". Suponha que 10 tenham culpa. O teste aponta 9 deles e também 99 dos outros 990. De cada 100 apontados, 92 são inocentes, com nome, colegas e currículo.

O alerta não é novo. Bar-Hillel já citava, em 1977, críticas ao uso do polígrafo sobre o quadro inteiro de uma empresa, em que só uma fração teria culpa, e à detenção de pessoas "perigosas", já que violência é rara e a maioria dos detidos seria inofensiva [@barhillel1977, p. 1-3].

O que muda o resultado não é um teste melhor. É a ordem do trabalho. Uma investigação que começa pelo fato, qual caixa, que dia, quem tinha acesso, chega a cinco pessoas. Aí a taxa-base é de uma em cinco, e uma prova modesta ajuda. Quem começa testando todos escolhe a pior taxa-base possível e espalha a suspeita pelo caminho. Antes de qualquer teste em pessoas, fale com o jurídico e com o RH: há limites de lei e de respeito que esta conta não enxerga.

A regra vale para o alerta do banco, para a revista de bagagem e para o programa que procura vazamento em todos os e-mails: **estreite primeiro, teste depois**.

## A raridade cansa quem olha
A conta de Marisa supõe que ela examina o centésimo alerta com a atenção do primeiro. Jeremy Wolfe, Todd Horowitz e Naomi Kenner testaram buscas visuais parecidas com as de raio X de bagagem. Quando o alvo quase nunca aparece, as pessoas passam a não vê-lo **quando ele aparece** [@wolfe2005].

Isso cria uma segunda perda, que a fórmula não tem. O alerta com engano alto faz Marisa encontrar uma fraude a cada 57 ligações. Depois de semanas assim, ela liga mais depressa, aceita a primeira explicação e deixa passar a nona fraude. O acerto do **sistema** cai abaixo do acerto do alerta. A inferência para a investigação de fraude é nossa; o experimento foi com imagens.

E a máquina pode reforçar o descuido humano. Nick von Felten e colegas deram a 46 pessoas um apoio de inteligência artificial para classificar doenças, treinado com dados equilibrados ou desequilibrados. Com o modelo desequilibrado, as pessoas calibraram pior a confiança, e o viés do modelo e o descaso humano com a frequência se somaram [@vonfelten2026]. É um estudo pequeno, em versão preliminar.

Três medidas que não dependem de força de vontade: limitar a fila por dia, misturar casos sorteados cujo resultado já se conhece para medir a atenção, e devolver a Marisa, toda semana, quantas fraudes a fila tinha e quantas ela achou.

## O alerta que fabrica a própria prova
O banco mede os 90% com as fraudes que **conhece**. Conhece as que alguém contestou e as que o próprio alerta apontou. Uma fraude que o alerta não vê e o cliente não percebe não entra em conta nenhuma, e a cobertura sai alta demais.

O ciclo piora quando o modelo é treinado outra vez com esses casos. Ele aprende a reconhecer as fraudes que já reconhecia. Uma dissertação da USP com transações reais de uma loja on-line brasileira lista três dificuldades desse trabalho: a fraude muda de comportamento, os casos são desequilibrados e a confirmação demora a chegar. Nela, atualizar o modelo toda semana reduziu em até 30% o gasto com contestação [@cristovao2023]. A atualização ajuda contra a mudança. Não ajuda contra o que nunca foi visto. Para isso, só o sorteio.

## O mesmo exame, com outro peso conforme a idade
Renata Santos e colegas, com dados do Sistema Único de Saúde de 2017 a 2019, estimaram quantas mulheres recebem um alarme falso na mamografia de rastreamento: 8,18 em cada 100 entre 40 e 49 anos, e 6,06 em cada 100 entre 50 e 69. Das 10.671 que chegaram ao exame do tecido, 46,2% tinham resultado benigno, e a proporção era maior entre as mais novas [@santos2023].

É a aula inteira em um caso. O exame é o mesmo. Entre as mais novas, a doença é mais rara **e** o engano é mais comum: os dois ingredientes pioram juntos, como a parte "Linha a linha" previa. Uma mulher de 42 anos e uma de 62 com o mesmo laudo não receberam a mesma notícia.

Repare no que o estudo não diz. Ele estima enganos; não diz se rastrear salva mais do que prejudica em cada idade. Essa balança tem outros pratos, inclusive vidas. Decisão de exame é entre a pessoa e quem cuida dela. O que esta aula dá é a pergunta para levar à consulta: "de cada 100 mulheres da minha idade com este resultado, quantas têm a doença?".

## Justiça igual para grupos diferentes tem um limite aritmético
Um banco atende dois grupos. No primeiro, a inadimplência é de 10%; no segundo, de 30%. Alguém pede três garantias ao modelo que marca "risco alto": que a marca signifique a mesma chance nos dois grupos, que os bons pagadores sejam marcados por engano na mesma proporção e que os maus escapem na mesma proporção.

::: teorema Três igualdades não cabem juntas
Suponha dois grupos com taxas-base diferentes, entre 0 e 1, e um alerta que não é perfeito, com acerto $v$ entre 0 e 1. Se $v$ e a cobertura $s > 0$ são iguais nos dois grupos, o alarme falso é diferente.
:::

::: demonstracao
De $v = \frac{ps}{ps + (1-p)f}$ sai $f = \frac{p}{1-p} \cdot \frac{1-v}{v} \cdot s$. Com $v$ e $s$ iguais, os dois últimos fatores são iguais e positivos. O primeiro cresce com $p$. Taxas-base diferentes dão $f$ diferentes.
:::

A relação é de Alexandra Chouldechova, no estudo de instrumentos que preveem reincidência criminal [@chouldechova2017, eq. 2.6]. No exemplo, com $v = 0{,}5$ e $s = 0{,}6$ nos dois grupos, os bons pagadores do primeiro são marcados por engano em 6,7% dos casos, e os do segundo, em 25,7%.

O teorema não absolve ninguém. Ele diz que, com taxas diferentes, é preciso **escolher** qual igualdade manter e assumir quem paga pela outra. E deixa intocada a pergunta anterior: por que as taxas são diferentes, e quem mediu? Os critérios e seus defensores ficam em [aula:justica].

## Quem ganha com o denominador errado
Até aqui, o erro pareceu distração. Às vezes ele tem dono. Esta seção é leitura da aula, e não resultado de estudo.

**Quem vende** mostra a cobertura porque ela é a mesma em qualquer cliente e fica bonita no folheto. O acerto depende do cliente, exige medir e sai pequeno. Um folheto com "2 em cada 100" venderia menos, mesmo sendo o mais honesto.

**Quem comprou** defende a compra. Admitir que 98 em cada 100 toques são engano soa como admitir que se comprou mal, embora não seja isso.

**Quem é medido** pela fraude que passou, e nunca pelo cliente bloqueado, vai preferir bloquear. O dano do bloqueio errado cai em alguém que não está na reunião e que raramente reclama por escrito.

**Quem paga** é quem foi marcado, e paga mais quem tem menos caminhos: só um cartão, pouco crédito no celular, medo de discutir com o banco.

A correção também é de desenho. Ponha no mesmo relatório, com o mesmo tamanho de letra, as fraudes evitadas e os clientes incomodados. Convide para a reunião quem atende a reclamação. E, no contrato com o fornecedor, troque a promessa de cobertura por três: a cobertura **medida aqui**, o alarme falso **medido aqui** e o direito de testar com dados sorteados. As cláusulas estão em [aula:clausulas]; o teste antes de assinar, em [aula:duedil].

## Pesquisa e teste A/B também são alertas
"Resultado significativo" é um alerta que toca em 5% das vezes em que não há nada. John Ioannidis fez a conta em 2005. O acerto de uma descoberta depende de quantas das ideias testadas são verdadeiras [@ioannidis2005].

Traga para o seu time de produto. De cada 100 mudanças testadas, 10 funcionam mesmo. O teste acha 80% das que funcionam e se engana em 5% das outras. São 8 acertos e 4,5 enganos: 64% das "vitórias" são reais. Se só 1 em 100 ideias funciona, o acerto cai para 14%. O artigo é um modelo com premissas, e não uma medição de quantos estudos estão errados. O título dele promete mais do que o cálculo entrega. O uso seguro é o do seu time: quanto mais ideias fracas passarem pelo teste, menos vale cada vitória.

## A regra de Bayes pode virar outro folheto
Depois desta aula, é tentador responder a tudo com a fórmula. Três cuidados.

**Números inventados com cara de precisos.** "Digamos que a taxa-base seja 1%" pode decidir a conclusão inteira. Se ninguém a mediu, mostre o resultado com 0,1%, 1% e 10%, e diga em qual a decisão muda.

**Taxa-base como sentença.** "Neste bairro a fraude é maior, logo este cliente é suspeito" usa uma frequência verdadeira para tratar uma pessoa pelo que os vizinhos fizeram. A conta diz o que é provável. Não diz o que é justo cobrar de quem não fez nada.

**A conta no lugar do caminho de volta.** Na lei brasileira, a pessoa pode pedir a revisão de decisões tomadas **unicamente** por tratamento automatizado de dados pessoais que afetem seus interesses, inclusive as de perfil de consumo e de crédito [@lgpd, art. 20]. Bloquear em todo alerta, sem ninguém olhar, pode cair aí. Se cai mesmo, é com o jurídico. O caminho da pessoa está em [aula:revisaohumana].

# agora
## Exercícios, da divisão à demonstração
::: exercicio 1. Conserte três frases
Cada frase abaixo troca ou cala um denominador. Reescreva com contagens e diga a quem a frase corrigida serve. (a) "O exame acerta 97%." (b) "Só 0,1% das bagagens dá problema." (c) "Oito em cada dez reprovados faltaram às aulas; faltar reprova."
:::

::: solucao
(a) Falta dizer 97% de quê: dos doentes, dos sadios, de todos? Uma versão completa: "de 100 doentes, o exame marca 97; de 1.000 sadios, marca 30 por engano; aqui, 5 em cada 1.000 pessoas têm a doença". Serve a quem recebe o resultado.

(b) Falta a definição de problema e a unidade. "Em 10.000 malas examinadas, 10 foram abertas e 1 tinha item proibido." Serve a quem dimensiona a equipe.

(c) A frase dá faltosos **entre** os reprovados. Para falar do risco de faltar, é preciso o contrário: reprovados entre os faltosos e entre os assíduos. "Dos 40 que faltaram, 8 reprovaram; dos 160 assíduos, 2." Os números são inventados e batem com a frase original: 8 em 10 reprovados. Nem assim a causa está provada; veja [aula:causa].
:::

::: exercicio 2. A câmera da fábrica
Uma câmera examina 20.000 peças por dia. Quarenta têm trinca. Ela pega 95% das trincadas e rejeita por engano 1% das boas. De cada 100 rejeitadas, quantas têm trinca? A partir de que frequência de trinca a câmera acerta mais do que erra?
:::

::: solucao
São 38 trincadas rejeitadas e 1% de 19.960, cerca de 200 boas. $38/238 \approx 16\%$: de cada 100 rejeitadas, 16 têm trinca. O ponto de equilíbrio é $p/(1-p) = 0{,}01/0{,}95$, ou $p \approx 1{,}04\%$. Hoje a trinca atinge 0,2%. A câmera serve para separar peças para um segundo exame, e não para jogar peças fora.
:::

::: exercicio 3. Duas clínicas
A meta é atender em até 30 minutos. A clínica X cumpriu em 45 de 50 urgências e em 120 de 250 consultas de rotina. A clínica Y cumpriu em 170 de 200 urgências e em 40 de 100 de rotina. Calcule os totais, refaça por grupo e padronize para uma cidade em que um terço dos atendimentos é urgência.
:::

::: solucao
Totais: X, 165 de 300, 55%; Y, 210 de 300, 70%. Por grupo: urgência, 90% contra 85%; rotina, 48% contra 40%. X ganha nos dois. Padronizado: X faz $(90 + 2 \times 48)/3 = 62\%$; Y, $(85 + 2 \times 40)/3 = 55\%$. O total premiava Y por receber mais urgências, que as duas atendem depressa. Antes de concluir que X trabalha melhor, pergunte se "urgência" quer dizer a mesma coisa nas duas portas.
:::

::: exercicio 4. Quanto de fraude há aqui?
Um alerta marca 3% das notas fiscais. A cobertura é de 80%. O alarme falso está "entre 2% e 2,9%", segundo quem o mantém. Estime a fração de notas com fraude e diga o que você relataria.
:::

::: solucao
Com $f = 2\%$: $p = 0{,}010/0{,}780 \approx 1{,}3\%$. Com $f = 2{,}9\%$: $p = 0{,}001/0{,}771 \approx 0{,}13\%$. Dez vezes de diferença. O relato honesto: "o volume de alertas é compatível com uma fraude em 77 notas e com uma em 770. Para saber, precisamos investigar uma amostra sorteada". Dar o ponto médio seria inventar.
:::

::: exercicio 5. Duas provas ou uma?
Em um conjunto com 1% de casos, o sinal A tem cobertura de 90% e alarme falso de 5%. O sinal B tem os mesmos números. Os dois tocaram. Calcule o acerto (a) se os erros são independentes; (b) se B sempre repete A. Que dado você pediria para saber em qual mundo está?
:::

::: solucao
Cada sinal multiplica a razão por 18. A razão inicial é 1/99. (a) $\frac{1}{99} \times 18 \times 18 \approx 3{,}27$, ou 77%. (b) B não acrescenta nada: $\frac{18}{99}$, ou 15%. O dado: entre casos **sabidamente legítimos** marcados por A, que fração B também marca? Perto de 5%, mundo (a). Perto de 100%, mundo (b). Faça a mesma pergunta entre os casos verdadeiros.
:::

::: exercicio 6. Demonstre: a raridade vence qualquer cobertura
Fixe $f > 0$. Mostre que, quando $p$ tende a zero, o acerto do alerta tende a zero, por melhor que seja $s$. Depois mostre que, para manter o acerto em ao menos metade, $f$ não pode passar de $\frac{p}{1-p}$.
:::

::: solucao
O acerto é $\frac{ps}{ps + (1-p)f}$. Como $s \le 1$, o numerador não passa de $p$. O denominador é pelo menos $(1-p)f$. Logo o acerto não passa de $\frac{p}{(1-p)f}$, que tende a zero com $p$, porque $f$ está fixo.

Para acerto de ao menos metade, $ps \ge (1-p)f$, ou $f \le \frac{p}{1-p}\,s \le \frac{p}{1-p}$. Com 1 fraude em 1.000, o alarme falso precisa ficar em até cerca de 0,1%, ainda que a cobertura seja perfeita. Esse limite vale antes de comprar qualquer alerta.
:::

::: exercicio 7. Demonstre: que misturas fazem B parecer melhor
Na livraria, A faz 90% perto e 60% longe; B, 85% e 50%. Seja $u$ a fração de entregas perto de A e $v$ a de B. Para que pares $(u, v)$ o total de B supera o de A? Existe um $u$ a partir do qual B nunca supera?
:::

::: solucao
O total de A é $60 + 30u$. O de B é $50 + 35v$. B supera quando $35v > 10 + 30u$, ou $v > \frac{10 + 30u}{35}$. No caso, $u = 0{,}2$ dá $v > 0{,}457$, e B tinha $0{,}8$. Como $v \le 1$, é preciso $10 + 30u < 35$, isto é, $u < \frac{5}{6}$. Se A receber cinco sextos ou mais de entregas perto, B não a supera com mistura nenhuma. A inversão depende das **duas** misturas, e não só da de quem parece pior.
:::

## Um caso de qualificação: o detector de texto da universidade
O caso é inventado. A Universidade Horizonte comprou um programa que marca trabalhos "provavelmente escritos por inteligência artificial". No primeiro semestre, 4.000 trabalhos passaram por ele e 620 foram marcados. A reitoria redigiu a regra: "trabalho marcado recebe nota zero". Você recebe a pasta na véspera.

**Do fornecedor.** "Detecta 88% dos textos gerados por máquina, com apenas 2% de falso positivo", medidos em 500 redações de cada tipo, escolhidas por ele.

**Da biblioteca.** Uma bibliotecária passou no programa 200 trabalhos de 2015, anteriores a essas ferramentas. Dezoito foram marcados.

**De uma pesquisa anônima.** Dez por cento dos estudantes disseram ter entregado ao menos um trabalho escrito em maior parte por máquina.

**Da coordenação.** "É muito mais. Uns 40%."

**Da reitoria.** "O campus Norte tem 17,5% de marcados, e o Sul, 13,5%. O Norte tem um problema de honestidade."

| | Relatórios técnicos | Ensaios |
|---|---|---|
| Norte | 308 marcados de 1.400 | 42 marcados de 600 |
| Sul | 150 marcados de 600 | 120 marcados de 1.400 |

Escreva um parecer de duas páginas: o que os números permitem dizer, o que a regra faria, o que você recomenda e o que falta medir.

::: solucao Uma resposta defensável, comentada
**O alarme falso daqui não é o do folheto.** Dezoito em 200 são 9%, e não 2%. A amostra é pequena: o intervalo de 95% vai de cerca de 6% a 14%. Ele não encosta em 2%. A razão provável é o espectro: o fornecedor escolheu os textos dele.

**Quantos marcados usaram máquina?** O volume de marcados é 15,5%. Com $f = 9\%$ e $s = 88\%$, a frequência estimada é $(0{,}155 - 0{,}09)/(0{,}88 - 0{,}09) \approx 8\%$. É coerente com os 10% da pesquisa anônima, embora ela conte estudantes, e o programa, trabalhos. O acerto seria $0{,}082 \times 0{,}88 / 0{,}155 \approx 47\%$. Dos 620, uns 330 seriam de quem escreveu o próprio texto. Com os 2% do fornecedor, o acerto seria de 89%, e ainda assim cerca de 70 pessoas levariam zero sem culpa.

**A dúvida é grande, e o parecer precisa mostrá-la.** Com $f = 13{,}8\%$, a frequência cairia para 2%, e só 13 em cada 100 marcados teriam usado máquina.

**Os 40% da coordenação não cabem nos dados.** Com 88% de cobertura, 40% de uso daria ao menos 35% de marcados. Houve 15,5%. Ou o uso é bem menor, ou a cobertura é muito pior do que o folheto diz. Vale dizer isso com respeito: a impressão pode vir de poucas turmas.

**O Norte não tem "um problema de honestidade".** Relatórios: Norte 22%, Sul 25%. Ensaios: Norte 7%, Sul 8,6%. O Sul é mais marcado nos dois tipos. O Norte escreve mais relatórios, que têm frases padronizadas, e o programa marca mais relatórios. Com mistura igual, meio a meio, seriam 14,5% e 16,8%. Tampouco se deve acusar o Sul: marcado não quer dizer culpado, e a diferença é pequena.

**A regra.** Nota zero em todo marcado puniria centenas de inocentes, sem defesa. Recomendação: a marca não vale como prova nem aparece no histórico. Ela pode, no máximo, abrir uma conversa em que a pessoa mostra rascunhos e explica o texto, com quem não decide sozinho. Para todos, e não só para marcados, pedir etapas intermediárias do trabalho.

**O que falta medir.** Alarme falso por tipo de texto e por grupo: quem escreve em segunda língua, quem usa apoio de leitura, quem segue modelo rígido. Cobertura com trabalhos feitos por máquina **neste** curso. E a pergunta que nenhuma medida responde: o que se queria que o estudante aprendesse?

**Onde uma boa resposta pode discordar.** Desligar o programa por completo é defensável: uma conversa aberta por um sinal de 47% já é um constrangimento. Também é defensável mantê-lo só nos ensaios, onde o alarme parece menor, desde que se meça primeiro.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Alarme falso | Usa os 2% | Usa os 9% | Dá o intervalo e explica por que o do fornecedor difere |
| Acerto | "O programa erra 9%" | Calcula 47% | Mostra como o resultado muda com $f$ e diz o que não muda |
| Taxa-base | Escolhe uma fonte | Estima pelo volume | Confronta as três e mostra que 40% não cabe |
| Campi | Repete a reitoria | Refaz por tipo | Padroniza e recusa acusar o Sul |
| Pessoas | Fala em "casos" | Conta os inocentes | Propõe caminho de defesa e nomeia quem pode ser mais atingido |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Uma folha com contagens, entregue junto do alerta, muda o que a pessoa **faz**, e não só o que ela calcula?

**Por que falta.** A metanálise de McDowell e Jacobs termina pedindo que "raciocinar bem" inclua as escolhas, e não só o número certo [@mcdowell2017].

**Método.** Trinta analistas de um setor de atendimento, com 40 casos fictícios cada. Sorteie, para cada pessoa, a ordem de dois formatos: "alerta com 90% de detecção" e "de cada 100 alertas como este, 2 são fraude". A decisão é bloquear, perguntar ou liberar.

**Dado.** A fração de cada ação, por formato, e quantas legítimas são bloqueadas e quantas fraudes liberadas.

**Ameaças à validade.** Caso fictício não tem cliente zangado. Ver os dois formatos ensina o segundo. Trinta pessoas de uma empresa não são "analistas". Registre o plano antes, com a diferença que importaria.

**O que mudaria a conclusão.** Se a conta melhorar e as ações não, o problema está na regra do trabalho, que pune fraude liberada e não pune bloqueio errado. Aí a folha é o remédio errado.

# lembrar
## O que está firme, o que é razoável e o que é aposta
**Firme, porque é álgebra.** O acerto de um alerta depende da taxa-base. Raridade limita qualquer detector pelo alarme falso. Pesos iguais preservam quem ganha em todos os grupos. Três igualdades de justiça não cabem juntas quando as taxas diferem.

**Bem medido.** Muita gente instruída erra a conta em papel, na mesma direção, com décadas de distância [@manrai2014]. Contagens ajudam, e a maioria ainda erra [@mcdowell2017]. Sensibilidade e especificidade mudam com o lugar [@leeflang2013; @murad2023].

**Razoável, com apoio parcial.** Desenhar o encaixe dos grupos e fazer a pessoa **calcular** com contagens, em vez de só lê-las.

**Aposta desta aula.** Que uma folha de quatro linhas ao lado do alerta melhora decisões no trabalho. Quase toda a pesquisa que lemos foi feita com enunciados, e não com filas reais.

## Três perguntas em aberto e como investigar cada uma
::: aberto Existem mesmo dois tipos de pessoa?
Stengård e colegas encontraram um grupo que ignora a frequência e outro que a usa quase inteira [@stengard2022]. Não se sabe se é traço da pessoa, da escola ou do tipo de problema. **Método:** medir as mesmas pessoas três vezes, com meses de intervalo e problemas da própria profissão. **Ameaça:** aprender com a repetição. **O que mudaria:** se a pessoa troca de grupo conforme o assunto, treine o assunto, e não a pessoa.
:::

::: aberto Quanto do efeito da frequência é efeito do público?
Murad e colegas mostram a associação entre prevalência e desempenho do teste e apontam o espectro como explicação provável, sem conseguir isolá-la [@murad2023]. Fora da saúde, não encontramos nesta busca um estudo equivalente para alertas de fraude. **Método:** em uma empresa, medir $s$ e $f$ do mesmo alerta em cinco canais, com amostra sorteada em cada um. **Ameaça:** poucas fraudes por canal dão intervalos largos. **O que mudaria:** se o par ficar estável, a tabela da primeira passada vale sem a ressalva.
:::

::: aberto O apoio de máquina corrige ou soma o descaso?
O estudo de von Felten e colegas indica soma de vieses quando o modelo aprendeu com dados desequilibrados, com 46 participantes [@vonfelten2026]. **Método:** repetir com profissionais e mostrar, em um dos braços, o acerto **local** do modelo. **Ameaça:** participantes atentos demais por estarem sendo observados. **O que mudaria:** se mostrar o acerto local eliminar a soma, a ficha do modelo vira parte da tela, e não um anexo.
:::

## O que faria esta aula mudar de conselho
Se alertas com acerto baixo levassem, em medição de campo, a decisões tão boas quanto os de acerto alto, a preocupação com a fila cansada perderia força. Se a mesma folha com porcentagens e o desenho dos grupos igualasse a folha com contagens, a regra "conte em números inteiros" viraria "desenhe os grupos".

## Para a segunda-feira
1. Pegue um alerta que a sua área recebe. Escreva as quatro linhas da folha. Marque com um ponto de interrogação cada número que ninguém mediu.
2. Procure o ponto de equilíbrio, $f/s$. Escreva na ficha: "não use sozinho onde houver menos de um caso para cada tantos".
3. Troque "o modelo acerta 95%" por "de cada 100 alertas, tantos são verdadeiros, **aqui**, em março".
4. Reserve cinco casos sorteados por semana, inclusive entre os que o alerta deixou passar.
5. Quando duas provas concordarem, pergunte se a segunda poderia ter discordado.
6. Antes de comparar duas equipes por um total, peça os pesos. Se diferirem, refaça com uma mistura só e escreva o nome dela.
7. Ponha no processo o telefone de quem foi marcado por engano, antes de ligar o alerta.

**Quando não usar isto.** Se o dano do evento é enorme e a checagem é barata, investigue todo alerta, por mais falsos que sejam: ninguém quer um alarme de incêndio que espere 50% de certeza. Se você não tem nenhuma ideia da frequência, a fórmula só dá aparência de rigor. Diga "não sabemos" e vá sortear casos. E, diante de uma pessoa, a frequência do grupo abre a conversa. Ela não a encerra.
