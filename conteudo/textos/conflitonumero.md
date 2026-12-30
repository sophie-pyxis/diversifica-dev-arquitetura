# ideia
## Conciliar é uma palavra com definição, e quase ninguém a usa inteira
Muita gente chama de conciliação o momento em que dois totais coincidem. O Comitê de Basileia, que reúne supervisores de bancos, define outra coisa: conciliar é comparar itens ou resultados **e explicar as diferenças** [@bcbs2013, nota 17]. A segunda metade da frase muda o trabalho. Um par de totais iguais, sem comparação de itens, não foi conciliado. Um par de totais diferentes, com cada diferença explicada, foi.

A definição também separa esta aula das vizinhas. Dar um nome a cada medida e dizer onde ela é calculada é [aula:glossario]. Ler com cuidado um número só, com ruído, estação e mistura, é [aula:lermetrica]. Aqui os dois números já estão na mesa, com pessoas esperando. As perguntas são três: de onde vem a diferença, qual número serve a esta decisão e como avisar sem esconder o que falta.

::: definicao Conciliação completa
Considere duas listas de itens, $A$ e $B$. Uma conciliação está completa quando cada item que aparece em uma só das listas, e cada item comum com valores diferentes, tem uma **causa com nome, quantidade, sinal e prova**. O que não tem causa fica em uma linha própria, a **pendência**, com tamanho, dona e data.
:::

O sinal é a parte esquecida. "Cancelados: 70" explica por que o Comercial tem mais. Uma causa pode empurrar para o outro lado, e nesse caso ela *aumenta* a diferença que sobra para as demais. A parte "Veja acontecer" mostra o que acontece com os 10 pedidos de Samira quando alguém se lembra disso.

## Duas perguntas parecidas pedem dois trabalhos opostos
Quando dois números divergem, há duas situações por trás, e o conselho certo para uma é ruim para a outra.

**Duas medidas de coisas diferentes.** Pedidos feitos e pedidos pagos. Nenhuma está errada. O trabalho é dar nomes e ligar cada uma à sua pergunta. Tirar a média das duas produz um número que não responde a pergunta nenhuma.

**Duas medidas da mesma coisa.** O valor que um país produz em um ano pode ser somado pelo lado de quem gasta ou pelo lado de quem recebe. No papel, as duas contas têm de dar igual. Na prática divergem, porque cada uma usa fontes imperfeitas. Aruoba e colegas partem daí: o produto verdadeiro não se vê, as duas contas são medidas ruidosas dele, e juntar as duas pode superar cada uma [@aruoba2014, p. 1]. Aqui a média ponderada faz sentido, e escolher um lado "porque sempre usamos esse" joga informação fora.

| | Coisas diferentes | Mesma coisa |
|---|---|---|
| O que a diferença mede | a distância entre duas definições | o erro das medidas |
| O que se espera dela | que exista sempre, com tamanho explicável | que fique perto de zero |
| O que fazer | dois nomes, uma ponte entre eles | achar o erro, ou combinar com pesos |
| O erro clássico | forçar um número só | publicar os dois e deixar a sala escolher |

Muitas brigas longas em empresas são da primeira situação tratada como se fosse da segunda. O caso contrário também existe e é mais perigoso: chamar de "metodologias diferentes" o que é um erro de carga. Por isso a investigação começa pelas regras e só termina nos itens.

## Quatro ofícios já tinham resolvido pedaços do problema
A história ajuda porque cada ofício viu uma parte.

**A contabilidade** compara o extrato do banco com o livro do caixa e pergunta por item: cheque ainda não descontado, tarifa ainda não lançada. Ela ensina que o tempo é uma causa legítima, e que a pendência precisa de lista.

**A auditoria** pergunta quanto erro importa. A norma internacional manda acumular as distorções achadas, menos as claramente triviais, e avisa que "claramente trivial" não é outro nome para "não relevante" [@isa450, item A2]. Também restringe a compensação: um erro relevante para mais na receita continua relevante mesmo que um erro igual nas despesas deixe o lucro intacto [@isa450, item A19].

**A estatística oficial** publica as diferenças. A ONU tem um roteiro para dois países que discordam sobre o comércio entre eles, com uma tabela de ajustes que termina em uma linha chamada assimetria restante [@onu2019, p. 5-6, 13].

**A engenharia química** criou um campo com este nome. Em uma refinaria, a soma do que entra tem de ser igual à soma do que sai, e os medidores nunca concordam. Tamhane e Mah descrevem a solução: ajustar todas as medidas ao mesmo tempo, mexendo mais nas menos confiáveis, até o balanço fechar, e usar o tamanho dos ajustes para achar o medidor quebrado [@tamhane1985, p. 409]. A parte "Linha a linha" prova por que essa regra é a certa.

Os quatro ofícios concordam em duas coisas: a diferença é informação, e o que sobra sem explicação fica escrito.

## Duas fontes que concordam podem ter copiado uma da outra
Se dois relatórios mostram 1.082, a sala relaxa. Deveria perguntar antes se os dois leem a mesma tabela. Concordar só é evidência quando os erros podiam ser diferentes.

As pessoas costumam pular essa pergunta. Em quatro experimentos, Yousif, Aboody e Keil compararam conclusões apoiadas em várias fontes independentes com conclusões repetidas a partir de uma fonte só. Os participantes confiaram igualmente nas duas, inclusive logo depois de dizerem que a primeira situação merecia mais crédito [@yousif2019]. Lemos o resumo do artigo, e não o texto completo, que tem uma errata publicada em 2020.

A versão exata cabe em poucas linhas. Sejam $x$ e $y$ duas medidas do mesmo valor, com erros de variância $\sigma^2$ e correlação $\rho$. Então:

$$ \mathrm{Var}(x-y) = 2\sigma^2(1-\rho) \qquad \mathrm{Var}\!\left(\frac{x+y}{2}\right) = \frac{\sigma^2(1+\rho)}{2} $$

A primeira conta diz quanto as duas medidas discordam. A segunda diz quanto a média delas erra. Quando $\rho$ cresce, a discordância some e o erro da média **aumenta**. No limite, com $\rho = 1$, os dois números são sempre idênticos e a média erra tanto quanto um só.

```svg alt="À esquerda, dois relatórios com 1.082 leem a mesma tabela. À direita, 1.082 e 1.079 vêm do banco e do balcão" legenda="Siga os pontos da origem até o relatório. À esquerda, o acordo é garantido mesmo com a tabela errada. À direita, a diferença pequena, de 3, vale mais como prova do que a igualdade perfeita."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="100" y="28" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">uma fonte só</text><text x="300" y="28" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">duas fontes</text><path d="M200 14V262" stroke="#334155" stroke-width="2" stroke-dasharray="5 5"/><rect x="16" y="46" width="76" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="54.0" y="72.0" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">1.082</text><rect x="108" y="46" width="76" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="146.0" y="72.0" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">1.082</text><rect x="50" y="168" width="100" height="44" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="100.0" y="196.0" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">uma tabela</text><path d="M82 168L56 90" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="56" cy="90" r="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M82 168L56 90"/></circle><path d="M118 168L144 90" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="144" cy="90" r="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M118 168L144 90"/></circle><rect x="216" y="46" width="76" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="254.0" y="72.0" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">1.082</text><rect x="308" y="46" width="76" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="346.0" y="72.0" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">1.079</text><rect x="212" y="168" width="82" height="44" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="253.0" y="196.0" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">banco</text><rect x="306" y="168" width="82" height="44" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="347.0" y="196.0" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">balcão</text><path d="M253 168L254 90" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="254" cy="90" r="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M253 168L254 90"/></circle><path d="M347 168L346 90" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="346" cy="90" r="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M347 168L346 90"/></circle><text x="100" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">sempre concordam</text><text x="300" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">poderiam discordar</text></svg>
```

O caso do produto nacional mostra que isso não é teoria. Nos Estados Unidos, cerca de 25% do que entra em uma das contas entra também na outra, e as duas usam o mesmo índice de preços para tirar a inflação [@aruoba2014, p. 3]. Parte do acordo entre elas é acordo de uma fonte consigo mesma.

::: limite O que esta fórmula não resolve
Ela supõe que os erros têm média zero e a mesma variância. Se as duas fontes erram sempre para o mesmo lado, a diferença entre elas não revela nada sobre o tamanho do erro. Nenhuma conta feita só com os dois números descobre um viés comum. Para isso é preciso uma terceira referência: contar de novo uma amostra, na origem.
:::

## Quem decide qual número vale
Escolher um número é um ato de autoridade, e finge-se com frequência que é um ato técnico. Samira pode dizer que 1.082 mede pagamentos. Ela não pode dizer, sozinha, que a meta do mês é medida em pagamentos. Essa segunda frase muda quem bateu a meta, e por isso quem a assina é Noêmia.

Convém separar três papéis no aviso: quem **apurou** os números, quem **decidiu** qual vale para cada uso e quem **responde** pela pendência. Quando os três são a mesma pessoa e ela ganha com o resultado, a conciliação perdeu o valor de prova. A divisão de papéis em si está em [aula:donosdados3] e [aula:quemdecide].

Samir Passi e Steven Jackson passaram seis meses dentro da equipe de ciência de dados de uma empresa dos Estados Unidos e mostram o lado menos arrumado disso. A mesma nota de acerto, cerca de 30%, significava fracasso para um analista do negócio, que esperava 80% ou 90%, e um bom começo para quem conhecia a dificuldade do problema [@passi2018, p. 9-10]. O número não chegou à sala com o significado pronto. Alguém teve de negociá-lo. É um estudo de uma empresa, sobre modelos de previsão, e a ponte até painéis de vendas é nossa.

# imagine
## O relógio acerta no aviso e esconde três dificuldades
A imagem acerta no essencial. Ninguém precisa consertar os dois relógios antes das dez horas. Precisa de uma placa que ligue a pergunta ("a que horas sai o trem?") ao relógio certo.

Ela esconde três coisas.

**Existe uma hora oficial.** Nos relógios, há uma referência fora da praça, mantida por gente que não ganha com o resultado. Nos pedidos de novembro não existe esse terceiro número esperando por você. Muitas vezes a referência precisa ser fabricada: contar uma amostra na origem, pedido por pedido.

**Os dois relógios querem medir a mesma coisa.** Comercial e Finanças, não. Se a praça marcasse a hora de abrir o mercado e a estação a hora de fechar, comparar com a hora oficial não ajudaria em nada.

