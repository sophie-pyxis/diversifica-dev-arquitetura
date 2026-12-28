# ideia
## Verificar é pagar para acreditar menos
A primeira passada deu três perguntas: existe, cobre, está atual? Elas dizem se um documento **pode** ser lido. Falta a pergunta seguinte: depois de ler, quanto devo mudar de opinião? Um papel verdadeiro, do serviço certo e feito ontem ainda pode não informar nada, se uma empresa ruim o conseguiria do mesmo jeito.

::: definicao Verificação de fornecedor, nesta aula
O trabalho, feito **antes de um compromisso**, de procurar os fatos que fariam você desistir, negociar ou se preparar. Ela termina em uma decisão escrita, com o que foi visto, o que não pôde ser visto e o que passa a ser vigiado.
:::

A definição é da aula. O nome usado nas empresas, *due diligence*, vem do direito e das finanças. César Martins Costa, em mestrado na Universidade Federal do Triângulo Mineiro, levou a prática do mercado financeiro para o cadastro de fornecedores de uma empresa brasileira do setor elétrico. A lista dele olha oito aspectos: contábil, técnico, tributário, ético, trabalhista, legal, jurídico e societário [@costa2021, p. 8]. Repare que segurança da informação não aparece com nome próprio. As listas nascem do que cada setor já sofreu.

O regulador financeiro europeu dá a ela três deveres vizinhos, que a prática costuma misturar. Antes de contratar tecnologia, a instituição precisa avaliar os riscos, incluindo o de concentração; fazer a verificação do fornecedor durante **toda** a seleção; e identificar conflitos de interesse [@dora2022, art. 28]. O guia do NIST acrescenta um aviso de humildade: a avaliação inicial não deve ser tratada como completa [@nist161, p. 41].

## Quatro coisas diferentes chegam com o nome de prova
| O que chega | Quem afirma | O que custa mentir | O que você aprende |
|---|---|---|---|
| Resposta a questionário | O próprio fornecedor | Pouco, até alguém conferir | O que ele aceita dizer por escrito |
| Certificado de sistema de gestão | Um organismo certificador, pago pelo fornecedor | Mais | Que existe um modo de cuidar, em um escopo |
| Relatório de auditoria com testes | Um auditor, pago pelo fornecedor | Mais ainda | Que controles foram testados, quando e com que falhas |
| Teste feito diante de você | O sistema | Muito | O que aconteceu naquele dia |

A tabela não é uma escada em que o último degrau dispensa os outros. O teste de recuperação feito na sua frente nada diz sobre as contas da empresa. E o questionário, tão criticado, faz uma coisa que os outros não fazem: transforma silêncio em afirmação assinada, que o contrato pode citar depois. Como escrever essa cláusula é assunto de [aula:clausulas].

## Quando qualquer um consegue o selo, o selo atrai quem precisa dele
A teoria que organiza esta aula nasceu em um mercado de carros usados. Se quem compra não distingue o carro bom do ruim, paga um preço médio; por esse preço, o dono do carro bom prefere não vender. O nome é **seleção adversa**. O selo de qualidade aparece como remédio. Ele funciona sob uma condição que se escreve em uma linha.

::: teorema Um certificado só informa se for mais fácil para quem merece
Seja $B$ o fato de a empresa ser boa e $S$ o fato de ter o selo. Com $0 < \Pr[B] < 1$ e $\Pr[S] > 0$, ver o selo aumenta a confiança, $\Pr[B \mid S] > \Pr[B]$, se e somente se $\Pr[S \mid B] > \Pr[S \mid \bar{B}]$.
:::

::: demonstracao
Escreva $p = \Pr[B]$, $a = \Pr[S \mid B]$ e $b = \Pr[S \mid \bar{B}]$. Pela regra de Bayes, $\Pr[B \mid S] = \frac{ap}{ap + b(1-p)}$. Como $p > 0$ e o denominador é positivo, esse valor supera $p$ quando $a > ap + b(1-p)$. Isso equivale a $a(1-p) > b(1-p)$ e, como $p < 1$, a $a > b$. Cada passo vale nos dois sentidos.
:::

Benjamin Edelman usou exatamente essa condição para testar selos de confiança na internet. Comparou cerca de meio milhão de sites populares com uma base independente de segurança. Entre os que tinham o selo mais conhecido, 5,4% não eram confiáveis. Entre os que não tinham, 2,5% [@edelman2009, p. 3-5]. O selo **diminuía** a confiança. Quem mais o procurava era quem mais precisava parecer honesto, e o certificador se apoiava sobretudo no que a própria empresa declarava.

O mesmo estudo traz a outra metade da história. Um segundo selo, que examinava melhor quem pedia, não tinha o problema: seus sites eram um pouco mais confiáveis que a média. Ele também era lento, tinha fila e reunia poucas centenas de empresas [@edelman2009, p. 6]. Certificação que informa custa caro e cresce devagar. Quando um selo é rápido, barato e todos passam, a condição do teorema merece dúvida.

::: limite De selo de site a certificado de segurança
O estudo é dos anos 2000, fala de privacidade em sites e a medida de "confiável" vem de um produto comercial. Não diz nada sobre a norma ISO 27001 ou sobre relatórios SOC. O que se leva é a **pergunta**: que tipo de empresa tentaria obter este papel e não conseguiria?
:::

## Pedir proposta compara; verificar confere
A fronteira com [aula:rfp] é de momento e de alvo. O pedido compara várias empresas pelo que mostram. A verificação toma uma ou duas finalistas e procura o que elas não mostraram. A nota de um critério permite compensação: exportação fraca, preço bom. A verificação tem perguntas em que nada compensa.

Os vizinhos do outro lado são a saída e o risco. Se a verificação encontra uma fraqueza com a qual você decide viver, ela vira uma linha em [aula:registrorisco] e um passo em [aula:saida]. Contratar inteligência artificial tem perguntas próprias, em [aula:fornia].

# imagine
## O que o laudo da casa ao lado mostra e o que ele esconde
**Onde acerta.** O documento é verdadeiro e não serve. A história separa duas dúvidas que costumam andar juntas: "é falso?" e "fala de quê?". Quase todo mundo só faz a primeira.

**Onde engana.** Casa tem número na porta. Um serviço de tecnologia não tem. O fornecedor pode usar o mesmo nome para dois produtos, hospedar um deles em outra empresa e mudar de endereço em um fim de semana. Descobrir **qual é a casa** é metade do trabalho.

**O que esconde.** Quem pagou o laudo? Na história, ninguém pergunta. Se o dono escolheu o eletricista, pagou a conta e pretende chamá-lo de novo no ano que vem, o eletricista tem um motivo para não ser severo. Ele pode ser honesto mesmo assim. A parte sobre auditoria mostra o que aconteceu quando alguém mediu.

# preveja
## O que não foi dito quase nunca soa como alarme
O fornecedor respondeu a dezenove das vinte perguntas. Preveja o que a sala faz com a vigésima. A teoria econômica faz uma previsão otimista: quem compra desconfia do silêncio, e por isso as empresas acabam contando tudo.

Ginger Zhe Jin, Michael Luca e Daniel Martin testaram a previsão em laboratório. Quem tinha notícia boa contava. Quem tinha notícia ruim ficava quieto, e com razão: as pessoas do outro lado **não desconfiavam o bastante**. Calar rendia dinheiro [@jin2021].

Vale ver por que a teoria era otimista, porque a prova mostra o ponto exato em que ela quebra.

::: teorema Se todos desconfiam na medida certa, só o pior se cala
Cada empresa tem uma qualidade $v$, entre valores possíveis em número finito. Ela pode mostrá-la com prova ou ficar em silêncio, e não pode mentir. Quem compra trata o silêncio como a qualidade média de quem se calou. Então nenhuma empresa acima da pior qualidade ganha ficando em silêncio.
:::

::: demonstracao
Suponha que se calem empresas de mais de uma qualidade, e seja $s$ a média delas. A melhor entre as caladas tem qualidade maior que $s$, porque uma média de valores diferentes fica abaixo do maior. Se ela mostrar a prova, passa a ser vista como o que é, e ganha. Logo, não se cala. Retirada ela, a média cai, e o argumento se repete com a seguinte. O processo só para quando todas as caladas têm a mesma qualidade. Se fosse uma qualidade acima da pior, a pior também se calaria, para parecer melhor, e haveria de novo duas qualidades. Resta a pior.
:::

A palavra que sustenta tudo é "trata". Se quem compra pensa "deve estar como as outras" e dá ao silêncio a média do **mercado inteiro**, toda empresa abaixo da média tem motivo para se calar. Foi o que o laboratório viu. O mercado não corrige isso sozinho. Quem corrige é a pessoa que lê a pasta e pergunta: "que tipo de empresa deixaria esta linha em branco?".

Isso explica por que "o teste de recuperação não veio" some da ata. A ausência não tem página para grampear. O remédio é dar corpo a ela: na folha de verificação, a linha existe antes da resposta, e um campo vazio aparece vazio.

