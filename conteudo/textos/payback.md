# ideia
## Uma medida conta tempo, a outra conta proporção, e as duas calam sobre o resto
As duas definições da aula cabem em uma frase cada. Escritas com símbolos, elas mostram exatamente que informação cada uma joga fora.

::: definicao Payback simples e payback descontado
Um projeto exige $I$ hoje e devolve $F_1, F_2, \dots, F_n$ no fim de cada ano. Seja $S_t = -I + F_1 + \dots + F_t$ o saldo acumulado. O **payback simples** é a primeira data em que o saldo deixa de ser negativo. Se isso acontece durante o ano $t$, supõe-se que o ganho entra aos poucos e soma-se a fração que faltava:
$$ \mathrm{PB} = (t-1) + \frac{-S_{t-1}}{F_t} $$
O **payback descontado** faz a mesma conta com cada ganho trazido para hoje, $F_t/(1+r)^t$.
:::

::: definicao Retorno sobre o investimento de um projeto
$$ \mathrm{ROI} = \frac{(F_1 + \dots + F_n) - I}{I} $$
:::

Leia o que não aparece em cada lado. No payback, some tudo o que vem depois da data da volta, e some o tamanho: 10 mil que voltam em dois anos e 10 milhões que voltam em dois anos têm a mesma nota. No ROI, some a ordem dos ganhos. Embaralhe $F_1, \dots, F_n$ de qualquer jeito, e o ROI não se move.

Há uma diferença mais funda, que ajuda a usar as duas. **O payback é uma medida de exposição.** Ele responde "por quanto tempo estou no prejuízo se tudo parar?". **O ROI é uma medida de proporção.** Ele responde "quanto sobra por real colocado?". Nenhuma das duas responde "vale a pena?", que é a pergunta do VPL, em [aula:vpl].

## Quem proibiu os juros reinventou o payback
O payback costuma ser apresentado como uma regra de bolso de gente sem formação em finanças. Uma história mostra que ele é mais do que isso.

Na União Soviética, cobrar juros sobre o capital contrariava a doutrina. As engenheiras e os engenheiros que projetavam fábricas tinham, mesmo assim, um problema bem concreto. Uma fábrica podia ser construída de um jeito barato, que gastava mais todo ano, ou de um jeito caro, que gastava menos. Qual escolher? Alexander Rudnicky, em dissertação de 1968 na Universidade de Ottawa, descreve a saída: o **período de recuperação** [@rudnicky1968, p. 48-49]. Dividia-se o investimento a mais pela economia anual a mais:
$$ T = \frac{I_1 - I_2}{C_2 - C_1} $$
Se o tempo ficasse abaixo do padrão do setor, construía-se a versão cara.

O exemplo dele é o de uma fábrica de tecidos. A versão mecanizada custa 2,5 milhões de rublos, meio milhão a mais do que a outra, e economiza 100 mil por ano. O tempo é de cinco anos. Se o padrão do setor é cinco, ela passa [@rudnicky1968, p. 50]. Agora inverta a fração: 100 mil sobre 500 mil são 20% ao ano. A taxa proibida tinha voltado pela porta dos fundos, como observa o próprio Rudnicky [@rudnicky1968, p. 50].

Os economistas ortodoxos perceberam e protestaram. Depois de uma longa controvérsia, o método foi liberado: uma instrução oficial provisória em 1956 e uma definitiva em 1960. Os prazos máximos variavam por setor e eram bem mais longos na indústria pesada do que na leve. A explicação oficial era técnica. Rudnicky diz que eles pareciam refletir a prioridade dada a alguns setores [@rudnicky1968, p. 51].

Três lições dessa história valem para qualquer comitê de investimento.

**Um corte de payback é uma taxa de juros disfarçada.** Quem escreve "até dois anos" escolheu uma taxa, mesmo que não saiba qual. A parte "Veja acontecer" faz a tradução.

**O corte carrega política.** Quem define prazos diferentes para áreas diferentes está distribuindo dinheiro. Isso pode ser certo, desde que seja dito.

**A regra aparece onde falta a outra informação.** Lá faltava permissão para falar em juros. Em uma empresa pequena de hoje, falta alguém que responda "qual é a nossa taxa?". O payback não precisa da resposta, e esse é o seu maior atrativo.

## O ROI nasceu para vigiar fábricas prontas
O ROI tem certidão de nascimento mais precisa. Donaldson Brown era um engenheiro eletricista que vendia explosivos na DuPont. Em 1914, já na tesouraria e sem formação em finanças, criou uma fórmula que juntava lucro, capital de giro e investimento em instalações em uma medida só [@hagley2015]. Dale Flesher e Gary Previts contam que a técnica virou, até os anos 1950, a forma dominante de gestão financeira nas empresas industriais [@flesher2013].

A fórmula de Brown abre o retorno em duas partes:
$$ \frac{\text{lucro}}{\text{investimento}} = \frac{\text{lucro}}{\text{vendas}} \times \frac{\text{vendas}}{\text{investimento}} $$
A primeira é a margem. A segunda é o giro, isto é, quantas vezes o dinheiro investido passa pelas vendas no ano. Uma joalheria ganha pela margem, e um mercadinho, pelo giro. Os dois podem ter o mesmo ROI.

Repare no uso. Brown comparava **departamentos que já funcionavam, ano a ano**. O ROI dele tem um ano de lucro em cima e o capital empregado embaixo. O ROI de um caso de negócio tem o ganho de vários anos em cima e o gasto inicial embaixo. As duas contas têm o mesmo nome e não se comparam.

| Nome no slide | Em cima | Embaixo | Período | Para que serve |
|---|---|---|---|---|
| ROI de projeto | ganho total menos custo | custo total | a vida inteira, que precisa ser dita | descrever um projeto que acabou |
| ROI anual médio | o mesmo, dividido pelos anos | custo total | um ano "médio" | comparar com uma régua aproximada |
| ROI contábil, ou retorno sobre o capital | lucro do ano | capital no balanço | um ano real | acompanhar uma área que funciona |
| múltiplo | tudo o que voltou | tudo o que saiu | a vida inteira | fundos e contratos longos |

Boa parte das discussões sobre ROI é gente comparando linhas diferentes dessa tabela. O que entra em cada parte da fração é assunto de [aula:roiarmadilha].

## "ROI de 100%" pode ser excelente ou medíocre
Sem período, o percentual não diz nada. Com período, ainda é preciso transformá-lo em algo comparável. Há duas maneiras, e elas discordam.

| ROI total | Período | Dividido pelos anos | Composto, se tudo volta no fim |
|---|---|---|---|
| 50% | 1 ano | 50,0% | 50,0% |
| 50% | 6 anos | 8,3% | 7,0% |
| 100% | 3 anos | 33,3% | 26,0% |
| 100% | 5 anos | 20,0% | 14,9% |
| 100% | 10 anos | 10,0% | 7,2% |

A primeira conversão é $\mathrm{ROI}/n$. Ela exagera quando o dinheiro só volta no fim, porque ignora que os juros rendem juros. A segunda é $(1+\mathrm{ROI})^{1/n} - 1$. Ela subestima quando o dinheiro volta aos poucos, porque supõe que nada chegou antes.

Na escola Girassol, a energia solar tem ROI de 100% em cinco anos. A média anual é de 20%, e a composta, de 14,9%. A taxa que respeita as datas é a TIR: 24,8%. Ela fica acima das duas porque mais da metade do custo já voltou no segundo ano. Quem quer uma taxa anual deve calcular a TIR, com os cuidados de [aula:tir], e deixar o ROI total em paz.

## A mesma pergunta, contada em energia e em anos de vida
A ideia de "tempo até compensar" não depende de dinheiro. Outras áreas a usam com suas próprias moedas, e isso ajuda a ver o que ela é.

Quem estuda energia solar calcula o **payback energético**: quanto tempo um sistema leva para gerar a energia gasta na sua fabricação. O instituto alemão Fraunhofer informa cerca de 1,1 ano para sistemas feitos na Europa e instalados no norte do continente, e 0,9 ano no sul. Um sistema com vida de vinte anos devolveria vinte vezes a energia que consumiu [@fraunhofer2026, p. 8]. Compare com os 4 a 10 anos do payback em dinheiro, que você verá adiante. É o mesmo telhado. **Cada moeda tem o seu payback, e um não substitui o outro.**

A pergunta em carbono é igual. Trocar um servidor por outro mais econômico emite carbono na fabricação do novo e evita emissão durante o uso. Se a troca acontece antes de a economia compensar a fabricação, a conta de energia melhora e a do clima piora. Quem propõe a troca por motivo ambiental deve mostrar esse prazo, e não só o financeiro.

A medicina tem a versão mais séria, em que a moeda é a vida das pessoas. Ela aparece na parte "Veja acontecer".

## Vizinhos que emprestam o nome
**Ponto de equilíbrio da operação.** É a quantidade vendida que cobre os custos do mês. Uma empresa pode estar em equilíbrio todo mês e nunca recuperar o que investiu no começo.

**Payback de aquisição de clientes.** É quantos meses de margem de um cliente pagam o custo de trazê-lo. A ideia é igual, aplicada a uma pessoa e não a um projeto. Está em [aula:saas].

**Prazo do empréstimo.** O payback não é o prazo em que a dívida acaba. Um projeto pode se pagar em quatro anos e ter parcelas por cinco.

**Preço sobre lucro.** Quando se diz que uma ação custa "15 vezes o lucro", o número é um parente do payback: quantos anos de lucro igual ao de hoje pagam o preço. Graham e Harvey fazem essa leitura [@graham2001, p. 196]. Ela herda os dois defeitos, porque não vê o crescimento nem o tempo.

**Tempo até o primeiro valor.** É quando alguém usa a solução pela primeira vez. Costuma ser o que as equipes de produto encurtam. Encurta o payback quando o uso gera dinheiro.

# imagine
A horta acerta em separar duas perguntas que parecem uma. Dona Cida pode achar a alface melhor na primeira e a jabuticabeira melhor na segunda, sem se contradizer.

Ela engana em três pontos. Uma horta aceita as duas plantas, lado a lado. No caso da escola, o dinheiro só dá para um projeto, e a rapidez de um não compensa a ausência do outro.

A imagem também supõe que a jabuticabeira vai viver. Se o terreno é alugado e o contrato pode acabar em três anos, plantar alface não é falta de visão. É a resposta certa para quem pode ser mandada embora. Grande parte da defesa séria do payback, que você verá adiante, está nessa frase.

E ela esconde quem tem fome hoje. Dona Cida só pode esperar pela jabuticaba se tiver o que comer enquanto isso. Para uma família ou uma empresa sem reserva, voltar cedo é condição para continuar existindo. Quem tem reserva e usa a mesma regra está pagando por uma proteção de que não precisa.