**A diferença dos relógios tem um sinal só.** Sete minutos são sete minutos. Entre duas listas, uma diferença de 7 pode ser 7 a mais de um lado ou 40 de um lado e 33 do outro. O relógio não tem como mostrar isso, e é o ponto em que mais conciliações falham.

Guarde da imagem a placa. Ela é curta, fica no lugar em que a pessoa decide e diz para que serve. Esqueça a hora oficial.

# preveja
## A resposta certa é 10, e 10 é um piso
A conta da primeira passada deu 10. Antes de escrever 10 no aviso, vale perguntar o que esse número garante. Ele é um **saldo**: o que sobra depois que as diferenças de um lado descontam as do outro.

::: teorema O saldo esconde o que se compensa
Seja $a$ a quantidade de itens que só o Comercial tem, sem causa conhecida, e $b$ a quantidade que só Finanças tem, também sem causa. O resto da conta é $r = a - b$. O total de itens que ninguém explicou é $g = a + b$. Então $g = |r| + 2\min(a,b)$. Logo $g \ge |r|$, com igualdade somente quando toda a pendência está de um lado só.
:::

::: demonstracao
Suponha $a \ge b$. Então $|r| = a - b$ e $\min(a,b) = b$. Somando, $|r| + 2b = a - b + 2b = a + b = g$. Se $b > a$, troque os nomes. Como $\min(a,b) \ge 0$, vem $g \ge |r|$, e a igualdade exige $\min(a,b) = 0$.
:::

Um resto de 10 é compatível com 10 pedidos sem motivo, com 60 ou com 600. A subtração não distingue. A lista de itens distingue na hora.

```svg alt="Três pares de barras: 10 e 0, 35 e 25, 60 e 50. O saldo é 10 em todos" legenda="Compare o comprimento das barras com o número em amarelo. O saldo diz 10 nas três linhas. O que precisa de investigação é a soma dos dois lados: 10, 60 e 110 pedidos."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><rect x="180" y="52" width="34" height="30" fill="#6aaeff"/><text x="14" y="73" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">10 e 0</text><text x="218.2" y="73" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">saldo 10</text><rect x="180" y="118" width="120" height="30" fill="#6aaeff"/><rect x="112" y="118" width="68" height="30" fill="#c084fc"/><text x="14" y="139" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">35 e 25</text><text x="303.7" y="139" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">saldo 10</text><rect x="180" y="184" width="205" height="30" fill="#6aaeff"/><rect x="45" y="184" width="135" height="30" fill="#c084fc"/><text x="14" y="178" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">60 e 50</text><text x="389.2" y="205" font-size="15" text-anchor="start" fill="#facc15" font-weight="700"></text><text x="384" y="176" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">saldo 10</text><path d="M180 40V226" stroke="#e6edf3" stroke-width="2"/><text x="172" y="30" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">só em Finanças</text><text x="190" y="30" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">só no Comercial</text><text x="200" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">o mesmo saldo, três problemas diferentes</text></svg>
```

Quem trabalha com estoque convive com esse problema em grande escala. DeHoratius e Raman examinaram quase 370 mil registros de estoque de 37 lojas de um varejista e encontraram 65% deles errados [@dehoratius2008]. Uma loja com sobras em metade das prateleiras e faltas na outra metade pode fechar o total e errar quase tudo. Em 2025, Glock, Syntetos e Rekik reviram a literatura, entrevistaram 25 executivos do varejo e encontraram muitas medidas diferentes desse erro, com pouco acordo sobre qual é aceitável [@glock2025]. Ou seja: até para dizer *quanto* duas contagens discordam, existem números em conflito. Dos dois estudos lemos o resumo.

## As duas parcelas podem ter gente em comum
A segunda previsão silenciosa é que 70 e 38 se somam. Só se somam quando nenhum pedido está nas duas listas. Um pedido feito em 29 de novembro, pago em 2 de dezembro e cancelado no dia 5 cabe nas duas.

Se $x$ pedidos aparecem nos dois motivos, eles explicam $70 + 38 - x$, e o resto passa a $10 + x$. No pior caso, os 38 estão todos dentro dos 70, e o resto é 48. A conta "118 − 108" vale porque Samira separou os cancelados primeiro e procurou os de dezembro no que tinha sobrado. A ordem do trabalho dela garantiu a soma, e quem lê só as quatro linhas não tem como saber.

A regra que evita o engano: **cada item recebe uma causa principal, por uma ordem escrita**. Se cancelado vem antes de data, todo mundo conta igual.

## Procuramos mais erro no número de que não gostamos
A terceira previsão é sobre pessoas. Igor comemorou 1.200, e ninguém conferiu. O 1.082 estragou a festa, e aí veio a investigação.

Peter Ditto e David Lopez estudaram esse desequilíbrio em três experimentos. Quem recebia um resultado de exame desfavorável demorava mais para aceitá-lo, repetia mais o teste, lembrava mais irregularidades que poderiam ter afetado a medida e dava nota menor à precisão dele, em comparação com quem recebia uma notícia melhor [@ditto1992]. Lemos o resumo. Os participantes julgavam a própria saúde ou outra pessoa, e não relatórios. A ponte para a reunião é nossa.

A consequência vale mesmo com amor à verdade. Se cada número ruim é investigado até aparecer uma razão para subi-lo, e cada número bom passa direto, os erros que sobrevivem são os que agradam. O conjunto fica torto sem que ninguém tenha mentido.

O remédio é uma regra decidida antes de ver o resultado: **toda diferença acima de um limite é investigada, seja qual for o sinal**. E uma amostra dos números que ninguém contestou entra na fila.

## Duas fontes em conflito incomodam mais do que uma fonte em dúvida
Há um motivo para Igor preferir "escreve que bateu". Conflito entre fontes é desagradável de um jeito próprio. Smithson e colegas resumem uma linha de estudos em que as pessoas, em geral, preferem informação vaga e concordante a informação precisa e conflitante. Nos dois experimentos deles, essa aversão ao conflito também apareceu quando a dúvida estava nos próprios resultados observados, e parte dela vinha de previsões mais pessimistas [@smithson2019]. Os cenários eram hipotéticos, sem prêmio pela decisão.

Isso ajuda a prever a reunião. Alguém vai propor uma média, ou um "cerca de mil e cem", para que a sala pare de sofrer. O número vago acalma e não serve a ninguém: nem à meta, nem à campanha. Conte com o desconforto, reserve os três minutos e abra com a ponte entre os dois valores, em vez dos dois valores soltos.

# rodar
## Um segundo olhar para o caso de novembro
A sequência de Samira na primeira passada tem uma propriedade que se repete nos casos reais desta parte: regras antes de itens, a maior causa antes da menor, e o resto com nome. O que ela ainda não fez foi olhar a lista de Finanças. Ela partiu do número maior e foi descontando até chegar perto do menor. É o caminho natural, e ele tem um ponto cego: só encontra motivos que diminuem.

## O motivo que faltava aumenta a pendência
Volte à lista de Samira com uma pergunta: que pedidos Finanças conta em novembro e o Comercial não? Existe um grupo óbvio, e ele é o espelho do Motivo 2. São os pedidos **feitos em outubro e pagos em novembro**. Se a loja tem gente que clica no dia 30 e paga no dia 3, isso acontece em toda virada de mês.

Suponha que sejam 25, número inventado como os outros. O programa monta as duas listas e compara item por item.

```python rodar
def comparar(a, b, explicados):
    so_a, so_b = a - b, b - a
    print("totais          ", len(a), len(b))
    print("saldo           ", len(a) - len(b))
    print("só no Comercial ", len(so_a))
    print("só em Finanças  ", len(so_b))
    resto = so_a - explicados
    print("sem motivo      ", len(resto), "e", len(so_b))
    print("saldo do resto  ", len(resto) - len(so_b))


novembro = set(range(1, 1201))
cancelados = set(range(1, 71))
pagos_em_dezembro = set(range(71, 109))
nao_registrados = set(range(109, 144))
de_outubro = set(range(5001, 5026))
fora = cancelados | pagos_em_dezembro | nao_registrados
financas = (novembro - fora) | de_outubro
comparar(novembro, financas, cancelados | pagos_em_dezembro)
```

O saldo continua 118, e o resto continua 10. O que mudou foi o tamanho do que não se sabe. São 35 pedidos do Comercial sem motivo, e não 10. Os 25 de Finanças ganham nome assim que alguém olha a data: são de outubro. Os 35 seguem abertos, e podem ser graves, como um pagamento recebido e não registrado.

Repare na ordem dos fatos. Achar uma causa **verdadeira** fez a pendência crescer de 10 para 35. Quem mede o progresso da investigação pelo resto que diminui vai tratar essa descoberta como má notícia, e talvez a deixe de fora.

::: exemplo Aconteceu com videogames
O guia da ONU traz um caso assim. O Canadá registrou 500 milhões de dólares em importações de consoles da China em 2016. A China registrou 804 milhões em exportações para o Canadá. Diferença: 304 milhões. O ajuste correto, que separa o que chegou ao Canadá por meio de outros países, tirou 286 milhões do lado canadense. A diferença foi para 590 milhões [@onu2019, p. 17]. O ajuste não estava errado. Ele revelou que o problema era maior.
:::

## Uma conciliação inteira, de 21,3 bilhões a 0,5
O mesmo guia mostra o caso que deu certo, e ele é um bom molde. Em 2016, o Canadá dizia ter importado 48,6 bilhões de dólares em mercadorias da China. A China dizia ter exportado 27,3 bilhões para o Canadá [@onu2019, p. 7]. Dois governos, a mesma mercadoria, 21,3 bilhões de distância.

A investigação seguiu uma ordem. Primeiro, as **regras**: os dois países usam o mesmo sistema de registro e, nesse sentido do comércio, o mesmo critério de valor, sem frete e seguro. Duas causas famosas foram eliminadas sem abrir um arquivo [@onu2019, p. 8, 14]. Depois, o **caminho**: muita mercadoria chinesa chega ao Canadá passando por outro país, principalmente os Estados Unidos. O Canadá pergunta onde a coisa foi feita e responde "China". A China pergunta para onde vendeu e responde "Estados Unidos".

| Passo | Canadá | China | Falta |
|---|---|---|---|
| Publicado | 48,6 | 27,3 | 21,3 |
| Veio por outros países | −20,7 | | 0,6 |
| Reexportação chinesa | | −0,2 | 0,8 |
| Atraso do navio | −0,2 | | 0,6 |
| Como o guia fecha | 27,7 | 27,2 | 0,5 |