## O nome do papel ocupa o lugar do conteúdo
Outra previsão comum: "se tem o relatório, tem o controle". Uma análise de 2026 leu 103 relatórios do tipo SOC 2, emitidos por 37 firmas de auditoria. Veja o que estava escrito dentro deles.

| Controle procurado | Relatórios que o traziam |
|---|---|
| Dupla verificação no acesso remoto | 77% |
| Dupla verificação para contas com poder de administração | 30% |
| As duas coisas | 24% |
| Cópia de segurança fora do ar ou que não se pode alterar | 0% |

Além disso, todos deixavam os subfornecedores fora do exame [@hitrust2026, p. 4, 11-14]. A leitura exige dois cuidados. Quem publicou vende uma certificação concorrente e escolheu quais controles procurar. E a própria análise reconhece que um controle ausente do relatório pode existir na empresa: o que não se pode é usar o relatório para afirmar que existe [@hitrust2026, p. 14].

Mesmo com o desconto, a tabela derruba a previsão. Dois relatórios com o mesmo nome podem cobrir coisas diferentes, porque **é o fornecedor quem descreve os controles** que serão examinados.

## O mercado também não sabe o que o certificado vale
Se o certificado fosse uma boa notícia inequívoca, as bolsas deveriam concordar. Não concordam.

| Estudo | O que analisou | O que encontrou |
|---|---|---|
| Deane e colegas, 2019 | 111 anúncios de ISO 27001 | Reação positiva e significativa no preço das ações [@deane2019] |
| Malliouris e Simpson, 2019 | 76 certificações ISO 27001, de 2001 a 2018 | Reação **negativa** e significativa [@malliouris2019, p. 1] |
| Os mesmos | 145 selos do programa básico britânico | Reação positiva [@malliouris2019, p. 1] |

Os três medem a opinião de investidores em poucos dias, e não segurança. As amostras são pequenas e de épocas diferentes. A conclusão que cabe é modesta: quem disser "certificação aumenta valor" ou "não serve para nada" está citando metade da estante. Não encontramos, nesta busca, um estudo que comparasse incidentes em empresas parecidas com e sem o certificado.

## Uma nota pronta parece mais precisa do que é
Omer Keskin e colegas pediram a quatro empresas que calculam risco cibernético a partir de dados públicos uma nota para a **mesma** organização, a universidade onde trabalham. Postas na mesma escala, as notas foram 57%, perto de 62%, 68% e 80%. Duas empresas a classificaram entre as piores do setor, uma disse "alto risco", e a quarta deu um B [@keskin2021, p. 14].

É um caso só, e os autores pedem amostras maiores. Ele já serve para uma previsão melhor: uma nota externa é boa para notar **mudança** no mesmo fornecedor, medido pela mesma empresa. Comparar o 68 de uma com o 80 de outra não quer dizer nada.

# rodar
## Comece pela pergunta barata que mais elimina
Ivo tem cinco verificações possíveis e pouco tempo. Se uma delas reprovar o fornecedor, as seguintes ficam desnecessárias. Em que ordem fazer? A intuição manda começar pela mais importante. A conta manda olhar duas coisas juntas: o que cada uma custa e a chance de ela encerrar o assunto.

::: teorema A melhor ordem é a do custo dividido pela chance de reprovar
Cada verificação $i$ custa $c_i$ e reprova com probabilidade $q_i > 0$, independente das outras. Para-se na primeira reprovação. O custo esperado é mínimo quando as verificações estão em ordem crescente de $c_i/q_i$.
:::

::: demonstracao
Tome uma ordem qualquer e duas verificações vizinhas, $i$ e depois $j$. Seja $P$ a chance de chegar até elas. As duas contribuem com $P\,(c_i + (1-q_i)\,c_j)$. Trocadas, contribuem com $P\,(c_j + (1-q_j)\,c_i)$. O que vem antes não muda. O que vem depois também não, porque a chance de passar pelas duas é $(1-q_i)(1-q_j)$ nas duas ordens. A primeira ordem é melhor ou igual quando $c_i + c_j - q_i c_j \le c_i + c_j - q_j c_i$. Cancelando as parcelas iguais, sobra $q_j c_i \le q_i c_j$, ou $c_i/q_i \le c_j/q_j$. Se uma ordem tem vizinhas fora de lugar, trocá-las não piora. Repetindo as trocas, chega-se à ordem crescente, que portanto é ótima.
:::

Os números abaixo são inventados: horas de trabalho e a chance, pela experiência da rede, de cada verificação barrar um fornecedor. O programa calcula a razão e, para conferir o teorema, experimenta as 120 ordens possíveis.

```python rodar
from itertools import permutations

provas = {
    "escopo": (1, 0.20),
    "referências": (3, 0.15),
    "invasão": (8, 0.25),
    "balanço": (6, 0.10),
    "recuperação": (40, 0.30),
}


def horas(ordem):
    chega, soma = 1.0, 0.0
    for nome in ordem:
        custo, barra = provas[nome]
        soma += chega * custo
        chega *= 1 - barra
    return soma


for nome, (custo, barra) in provas.items():
    print(f"{nome:12} {custo / barra:6.1f}")

todas = sorted(permutations(provas), key=horas)
print("melhor:", " > ".join(todas[0]), round(horas(todas[0]), 1))
print("pior:  ", " > ".join(todas[-1]), round(horas(todas[-1]), 1))
```

A melhor ordem gasta 30 horas em média, e a pior, 51. O teste de recuperação é a verificação que mais reprova e fica por último, porque custa 40 horas. Ler o escopo do certificado leva uma hora e vem primeiro.

Duas adaptações para a vida real. Verificações que dependem de outra pessoa entram pelo **prazo**, e não só pelas horas: peça hoje o que demora três semanas. E, se a reprovação não encerra o caso, e sim abre uma negociação, a regra perde a força. Nessa hora, faça primeiro o que mais muda o preço ou o contrato.

## Quando vale verificar mais uma coisa
Sempre existe mais um documento a pedir. A decisão de parar também tem conta. Seja $p$ a chance de haver um defeito grave, $L$ a perda se você assinar com ele, $A$ o custo de escolher a alternativa, $d$ a chance de a verificação encontrar o defeito quando ele existe e $c$ o que ela custa. Ela se paga quando

$$ p\,d\,(L - A) > c $$

Com $p = 10\%$, $d = 70\%$, uma perda de R\$ 600 mil e uma alternativa que custa R\$ 100 mil a mais, a verificação vale até R\$ 35 mil. O teste acompanhado da primeira passada, se custar R\$ 20 mil, compensa.

Cada letra ensina a encurtar uma discussão. Se a perda é pequena ou a saída é barata, $L - A$ encolhe, e verificar demais é desperdício. Se você assinaria **qualquer que fosse o resultado**, a verificação não vale nada, por melhor que seja: ela não muda a decisão. Esse último caso é o mais comum. A equipe preenche a folha com o contrato já marcado para sexta-feira.

A fórmula deixa de fora o alarme falso, que faz recusar um fornecedor bom. Ele é o assunto da próxima seção.

## As três saídas da primeira passada têm um ponto de virada
Na primeira passada, faltava o teste de recuperação, e havia três caminhos: esperar o relatório, assinar com condição ou pagar um teste acompanhado. Cada um aposta em uma coisa. Dê letras a elas. Seja $q$ a chance de o teste reprovar, $I$ o trabalho de instalar que se perde se a rede precisar sair, $T$ o preço do teste pago e $W$ o que custam 15 dias de aula sem sistema.

| Caminho | Custo esperado | Do que depende |
|---|---|---|
| Esperar | $W$, sempre | De quanto a secretaria aguenta |
| Assinar com condição | $q\,I$ | De o teste dar certo |
| Pagar o teste agora | $T$ | De ter dinheiro e alguém que assista |

A condição vence o teste pago quando $q\,I < T$, ou $q < T/I$. Com números inventados, R\$ 12 mil pelo teste e R\$ 40 mil de instalação, a virada fica em 30%. Quem acredita que a Cajueiro testa mesmo, e dá 10% de chance de falha, assina com condição: o custo esperado é R\$ 4 mil. Quem ouviu o silêncio ao telefone e pensa em 50% paga o teste.

A conta mostra onde está a discordância entre Teresa e Ivo. Os dois podem querer a mesma coisa e ter valores diferentes para $q$. Perguntar "que chance você dá?" acalma mais que repetir argumentos. E ela esconde uma hipótese grande: supõe que a rede **sai mesmo** se a condição falhar. Depois de 45 dias de instalação, com o ano letivo à porta, muita gente fica. Se você sabe que ficaria, o custo da condição não é $q\,I$. É a perda inteira de ter assinado com o defeito, e então o teste pago ganha quase sempre.