# preveja
## A volta ao zero pesa mais do que deveria
Pergunte a alguém como vai um investimento, e a resposta costuma começar por "já recuperei" ou "ainda não recuperei". O zero funciona como uma linha de chegada.

Richard Thaler e Eric Johnson estudaram como resultados passados mudam escolhas arriscadas. Depois de uma perda, opções que oferecem a chance de voltar ao ponto de partida ficam especialmente atraentes. Os autores chamam isso de efeito de empatar [@thaler1990]. O estudo é sobre apostas, e a ligação com projetos é nossa: o payback mede a data em que essa sensação de prejuízo termina. Ele é a medida que mais se parece com o modo como as pessoas guardam o dinheiro na cabeça.

Isso explica dois erros de previsão frequentes.

O primeiro é achar que o projeto "já se pagou, então agora é lucro". Do ano 3 em diante, a energia solar da Girassol continua sendo o mesmo investimento, e metade do valor dele ainda está por vir. Desligar um sistema porque ele já se pagou é jogar fora a parte boa.

O segundo é o contrário: manter um projeto ruim até ele empatar. O dinheiro que saiu não volta por insistência. A decisão de continuar olha para o que falta gastar e o que falta receber.

## Quase todo mundo calcula, e pouca gente decide só com ele
O payback aparece nas pesquisas com mais de metade das empresas dizendo que o usa sempre ou quase sempre, nos Estados Unidos, no Canadá e no Brasil. A tabela dos três estudos está em [aula:vpl]. Aqui interessa o que ela não mostra: **quem** usa e **em que papel**.

No estudo norte-americano, com 392 diretores e diretoras de finanças, ele é a técnica mais usada depois das que descontam o fluxo. As empresas pequenas o usam quase tanto quanto o VPL, e as grandes, bem menos [@graham2001, p. 200]. No Brasil, entre as empresas menores da amostra de 2005, o payback é a técnica mais comum, à frente do VPL e da TIR [@benetti2022, p. 7-8]. Carlos Correia, ao revisar pesquisas de vários países, encontra o mesmo desenho: as pequenas ficam mais com payback e retorno contábil, as grandes com fluxo descontado, e a maioria usa mais de um método [@correia2012, p. 28].

O papel é o ponto mais esquecido. Glenn Boyle e Graeme Guthrie recuperam uma pesquisa com multinacionais em que 5% tinham o payback como método principal e 38% o usavam como apoio [@boyle2006, p. 6]. Correia descreve o caso australiano com uma frase útil: o método mais popular não era o mais importante [@correia2012, p. 15]. **Dizer "as empresas usam payback" é verdade e quase não informa.** A pergunta melhor é se ele aprova, se ele veta ou se ele só aparece no slide.

## O payback quase não se mexe quando o valor muda oito vezes
Há uma previsão que quase todo mundo erra: se o payback mudou pouco, o projeto mudou pouco.

Brunna de Sousa estudou, em dissertação na Universidade Federal de Itajubá, três sistemas de energia solar em casas de Fortaleza. Em um deles, de 20 mil reais, comprados à vista e com a regra antiga de compensação, ela variou o reajuste anual da tarifa de energia. O cenário central usava 11,35% ao ano. Os outros dois, sete pontos para cima e sete para baixo [@sousa2023, p. 87].

| Reajuste anual da tarifa | Payback | VPL em 25 anos |
|---|---|---|
| 18,35% | 4 anos e 4 meses | R\$ 476.971 |
| 4,35% | 5 anos e 6 meses | R\$ 61.009 |

O prazo mudou 14 meses. O valor mudou quase **oito vezes**.

```svg alt="Dois pares de barras. O payback vai de 4,3 a 5,5 anos quando o reajuste cai de 18% para 4%. O VPL vai de 477 mil para 61 mil reais" legenda="O payback vê quase nada do que mudou. Cada par compara o mesmo sistema solar com reajuste anual da tarifa de 18% e de 4%. À esquerda, o prazo da volta. À direita, o valor em 25 anos. Os dados são da dissertação de Brunna de Sousa."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="100" y="26" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">payback</text><text x="300" y="26" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">VPL em 25 anos</text><path d="M200 40V238" stroke="#a9b7c6" stroke-width="1" stroke-dasharray="4 5"/><path d="M16 206H184M216 206H384" stroke="#a9b7c6" stroke-width="2"/><rect x="34" y="102.008" width="54" height="103.992" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="61" y="94.008" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">4,3 anos</text><rect x="114" y="74" width="54" height="132" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="141" y="66" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">5,5 anos</text><rect x="234" y="62.9" width="54" height="143.1" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="261" y="54.9" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">R$ 477 mil</text><rect x="314" y="187.7" width="54" height="18.3" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="341" y="179.7" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">R$ 61 mil</text><text x="61" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">18%</text><text x="141" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">4%</text><text x="261" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">18%</text><text x="341" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">4%</text><text x="200" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">reajuste da tarifa de energia, por ano</text></svg>
```

A explicação está na data. Em quatro ou cinco anos, a diferença entre um reajuste e outro mal teve tempo de agir. Em vinte e cinco, ela domina. O payback só olha para os primeiros anos, que são justamente os mais previsíveis. Por isso parece estável, e a estabilidade é cegueira.

Dois cuidados com os números. O estudo desconta os fluxos a 5,79% ao ano, que é uma medida de inflação, e reajuste de tarifa de 18% por vinte e cinco anos é um cenário extremo. Os VPLs são grandes por causa dessas escolhas. O contraste entre as duas colunas não depende delas.

Guarde a versão prática: **um payback curto com valor muito incerto pede que se discuta o depois. O payback não vai pedir isso por você.**

# rodar
## Traduza o corte: que taxa ele está pedindo?
"Aqui só passa projeto que se paga em dois anos." A frase parece prudência. A tabela mostra que taxa de retorno ela exige, para projetos que rendem o mesmo valor todo ano.

| Payback exigido | Projeto que dura 5 anos | Que dura 10 | Que dura 20 |
|---|---|---|---|
| 1 ano | 97% ao ano | 100% | 100% |
| 2 anos | 41% | 49% | 50% |
| 3 anos | 20% | 31% | 33% |
| 4 anos | 8% | 21% | 25% |

Você pode refazer qualquer casa em uma planilha. A função que calcula a taxa de uma série de parcelas iguais se chama TAXA. Ela pede três números: quantos anos dura, quanto entra por ano e quanto custou, com sinal trocado. Para dois anos de payback e dez de duração, use 10, 1 e −2: a planilha devolve 49%.

Para conferir no papel, faça o caminho de volta. A 49% ao ano, receber 1 por ano durante dez anos vale hoje $(1 - 1{,}49^{-10})/0{,}49 = 2{,}0$. É o custo de dois anos de ganho, e o VPL dá zero.

Leia a linha do 2. Para um projeto que dura dez anos, exigir payback de dois anos é exigir **49% ao ano**. Para um que dura cinco, 41%. Se a empresa tem custo de capital de 12%, ela está recusando tudo o que rende entre 12% e 49%, sem ter discutido essa faixa.

Compare agora as duas últimas colunas. Dobrar a duração, de dez para vinte anos, quase não muda a taxa, e há uma razão.

::: teorema O inverso do payback é um teto para a taxa
Um projeto custa $I$ e devolve $F$ por ano, durante $n$ anos. Seja $P = I/F$ o payback simples e $\rho > 0$ a TIR. Então
$$ \rho = \frac{1}{P}\left(1 - (1+\rho)^{-n}\right) < \frac{1}{P} $$
e $\rho$ tende a $1/P$ quando $n$ cresce.
:::

::: demonstracao
A TIR iguala o custo ao valor presente das parcelas: $I = F\cdot\frac{1-(1+\rho)^{-n}}{\rho}$. Divida por $F$ e multiplique por $\rho/P$. Sai a igualdade. O parêntese fica entre 0 e 1, o que dá a desigualdade. Com $P$ fixo, a TIR aumenta com $n$, então $(1+\rho)^{-n}$ vai a zero e o parêntese vai a 1.
:::

A conta de cabeça sai daí: **divida 1 pelo payback e você tem a taxa máxima que o projeto rende**. Payback de quatro anos, no máximo 25% ao ano. A aproximação é boa quando o projeto dura bem mais do que o dobro do payback, e ruim quando dura pouco. Com payback de quatro e duração de cinco, a taxa é 8%, e não 25%.

## O que as fábricas mostraram quando alguém olhou
Dá para medir o corte que as empresas aplicam de verdade, sem perguntar. Soren Anderson e Richard Newell usaram um programa do governo dos Estados Unidos que manda equipes de universidades a fábricas pequenas e médias, de graça, para apontar economias de energia. Meses depois, a equipe liga e pergunta o que foi feito. São 38.920 projetos em 9.034 fábricas, de 1981 a 2000 [@anderson2004, p. 8, 10].

O payback médio dos projetos recomendados era de 1,29 ano. **Só 53% foram adotados** [@anderson2004, p. 11].

Para as 5.264 fábricas que aceitaram alguns e recusaram outros, os autores localizaram o ponto de corte. A mediana foi 1,2 ano, que equivale a uma taxa exigida de cerca de 80% ao ano. Em 79% delas, o corte ficou abaixo de dois anos [@anderson2004, p. 20-21]. É o que as próprias empresas dizem quando perguntadas: 85% acham pouco atraente um payback acima de dois anos [@anderson2004, p. 22].

Antes de concluir que as fábricas erram, leia os motivos registrados. Entre os projetos com motivo concreto anotado, mais de 75% foram recusados por razões econômicas, muitas delas fora da planilha da auditoria: risco de parar a produção, mudança na operação, incômodo para as pessoas. Falta de caixa respondeu por cerca de 10%, e falta de gente para analisar e executar, por 11% [@anderson2004, p. 22-23].

A conclusão dos autores é cautelosa e nos serve: quando um projeto bom no papel é recusado, pode haver um custo que a conta não viu [@anderson2004, p. 23]. As páginas citadas são da versão para discussão, de 2002. O dado também tem um limite: custo e economia são estimativas da auditoria, e não medições.

## Um mundo em que o corte curto está certo
Imagine que, a cada ano, exista uma chance de o projeto parar e nunca mais render nada: o contrato cai, a lei muda, a tecnologia envelhece, a patrocinadora sai. Vamos repetir o caso da Girassol com essa chance, sem descontar o tempo.

Faça primeiro uma linha à mão, com 20% de chance de parar por ano. A chance de o projeto estar vivo é 0,8 no ano 1, 0,64 no ano 2, 0,512 no ano 3, 0,41 no ano 4 e 0,33 no ano 5. Multiplique cada ganho pela chance do ano, some e tire o custo:

- **Matrícula:** $60 \times 0{,}8 + 60 \times 0{,}64 + 10 \times 0{,}512 = 91{,}5$. Menos 120, dá −28,5.
- **Energia solar:** $24 + 25{,}6 + 25{,}6 + 24{,}6 + 19{,}7 = 119{,}4$. Menos 120, dá −0,6.

As outras linhas saem do mesmo jeito. Os valores são o ganho médio, em milhares de reais:

| Chance de parar por ano | Matrícula | Energia solar |
|---|---|---|
| 0% | 10,0 | 120,0 |
| 10% | −10,1 | 50,6 |
| 20% | −28,5 | −0,6 |
| 30% | −45,2 | −37,8 |
| 40% | −60,2 | −64,4 |
| 50% | −73,8 | −83,1 |

Sem risco, a energia solar ganha por 120 a 10. Com 20% de chance de parar por ano, ela ainda perde menos, e as duas já dão prejuízo em média. Entre 30% e 40%, a ordem se inverte: a matrícula, que devolve cedo, passa à frente. **O payback escolhe certo quando o futuro pode ser interrompido de uma vez.** Nesses mundos, o ganho do ano 5 é quase uma ficção.

A tabela mostra também o que o payback não faz. Com 40% de risco, os dois projetos perdem dinheiro. A regra "o de menor payback" escolhe o menos ruim e não avisa que o certo é não fazer nenhum.

::: teorema O maior payback aceitável, com risco de interrupção
Um projeto custa $I$ e renderia $F$ por ano, durante $n$ anos. A cada ano, sobrevive com probabilidade $1-h$, de forma independente. Com taxa de desconto $k$ para o tempo, o VPL esperado é positivo se e só se o payback simples $P = I/F$ é menor do que
$$ P^* = \sum_{t=1}^{n}\left(\frac{1-h}{1+k}\right)^t < \frac{1-h}{k+h} $$
:::

::: demonstracao
A parcela do ano $t$ só chega se o projeto sobreviveu a $t$ anos, o que tem probabilidade $(1-h)^t$. O VPL esperado é $-I + F\sum_{t=1}^{n} q^t$, com $q = \frac{1-h}{1+k}$. Ele é positivo se e só se $I/F < \sum q^t$. Como $q<1$, a soma finita é menor do que a infinita, $\frac{q}{1-q} = \frac{1-h}{(1+k)-(1-h)} = \frac{1-h}{k+h}$.
:::

O nome disso, em estatística, é sobrevivência. O corte não pergunta "quando volta?". Pergunta "quanto do que está para voltar ainda vai estar vivo?".

Agora o corte deixa de ser um número herdado e vira uma conta. Com taxa de 10%, veja o payback máximo que ainda vale a pena:

| Chance de parar por ano | Projeto de 5 anos | De 10 anos | De 20 anos |
|---|---|---|---|
| 0% | 3,8 | 6,1 | 8,5 |
| 5% | 3,3 | 4,9 | 6,0 |
| 10% | 2,9 | 3,9 | 4,4 |
| 20% | 2,1 | 2,6 | 2,7 |
| 30% | 1,6 | 1,7 | 1,7 |

```svg alt="Duas curvas do maior payback aceitável. A do projeto de 20 anos cai de 8,5 para 1,7; a do projeto de 5 anos, de 3,8 para 1,6. Uma linha horizontal marca o corte de 3 anos" legenda="O corte certo depende do risco de o projeto parar. Na vertical, o maior payback que ainda vale a pena, em anos, com taxa de 10%. Onde a curva está acima da linha tracejada, um corte de 3 anos recusa projetos bons. Onde está abaixo, aprova projetos ruins."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M52 24V206H372" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="44" y="171.8" font-size="15" fill="#a9b7c6" text-anchor="end">2</text><path d="M52 166.8H372" stroke="#2a3644" stroke-width="1"/><text x="44" y="132.6" font-size="15" fill="#a9b7c6" text-anchor="end">4</text><path d="M52 127.6H372" stroke="#2a3644" stroke-width="1"/><text x="44" y="93.4" font-size="15" fill="#a9b7c6" text-anchor="end">6</text><path d="M52 88.4H372" stroke="#2a3644" stroke-width="1"/><text x="44" y="54.2" font-size="15" fill="#a9b7c6" text-anchor="end">8</text><path d="M52 49.2H372" stroke="#2a3644" stroke-width="1"/><path d="M52.0 39.1L57.2 45.2L62.4 51.0L67.6 56.6L72.8 61.8L78.0 66.8L83.2 71.6L88.4 76.1L93.6 80.4L98.8 84.6L104.0 88.5L109.2 92.2L114.4 95.8L119.6 99.2L124.8 102.5L130.0 105.6L135.2 108.6L140.4 111.5L145.6 114.2L150.8 116.9L156.0 119.4L161.2 121.8L166.4 124.1L171.6 126.4L176.8 128.5L182.0 130.6L187.2 132.5L192.4 134.4L197.6 136.3L202.8 138.0L208.0 139.7L213.2 141.4L218.4 143.0L223.6 144.5L228.8 146.0L234.0 147.4L239.2 148.8L244.4 150.1L249.6 151.4L254.8 152.6L260.0 153.8L265.2 155.0L270.4 156.1L275.6 157.2L280.8 158.3L286.0 159.3L291.2 160.3L296.4 161.3L301.6 162.2L306.8 163.1L312.0 164.0L317.2 164.9L322.4 165.7L327.6 166.5L332.8 167.3L338.0 168.1L343.2 168.9L348.4 169.6L353.6 170.3L358.8 171.0L364.0 171.7" fill="none" stroke="#34d399" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><path d="M52.0 131.7L57.2 132.7L62.4 133.8L67.6 134.8L72.8 135.8L78.0 136.8L83.2 137.7L88.4 138.7L93.6 139.6L98.8 140.6L104.0 141.5L109.2 142.4L114.4 143.3L119.6 144.2L124.8 145.1L130.0 146.0L135.2 146.8L140.4 147.7L145.6 148.5L150.8 149.3L156.0 150.1L161.2 150.9L166.4 151.7L171.6 152.5L176.8 153.3L182.0 154.1L187.2 154.8L192.4 155.5L197.6 156.3L202.8 157.0L208.0 157.7L213.2 158.4L218.4 159.1L223.6 159.8L228.8 160.5L234.0 161.2L239.2 161.8L244.4 162.5L249.6 163.1L254.8 163.7L260.0 164.4L265.2 165.0L270.4 165.6L275.6 166.2L280.8 166.8L286.0 167.4L291.2 168.0L296.4 168.5L301.6 169.1L306.8 169.6L312.0 170.2L317.2 170.7L322.4 171.3L327.6 171.8L332.8 172.3L338.0 172.8L343.2 173.3L348.4 173.8L353.6 174.3L358.8 174.8L364.0 175.3" fill="none" stroke="#facc15" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><path d="M52 147.2H372" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 6"/><text x="116" y="58" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">projeto que dura 20 anos</text><text x="60" y="179.2" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">dura 5 anos</text><text x="370" y="139.2" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">corte de 3 anos</text><text x="52" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="156" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">10%</text><text x="260" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">20%</text><text x="364" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">30%</text><text x="212" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">chance de parar, por ano</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="7s" repeatCount="indefinite" path="M52.0 39.1L57.2 45.2L62.4 51.0L67.6 56.6L72.8 61.8L78.0 66.8L83.2 71.6L88.4 76.1L93.6 80.4L98.8 84.6L104.0 88.5L109.2 92.2L114.4 95.8L119.6 99.2L124.8 102.5L130.0 105.6L135.2 108.6L140.4 111.5L145.6 114.2L150.8 116.9L156.0 119.4L161.2 121.8L166.4 124.1L171.6 126.4L176.8 128.5L182.0 130.6L187.2 132.5L192.4 134.4L197.6 136.3L202.8 138.0L208.0 139.7L213.2 141.4L218.4 143.0L223.6 144.5L228.8 146.0L234.0 147.4L239.2 148.8L244.4 150.1L249.6 151.4L254.8 152.6L260.0 153.8L265.2 155.0L270.4 156.1L275.6 157.2L280.8 158.3L286.0 159.3L291.2 160.3L296.4 161.3L301.6 162.2L306.8 163.1L312.0 164.0L317.2 164.9L322.4 165.7L327.6 166.5L332.8 167.3L338.0 168.1L343.2 168.9L348.4 169.6L353.6 170.3L358.8 171.0L364.0 171.7"/></circle></svg>
```

Uma regra de dois a três anos é sensata para quem perde um em cada cinco projetos por ano. Aplicada a um sistema de folha de pagamento, que vai existir enquanto houver empresa, ela recusa um projeto que se pagaria em seis anos e renderia por vinte.

O modelo é desta aula e tem simplificações: ganhos iguais, risco igual todo ano, perda total quando para. A direção do resultado combina com o que Mikhail Sokolov prova por outro caminho: o payback é a medida apropriada quando a dúvida principal é o projeto ser encerrado antes da hora por motivos de fora [@sokolov2024, p. 25].

## A medicina chegou à mesma conta por outro caminho
Um exame que procura câncer em quem não tem sintoma cobra na hora: desconforto, ansiedade, complicações, tratamentos desnecessários. O benefício, quando vem, demora anos. É um investimento com saída no começo e entrada no fim.

Sei Lee e colegas perguntaram quanto tempo. Reuniram cinco ensaios de mamografia e quatro de exame de sangue oculto nas fezes, feitos nos Estados Unidos, na Dinamarca, no Reino Unido e na Suécia. Para evitar uma morte por câncer de mama a cada mil mulheres examinadas, passaram-se em média **10,7 anos**, com intervalo de 95% entre 4,4 e 21,6. Para o câncer colorretal, 10,3 anos, entre 6,0 e 16,4 [@lee2012].

A conclusão tem a forma exata do nosso teorema. O exame é mais apropriado para quem tem expectativa de vida acima de dez anos. Para uma pessoa cuja vida provável é mais curta do que o tempo até o benefício, sobram os riscos imediatos [@lee2012]. O payback é comparado com a **sobrevivência**, e não com um número redondo escolhido em uma reunião.

Três coisas a medicina faz e os comitês de investimento quase nunca fazem.

**Ela mostra o intervalo.** De 4,4 a 21,6 anos é uma faixa enorme. Um slide com "payback de 2,3 anos" esconde uma faixa parecida.

**Ela usa o benefício medido em ensaios com sorteio**, e não o prometido por quem vende o exame.