```svg alt="Quatro colunas: Canadá 48,6, menos 20,7 que vieram por outro país, o resto pequeno e China 27,3" legenda="Ande da coluna azul até a verde. Uma causa responde por quase toda a distância. A faixa vermelha junta o tempo de navio e a reexportação, 0,2 cada, e ainda fica um resto pequeno. Números do guia da ONU."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M20 210H384" stroke="#334155" stroke-width="2"/><rect x="24" y="45" width="70" height="165" fill="#6aaeff"/><text x="59" y="36.75999999999999" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">48,6</text><text x="59" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">Canadá</text><rect x="116" y="45" width="70" height="70" fill="#facc15"/><text x="151" y="36.75999999999999" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">−20,7</text><text x="151" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">outro país</text><rect x="208" y="115" width="70" height="4" fill="#fb8b8b"/><text x="243" y="105.14" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">−0,4</text><text x="243" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">o resto</text><rect x="300" y="117" width="70" height="93" fill="#34d399"/><text x="335" y="107.18" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">27,3</text><text x="335" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">China</text><path d="M94 45H116M186 115H208" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="200" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">bilhões de dólares, 2016</text></svg>
```

As linhas com sinal de menos são do guia [@onu2019, p. 14]. A coluna "Falta" é nossa, e termina em 0,6. O guia escreve 0,5, porque arredonda parcelas que não mostra. A diferença entre 0,5 e 0,6 é pequena e tem uma lição: até a tabela de conciliação precisa dizer que arredondou.

Três escolhas merecem cópia. O guia começa pelas regras, que custam uma conversa. Deixa a pendência em uma linha com nome. E avisa que, quando os ajustes não bastam, o passo seguinte é pedir a declaração original, empresa por empresa [@onu2019, p. 17].

## Um domingo com dois totais
O Brasil viveu uma versão pública desta aula em 7 de junho de 2020. O Ministério da Saúde divulgou 1.382 mortes por covid-19 em 24 horas. No mesmo dia, o número passou a 525. A explicação veio na segunda-feira, em nota: haviam sido corrigidas duplicações, e o caso citado foi o de Roraima, publicado com 762 óbitos e consolidado em 142 [@agazetanota2020].

Faça com a nota o que Samira faz. A diferença é $1.382 - 525 = 857$. Roraima explica $762 - 142 = 620$. Sobram **237**. A nota diz que Roraima era um exemplo "em especial", e portanto não promete fechar a conta. Quem a lê, porém, não fica sabendo que mais de um quarto da diferença, 28%, não tem motivo escrito ali. Uma linha resolveria: "os outros 237 vêm de tais estados".

::: experimento Uma igualdade que pede desconfiança
A nota dá o total corrigido: 36.455 mortes [@agazetanota2020]. Some os 857 retirados, e o total anterior seria 37.312. No dia seguinte, o consórcio de veículos de imprensa, que somava os dados das secretarias estaduais, publicou o seu primeiro total: 37.312 [@agazetaconsorcio2020].

Iguais até a última unidade. É tentador concluir que um confirma o outro. Só que são de dias diferentes: entre os dois o consórcio contou 849 mortes novas. Partindo do número corrigido, $36.455 + 849 = 37.304$, que não é 37.312. A igualdade pode ser acaso, ou sinal de que os dois somaram a mesma lista de estados com a mesma falha. Com totais, não dá para saber. As contas são desta aula, e não das reportagens.
:::

O episódio tem um contexto que a conta não mostra. O consórcio nasceu porque o governo havia restringido a divulgação dos dados [@agazetaconsorcio2020]. Quando uma fonte perde a confiança, a sociedade cria a segunda. Dois números na praça podem ser defeito de método, e podem ser sinal de que alguém deixou de responder.

## Dois meses depois, o mesmo total e a tendência oposta
Em agosto, a divergência voltou de outra forma. O consórcio mostrou o Rio Grande do Norte em vermelho, com mortes em alta. A secretaria estadual protestou. Angelo Roncalli e Juciano Lacerda, da UFRN, investigaram [@roncalli2020, p. 2, 12-14].

Os totais acumulados **coincidiam**. A diferença estava no calendário. O consórcio punha cada morte no dia em que foi notificada. A secretaria, no dia em que ocorreu. Em 1º de agosto, 30 mortes foram notificadas, e 14 tinham ocorrido naquele dia. Pela notificação, as mortes por dia subiram de 21 para 29 entre 24 de julho e 6 de agosto. Pela ocorrência, caíram de 20 para 7 [@roncalli2020, p. 13].

::: debate Quem tinha razão?
**Os autores** concluem que o consórcio errou: para ver tendência, vale a data da morte. O argumento é bom, e explica por que um lote de notificações atrasadas pintou o estado de vermelho.

**Falta um cuidado, que é desta aula.** A série por data de ocorrência tem o defeito contrário nos dias finais. Uma morte de 5 de agosto que só será notificada no dia 20 ainda não está na conta do dia 6. A queda de 20 para 7 mistura melhora real com notícia que ainda não chegou. O tema está em [aula:lermetrica], na parte sobre o último ponto do gráfico.

**Para cada pergunta, uma data.** Quantas mortes foram confirmadas hoje? Notificação. A epidemia está crescendo? Ocorrência, sem os últimos dias ou com correção do atraso. O texto é um preprint, escrito no calor do caso por pesquisadores do próprio estado.
:::

O artigo também diz que a subida foi de 45%. De 21 para 29 são 38%; de 20 para 29 seriam 45%. Um dos números escorregou, e a conclusão dos autores não depende dele. Fica o lembrete de que quem concilia também precisa ser conferido, inclusive esta aula.

### O que os três primeiros casos já mostram
Repare no lugar em que cada causa estava. No comércio, na pergunta "de quem comprei?". No domingo de junho, em um lote repetido de um estado. No Rio Grande do Norte, na data escolhida para o eixo do gráfico. Nenhuma delas aparece no total. E em nenhum caso alguém precisou de matemática avançada: precisou de acesso aos itens e de permissão para perguntar.

## Emprego: a causa que só aparece no último dia do ano
O último caso é brasileiro e mais silencioso. O país tem duas medidas do emprego com carteira. A PNAD Contínua entrevista moradores. O Caged recebe das empresas os registros de admissão e desligamento. Entre 2012 e 2019, as tendências eram parecidas, e em certos trimestres os números discordavam muito.

Quatro pesquisadores do Ipea notaram que o desacordo tinha hora marcada: primeiro e quarto trimestres. A hipótese deles foi o dia 31 de dezembro. Em 2016, 686.287 pessoas foram desligadas nesse único dia. O Caged registra a saída em dezembro. A PNAD, que entrevista ao longo do mês, só percebe no trimestre seguinte. Passando os desligamentos daquele dia para janeiro, a correlação entre as duas séries subiu de 0,42 para 0,68 no período todo [@corseuil2019, p. 74-76].

É o Motivo 2 de Samira em escala nacional: o mesmo fato, em meses diferentes. O método também merece cópia. Eles não olharam o tamanho da diferença, e sim **quando** ela aparecia. Uma diferença com calendário tem causa de calendário.

# linhas
## Linhas 1 e 2: a pergunta que separa regra de erro
As duas primeiras linhas do caso são regras, e regras se comparam sem abrir dado nenhum. A pergunta de Samira, "quando um pedido entra na sua conta?", é a primeira de uma série curta. Com oito perguntas, quase toda diferença ganha um suspeito.

| Família de causa | Pergunta | Teste que confirma ou elimina | Sinal |
|---|---|---|---|
| Evento | Que fato faz o item entrar? | Pegue 5 itens e siga cada um do começo ao fim | um lado só |
| Data | Que data decide o mês? | Compare a diferença por dia: ela se junta na virada? | troca no mês seguinte |
| Cobertura | Quem ou o que fica de fora? | Liste as lojas, produtos ou estados de cada lado | um lado só |
| Unidade | Conta pedido, item, pessoa ou dinheiro? | Divida um total pelo outro: a razão é redonda? | proporcional |
| Identidade | O mesmo item tem a mesma chave nos dois? | Procure repetidos e chaves sem par dos dois lados | os dois lados |
| Versão | Quando cada lista foi tirada? | Tire as duas de novo no mesmo minuto | varia |
| Cálculo | Arredonda, converte, aplica imposto? | Refaça um item à mão | pequeno e espalhado |
| Falha | Algo se perdeu ou entrou duas vezes? | Conte por lote e por hora de carga | em blocos |

A tabela é desta aula, montada a partir dos casos lidos. A do Ministério da Economia sobre Caged e PNAD segue a mesma ideia com menos linhas: unidade, natureza da coleta, quem informa, cobertura, referência geográfica e período [@economia2020, p. 4]. Repare na primeira: uma fonte conta **vínculos**, a outra conta **pessoas**. Quem tem dois empregos vale 2 em uma e 1 na outra.

A última coluna é o atalho. Uma diferença que troca de sinal no mês seguinte é de data. Uma que vem em blocos é de carga. Uma razão exata entre os totais, como 1,00 para 1,10, cheira a imposto. Olhe a **forma** da diferença antes de abrir os itens.

::: debate Comparar ou recusar a comparação?
A nota do Ministério da Economia termina com um conselho: dadas as diferenças de método e finalidade, não é recomendável comparar os resultados das duas fontes [@economia2020, p. 5]. Um ano antes, os pesquisadores do Ipea haviam comparado, com ajuste, e achado a causa do dia 31 de dezembro [@corseuil2019].

Os dois têm razão em condições diferentes. Comparar os números **crus** engana, e o aviso protege quem lê a manchete. Proibir a comparação **ajustada** jogaria fora a melhor ferramenta para achar erro em qualquer das duas fontes. A regra que esta aula tira daí: publique os dois números com o aviso e publique também a ponte entre eles.
:::

### As quatro contagens em uma consulta
Se as listas estão em um banco de dados, a separação que importa cabe em uma instrução. O `full join` mantém os pedidos que só existem de um lado, que a junção comum joga fora em silêncio. As junções estão em [aula:join].

```sql rodar
create table comercial(pedido int, valor int);
create table financas(pedido int, valor int);
insert into comercial values (1,50),(2,80),(3,30),(4,90),(5,40);
insert into financas values (2,80),(3,35),(4,90),(5,40),(9,60);

select case when f.pedido is null then '1 só no Comercial'
            when c.pedido is null then '2 só em Finanças'
            when c.valor <> f.valor then '3 valor diferente'
            else '4 iguais' end as situacao,
       count(*) as pedidos,
       sum(coalesce(c.valor,0) - coalesce(f.valor,0)) as saldo
from comercial c full join financas f on c.pedido = f.pedido
group by 1 order by 1;
```