## Um modelo que acerta quase sempre pode errar em metade dos alarmes
Ferramentas de risco dizem se uma empresa está perto de quebrar. Allisson Silva dos Santos, em mestrado na Universidade Federal da Paraíba, testou vários algoritmos com uma média de 299 empresas da bolsa brasileira por ano, de 2010 a 2020. O melhor, contra um índice contábil conhecido, encontrou 321 das 358 observações de maior risco e marcou por engano 23 das outras 1.044 [@santos2021, p. 49]. A tese usa os nomes "falso positivo" e "falso negativo" trocados em relação ao costume; a conta aqui segue as quantidades.

São números excelentes. O que acontece se um modelo com esse desempenho olhar os **seus** fornecedores, entre os quais quebrar é raro?

```python rodar
from fractions import Fraction as F

acerta = F(321, 358)
alarme_falso = F(23, 1044)

print("em 1.000 empresas, com o mesmo modelo")
for em_risco in (255, 100, 50, 20):
    certos = em_risco * acerta
    falsos = (1000 - em_risco) * alarme_falso
    parte = certos / (certos + falsos)
    print(
        f"risco real {em_risco / 10:4.1f}%:"
        f" {float(certos + falsos):4.0f} alarmes,"
        f" {float(100 * parte):3.0f}% certos"
    )
```

Na bolsa, com um quarto das observações em risco, 93% dos alarmes eram certos. Se só 2% dos fornecedores estiverem em risco, mais da metade dos alarmes cai sobre empresas saudáveis. O modelo não piorou. Mudou a **população**.

```svg alt="Dois quadros com 40 bolinhas. No primeiro, 37 estão cheias e 3 vazias. No segundo, 18 estão cheias e 22 vazias" legenda="Cada bolinha é um alarme. Cheia: a empresa está em risco. Vazia: o alarme caiu sobre uma empresa saudável. O modelo é o mesmo nos dois quadros."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Na bolsa: 25,5% em risco</text><circle cx="30" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="54" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="78" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="102" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="150" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="174" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="198" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="222" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="246" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="30" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="54" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="78" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="102" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="150" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="174" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="198" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="222" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="246" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="30" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="54" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="78" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="102" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="150" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="174" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="198" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="222" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="246" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="30" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="54" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="78" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="102" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="150" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="174" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="198" cy="124" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="222" cy="124" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="124" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="276" y="72" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">37 certos</text><text x="276" y="98" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">3 falsos</text><text x="20" y="172" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Nos seus fornecedores: 2% em risco</text><circle cx="30" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="54" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="78" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="102" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="150" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="174" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="198" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="222" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="246" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="30" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="54" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="78" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="102" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="150" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="174" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="198" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="222" cy="218" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="218" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="30" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="54" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="78" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="102" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="126" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="150" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="174" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="198" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="222" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="30" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="54" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="78" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="102" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="126" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="150" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="174" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="198" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="222" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="276" y="214" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">18 certos</text><text x="276" y="240" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">22 falsos</text><text x="200" y="314" font-size="15" fill="#a9b7c6" text-anchor="middle">de cada 40 alarmes do mesmo modelo</text><circle class="pulso" r="4" fill="#ffffff"><animateMotion dur="4s" repeatCount="indefinite" path="M20 266H252"/></circle></svg>
```

Há um segundo problema, mais fundo. As "empresas em risco" do estudo não quebraram. Foram marcadas assim por um índice. O trabalho comparou dois índices, e eles só concordaram em 41,6% das observações que o primeiro chamava de maior risco [@santos2021, p. 45]. O algoritmo aprendeu a imitar uma régua, e a outra régua discorda dela. Trate o alarme como motivo para **ler as contas**, e nunca como motivo para recusar.

## Três papéis que repetem a mesma fonte valem quase um
A pasta da Cajueiro tem um certificado, uma carta do organismo certificador e uma apresentação que cita os dois. Três documentos. Quanta confiança eles somam?

A regra de Bayes tem uma forma que responde sem esforço. Escreva a confiança como **chances**: bom contra ruim. Se 9 em cada 10 fornecedores são bons, as chances são 9 para 1. Cada prova multiplica as chances por quantas vezes ela é mais provável em uma empresa boa do que em uma ruim.

$$ \frac{\Pr[B \mid E_1, E_2]}{\Pr[\bar{B} \mid E_1, E_2]} = \frac{\Pr[B]}{\Pr[\bar{B}]} \cdot \frac{\Pr[E_1 \mid B]}{\Pr[E_1 \mid \bar{B}]} \cdot \frac{\Pr[E_2 \mid B, E_1]}{\Pr[E_2 \mid \bar{B}, E_1]} $$

O último termo é o que interessa. Ele pergunta quanto a segunda prova acrescenta **depois** da primeira. A carta do certificador existe sempre que existe o certificado, na empresa boa e na ruim. O fator é 1, e as chances não se movem. O mesmo vale para a apresentação.

Compare com duas provas de origens diferentes, com números inventados. Um relatório de auditoria sem exceção grave é duas vezes mais provável em empresa boa. Uma recuperação feita diante de Ivo, com dados que ele escolheu, é cinco vezes mais provável. As chances vão de 9 para 1 a $9 \cdot 2 \cdot 5 = 90$ para 1, supondo que uma não dependa da outra. A confiança passou de 90% para 98,9% com dois documentos, e com os três primeiros quase não saiu do lugar.

A regra prática cabe em uma pergunta: **se a primeira prova estivesse errada, esta outra também estaria?** Se a resposta é sim, ela não é uma segunda prova. É a mesma, com outra capa.

## A validade de uma prova depende do que pode mudar
A rede escolheu 12 meses como limite. De onde vem um número desses? De quanto tempo aquilo que o papel descreve costuma ficar parado. Se uma empresa muda algo importante, como nuvem, dono ou equipe principal, em média uma vez a cada $m$ meses, e se as mudanças chegam sem aviso, a chance de nada ter mudado depois de $t$ meses é $e^{-t/m}$.

Para uma empresa que muda a cada 30 meses, um relatório de 5 meses ainda descreve o presente com chance de 85%. O de 20 meses, com 51%: cara ou coroa. Para uma empresa jovem, que muda a cada 10 meses, o relatório de 5 meses já caiu para 61%, e o de 20, para 14%.

O modelo é grosseiro, porque mudanças vêm em ondas. Ele ensina duas coisas. O mesmo prazo para todos os documentos é uma comodidade, e não uma verdade: contas de uma empresa estável envelhecem devagar, e a lista de quem tem acesso envelhece em semanas. E existe um atalho melhor que o prazo: perguntar **o que mudou desde a data do papel**. Uma resposta assinada rejuvenesce o documento ou o aposenta.

## O caixa médio conta outra história que o caixa do último dia
A primeira passada mostrou que o saldo esconde a dependência de um cliente. Ele esconde também o calendário. Uma empresa pode pagar menos aos seus fornecedores em dezembro, receber adiantado e fechar o ano com pouca dívida. A foto é verdadeira e foi tirada no melhor dia.

A construtora britânica Carillion publicou os dois números. No fim de 2016, a dívida líquida era de £219 milhões. A **média do ano** era de £587 milhões [@naocarillion2018, p. 23]. A diferença estava nas contas que a própria empresa divulgava. O caso inteiro aparece adiante.

Para uma empresa pequena, que não publica nada, cinco perguntas substituem um balanço bonito:

1. Qual foi o **menor** saldo de caixa dos últimos doze meses, e em que mês?
2. Quanto da receita vem do maior cliente, e quando vence o contrato dele?
3. Em quantos dias vocês pagam quem trabalha para vocês?
4. Se nenhum cliente novo entrasse, por quantos meses vocês continuariam?
5. Quem são os donos, e há alguém para quem a empresa deve dinheiro que possa pedi-lo de volta de uma vez?

A terceira é a que mais surpreende. Atraso com fornecedor pequeno é um sinal que aparece antes do prejuízo, porque é o primeiro empréstimo que uma empresa apertada toma sem pedir licença. A leitura é da aula, e o caso adiante a ilustra.

# linhas
## Três níveis de exame, escolhidos pela falta que o serviço faz
Antes de pedir qualquer papel, decida quanto exame o caso merece. A pergunta que define o nível é sobre você, e não sobre o fornecedor: **o que acontece aqui se este serviço parar, vazar ou errar?**

| Nível | Quando | O que se faz | Tempo de trabalho |
|---|---|---|---|
| Leve | Nenhum dado de pessoas; troca em um dia | Quem é a empresa, uma conversa, limite de gasto | 1 a 2 horas |
| Médio | Dado de pessoas ou trabalho parado por um dia | Escopo do certificado, uma referência, exportação testada | 1 a 2 dias |
| Fundo | Dado sensível, dinheiro ou serviço que não pode parar | Tudo desta página, mais teste acompanhado e contas | 1 a 3 semanas |

Os tempos são uma proposta da aula, para você corrigir com os seus. O nível se decide **antes** de conhecer o fornecedor e fica escrito. Sem isso, a empresa simpática recebe exame leve, e a desconhecida, exame fundo, para o mesmo serviço.

