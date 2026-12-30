# ideia
## "Quanto custa?" pede uma decisão, e raramente diz qual
Gil perguntou quanto custa, e Renata respondeu 60 mil. As palavras eram claras, e mesmo assim eles não estavam falando da mesma coisa. Noemi quer reservar verba. Ravi quer saber se pode crescer. Gil quer ver se ela sabe o que faz a conta mudar. Um valor só atende, no máximo, à primeira pessoa.

O desencontro também existe do lado de quem responde. Magne Jørgensen perguntou a 42 empresas de software e a 423 pessoas que desenvolvem programas o que elas queriam dizer com "estimativa". Havia grande variedade de sentidos: o valor mais provável, um valor com folga, o melhor caso. E, com frequência, ninguém dizia qual deles estava usando [@jorgensen2014]. O estudo trata de esforço em projetos, e não de conta de nuvem. A lição atravessa: antes de discutir se o número está certo, combine o que ele é.

As três partes da resposta de um minuto respondem a três decisões. A **unidade** serve a quem planeja crescimento. O **motor** e a **faixa** servem a quem precisa saber o tamanho do risco. A **alavanca** serve a quem pode mudar alguma coisa hoje. Você não sabe qual dessas pessoas está ouvindo, e muitas vezes ela também não disse. Por isso as três vão juntas.

## De onde vem a ideia de um motor do custo
A palavra técnica é **direcionador de custo**. Ela ganhou força na contabilidade a partir dos anos 1980. As fábricas dividiam os gastos gerais por horas de máquina ou de trabalho, como se tudo crescesse com o volume. Só que muito do gasto crescia com outra coisa: a variedade de produtos, o número de preparações, os pedidos pequenos. Valdirene Gasparetto reconstrói essa história em uma dissertação da Universidade Federal de Santa Catarina sobre como escolher direcionadores [@gasparetto1999, p. 15].

A mesma obra apresenta uma segunda família, voltada para a estratégia. Os direcionadores **estruturais** nascem de escolhas grandes: escala, escopo, experiência, tecnologia, complexidade. Os de **execução** dependem de fazer bem o que foi escolhido: usar a capacidade, organizar o espaço, envolver quem trabalha [@gasparetto1999, p. 38].

Essa divisão ajuda muito em uma entrevista de arquitetura. "Transmitir vídeo em vez de texto" é estrutural: o desenho decide, e desfazer custa caro. "Qualidade padrão alta demais" é de execução: muda em uma tarde. Quando alguém pergunta o que move o custo, diga também **de que tipo** é o motor. O primeiro tipo se discute antes de construir. O segundo, toda semana.

Quem estima programas públicos usa a palavra de um jeito mais simples. O guia do órgão de auditoria do Congresso dos Estados Unidos sugere achar os principais direcionadores pela parte que cada elemento ocupa no total, e variar justamente esses [@gao2020, p. 136]. Fatia grande primeiro. A aula vai mostrar que a fatia, sozinha, também engana.

::: definicao Motor, alavanca e faixa, nesta aula
**Motor:** a entrada cuja variação plausível mais muda o total. **Alavanca:** a entrada que alguém na sala consegue mudar, com um custo e um prazo. **Faixa:** o menor e o maior total que você defende, com a regra usada para chegar às pontas. O motor é uma propriedade da conta. A alavanca é uma propriedade de **quem decide**.
:::

## O motor e a alavanca podem ser coisas diferentes
No caso da escola, os dois coincidem: os GB por hora mexem mais na conta e estão sob controle do desenho. É uma sorte do exemplo. Veja as quatro combinações.

| | Alguém pode mudar | Ninguém ali pode mudar |
|---|---|---|
| **Mexe muito** | Comece por aqui: qualidade do vídeo | Avise e proteja-se: número de alunos |
| **Mexe pouco** | Deixe para depois: tempo de guarda dos avisos | Cite só se perguntarem: taxa do boleto |

A caixa perigosa é a de cima, à direita. O número de alunos mexe de 45 a 90 mil, e a escola não quer menos alunos. Quem responde "o motor é a quantidade de alunos" diz a verdade e não ajuda. A frase precisa continuar: "...e como não vamos reduzir isso, a proteção é um teto por aluno".

```svg alt="Barra de um minuto dividida em cinco pedaços: unidade e total, motor, faixa e regra, alavanca, aviso e pergunta" legenda="O minuto da aula, com perto de cem palavras. Os pedaços maiores são o motor e a faixa: é deles que sai a decisão. Os tempos são uma sugestão."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="10" y="14" width="60.333333333333336" height="20" rx="4" fill="#34d399"/><rect x="73.33333333333334" y="14" width="92.0" height="20" rx="4" fill="#fb8b8b"/><rect x="168.33333333333334" y="14" width="92.0" height="20" rx="4" fill="#6aaeff"/><rect x="263.33333333333337" y="14" width="73.0" height="20" rx="4" fill="#c084fc"/><rect x="339.33333333333337" y="14" width="47.666666666666664" height="20" rx="4" fill="#facc15"/><circle cx="18" cy="61" r="7" fill="#34d399"/><text x="34" y="66" font-size="15" text-anchor="start" fill="#a9b7c6">0 a 10 s</text><text x="116" y="66" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">unidade e total</text><text x="392" y="66" font-size="15" text-anchor="end" fill="#e6edf3">&quot;um dólar por aluno&quot;</text><circle cx="18" cy="99" r="7" fill="#fb8b8b"/><text x="34" y="104" font-size="15" text-anchor="start" fill="#a9b7c6">10 a 25 s</text><text x="116" y="104" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">motor</text><text x="392" y="104" font-size="15" text-anchor="end" fill="#e6edf3">&quot;o que move é o GB&quot;</text><circle cx="18" cy="137" r="7" fill="#6aaeff"/><text x="34" y="142" font-size="15" text-anchor="start" fill="#a9b7c6">25 a 40 s</text><text x="116" y="142" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">faixa e regra</text><text x="392" y="142" font-size="15" text-anchor="end" fill="#e6edf3">&quot;de 12 a 34 mil&quot;</text><circle cx="18" cy="175" r="7" fill="#c084fc"/><text x="34" y="180" font-size="15" text-anchor="start" fill="#a9b7c6">40 a 52 s</text><text x="116" y="180" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">alavanca</text><text x="392" y="180" font-size="15" text-anchor="end" fill="#e6edf3">&quot;a qualidade padrão&quot;</text><circle cx="18" cy="213" r="7" fill="#facc15"/><text x="34" y="218" font-size="15" text-anchor="start" fill="#a9b7c6">52 a 60 s</text><text x="116" y="218" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">aviso e pergunta</text><text x="392" y="218" font-size="15" text-anchor="end" fill="#e6edf3">&quot;abro a conta?&quot;</text></svg>
```

## Quanto cabe em sessenta segundos
Vanessa Martins e Cláudia de Andrade mediram a fala de 594 brasileiros fluentes, de crianças a pessoas com mais de 90 anos. Contando as pausas, as médias dos grupos adultos ficaram entre 95 e 119 palavras por minuto [@martins2008, p. 10]. As pessoas falavam a partir de uma figura, sem ensaio. Em um texto decorado, a velocidade seria outra.

Então o seu minuto tem perto de **cem palavras**. A resposta que fecha a primeira passada tem menos de sessenta. Ela cabe em meio minuto, e isso é uma qualidade: sobra tempo para respirar, para um exemplo e para a outra pessoa interromper.

Falar mais depressa não resolve. Christophe Coupé e colegas gravaram 170 pessoas lendo os mesmos textos em 17 línguas. Umas línguas têm sílabas mais ricas e são faladas mais devagar, outras fazem o contrário. A quantidade de informação por segundo ficou parecida em todas, perto de 39 bits [@coupe2019]. Os autores veem aí um equilíbrio entre quem fala e quem processa. Se esse limite existe entre línguas, é razoável suspeitar que atropelar as palavras não entregue mais conteúdo a quem ouve. Essa suspeita é da aula. O português não estava na amostra.

A conclusão prática é de orçamento. Com cem palavras, cada número novo disputa lugar com os outros. Quatro números é muito. Escolha.

## O que fica com as aulas vizinhas
Aqui o assunto é a **fala**: escolher o que dizer sobre custo em um minuto, e aguentar as perguntas seguintes. Montar a estimativa e medir o peso de cada suposição está em [aula:premissas]. Escolher e calcular a unidade, em [aula:unitario]. O custo inteiro, com pessoas, saída e prazo, em [aula:tco]. Quanto cobrar de confiança de uma faixa, em [aula:faixa]. Em que ordem mexer para gastar menos, em [aula:otimizar]. Por que mover dados custa, em [aula:egresscusto]. A mesma técnica de um minuto, aplicada a normas, está em [aula:regula60].