O saldo em dinheiro é $50 - 60 - 5 = -15$. Quem olhasse só ele veria 15 reais a menos no Comercial. A consulta mostra três problemas com tamanhos de 50, 60 e 5, e cada um tem um caminho próprio de investigação. Guarde essa consulta: ela é a mesma para pedidos, alunos ou doses de vacina.

## Linha 3: 70 pedidos com número, e não uma porcentagem
"Uns 6% cancelam" parece uma explicação e é uma estimativa de quanto a causa *costuma* pesar. A linha 3 diz 70, e por trás há 70 identificadores.

A diferença aparece quando se somam estimativas. Cinco causas estimadas, cada uma com folga de 10 pedidos, fecham qualquer conta. O resto dá zero, e o zero não prova nada: ele foi construído. Com itens, o resto é um conjunto de pedidos que alguém pode abrir.

Nem sempre há itens. O guia da ONU trabalha com estimativas para frete e tempo de navio, e diz isso em cada linha. Quando a causa for estimada, escreva "estimado" ao lado, com o método. Quem lê precisa distinguir 70 contados de 70 supostos.

::: definicao Prova de uma causa
Uma causa está provada quando outra pessoa, com a mesma lista e a mesma regra, chega à mesma quantidade. Está estimada quando a quantidade vem de uma taxa, de uma amostra ou de um cálculo. Está suposta quando só a história faz sentido. As três podem aparecer em um aviso, cada uma com a sua etiqueta.
:::

## Quando duas causas se multiplicam, a ordem muda o tamanho de cada uma
Contagens se resolvem com uma causa por item. Dinheiro é mais teimoso. Suponha que o Comercial some 100 pedidos a R\$ 50, preço de tabela, e chegue a R\$ 5.000. Finanças soma 90 pedidos a R\$ 45, com desconto, e chega a R\$ 4.050. Faltam R\$ 950. Quanto é dos 10 pedidos e quanto é do desconto?

- Tirando os pedidos primeiro: 10 × 50 = **500** pelos pedidos, e 90 × 5 = **450** pelo desconto.
- Tirando o desconto primeiro: 100 × 5 = **500** pelo desconto, e 10 × 45 = **450** pelos pedidos.

As duas contas fecham em 950, e discordam sobre a culpa. Os 50 que mudam de dono são os 10 pedidos vezes os R\$ 5 de desconto, onde as duas causas agem juntas. A cascata, aquele gráfico de degraus, esconde a escolha: ela sempre mostra uma ordem, como se fosse a única.

Anthony Shorrocks propôs, para decompor desigualdade de renda, um tratamento geral que coincide com o valor de Shapley, da teoria dos jogos [@shorrocks2013]. A ideia é calcular a contribuição de cada causa em todas as ordens possíveis e tirar a média. Uma nota do Fed de Nova York explica por que isso é atraente: a soma é exata, a ordem deixa de importar, uma causa sem efeito recebe zero, e só essa divisão tem as quatro propriedades que a nota lista [@audoly2025, p. 2-3]. Aqui, cada causa fica com 475.

Use com medida. Para duas causas, uma frase resolve melhor: "500 dos pedidos, 450 do desconto, com os pedidos contados primeiro". Declare a ordem e mantenha a mesma todo mês, para que a mudança entre meses seja mudança de verdade.

## Linha 4: a causa de data precisa aparecer duas vezes
Os 38 pedidos pagos em dezembro têm uma propriedade rara: fazem uma previsão. Se a causa é de data, em dezembro Finanças terá esses 38 a mais. Se eles não aparecerem lá, a causa era outra.

```svg alt="Três pedidos feitos em novembro; um é pago em novembro e dois em dezembro" legenda="Cada linha é um pedido. O quadrado é o clique e o círculo é o pagamento. Os que cruzam a linha tracejada são de novembro para o Comercial e de dezembro para Finanças."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><path d="M200 30V170" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="192" y="24" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="700">novembro</text><text x="208" y="24" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">dezembro</text><path d="M60 62L150 62" stroke="#34d399" stroke-width="2.5" fill="none"/><circle cx="150" cy="62" r="4" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M60 62L150 62"/></circle><rect x="53" y="55" width="14" height="14" fill="#6aaeff"/><text x="96" y="86" font-size="15" text-anchor="middle" fill="#34d399">pago a tempo</text><path d="M140 104L262 104" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><circle cx="262" cy="104" r="4" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M140 104L262 104"/></circle><rect x="133" y="97" width="14" height="14" fill="#6aaeff"/><text x="274" y="109" font-size="15" text-anchor="start" fill="#fb8b8b">pago depois</text><path d="M176 146L330 146" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><circle cx="330" cy="146" r="4" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M176 146L330 146"/></circle><rect x="169" y="139" width="14" height="14" fill="#6aaeff"/><text x="330" y="170" font-size="15" text-anchor="middle" fill="#fb8b8b">pago depois</text><rect x="60" y="196" width="14" height="14" fill="#6aaeff"/><text x="82" y="209" font-size="15" text-anchor="start" fill="#6aaeff">pedido feito</text><circle cx="226" cy="203" r="6" fill="#34d399"/><text x="240" y="209" font-size="15" text-anchor="start" fill="#34d399">dinheiro entrou</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">dois dos três mudam de mês</text></svg>
```

É o melhor teste desta aula, e é grátis. Escreva no aviso: "esperamos ver esses 38 em Finanças no fechamento de dezembro". Uma causa de data que nunca volta é um pedido perdido com um bom apelido.

Funciona também como critério de honestidade. Diferença "de calendário" que só cresce, mês após mês, não é de calendário. Guarde a pendência acumulada, e não só a do mês. Ela deveria oscilar perto de um valor fixo.

## Quando as duas medidas são da mesma coisa: a conta da engenharia
Até aqui, o trabalho foi achar causas. Em alguns casos não há causa a achar: cada instrumento erra um pouco, e a soma não fecha. Pense em um prédio com um medidor de água na entrada e um em cada bloco. A entrada marca 100. Os blocos marcam 61 e 36. Faltam 3.

A engenharia usa uma informação que a reunião costuma ignorar: **quanto cada medidor costuma errar**. Diga que o da entrada tem desvio típico de 2, o do bloco A, de 1, e o do bloco B, de 2. A regra é achar os valores que fecham o balanço mexendo o mínimo possível, e contando cada mexida em unidades do erro daquele medidor.

::: teorema O ajuste mínimo reparte a falta pela variância
Sejam $y_i$ as medidas, $\sigma_i$ os desvios típicos e $s_i = \pm 1$ o sinal de cada uma no balanço, que exige $\sum s_i x_i = 0$. Seja $f = \sum s_i y_i$ a falta. Entre todos os valores $x_i$ que fecham o balanço, os que minimizam $\sum (y_i - x_i)^2/\sigma_i^2$ são
$$ x_i = y_i - s_i\,\sigma_i^2\,\frac{f}{\sum_j \sigma_j^2} $$
:::

::: demonstracao
Tome qualquer $x$ que feche o balanço. Então $f = \sum s_i y_i - \sum s_i x_i = \sum s_i (y_i - x_i)$. Escreva cada parcela como $(s_i\sigma_i)\cdot\frac{y_i-x_i}{\sigma_i}$. A desigualdade de Cauchy e Schwarz dá
$$ f^2 \le \Big(\sum \sigma_i^2\Big)\Big(\sum \frac{(y_i-x_i)^2}{\sigma_i^2}\Big) $$
Logo o custo de qualquer ajuste é pelo menos $f^2/\sum\sigma_j^2$. A igualdade ocorre quando as duas listas são proporcionais, $\frac{y_i-x_i}{\sigma_i} = c\,s_i\sigma_i$. Substituindo em $f$, vem $c = f/\sum\sigma_j^2$, que é a fórmula do enunciado. Ela fecha o balanço, porque $\sum s_i x_i = f - f = 0$.
:::

O método é o usado na indústria, mínimos quadrados ponderados com restrição de balanço [@tamhane1985, p. 409]; a demonstração para um balanço só é nossa. O programa faz a conta para dois dias.

```python rodar
from math import sqrt


def fechar(medidas, desvios, sinais):
    falta = sum(s * m for s, m in zip(sinais, medidas))
    soma = sum(d * d for d in desvios)
    ajustadas = [m - s * d * d * falta / soma for m, d, s in zip(medidas, desvios, sinais)]
    print("falta:", falta, "| em desvios:", round(falta / sqrt(soma), 1))
    print("ajustadas:", [round(x, 2) for x in ajustadas])


fechar([100, 61, 36], [2, 1, 2], [1, -1, -1])
fechar([100, 61, 24], [2, 1, 2], [1, -1, -1])
```

No primeiro dia, a falta de 3 equivale a **um** desvio típico do balanço. É o tamanho de erro que esses medidores produzem sempre. Ajuste e siga: 98,67, 61,33 e 37,33 fecham a conta. No segundo, o bloco B marcou 24. A falta de 15 equivale a **cinco** desvios. Medidor em ordem quase nunca erra assim. O programa ajusta do mesmo jeito, e o resultado não vale nada: ele espalhou um defeito grande por três medidores, dois deles inocentes.

É a diferença entre erro miúdo e erro grosseiro, e a ordem é obrigatória. Primeiro pergunte se a falta cabe no erro normal. Só reparta se couber.

Traga para o escritório: antes de discutir uma diferença de 2% entre dois sistemas, descubra de quanto eles diferiram nos últimos doze meses. Se foi sempre entre 1% e 3%, a novidade seria não haver diferença.

::: exemplo A perda que era de medida
Idney Cordão estudou, em dissertação na UFBA, a implantação de um sistema desses em uma refinaria do Rio Grande do Sul. Antes, a refinaria calculava uma perda de 1,09% do petróleo. Depois, 0,34%, uma diferença equivalente a 1,6 milhão de reais por mês [@cordao2005, p. 6, 66]. Parece economia. A conclusão do próprio autor corrige a leitura: a queda foi de **erro de medição** e não gerou ganho financeiro direto [@cordao2005, p. 67].

O caso real estava nas causas achadas no caminho. A água que vinha no petróleo e o coque produzido não eram lançados no balanço [@cordao2005, p. 66]. Os meses de "perda negativa", em que saía mais do que entrava, desapareceram.