O nível também muda depois. O sistema de notas começou guardando notas. No segundo ano, alguém pede que ele guarde laudos médicos de estudantes. O contrato é o mesmo, e o exame que ele merece passou de médio a fundo. Anote o que faria o nível subir.

## Confirme na origem que o papel existe
A terceira pergunta da primeira passada, "existe de verdade?", tem uma técnica: nunca confirme um documento com quem o entregou. O certificado tem número e emissor; procure o registro no site do emissor, chegando a ele por conta própria, e não pelo link do anexo. O relatório de auditoria tem uma firma que o assina; escreva para o endereço público dela. O cliente que elogiou tem um telefone geral.

Divergência raramente é fraude. O nome mudou, o certificado foi renovado, a pessoa saiu. Trate a primeira como pergunta. Se a explicação não vier ou não bater, o assunto deixa de ser técnico. A norma brasileira para provedores ligados ao sistema financeiro é explícita: declaração falsa, omissão ou diferença entre o que foi declarado e o que foi apurado é motivo para negar o pedido [@bcb498, art. 4º-B].

## Um certificado tem cinco linhas que importam, e o nome não é uma delas
Pegue o certificado de segurança da primeira passada. Ele cobria o módulo de aulas. Como Ivo percebeu? Ele lê sempre as mesmas cinco linhas.

| Linha | O que procurar | Sinal ruim |
|---|---|---|
| Quem recebeu | A pessoa jurídica que vai assinar o contrato | O nome é o da controladora ou o de uma filial |
| Escopo | O serviço, o lugar e a equipe que você vai usar | "Desenvolvimento de soluções", sem nome de produto |
| Quem emitiu | O organismo, e quem o reconhece | Ninguém sabe dizer quem fiscaliza o emissor |
| Validade e última visita | Datas dentro do seu limite | Válido por três anos, visitado há dois e meio |
| O que ficou de fora | A lista de controles aplicados e as exclusões, com o motivo | "É confidencial", sem alternativa |

O certificado confirma que existe um sistema de gestão de acordo com a norma, dentro do escopo. A organização escolhe os controles e pode excluir alguns com justificativa. Por isso, a análise já citada recomenda conferir o escopo, a declaração de aplicabilidade e o reconhecimento de quem certifica [@hitrust2026, p. 8].

Um relatório de auditoria pede outra leitura. Comece pelo fim. As **exceções**, os testes que falharam, dizem mais do que a opinião da primeira página. Depois, os **controles que dependem do cliente**: o que o relatório supõe que você fará. Se ele diz que a escola retira o acesso de quem sai, e ninguém na escola faz isso, o controle não existe. Por fim, os **subfornecedores excluídos**.

```svg alt="Cinco peças do serviço em linhas e dois documentos em colunas. O certificado cobre tela, banco e atendimento; a auditoria cobre tela e banco. Nuvem e envio de avisos não têm documento nenhum" legenda="Leia cada linha. Um quadro cheio com ✓ quer dizer que aquele documento fala da peça. As duas últimas linhas são o próximo pedido ao fornecedor."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="16" y="34" font-size="15" fill="#a9b7c6" text-anchor="start">peça do serviço</text><text x="228" y="34" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">certificado</text><text x="338" y="34" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">auditoria</text><rect x="8" y="50" width="384" height="42" rx="8" fill="#17202c" stroke="#334155" stroke-width="2"/><text x="18" y="77" font-size="15" fill="#e6edf3" text-anchor="start">tela de notas</text><rect x="204" y="57" width="48" height="28" rx="6" fill="#6aaeff" fill-opacity=".3" stroke="#6aaeff" stroke-width="2"/><path d="M220 71l6 6l11 -13" fill="none" stroke="#ffffff" stroke-width="3"/><rect x="314" y="57" width="48" height="28" rx="6" fill="#c084fc" fill-opacity=".3" stroke="#c084fc" stroke-width="2"/><path d="M330 71l6 6l11 -13" fill="none" stroke="#ffffff" stroke-width="3"/><rect x="8" y="98" width="384" height="42" rx="8" fill="#17202c" stroke="#334155" stroke-width="2"/><text x="18" y="125" font-size="15" fill="#e6edf3" text-anchor="start">banco de dados</text><rect x="204" y="105" width="48" height="28" rx="6" fill="#6aaeff" fill-opacity=".3" stroke="#6aaeff" stroke-width="2"/><path d="M220 119l6 6l11 -13" fill="none" stroke="#ffffff" stroke-width="3"/><rect x="314" y="105" width="48" height="28" rx="6" fill="#c084fc" fill-opacity=".3" stroke="#c084fc" stroke-width="2"/><path d="M330 119l6 6l11 -13" fill="none" stroke="#ffffff" stroke-width="3"/><rect x="8" y="146" width="384" height="42" rx="8" fill="#17202c" stroke="#334155" stroke-width="2"/><text x="18" y="173" font-size="15" fill="#e6edf3" text-anchor="start">atendimento</text><rect x="204" y="153" width="48" height="28" rx="6" fill="#6aaeff" fill-opacity=".3" stroke="#6aaeff" stroke-width="2"/><path d="M220 167l6 6l11 -13" fill="none" stroke="#ffffff" stroke-width="3"/><rect x="314" y="153" width="48" height="28" rx="6" fill="none" fill-opacity=".3" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 4"/><rect x="8" y="194" width="384" height="42" rx="8" fill="#3b1d24" stroke="#fb8b8b" stroke-width="2"/><text x="18" y="221" font-size="15" fill="#e6edf3" text-anchor="start">nuvem</text><text x="283" y="221" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">ninguém olhou</text><rect x="8" y="242" width="384" height="42" rx="8" fill="#3b1d24" stroke="#fb8b8b" stroke-width="2"/><text x="18" y="269" font-size="15" fill="#e6edf3" text-anchor="start">envio de avisos</text><text x="283" y="269" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">ninguém olhou</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M392 60V280"/></circle></svg>
```

O desenho resume a armadilha. Cada documento pode estar correto, e a soma deles ainda deixar um pedaço do serviço sem ninguém olhando. Faça o desenho do seu caso antes de pedir papéis: quais peças formam o serviço, e que documento fala de cada uma?

## O que a regra brasileira manda conferir antes de contratar nuvem
Bancos e outras instituições autorizadas seguem a Resolução CMN 4.893, com a redação atualizada em dezembro de 2025. Uma escola não está sujeita a ela. A lista serve como modelo porque foi escrita por quem responde quando algo dá errado.

Antes de contratar um serviço relevante, a instituição verifica se o fornecedor consegue assegurar [@cmn4893, art. 12]:

| O que a norma pede | A pergunta que Ivo faria |
|---|---|
| Cumprimento da lei e da regulação | Que regras valem para os dados de estudantes, e quem nos avisa se mudarem? |
| Acesso da contratante aos dados | Consigo ler tudo hoje, sem pedir licença? |
| Confidencialidade, integridade, disponibilidade e recuperação | Mostre o último teste de volta depois de uma falha |
| Certificações que a instituição exigir | De qual escopo? |
| Acesso a relatórios de auditoria independente | O relatório inteiro, ou só a carta? |
| Informação e recursos para acompanhar | Que tela ou aviso vamos ver todo mês? |
| Separação dos dados de clientes | Como vocês impedem que outra escola veja os nossos? |
| Qualidade dos controles de acesso | Quem, aí dentro, consegue abrir uma nota? Vocês registram? |

Quatro frases da norma valem mais que a lista. A verificação deve ser proporcional à relevância do serviço e aos riscos. Ela precisa ficar **documentada**. A instituição deve ter gente capaz de entender as informações que recebe. E o fornecedor aprovado não leva a responsabilidade embora: quem contrata continua respondendo pela segurança, pelo sigilo e pelo cumprimento da lei [@cmn4893, art. 12 e 14].

A terceira frase costuma ser esquecida. Pedir um relatório de 90 páginas que ninguém da casa sabe ler é pior do que não pedir, porque cria a impressão de que alguém leu. A norma está resumida aqui para ensino. Uma instituição regulada trabalha com o texto completo e com as áreas de risco e jurídica.

## Quem está atrás do fornecedor também está no seu serviço
O sistema de notas roda na nuvem de outra empresa, manda mensagens por uma terceira e guarda anexos em uma quarta. Você assinou com uma e depende das quatro.

Peça uma folha com quatro colunas: nome do subfornecedor, o que ele faz, que dado seu ele vê, o que acontece se ele parar. Depois marque os que aparecem também em **outros** fornecedores seus. Se três contratos diferentes dependem da mesma nuvem na mesma região, você tem um fornecedor que nunca escolheu.

A norma europeia para o setor financeiro manda avaliar isso antes de assinar, com o nome de risco de concentração [@dora2022, art. 28]. A brasileira obriga o fornecedor a avisar quando subcontrata um serviço relevante [@cmn4893, art. 17]. O aviso só ajuda se alguém do seu lado tiver a tarefa de lê-lo.