# imagine
## Onde o táxi ensina e onde ele engana
**Onde acerta.** O taxímetro mostra o total, e a pessoa esperta olha para o que o faz andar. A faixa "entre 18 e 30" informa mais do que "uns 24", porque diz que o trânsito pode dobrar a espera.

**Onde engana.** No táxi, quem paga é quem decide descer antes. Em uma empresa, quase nunca. Quem escolhe a qualidade do vídeo é o time de produto, quem recebe a conta é outra área, e quem sente a imagem ruim é a aluna. A alavanca só existe se a pessoa certa estiver com a mão nela.

**O que esconde.** O preço por quilômetro do táxi é um só. O da nuvem costuma cair por faixas de volume, e muda conforme o caminho que o dado faz. Em "Veja acontecer", a mesma quantidade de vídeo terá quatro preços oficiais diferentes.

# preveja
## "Um número exato mostra que fiz a conta"
Dizer 59.840 em vez de 60 mil parece mais competente. Às vezes, funciona. Charles Zhang e Norbert Schwarz mostraram que as pessoas tomam a unidade fina como sinal de precisão: a mesma estimativa em dias parece mais confiável do que em um ano redondo. O efeito some quando quem ouve duvida que a pessoa esteja cooperando [@zhang2011].

Com quem entende do assunto, o tiro pode voltar. David Loschelder e colegas testaram ofertas de abertura em cinco experimentos com 1.320 pessoas, entre leigos e profissionais de imóveis, joias, carros e contratação. Para leigos, quanto mais exato o número, mais ele puxava a resposta. Para profissionais, isso valia até certo ponto. Exatidão demais passava a parecer **falta de competência**, a não ser que viesse com uma justificativa [@loschelder2016].

Quem conduz uma entrevista de arquitetura é, em geral, profissional. Um valor com cinco algarismos sobre um sistema que não existe convida à pergunta "e como você sabe os 840?". São estudos de negociação, e a ponte para a entrevista é da aula.

## "Arredondar joga informação fora"
Na planilha, sim. Na cabeça de quem ouve, pode ser o contrário. Huy Anh Nguyen, Jake Hofman e Daniel Goldstein deram a leitores notícias com números exatos ou redondos, em um experimento com plano registrado antes. Quem leu os **redondos** aproximou melhor, depois, os valores exatos. Quem leu os exatos se saiu pior [@nguyen2022].

A explicação proposta é o custo de processar muitos dígitos. O minuto falado é mais cruel que a leitura, porque ninguém volta a linha. Mais adiante, a aula prova quanto se perde ao arredondar para dois algarismos. É menos do que parece.

## "Dizer por aluno é só outra forma de dizer"
Não é, e foi medido. John Gourville estudou o que acontece quando um gasto é apresentado em pedaços pequenos, como "centavos por dia", no lugar do total do ano. A pessoa passa a comparar com um café, e não com uma viagem, e aceita mais [@gourville1998]. A quantia é idêntica. O que muda é a **vizinha** que vem à memória.

Isso torna "3 por aluno" uma frase poderosa e perigosa. Ela ajuda Ravi a planejar turmas. Também faz 60 mil por mês soar como um pão de queijo. A regra desta aula: diga a unidade **e** o total, na mesma respiração. Quem ouve escolhe com qual dos dois comparar.

## "Todo mundo sente a diferença entre milhões e bilhões"
Christina Boyce-Jacino e colegas fizeram quatro estudos sobre gastos públicos. Com valores nacionais, os participantes distinguiam mal entre programas caros e baratos. Com os mesmos valores divididos por habitante, melhoravam. Em um dos testes, 401 pessoas ordenaram oito programas. De 28 pares possíveis, acertaram em média 19,2 na versão por pessoa e 17,9 na versão nacional [@boycejacino2022].

O detalhe revelador veio na repetição. Os autores trocaram "por pessoa" por uma unidade estranha, o custo da cúpula de um prédio famoso. A melhora continuou: 19,9 contra 18,3 [@boycejacino2022]. O que ajudou, então, foi **diminuir o número**, e não torná-lo pessoal. O ganho é real e pequeno, de pouco mais de um par em 28. Unidade boa não faz milagre.

Junte com a seção anterior, e aparece uma tensão honesta. Reduzir a escala ajuda a **comparar** e também ajuda a **aceitar**. A mesma ferramenta informa e amacia.

## "Se rende o dobro, gasta metade, e isso todo mundo vê"
Aqui está uma armadilha que ninguém costuma avisar. Uma página de ajuda da Netflix, lida em 30 de dezembro de 2026, descreve o consumo de dois jeitos. Para o navegador, em GB **por hora**: até 1 GB em definição padrão, até 3 em alta, até 7 em altíssima. Para o celular, em horas **por GB**: cerca de 4 no modo automático e cerca de 6 no modo econômico [@netflix2026].

De 4 para 6 horas por GB parece um ganho e tanto. Vire a fração: são 0,25 e 0,17 GB por hora. A economia é de 0,08 GB por hora. Agora saia de alta para padrão no navegador: 3 para 1, uma economia de 2 GB por hora, vinte e quatro vezes maior.

Bart de Langhe e Stefano Puntoni mostraram que as pessoas erram justamente nisso. Diante de medidas de rendimento, como megabits por segundo, elas supervalorizam melhorias em quem já rende muito, e pagam mais por elas. O erro diminui quando a informação vem em uma medida **proporcional** ao que se quer economizar [@delanghe2016, p. 396].

A regra para o seu minuto: ponha o gasto em cima e a unidade embaixo. GB por hora, custo por aluno, minutos por atendimento. "Alunos por real" soa bem e faz as contas de cabeça saírem tortas.

## "O primeiro número que eu disser vai grudar para sempre"
É um medo razoável, e o tamanho do efeito fora do laboratório pede calma. Jørgensen e Stein Grimstad pagaram 46 empresas de vários países para estimar cinco projetos de software. Por sorteio, algumas receberam informação enganosa, como a de que o cliente esperava gastar pouco. Os efeitos existiram, e foram **muito menores** do que os dos experimentos de laboratório parecidos [@jorgensen2011].

Portanto, dizer um valor de base não condena a conversa. O que a condena é dizê-lo sem a faixa e sem o que está dentro dele. O caso do parlamento escocês, em "Quebre de propósito", mostra como isso acontece.

# rodar
## A faixa de Renata deixa um terço das combinações de fora
Renata disse "de 30 a 100 mil". A regra dela era mudar uma entrada por vez. Gil achou o buraco com uma conta. Vamos ver o buraco inteiro.

Cada entrada tem três valores: o menor, o de base e o maior. São $3 \times 3 \times 3 = 27$ combinações. O programa calcula todas.

```python rodar
from itertools import product

alunos = (15, 20, 30)  # mil
horas = (8, 10, 14)  # por aluno, no mês
gb = (0.6, 1.2, 2.0)  # por hora
preco = 0.25  # por GB, inventado

contas = [a * h * g * preco for a, h, g in product(alunos, horas, gb)]
fora = [c for c in contas if c < 30 or c > 100]
print("combinações:", len(contas))
print(f"menor: {min(contas):.0f} mil   maior: {max(contas):.0f} mil")
print("fora da faixa de 30 a 100:", len(fora))
print("acima de 100:", sum(c > 100 for c in contas))
```

A conta vai de 18 a 210 mil, e nove das 27 combinações caem fora da faixa dita. As pontas não são um acidente deste caso. Em uma multiplicação, quando tudo sobe junto, os fatores se multiplicam: $1{,}5 \times 1{,}4 \times 1{,}67 = 3{,}5$ vezes a base.

Isso não quer dizer que um terço dos **futuros** esteja fora. As 27 combinações não têm a mesma chance, e valores extremos juntos são raros quando as entradas não têm relação. Só que, aqui, elas têm. O mês de prova traz mais alunos, e cada um assiste mais. Como dar chances a isso está em [aula:premissas]. No seu minuto, o que cabe é a regra: "essa faixa muda uma coisa por vez; se alunos e horas subirem juntos, passa de 100".

O guia de estimativas do governo dos Estados Unidos faz o mesmo aviso. A análise de sensibilidade não dá uma ideia completa da faixa possível, porque examina o efeito de um fator de cada vez [@gao2020, p. 137].