Dois detalhes para guardar. O sistema apontou medidores suspeitos, e ninguém foi olhar, porque o índice já estava bom [@cordao2005, p. 67]. E a confiança nos dados, que teria ido de 40% para 90%, vem da resposta de poucos entrevistados a uma pergunta direta [@cordao2005, p. 64].
:::

## Até onde investigar: a conta que usa o bruto
"Dez pedidos não mudam a decisão" é um argumento bom, e precisa ser feito com o número certo. A decisão muda quando o valor verdadeiro pode estar do outro lado do limite.

Chame de $v$ o número que você vai usar e de $c$ o limite da decisão. Se os itens duvidosos podem tirar até $b$ de $v$ ou acrescentar até $a$, o valor verdadeiro está entre $v - b$ e $v + a$. **Se $c$ fica fora dessa faixa, pare de investigar para esta decisão.** Se fica dentro, continue.

Com os números de antes, Finanças tem 1.082. Os 25 de Finanças ainda sem nome podem ser duplicados: o valor cairia para 1.057. Os 35 do Comercial podem ser pagamentos não registrados: subiria para 1.117.

| Meta de pedidos pagos | Com o saldo de 10 | Com a faixa verdadeira | Decisão |
|---|---|---|---|
| 1.050 | 1.072 a 1.092, bateu | 1.057 a 1.117, bateu | pare |
| 1.060 | 1.072 a 1.092, bateu | 1.057 a 1.117, talvez não | investigue os 25 |
| 1.100 | 1.072 a 1.092, não bateu | 1.057 a 1.117, talvez sim | investigue os 35 |

```svg alt="Uma reta com 1.082 no meio, uma faixa estreita de mais ou menos 10 e uma faixa larga de 1.057 a 1.117. Metas em 1.050, 1.060 e 1.100" legenda="Veja que metas caem dentro da faixa azul. A de 1.050 fica fora, e a decisão é segura. As de 1.060 e 1.100 caem dentro, e a faixa amarela escondia isso."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M20 150H384" stroke="#a9b7c6" stroke-width="2.5"/><rect x="100" y="88" width="246" height="26" rx="6" fill="#6aaeff"/><text x="222.7" y="106" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">bruto: 1.057 a 1.117</text><rect x="161" y="44" width="82" height="26" rx="6" fill="#facc15"/><text x="251.2" y="62" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">saldo: ±10</text><circle cx="202" cy="150" r="7" fill="#e6edf3"/><text x="202.2" y="176" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1.082</text><path d="M71 124V196" stroke="#34d399" stroke-width="3" stroke-dasharray="0"/><path d="M112 124V196" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><path d="M276 124V196" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><text x="65.0" y="216" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">1.050</text><text x="128.0" y="216" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">1.060</text><text x="276.0" y="216" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">1.100</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">metas: linha cheia, segura; tracejada, em dúvida</text></svg>
```

Quem usa o saldo declara vitória na segunda linha e derrota na terceira, sem poder afirmar nenhuma das duas. A tabela diz ainda *quais* itens abrir primeiro: os do lado que ameaça a decisão. Vinte e cinco pedidos se conferem em uma tarde.

A regra de 1% da primeira passada é útil como hábito e não substitui isso. Um resto de 0,2% pode decidir um bônus. Um de 5% pode não decidir coisa nenhuma.

## O pedido que não está em nenhuma das duas listas
Comparar duas listas acha o que falta em uma delas. O que falta nas duas continua invisível, e nenhum cuidado na comparação muda isso. Um pedido feito por telefone e anotado em um papel que se perdeu não aparece em diferença nenhuma.

Existe uma saída estatística e uma prática. A **estatística** usa as sobras. Se as duas listas falham de modo independente, quem está só em uma dá uma pista de quantos escaparam das duas. Com 4.900 itens comuns, 100 só na primeira e 80 só na segunda, a estimativa é $100 \times 80 / 4.900 \approx 1{,}6$ item perdido. A dedução dessa fórmula está em [aula:mamensageiro], na parte sobre duas listas. Ela exige independência, e sistemas ligados entre si quase nunca a têm: o que se perde antes de chegar ao primeiro também não chega ao segundo. Leia o resultado como um piso.

A **prática** é seguir o caminho contrário. Em vez de ir da lista ao fato, vá do fato à lista. Sorteie 30 pessoas que receberam uma caixa em novembro e procure o pedido de cada uma nos dois sistemas. Os dois sentidos testam coisas diferentes:

| Sentido | O que descobre |
|---|---|
| Da lista para a origem | itens que não deveriam estar ali: repetidos, inventados, cancelados |
| Da origem para a lista | itens que deveriam estar ali e faltam |

Samira só andou no primeiro sentido. Ele ajuda na pergunta da receita. Para saber se alguém pagou e ficou sem a compra, só o segundo responde.

## Corrigir o passado, ou só daqui para a frente?
Decidido o número, aparece uma pergunta que o aviso costuma pular. Os relatórios de outubro, setembro e agosto também estavam errados. Refaz-se tudo?

A contabilidade tem uma resposta pensada há décadas, e ela distingue três situações que a empresa mistura sob a palavra "ajuste". O pronunciamento CPC 23, que as companhias abertas brasileiras seguem, separa mudança de política, mudança de estimativa e erro [@cpc23, itens 5, 19, 36, 42].

| O que mudou | Exemplo na loja | O que fazer com o passado |
|---|---|---|
| A regra, por escolha | "Pedido" passa a ser pedido pago | Refazer os meses anteriores, como se a regra sempre tivesse valido |
| A estimativa, por informação nova | A taxa de devolução esperada sobe de 3% para 4% | Não refazer: vale daqui para a frente |
| Um erro | Duas cargas do dia 14 entraram repetidas | Refazer e dizer que houve erro, com o valor em cada mês |

A tabela é uma tradução nossa para números de gestão. A norma trata de demonstrações contábeis, tem exceções para quando refazer é impraticável, e quem a aplica é a contabilidade da empresa.

Dois pontos dela valem para qualquer painel. Quando há erro, a norma pede que se divulgue a **natureza** do erro e o **valor** da correção em cada período [@cpc23, item 49]. "Atualizamos os dados" não cumpre nenhum dos dois. E ela não aceita nem erros pequenos quando são cometidos de propósito para chegar a certa apresentação [@cpc23, item 41]. "Escreve que bateu" é dessa família: dez pedidos são pouco, e escondê-los é outra coisa.

Quem pode trocar a regra, e como medir o salto no dia da troca, está em [aula:glossario]. O pior caso é trocar sem refazer o passado. O gráfico ganha um degrau em novembro, alguém o explica com a campanha, e a explicação entra na história da empresa.

## Uma ponte que se repete tem preço
A mesma diferença, explicada à mão todo mês, custa tempo que ninguém soma. Diga que a conciliação toma 3 horas de Samira e 1 hora de cada lado: 5 horas por mês, 60 por ano. Corrigir na origem, gravando em cada pedido a data do clique e a do pagamento e publicando as duas medidas, tomaria 40 horas. A correção se paga em 8 meses.

Os números são inventados, e a conta está incompleta de propósito. Falta o valor de descobrir cedo um pagamento perdido, que pode ser maior do que as horas. Falta também o risco oposto: automatizar a ponte antes de entendê-la transforma uma dúvida mensal em um erro permanente. Uma ordem que funciona é fazer à mão três vezes, escrever a regra na terceira e automatizar na quarta, mantendo um alarme para o dia em que a pendência sair da faixa habitual.

## O aviso como peça de projeto
O aviso de quatro frases da parte "Agora você" responde a quatro perguntas na ordem em que elas doem. Vale conhecer o que a pesquisa sabe sobre cada uma.

**Dizer a pendência com número.** Em cinco experimentos com 5.780 pessoas, um deles no site da BBC, van der Bles e colegas viram que comunicar incerteza fez as pessoas perceberem mais incerteza e causou só uma pequena queda na confiança. No primeiro experimento, a frase vaga fez o número parecer muito mais incerto do que a faixa numérica [@vanderbles2020, p. 7672]. "Dez de 118 em análise" é melhor do que "há pequenas divergências".

**Repetir o número errado, ou não?** Uma metanálise de 2017, com 52 efeitos, encontrou persistência: mesmo depois do desmentido, parte da crença inicial fica [@chan2017]. A recomendação desta aula é conservadora. Comece pelo número que vale. Cite o antigo uma vez, para que a pessoa reconheça o que tem na mão ("se o seu relatório diz 1.200, ele conta pedidos feitos").

**Corrigir onde o número mora.** Um e-mail não alcança o slide de terça passada. Junto com o aviso vai a lista de lugares trocados: dois painéis, uma planilha, a apresentação da campanha.

::: exemplo Um aviso de correção que é um modelo
Em 2025, Man-pui Sally Chan e Dolores Albarracín publicaram a correção de um estudo delas. O tema do estudo é uma coincidência feliz: até que ponto correções funcionam. O aviso faz tudo o que esta aula pede [@chancorr2025].

Traz os dois valores: o efeito médio passou de 0,19, com 205 medidas de 74 relatórios, para 0,11, com 245 medidas de 75. Lista as causas, artigo por artigo: um erro padrão usado no lugar do desvio, uma equação errada, dados que faltaram. Diz o que **não** mudou: o efeito médio continua sem se distinguir de zero. E diz o que **mudou**: a conclusão de que correções detalhadas ajudam mais deixou de se sustentar.

A última parte é a que mais falta nos avisos de empresa. Um número novo sem a frase "por isso, a decisão tal continua" ou "por isso, revejam tal coisa" deixa o trabalho para quem lê. E o assunto segue vivo: outros autores contestaram, na mesma revista, o modo de juntar os efeitos.
:::

# quebre
## Casar os itens também erra
A primeira passada mostrou dois totais iguais com itens diferentes, e o conserto foi comparar nomes: P1, P2, P3. O conserto supõe que o mesmo pedido tem o mesmo nome nos dois lados. É a suposição que mais falha.

São dois erros, e eles puxam para lados opostos. **Par perdido**: o pedido 4471 virou 04471 em Finanças, e a comparação acusa um item a mais de cada lado. O saldo não muda, e a pendência bruta cresce em 2. **Par falso**: duas pessoas diferentes compraram o mesmo valor no mesmo dia, e a regra que casa por data e valor junta as duas. A pendência bruta diminui, e um problema real some.