**Ela pergunta por quem.** O corte depende de cada paciente, e não do hospital. Em uma empresa, o corte deveria depender do sistema: quanto tempo *este* deve durar?

O paralelo tem um limite que precisa ser dito. Um projeto recusado não sofre. Decidir sobre um exame é conversa entre a pessoa e quem cuida dela, e nenhuma regra de prazo decide sozinha. Nada aqui é orientação de saúde.

# linhas
## Quando o payback descontado e o VPL dizem a mesma coisa
A primeira passada mostrou que o payback descontado da energia solar é de 3,5 anos. Falta dizer o que se pode concluir disso. Existe uma situação em que ele decide tão bem quanto o VPL, e é bom conhecer a fronteira.

::: teorema Payback descontado dentro da vida útil
Suponha que o projeto tenha saída só no início: $I > 0$ e $F_t \ge 0$ para todo $t \ge 1$. Então o payback descontado existe, e acontece até o ano $n$, se e só se $\mathrm{VPL} \ge 0$.
:::

::: demonstracao
O saldo descontado $D_t = -I + \sum_{s\le t} F_s(1+r)^{-s}$ nunca diminui, porque toda parcela é positiva ou zero. Se ele chega a zero em algum ano até $n$, continua maior ou igual a zero em $D_n$, que é o VPL. No sentido contrário, se $D_n = \mathrm{VPL} \ge 0$ e $D_0 = -I < 0$, então o saldo passou por zero no caminho.
:::

A condição faz todo o trabalho. Permita uma saída no fim, e a conclusão cai. Harold Marshall, no guia que preparou para o instituto de padrões dos Estados Unidos, dá um exemplo que cabe em uma linha: um projeto custa 1.000 e devolve 800, 500, −100 e −300. O payback simples é de 1,4 ano, e o descontado, de 1,7, ótimos nos dois casos. O VPL a 10% é **−140** [@marshall1984, p. 43].

Em tecnologia, esse fim negativo tem nome: desligar, migrar os dados, pagar a multa de saída, manter um sistema velho que ninguém quer mais. Sempre que houver um gasto grande depois da data da volta, o payback descontado dá uma aprovação falsa.

## Uma fórmula para a conta descontada, e um limite que surpreende
Com ganho igual todo ano, não é preciso somar parcela por parcela.

::: teorema Payback descontado com ganhos iguais
Seja $P = I/F$ o payback simples. Se $rP < 1$, o payback descontado é
$$ P_d = \frac{-\ln(1 - rP)}{\ln(1+r)} $$
Se $rP \ge 1$, ele não existe: o projeto nunca se paga, por mais que dure.
:::

::: demonstracao
Queremos $P_d$ com $F\cdot\frac{1-(1+r)^{-P_d}}{r} = I$. Multiplique por $r/F$: $1-(1+r)^{-P_d} = rP$. Então $(1+r)^{-P_d} = 1-rP$, que só tem solução se o lado direito for positivo. Tire o logaritmo. A fórmula aparece no guia de Marshall [@marshall1984, p. 15-16].
:::

| Payback simples | Descontado a 5% | A 10% | A 15% |
|---|---|---|---|
| 2 anos | 2,2 | 2,3 | 2,6 |
| 4 anos | 4,6 | 5,4 | 6,6 |
| 6 anos | 7,3 | 9,6 | 16,5 |
| 8 anos | 10,5 | 16,9 | nunca |

Para paybacks curtos, descontar quase não muda nada, e discutir qual versão usar é perda de tempo. Para longos, muda tudo. **Um payback simples de oito anos, a 15%, é um projeto que nunca se paga.** A regra de bolso: se o payback vezes a taxa chega perto de 1, pare e calcule o VPL.

A mesma fórmula reaparece com outros nomes. Mary Katherine de Souza propôs, em dissertação na UFPE, um "ponto de equilíbrio do investimento" que inclui o valor do dinheiro no tempo e dispensa a escolha de um prazo máximo [@souzamk2006]. Em um dos exemplos dela, com 200 mil investidos, 37,5 mil por ano e 12% de taxa, o ponto fica em 9,02 anos [@souzamk2006, p. 54]. Refizemos a conta com a fórmula acima e saiu 9,01. Para ganhos iguais, os dois são o mesmo número. A diferença é de leitura: ela insiste em olhar o lucro que sobra *depois* do ponto, que é o conselho certo para qualquer payback.

## De quando você começou a contar?
A definição diz "hoje". As propostas raramente dizem que dia é hoje, e a escolha muda o prazo mais do que qualquer taxa.

Um caso inventado. Um sistema custa 240, pagos em doze parcelas de 20 durante a implantação. Depois entra em uso, e a adoção leva seis meses para chegar ao ganho cheio, de 10 por mês. A proposta divide 240 por 10 e anuncia "24 meses".

| Contando a partir | O dinheiro volta no |
|---|---|
| da conta da proposta | mês 24 |
| do dia em que o ganho ficou cheio | mês 21 |
| do primeiro dia de uso | mês 27 |
| do primeiro pagamento | mês 39 |

As quatro linhas descrevem o mesmo projeto. A última é a que interessa a quem cuida do caixa, porque mede quanto tempo o dinheiro ficou fora. E é a que menos aparece. O guia de Marshall é claro neste ponto: conta-se da data do investimento inicial [@marshall1984, p. 10]. Se a implantação dura um ano, o ano entra.

## A inflação encurta o payback sem melhorar nada
Um projeto custa 100 e rende 25 por ano, em preços de hoje. O payback é de quatro anos. Se os preços sobem 10% ao ano e o ganho acompanha, os recebimentos em reais da época são 27,5, 30,3, 33,3 e 36,6. A soma chega a 100 em **3,2 anos**. Com inflação de 5%, em 3,6.

O projeto não melhorou. Os reais que voltaram compram menos do que os que saíram. Quem compara um payback calculado com reajustes a outro calculado em preços de hoje está comparando duas moedas. O descontado resolve, desde que a taxa seja da mesma espécie do fluxo: nominal com nominal, real com real. A regra e a prova estão em [aula:vpl].

O efeito importa em contratos. Uma economia que segue a inflação, como salário ou energia, encurta o prazo nominal. Uma receita fixa em contrato, não. Dois projetos com o mesmo "25 por ano" no slide podem ter prazos diferentes só por causa da cláusula de reajuste.

## O corte certo muda com a vida do projeto
Uma empresa costuma ter um corte só. A teoria pede vários. Anderson e Newell lembram em que condição o corte de payback e o VPL levam à mesma decisão: ganhos anuais constantes e a mesma duração [@anderson2004, p. 14]. Fora dela, o corte equivalente ao VPL se move.

Com ganhos iguais, o VPL é positivo quando o payback é menor do que o fator $a(r,n) = \frac{1-(1+r)^{-n}}{r}$, o mesmo da anuidade em [aula:vpl]. Isso dá uma tabela de cortes:

| Vida útil | Corte a 8% | A 10% | A 15% |
|---|---|---|---|
| 3 anos | 2,6 | 2,5 | 2,3 |
| 5 anos | 4,0 | 3,8 | 3,4 |
| 10 anos | 6,7 | 6,1 | 5,0 |
| 20 anos | 9,8 | 8,5 | 6,3 |

Compare com um corte fixo de três anos. Ele **aprova** um projeto que se paga em 2,8 anos e dura três: a 10%, isso destrói valor. E **recusa** um que se paga em cinco anos e dura vinte, com VPL de 70% do custo. O corte único erra para os dois lados, e o erro tem direção conhecida: favorece o que envelhece depressa.

Para uma carteira de tecnologia, o efeito acumulado é visível. Passam os projetos de tela, relatório e integração rápida. Ficam para trás os de infraestrutura, dados e segurança, que rendem por muitos anos. Ninguém decidiu isso. A regra decidiu.

## Em uma plataforma, o payback se conta em usos
Um componente compartilhado, uma biblioteca interna ou uma plataforma não rende por ano. Rende **por equipe que usa**. O tempo só entra depois.

A conta tem trinta anos na literatura de reúso de software. Considere que fazer uma peça comum custa 1. Fazê-la reutilizável custa $E$, maior do que 1, porque é preciso generalizar, documentar e testar mais. Integrar a peça pronta em um produto custa $b$, menor do que 1. Sem reúso, $N$ produtos pagam $N$. Com reúso, pagam $E + Nb$. O investimento se paga quando
$$ E + Nb \le N \quad\Longleftrightarrow\quad N \ge \frac{E}{1-b} $$

William Frakes e Carol Terry reuniram, em 1996, os modelos e as poucas medidas que existiam. Em um grande projeto de controle de tráfego aéreo, desenvolver para reúso custou muitas vezes o **dobro** do desenvolvimento comum [@frakes1996, p. 419]. Reaproveitar só a parte programada, refazendo análise, desenho e testes, tem $b$ estimado em 0,85. Reaproveitar também os requisitos e o desenho, em 0,08 [@frakes1996, p. 418]. Ponha os dois na fórmula, com $E=2$:

| Custo de integrar, $b$ | Usos até empatar |
|---|---|
| 0,08 | 2,2 |
| 0,50 | 4,0 |
| 0,85 | 13,3 |

Um estudo com componentes reais encontrou a mesma dispersão: duas reutilizações para as peças mais simples, cerca de cinco para as médias e treze para a mais complexa [@frakes1996, p. 420]. **O que decide o payback de uma plataforma é o custo de quem a adota, e não o custo de quem a constrói.** Reduzir $b$ de 0,85 para 0,50 corta nove usos do caminho. Nenhuma economia na construção faz isso.

Para voltar aos anos, divida os usos pelo ritmo de adoção. Quatro usos, com duas equipes entrando por ano, são dois anos, mais o tempo de construir. Se a adoção depende de convencer cada equipe, o ritmo é a premissa mais frágil do caso, e deveria aparecer em negrito.

O aviso dos autores merece ser repetido: nenhum dos modelos de custo e benefício que eles revisaram tinha sido derivado de dados nem validado com dados [@frakes1996, p. 417]. Os números são de outra época, de projetos em Ada. Use a fórmula, e meça o seu $b$.

## O ROI contábil melhora sozinho quando o equipamento envelhece
O ROI de Donaldson Brown usa o capital que está no balanço. O balanço desconta a depreciação todo ano. Vamos seguir um projeto cujo retorno verdadeiro é de exatos 10% ao ano, do primeiro ao último dia.

Ele custa 1.000, dura cinco anos e devolve 263,8 por ano. É a parcela que, a 10%, paga exatamente o custo: $263{,}8 \times 3{,}791 = 1.000$. A depreciação é de $1.000/5 = 200$ por ano, e o lucro fica em $263{,}8 - 200 = 63{,}8$, igual em todos os anos.