```svg alt="Duas barras na mesma escala: a faixa de uma entrada por vez vai de 30 a 100 e a de todas juntas vai de 18 a 210; a base é 60" legenda="As duas saem da mesma folha. A azul é a que Renata disse; a vermelha é a que Gil encontrou. Diga sempre qual regra você usou."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="10" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Total por mês, em mil</text><text x="20" y="56" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">uma entrada por vez</text><rect x="69.1" y="66" width="114.5" height="26" rx="5" fill="#6aaeff"/><text x="75.1" y="85" font-size="15" text-anchor="start" fill="#14181d" font-weight="700">30</text><text x="177.6" y="85" font-size="15" text-anchor="end" fill="#14181d" font-weight="700">100</text><text x="20" y="126" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">todas juntas</text><rect x="49.5" y="136" width="314.2" height="26" rx="5" fill="#fb8b8b"/><text x="55.5" y="155" font-size="15" text-anchor="start" fill="#14181d" font-weight="700">18</text><text x="357.6" y="155" font-size="15" text-anchor="end" fill="#14181d" font-weight="700">210</text><path d="M118 68V178" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="118.18181818181819" y="198" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">base: 60</text></svg>
```

## A mesma aula, com preço de tabela
Até aqui o preço era inventado: 0,25 por GB. Vamos trocá-lo por preços oficiais, em dólares, e perguntar quanto custa levar 240 mil GB em um mês até pessoas no Brasil. Os valores foram lidos em 30 de dezembro de 2026, sem imposto, sem desconto negociado, sem franquia gratuita e sem contar pedidos, armazenamento ou processamento. Tratamos GB e GiB como iguais, o que muda pouco e simplifica a leitura.

| Caminho | Preço por GB, da primeira à última faixa usada | 240 mil GB |
|---|---|---|
| AWS, saída direta da região de São Paulo [@awsdt2026] | de 0,150 a 0,114 | US\$ 29,9 mil |
| AWS, rede de entrega CloudFront, América do Sul [@awscf2026] | de 0,110 a 0,080 | US\$ 21,6 mil |
| Google, rede de entrega Cloud CDN, América do Sul [@gcpcdn2026] | de 0,09 a 0,05 | US\$ 13,8 mil |
| Azure, saída da América do Sul pela rede da Microsoft [@azurebw2026] | de 0,181 a 0,160 | US\$ 40,2 mil |

A mesma aula, os mesmos alunos, e quase três vezes de diferença entre as pontas. **Isto não é um ranking de fornecedores.** As linhas comparam serviços diferentes: duas são saída direta e duas são redes de entrega, que guardam cópias perto de quem assiste e cobram também por outras coisas, como o enchimento das cópias. Cada empresa tem outras opções e outros descontos. As duas linhas da mesma empresa já mostram o ponto que interessa: o **caminho** muda a conta.

E isso revela um motor que não estava na folha de Renata. Ela variou alunos, horas e GB, e tratou o preço como fixo. O preço por GB é uma entrada, com faixa própria. Ao escolher por onde o vídeo sai, o desenho mexe nela.

```svg alt="Quatro barras: 13,8, 21,6, 29,9 e 40,2 mil dólares para a mesma quantidade de dados" legenda="Verde: rede de entrega. Amarelo: saída direta. São serviços diferentes, e a figura não elege um fornecedor: mostra que o caminho é uma entrada da conta. Tabelas públicas lidas em 30/12/2026."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="10" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">240 mil GB no mês, em mil dólares</text><text x="10" y="54" font-size="15" text-anchor="start" fill="#b9c5d2">Google, rede de entrega</text><text x="390" y="54" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">13,8</text><rect x="10" y="61" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="61" width="130.4" height="14" rx="4" fill="#34d399"/><text x="10" y="104" font-size="15" text-anchor="start" fill="#b9c5d2">AWS, rede de entrega</text><text x="390" y="104" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">21,6</text><rect x="10" y="111" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="111" width="204.2" height="14" rx="4" fill="#34d399"/><text x="10" y="154" font-size="15" text-anchor="start" fill="#b9c5d2">AWS, saída direta</text><text x="390" y="154" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">29,9</text><rect x="10" y="161" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="161" width="282.6" height="14" rx="4" fill="#facc15"/><text x="10" y="204" font-size="15" text-anchor="start" fill="#b9c5d2">Azure, saída direta</text><text x="390" y="204" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">40,2</text><rect x="10" y="211" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="211" width="380.0" height="14" rx="4" fill="#facc15"/></svg>
```

A frase para a sala: "Pela tabela pública de dezembro de 2026, 240 mil GB por mês até a América do Sul custam de 14 a 40 mil dólares, conforme o caminho. Então eu decidiria o caminho antes de discutir a qualidade do vídeo".

## A escada de preços devolve menos do que a alavanca promete
Renata disse que baixar de 1,2 para 0,9 GB por hora poupa 25%. Com preço único, sim. Com a tabela da rede de entrega da AWS, a conta cai de 21,6 para 16,8 mil dólares: 22%. O pedaço que faltou não sumiu por acaso.

::: teorema Com preço que cai por volume, o corte rende menos que a proporção
Seja $C(q)$ o custo de $q$ unidades, com $C(0) = 0$ e preço de cada unidade adicional que nunca sobe com o volume. Para $0 < f < 1$, vale $C(fq) \ge f\,C(q)$. Reduzir o volume a uma fração $f$ economiza, no máximo, a fração $1 - f$ da conta.
:::

::: demonstracao
Escreva $p(x)$ para o preço da unidade de posição $x$, com $p$ que não cresce. Então $C(q) = \int_0^q p(x)\,dx$. Troque a variável, $x = y/f$ com $y$ de 0 a $fq$: $C(q) = \int_0^{fq} p(y/f)\,\frac{dy}{f}$. Como $y/f \ge y$ e $p$ não cresce, $p(y/f) \le p(y)$. Logo $C(q) \le \frac{1}{f}\int_0^{fq} p(y)\,dy = \frac{1}{f}\,C(fq)$, que é a desigualdade pedida. A economia relativa é $1 - C(fq)/C(q) \le 1 - f$.
:::

Quem corta perde primeiro as unidades **mais baratas**, as do fim da fila. O contrário também vale: quando a escola crescer, o dobro de alunos custará um pouco menos que o dobro. As duas frases cabem na resposta e mostram que você leu a tabela.

Há exceções. Se existir uma franquia gratuita no começo, o preço da primeira faixa é zero e depois **sobe**. A hipótese do teorema falha, e cortar pode render mais do que a proporção. Leia a primeira linha da tabela antes de prometer.

## O motor muda quando o sistema cresce
A folha de Renata não tem gente. Ponha uma pessoa cuidando da transmissão, por 24 mil ao mês, o valor inventado que a primeira passada usou. Agora a conta tem uma parte fixa, $F = 24$ mil, e uma que cresce, $v = 3$ por aluno.

| Alunos que assistem | Pessoa | Transferência | Quem manda |
|---|---|---|---|
| 2 mil | 24 mil | 6 mil | A pessoa, com 80% |
| 8 mil | 24 mil | 24 mil | Empate |
| 20 mil | 24 mil | 60 mil | A transferência, com 71% |
| 100 mil | 24 mil | 300 mil | A transferência, com 93% |

O ponto em que o motor troca é $q^* = F/v = 24.000/3 = 8.000$ alunos. Abaixo dele, discutir a qualidade do vídeo é gastar a reunião com a parte pequena. A boa alavanca é outra: um serviço pronto, que custe mais por GB e dispense a pessoa. Acima dele, vale o contrário.

Isso rende uma frase que poucas pessoas dizem em entrevista: "Até uns 8 mil alunos, o que custa é o cuidado de alguém; depois disso, é o tráfego. Em que tamanho vocês estão?". Ela mostra que a mesma pergunta tem duas respostas certas e pede o único dado que as separa. O último degrau da tabela também engana um pouco: com 100 mil alunos, uma pessoa só talvez não dê conta, e a parte fixa sobe em degraus, como explica [aula:tco].

## Três respostas para a mesma pergunta
Outro caso, também inventado. A Rede Murici processa os dados de venda de 300 lojas, toda noite. Benedita pergunta: "Quanto custa por mês?". Os fatos: 4 máquinas ligadas o dia inteiro, a 1.500 cada; 1 mil de armazenamento; o trabalho da noite leva 5 horas.

**Ivo:** "Depende de muita coisa. Nuvem é por uso, então pode ser barato ou caro. Eu precisaria levantar."

**Lia:** "Seis mil e novecentos e oitenta. Usei a calculadora do fornecedor."

**Caio:** "Uns 7 mil por mês, 23 por loja. Quase tudo são máquinas ligadas o dia inteiro para um trabalho de 5 horas. Se elas ligarem só à noite, a conta cai para perto de 2 mil; se o trabalho crescer para 10 horas, para uns 3 e meio. Eu começaria por aí. Não contei as pessoas nem o desconto de vocês."