O par falso é o pior, porque melhora o placar. Toda regra que casa por semelhança precisa de uma conferência: sorteie 60 pares casados e olhe cada um. Se os 60 estiverem certos, a taxa de pares falsos ainda pode chegar a 4,9%, com 95% de confiança, porque $0{,}951^{60} \approx 0{,}05$. Em mil pares, isso são até 49 erros. Escreva a regra e a taxa no aviso.

Quando a classificação dos dois sistemas não se corresponde, o trabalho é de interpretação. Christophe Pinheiro estudou, em dissertação na UnB, a conferência entre o balancete e os relatórios de patrimônio e de materiais de uma administração regional do Distrito Federal, e testou inteligência artificial como apoio. A conclusão é modesta: ela ajuda a triar, priorizar e organizar evidências, e não substitui o juízo técnico [@pinheiro2026, resumo]. É um estudo de caso, e lemos o resumo e trechos da introdução.

## Post Office: a diferença virou dívida de quem não podia conferir
O caso mais grave desta aula é britânico. A partir de 2000, as agências do correio passaram a fechar o caixa em um sistema chamado Horizon. No fim de cada período, o dinheiro contado na gaveta era comparado com o que o sistema dizia que deveria estar lá. Dois números para a mesma pergunta, todo mês, em milhares de balcões.

Quando faltava dinheiro segundo o sistema, a empresa tratava a falta como verdadeira. Quem cuidava da agência tinha de cobrir a diferença com o próprio dinheiro ou provar que a culpa não era sua. Não havia no sistema um meio de contestar o valor: a pessoa ligava para uma central [@hamilton2021, par. 13-14, 20-21]. Muita gente foi processada por furto ou por fraude contábil.

A Justiça examinou o sistema e concluiu que 25 defeitos podiam afetar as contas das agências, com efeito duradouro comprovado em 22 [@hamilton2021, par. 48]. A fornecedora conseguia alterar os registros de uma agência sem que ela soubesse, e o lançamento parecia ter sido feito pela própria pessoa [@hamilton2021, par. 49]. Em abril de 2021, o tribunal de recursos anulou as condenações de 39 pessoas daquele grupo de 42.

Leia pelo que esta aula ensina:

- **A regra decidiu de quem era o erro antes da investigação.** "O sistema está certo" era a resposta padrão. Nenhuma diferença poderia revelar um defeito, porque toda diferença já tinha culpado.
- **Quem perdia não via os itens.** Existia um registro completo de cada tecla digitada, guardado pela fornecedora [@hamilton2021, par. 15]. As pessoas acusadas não o recebiam.
- **O sinal estava no conjunto.** Uma falta isolada parece descuido. Centenas de pessoas, em lugares diferentes, contando a mesma história a partir do mesmo ano é outra coisa. Ninguém somou as pendências por sistema. Somavam por pessoa.

::: limite O que não se deve concluir
O caso não mostra que sistemas erram mais do que pessoas. Mostra o que acontece quando um dos dois números é declarado correto por posição. A regra que evita a repetição é simétrica: **quem apresenta o número e quem será cobrado por ele têm acesso aos mesmos itens**. Vale para a loja de Samira no dia em que a diferença cair no bônus de alguém.
:::

O inquérito público que se seguiu dedicou o primeiro volume ao dano humano e à reparação, com dezessete histórias pessoais [@horizon2025]. Uma diferença de caixa não explicada pode ser, para quem a carrega, a coisa mais séria da vida.

## JPMorgan: dois valores para a mesma posição, e uma assinatura
Em 2012, uma unidade do JPMorgan acumulou perdas enormes com derivativos de crédito. Segundo a subcomissão do Senado dos Estados Unidos que investigou o caso, até janeiro a unidade avaliava suas posições pelo ponto médio dos preços do dia. Quando as perdas cresceram, passou a usar o extremo da faixa que lhe era mais favorável. Uma planilha interna registrava a diferença entre os dois critérios: mais de 400 milhões de dólares em cinco dias de março, e depois acima de 600 milhões [@senado2013].

Os números em conflito apareceram do lado de fora. As outras partes dos contratos calculavam valores diferentes e contestavam os do banco. Essas disputas chegaram a 690 milhões. O banco acabou pagando perto de 400 milhões com base nos valores das outras partes e continuou afirmando que os seus não estavam errados. O examinador do regulador escreveu que não entendia como se resolve uma disputa aceitando o número do outro sem admitir que o próprio estava incorreto [@senado2013].

E houve uma conferência interna. Em 10 de maio, a área de controle concluiu que as marcações eram compatíveis com as práticas do setor. Em julho, o banco refez o resultado do trimestre [@senado2013].

A lição é sobre a pergunta. "Este valor cabe na faixa aceitável?" teve resposta sim. A pergunta que pegaria o problema era outra: **o critério mudou, quando, e o que aconteceu com o resultado no mesmo dia?** Uma conciliação que só confere se cada lado seguiu alguma regra deixa passar a troca de regra. Compare os números entre si e compare cada um com o seu próprio mês passado.

A fonte é a versão de quem acusa, em audiência pública. O banco contestava parte dela. Os documentos do caso são os citados ali.

## Quando a qualidade cai, a boa notícia aparece sozinha
O Brasil conta homicídios por dois caminhos. As polícias registram ocorrências. O Ministério da Saúde lê atestados de óbito. Durante anos, comparar os dois era quase impossível, porque cada estado somava crimes diferentes. A criação de uma categoria que junta homicídio, latrocínio, lesão seguida de morte e morte por intervenção policial tornou a comparação viável, e a partir de 2013 as duas curvas se aproximaram [@bueno2020].

Parece um final feliz. O Atlas da Violência de 2024 mostra a outra metade. Entre 2012 e 2022, 131.562 pessoas tiveram morte violenta sem que o Estado dissesse a causa: acidente, suicídio ou homicídio. O estudo estima que 51.726 delas foram homicídios, o que levaria o total do período de 609.697 para 661.423 [@atlas2024, p. 14-15]. E a diferença entre a taxa estimada e a registrada **aumentou** a partir de 2018, de 1,8 para 2,8 mortes por 100 mil habitantes, em média. Parte da queda daqueles anos veio da piora do registro [@atlas2024, p. 16].

Junte os dois textos, e esta junção é nossa. Duas fontes podem se aproximar enquanto uma parte dos fatos sai da conta de uma delas, ou das duas. Acordo entre números não prova que o fato foi contado. Aqui o terceiro número precisou ser construído, com um modelo estatístico, e ele tem a sua própria incerteza.

Traga para a empresa a pergunta: **para onde vai o item que ninguém sabe classificar?** Se existe uma categoria "outros", "indefinido" ou "a verificar", ela é a primeira linha a acompanhar em qualquer conciliação. Quando ela cresce, todos os outros números melhoram sem mérito.

## Há diferença que ninguém explica, e ela pode ser dita
Os Estados Unidos medem emprego por domicílio e por empresa. Entre 1994 e 2000, já ajustadas as definições, a medida das empresas cresceu 4,5 milhões a mais do que a dos domicílios. O instituto responsável investigou durante anos. O censo de 2000 revelou que a população usada nos cálculos estava subestimada, o que explicou cerca de um terço. Para o resto, escreveram Mary Bowler e Teresa Morisi em 2006, não se achou explicação completa, nem dentro do instituto nem entre pesquisadores de fora [@bowler2006, p. 30].

Duas coisas impressionam. As equipes tinham método, gente e décadas de experiência: a primeira tentativa oficial de reconciliar as duas pesquisas é de 1962, e também terminou com resto [@bowler2006, p. 28]. E o resto foi **publicado**, com tamanho.

Compare com o que se faz na empresa: a pendência que não se explica em uma semana vira "ajuste", uma linha com o valor exato que falta. O ajuste fecha a conta e destrói a informação. Se um dia a causa aparecer, ninguém saberá que ela já tinha sido procurada.

## "Uma única versão da verdade" resolve menos do que promete
A resposta de projeto a tudo isto costuma ser um sistema central com um número oficial. A história da ideia e de quem a contestou está em [aula:glossario]. Aqui interessa o que ela faz com a investigação. O princípio tem defensores sérios. O Comitê de Basileia pede dicionário de conceitos, grau alto de automação e dados tratados com o rigor da contabilidade [@bcbs2013, par. 36-39].

Repare que o mesmo texto manda **conciliar**, e não abolir as fontes. Quem depende de um número só perde o alarme. A segunda medida independente é o que permite descobrir que a primeira quebrou, e o preço dela é conviver com uma diferença que precisa de dona.

A regra de projeto que esta aula defende: **um número por pergunta, duas medidas para os números que doem se estiverem errados, e uma ponte publicada entre elas**. Um único cálculo para tudo é bom para a apresentação e ruim para achar erro. Três cálculos soltos são o problema de Igor e Noêmia. A escolha do desenho, central ou repartido, é tema de [aula:federar].

## Quem perde quando o número é escolhido
**Quem tem o número menos prestigiado.** Se Finanças sempre vale, o Comercial aprende a não trazer o seu. A empresa ganha paz e perde a medida de procura.

**Quem está dentro da diferença.** Os 35 pedidos sem motivo são 35 pessoas. Se algumas pagaram e não foram registradas, esperam uma entrega que não sairá. Conferir a pendência primeiro pelo lado de quem pode estar sendo prejudicado é uma escolha ética, e também a mais barata: a reclamação chega antes do fechamento.

**Quem concilia.** É trabalho de fim de mês, feito em silêncio, notado só quando falta. Em muitas empresas, a mesma pessoa refaz à mão a mesma ponte todo mês, e ninguém pergunta por que ela existe. Uma causa que se repete por três meses deixou de ser investigação: é um defeito de processo, e pede conserto na origem.

# agora
## Uma tarde de investigação, hora a hora
Este roteiro serve para a primeira vez. Ele supõe que você tem acesso às duas listas e a uma pessoa de cada lado.

1. **13h. Escreva a decisão.** Que escolha depende do número, até quando, e qual é o limite dela. Sem isso, você não saberá quando parar.
2. **13h20. Ouça as duas regras.** Pergunte a cada lado que fato, que data e quem fica de fora. Uma pessoa de cada vez, para que uma não corrija a outra.
3. **14h. Tire as duas listas de novo, no mesmo minuto.** Uma parte das diferenças some aqui. Guarde os arquivos com a hora no nome.
4. **14h20. Case por identificador.** Conte quatro números: comuns, comuns com valor diferente, só em um, só no outro.
5. **15h. Olhe a forma.** Conte as sobras por dia, por loja e por valor. Procure virada de mês, bloco e proporção redonda.
6. **15h30. Dê uma causa a cada item**, pela ordem escrita. Abra cinco itens de cada causa na origem, para provar.
7. **16h30. Faça a conta de parada** com o que sobrou dos dois lados, e não com o saldo.
8. **17h. Escreva o aviso** e mostre a uma pessoa de cada lado antes de enviar.