No ano 1, o capital no balanço é 1.000. O ROI contábil é $63{,}8/1.000 = 6{,}4\%$. O capital usado custa 10% de 1.000, ou 100, e o que resta do lucro depois desse custo é $63{,}8 - 100 = -36{,}2$. Repita a conta com o capital de cada ano:

| Ano | Capital no balanço | Lucro | ROI contábil | Lucro menos o custo do capital |
|---|---|---|---|---|
| 1 | 1.000 | 63,8 | 6,4% | −36,2 |
| 2 | 800 | 63,8 | 8,0% | −16,2 |
| 3 | 600 | 63,8 | 10,6% | 3,8 |
| 4 | 400 | 63,8 | 15,9% | 23,8 |
| 5 | 200 | 63,8 | 31,9% | 43,8 |

```svg alt="Cinco barras do ROI contábil: 6,4%, 8,0%, 10,6%, 15,9% e 31,9%. Uma linha tracejada marca o retorno verdadeiro, 10%" legenda="O equipamento envelhece e o ROI contábil melhora. Cada barra é o lucro do ano dividido pelo capital que restava no balanço. O projeto rende 10% ao ano do começo ao fim, e nenhuma barra mostra isso."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M24 210H384" stroke="#a9b7c6" stroke-width="2"/><rect x="36" y="178" width="48" height="32" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="60" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">6,4%</text><text x="60" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="106" y="170" width="48" height="40" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="130" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">8,0%</text><text x="130" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="176" y="157" width="48" height="53" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="200" y="148" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">10,6%</text><text x="200" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="246" y="130.5" width="48" height="79.5" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="270" y="121.5" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">15,9%</text><text x="270" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="316" y="50.5" width="48" height="159.5" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="340" y="41.5" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">31,9%</text><text x="340" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><path d="M24 160H384" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 6"/><text x="26" y="128" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">retorno verdadeiro</text><text x="26" y="146" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">10%</text><text x="204" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">ano de uso do equipamento</text></svg>
```

O projeto não mudou. O retorno contábil vai de 6,4% para 31,9%, porque o lucro fica parado e o capital encolhe. **Em nenhum ano o número é 10%.**

Agora ponha uma pessoa no comando dessa área, avaliada pelo ROI. No ano 5, ela tem 31,9%. Se trocar o equipamento por um igual, novo, cai para 6,4%. A troca pode ser a melhor decisão para a empresa e é uma péssima notícia para ela. É um dos motivos pelos quais sistemas antigos sobrevivem: no balanço, eles parecem os mais rentáveis da casa. As regras de depreciação estão em [aula:depreciar].

::: debate Dá para tirar alguma conclusão do ROI contábil?
**Não.** Franklin Fisher e John McGowan escreveram em 1983 que não há como olhar para taxas de retorno contábeis e inferir algo sobre a rentabilidade econômica. A afirmação está citada na resposta que receberam [@long1983, p. 1].

**Sim, em média.** William Long e David Ravenscraft, economistas da agência antitruste dos Estados Unidos, responderam no mesmo ano. Apontaram um erro de cálculo nos exemplos, disseram que eles não representam os casos típicos e que há evidência de que os lucros contábeis dizem algo sobre o desempenho das empresas [@long1983, p. 1-2]. Reconheceram, porém, que a conta corrigida deixava a faixa de variação dos exemplos ainda *maior* [@long1983, p. 3].

**Onde cada um tem razão.** Para comparar centenas de empresas, erros de idade e de crescimento se compensam em parte, e a média informa. Para julgar uma área, em um ano, não há média que salve. Antes de comparar o ROI de duas áreas, pergunte a idade dos ativos de cada uma.

Não abrimos o artigo de Fisher e McGowan. O que está aqui vem da resposta, escrita por quem discordava.
:::

## O conserto existe há muito tempo: cobrar o aluguel do capital
A última coluna da tabela mostra uma alternativa. O **lucro residual** é o lucro do ano menos o custo do capital usado nele. É negativo nos dois primeiros anos e positivo nos três últimos. Trazido para hoje, soma zero, $-32{,}9 - 13{,}4 + 2{,}9 + 16{,}2 + 27{,}2 = 0$, que é o VPL do projeto. Não é coincidência.

::: teorema O lucro residual soma o VPL, com qualquer depreciação
Seja $B_t$ o capital no balanço ao fim do ano $t$, com $B_0 = I$ e $B_n = 0$. A depreciação do ano é $d_t = B_{t-1}-B_t$. O lucro residual é $R_t = F_t - d_t - rB_{t-1}$. Então
$$ \sum_{t=1}^{n}\frac{R_t}{(1+r)^t} = \mathrm{VPL} $$
para **qualquer** escolha de $B_1, \dots, B_{n-1}$.
:::

::: demonstracao
Substituindo $d_t$, $R_t = F_t + B_t - (1+r)B_{t-1}$. Divida por $(1+r)^t$ e some:
$$ \sum_{t=1}^{n}\frac{F_t}{(1+r)^t} + \sum_{t=1}^{n}\frac{B_t}{(1+r)^t} - \sum_{t=1}^{n}\frac{B_{t-1}}{(1+r)^{t-1}} $$
As duas últimas somas se cancelam termo a termo, e sobra $\frac{B_n}{(1+r)^n} - B_0 = -I$. O total é o VPL.
:::

O resultado diz que a contabilidade pode escolher a depreciação que quiser: a soma não muda. Stefan Reichelstein foi além e argumentou que o lucro residual é a única medida linear, entre as feitas com dados contábeis, que leva quem decide a aceitar todos os projetos de VPL positivo, e só eles [@reichelstein1997].

Repare que isso vale para a soma, e não para cada ano. No ano 1, o lucro residual é −36,2. Uma gestora que será promovida em dois anos ainda tem motivo para fugir de um projeto bom. A medida corrige a conta. O prazo do mandato continua sendo um problema de gente.

# quebre
## O payback que a proposta promete e o que o medidor mostra
O payback parece um dado. Ele é uma divisão entre um custo, que alguém orçou, e uma economia, que alguém imaginou. Quando pesquisadoras e pesquisadores voltaram para medir, encontraram surpresas nos dois sentidos.

Meredith Fowlie, Michael Greenstone e Catherine Wolfram avaliaram o maior programa residencial de eficiência energética dos Estados Unidos com um experimento, em uma amostra de cerca de 30 mil casas em Michigan. O programa troca isolamento e aquecedor de famílias de baixa renda. A economia prevista pelos modelos de engenharia foi **mais de três vezes** a medida. O custo ficou perto do dobro da economia de energia. Em outras palavras, a reforma não se paga só com a conta de luz e gás. As autoras e o autor procuraram a explicação mais comum, a de que as pessoas passam a aquecer mais a casa, e não encontraram aumento relevante de temperatura [@fowlie2018].

Agora o caso contrário. Um laboratório federal dos Estados Unidos acompanhou por anos oito prédios grandes na Califórnia, seis de escritórios, um laboratório e um hospital, depois de uma revisão fina dos sistemas de ar e iluminação. No conjunto, a economia medida foi **28% maior** do que a prometida. A média esconde o tamanho da dispersão: em um prédio, metade do previsto; em outro, mais de quatro vezes. E só 48 das 81 recomendações tinham sido executadas [@bourassa2004].

O segundo estudo traz um detalhe que toca direto no payback. A economia de eletricidade foi de cerca de 10,5% no segundo ano e caiu para perto de 8% no quarto [@bourassa2004]. Os ajustes se perdem: alguém muda uma configuração, um sensor sai do lugar. O payback simples supõe que o ganho do primeiro ano se repete. Se ele encolhe, a data da volta foge.

::: exemplo Quanto a data foge quando o ganho encolhe
Um projeto custa 300 e promete 100 por ano. Payback de 3 anos. Se o ganho cai 15% por ano, as parcelas são 100, 85, 72, 61 e 52. A volta acontece no ano 3,7. Se cai 35% por ano, a soma de todas as parcelas, para sempre, é $100/0{,}35 = 286$. **O projeto nunca se paga**, embora o slide diga três anos.
:::

Oito prédios não representam nada além deles mesmos, e o período pega uma crise de energia que fez todo mundo economizar mais em 2001. O que fica dos dois estudos é um hábito: peça a data da medição, e não só a da previsão.

## Um mesmo projeto, dois financiamentos, dois paybacks
Volte às casas de Fortaleza. O sistema de 20 mil reais, com a regra antiga, se paga em 4 anos e 10 meses à vista. Financiado em cinco anos, a 1,61% ao mês, em **7 anos e 5 meses** [@sousa2023, p. 76, 81]. As placas são as mesmas, e o sol também.

Dois erros opostos nascem daí. O primeiro é dizer que o projeto piorou. O projeto é o mesmo; o que mudou foi o segundo contrato, o do empréstimo, que cobra caro. O segundo é ignorar a diferença, porque "o investimento é bom de qualquer jeito". Para a família, os 31 meses a mais são reais.

Repare em quem fica em cada coluna. À vista compra quem já tem 20 mil reais. Financia quem não tem. A mesma tecnologia, no mesmo telhado, devolve o dinheiro mais tarde para quem tem menos. Quando alguém diz que uma família "não entende que se paga em cinco anos", vale perguntar em qual das duas colunas ela está.

O estudo registra também o efeito de uma lei. A Lei 14.300, de 2022, passou a cobrar gradualmente pelo uso da rede de quem gera a própria energia. Com a cobrança cheia, o mesmo sistema à vista passa a se pagar em 7 anos [@sousa2023, p. 76]. Quem pediu a ligação até janeiro de 2023 manteve a regra anterior por muitos anos [@sousa2023, p. 37]. É a chance de interrupção da parte "Veja acontecer", em versão suave: a regra muda no meio do caminho, e ter entrado antes vira um ativo. O estudo usa projeções, e a regulação continua mudando. Confira a regra vigente com a distribuidora e com quem projeta o sistema.

## Quem ganha com a pressa
Se o payback curto fosse só prudência, ele apareceria onde há risco. A economia oferece outra explicação, menos confortável.

M. P. Narayanan propôs em 1985 que quem dirige sabe mais sobre os projetos do que o mercado. Projetos que pagam cedo mostram resultado cedo, e resultado cedo constrói reputação. A preferência pela volta rápida serviria à carreira, e não à empresa. O argumento está resumido em um artigo de Tailan Chi e Dashan Fan, que registram também que outros autores o contestaram [@chi1997].

Há evidência de que a pressão existe. John Graham, Campbell Harvey e Shiva Rajgopal ouviram mais de 400 executivos e executivas de finanças. Mais da metade, 55,3%, disse que adiaria o início de um projeto para bater a meta de lucro, mesmo com uma pequena perda de valor [@graham2005, p. 35]. É uma declaração sobre uma situação hipotética, em um questionário, nos Estados Unidos. A direção impressiona porque as pessoas estão admitindo algo que as deixa mal.