Ivo disse três coisas verdadeiras e não ajudou ninguém. A última frase dele poderia ser a primeira: "preciso de um dado: as máquinas ficam ligadas o dia inteiro?". Lia fez a conta, e a exatidão levanta uma suspeita, porque a soma dos fatos dá $4 \times 1.500 + 1.000 = 7.000$. De onde saiu a diferença de 20? Agora ela gasta o minuto se explicando.

Caio usou os mesmos fatos e **mostrou o desperdício**. Confira a conta dele: 5 horas de 24 são 21% do tempo. Então $6.000 \times 5/24 = 1.250$, mais 1.000 de armazenamento, dá 2.250. Com 10 horas, $2.500 + 1.000 = 3.500$. O "perto de 2 mil" ficou um pouco otimista, e alguém atento cobraria. É um erro de arredondamento para o lado de que ele gosta, o mais comum de todos. "Pouco mais de 2 mil" seria justo.

A documentação de custos da AWS dá um exemplo do mesmo tipo: ambientes de teste usados só no horário de trabalho, 40 horas por semana no lugar de 168, podem poupar uns 75% [@awswell]. A suposição escondida é que ligar e desligar funciona sem ninguém por perto. Em um processo noturno, uma falha às três da manhã tem um preço que não está nos 2.250.

## A conta ao contrário: "tenho 40 mil, o que dá para fazer?"
Muitas conversas sobre custo chegam viradas. A verba já existe, e a pergunta é o que cabe nela. A mesma fórmula responde, com outra incógnita.

A conta da escola é alunos × horas × GB por hora × preço. Com 20 mil alunos, 10 horas, preço de 0,25 e uma verba de 40 mil, sobra uma entrada livre: $40.000 \div (20.000 \times 10 \times 0{,}25) = 0{,}8$ GB por hora. Renata pode dizer: "Com 40 mil, a qualidade padrão é de 0,8 GB por hora. Vou mostrar uma aula nessa imagem, e vocês decidem se serve".

Repare no que mudou na sala. Antes, o conselho escolhia um número. Agora, escolhe uma **imagem**, que sabe julgar melhor do que ela. Virar a conta leva a decisão para o terreno de quem decide.

Faça o mesmo com o limite que assusta. "Com 40 mil e a imagem de hoje, cabem 13 mil alunos. O aluno 13.001 não fica sem aula: a imagem baixa para todos." Confira: $40.000 \div 3 \approx 13.333$. Um teto com comportamento combinado vale mais do que uma previsão acertada, porque continua de pé quando a previsão falha.

## Quanto da resposta é dólar
A tabela está em dólares, e a verba da escola, em reais. O câmbio entra como mais um multiplicador, e age sobre tudo ao mesmo tempo. Se ele variar 15% no ano, a conta inteira varia 15%, com o mesmo número de alunos.

Diga a moeda na mesma frase do valor: "uns 22 mil dólares por mês". Converter na hora esconde duas suposições em um número só. Se a pessoa pedir em reais, dê a taxa que usou e o dia. Não ponha uma previsão de câmbio na sua boca: ela não é sua, e ninguém vai lembrar que era só um exemplo.

# linhas
## Primeira frase: a unidade precisa resistir a "e se dobrar?"
"Custa três por aluno que assiste." Para escolher a unidade em poucos segundos, faça um teste mental. Dobre a unidade e pergunte se a conta dobraria. O dobro de quem assiste dobra a transferência. O dobro de matrículas paradas, não. O dobro de professores, quase não.

Se nada passar no teste, a conta tem uma parte fixa grande. Diga as duas partes: "são 20 mil fixos e mais dois por aluno". É a mesma quantidade de palavras, e Ravi consegue planejar com ela. Dividir tudo por aluno, nesse caso, esconderia que os primeiros alunos saem muito mais caros. A arte de escolher e manter uma unidade está em [aula:unitario].

## Segunda frase: achar o motor de cabeça
Ninguém monta um gráfico de tornado em pé, no meio da sala. Dá para chegar perto com duas perguntas por item: **que fatia do total ele ocupa?** e **quanto ele pode variar?** O produto das duas é o balanço que ele dá na conta.

Suponha que a conta da escola tenha quatro itens, com números inventados.

| Item | Fatia | Pode variar | Balanço |
|---|---|---|---|
| Transferência | 60% | de −50% a +67% | de −30% a +40% |
| Processamento do vídeo | 20% | ±10% | ±2% |
| Armazenamento | 15% | ±20% | ±3% |
| Avisos por mensagem | 5% | de −50% a +300% | de −2,5% a +15% |

A fatia grande ganhou, como de costume. Repare, porém, na última linha. Os avisos ocupam 5% e balançam mais do que os 20% do processamento, porque ninguém sabe quantas mensagens serão enviadas. O conselho de olhar primeiro para as maiores fatias [@gao2020, p. 136] acha o motor na maioria das vezes, e deixa passar o item pequeno e descontrolado. O próprio guia manda olhar também os elementos de alto risco.

O motivo de a conta funcionar é curto. Se o total é uma soma $T = \sum_i c_i$ e só o item $i$ muda em uma proporção $r_i$, o total muda em $c_i r_i$, ou seja, em $(c_i/T)\,r_i$ do valor de antes. Fatia vezes variação, exatamente. Vale para um item por vez.

### Um mapa de motores para começar
Quando o sistema é novo para você, ajuda ter um palpite de onde olhar. A tabela é prática da aula, e cada linha é uma hipótese a conferir no caso.

| Sistema | Unidade que costuma servir | Motor provável | Primeira alavanca |
|---|---|---|---|
| Vídeo e arquivos grandes | Por hora assistida | Dados que saem | Qualidade padrão, cópias perto de quem usa |
| Análise de dados | Por relatório ou por TB lido | Horas de processamento, dados lidos | Desligar o que está parado, ler menos colunas |
| Loja virtual | Por pedido | Máquinas prontas para o pico | Crescer e encolher com a hora do dia |
| Assistente com modelo de linguagem | Por conversa resolvida | Quantidade de texto lido e escrito | Mandar menos contexto, modelo menor no caso simples |
| Guarda por obrigação legal | Por documento guardado | Tempo de guarda | Camada mais barata para o que quase não se abre |
| Sistema interno pequeno | Por mês, fixo | Horas de gente | Serviço pronto no lugar de máquina própria |

Use a tabela para formular a pergunta, e não a resposta. "Em um sistema assim, eu esperaria que as máquinas do pico mandassem na conta. É o caso de vocês?" Se a resposta for não, você aprendeu em dez segundos o que a tabela não sabia.

## Terceira frase: dois algarismos chegam
"De 30 a 100 mil." Por que não "de 31.250 a 98.400"? Porque a perda ao arredondar tem limite, e ele é pequeno perto da faixa.

::: teorema Dois algarismos erram no máximo 5%; um, até um terço
Arredonde um número positivo para o valor mais próximo com dois algarismos significativos: a mudança é de no máximo 5% do número. Com um algarismo só, é de no máximo um terço, e esse valor acontece.
:::

::: demonstracao
Escreva o número como $m \times 10^k$, com $1 \le m < 10$. *Dois algarismos:* $m$ vai para o múltiplo de $0{,}1$ mais próximo, com erro de até $0{,}05$. Dividido por $m \ge 1$, dá no máximo $5\%$. *Um algarismo:* $m$ vai para o inteiro mais próximo. Se $1 \le m < 1{,}5$, desce para 1, e o erro relativo é $1 - 1/m < 1/3$. Se $1{,}5 \le m < 2$, sobe para 2, e o erro é $2/m - 1 \le 1/3$, com igualdade em $m = 1{,}5$. Se $m \ge 2$, o erro é no máximo $0{,}5/2 = 1/4$.
:::

Um algarismo pode errar um terço, e dois erram no máximo um vigésimo. A sua faixa vai da metade a 1,7 vez a base. Perto disso, 5% não se nota. Dois algarismos também soam honestos: 60 mil avisa que é uma estimativa, e 59.840 finge que não é.

As pontas merecem um cuidado extra. Diga de onde vieram: "a de baixo é com vídeo em qualidade mínima, a de cima, com o máximo". Pontas com história são lembradas. Pontas sem história parecem medo.

Escolha as pontas pensando no dia seguinte. Karl Halvor Teigen, Erik Løhre e Sigrid Møyner Hohle mostraram que as pessoas julgam uma faixa como uma cerca. O resultado que cai dentro, mesmo encostado na borda, conta como acerto. O que cai fora conta como erro, mesmo perto [@teigen2018, p. 318]. Os estudos usaram enchentes e vulcões. Se o hábito valer para orçamento, 102 mil será "errou" para quem ouviu "até 100", e 99 mil será "acertou".