Se uma etapa emperrar, mande o aviso com o que há. Um aviso incompleto às 17h vale mais do que um completo na semana seguinte, desde que diga o que falta.

## A conversa antes da conta
Metade da investigação é falar com pessoas que se sentem acusadas. "O seu número está errado?" produz defesa. Algumas trocas ajudam, e são prática desta aula, sem estudo que as compare.

- Em vez de "por que o seu é maior?", pergunte "**me mostra um pedido entrando na sua conta?**". A pessoa explica o trabalho dela, e a regra aparece no caminho.
- Em vez de "quem está certo?", pergunte "**que decisão você toma com esse número?**". Muitas vezes as duas decisões são legítimas, e a briga perde o assunto.
- Em vez de contar sozinha a descoberta na reunião, **avise antes** a pessoa cujo número vai mudar. Descobrir em público que se comemoraram pedidos cancelados custa caro, e a próxima diferença será escondida.

Há casos em que a dificuldade é de interesse, e não de método. Se o bônus de alguém depende do número maior, nenhuma conciliação resolve, porque a pendência é política. Diga isso com calma: "as duas contas estão feitas; falta decidir qual delas mede a meta". A decisão sobe para quem definiu a meta. Como levar o assunto sem romper está em [aula:conflitoareas] e [aula:escalar2].

E existe a situação em que você é a parte interessada. Quem produz o painel tende a defender o painel. Peça que outra pessoa abra os cinco itens de prova. O cuidado vale para o seu número mais do que para o dos outros.

## A folha de conciliação, preenchida
Esta é a folha de Samira depois de olhar os dois lados. Os números são inventados.

| Causa | Só Comercial | Só Finanças | Etiqueta | Dona e data |
|---|---|---|---|---|
| Cancelados | 70 | 0 | provada, lista anexa | encerrada |
| Feitos em nov., pagos em dez. | 38 | 0 | provada; voltam em dezembro | Samira, 4 jan. |
| Feitos em out., pagos em nov. | 0 | 25 | provada pela data | encerrada |
| Sem motivo | 35 | 0 | em aberto, 5 abertos na origem | Samira, 4 dez. |
| **Soma** | **143** | **25** | | |
| **Saldo** | **118** | | confere com 1.200 − 1.082 | |

Três detalhes fazem a folha funcionar. As duas colunas impedem que o saldo esconda o bruto. A última linha confere a própria folha: se 143 menos 25 não der a diferença original, há erro na conciliação. E cada linha em aberto tem uma pessoa e um dia.

O aviso muda com ela. "Dos 118 de diferença, 108 estão explicados" passa a ser "entre as duas listas há 168 pedidos que não coincidem; 133 têm causa, e 35 seguem em análise". A primeira frase era verdadeira e parecia melhor do que a situação.

## Uma casa por pergunta
A folha de Samira explica novembro. Em janeiro aparece outra briga, e desta vez há **três** números. "Quantos pedidos atrasaram em dezembro?" Igor tem 64 no painel do Comercial. Benta, da entrega, tem 41. O atendimento conta 90. Samira poderia conciliar de novo. Ela percebe que vai fazer isso todo mês.

A prática da autora é uma lista curta: **cada pergunta tem uma casa, onde o número é calculado, e as outras telas leem o resultado publicado**. Antes de criar um relatório, procura-se a pergunta na lista.

| Pergunta | Casa | Quem lê de lá | Por que ali |
|---|---|---|---|
| Quantos pedidos foram pagos? | Finanças | diretoria, Comercial | o dinheiro é registrado ali |
| Quantos pedidos foram feitos? | Comercial | estoque, diretoria | o clique é registrado ali |
| Quantos pedidos atrasaram? | Entrega | Comercial, atendimento | a hora da entrega é registrada ali |
| Quantas pessoas reclamaram de atraso? | Atendimento | Entrega, Comercial | a reclamação é registrada ali |
| Quantas retiradas em loja atrasaram? | **ainda não medido** | ninguém | falta registrar a hora em que o pacote fica pronto |

Repare na quarta linha. Os 90 do atendimento não eram um erro: respondiam a outra pergunta, que ganhou nome. E a última fica na lista de propósito. Zero pareceria um bom resultado, e apagar a linha pareceria esquecimento. O que escrever em uma célula sem medida está em [aula:null].

O critério da casa é o lugar onde o **fato é registrado**, e não a área que mais sofre com ele. O Comitê de Basileia pede algo próximo aos bancos: buscar uma única fonte autorizada para cada tipo de risco [@bcbs2013, par. 36]. A palavra dali é *buscar*, e a tabela por pergunta é adaptação nossa.

### A casa é também um território
Igor perde uma tela. Ele a montou em dois domingos, e nela "atraso" começa a contar um dia antes do prazo prometido, porque é quando o cliente grande telefona. Ele diz: "o número da entrega é o número de quem não quer aparecer mal".

É uma acusação, e também é um argumento. Benta calcula o atraso da própria equipe. Do lado dela, a frase é: "o Comercial promete o que não pergunta, e depois mede o meu atraso". Cada um protege uma coisa legítima. Igor protege o cliente que avisa antes. Benta protege uma equipe cobrada por prazos que não escolheu.

| Saída | A favor | Contra |
|---|---|---|
| desligar a tela de Igor | um número só, amanhã | ele perde um aviso útil e refaz a planilha em segredo |
| deixar as três telas | ninguém briga hoje | a reunião de fevereiro começa igual |
| casa na Entrega, com a regra à vista, a visão de Igor com outro nome, e conferência de fora | a pergunta tem uma resposta, e o aviso continua | dois meses de trabalho, e Benta passa a ser conferida |

Noêmia decide pela terceira. "Pedidos atrasados" mora na Entrega. A conta de Igor vira "**pedidos em risco de atraso**", sai do mesmo registro e continua sendo dele. E Samira sorteia vinte pedidos por mês para conferir na origem, porque quem calcula o número sobre o próprio trabalho não deveria ser a única a olhá-lo. Benta não gostou da última parte. Aceitou quando soube que a conferência também mostraria quantos prazos o Comercial tinha prometido sem perguntar.

O preço fica escrito. Por dois meses, as duas telas convivem, com data para acabar. E uma casa só tem um risco: se ela errar, todo mundo erra igual e com convicção. É por isso que a regra de projeto desta aula guarda uma segunda medida para os números que doem.

::: exercicio Escolha a casa
"Quantas pessoas participaram do treinamento?" é respondida por três áreas: pessoal conta inscrições, a plataforma de cursos conta quem abriu a aula, e cada gerência conta quem diz ter terminado. Escreva a lista de casas, com pelo menos duas perguntas, e a frase que diria à gerência que vai perder a planilha.
:::
::: solucao
Uma versão. "Quantas pessoas se inscreveram?" mora em pessoal. "Quantas abriram a aula?" mora na plataforma. "Quantas concluíram?": ainda não medido, porque a plataforma não registra o fim; falta ligar o registro, com data. À gerência: "a sua planilha mostrou que ninguém media a conclusão. Quando o registro existir, você lê de lá e deixa de contar à mão. Até lá, o seu número continua, com o nome *conclusão informada pela equipe*".

**Correção, de 0 a 5.** Separa perguntas em vez de eleger um número (2). Dá a casa pelo lugar do registro (1). Mantém o que não é medido, com o que falta (1). Reconhece a planilha e diz o que acontece com ela (1).
:::

**Um degrau acima.** Quem é principal lê a lista procurando a casa cujo dono é também quem é cobrado pelo número. Nessas linhas, pede uma conferência de fora desde o começo, igual para todas as áreas, para que não pareça suspeita de uma pessoa. Uma diretora olha para a planilha escondida e pergunta que necessidade ela atendia. Em geral, a resposta é uma pergunta que ninguém pôs na lista.

## Quando não conciliar
Há diferenças que não merecem uma tarde. Deixe-as em paz, por escrito, em três situações.

**Nenhuma decisão usa os dois.** Um relatório que ninguém abre pode divergir em paz. A pergunta melhor é por que ele ainda existe, assunto de [aula:vaidade].

**A faixa bruta não alcança o limite.** A conta de parada já respondeu. Registre a pendência e siga.

**Um dos números vai acabar em breve.** Se o sistema antigo será desligado em dois meses, concilie o que precisa migrar, e não o histórico inteiro.

O contrário também vale. Dinheiro de outras pessoas, remédio, direito e punição pedem conciliação mesmo quando o total é pequeno. Ali, o limite é um item.

## Exercícios, do reconhecimento à demonstração
::: exercicio 1. Que tipo de diferença é esta?
Diga a família de causa mais provável e o teste que você faria. (a) A diferença é de 40 em janeiro, −40 em fevereiro e 3 em março. (b) O total de um sistema é sempre 1,12 vez o do outro. (c) A diferença inteira está em pedidos carregados entre 2h e 3h do dia 14.
:::
::: solucao
(a) Data: troca de sinal no mês seguinte. Teste: os itens de janeiro reaparecem em fevereiro? (b) Unidade ou cálculo, como imposto ou frete incluídos. Teste: refaça um item à mão com e sem os 12%. (c) Falha de carga. Teste: conte os registros desse lote na origem e no destino. Em (a), o saldo do trimestre é quase zero, e quem olhasse só o trimestre não veria nada.
:::

::: exercicio 2. O tamanho do que se esconde
Dois sistemas têm 5.000 e 4.980 registros. Casando por identificador, 4.900 são comuns. Calcule o saldo, o bruto e quantos registros cada lado tem sozinho. Que frase você evitaria no relatório?
:::
::: solucao
Só no primeiro: 100. Só no segundo: 80. Saldo: 20. Bruto: 180, nove vezes o saldo. A frase a evitar é "divergência de 0,4%". Ela divide 20 por 5.000. Os registros que não coincidem são 180 em 5.080 registros distintos, 3,5%.
:::

::: exercicio 3. Duas concordâncias
O painel da diretoria e o relatório do gerente mostram 7.412 clientes. Os dois leem a mesma tabela. A área de cobrança, com um sistema separado, mostra 7.390. Qual comparação ensina mais sobre a qualidade do número, e por quê?
:::
::: solucao
A segunda. O painel e o relatório têm correlação de erro perto de 1: coincidiriam mesmo com a tabela errada. A coincidência prova que os dois leram direito, e nada além disso. A cobrança erra por outros caminhos. A diferença de 22 é pequena e é informativa, porque podia ter sido grande. Falta casar os clientes: 22 é um saldo.
:::