## A conversa com um cliente atual vale mais que três cartas de recomendação
A empresa indica clientes satisfeitos. Isso não torna a conversa inútil: torna as **perguntas** mais importantes. Quem está satisfeito também conta fatos.

::: exemplo Uma ligação de vinte minutos com outra escola
**Ivo:** Obrigado pelo tempo. Não vou pedir nota de zero a dez. Queria que você me contasse o último dia ruim com o sistema.

**Diretora:** Foi em junho. Ficou fora do ar na véspera do conselho de classe.

**Ivo:** Como vocês ficaram sabendo?

**Diretora:** Uma professora ligou para a secretaria. A empresa avisou umas duas horas depois.

**Ivo:** E o que mudou depois disso?

**Diretora:** Passaram a avisar por mensagem. Já caiu de novo, rapidinho, e avisaram.

**Ivo:** Tem alguma coisa que vocês fazem à mão porque o sistema não faz?

**Diretora:** O histórico de quem vem transferido. A Lúcia digita tudo.

**Ivo:** Se vocês fossem começar hoje, o que colocariam no contrato?

**Diretora:** O nome de quem atende. Trocaram três vezes em um ano.
:::

Nenhuma resposta foi um elogio nem uma queixa. Ivo saiu com quatro fatos: um tempo de aviso, uma melhora, um trabalho manual e uma cláusula. Peça também um cliente que **saiu**. A empresa pode recusar, e a recusa entra na folha como fato, sem interpretação.

## O teste de recuperação é um acontecimento, com hora e testemunha
"A gente testa" vira prova quando responde a cinco perguntas. O que foi desligado? Quem escolheu a hora? Quanto tempo levou até alguém voltar a trabalhar? Quanto dado se perdeu, em minutos? O que deu errado?

A última é a melhor. Um relatório de teste sem nenhum problema descreve um teste fácil ou um relatório incompleto. Desconfie menos de quem mostra três falhas e as correções do que de quem mostra uma página verde.

Compare o resultado com a necessidade da escola, e não com um número bonito. Voltar em quatro horas é excelente em março e inaceitável no dia do conselho de classe. Como definir esses limites é assunto de [aula:sla].

## Um teste de invasão fala do que foi atacado
Muita empresa oferece um teste de invasão como prova de segurança. Leia-o como o laudo da casa: qual era o alvo, quanto tempo os testadores tiveram, o que era proibido tocar e o que aconteceu com os achados.

| Pergunta | Resposta que ajuda | Resposta que pede conversa |
|---|---|---|
| O que foi testado? | O sistema de notas e a sua conexão com a secretaria | "O site da empresa" |
| Quem testou? | Uma firma de fora, com nome | A própria equipe |
| Quanto tempo durou? | Dez dias, com contas de professora e de estudante | Uma varredura automática de uma tarde |
| O que acharam? | Sete falhas, com gravidade | "Nada relevante" |
| O que foi corrigido? | Cinco, com data; duas com prazo | "Está em andamento" |

A norma do sistema financeiro traduz parte disso em dever: teste ao menos anual, feito com independência e imparcialidade, com resultados documentados e plano de correção [@cmn4893, art. 22-A]. Uma empresa pode ter motivo para não enviar o relatório completo, porque ele descreve como atacá-la. Aceite uma leitura acompanhada, na tela, com alguém seu que entenda do assunto. O que não se aceita é a recusa sem alternativa.

## Uma verificação média cabe em dez dias úteis
A verificação costuma se perder por falta de calendário, e não por falta de método. Este é um plano para o nível médio, com três pessoas em tempo parcial.

| Dia | O que acontece | Quem faz | O que fica pronto |
|---|---|---|---|
| 1 | Desenho das peças do serviço; pedido único com tudo o que se quer | Ivo e a empresa | O desenho; a lista enviada |
| 2 | Confirmação na origem do que já chegou | Rute | Registro do certificado conferido |
| 3 a 4 | Leitura do escopo, das exceções e dos excluídos | Ivo | Primeira folha, com lacunas |
| 5 | Duas ligações para clientes; busca de um que saiu | Rute | Fatos, sem adjetivos |
| 6 | Perguntas que restaram, em uma mensagem só | Rute | Data de resposta combinada |
| 7 a 8 | Exportação feita pela escola; leitura das contas | Teresa e a área financeira | Tempo medido; menor saldo |
| 9 | Conversa de uma hora sobre a folha | Os três | Recomendação e condições |
| 10 | Decisão | A direção | Folha assinada, com validade |

Dois detalhes poupam semanas. **Um pedido único** no primeiro dia, porque cada mensagem avulsa custa ao fornecedor uma nova rodada interna. E **uma pessoa** que responde pelo calendário. Sem ela, a verificação termina quando o prazo do contrato chega, com o que houver na pasta.

## O exame é da empresa, e as pessoas dela têm direitos
Em algum momento aparece a ideia de investigar os donos, o histórico das pessoas da equipe ou o que elas publicam. Pare antes. Dado de pessoa tem lei própria, vista em [aula:lgpd], e curiosidade não é finalidade.

Três limites ajudam. Pergunte só o que muda a decisão: o nome de quem atende muda, a vida dela não. Prefira pedir à empresa que **garanta** um cuidado, como conferir o histórico de quem acessa dados de estudantes, a receber você mesmo os documentos dessas pessoas. E apague o que não usou. Uma pasta de verificação com documentos pessoais de fornecedores é, ela própria, um vazamento esperando a hora.

A norma do Banco Central exige reputação ilibada de quem controla e administra certos provedores [@bcb498, art. 5º]. É um regulador, com poder dado por lei e direito de resposta para quem é examinado. Uma escola não tem esse poder, e copiar a exigência sem a garantia deixa a pessoa sem defesa.

## A folha de verificação que cabe em uma página
O preenchimento é fictício e continua o caso da rede Horizonte.

| Pergunta | O que vimos | Data e escopo | O que não vimos | Decisão |
|---|---|---|---|---|
| O módulo de notas tem gestão de segurança avaliada? | Certificado novo, módulo de notas | 2 meses; sede e equipe de produto | A lista de controles excluídos | Aceito; pedir a lista |
| Os controles foram testados? | Relatório de auditoria com 2 exceções | 4 meses; sem a empresa de nuvem | O relatório da nuvem | Aceito; pedir o da nuvem |
| O serviço volta depois de uma falha? | Nada | Não se aplica | O relatório do teste | **Condição**: nenhuma nota real antes dele |
| A empresa dura mais que a nossa troca? | Balanço; 60% da receita em um cliente | 8 meses | A data em que esse contrato vence | Risco aceito, com plano de saída |
| Outros clientes trabalham bem com ela? | Duas ligações | Esta semana | Um cliente que saiu; a empresa não indicou | Aceito; nome do atendimento no contrato |

**Quem viu:** Ivo e Rute. **Quem decidiu:** a direção, em 14 de abril. **Validade:** 12 meses, ou antes se a empresa mudar de dono, de nuvem ou sofrer um incidente.

A coluna que faz a diferença é a quarta. Uma folha sem nada em "o que não vimos" foi preenchida por alguém otimista. E a última linha impede que a verificação vire um retrato na parede: ela diz o que a derruba.

## Diga o que falta de um jeito que a empresa consiga responder
O pior desfecho de uma verificação é uma lista de reprovações enviada sem explicação. A empresa se defende, a conversa esfria e ninguém aprende. Compare as duas mensagens que Rute rascunhou para Caíque.

::: exemplo Antes e depois
**Antes:** "Sua documentação está incompleta e desatualizada. Favor regularizar com urgência, sob pena de desclassificação."

**Depois:** "Caíque, obrigada pelos arquivos. O balanço está aceito. Faltam três coisas para a direção decidir: o certificado que cite o módulo de notas, a auditoria com até 12 meses e o relatório do último teste de recuperação. Se o teste ainda não foi feito, digam a data prevista: dá para combinar uma condição. Se algum documento for reservado, podemos ler com vocês na tela. A direção se reúne no dia 14."
:::

A segunda diz o que foi aceito, o que falta, por que importa e quais saídas existem. Ela também abre uma porta que a primeira fecha: a de a empresa admitir que **não tem** o documento. Você quer muito ouvir isso antes de assinar, e só ouve se dizer a verdade não custar o contrato na hora.

Se a decisão final for não, escreva uma carta curta com o motivo que pesou. Fornecedor recusado por algo que pode corrigir é um bom fornecedor daqui a um ano.

# quebre
## As contas passaram, e a empresa quebrou dez meses depois
Em março de 2017, a construtora Carillion publicou as contas de 2016. Elas mostravam uma empresa lucrativa e capaz de pagar o que devia. O lucro antes dos impostos era de £147 milhões. Em 10 de julho, ela anunciou perdas de £845 milhões em contratos. Em 15 de janeiro de 2018, entrou em liquidação, com cerca de 420 contratos públicos em andamento, entre eles hospitais, escolas e prisões [@naocarillion2018, p. 4, 7, 23].