Isso cria uma tentação: alargar até nunca errar. Resista com a regra dita em voz alta. "Até 100, se só a qualidade mudar" continua certa no mês em que os alunos dobrarem, porque a condição faz parte da cerca.

## Quarta frase: a alavanca tem dono, prazo e volta
"Eu começaria pela qualidade padrão." Uma alavanca dita pela metade vira desejo. Quatro perguntas completam a frase, e você escolhe duas para o minuto.

1. **Quem puxa?** O time de produto, a compra, a pessoa que assiste.
2. **Quanto rende, já descontado o trabalho?** No caso, 15 mil por mês, contra 18 mil uma vez.
3. **Em quanto tempo?** Hoje, no próximo trimestre, na renovação do contrato.
4. **Dá para desfazer?** A qualidade volta em um dia. Um contrato de um ano, não.

Existe também um teto que não depende de talento. Uma alavanca nunca economiza mais do que a fatia em que mexe. Se a transferência é 60% da conta, e você a reduz por um fator $k$, a economia é $0{,}6\,(1 - 1/k)$. Com $k = 2$, são 30%. Com $k = 10$, 54%. Nem zerando passa de 60%. Quem trabalha com desempenho reconhece o raciocínio: acelerar uma parte não acelera o resto.

Use o teto para recusar propostas em voz alta. "Trocar o banco de dados pouparia no máximo os 4% que ele custa. Eu deixaria para depois."

## Quinta frase: o aviso que não pede desculpa
"Os preços são suposição minha; confirmaria na tabela do fornecedor." O aviso protege a conversa inteira, se for curto e apontar para onde conferir. Compare:

- "Olha, eu posso estar completamente errada, preço muda muito, não me cobrem por isso..."
- "O preço é da tabela pública de dezembro; o desconto de vocês eu não conheço."

A primeira tira a força de tudo o que veio antes. A segunda diz o que falta e quem tem a resposta. Como a marca da incerteza afeta a confiança está em [aula:tresmarcas].

## O minuto inteiro, escrito e contado
Esta é uma versão com preços de tabela, para o mesmo caso:

::: exemplo Cerca de cem palavras, em voz alta
"Pela tabela pública de dezembro, a transmissão custa uns 22 mil dólares por mês: um dólar por aluno que assiste. O que move a conta é quantos GB cada hora de vídeo ocupa. Mudando só isso, ela vai de 12 a 34 mil. Se alunos e horas subirem juntos, passa. Eu mexeria primeiro na qualidade padrão: cai uns 22%, o time de produto muda em três semanas, e dá para voltar atrás no mesmo dia. O que eu não sei é o desconto que vocês têm e quantas pessoas do time cuidam disso. Quer que eu abra a conta, ou prefere falar da alternativa?"
:::

Confira os números com a tabela da seção anterior. Os 22 mil são os 21,6 da rede de entrega, em dois algarismos. Os 12 e os 34 são 120 e 400 mil GB no mesmo preço. O dólar por aluno vem de 21,6 mil divididos por 20 mil.

Repare na última frase. Ela devolve a escolha e transforma o fim do minuto em começo de conversa.

## A mesma resposta em quinze segundos e em três minutos
**Quinze segundos, no elevador.** "Uns 22 mil dólares por mês, um por aluno. Quem manda é a qualidade do vídeo, e dá para baixar uns 20% em um mês." Saíram a faixa e o aviso. Se a pessoa for anotar o número, devolva a faixa: "ponha de 12 a 34".

**Três minutos, na reunião.** Entram a segunda alavanca, a alternativa recusada com o motivo, o custo das pessoas e o que faria você mudar de ideia. **Não** entra a planilha. Ela fica pronta, para o caso de alguém pedir.

O que nunca sai, em nenhuma versão, é a unidade com o motor. Sem eles, sobra um número que envelhece no mesmo dia. Como encurtar uma história sem perder o fio está em [aula:starduracao].

## Se interromperem no segundo vinte
Vão interromper, e isso é bom sinal. O problema é ter deixado o principal para o fim. Teste a sua resposta cortando-a em três lugares: aos dez, aos vinte e aos quarenta segundos. Em cada corte, a pessoa precisa sair com algo que se sustenta sozinho.

Aos dez, ela tem o tamanho e a unidade. Aos vinte, sabe o que move a conta. Aos quarenta, conhece a faixa e a regra. Se a sua versão começa com "primeiro, deixe-me explicar a arquitetura", o corte aos vinte não deixa nada. Pôr a resposta na frente e os motivos embaixo é o princípio de [aula:piramide].

Quando a interrupção vier, responda à pergunta e volte com uma frase só: "...e o que eu faria primeiro é baixar a qualidade padrão". Não recomece do início. A pessoa já ouviu.

## O que um relatório de verdade teria, e o seu minuto promete
O minuto é a capa de um trabalho maior. O guia do órgão de auditoria do Congresso dos Estados Unidos lista o que deve ser apresentado a quem decide. Entre outras coisas: o propósito da estimativa e a aprovação que se pede, as regras e premissas, o custo do ciclo de vida inteiro, o que mudou desde a estimativa anterior e o custo de cada parte com a sua porcentagem do total, para mostrar os direcionadores [@gao2020, p. 176 e 177].

Compare com as suas cinco frases. A unidade e o total resumem o custo. O motor resume as porcentagens. A regra da faixa resume as premissas. Faltam duas coisas, e elas costumam ser as mais procuradas por quem já ouviu você antes: **o que mudou** e **que decisão você pede**. Em uma segunda conversa, comece por elas. "Mês passado eu disse 22. Hoje são 26, porque os alunos assistem mais. Peço autorização para baixar a qualidade padrão."

Quem diz a mudança antes que perguntem protege todas as estimativas seguintes.

## Treinar com um assistente de inteligência artificial
Um modelo de linguagem pode ser um bom parceiro de treino e um mau catálogo de preços. O preço que ele "lembra" veio do treinamento, sem data, e pode misturar regiões e anos. Trate esse valor como suposição, e busque a tabela oficial.

Use-o para o que ele faz bem. Cole a sua resposta e peça: "Faça três perguntas que uma diretora financeira faria. Não me corrija ainda". Depois: "Qual número meu não tem unidade, moeda ou data?". Confira as respostas, porque ele também erra. Por que um assistente às vezes responde pela memória, e não pelo texto que recebeu, está em [aula:contextopublico]. Nunca cole a fatura real do seu trabalho sem autorização.

## As sete perguntas que vêm depois
| Perguntam | Resposta curta | O que ela mostra |
|---|---|---|
| "E se dobrar?" | "Quase dobra; o GB seguinte é um pouco mais barato." | Que você sabe o que é fixo e o que varia |
| "Por que tão caro?" | "Sessenta por cento é transferência. Comparado a quê?" | Que caro é uma comparação |
| "Dá para fazer pela metade?" | "Dá, com imagem de 0,6 GB por hora. Eu mostraria a imagem antes." | Que metade do preço tem um preço |
| "De onde saiu esse valor?" | "Tabela pública, tal data, sem desconto." | Que dá para conferir |
| "E as pessoas?" | "Não estão na conta. Uma pessoa a mais mudaria tudo." | Que você sabe o que deixou de fora |
| "Quanto custa **não** fazer?" | "Hoje são tantas aulas perdidas por mês. Vocês têm esse número?" | Que parado também custa |
| "Você garante?" | "Garanto a fórmula. O valor, eu confirmo com um teste de duas semanas." | A diferença entre método e promessa |

A quinta resposta merece destaque. Em sistemas pequenos, o tempo das pessoas costuma pesar mais que as máquinas. Uma resposta sobre nuvem que esquece gente pode estar certa em cada linha e errada na decisão. [aula:tco] faz essa conta por inteiro.

## Uma conversa de quatro minutos depois do minuto
Veja as respostas funcionando juntas. Renata acabou de falar, e Gil continua.

**Gil:** "Vinte e dois mil dólares. Um concorrente nos ofereceu por 12."

**Renata:** "Pode ser. Doze é a minha ponta de baixo, com imagem de 0,6 GB por hora. Eles disseram a qualidade?"

**Gil:** "Não disseram."

**Renata:** "Então eu pediria uma aula de amostra antes de comparar. E perguntaria se o preço vale para o primeiro mês ou para o ano."

**Gil:** "E se eu só puder gastar 10?"

**Renata:** "Aí a qualidade sozinha não resolve. A conta mais baixa que eu tenho é de 12, com a imagem mínima. Para chegar a 10, precisamos mudar o caminho do vídeo ou transmitir menos horas. Pela tabela pública, há uma rede de entrega mais barata. Eu não a testei com os alunos de vocês."