::: exercicio 4. Três medidores
Um balanço exige $x_1 = x_2 + x_3$. As medidas são 200, 120 e 74, com desvios típicos 3, 2 e 1. Diga se a falta parece erro grosseiro e ajuste, se for o caso.
:::
::: solucao
Falta: $200 - 120 - 74 = 6$. Soma das variâncias: $9 + 4 + 1 = 14$, cuja raiz é 3,74. A falta equivale a 1,6 desvio: grande, mas comum o bastante para ajustar com aviso. Ajustes: $x_1 = 200 - 9 \times 6/14 = 196{,}14$; $x_2 = 120 + 4 \times 6/14 = 121{,}71$; $x_3 = 74 + 6/14 = 74{,}43$. Confira: $121{,}71 + 74{,}43 = 196{,}14$. O medidor mais confiável mexeu menos.
:::

::: exercicio 5. Quando a média piora
Dois números medem a mesma coisa. O primeiro tem erro de variância 1. O segundo, de variância $k$. Os erros são independentes e sem viés. Para que valores de $k$ a média simples é pior do que usar só o primeiro? E qual combinação é sempre a melhor?
:::
::: solucao
A média simples tem variância $(1+k)/4$. Ela supera 1 quando $k > 3$. Com um segundo número muito ruim, "ficar no meio" estraga o bom. A melhor combinação $w x + (1-w) y$ minimiza $w^2 + (1-w)^2 k$. Derivando: $2w - 2(1-w)k = 0$, logo $w = k/(1+k)$. A variância fica $k/(1+k)$, que é menor do que 1 para todo $k$ finito e positivo. Uma fonte ruim ainda ajuda, desde que receba o peso que merece. Se os erros forem correlacionados, essa conta muda.
:::

## Um caso de qualificação: a campanha de vacinação
::: exercicio Duas contagens e um repasse
Um município fictício encerrou a campanha de outubro. As unidades de saúde somam **9.150** doses aplicadas. O sistema estadual mostra **8.400**. O estado paga um incentivo se a cobertura chegar a 90% da população-alvo, que é de 10.000 pessoas. A equipe de dados apurou:

- 410 doses de outubro foram digitadas em novembro. As unidades as contam em outubro, e o sistema, em novembro.
- 260 doses foram aplicadas a moradores de outros municípios. As unidades contam onde a dose foi aplicada, e o sistema, onde a pessoa mora.
- 120 registros estão repetidos nas fichas das unidades.

A secretária quer enviar 9.150. O contador quer enviar 8.400. A reunião é amanhã. Diga se a conta fecha, qual número responde à regra do incentivo, o que ainda precisa ser visto e o que você escreve hoje.
:::
::: solucao
**A conta passa do ponto.** A diferença é 750, e as causas somam $410 + 260 + 120 = 790$. Sobram 40 *negativos*: as causas explicam mais do que existe. Isso não é "quase bateu". É sinal de que há itens em duas causas. Se 40 dos registros repetidos forem de moradores de fora, eles foram descontados duas vezes, e $790 - 40 = 750$ fecha.

**Confira pelo outro lado.** Tirando das unidades os repetidos e os de fora, com 40 em comum: $9.150 - 260 - 120 + 40 = 8.810$. Somando ao sistema as doses atrasadas: $8.400 + 410 = 8.810$. Os dois caminhos chegam ao mesmo lugar. A hipótese dos 40 ainda precisa ser vista nas fichas.

**A decisão depende da regra, e não da conta.** Se o incentivo mede moradores vacinados, o número é 8.810. Mesmo sem conhecer a sobreposição, ele fica entre 8.770, sem nenhum item em comum, e 8.890, com os 120 repetidos todos entre os de fora. Em qualquer caso, abaixo de 9.000. Não atinge. Se a regra mede doses aplicadas no município, são $9.150 - 120 = 9.030$. Atinge por 30. A pergunta que resolve a reunião está no texto da norma, e não nas planilhas.

**O que se escreve hoje.** "Aplicamos 9.030 doses em outubro, das quais 8.810 em moradores, segundo a apuração até aqui. Nem 9.150 nem 8.400 devem ser enviados: o primeiro tem 120 repetições, e o segundo ainda não traz 410 doses digitadas em novembro. Estamos confirmando 40 registros que parecem estar em duas listas. A regra do incentivo define qual dos dois vale; a consulta ao estado foi feita hoje."

**Critérios de correção.** Nota alta para quem percebe que somar demais é um problema, confere pelos dois lados, mostra que a decisão não depende dos 40 em uma das leituras e pede a norma. Nota média para quem escolhe 8.810 sem olhar a regra. Nota baixa para quem propõe a média, 8.775, ou envia 9.150 porque favorece o município. Há uma segunda resposta defensável: enviar 8.400 com a ressalva das 410, se o prazo impedir a correção e o sistema aceitar retificação.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Relatar o bruto, em vez do saldo, muda o que as pessoas fazem com uma divergência?

**Método.** Um experimento com questionário. Cada participante lê o caso de uma loja e decide se investiga, publica ou espera. Metade recebe "diferença sem explicação: 10 pedidos". A outra metade, "35 de um lado e 25 do outro, saldo de 10". A situação é a mesma. Sorteie quem lê cada versão e registre o plano de análise antes.

**Dado.** Duzentas pessoas por grupo permitem enxergar uma diferença de cerca de 14 pontos percentuais em uma decisão que divide a sala ao meio, com 80% de chance.

**Ameaças.** É um caso no papel, sem chefe e sem prazo. Quem trabalha com contabilidade pode já saber a resposta: registre a profissão. A versão longa tem mais texto, e parte do efeito pode vir disso: inclua um terceiro grupo com uma frase neutra do mesmo tamanho.

# lembrar
## O que está firme e o que é escolha
**Provado.** O saldo nunca é maior que o bruto, e só o iguala quando toda a pendência está de um lado. Duas fontes com erros correlacionados concordam mais e, combinadas, acertam menos. A falta de um balanço se reparte pela variância, quando os erros são miúdos e sem viés.

**Documentado.** Diferenças grandes entre estatísticas públicas caem muito quando a regra certa é aplicada: comércio entre Canadá e China, emprego formal no Brasil. Algumas resistem a décadas de gente competente. E uma regra que atribui culpa antes de investigar já destruiu vidas.

**Medido em experimento, em outro contexto.** Dizer a incerteza em números custa pouca confiança. Fontes repetidas convencem tanto quanto fontes independentes. Investigamos mais o que nos desagrada. Nada disso foi medido em reuniões de empresa, até onde esta busca alcançou.

**Escolha desta aula.** Uma causa por item, por ordem escrita. A folha de duas colunas. Parar pela faixa bruta. Publicar os dois números com a ponte. São regras defensáveis, e outra equipe pode preferir outras.

## Debates que continuam
::: debate Um número oficial ou dois à vista?
**A favor de um.** Conflito cansa, consome reunião e corrói a autoridade de quem publica. Um painel com dois valores será citado pela metade, pelo lado que convém.

**A favor de dois.** O segundo número é o alarme. Escondê-lo não acaba com a divergência, e quando alguém de fora a encontra o dano é maior.

**Onde a evidência ajuda.** Os estudos sobre aversão ao conflito explicam o desconforto. Os de incerteza sugerem que dizer a dúvida com tamanho custa pouco. Nenhum testou a situação exata: uma empresa que publica duas medidas com uma ponte. A posição desta aula é publicar um número em destaque para cada pergunta, com a ponte a um clique.
:::

::: debate Ajustar os dados ou só registrar a diferença?
A engenharia ajusta: devolve valores que fecham o balanço. A contabilidade desconfia de ajuste sem documento. As duas têm motivo. O ajuste da engenharia vale quando há um modelo do erro de cada medidor e a falta cabe nele. Vendas e pagamentos não têm isso, e ajustar ali seria inventar pedidos. Diego Menezes, em tese da UFRJ, reviu 50 estimadores para fazer o ajuste sem que um erro grosseiro contamine o resto [@menezes2021, resumo]. O problema de separar erro miúdo de erro grosseiro segue ocupando a área quarenta anos depois.
:::

## Perguntas em aberto
::: aberto Quanto erro existe por trás de um total que bate?
Os estudos de estoque sugerem que muito, e discordam sobre como medir. **Como investigar:** em uma empresa, sorteie fechamentos em que os totais coincidiram e case os itens. Meça a razão entre bruto e saldo. **Ameaça:** quem aceita o estudo costuma ser quem já cuida bem dos dados. **Mudaria a conclusão desta aula** encontrar bruto quase igual ao saldo na maioria dos casos: comparar totais voltaria a ser uma boa triagem.
:::

::: aberto A correção chega a quem usou o número errado?
Os efeitos medidos em laboratório dependem do modo de combiná-los, e os autores e seus críticos ainda discutem isso na revista [@chanreply2025]. **Como investigar:** depois de uma correção real, conte em que apresentações e planilhas o número antigo ainda aparece, uma semana e um mês depois. **Dado:** a busca interna de documentos, com autorização. **Ameaça:** cópias pessoais ficam fora da vista.
:::

::: aberto Ferramentas automáticas acham a causa ou só o sintoma?
Um programa casa milhões de itens e aponta os que sobram. Dar a causa exige conhecer a regra dos dois lados. O estudo de caso da UnB usou inteligência artificial para triagem [@pinheiro2026]. **Como investigar:** dê a uma ferramenta cem divergências já resolvidas por pessoas, com a causa escondida, e compare. Conte à parte os casos em que ela inventou uma causa plausível. **Ameaça:** se as causas estiverem descritas em algum documento que ela leu, o teste mede memória.
:::

## Leve isto para a segunda-feira
Escolha um número que aparece em dois lugares da sua empresa. Não precisa haver briga.

- Peça as duas listas, e não os dois totais.
- Conte quantos itens estão só de um lado e só do outro. Escreva os dois valores.
- Escolha a maior causa e prove com cinco itens abertos na origem.
- Pergunte quem seria cobrado se a diferença fosse tratada como erro. Essa pessoa consegue ver os itens?
- Escreva quatro frases: que número vale para quê, quem decidiu, o que falta e quando haverá notícia.

Se os dois totais já batem, faça mesmo assim. É o único jeito de descobrir se eles concordam ou se coincidem.