Em tecnologia, a versão cotidiana tem outra cara. Uma liderança que fica em média dois anos no cargo não verá a volta de um projeto de quatro. O corte de dois anos pode ser, sem que ninguém o diga, a duração do mandato.

A pergunta que separa as duas explicações custa pouco: **"o corte de dois anos vem do risco do projeto, do nosso caixa ou do nosso calendário?"** As três respostas são possíveis. Só as duas primeiras são boas razões.

## A defesa que os livros não contavam
Durante décadas, os livros trataram o payback como erro. Martin Weingartner, em 1969, já pedia mais curiosidade: ele é uma medida grosseira de liquidez e da velocidade com que a incerteza se resolve, e quem quiser substituí-lo precisa oferecer algo que resolva esses problemas [@weingartner1969]. Trabalhos mais recentes deram razões formais.

**Esperar tem valor, e mais ainda nos projetos longos.** Boyle e Guthrie mostram que, quando os juros são incertos e o investimento não tem volta, o VPL mínimo que justifica investir *agora* aumenta com o payback. Se os juros caírem amanhã, o projeto longo é o que mais ganha, e investir hoje joga fora essa chance [@boyle2006, p. 3-4]. Eles não defendem escolher sempre o mais rápido. Defendem que o lento precisa de um VPL maior para passar [@boyle2006, p. 5].

**O estrago pode ser pequeno.** Ian Dobbs simulou uma empresa que usa taxa de corte de 25% e payback máximo de três anos, e comparou com a decisão ideal. Para projetos com algum crescimento ou com fluxo de caixa volátil, a perda de valor é modesta. A razão é curiosa: o projeto recusado cresce e passa no ano seguinte [@dobbs2009, p. 19, 24].

**As empresas têm motivos que sabem explicar.** O banco central da Austrália reuniu, em conversas com empresas, quatro deles: preservar caixa, desconfiar do futuro distante, compensar o otimismo de quem propõe e peneirar um excesso de propostas quando quem decide sabe menos do que quem pede [@rba2015, p. 5]. O prazo mais citado foi de três anos [@rba2015, p. 4].

Agora o outro lado das mesmas fontes. Dobbs mostra que a perda chega perto de **100%** quando o fluxo é estável e tende a cair [@dobbs2009, p. 18]. E avisa que o modelo dele não vale para projetos do tipo agora ou nunca [@dobbs2009, p. 21]. Um sistema interno que economiza trabalho repetitivo tem exatamente fluxo estável. Uma exigência regulatória com data é agora ou nunca. As condições em que o corte curto é inofensivo são as de um mercado em crescimento, e não as da infraestrutura.

::: debate O corte curto de payback protege ou empobrece?
**Protege**, dizem as empresas ouvidas na Austrália, porque as projeções chegam infladas e o caixa é finito [@rba2015, p. 5]. Boyle e Guthrie acrescentam que o instinto combina com o valor de esperar [@boyle2006, p. 7].

**Empobrece**, diz Marshall, que calcula a perda caso a caso e conclui que o payback só responde bem a uma pergunta, a do ano em que se empata [@marshall1984, p. 41, 48].

**Onde cada um tem razão.** O corte protege quando a chance de interrupção é alta, quando o projeto pode voltar à mesa no ano que vem ou quando os números vêm de quem quer a aprovação. Empobrece quando o ativo dura muito, o ganho é estável e a janela fecha. A primeira lista descreve um aplicativo novo. A segunda, um banco de dados.

Há uma saída para o otimismo que não usa o relógio: corrigir os números pela história de projetos parecidos, como mostra [aula:vpl]. O corte curto desconfia de todos por igual e castiga mais quem fez uma estimativa honesta de um projeto longo.
:::

## O aluguel que não tem payback
Trocar compra por assinatura muda o payback sem mudar o serviço. A tabela compara as duas formas de ter o mesmo sistema, com números inventados. Comprar custa 300 e economiza 120 por ano. Assinar custa 60 para implantar e, depois da mensalidade, deixa 45 por ano.

| | Comprar | Assinar |
|---|---|---|
| Saldo no começo | −300 | −60 |
| Fim do ano 1 | −180 | −15 |
| Fim do ano 2 | −60 | 30 |
| Fim do ano 3 | 60 | 75 |
| Fim do ano 4 | 180 | 120 |
| Fim do ano 5 | 300 | 165 |
| Payback | 300 ÷ 120 = 2,5 anos | 60 ÷ 45 = 1,3 ano |
| Maior exposição | 300 | 60 |
| VPL a 10% | 154,9 | 110,6 |

O VPL usa um número só: a 10%, receber 1 por ano durante cinco anos vale hoje 3,791. Comprar dá $120 \times 3{,}791 - 300 = 154{,}9$. Assinar dá $45 \times 3{,}791 - 60 = 110{,}6$.

```svg alt="Dois saldos acumulados em cinco anos. Comprar começa em menos 300 e chega a mais 300; assinar começa em menos 60 e chega a mais 165" legenda="O ponto mais fundo diz quanto se pode perder. Cada linha é o saldo acumulado. Assinar cruza o zero antes e arrisca pouco. Comprar arrisca cinco vezes mais e termina com quase o dobro. O payback só informa onde cada linha encontra o zero."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><path d="M50 128H376" stroke="#a9b7c6" stroke-width="2"/><path d="M56.0 224.0L118.0 185.6L180.0 147.2L242.0 108.8L304.0 70.4L366.0 32.0" fill="none" stroke="#6aaeff" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><path d="M56.0 147.2L118.0 132.8L180.0 118.4L242.0 104.0L304.0 89.6L366.0 75.2" fill="none" stroke="#facc15" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><circle cx="56" cy="224.0" r="7" fill="#6aaeff"/><circle cx="56" cy="147.2" r="7" fill="#facc15"/><text x="70" y="230" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">comprar: fundo de 300</text><text x="362" y="28" font-size="16" fill="#6aaeff" text-anchor="end" font-weight="700">+300</text><text x="374" y="101.2" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">+165</text><text x="62" y="117.2" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">assinar</text><text x="46" y="133" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="46" y="229" font-size="15" fill="#a9b7c6" text-anchor="end">−300</text><text x="46" y="152.2" font-size="15" fill="#a9b7c6" text-anchor="end">−60</text><text x="56" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="118" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="180" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="242" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="304" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="366" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="212" y="272" font-size="15" fill="#a9b7c6" text-anchor="middle">anos</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M56.0 224.0L118.0 185.6L180.0 147.2L242.0 108.8L304.0 70.4L366.0 32.0"/></circle></svg>
```

A assinatura se paga em 1,3 ano contra 2,5, e por esse critério ganha. O VPL diz o contrário: 110,6 contra 154,9, se o sistema durar os cinco anos. As duas coisas são úteis, e a que resume melhor a diferença é outra: a **maior exposição**, o ponto mais fundo do saldo. Quem compra pode perder até 300. Quem assina, 60.

Leve a pergunta para o lado certo. A assinatura custa 44 de valor esperado, em troca de reduzir de 300 para 60 o que está em risco. É um seguro, e agora tem preço. Se a chance de abandonar o sistema no primeiro ano é alta, o seguro vale. Se é baixa, saiu caro.

Existe um caso extremo. Um serviço sem custo de implantação tem payback zero, ou nenhum, conforme a planilha. Comparar payback com uma opção dessas é comparar com o vazio. E há uma versão que engana: fatiar um projeto grande em etapas para que cada uma tenha payback curto. A primeira fatia costuma trazer o ganho fácil, e a última, o custo difícil. Peça sempre o saldo acumulado do programa inteiro.

Se o gasto aparece como investimento ou como despesa é outra conversa, a de [aula:capex]. O payback não muda com o nome contábil, embora o ROI do balanço mude.

## Escolher pelo prazo quando a verba é curta
"Temos pouco dinheiro, então vamos fazer primeiro os que se pagam mais rápido." O raciocínio parece bom: o dinheiro volta e financia os próximos. Marshall mostra o que acontece com quatro projetos e verba de 1.800, a 10% [@marshall1984, p. 47]. Os dois de menor payback, com 1,2 ano cada, usam toda a verba e criam 609 por ano. A melhor dupla, com paybacks de 1,3 e 1,2, usa a mesma verba e cria **884**. A diferença entre as duas escolhas é um décimo de ano no payback e quase metade a mais de valor.

A causa é a vida útil. O projeto preferido pela regra dura dois anos. O que ficou de fora dura oito.

Mas e o argumento de que o dinheiro que volta cedo gira? Vale testá-lo no mundo mais favorável a ele. Suponha que a escola não tenha crédito nenhum, que possa repetir o mesmo projeto quantas vezes quiser, em qualquer tamanho, e que ponha nele tudo o que volta. A pergunta é quantos projetos novos cada opção consegue bancar por ano.

Os dois primeiros anos cabem no papel. No ano 1, um projeto de energia solar devolve 30, que pagam $30/120 = 0{,}25$ de projeto novo. No ano 2, o projeto original devolve 40, e o quarto de projeto devolve $0{,}25 \times 30 = 7{,}5$. São 47,5, ou 0,40 de projeto. Em uma planilha, cada ano é uma linha que soma o que os projetos dos cinco anos anteriores devolvem e divide por 120:

| Ano | Projetos novos com a matrícula | Projetos novos com a energia solar |
|---|---|---|
| 1 | 0,50 | 0,25 |
| 2 | 0,75 | 0,40 |
| 3 | 0,71 | 0,60 |
| 5 | 0,80 | 1,21 |
| 10 | 1,03 | 3,16 |
| 20 | 1,70 | 28,74 |

A matrícula larga na frente: no segundo ano, banca 0,75 de projeto novo contra 0,40. No quinto, já perdeu a dianteira. No vigésimo, a energia solar banca quase 29 projetos por ano, e a matrícula, 1,7. **Mesmo quando o dinheiro gira para sempre, o prazo de volta não decide a corrida.** O que decide é uma taxa.

::: teorema A velocidade do giro é a TIR
Um projeto custa $I$ e devolve $F_1,\dots,F_n \ge 0$, com mais de um ano de ganho positivo, entre eles $F_1$ e $F_2$. Se todo o dinheiro que volta é posto em cópias do mesmo projeto, o número $x_t$ de projetos novos por ano cresce, no longo prazo, à razão $1+\rho$, em que $\rho$ é a TIR.
:::