**Gil:** "Você está me dizendo que não dá?"

**Renata:** "Estou dizendo que dá com uma condição que eu ainda não conferi. Em uma semana, eu confiro."

Conte o que ela **não** fez. Não defendeu os 22 mil como se fossem dela. Não chamou a outra oferta de mentira. Não prometeu 10. Cada resposta usou uma peça que já estava no minuto: a ponta da faixa, a unidade de qualidade, o caminho, a data. É por isso que vale a pena escolher bem as cinco frases. Elas são o estoque de onde saem todas as seguintes.

## Quando você não sabe preço nenhum
Ainda dá para responder bem. Troque valores por **proporções**. "Não lembro o preço. Sei que saída de dados se cobra por GB, e que vídeo é quase tudo o que este sistema envia. Então a transferência deve ser a maior linha. O dobro de qualidade é o dobro dela. Eu buscaria o preço por GB e o desconto por volume."

A resposta tem motor, sentido e alavanca. Falta a faixa, e ela diz como achá-la. Inventar um preço para preencher o silêncio seria pior: ele pode estar errado por dez vezes, e a pessoa à sua frente talvez saiba de cor.

## O que muda quando a vaga é de principal
Esta seção é prática da aula, sem estudo que a sustente. Em uma vaga mais alta, a pergunta sobre custo costuma ser outra, com as mesmas palavras.

**De "quanto custa" para "vale a pena".** A unidade passa a ter dois lados. "Custa um dólar por aluno. Se cada aluno que assiste até o fim renova a matrícula, quanto vale um a mais?" Você não precisa ter o segundo número. Precisa pedi-lo.

**De uma alavanca para uma ordem.** Quem dirige uma área tem dez alavancas e um time. A resposta forte diz qual **não** puxar agora, e por quê.

**De um valor para um compromisso.** "Entre 12 e 34 mil" pode virar "autorizem 25, e eu volto aqui antes de passar de 20". O gatilho transforma uma faixa larga em uma decisão que alguém consegue assinar hoje.

# quebre
## Cinquenta milhões, sem contar o resto
Em 1998, o responsável pela obra do novo parlamento da Escócia informou que o orçamento era de **50 milhões de libras**. O número era curto, redondo e fácil de repetir. O auditor-geral escocês registrou depois o que ele deixava de fora: honorários, paisagismo e imposto que não se recupera, estimados na época em mais **40 milhões** [@auditscotland2004, p. 62].

A frase completa seria "90 milhões, dos quais 50 de construção". Tem sete palavras. Ninguém pode garantir que ela teria mudado a história, e a obra ficou mesmo maior e mais complexa. Só que a frase curta deu ao público uma régua errada desde o primeiro dia.

| Quando | O que se dizia | O que estava dentro |
|---|---|---|
| 1998 | 50 milhões | Só a construção |
| 1998, somando o resto | 90 milhões | Construção, honorários, paisagismo e imposto |
| Setembro de 2000 | 195 milhões | A meta do projeto inteiro |
| Fevereiro de 2004 | 431 milhões | A previsão do projeto inteiro, com reserva |

```svg alt="Quatro barras: 50, 90, 195 e 431 milhões de libras" legenda="A barra vermelha mede outra coisa: só a construção. Comparar com ela faz o aumento parecer maior do que foi. As três azuis incluem o resto do projeto, que também mudou de tamanho."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="10" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Milhões de libras</text><text x="10" y="54" font-size="15" text-anchor="start" fill="#b9c5d2">1998, só a construção</text><text x="390" y="54" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">50</text><rect x="10" y="61" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="61" width="44.1" height="14" rx="4" fill="#fb8b8b"/><text x="10" y="104" font-size="15" text-anchor="start" fill="#b9c5d2">1998, com o que faltava</text><text x="390" y="104" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">90</text><rect x="10" y="111" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="111" width="79.4" height="14" rx="4" fill="#6aaeff"/><text x="10" y="154" font-size="15" text-anchor="start" fill="#b9c5d2">2000, projeto inteiro</text><text x="390" y="154" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">195</text><rect x="10" y="161" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="161" width="171.9" height="14" rx="4" fill="#6aaeff"/><text x="10" y="204" font-size="15" text-anchor="start" fill="#b9c5d2">2004, projeto inteiro</text><text x="390" y="204" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">431</text><rect x="10" y="211" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="211" width="380.0" height="14" rx="4" fill="#6aaeff"/></svg>
```

Leia a tabela com cuidado. "Subiu de 50 para 431" compara coisas diferentes, e a manchete ficaria oito vezes e meia. De 90 para 431 são quase cinco vezes, e ainda não é a mesma obra. Quase metade do aumento da construção até 2000 veio de um prédio com área 47% maior [@auditscotland2004, p. 12]. O próprio auditor pede que se leve em conta a qualidade do edifício e a dificuldade do projeto [@auditscotland2004, p. 5].

O defeito de comunicação continuou depois do primeiro número. Até junho de 1999, os relatórios traziam só o custo básico da construção, sem referência regular a honorários, mobília, imposto e contingência, e sem uma reserva separada para risco [@auditscotland2004, p. 12]. O custo total, com o paisagismo, só passou a ser informado com regularidade à comissão de finanças em julho de 2003 [@auditscotland2004, p. 7].

Tire daí três testes para o seu minuto. **O que está fora?** Diga a maior coisa que ficou de fora, com o tamanho. **A palavra é a mesma?** Se hoje "custo" é só construção e amanhã inclui honorários, avise a troca. **O número tem uma faixa?** Uma estimativa pontual sozinha não informa a incerteza e não serve para decidir bem, diz o guia do órgão de auditoria do Congresso dos Estados Unidos [@gao2020, p. 144].

## Dezesseis ou cinquenta bilhões, e quase o mesmo por ano
Um segundo caso mostra o que acontece quando dois números usam **prazos** diferentes. O departamento dos Estados Unidos que atende ex-militares trocou o seu sistema de prontuários. Em janeiro de 2019, estimou 16,1 bilhões de dólares, para um período de 10 anos. Em outubro de 2022, um instituto independente estimou 49,8 bilhões: 32,7 para 13 anos de implantação e 17,1 para 15 anos de operação [@gaoehr2025, p. 19].

Ditos em um minuto, os dois totais soam como um triplo. Agora divida, como a aula ensina:

| Estimativa | Total, em bilhões | Anos | Por ano |
|---|---|---|---|
| 2019, do próprio departamento | 16,1 | 10 | 1,6 |
| 2022, independente | 49,8 | 28 | 1,8 |
| 2022, só a implantação | 32,7 | 13 | 2,5 |
| 2022, só a operação | 17,1 | 15 | 1,1 |

Por ano, a distância entre as duas primeiras linhas quase some. Quem quisesse defender o projeto diria "subiu de 1,6 para 1,8 ao ano". Quem quisesse atacá-lo diria "triplicou". As duas frases saem dos mesmos relatórios, e **nenhuma** responde à pergunta importante. A terceira linha se aproxima mais: implantar custaria 2,5 por ano, e não 1,6, por três anos a mais. As divisões são da aula, sem correção de inflação, e as estimativas não cobrem exatamente as mesmas coisas.

O órgão de auditoria fez a crítica que cabe a qualquer resposta de um minuto. O valor de 2019 estava muito desatualizado e incompleto, porque olhava só dez anos e não o ciclo de vida inteiro [@gaoehr2025, p. 21]. O que essa troca ensina sobre migração está em [aula:strangler]. Para a sua fala, guarde a regra: **total sem prazo não é total**. "Dezesseis bilhões em dez anos, sem a operação depois disso" cabe na mesma respiração.

## A faixa que parece desculpa
O erro oposto também derruba. "Entre 10 mil e 2 milhões, depende." A frase é verdadeira e não ajuda ninguém.

A engenharia de custos lida com isso classificando a estimativa pelo quanto o projeto está definido. Na classe mais inicial, para obras de processo industrial, a prática recomendada por uma associação internacional do setor dá, com 80% de confiança, erros que vão de 20% a 50% para baixo e de 30% a 100% para cima [@aace18r, tabela 1]. Traduzindo: com quase nada definido, uma faixa da metade ao dobro é **normal**, e não é sinal de despreparo. Os números são daquela indústria, e não de software.

A de Renata, de 30 a 100 para uma base de 60, cabe ali. A que vai de 10 mil a 2 milhões diz outra coisa: você ainda não sabe **qual sistema** está estimando. O remédio é perguntar, e não alargar. "Depende de uma coisa: ao vivo ou gravado? Ao vivo, de tanto a tanto. Gravado, de tanto a tanto." Duas faixas estreitas, com a pergunta que as separa, valem mais que uma larga.