O governo britânico não era um cliente distraído. Tinha uma política para fornecedores estratégicos, reuniões a cada seis semanas e notas de risco. Mesmo assim, o tamanho do anúncio de julho foi uma surpresa, porque contradizia o que a empresa vinha contando e as contas publicadas [@naocarillion2018, p. 7, 25].

Volte à pergunta da primeira passada: existe, cobre, está atual? As contas de 2016 passariam nas três. O que uma leitura do conteúdo encontraria?

| O que estava à vista | Onde |
|---|---|
| Dívida média do ano de £587 milhões, contra £219 milhões no último dia | Nas contas publicadas [@naocarillion2018, p. 23] |
| Caixa gerado pela operação de £73 milhões, metade do lucro declarado | Nas contas publicadas [@naocarillion2018, p. 23] |
| Buraco no fundo de pensão que passou de £394 milhões para £805 milhões em um ano | Nas contas publicadas [@naocarillion2018, p. 23] |
| Queixas de atraso no pagamento a subcontratadas desde 2013 | Nas reuniões com o governo [@naocarillion2018, p. 21] |
| Investidores apostando na queda das ações desde 2012 | Em dado público [@naocarillion2018, p. 21-22] |

Em 2017, quase um terço das faturas era pago depois de 60 dias, segundo a própria empresa, e o governo disse que não tinha como conferir [@naocarillion2018, p. 21].

```svg alt="Linha do tempo de cima para baixo: contas com lucro em março de 2017, três alertas em julho, setembro e novembro, e liquidação em janeiro de 2018" legenda="Leia de cima para baixo. O documento passaria nas três perguntas até o fim. As perdas somam provisões anunciadas pela empresa."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><path d="M136 40V268" stroke="#64748b" stroke-width="4"/><circle cx="136" cy="40" r="9" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="120" y="45" font-size="15" fill="#a9b7c6" text-anchor="end">mar. 2017</text><text x="156" y="45" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">contas: lucro de £147 mi</text><circle cx="136" cy="97" r="9" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="120" y="102" font-size="15" fill="#a9b7c6" text-anchor="end">10 jul. 2017</text><text x="156" y="102" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">perdas de £845 mi</text><circle cx="136" cy="154" r="9" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="120" y="159" font-size="15" fill="#a9b7c6" text-anchor="end">29 set. 2017</text><text x="156" y="159" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">perdas de £1,05 bi</text><circle cx="136" cy="211" r="9" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="120" y="216" font-size="15" fill="#a9b7c6" text-anchor="end">17 nov. 2017</text><text x="156" y="216" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">vai romper regra da dívida</text><circle cx="136" cy="268" r="9" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="120" y="273" font-size="15" fill="#a9b7c6" text-anchor="end">15 jan. 2018</text><text x="156" y="273" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">liquidação</text><text x="156" y="60" font-size="15" fill="#a9b7c6" text-anchor="start">documento aceito</text><text x="156" y="288" font-size="15" fill="#a9b7c6" text-anchor="start">insolvência declarada</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="5s" repeatCount="indefinite" path="M136 40V268"/></circle></svg>
```

Cuidado com a lição fácil. Sabendo o final, todo sinal parece gritar. Muitas empresas têm dívida média maior que a do último dia, atrasam pagamento e continuam vivas. O relatório também diz que as contas talvez não mostrassem os problemas por inteiro, e ex-diretores afirmaram que quase todas as práticas criticadas seguiam as normas contábeis ou haviam sido informadas [@naocarillion2018, p. 25].

A conclusão que resiste é mais estreita. A opinião limpa de um auditor não responde à **sua** pergunta, que é se a empresa estará de pé durante o seu contrato. E, quando a resposta é incerta, o plano de saída vale mais que mais uma rodada de análise. O que o governo fez nos meses finais, inclusive a falta de uma lista completa dos contratos, está em [aula:saida].

## Os dados estavam lá, e ninguém pagava a luz
A 2e2 era uma empresa britânica de serviços de tecnologia com centros de dados próprios. Em 28 de janeiro de 2013, entrou em administração judicial. Dias depois, os clientes receberam uma carta. As vinte maiores empresas deveriam bancar a maior parte da conta, e cada cliente menor, £4 mil mais impostos, para manter os equipamentos ligados. O prazo era sexta-feira, às 17h. Sem dinheiro suficiente, tudo seria desligado de uma vez. Retirar todos os dados poderia levar até 16 semanas [@itpro2013].

Nenhum certificado de segurança falhou nessa história. Os dados continuavam íntegros e protegidos. O que faltou foi pagar eletricidade e salários. Uma verificação que pergunta só pela técnica não vê esse risco, e a que olha só as finanças não pergunta em quantas semanas os dados saem.

A pergunta que junta as duas: **se a empresa parar em uma segunda-feira, em que dia temos os nossos dados em outro lugar?** Compare a resposta com o tempo que o caixa dela aguenta. É a conta de Teresa na primeira passada, com um prazo de verdade no lugar do inventado.

## Quem paga a auditoria muda o que ela encontra
Até que ponto a independência do auditor é um detalhe? Esther Duflo, Michael Greenstone, Rohini Pande e Nicholas Ryan conseguiram medir. No estado indiano de Gujarat, indústrias contratavam e pagavam auditorias da própria poluição. As leituras se amontoavam logo abaixo do limite legal, e as medições de conferência mostravam valores mais altos. Em 29% dos casos, o relatório declarava uma conformidade que não existia [@duflo2013, p. 4].

O experimento sorteou metade das 473 fábricas para outro arranjo: auditor escolhido por sorteio, pago por um fundo comum, com valor fixo, 20% de chance de uma visita surpresa de conferência e, no segundo ano, bônus por exatidão [@duflo2013, p. 3]. As declarações falsas de conformidade caíram 80%. As fábricas do grupo passaram a poluir menos [@duflo2013, p. 4].

O detalhe que mais ensina é este: comparando os **mesmos auditores** nos dois grupos, o efeito continuava. As pessoas não eram melhores nem piores. O arranjo era outro. As autorias avisam que o pacote foi testado inteiro, então não dá para saber qual peça fez o quê, e que o resultado pode não valer em outros setores [@duflo2013, p. 4-6].

A passagem para tecnologia é da aula. Relatórios de segurança são, em regra, pagos pelo fornecedor examinado, que também escolhe quem examina. Isso não os torna falsos. Torna razoável perguntar quem escolheu, se a firma foi trocada recentemente e se você pode, de vez em quando, conferir por conta própria. Em um contrato grande, um teste de amostra por ano faz o papel da visita surpresa.

A preocupação não é hipotética. Em dezembro de 2026, a página da entidade americana que mantém o padrão SOC trazia um aviso: ela examina alegações, publicadas de forma anônima, sobre as práticas de uma empresa que vende serviços de conformidade ligados a esses relatórios [@aicpa2026]. São alegações, e não conclusões. A lição prática já existia: pergunte quem assinou o relatório e se essa firma passa por revisão de seus pares.

## O fornecedor cujo elo era uma pessoa
Em julho de 2025, criminosos desviaram cerca de R\$ 800 milhões de contas que instituições financeiras mantêm no Banco Central. O caminho foi uma empresa que ligava instituições menores aos sistemas de pagamento. Segundo a reportagem que reconstruiu o caso um ano depois, os criminosos não precisaram romper a segurança: recrutaram um funcionário, que lhes deu acesso legítimo. Menos de dois meses mais tarde, outro provedor do mesmo tipo sofreu um ataque, também com credenciais legítimas, dessa vez de fornecedores de tecnologia [@finsiders2026].

Que verificação teria visto isso? Um certificado, provavelmente não. As perguntas úteis eram outras. Uma pessoa sozinha consegue movimentar tudo? Quem percebe uma ordem fora do padrão, de madrugada? As chaves da **sua** instituição ficam na mão do fornecedor?

A reação do regulador é uma lista de verificação com força de norma. Desde setembro de 2025, com ajustes em janeiro de 2026, um provedor desse tipo precisa de [@bcb498, art. 3º]:

- capital e patrimônio de pelo menos R\$ 15 milhões, que podem subir conforme o volume e os clientes;
- certificação de segurança em norma reconhecida internacionalmente;
- auditoria independente, com avaliação anual de segurança;
- entrega dos relatórios dessa auditoria **às instituições contratantes**;
- seguro que cubra fraude e incidente cibernético.

A norma diz ainda que o credenciamento não altera os deveres do provedor com os clientes [@bcb498, art. 1º]. E as instituições passaram a ter de vedar aos prestadores o acesso às suas chaves privadas [@cmn4893, art. 3º-A]. Repare na combinação: exigências sobre a empresa, prova periódica e um limite ao que ela pode tocar. **Verificar não substitui reduzir o poder do fornecedor.**