::: demonstracao
O dinheiro que volta no ano $t$ é $\sum_k F_k x_{t-k}$, então $x_t = \sum_{k=1}^{n} \frac{F_k}{I} x_{t-k}$. Uma solução da forma $x_t = \lambda^t$ exige $\sum_k F_k\lambda^{-k} = I$, que é a equação da TIR com $\lambda = 1+\rho$. Há uma única raiz positiva, porque o lado esquerdo diminui com $\lambda$. Para outra raiz $z$, real negativa ou complexa, vale $I = \lvert\sum F_k z^{-k}\rvert \le \sum F_k \lvert z\rvert^{-k}$, logo $\lvert z\rvert \le 1+\rho$. A igualdade pediria que todos os termos $z^{-k}$ com $F_k>0$ tivessem a mesma direção, e isso, com $F_1$ e $F_2$ positivos, só acontece se $z$ for a própria raiz positiva. A raiz $1+\rho$ domina as demais. O peso dela não é zero, porque uma sequência sempre positiva não pode ser guiada por raízes que trocam de sinal ou giram. Logo, a razão $x_{t+1}/x_t$ tende a $1+\rho$.
:::

Na conta feita até o ano 20, a razão entre os dois últimos anos é 1,248 para a energia solar, cuja TIR é 24,8%, e 1,051 para a matrícula, cuja TIR é 5,1%.

O mundo do teorema quase não existe: ninguém instala 29 vezes o mesmo telhado solar. Ele serve para fechar uma porta. Se nem ali o payback ordena os projetos, "volta rápido e financia os próximos" precisa de outra prova. Escreva quais são os próximos, com que ganho e em que data. Se eles existem, entram na conta como um programa inteiro.

## Quando o payback é do fornecedor
Há um payback que quase nunca aparece na mesa de quem compra: o de quem vende.

Um fornecedor oferece implantar um sistema "sem custo inicial". Alguém pagou a implantação, e foi ele. Suponha que tenha gasto 400 e ganhe 150 de margem por ano. O payback dele é de 2,7 anos. Agora leia o contrato com esse número na cabeça. O prazo mínimo é de três anos. A multa por sair no fim do segundo é próxima do que falta para ele recuperar: 100, sem juros, ou 184, com juros de 12% ao ano. **O prazo de fidelidade é o payback do fornecedor, escrito em juridiquês.**

Isso não é um golpe. É a mesma prudência que você teria. Saber disso muda a negociação, porque revela o que ele não pode ceder, que é sair antes da volta, e o que pode: baixar a multa mês a mês, conforme o investimento se paga. Depois da data da volta, o investimento deixa de justificar a multa. Se ela continua, a razão é outra, e vale perguntar qual. As cláusulas estão em [aula:clausulas], e o que prende você além delas, em [aula:lockin].

A lei brasileira de licitações faz esse raciocínio às claras. Existe nela o **contrato de eficiência**: a empresa contratada reduz uma despesa do órgão público, como a conta de luz, e recebe um percentual da economia. O prazo pode ir até 10 anos quando não há investimento. Se a contratada precisa construir benfeitorias que depois ficam para o Estado, o prazo pode chegar a 35 anos [@lei14133, art. 6º, LIII, e art. 110]. O legislador reconheceu que quem investe precisa de tempo para a volta, e ligou o prazo ao investimento. A lei trata também do que acontece quando a economia não vem, e isso é assunto de [aula:roiarmadilha]. Este resumo não substitui a leitura da lei nem a orientação jurídica do seu caso.

## Quando o payback não deve entrar

| Situação | O que acontece | Use |
|---|---|---|
| escolher entre alternativas | vence a de vida mais curta | VPL, ou anuidade equivalente |
| decidir o tamanho de um projeto | vence o menor | VPL de cada tamanho |
| gasto grande no fim | aprovação falsa | VPL com o desligamento dentro |
| obrigação legal | não há ganho para contar | menor custo que cumpre a regra |
| segurança, privacidade, acesso | o ganho é um dano que não ocorre | [aula:risco] |
| avaliar pessoas | ensina a escolher o que aparece logo | valor criado, com contexto |

E quando deve? Em quatro usos, ele é a ferramenta certa: medir por quanto tempo o caixa fica exposto; negociar a primeira entrega de um programa longo; pôr um teto em projetos que podem ser interrompidos; e conversar com quem não tem taxa de desconto. Nos quatro, ele entra como **limite**, e não como nota.

# agora
## Exercícios, do aquecimento à qualificação

::: exercicio 1. As três contas à mão
Uma oficina compra um equipamento por 90 e ganha 20, 30, 50 e 40 nos quatro anos seguintes. Calcule o payback simples com uma casa decimal, o ROI e o payback descontado a 10%.
:::

::: solucao
O saldo vai de −90 para −70, −40 e +10. A volta acontece no terceiro ano: faltavam 40 e entraram 50, então $2 + 40/50 = 2{,}8$ anos.

O ROI é $(140-90)/90 = 55{,}6\%$ em quatro anos.

Trazidos para hoje, os ganhos são 18,2, 24,8, 37,6 e 27,3. Depois de três anos faltam 9,5. O payback descontado é $3 + 9{,}5/27{,}3 = 3{,}3$ anos. O VPL é 17,9.
:::

::: exercicio 2. O que o comitê está pedindo
Um comitê aprova só projetos com payback de até três anos. Os projetos da área duram cerca de dez anos, com ganho estável. Que taxa ele está exigindo? O custo de capital é 13%. O que você diria na próxima reunião, em duas frases?
:::

::: solucao
Pela tabela da aula, 31% ao ano. O limite de cabeça, $1/3 = 33\%$, já dava a ordem de grandeza.

Uma boa fala: "Nosso corte de três anos equivale a exigir 31% ao ano em projetos que duram dez, e o nosso dinheiro custa 13%. Isso vem de um risco que conhecemos ou de um número que herdamos?" A pergunta não acusa ninguém e obriga a resposta a aparecer.
:::

::: exercicio 3. Dois ROIs, dois prazos
O projeto A tem ROI de 60% em dois anos. O projeto B, de 90% em quatro anos. Compare em base anual, supondo que tudo volta no fim. Depois refaça B supondo que as 190 unidades voltam em quatro parcelas iguais.
:::

::: solucao
Com tudo no fim, A rende $1{,}6^{1/2}-1 = 26{,}5\%$ ao ano e B, $1{,}9^{1/4}-1 = 17{,}4\%$. A parece melhor.

Com parcelas de 47,5 por ano, a TIR de B é 31,7%, e a ordem se inverte. O ROI de B é 90% nos dois casos. Sem as datas, ninguém consegue saber qual dos dois mundos é o verdadeiro.
:::

::: exercicio 4. O fim esquecido
Um sistema custa 500 e devolve 300, 300 e 100. No quarto ano, desligá-lo custa 250. Calcule payback, ROI e VPL a 10%. Qual das medidas mentiu?
:::

::: solucao
O payback simples é 1,7 ano. O ROI é $(450-500)/500 = -10\%$. O VPL é −75,0.

Nenhuma mentiu. O payback respondeu quando o saldo ficou positivo, e isso aconteceu mesmo, no segundo ano. O saldo voltou a ficar negativo depois, e ele já não estava olhando. O ROI só acusou o problema porque alguém pôs o desligamento na lista.
:::

::: exercicio 5. O corte para um contrato que pode não ser renovado
Um serviço depende de um contrato com 85% de chance de renovação a cada ano. A taxa é 12%. O projeto custa 400 e rende 150 por ano, por até seis anos. Ache o payback máximo aceitável e decida.
:::

::: solucao
Com $q = 0{,}85/1{,}12 = 0{,}759$, o teto é $\sum_{t=1}^{6} q^t = 2{,}55$ anos. O payback é $400/150 = 2{,}67$. Recuse, por pouco: o VPL esperado é −18.

Sem o risco, o VPL seria 217. O contrato incerto custa 235. Esse número diz quanto vale negociar uma multa por não renovação ou um prazo mínimo de dois anos. A resposta mais útil não é "recusar", e sim "recusar nestes termos".
:::

::: exercicio 6. A ordem dos ganhos
Sejam dados $n$ ganhos positivos, sem ordem definida. Mostre que, para uma taxa positiva, a ordem do maior para o menor dá o maior VPL e o menor payback simples, e que o ROI é igual em todas as ordens.
:::

::: solucao
**ROI.** Depende só da soma, que não muda.

**VPL.** Suponha uma ordem com $F_s < F_t$ e $s < t$. Trocar os dois de lugar muda o VPL em $(F_t - F_s)\left[(1+r)^{-s} - (1+r)^{-t}\right]$, que é positivo. Toda ordem que não seja decrescente pode ser melhorada por uma troca. Como há um número finito de ordens, a decrescente é a melhor.

**Payback.** Na ordem decrescente, a soma dos $t$ primeiros ganhos é a maior possível, para cada $t$. O saldo acumulado fica acima do de qualquer outra ordem em todos os anos. Com ganhos entrando de modo uniforme dentro do ano, ele continua acima entre um ano e outro, porque interpola valores maiores. Logo, chega a zero antes ou junto.

Consequência prática: entre projetos com os mesmos ganhos em ordens diferentes, payback e VPL concordam, e o ROI é indiferente. A briga entre payback e VPL vem do que acontece depois da volta, e não da ordem.
:::

::: exercicio 7. A média da frota
Uma empresa tem cinco equipamentos iguais aos da aula, com idades de 1 a 5 anos, um de cada. Qual é o ROI contábil do conjunto? Compare com os 10% verdadeiros e com o de cada equipamento.
:::

::: solucao
Cada um dá lucro contábil de 63,8, em um total de 319. O capital no início do ano é $1.000+800+600+400+200 = 3.000$. O ROI do conjunto é **10,6%**, perto dos 10%.

Os retornos individuais vão de 6,4% a 31,9%. A mistura de idades cancela quase todo o erro. É o argumento de quem defende o ROI contábil em médias grandes, e a razão pela qual ele falha em uma área pequena, cujos equipamentos têm todos a mesma idade.
:::

::: exercicio 8. Sem custo inicial
Um fornecedor oferece um sistema sem cobrar a implantação, com mensalidade maior e fidelidade de quatro anos. Você descobre que a implantação custou a ele cerca de 300 e que a margem anual é de 120. Qual é o payback dele? Que multa seria razoável para sair no fim do primeiro ano, sem juros? O que há de estranho nos quatro anos?
:::

::: solucao
O payback é $300/120 = 2{,}5$ anos. No fim do primeiro ano, ele recuperou 120 e faltam 180. Uma multa perto disso, que cai para 60 no fim do segundo ano e zera no meio do terceiro, cobre o investimento.