## O motor escolhido muda o que as pessoas fazem
Gasparetto lista critérios para escolher um direcionador de custo: exatidão, facilidade de obter o dado, custo de medir e **efeitos no comportamento** [@gasparetto1999, p. 49]. O último é esquecido em entrevista, e é o que mais aparece no trabalho.

Diga à empresa que o motor são os GB por hora, e alguém vai baixar a qualidade de tudo. Inclusive a da aula de anatomia, em que a imagem é o conteúdo. Diga que o motor é "custo por aluno", e o time vai preferir turmas grandes. Um motor anunciado vira meta. Quando a frase sair da sua boca, acrescente o que ela não deve estragar: "baixar a qualidade padrão, menos nas aulas em que a imagem é a matéria".

## A alavanca pesa diferente em cada pessoa
Baixar a qualidade padrão parece neutro. Veja quem está do outro lado. Em 2025, 99% dos usuários de internet no Brasil usavam celular, e 35% usavam computador. Nas classes D e E, só 12% usavam computador. Na classe A, 95% [@cetic2025].

Para quem assiste no celular, com pacote de dados pequeno, um vídeo mais leve pode ser um presente: gasta menos do que é dela. Para quem precisa ler a letra miúda do quadro em uma tela de seis polegadas, é um obstáculo. As duas podem ser a **mesma pessoa**. A pesquisa informa o aparelho, e não o pacote nem a visão de ninguém, então essa leitura é da aula.

A decisão melhora com uma frase a mais: "o quadro vai também em arquivo de texto, que quase não pesa". Ela custa pouco, ajuda quem usa leitor de tela, quem tem internet ruim e quem quer estudar depois. Antes de oferecer uma economia, pergunte **quem paga por ela** sem estar na sala.

## "Três por aluno" também pode ser um truque
Gourville mostrou que a mesma quantia, dividida em pedaços, é mais aceita [@gourville1998]. Quem vende sabe disso. Um fornecedor dirá "centavos por usuário por dia". Uma arquiteta que quer aprovar o próprio projeto pode fazer o mesmo sem perceber.

A regra que evita o truque é a simetria. Se você apresenta o seu projeto por aluno, apresente a alternativa por aluno. Se diz a economia por ano, diga o custo por ano. Misturar "15 mil por mês de economia" com "só 90 centavos por aluno de custo" faz a balança pender sem mentir em nenhum número.

::: exemplo O mesmo projeto, duas honestidades
**Torta:** "A plataforma nova custa 40 centavos por aluno por mês e economiza 180 mil por ano."

**Direita:** "Para 20 mil alunos, a plataforma nova custa 96 mil por ano e economiza 180 mil. Sobram 84 mil, ou 35 centavos por aluno por mês."

Confira: $0{,}40 \times 20.000 \times 12 = 96.000$. A sobra é $84.000 / (20.000 \times 12) = 0{,}35$. As duas frases usam os mesmos fatos inventados. A segunda deixa quem ouve fazer a subtração.
:::

## Quando não responder em sessenta segundos
**Quando a resposta vira contrato.** Se a pessoa vai escrever o número em uma proposta, em um edital ou em um orçamento anual, peça um dia. "Posso dizer a ordem de grandeza agora e mandar por escrito amanhã, com as premissas." Um minuto serve para orientar, e não para comprometer.

No setor público brasileiro, a lei diz isso com outras palavras. O estudo técnico que abre uma contratação deve trazer a estimativa do valor acompanhada dos preços unitários de referência, das memórias de cálculo e dos documentos que lhe dão suporte [@lei14133, art. 18, § 1º, VI]. A sua fala de um minuto pode orientar a reunião. O que sustenta a decisão é a memória de cálculo. Se ela não existir, diga que não existe.

**Quando o custo é de gente.** "Quanto economizamos cortando dois cargos?" não é pergunta de motor e alavanca. Há pessoas, lei trabalhista e um trabalho que alguém vai continuar fazendo.

**Quando o preço é a parte menor.** Se a falha do sistema interrompe um atendimento de saúde, começar pelo custo da nuvem mostra que você não entendeu o que está em jogo. Diga primeiro o que não se negocia, e depois o preço disso.

## Se é você quem pergunta
Quem conduz pode transformar a pergunta em um teste de memória sem querer. "Quanto custa?" sem dizer a quem interessa premia quem decora tabelas. Uma versão melhor: "Sou a diretora financeira e preciso decidir até sexta se reservo verba. O que você me diz em um minuto?".

Avalie a estrutura, e não o valor. A pessoa deu uma unidade que cresce com o gasto? Disse o que move a conta? Deu uma faixa com regra? Propôs algo que alguém consegue fazer? Disse o que ficou de fora? São cinco observações que duas pessoas conseguem marcar do mesmo jeito. "Passou segurança" não é.

# agora
## Exercícios
::: exercicio 1. Ache as três partes
Uma candidata responde: "O custo é de uns 9 mil por mês. Eu usaria máquinas menores à noite". Qual das três partes está completa, qual está pela metade e qual falta? Complete a resposta com números que você declara inventados.
:::

::: solucao
A **alavanca** está quase completa: diz a ação, e falta o rendimento. A **unidade** está ausente, e com ela o motor. A **faixa** está ausente. Uma versão completa: "Uns 9 mil por mês, 30 centavos por pedido, com 30 mil pedidos. O motor são as horas de máquina ligada: de 6 a 14 mil, conforme o tamanho que elas precisem ter. Eu usaria máquinas menores à noite, o que tira uns 2 mil. O preço é suposição minha". Confira: 9.000 ÷ 30.000 = 0,30.
:::

::: exercicio 2. O motor escondido
Um sistema custa 100 por mês: 70 de banco de dados, 20 de máquinas e 10 de mensagens. O banco pode variar 10% para mais ou para menos. As máquinas, 25%. As mensagens podem ir da metade a cinco vezes. Qual é o motor? O que muda se a pessoa que decide só controla as máquinas?
:::

::: solucao
Balanços: banco, de −7 a +7. Máquinas, de −5 a +5. Mensagens, de −5 a **+40**. O motor são as mensagens, que ocupam a menor fatia. Para quem só controla as máquinas, a alavanca vale até 5 e o motor está fora do alcance. A resposta honesta: "eu consigo tirar 5; o que ameaça a conta são as mensagens, e quem decide sobre elas é o time de atendimento. Eu pediria um limite de envio".
:::

::: exercicio 3. Vire a fração
O plano A transmite 2 horas por GB. O plano B, 3. O plano C, 12, e o D, 24. Cada mudança, de A para B e de C para D, custa o mesmo trabalho. Com 100 mil horas por mês, qual economiza mais GB?
:::

::: solucao
De A para B: $100.000/2 - 100.000/3 = 50.000 - 33.333 = 16.667$ GB. De C para D: $100.000/12 - 100.000/24 = 8.333 - 4.167 = 4.167$ GB. A primeira economiza quatro vezes mais, embora a segunda **dobre** o rendimento e a primeira aumente só 50%. Em GB por hora: de 0,50 para 0,33 contra de 0,083 para 0,042. Com o gasto em cima da fração, a resposta aparece sem calculadora.
:::

::: exercicio 4. A escada
Um serviço cobra 0,10 por unidade até 1.000 unidades e 0,05 pelas seguintes. A empresa usa 3.000. (a) Quanto paga? (b) Se cortar um terço do uso, quanto economiza em porcentagem? (c) Compare com o limite do teorema.
:::

::: solucao
(a) $1.000 \times 0{,}10 + 2.000 \times 0{,}05 = 200$. (b) Com 2.000: $100 + 50 = 150$. Economia de 50, ou 25%. (c) O teorema dá no máximo $1/3 \approx 33\%$, e 25% respeita o limite. O corte tirou só unidades de 0,05. Se alguém prometeu 33%, vai explicar a diferença no mês seguinte.
:::

::: exercicio 5. Demonstre
Mostre que, para um total $T = F + v\,q$, com parte fixa $F > 0$, preço $v > 0$ e quantidade $q$, o custo por unidade $T/q$ superestima o custo da próxima unidade. Diga quanto. O que isso muda na resposta a "e se dobrar?"
:::

::: solucao
O custo por unidade é $T/q = v + F/q$. A próxima unidade custa $T(q+1) - T(q) = v$. A diferença é $F/q > 0$, e encolhe quando $q$ cresce. Ao dobrar, o total vai de $F + vq$ para $F + 2vq = 2T - F$. A conta não dobra: fica $F$ abaixo do dobro. A resposta curta é "quase dobra; a parte fixa de tantos fica igual". Quem multiplicar o custo por unidade pelo volume novo vai superestimar em exatamente $F$.
:::