A reportagem conta também o efeito colateral: algumas empresas pediram para sair desse mercado depois das regras [@finsiders2026]. Exigir mais tende a deixar menos fornecedores, e menos fornecedores aumentam a concentração que outra norma manda evitar.

## Ninguém ligou para perguntar do contrato anterior
A primeira passada pede documentos. Há uma prova mais simples que muita gente pula: o que aconteceu da última vez. Na contratação do portal americano de saúde que falhou em 2013, a inspetoria apontou que o órgão não examinou a fundo o desempenho anterior de quem ganhou dois contratos centrais [@oig2015]. O relatório não diz que o exame teria mudado a escolha. Diz que ele era devido e não foi feito com cuidado.

O desempenho anterior cabe em três fatos por contrato: a data prometida e a real, o valor assinado e o final, e o motivo da saída, se houve. Peça os três últimos contratos de tamanho parecido, e não os três melhores. A empresa que responde "um deles atrasou quatro meses, e aqui está o porquê" deu a você a informação mais útil da pasta.

## Quando a verificação vira cerimônia
Michael Power deu nome ao fenômeno nos anos 1990: a sociedade da auditoria. Vinte e cinco anos depois, ele voltou ao tema e perguntou como a ideia precisa mudar diante da vigilância digital, em que as fronteiras entre contabilidade, segurança e vigilância ficam borradas [@power2022]. A pergunta serve à verificação de fornecedores, que caminha de documentos anuais para monitoramento contínuo.

A cerimônia tem sintomas que se reconhecem:

| Sintoma | O que está acontecendo | O que fazer |
|---|---|---|
| Todo fornecedor é aprovado | A pergunta não separa ninguém | Conte quantos foram barrados ou renegociados no ano |
| 300 perguntas iguais para a nuvem e para o bufê | O formulário protege quem envia | Três níveis, conforme o dado e a falta que o serviço faz |
| Quem lê não entende o assunto | O papel circula sem leitor | Menos papéis, com um leitor nomeado |
| A folha é datada depois do contrato | A decisão veio antes | Não assine a folha; registre o que houve |
| O risco aceito não tem dono | Aceitar virou esquecer | Nome, data e o que faria rever |

A cerimônia tem vítimas. Uma empresa de seis pessoas recebe o mesmo questionário de 300 itens que uma multinacional e gasta nele o mês em que deveria vender. A grande tem uma equipe para responder. A exigência pensada para reduzir risco acaba empurrando as compras para os maiores, e a concentração é um risco também. Pedir menos papel e fazer mais um teste curto trata melhor os dois lados.

::: debate Confiar ou conferir?
**Conferir sempre.** Um defeito grave atinge gente que não escolheu o fornecedor: estudantes, pacientes, clientes. Quem decide deve a eles o trabalho de olhar.

**Confiar mais.** Verificar custa horas dos dois lados, ensina o fornecedor a produzir papéis e estraga relações. Muito do que mantém um serviço de pé é gente que liga quando percebe um problema.

**Onde cada lado tem razão.** Antes do contrato, com pouca história em comum e muito a perder, conferir é respeito com quem será afetado. Depois de anos, com incidentes contados na hora, a franqueza do fornecedor é uma prova que nenhum selo dá. Um bom sinal é como ele reage à primeira pergunta difícil.
:::

# agora
## Exercícios, do escopo ao caso de banca

::: exercicio 1. Três papéis, três pedidos de volta
Uma cooperativa de crédito vai usar o aplicativo de cobrança da empresa Umbu. Chegaram: (a) um certificado de segurança em nome de "Umbu Participações", quando o contrato será com "Umbu Tecnologia"; (b) um relatório de auditoria que cobre de janeiro a junho do ano passado; (c) uma carta do banco dizendo que a Umbu é cliente há dez anos. Para cada um, escreva o que ele prova e a mensagem que volta.
:::

::: solucao
(a) Prova que alguém no grupo passou por uma avaliação. Mensagem: "O certificado está em nome da controladora. Ele inclui as atividades da Umbu Tecnologia e o aplicativo de cobrança? Se sim, mostrem o trecho do escopo. Se não, o que cobre o aplicativo?"

(b) Prova como os controles funcionaram naquele semestre. Mensagem: "Há relatório do período seguinte? Se ainda não saiu, enviem uma declaração assinada das mudanças desde julho: donos, nuvem, equipe, incidentes." A declaração não é auditoria. Ela cria uma afirmação que o contrato pode citar.

(c) Prova que a conta existe há dez anos. Não fala de dívida, atraso ou saldo. Mensagem: "Obrigado. Para a parte financeira, precisamos do menor saldo dos últimos doze meses e do peso do maior cliente na receita."
:::

::: exercicio 2. O selo que todos conseguem
Entre os fornecedores de um setor, 90% são bons. Um selo é obtido por 95% dos bons e por 90% dos ruins. (a) Quanto a confiança sobe ao ver o selo? (b) E se a certificação ficasse mais severa e só 30% dos ruins passassem? (c) O que informa mais, no caso (a): ter o selo ou não ter?
:::

::: solucao
(a) $\Pr[B \mid S] = \frac{0{,}95 \cdot 0{,}9}{0{,}95 \cdot 0{,}9 + 0{,}90 \cdot 0{,}1} = \frac{0{,}855}{0{,}945} \approx 90{,}5\%$. Subiu meio ponto.

(b) $\frac{0{,}855}{0{,}855 + 0{,}03} \approx 96{,}6\%$. A chance de ser ruim caiu de 10% para 3,4%.

(c) Não ter. Sem o selo, a chance de ser bom é $\frac{0{,}05 \cdot 0{,}9}{0{,}05 \cdot 0{,}9 + 0{,}10 \cdot 0{,}1} = \frac{0{,}045}{0{,}055} \approx 81{,}8\%$. A ausência move a confiança em 8 pontos, e a presença, em meio. É o que se espera de um selo que quase todos têm: ele funciona como peneira grossa, e não como elogio. Mesmo assim, 8 em cada 10 empresas sem selo são boas, e recusar todas teria um preço.
:::

::: exercicio 3. A ordem com prazos
Use as cinco verificações do programa. (a) Um colega propõe começar pelo teste de recuperação, "que é o mais importante". Quantas horas a mais isso custa em média, mantendo as outras na melhor ordem? (b) O relatório de invasão demora três semanas para chegar. Isso muda a ordem do **pedido** ou a da **leitura**?
:::

::: solucao
(a) Com a recuperação em primeiro, o custo é $40 + 0{,}7 \times$ (custo das outras quatro na melhor ordem). As quatro custam $1 + 0{,}8 \cdot 3 + 0{,}68 \cdot 8 + 0{,}51 \cdot 6 = 11{,}9$. Total: $40 + 8{,}33 = 48{,}3$ horas. Na melhor ordem são $11{,}9 + 0{,}459 \cdot 40 = 30{,}3$. A pressa pelo mais importante custa 18 horas por fornecedor.

(b) A do pedido. Peça o relatório no primeiro dia, junto com o certificado. A leitura segue a razão entre custo e chance. As duas ordens são diferentes porque pedir quase não custa horas e esperar custa calendário.
:::

::: exercicio 4. O valor de um teste que falha às vezes
Mostre que uma verificação que encontra o defeito com chance $d$ e nunca dá alarme falso, quando não acha nada, reduz a chance de defeito de $p$ para $\frac{p(1-d)}{1-pd}$. Calcule para $p = 10\%$ e $d = 70\%$. O que você diria a quem afirma "passou no teste, então está seguro"?
:::

::: solucao
Não achar nada acontece de dois modos: não há defeito, com chance $1-p$, ou há e escapou, com chance $p(1-d)$. A soma é $1 - p + p - pd = 1 - pd$. Pela regra de Bayes, a chance de haver defeito, dado que nada foi achado, é $\frac{p(1-d)}{1-pd}$.

Com os números, $\frac{0{,}03}{0{,}93} \approx 3{,}2\%$. O risco caiu para um terço do que era e continua existindo. A frase para o colega: "antes, era 1 em 10; agora, é 1 em 31. Com dado de estudante dentro, eu ainda quero saber como a gente sai se for esse um."
:::

## Caso de qualificação: a empresa que o hospital adora
O Hospital Boa Vereda é fictício, e os números são inventados. Ele quer contratar a Lumeeira, cujo sistema organiza a escala de enfermagem e a fila de exames. Duas chefes de enfermagem usaram o sistema em outro lugar e pedem por ele. O contrato é de três anos, e trocar levaria nove meses.

O que chegou:

1. Certificado de segurança do produto certo, com 4 meses.
2. Relatório de auditoria com três exceções. Uma: "em 2 de 25 casos, o acesso de quem saiu foi retirado depois de 30 dias".
3. A nuvem onde tudo roda está fora do relatório. A Lumeeira mandou o endereço de uma página pública da nuvem.
4. Balanço: R\$ 6 milhões em caixa em 31 de dezembro. Em conversa, a diretora financeira contou que o menor saldo do ano foi R\$ 0,9 milhão, em outubro. A empresa gasta R\$ 1,4 milhão por mês.
5. Dois clientes elogiaram. Um terceiro, achado pela equipe do hospital e não indicado pela empresa, saiu no ano passado e disse que levou seis meses para receber os dados completos.
6. Uma nota externa de risco cibernético: 61 de 100, "abaixo da média do setor".
7. A Lumeeira respondeu a tudo em dois dias e contou, sem ninguém perguntar, de uma falha de seis horas em março.

A direção quer assinar em dez dias. O contrato atual acaba em 60 e pode ser prorrogado por três meses, com custo de R\$ 90 mil.

::: exercicio 5. Escreva o parecer
Em até uma página: classifique cada item, diga o que ainda falta, recomende e escreva as condições. Diga também que fato novo faria você mudar de posição.
:::

::: solucao Solução comentada
**O item que manda é o 4 junto com o 5.** O saldo de dezembro cobre 4,3 meses de gasto se nada entrar. O de outubro cobria menos de três semanas. O hospital levaria nove meses para trocar, e um ex-cliente esperou seis pelos dados. Se a empresa parar, o hospital não tem tempo. Isso pesa mais que todos os papéis de segurança.

**Os outros, em ordem de peso.** O item 3 é uma lacuna real: a peça que guarda os dados não foi vista. Uma página pública não é relatório, e a nuvem costuma fornecer um a pedido. O item 2 é bom sinal com uma tarefa: 8% dos acessos retirados com atraso, em um sistema com dados de pacientes, pede a correção e a data. O item 7 é a melhor prova de caráter do conjunto, porque custou à empresa contar. O item 6 vale pouco: é uma nota, sem os motivos, e outra empresa de notas poderia dar 80. Peça a lista de achados e entregue-a à Lumeeira. O item 1 passa.

**O que falta.** A sequência de saldos mensais e o vencimento do contrato do maior cliente. Um teste de exportação completa, cronometrado. O relatório da nuvem. O resultado do último teste de recuperação.

**Recomendação.** Não assinar em dez dias. Prorrogar o contrato atual por três meses. Os R\$ 90 mil compram tempo para o teste de exportação e para a conversa sobre o caixa. Assinar depois, com quatro condições: exportação completa feita pelo próprio hospital e repetida a cada seis meses; aviso se o caixa ficar abaixo de dois meses de gasto; correção dos acessos antes da entrada de dados reais; relatório da nuvem todo ano.

**O que diria às chefes de enfermagem.** Elas têm razão sobre o sistema. A dúvida é sobre a empresa que o mantém de pé. Peça a elas que desenhem como a escala funcionaria por uma semana sem ele. Esse papel é o começo do plano de saída, e ninguém o faria melhor.

**Outra resposta defensável.** Assinar já por um ano, e não três, com entrada em uma só ala, sem dado de paciente até o teste de exportação. Aceita o risco financeiro porque reduz o tamanho dele. Depende de o preço de um ano ser aceitável.

**Resposta fraca.** "Aprovada: certificado, auditoria e referências em ordem." Ou "reprovada: nota 61 e exceções na auditoria", que pune a empresa por mostrar as falhas.

**O que mudaria a posição.** Para melhor: um contrato novo assinado que dobre o menor saldo, ou uma exportação completa feita em um dia. Para pior: recusa em mostrar os saldos mensais ou em fazer o teste de exportação.

**Critérios de correção (10 pontos).** Liga caixa mínimo, prazo de troca e prazo dos dados (3). Identifica a nuvem fora do relatório e pede o documento certo (1,5). Lê a exceção como tarefa, e não como reprovação (1). Dá pouco peso à nota externa, com motivo (1). Reconhece o valor da franqueza (0,5). Condições verificáveis, com data e dono (1,5). Responde às pessoas que querem o sistema (0,5). Diz o que mudaria a posição (1).
:::

## Um projeto de pesquisa que cabe em seis meses
**Pergunta.** Pedir "mostre" em vez de "você tem?" muda o que a verificação encontra?

**Método.** Com três organizações que contratam software, sorteie os próximos 60 fornecedores entre dois formulários de mesmo tamanho. Um tem perguntas de sim ou não. O outro pede um documento ou uma demonstração para os mesmos assuntos. Quem analisa usa a mesma folha de decisão.

**Medidas.** Número de lacunas encontradas, condições escritas no contrato, dias até a decisão e horas gastas dos dois lados. Registre também quantos fornecedores desistem de responder, por porte.

**Análise.** Compare os grupos conforme o sorteio, inclusive quem desistiu. Defina antes o que conta como lacuna.

**Ameaças à validade.** Quem analisa sabe qual formulário recebeu e pode procurar mais onde espera achar. Peça a uma segunda pessoa que classifique uma amostra das lacunas sem ver o formulário. Mais lacunas também não significam menos incidentes, e seis meses não bastam para observar incidentes.

**Cuidados.** Acordo de sigilo com os fornecedores, nada de nomes na publicação e aprovação ética quando a instituição exigir.

# lembrar
## O que está em disputa
**Documento anual ou vigilância contínua?** Um relatório de doze meses atrás fala de outra empresa. O monitoramento automático fala de hoje, e só do que se vê de fora. As notas externas olham portas abertas e certificados vencidos na internet, e no único caso comparado aqui divergiram em mais de 20 pontos [@keskin2021, p. 14]. Power pergunta o que acontece quando auditoria e vigilância se misturam [@power2022]. Para fornecedores, há uma versão concreta: até onde o cliente pode olhar dentro da empresa que contratou, e o que faz com o que vê sobre as pessoas que trabalham lá?

**Exigir certificação melhora o mercado?** A resposta do estudo dos selos de internet é que depende de quanto o certificador examina [@edelman2009, p. 6]. A do experimento indiano, que depende de quem o escolhe e paga [@duflo2013, p. 4]. Nenhuma das duas diz que o certificado é inútil. As duas dizem que ele é um produto, feito por alguém com um incentivo, e que o incentivo se desenha.

**De quem é a tarefa?** O regulador brasileiro respondeu com exigências sobre o provedor e também sobre a instituição que o contrata. Há um argumento a favor de verificar uma vez por todos: cem escolas mandando cem questionários iguais à mesma empresa é trabalho repetido. E há um contra: quando todos confiam na mesma verificação, o erro dela também é de todos.

## Problemas em aberto e como atacar cada um
| Pergunta | Como investigar | Ameaça principal |
|---|---|---|
| Empresas com ISO 27001 sofrem menos incidentes que empresas parecidas? | Parear empresas por setor e porte e acompanhar avisos públicos de incidente | Quem tem certificado pode detectar e avisar mais |
| Notas externas de risco preveem incidentes no Brasil? | Guardar as notas de hoje e comparar com avisos dos três anos seguintes | Incidente não divulgado |
| Trocar quem escolhe o auditor muda os relatórios de segurança? | Adaptar o desenho de Gujarat a um grupo de compradores que paga em conjunto | Poucas firmas, que sabem do teste |
| Atraso no pagamento a pequenos fornecedores antecipa quebra? | Ligar bases de protesto e de recuperação judicial | Quem atrasa pode ser grande e forte |
| Quanto custa a uma empresa pequena responder a verificações? | Diário de horas com empresas de até 20 pessoas | Só as que sobreviveram respondem |

As perguntas foram formuladas nesta aula a partir dos limites que as próprias obras declaram. Keskin e colegas pedem amostras maiores para testar a consistência das notas [@keskin2021, p. 15-16]. Para as outras, não encontramos resposta nesta busca, o que não prova que não exista.

## O que mudaria esta aula
- Um estudo grande que ligasse certificação a menos incidentes, com empresas comparáveis, subiria o peso do certificado na tabela inicial.
- Se notas externas de empresas diferentes passassem a concordar e a prever incidentes, elas deixariam de ser só um motivo para perguntar.
- A versão nova dos critérios do SOC 2 estava em consulta pública em dezembro de 2026 [@aicpa2026]. Se ela passar a exigir controles específicos, a tabela dos 103 relatórios envelhece.

## Perguntas para a segunda-feira
1. Que peças formam este serviço, e que documento fala de cada uma?
2. Que empresa ruim tentaria obter este papel e não conseguiria?
3. O que não vimos? Está escrito na folha?
4. Se o resultado for ruim, nós mudamos a decisão? Se não, por que estamos verificando?
5. Qual foi o menor saldo de caixa do ano, e em quantas semanas saímos daqui?
6. O que este fornecedor consegue fazer sozinho no nosso sistema, e precisa mesmo conseguir?
7. Quem lê o próximo relatório, em que mês, e o que faria essa pessoa ligar para alguém?

**Quando verificar menos.** O serviço é barato, não guarda dado de ninguém e pode ser trocado em um dia. Uma conversa, um teste e um limite de gasto resolvem. Guarde as horas para o fornecedor que, se parar, leva a escola junto.