A fidelidade passa um ano e meio da data da volta. Esse trecho não protege o investimento; protege a receita. É o ponto a negociar. Uma pergunta que abre a conversa: "o que vocês investem aqui e em quanto tempo isso se recupera?". A resposta pode estar errada por boas razões, como custos que você não vê. O exercício é propor uma multa que diminua, e não provar que o outro lado mente.
:::

::: exercicio 9. Duas propostas, dois relógios
A proposta X anuncia payback de 20 meses "a partir da entrada em operação" e leva 10 meses para implantar, com tudo pago no início. A proposta Y anuncia 26 meses "a partir do investimento". Qual devolve o dinheiro antes? Que outra pergunta você faria?
:::

::: solucao
No mesmo relógio, X leva $10 + 20 = 30$ meses e Y, 26. Y devolve antes, embora o número anunciado seja maior.

Falta perguntar se os 20 meses de X supõem ganho cheio desde o primeiro dia. Se a adoção demorar, o prazo cresce outra vez. E falta a pergunta de sempre: o que cada uma entrega depois da volta?
:::

## Um caso com mais de uma resposta defensável

::: exercicio 10. As farmácias Boa Hora e a regra dos 24 meses
A rede de farmácias é fictícia, e os valores, em milhares de reais, foram inventados. A regra da casa é clara: só passa projeto com payback de até 24 meses. Três propostas chegam ao comitê.

| Ano | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| **A.** Atendimento automático | −240 | 160 | 140 | 40 | 0 | 0 |
| **B.** Sistema de estoque, comprado | −900 | 150 | 300 | 350 | 350 | 350 |
| **C.** O mesmo sistema, por assinatura | −150 | 60 | 150 | 180 | 180 | 180 |

B e C são o mesmo sistema; só se faz um. O que se sabe:

- A rede tem 1.300 em caixa e um acordo com o banco para nunca ficar abaixo de 300.
- Finanças usa 10% ao ano.
- A regra dos 24 meses foi criada em 2019, quando a rede quase fechou. Ninguém a revisou.
- Dos dez últimos sistemas implantados, dois foram abandonados antes de completar dois anos.
- O contrato de C permite reajuste anual, e o fornecedor aplicou 15% ao ano em outro cliente nos últimos dois anos.
- A gerente de uma loja diz que o atendimento automático vai aumentar a fila de quem precisa falar com a farmacêutica. Ninguém mediu.

Recomende, com números, e diga o que fazer com a regra.
:::

::: solucao
**As contas de partida.**

| | Payback | ROI em 5 anos | VPL a 10% | Maior exposição |
|---|---|---|---|---|
| A | 1,6 ano | 42% | 51 | 240 |
| B | 3,3 anos | 67% | 204 | 900 |
| C | 1,6 ano | 400% | 399 | 150 |

A regra aprova A e C e recusa B. O ROI de C impressiona pelo denominador: a mensalidade está escondida no ganho líquido.

**O reajuste.** A mensalidade de C é a diferença entre os ganhos de B e os de C: 90 no primeiro ano, 150 no segundo e 170 depois. Com 15% de reajuste a partir do segundo ano, os ganhos de C passam a ser 60, 128, 125, 91 e 53. O payback mal se move, 1,7 ano. O VPL cai de 399 para **199**, pouco menos do que o de B. A regra dos 24 meses não enxerga nada disso.

**O abandono.** Dois em dez antes de dois anos equivalem a cerca de 11% ao ano. Com essa chance, o VPL esperado de A cai para 4, o de B vai a −114 e o de C, sem reajuste, fica em 237. São só dez sistemas, e a estimativa é frágil. A direção é firme: o que põe 900 na mesa no primeiro dia sofre mais.

Respostas defensáveis:

1. **C, com teto de reajuste escrito no contrato**, e A só depois de um teste em duas lojas que meça a fila. Usa 150 de caixa e resiste ao abandono. É preciso dizer que, sem o teto, a vantagem sobre B some.
2. **B, fora da regra**, se a rede mostrar que o abandono dos dois sistemas teve causas que não se repetem. Deixa 400 em caixa, acima do piso. O custo dessa escolha é apostar 900 em uma amostra de dez.
3. **C por dois anos, com opção de compra negociada agora.** Compra tempo para saber se o sistema fica. Exige preço da opção por escrito.

**A regra.** Ela protegeu a rede em 2019, quando faltava caixa. Hoje sobram 1.000 acima do piso. O corte deveria virar dois: um limite de *exposição*, em reais, ligado ao caixa; e o VPL para escolher entre o que cabe nele. E deveria ganhar uma data de revisão.

Não se defende: escolher C porque tem ROI de 400%; recusar B porque a regra diz; aprovar A pelo payback sem responder à gerente.

**Como corrigir.** Dois pontos para cada item: percebe que B e C são alternativas, e não somáveis; refaz C com reajuste; usa o histórico de abandono e declara que a amostra é pequena; separa exposição de valor; trata a regra de 2019 como resposta a um problema com data; leva a fala da gerente a uma medição. Perde dois pontos quem compara os ROIs de A, B e C sem comentar o denominador.
:::

## Para usar na segunda-feira: a folha de uma página
Ela cabe em um slide e substitui a frase "o payback é de dois anos".

| Linha | Exemplo preenchido (fictício) | Por que está aqui |
|---|---|---|
| Maior exposição e data | 300 mil, em março | é o que se perde se parar |
| Payback simples e descontado | 2,5 e 3,0 anos | se a diferença é grande, o prazo é longo |
| O que acontece depois da volta | mais 2,5 anos de ganho; nenhum custo de saída | a parte que o payback não vê |
| ROI, com período e base | 100% em 5 anos, sobre 300 mil | sem isso, não compare |
| VPL, com taxa | 155 mil a 10% | a escolha entre alternativas |
| O que pode interromper | contrato com o fornecedor vence no ano 2 | é o que justifica um corte curto |
| Corte usado e de onde veio | 3 anos; limite de caixa, revisto em janeiro | para a regra não virar tradição |

E quatro frases para ter à mão:

1. **"Um dividido pelo payback dá a taxa máxima."** Serve para traduzir na hora.
2. **"O que acontece no dia seguinte à volta?"** Serve para tirar da sombra o fim do projeto.
3. **"Esse corte vem do risco, do caixa ou do calendário?"** Serve para separar prudência de pressa.
4. **"Quanto perdemos se pararmos no pior mês?"** Costuma ser a pergunta que o payback tentava responder.

Quem não tem taxa de desconto pode começar pela primeira e pela última. As duas não exigem nenhuma. A aula ensina o raciocínio e não substitui a orientação de profissional habilitado para o seu caso.

## Uma pesquisa pequena que dá para fazer
**Pergunta.** Em uma organização, o corte de payback muda a composição da carteira, com menos projetos de vida longa do que se esperaria pelo VPL?

**Método.** Reúna de 30 a 60 propostas dos últimos anos, aprovadas e recusadas. Para cada uma, anote custo, ganhos por ano, vida útil estimada, payback, decisão e o motivo escrito. Calcule o VPL com a taxa de finanças da época.

**Análise.** Conte quantas propostas de VPL positivo foram recusadas e compare a vida útil delas com a das aprovadas. Localize o corte de cada área como Anderson e Newell fizeram: o ponto médio entre o maior payback aceito e o menor recusado.

**Ameaças à validade.** As propostas mais longas podem nem ter sido escritas, porque todo mundo conhece o corte. É a parte mais importante e a que não está no arquivo: entreviste três ou quatro pessoas e pergunte o que elas deixaram de propor. Vida útil é estimativa de quem propõe. Trinta casos mostram um padrão e não provam causa.

**O que o resultado mudaria.** Se os recusados de VPL positivo forem poucos e pequenos, o corte está servindo bem como peneira, e Dobbs tem razão ali. Se forem longos e grandes, a empresa está pagando caro por uma regra de calendário.

# lembrar
## Onde a discussão está aberta

::: aberto O corte curto custa quanto, na prática?
Dobbs calcula perdas pequenas em uma classe de projetos e quase totais em outra, com um modelo [@dobbs2009, p. 18-19]. Anderson e Newell observam cortes muito curtos e suspeitam de custos que a planilha não vê [@anderson2004, p. 23]. **Falta a medida no meio:** quanto valor as empresas perderam de fato. **Como investigar:** achar um grupo que mudou o corte por decisão da matriz, sem mudar a estratégia, e comparar as unidades antes e depois. **Ameaça:** quem afrouxa o corte costuma estar com caixa sobrando. **O que mudaria a conclusão:** unidades com corte mais longo que aprovam mais e criam o mesmo valor.
:::

::: aberto Prudência ou calendário?
A explicação da carreira e a do valor de esperar preveem a mesma preferência por projetos rápidos. **Como separar:** se é o valor de esperar, a preferência deve crescer com a incerteza dos juros. Se é a carreira, deve crescer perto do fim do mandato, com a incerteza parada. **Dado:** decisões com data e tempo de cargo de quem assinou. **Ameaça:** mandatos terminam mais em épocas incertas, e os dois efeitos se misturam.
:::

::: aberto Qual é a vida útil de um sistema?
O corte certo depende da vida e da chance de interrupção, e quase nunca encontramos os dois números em estudos de caso de tecnologia. Não achamos, nesta busca, uma medida publicada e aberta de sobrevivência de sistemas em empresas brasileiras. **Como investigar:** montar uma curva de sobrevivência com o inventário de uma organização: data de entrada, data de saída, motivo. **Ameaça:** sistemas abandonados sem desligamento formal continuam na lista e fazem a vida parecer longa.
:::

## O que faria esta aula mudar de ideia
**"Payback é limite, e não nota."** Se o problema dominante for a interrupção, ele pode ser nota. Um país em guerra, um contrato que cai a qualquer mês, uma empresa sem crédito: nesses casos, ordenar pelo prazo é uma aproximação aceitável, e a tabela da Girassol com 40% de risco mostra isso.

**"O corte curto recusa a infraestrutura."** É uma dedução do modelo e combina com a direção dos dados. Não temos uma contagem em carteiras reais de tecnologia.

**"O ROI contábil engana."** Em médias grandes, engana menos. Se a sua empresa compara dezenas de unidades com ativos de idades variadas, a crítica perde força, como mostra o exercício 7.

## Se você guardar três frases
1. Todo corte de payback é uma taxa de juros. Divida 1 por ele e olhe para o que apareceu.
2. O payback mede por quanto tempo você está exposta; o que vem depois da volta decide se valeu.
3. Um ROI sem período, sem base e sem data não é um número. É um adjetivo.

A terceira frase é o assunto inteiro da próxima aula. Em [aula:roiarmadilha] você vê o que acontece com o percentual quando alguém escolhe o que entra em cima e o que entra embaixo.