## Exercício de qualificação: noventa segundos com o conselho
::: exercicio 6. Quatro números que não combinam
A Rede Juazeiro, fictícia, tem 12 clínicas e 40 mil consultas por mês. Quer guardar as imagens de exames na nuvem. Você recebe quatro informações, todas inventadas, e tem noventa segundos com o conselho.

- **Do fornecedor:** "Custa 4 centavos por exame por dia."
- **Do time de tecnologia:** "Dá 38.750 por mês, com tudo."
- **Da área financeira:** "O armazenamento é 70% da conta. Queremos cortar aí."
- **De uma médica:** "Usamos muito as imagens dos últimos três meses. As antigas, quase nunca, mas por lei precisamos guardar por muitos anos."

Os exames são 25 mil por mês, e o arquivo começa vazio. Escreva a sua fala, com no máximo 150 palavras. Depois, explique em meia página o que fez com cada informação.
:::

::: solucao Uma resposta defensável, com as alternativas
**A conta que ninguém disse.** "4 centavos por exame por dia" cobra pelo que está **guardado**. O arquivo cresce 25 mil exames por mês. No fim do primeiro mês, são $25.000 \times 0{,}04 \times 30 = 30$ mil por mês. No fim do primeiro ano, com 300 mil exames, seriam 360 mil **por mês**. O preço por unidade é constante, e a quantidade não para de subir. O motor é o **tempo de guarda**.

**O número do time.** 38.750 tem precisão de quem somou uma planilha. Vale para qual mês? Se for o primeiro, é compatível com os 30 mil do fornecedor mais o resto, e esconde o crescimento.

**A fala, com cerca de cem palavras.** "O número que vocês ouviram, perto de 39 mil por mês, deve valer para o começo. A conta cresce porque guardamos cada exame por anos: no preço atual, ela passaria de 300 mil por mês no fim do primeiro ano. O motor é o tempo de guarda. A alavanca é o tipo de guarda: imagens com mais de três meses vão para um arquivo mais barato, que demora a abrir. Isso não apaga nada. Preciso de duas confirmações antes de vocês decidirem: por quanto tempo a lei exige guardar, e quanto a equipe médica aceita esperar por uma imagem antiga. Trago as duas na quinta-feira."

**O que fazer com cada informação.** A do fornecedor vira total, com o tempo dentro. A do time vira "o começo", com pergunta sobre o mês. A da área financeira aponta a fatia certa, e "cortar" não pode significar apagar. A da médica é a mais valiosa: contém a alavanca e o limite dela.

**Alternativas aceitáveis.** Recusar-se a dar um total e apresentar só a curva de crescimento. Propor negociar o preço por volume antes de mudar o tipo de guarda, dizendo que o volume cresce de forma previsível. Pedir para testar com uma clínica por dois meses.

**Critérios de correção.** (1) Percebe que a quantidade se acumula. (2) Não repassa 38.750 como se valesse para sempre. (3) Separa motor de alavanca. (4) Trata a obrigação legal como limite a confirmar, sem inventar o prazo. (5) Cabe no tempo, com até quatro números. Falha quem soma as quatro informações em um valor só.
:::

## Prática opcional: grave, conte, corte
Escolha um sistema que você conhece por fora, como o aplicativo do ônibus ou a transmissão de um coral. Escreva a resposta de um minuto com preços de uma tabela pública e anote a data. Conte as palavras: mire em cem. Grave uma vez no celular. Ouça marcando cada número. Se passar de quatro, corte um e grave de novo. Mostre a alguém de fora da área e peça uma coisa só: "o que faria essa conta subir?". Se a pessoa acertar, a resposta funcionou.

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Dizer o motor do custo junto com a faixa melhora a decisão de quem ouve, em comparação com dizer só a faixa?

**Método.** Reúna 120 pessoas que não são da área. Todas ouvem um áudio de 40 segundos sobre um sistema fictício. Sorteie três versões de mesma duração: só o valor; valor e faixa; valor, faixa e motor. Depois, cada pessoa recebe três situações novas ("os alunos dobraram", "a qualidade caiu pela metade", "o prazo aumentou") e diz para onde e quanto a conta vai.

**Medida.** O número de direções certas e a distância, em escala logarítmica, até o valor da fórmula. Registre o plano antes de coletar.

**Ameaças à validade.** A versão com motor contém mais informação útil, e é isso que se quer testar. Para não confundir com atenção, preencha as outras com frases neutras de mesmo tamanho. Quarenta por grupo só veem efeitos médios ou grandes. Áudio gravado não tem a pergunta seguinte, que é metade da conversa real. Convide adultos, peça consentimento e siga as regras de ética da sua instituição.

**O que se aprende em qualquer resultado.** Se o motor ajudar, a segunda frase do roteiro ganha evidência. Se não ajudar, talvez o ganho esteja só na conversa, e esta aula precisa dizer isso.

# lembrar
## O que está firme, o que se discute e o que é da aula
| Afirmação | Situação |
|---|---|
| Um valor sozinho não informa a incerteza | Recomendação oficial de quem audita estimativas |
| Adultos brasileiros falam perto de cem palavras por minuto, com pausas | Medido em fala sem ensaio, a partir de figuras |
| Números redondos ajudam a lembrar a ordem de grandeza | Um experimento com plano registrado antes |
| Exatidão demais pesa contra você diante de especialistas | Medido em negociação; para entrevista é inferência |
| Dividir um gasto em pedaços aumenta a aceitação | Medido em laboratório |
| Com preço que cai por volume, cortar rende menos que a proporção | Provado, sem franquia gratuita no começo |
| O roteiro de cinco frases e a tabela de perguntas | Prática sugerida pela aula, sem teste |

## Dois debates que continuam
::: debate Um número redondo ou um número exato?
**A favor do redondo:** quem ouve lembra melhor [@nguyen2022], e especialistas desconfiam do excesso de exatidão [@loschelder2016]. **A favor do exato:** a unidade fina passa confiança a quem não duvida de você [@zhang2011]. A contradição se resolve pelo público e pelo estado da conta. Com o projeto no papel, redondo. Com a fatura na mão, exato, porque agora ele é verdade.
:::

::: debate Falar do total ou da unidade?
**A favor da unidade:** números menores são comparados com mais acerto [@boycejacino2022]. **A favor do total:** números menores também são aceitos com menos exame [@gourville1998]. Os dois efeitos vêm do mesmo mecanismo. Dizer os dois números custa cinco palavras e tira de você o poder de escolher a comparação pela outra pessoa.
:::

## Perguntas em aberto
::: aberto Quem ouve entende o que uma estimativa quer dizer?
Jørgensen recomenda usar linguagem de probabilidade para dizer o que a estimativa significa [@jorgensen2014]. Não encontramos nesta busca um teste de quanto disso sobrevive a uma resposta falada de um minuto. Daria para gravar respostas reais, com consentimento, e perguntar às duas pessoas, separadas, o que o número quer dizer.
:::

::: aberto Efeitos de laboratório sobre números valem na sala?
O experimento com 46 empresas achou efeitos bem menores que os de laboratório [@jorgensen2011]. Quase tudo o que esta aula cita sobre precisão, redondeza e unidade veio de laboratório ou de questionário. É prudente esperar que, em uma conversa com perguntas e respostas, o tamanho encolha.
:::

## O que faria esta aula mudar de conselho
Um estudo em que dizer a faixa em voz alta piorasse a decisão de quem financia. Uma medida mostrando que quem ouve guarda seis ou sete números de uma fala de um minuto, o que derrubaria o limite de quatro. E uma nuvem que passasse a cobrar por resultado, e não por uso: aí o motor deixaria de ser uma quantidade técnica, e a primeira frase teria de mudar.

## Para a segunda-feira
1. Escolha o sistema que você mais usa. Escreva a unidade dele e faça o teste de dobrar.
2. Peça a fatura do último mês. Marque as três maiores fatias e, ao lado, quanto cada uma pode variar. Multiplique. O motor é o maior produto.
3. Pergunte quem, pelo nome do cargo, consegue mexer nele. Se ninguém souber, você achou o assunto da próxima reunião.
4. Escreva a sua resposta em cem palavras e deixe-a na primeira linha do documento do sistema, com a data do preço.

## O que levar para uma banca
"Digo a unidade e o total juntos. Digo o que move a conta e quem consegue mexer nisso. Dou uma faixa com a regra que usei e aviso o que ficou de fora. O preço tem data. E, se a minha faixa for larga demais para decidir, eu digo qual pergunta a estreita."
