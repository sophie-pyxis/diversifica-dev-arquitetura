# ideia
## "Sem núcleo" descreve a montagem, e não a responsabilidade
O nome engana quem ouve depressa. Um banco sem núcleo continua precisando de um lugar que diga quanto dinheiro cada pessoa tem. O que a palavra propõe é outra coisa: que esse lugar, e os que ficam em volta dele, possam vir de fornecedores diferentes e ser trocados um de cada vez.

::: definicao Coreless, nesta aula
Um desenho em que as funções antes reunidas em um sistema central ficam em peças separadas, ligadas por definições de serviço comuns, com a intenção de trocar uma peça sem trocar as outras. "Sem núcleo" quer dizer sem **um produto** no centro. As obrigações do centro continuam existindo.
:::

A página oficial do BIAN conta a evolução da ideia em quatro conceitos, e vale ler o que cada um promete [@biancoreless].

| Conceito | O que propunha | Verbo usado na página |
|---|---|---|
| 1.0 | Serviços pequenos para pagamentos, ofertas e empréstimos ao consumidor, com troca de peças pronta | Desenvolver um piloto |
| 2.0 | Escolher o melhor fornecedor de cada área e traduzir as mensagens de cada um para um modelo comum | Focar, visar |
| 3.0 | Buscar, com consentimento, dados que o cliente tem em outro banco | Construir sobre o anterior |
| 4.0 | Prever quem pode sair do banco e sugerir ofertas | Demonstrar |

São demonstrações. A página, lida em 30 de dezembro de 2026, não traz um banco que tenha trocado o seu sistema central desse modo, nem custo, prazo ou taxa de falha. Isso não prova que não exista. Diz que a fonte da ideia não oferece a prova, e que ela precisa vir de outro lugar.

## Entre trocar tudo e não mexer há três caminhos
O Federal Reserve de Kansas City organizou as opções de um banco com sistema central antigo em três [@kcfev2024, p. 4-5].

| Caminho | O que se faz | O que o estudo destaca |
|---|---|---|
| Substituir inteiro | Um sistema novo no lugar do antigo | O mais arriscado e caro; costuma ser o último recurso |
| Trocar por componentes | Uma parte de cada vez | Menos arriscado, se for possível separar as partes |
| Envolver ou complementar | Um núcleo novo ao lado, ligado ao antigo | Menos arriscado ainda; dois sistemas para manter ao longo do tempo |

O coreless é uma versão ambiciosa do segundo, com um vocabulário comum e vários fornecedores. O próprio estudo põe a condição na mesma frase: a troca por componentes é uma estratégia razoável **se** a instituição consegue separar os componentes que já tem, e separar pode ser difícil depois de décadas de camadas somadas [@kcfev2024, p. 5].

Uma dissertação da Universidade Técnica de Viena chegou ao mesmo ponto por outro caminho. Alexander Gruber desenhou, em 2019, um processo em oito passos para modernizar sistemas centrais, módulo por módulo, usando o BIAN como arquitetura de chegada. Mostrou a dois especialistas. Os dois acharam o processo viável em geral. Um deles observou que ter o sistema antigo bem dividido em módulos é **condição anterior** [@gruber2019, p. 132]. Dois especialistas são pouca evidência. O aviso deles, porém, inverte a venda: a peça trocável não é o que o projeto entrega no fim. É o que precisa existir para ele começar.

## A promessa tem uma teoria, e a teoria tem duas metades
Melissa Schilling propôs que sistemas se movem para mais ou para menos separação conforme as forças de cada caso [@schilling2000]. Variedade de fornecedores e de necessidades puxa para separar. Ganhos que só aparecem quando as partes são feitas uma para a outra puxam para juntar. Ninguém caminha sempre em uma direção.

Sendil Ethiraj e Daniel Levinthal levaram a pergunta a uma simulação. Dividir demais e dividir de menos são dois erros, e **não são simétricos**. Com menos divisão do que a estrutura real pede, o sistema melhora devagar. Com mais divisão, cada parte melhora a sua conta, estraga a das outras, e o conjunto oscila sem avançar [@ethiraj2004]. É um modelo de computador, e não um banco. Ele dá nome a uma cena conhecida: quatro equipes que cumprem as suas metas e um cliente que não vê melhora.

A segunda metade vem de um estudo sobre motores de avião. Stefano Brusoni, Andrea Prencipe e Keith Pavitt perguntaram por que as fabricantes sabem mais do que fazem. A resposta: porque as peças evoluem em ritmos diferentes e interagem de modos que ninguém previu. Quem coordena fornecedores precisa **conhecer** o que comprou, mesmo sem produzir [@brusoni2001]. Traga a frase para o banco. Comprar quatro peças permite deixar de construir quatro coisas. Não permite deixar de entendê-las.

## Quem escreve o padrão também vende
O BIAN é uma associação de bancos e fornecedores. A página do coreless apresenta a iniciativa com um painel de quatro instituições: dois bancos grandes, uma consultoria de tecnologia e uma fabricante de sistema central [@biancoreless].

Isso não torna o material falso. Um padrão sem os fornecedores na mesa não seria implementado por ninguém. Torna previsível o que ele destaca e o que deixa de lado. O fornecedor que quer entrar em um banco dominado por outro ganha quando a peça vira unidade de compra. O que já está dentro perde. O banco grande ganha poder de negociação. O banco pequeno, que não estava no painel, recebe o folheto.

Para uma principal, a consequência é prática. Quando alguém apresentar o coreless à diretoria, diga em uma frase quem patrocina a ideia e o que ganha. Inclua você: se a sua equipe cresce com o projeto, a sala tem direito de saber. Neutralidade, aqui, é pôr os interesses na mesma folha dos números, a começar pelos seus.

## O que fica com as vizinhas
A conta detalhada da convivência entre o antigo e o novo, com a regra de quando parar, é de [aula:dualrun]. Trocar tudo de uma vez está em [aula:bigbang], e tirar aos poucos, em [aula:strangler]. O sistema antigo por dentro, com as pessoas que o conhecem, está em [aula:mainframe]. Ficar preso a um fornecedor está em [aula:lockin], e o plano de sair, em [aula:saida]. O que o BIAN não resolve está em [aula:bianlimite]. Aqui a pergunta é uma: **quando vale a pena montar o centro do banco com peças de casas diferentes, e o que passa a ser seu no dia em que você monta?**

# imagine
## A ponte acerta na conta e erra em quem segura o meio
A analogia acerta em duas coisas. As duas pontes custam ao mesmo tempo. E a economia só vem no fim, quando a velha é desmontada.

Ela engana em uma terceira. Na ponte, cada faixa pronta já leva carros sozinha. Uma peça de um banco quase nunca funciona sozinha: a de limites precisa da de contas, e as duas precisam da que registra o cliente. A imagem mais fiel seria uma ponte em que cada trecho vem de uma construtora, com o seu próprio parafuso.

E esconde quem fica no meio. Quando um trecho range, cada construtora mostra o laudo do seu, e todos os laudos estão certos. O rangido é na junta. Alguém precisa ser dono da junta. Em uma ponte de um construtor só, esse alguém vinha incluído no preço, e por isso ninguém reparava nele.

# preveja
## "Se é em peças, a falha fica na peça"
É o palpite mais caro desta aula, porque já foi feito por um grande banco do Japão.

O Mizuho terminou em julho de 2019 a mudança para um sistema central novo, o MINORI [@mizuho2021, p. 3]. Em 2021, de fevereiro a setembro, teve oito falhas com efeito em clientes. A autoridade financeira japonesa investigou e registrou que a direção confiava demais em uma propriedade do sistema: a de limitar o impacto a uma parte, mesmo quando algo falhasse [@fsa2021]. Com essa confiança, passou da obra à operação sem definir o que era preciso para mantê-lo estável, remanejou pessoas e cortou gastos de manutenção [@fsa2021].

O caso está contado inteiro adiante. Por ora, fique com a forma do erro. A separação em peças é uma **hipótese sobre como a falha se espalha**, e não uma propriedade que se compra. Hipótese se testa: derrube uma peça de propósito, em ambiente de ensaio, e veja o que mais cai.

## "Com quatro fornecedores, não dependo de nenhum"
O mercado em que se compram as peças importa. Nos Estados Unidos, o mesmo Federal Reserve descreveu três fornecedores que, juntos, atendiam mais de 70% dos bancos pesquisados em 2022 e perto de metade das cooperativas de crédito em 2020 [@kcmar2024, p. 1]. Um fornecedor novo que prometia concorrência foi comprado por um dos três [@kcmar2024, p. 2]. Peças diferentes podem acabar com o mesmo dono depois que você assina.

E a dependência muda de forma. Com um fornecedor, você depende dele. Com quatro, depende de cada um **e** de que os quatro continuem combinando. Em termos de chance: se cada peça fica de pé 99,9% do tempo, sem relação entre elas, uma jornada que precisa das quatro fica de pé $0{,}999^4 \approx 99{,}6\%$. São cerca de 35 horas de falha por ano, contra 9 de uma peça só. A conta supõe falhas independentes, e as de verdade costumam vir juntas.

O que os contratos dizem disso? Entre os bancos americanos pesquisados em 2020, mais da metade apontou como cláusulas mais problemáticas as **taxas para ligar um sistema de terceiros** e as taxas de atualização [@kcmar2024, p. 4]. Repare: a primeira é exatamente o preço da composição, cobrado por quem perde com ela.

## "Todos os painéis estão verdes, então está funcionando"
Quatro fornecedores, quatro contratos, quatro painéis. Cada um mede o que prometeu.

::: teorema Todos cumprem, e a operação falha
Existem dois serviços e dois contratos de prazo tais que cada serviço cumpre o seu contrato em 100% dos pedidos e, mesmo assim, uma parte dos clientes recebe uma resposta errada.
:::

::: demonstracao
Seja a peça de contas, com contrato de responder em até 4 segundos. Seja a de limites, que consulta a de contas, com contrato de responder ao canal em até 2,5 segundos. Para cumprir o seu, a de limites espera 2 segundos e, sem resposta, diz "tente de novo". Considere um pedido em que a de contas leva 3 segundos e lança o valor. Ela cumpriu: $3 \le 4$. A de limites respondeu em 2 segundos e cumpriu: $2 \le 2{,}5$. O cliente ouviu "tente de novo" sobre um valor já lançado.
:::

O programa conta cem pedidos.

```python rodar
# segundos que a peça de contas levou, em 100 pedidos
contas = [1.0] * 97 + [3.0] * 3

no_prazo_contas = sum(t <= 4 for t in contas)
resposta_limites = [min(t, 2.0) for t in contas]
no_prazo_limites = sum(t <= 2.5 for t in resposta_limites)

desistiu = [t > 2.0 for t in contas]
lancado = [True for _ in contas]
clientes = sum(d and feito for d, feito in zip(desistiu, lancado))

print("contas cumpriu o contrato em", no_prazo_contas, "de 100")
print("limites cumpriu o contrato em", no_prazo_limites, "de 100")
print("disse 'tente de novo' com o valor já lançado:", clientes)
```

Três clientes em cem, e dois relatórios perfeitos. O defeito não pertence a nenhum dos dois contratos. Pertence à diferença entre os prazos deles, que ninguém escreveu. Em um sistema de um fornecedor só, essa diferença existia também, e era problema dele. Quem compõe herda o problema junto com a liberdade.

# rodar
## A curva inteira cabe em uma linha
A primeira passada mostrou três hipóteses para o custo do sistema antigo. Dá para escrever todas de uma vez.

Seja $A$ o custo mensal do antigo, $n$ o número de peças, $c$ o custo mensal de cada peça nova e $\varphi$ a **parte fixa** do antigo, a que não cai quando um pedaço sai. Com $k$ peças novas, e $k < n$:
$$ C(k) = A\left[\varphi + (1-\varphi)\left(1-\frac{k}{n}\right)\right] + kc $$
No fim, com todas, $C(n) = nc$.

::: teorema Quando a conta sobe desde a primeira peça
Para $1 \le k < n$, o custo com $k$ peças é maior do que o de hoje se, e somente se,
$$ c > \frac{A(1-\varphi)}{n} $$
A condição não depende de $k$.
:::

::: demonstracao
Reorganize: $C(k) = A - (1-\varphi)A\frac{k}{n} + kc = A + k\left(c - \frac{A(1-\varphi)}{n}\right)$. Como $k > 0$, o sinal de $C(k) - A$ é o do parêntese.
:::

O lado direito é o que o antigo **deixa de cobrar** quando uma peça sai. A regra fica fácil de dizer em uma reunião: cada etapa se paga sozinha só quando o desconto do antigo é maior do que a fatura do novo. E, se não for na primeira etapa, não será na segunda nem na terceira. O custo vai em linha reta para o lado errado até o último dia.

```python rodar
antigo, peca, n = 100, 20, 4


def custo(k, fixa):
    if k == n:
        return n * peca
    resto = fixa + (1 - fixa) * (1 - k / n)
    return antigo * resto + k * peca


print("parte fixa | custo mensal com 0, 1, 2, 3 e 4 peças")
for fixa in (0.0, 0.2, 0.5, 1.0):
    linha = [custo(k, fixa) for k in range(5)]
    meio = 6 * sum(linha[1:4])
    print(f"{fixa:4.0%} |", linha, "| 18 meses:", meio)
```

No Alameda, com peça de 20, o corte está em $\varphi = 20\%$. Se mais de um quinto do antigo for fixo, a conta sobe desde o começo. É por isso que a pergunta de Amara ao fornecedor vale mais do que o desenho de Bento. A parte fixa está no contrato, e não na arquitetura.

```svg alt="Quatro linhas de custo mensal para zero a três peças. Com nada fixo, a linha desce de 100 a 85; com 20 por cento fixo fica reta em 100; com metade fixa sobe a 122,5; com tudo fixo sobe a 160. Todas caem a 80 na quarta peça" legenda="Cada linha é uma parte fixa diferente do sistema antigo. Todas chegam ao mesmo 80. O que muda é o caminho. Valores inventados, em milhares por mês."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><path d="M50 24V250H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="44" y="224.5" font-size="15" text-anchor="end" fill="#a9b7c6">80</text><path d="M50 219.5H300" stroke="#2a3646" stroke-width="1"/><text x="44" y="183.5" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><path d="M50 178.5H300" stroke="#2a3646" stroke-width="1"/><text x="44" y="142.5" font-size="15" text-anchor="end" fill="#a9b7c6">120</text><path d="M50 137.5H300" stroke="#2a3646" stroke-width="1"/><text x="44" y="101.5" font-size="15" text-anchor="end" fill="#a9b7c6">140</text><path d="M50 96.5H300" stroke="#2a3646" stroke-width="1"/><text x="44" y="60.5" font-size="15" text-anchor="end" fill="#a9b7c6">160</text><path d="M50 55.5H300" stroke="#2a3646" stroke-width="1"/><text x="50" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="112" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="174" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="236" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="298" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="174" y="290" font-size="15" text-anchor="middle" fill="#a9b7c6">peças novas no ar</text><path d="M50 178.5L112 137.5L174 96.5L236 55.5" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M236 55.5L298 219.5" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 5"/><text x="160" y="87.5" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">100%</text><path d="M50 178.5L112 163.125L174 147.75L236 132.375" fill="none" stroke="#facc15" stroke-width="3.5"/><path d="M236 132.375L298 219.5" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><text x="174" y="138.75" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">50%</text><path d="M50 178.5L112 178.5L174 178.5L236 178.5" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M236 178.5L298 219.5" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 5"/><text x="174" y="169.5" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">20%</text><path d="M50 178.5L112 188.75L174 199L236 209.25" fill="none" stroke="#34d399" stroke-width="3.5"/><path d="M236 209.25L298 219.5" stroke="#34d399" stroke-width="2" stroke-dasharray="5 5"/><text x="174" y="219" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">0%</text><circle cx="298" cy="219.5" r="6" fill="#e6edf3"/><text x="310" y="224.5" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">80</text><text x="392" y="40" font-size="15" text-anchor="end" fill="#a9b7c6">parte fixa</text><text x="392" y="58" font-size="15" text-anchor="end" fill="#a9b7c6">do antigo</text></svg>
```

## Parar no meio tem um custo que não acaba
Programas param. Troca de direção, aperto de verba, fornecedor vendido. O que acontece com quem para na etapa $k$ e fica lá?

Com a parte fixa em 100%, paga $A + kc$ por mês, para sempre. Com três peças, são 160 em vez de 100. Não é um passo a menos na direção certa. Em custo, é pior do que nunca ter começado.

Isso obriga a uma honestidade no início. Se o motivo do projeto é **economizar**, cada etapa intermediária é prejuízo, e só o fim justifica. Se o motivo é outro, como lançar produtos em semanas e não em meses, cada etapa pode se pagar sozinha com esse ganho. Escreva $v_k$ para o valor mensal que a etapa $k$ traz além do custo. Parar em $k$ é aceitável quando
$$ v_1 + v_2 + \dots + v_k \ge k\left(c - \frac{A(1-\varphi)}{n}\right) $$

Aplique ao Alameda: a peça de ofertas precisa render ao menos 20 mil por mês em produto lançado antes. Alguém da área comercial assina esse número? Se ninguém assina, o projeto é de economia, e a diretoria precisa saber que ele não pode parar no meio.

**Teste de uma frase:** "se pararmos depois desta etapa, ainda terá valido a pena?". Uma sequência em que toda etapa responde sim aguenta uma mudança de diretoria. Uma em que só a última responde sim depende de sorte política por dois anos.

## A liberdade de trocar vale o que você usa dela
O argumento mais forte a favor da composição é que uma peça ruim pode ser substituída. É uma opção, no sentido das finanças: o direito de fazer algo mais tarde, sem obrigação. Opções têm preço, e o desta é a junta.

Faça a conta com números inventados. A junta custa 28 mil por mês, 336 mil por ano. Suponha que, sem composição, trocar uma função ruim custe 3 milhões, porque mexe em tudo, e que com ela custe 800 mil. A liberdade poupa 2,2 milhões **a cada troca**. Ela se paga se houver uma troca a cada $2.200/336 \approx 6{,}5$ anos.

Seu banco troca uma função central a cada seis anos e meio? Alguns trocam. Muitos passaram vinte anos com o mesmo sistema, e não só porque ele prendia: 61% dos bancos americanos pesquisados em 2022 estavam com o fornecedor havia mais de dez anos, e boa parte pretendia renovar [@kcmar2024, p. 5]. O estudo lembra que contrato e custo de troca explicam uma parte dessa fidelidade.

A conta deixa três perguntas para a sala. Que peça trocaríamos primeiro, e por quê? Quando foi a última vez que trocamos algo desse tamanho? E o preço de 800 mil já foi testado, ou é o que está no folheto? Uma opção que ninguém vai exercer é uma despesa mensal com nome bonito.

Há também o valor de poder ameaçar. Um fornecedor que sabe que pode sair cobra menos. É real e difícil de medir. Não ponha na planilha; escreva ao lado dela.

## A fila de cinco meses é mesmo do núcleo?
O Alameda recusou ficar como está porque cada produto novo espera cinco meses. Antes de gastar em peças, abra a fila.

Olívia pediu a história do último produto lançado, semana por semana. O resultado, inventado para a aula:

| O que aconteceu | Semanas | Muda com uma peça nova? |
|---|---|---|
| Esperar a reunião mensal que aprova produto | 4 | Não |
| Parecer jurídico e de risco | 5 | Não |
| Programar no sistema antigo | 6 | Sim, cai para 2 |
| Esperar a janela trimestral de mudança do antigo | 5 | Sim, some |
| Treinar o atendimento | 2 | Não |

São 22 semanas, os cinco meses. A peça nova tira 9 e deixa **13**. Bento tinha prometido sete semanas. Para chegar perto disso, faltam mudanças que não são de tecnologia: aprovar produto a cada quinze dias, e o parecer jurídico começar junto com o desenho, e não depois. As duas são baratas, dependem de gente com poder sobre a agenda dos outros, e podem começar na segunda-feira.

Essa tabela costuma ser a reunião mais útil do projeto. Ela não derruba a peça, que ainda corta nove semanas. Ela mostra que o ganho anunciado pertence a três áreas, e que duas delas ainda não sabiam que tinham prometido.

## O preço de uma pausa é o dobro do que parece
Na decisão da primeira passada, parar seis meses para medir custava 120 mil a mais do que ficar no antigo. Compare agora com a alternativa de verdade, que é **seguir direto**.

As duas estratégias passam pelos mesmos meses de 140 e de 160. A pausa acrescenta seis meses a 120. E empurra o começo dos 80 em seis meses. No mesmo horizonte, a diferença é $6 \times 120 - 6 \times 80 = 240$ mil.

Quando vale? Quando a pausa pode encontrar cedo um defeito que custaria mais tarde. Com números inventados: descobrir o defeito com três peças no ar custa 900 mil de retrabalho; descobrir com uma, 200 mil.

```python rodar
preco_da_pausa = 6 * 120 - 6 * 80
descobrir_tarde, descobrir_cedo = 900, 200

for chance in (0.1, 0.2, 0.35, 0.5):
    evitado = chance * (descobrir_tarde - descobrir_cedo)
    saldo = evitado - preco_da_pausa
    print(f"chance {chance:.0%}: evita {evitado:.0f}, custa {preco_da_pausa}, saldo {saldo:+.0f}")
```

O empate está em $240/700 \approx 34\%$. Se você acha que há menos de um terço de chance de a primeira peça esconder um defeito sério, seguir direto sai mais barato em média.

Duas correções à conta. A pausa só encontra o defeito se alguém estiver **procurando**, com um teste capaz de achá-lo. Uma pausa em que todos esperam custa os 240 e não evita nada. E a média esconde o tamanho do pior caso: um banco que não aguenta perder 900 mil em um ano pode pagar 240 para não correr o risco, mesmo com chance de 20%. É seguro, e seguro não precisa ser lucrativo em média.

## E se os dois ficarem, de propósito?
O terceiro caminho do estudo de Kansas City raramente aparece no folheto: deixar o antigo onde está e pôr ao lado um núcleo novo e pequeno, para os produtos novos [@kcfev2024, p. 5]. Ele parece falta de coragem. Faça a conta antes de julgar.

No Alameda, com o antigo todo fixo, envolver custa 20 a mais por mês, para sempre. Compor custa 720 a mais na travessia e, depois, contando os 28 da junta, 8 a mais por mês. Em $H$ meses contados do começo, com 18 de travessia, os dois se igualam quando
$$ 20H = 720 + 8(H-18) \;\Rightarrow\; H = 48 $$

Durante **quatro anos**, envolver sai mais barato. E entrega boa parte do que o Alameda queria, porque o produto novo nasce no núcleo novo e não espera a janela do antigo.

O que a conta não mostra pesa dos dois lados. A favor de compor: o antigo continua envelhecendo, e quem o conhece continua se aposentando. O estudo avisa que manter vários núcleos custa ao longo do tempo [@kcfev2024, p. 5], e o banco turco com 305 bancos de dados mostra onde isso pode ir parar. A favor de envolver: nada do que funciona é mexido, e desistir custa pouco.

A escolha muda conforme a resposta a uma pergunta: **os clientes antigos precisam dos produtos novos?** Se não precisam, dois núcleos podem durar anos em paz. Se precisam, o mesmo cliente vai morar nos dois, e aparecem todas as dores da linha 4: dois saldos, dois cadastros, uma conta de passagem. Escreva também a data em que a decisão volta à mesa. Provisório sem data é o nome educado de permanente.

## Três bancos turcos, três maneiras de atravessar
Conta de caderno é uma coisa. H. Emre Hayretci, em dissertação na Universidade Boğaziçi, acompanhou por dentro a migração de três grandes bancos de varejo da Turquia entre 2014 e 2020. Foram 19 encontros individuais e mais de 260 horas de oficinas [@hayretci2021, p. 17].

| | Banco A | Banco B | Banco C |
|---|---|---|---|
| Ponto de partida | Grande porte e sistemas abertos convivendo havia tempo | Núcleo único em sistemas abertos | Grande porte, bem dividido por dentro |
| Bancos de dados centrais | 305 | 3 | 9 |
| Quem planejou | Uma equipe central | Cada área | Áreas, com órgão central |
| Prazo | 2014 a 2019 | Previsto até 2023 | Previsto até 2025 |
| Onde doeu | Necessidades das áreas mal entendidas | Serviços comuns feitos mais de uma vez | Tempo para formar o arranjo |

Fontes da tabela: [@hayretci2021, p. 24-25, 27, 29-30].

Olhe para a segunda linha. O banco A já vivia com duas gerações de sistema, e a dissertação registra o esforço grande de sincronizar dados entre elas [@hayretci2021, p. 24]. A convivência não era uma fase do projeto. Era o ponto de partida.

Nenhum dos três é coreless: não há menção a trocar o centro por peças de fornecedores diferentes com vocabulário comum. O banco C decidiu usar produto pronto para o que não o diferencia [@hayretci2021, p. 28-29]. A lição que atravessa é a do prazo. O primeiro levou cinco anos, com o banco funcionando. Um plano de coreless de dezoito meses para um banco inteiro precisa explicar o que ele sabe que esses três não sabiam. O que não se sabe: o autor não publica custo nem mede resultado para clientes, e os números de prazo de B e C eram previsão.

# linhas
## Linha 1: "inteiro ou nada" é uma cláusula, e dá para negociar antes
A primeira linha do caso diz que a conta do antigo só para no fim. É a hipótese que decide tudo, e ela tem origem em um texto assinado anos atrás por outra pessoa.

Antes de desenhar peças, leia quatro coisas no contrato do antigo: se há preço por módulo; se a saída de um módulo muda o preço, e a partir de quando; se ligar um sistema de terceiros custa taxa; e com que antecedência se avisa o fim. Depois faça a pergunta por escrito ao fornecedor. A resposta dele é um dado do projeto, inclusive quando é o silêncio.

O momento importa. A hora de negociar a parte fixa é **antes** de anunciar a troca, quando você ainda é um cliente que pode renovar. Depois do anúncio, o fornecedor sabe que você sai e que precisa dele até o último dia. Isso não autoriza a mentir sobre a intenção. Autoriza a perguntar cedo, como parte de qualquer renovação.

## Linha 2: a ordem das peças é a ordem do que você quer aprender
Quatro etapas podem ser feitas em 24 ordens. Três critérios competem.

**Menos dependência.** A peça que conversa com poucas outras ensina a trocar sem arriscar tudo.

**Menos exposição.** O estudo de Kansas City conta o caso de um banco regional americano que trocou primeiro os empréstimos e depois os depósitos, porque os empréstimos têm menos contato com o cliente e um problema apareceria menos. Nos depósitos, rodou o antigo e o novo juntos e passou uma agência por vez [@kcfev2024, p. 5].

**Mais informação.** A peça que testa a sua maior dúvida.

O terceiro costuma perder a discussão, e é o que mais vale. Se a dúvida do Alameda é "a nossa equipe consegue integrar uma peça de fora com o registro de saldo?", a peça de ofertas não responde. Ela quase não toca no saldo. Vai ao ar com aplauso, e a dúvida continua inteira, agora com 120 por mês. Uma saída é cortar fino: uma parte pequena da peça difícil, para um produto pequeno, com poucos clientes avisados.

## Linha 3: a fatura da peça é a parte visível
"Cada peça custa 20" é o que o fornecedor cobra. O que passa a ser seu tem outra lista.

| O que aparece na proposta | O que não aparece |
|---|---|
| Licença ou assinatura | Ligar a peça às outras, e religar a cada versão |
| Suporte do fornecedor | Descobrir, às três da manhã, de quem é o problema |
| Treinamento inicial | Gente que entende como as quatro se comportam juntas |
| Garantia da peça | Teste do conjunto, a cada mudança de qualquer uma |
| Relatório de disponibilidade | Uma medida da jornada do cliente, do começo ao fim |

A coluna da direita é o preço da junta. Um sistema único também tem essas despesas. Elas estão dentro do preço dele, e quem as executa é ele.

Com $n$ participantes que podem conversar entre si, há $n(n-1)/2$ pares. As quatro peças e o sistema antigo formam cinco participantes e **dez** pares possíveis. Um ponto comum no meio, por onde todos passam, reduz a cinco ligações. É o desenho natural, e ele cria uma peça nova que derruba todas. Guarde essa troca. O caso do Mizuho, adiante, é sobre ela.

## Linha 4: enquanto há dois, quem diz o saldo?
Na etapa em que a peça de contas entra, parte dos clientes mora no novo e parte no antigo. Uma transferência entre os dois grupos atravessa a fronteira. Durante alguns instantes, o dinheiro saiu de um lado e ainda não entrou no outro.

Três regras seguram isso, e nenhuma vem com a peça.

1. **Um dono por conta, em cada instante.** Uma conta está no antigo ou no novo, nunca nos dois. A lista de quem está onde é um registro com dono próprio, consultado por todos.
2. **Uma conta de passagem.** O que saiu e não chegou fica em um lugar com nome. A soma do antigo, do novo e da passagem é constante quando nada entra nem sai do banco.
3. **Uma conferência diária dessa soma**, com alguém que responda pela diferença no mesmo dia.

A segunda regra é o teste mais barato que existe para uma composição. Se a passagem não volta a zero no horário combinado, algo se perdeu, e você sabe disso antes do cliente. Como casar os lançamentos está em [aula:reconciliar]; que saldo mostrar, em [aula:saldoreal]; onde está a versão que vale, em [aula:fonteverdade].

A linha também esconde o caminho de volta. Trocar a peça de ofertas de novo pela antiga leva uma tarde. Desfazer a de contas, depois de um mês de lançamentos no novo, exige levar os lançamentos de volta. A cada peça que guarda dado, a volta fica mais cara. Escreva, ao lado de cada etapa, **até que dia dá para voltar** e quem avisa quando o dia chegar.

## Linha 5: o recado da diretoria mistura dois pedidos
"Queremos ver a economia já na primeira etapa." A conta mostra que a economia não vem. O pedido, porém, costuma carregar outro: **queremos um sinal cedo de que isto funciona**.

Esse segundo pedido pode ser atendido. Um sinal de primeira etapa seria: o produto que levava cinco meses foi lançado em nove semanas; a peça foi desligada e religada em um ensaio, em 40 minutos; a conferência diária fechou em zero por sessenta dias. São fatos que mudam a chance de sucesso do resto, e um deles pode reprovar o projeto.

A dissertação turca viu os dois tipos de medida falharem. Os bancos que mediram o avanço por indicadores técnicos tiveram dificuldade de manter o compromisso da alta direção, porque o valor ficava vago. Os que mediram por indicadores de negócio acompanharam bem, e os problemas de qualidade e resistência apareceram tarde [@hayretci2021, p. 32]. A recomendação do autor é misturar. A desta aula é mais estreita: em cada etapa, **um** número que a diretoria entende e **um** que pode mandar parar.

# quebre
## Mizuho, 2021: um índice cheio em uma peça, e 4.318 caixas parados
Domingo, 28 de fevereiro de 2021, último dia do mês. O banco converte contas de poupança antigas para um modelo sem caderneta, em lote.

**9h50.** No sistema de depósitos a prazo, um arquivo de índice chega a 100% da capacidade. As atualizações desse produto começam a falhar. Quando uma operação falha no caixa eletrônico, a regra é reter o cartão ou a caderneta [@mizuho2021, p. 3-4].

**10h.** O sistema tenta desfazer as operações que falharam, e desfazer também exige gravar no arquivo cheio. Dois erros se somam. A peça que coordena todas as transações do MINORI começa a bloquear as portas de entrada, para evitar uma parada total. Com isso, operações que nada tinham a ver com depósito a prazo passam a falhar [@mizuho2021, p. 4].

**12h45.** Com duas das três partes do sistema de caixas já fechadas, o menu dos caixas deixa de funcionar [@mizuho2021, p. 5].

**17h10.** A equipe reconhece que as entradas estão bloqueadas. Passaram-se mais de sete horas desde o primeiro erro [@mizuho2021, p. 6].

**18h39.** As entradas voltam. Foram **5.244** cartões e cadernetas retidos e até 4.318 caixas parados. Era domingo. Muita gente ficou ao lado da máquina, sem informação, por não querer ir embora sem o cartão [@mizuho2021, p. 5-7].

```svg alt="Depósito a prazo com o índice cheio manda erro ao coordenador central; o coordenador fecha as entradas dos caixas, da internet e das outras contas, que estavam sem defeito" legenda="Siga as setas. O defeito está na caixa vermelha de cima. As três de baixo não tinham defeito nenhum, e pararam porque todas passam pela mesma coordenação."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="100" y="10" width="200" height="54" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="32" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">Depósito a prazo</text><text x="200" y="52" font-size="15" text-anchor="middle" fill="#a9b7c6">índice cheio</text><path d="M200 64V95" stroke="#fb8b8b" stroke-width="2.5"/><path d="M200 104l-7 -12h14z" fill="#fb8b8b"/><rect x="70" y="104" width="260" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="126" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Coordenação comum</text><text x="200" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">fecha as entradas</text><path d="M200 158V178H68V190" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M68 202l-7 -12h14z" fill="#a9b7c6"/><rect x="6" y="202" width="124" height="54" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><text x="68" y="224" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Caixas</text><text x="68" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">sem defeito</text><path d="M200 158V178H200V190" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 202l-7 -12h14z" fill="#a9b7c6"/><rect x="138" y="202" width="124" height="54" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><text x="200" y="224" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Internet</text><text x="200" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">sem defeito</text><path d="M200 158V178H332V190" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M332 202l-7 -12h14z" fill="#a9b7c6"/><rect x="270" y="202" width="124" height="54" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><text x="332" y="224" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Outras contas</text><text x="332" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">sem defeito</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M200 64V178H68V200"/></circle><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M200 64V178H332V200"/></circle></svg>
```

O comitê independente que investigou fez uma distinção importante. **Não** encontrou defeito na estrutura do sistema. Encontrou falhas no lado humano da operação: a equipe não sabia que o volume do índice crescia, uma mudança de especificação não tinha sido passada adiante, um sinal de alerta da véspera não foi visto, e não havia supervisão suficiente naquele domingo [@mizuho2021, p. 7-8]. Pessoas que conheciam o MINORI tinham sido remanejadas quando a obra virou operação [@mizuho2021, p. 9].

A autoridade financeira foi mais fundo. Listou quatro causas de raiz. A última é a atitude de não dizer o que precisa ser dito e fazer só o que mandam [@fsa2021].

O que levar para uma composição:

- **A coordenação comum é o ponto por onde a falha pequena fica grande.** Ela é necessária. Teste o que ela faz quando uma peça falha, e não só quando tudo vai bem.
- **"Bloquear para proteger" é uma decisão com vítimas.** Bloquear quem? Alguém escolheu, em um projeto, que na dúvida o cartão fica preso. Houve um aviso em 2018, com 1.821 retenções, e a regra ficou [@mizuho2021, p. 7].
- **A equipe que montou é parte do sistema.** Desmontá-la na entrega é mudar o sistema.

Limites. O MINORI foi encomendado por um banco e montado com fornecedores; não é um caso de coreless com vocabulário do BIAN. O relatório é um resumo traduzido pela própria empresa. A ligação com esta aula é nossa: ele mostra que "em peças" e "a falha fica contida" são duas afirmações.

## O valor no balanço também precisa ser desmontado
Um sistema em construção costuma ficar registrado como ativo. Ele vale enquanto se espera usá-lo. Quando essa espera acaba, a perda aparece de uma vez.

**Nordea.** Em 2018, o banco nórdico descreveu a troca de mais de 400 sistemas antigos por uma plataforma central nova, uma de pagamentos, uma de cadastro e um repositório de dados; perto de 750 mil contas de poupança finlandesas já tinham sido movidas [@nordea2018, p. 4]. Era a prioridade número um da carteira de mudança [@nordea2018, p. 10]. No terceiro trimestre de 2019, com um plano de negócio novo, o banco testou os seus sistemas capitalizados e reconheceu uma perda de **735 milhões de euros** [@nordea2019, p. 149]. O motivo dado: a vida útil de alguns sistemas seria bem menor do que a esperada e, em certos casos, decidiu-se parar o desenvolvimento ou o uso.

Cuidado ao contar esse caso. O relatório fala em "sistemas de TI" e não diz quanto da perda era do programa central. Não diz que o programa fracassou. O que ele mostra é a mecânica: uma mudança de estratégia encurta a vida do que já foi construído, e o dinheiro gasto vira resultado negativo em um trimestre.

**Co-operative Bank.** O banco britânico começou em 2006 a trocar o seu sistema central. Quase nada entrou em uso. Em 2012 o projeto foi pausado, e em junho de 2013, abandonado [@pracoop2015, p. 17-18]. O regulador examinou como isso apareceu nas contas. O ativo estava registrado em uma empresa irmã, e o banco tratava o valor como dívida a receber, o que melhorava o capital informado em cerca de 300 milhões de libras no exercício de 2012 [@pracoop2015, p. 18]. No fim daquele ano, com sinais fortes de que o sistema não era viável, reconheceu perda de 150 milhões. Os outros 148,4 milhões saíram no meio de 2013 [@pracoop2015, p. 19].

O que esses casos pedem a uma arquiteta? Que a decisão de parar chegue a quem cuida das contas **na mesma semana**. Uma frase dita em uma reunião técnica, "essa peça não vai ser usada", pode ter efeito contábil. O texto [aula:ativo] trata da regra; a conversa com a contabilidade é obrigatória, e quem conclui é ela.

## Tudo migrado, e a fila mudou de lugar
Nem toda travessia ruim é de sistema fora do ar. Entre abril de 2022 e julho de 2023, o Deutsche Bank juntou em uma plataforma, em quatro ondas, os clientes do Postbank e os seus: doze milhões de um lado, sete do outro, segundo a imprensa alemã [@cashonline2026]. Ondas, e não um salto. A receita desta aula.

Os dados chegaram. O atendimento não acompanhou. Pedidos de clientes se acumularam a ponto de, em 29 de setembro de 2023, a autoridade financeira alemã nomear um representante especial para vigiar o banco até que a fila baixasse e os pedidos fossem atendidos em prazo razoável [@bafin2023]. Em novembro de 2026, mais de três anos depois da última onda, a mesma autoridade aplicou multa de oito milhões de euros por reclamações e transferências de investimentos tratadas fora da regra, e ligou os problemas à migração. A decisão ainda admitia recurso [@cashonline2026].

O que o plano de peças do Alameda não tem é uma linha para isto: **quantas pessoas a mais no atendimento, por quantos meses, a cada etapa**. Uma peça que entra sem erro gera perguntas. O cliente não acha o botão, o extrato tem outro nome, uma autorização antiga não veio. Se cada etapa gerar dúvida em 1% de um milhão de clientes, são dez mil contatos. Some à curva antes de alguém descobrir pela fila.

## O fornecedor do seu fornecedor também confirma que está pronto
O TSB, na migração de 2018 contada em [aula:bigbang], contratou uma empresa do grupo para fornecer e operar a plataforma. Por meio dela, vinham serviços de **85 fornecedores**, onze deles essenciais. O banco não tinha contrato com nenhum dos 85 [@pratsb2022, p. 67-68].

Perto da data, a contratada pediu a quatro fornecedores críticos uma confirmação de prontidão. Três responderam. O regulador leu as cartas depois. Eram, em parte, declarações de boa intenção sobre testes que ainda iam acontecer, e o banco se apoiou nelas sem verificar se alguém as tinha criticado [@pratsb2022, p. 8, 69].

Quatro peças no desenho podem ser trinta empresas na prática. Duas das suas quatro podem rodar na mesma nuvem, e "independentes" deixa de valer. Peça a cada fornecedor a lista de quem ele usa para funcionar, e cruze as quatro listas. O nome que aparece duas vezes é o seu ponto comum.

## Quinze anos de contrato, e a pergunta que ficou sem resposta
Em 2 de dezembro de 2026, o Tribunal de Contas da União julgou uma denúncia sobre a contratação do sistema central do Banco da Amazônia. O contrato, de junho de 2025, tem prazo de 15 anos e valor de R\$ 2.062.400.370,80 [@atlastcu2026].

Segundo a notícia que resume a decisão, o tribunal viu pesquisa de preços insuficiente e falta de justificativa para o prazo. O estudo prévio previa revisão a cada cinco anos, e o contrato não a trouxe. Sobre o preço, a área técnica concluiu que não dava para confirmar nem afastar sobrepreço: uma comparação sugeria caro, outra sugeria o contrário. O contrato **não** foi suspenso nem anulado. O banco deve apresentar em 180 dias um estudo independente de preços. Os indícios de direcionamento deliberado foram afastados [@atlastcu2026]. Lemos a notícia, e não o acórdão.

Para esta aula interessa uma frase: quinze anos sem revisão obrigatória. Um sistema central vive mais que os gestores que o contratam. Se a ideia da composição serve para alguma coisa, serve para **não** precisar decidir quinze anos de uma vez. E um contrato por peça, com quatro vencimentos, só entrega isso se cada um tiver revisão, saída e devolução de dados escritas. Quatro contratos longos prendem quatro vezes.

## O contraexemplo: um núcleo só, e uma equipe só
O Commonwealth Bank, da Austrália, contou em março de 2026 como levou o seu sistema central para a nuvem. É a história contada pelo banco, com elogio e sem auditoria.

Ele **não** dividiu o núcleo. Moveu nove aplicações do mesmo fornecedor, com a central entre elas. Fez cinco ensaios gerais, e não os três planejados. Ficou três horas fora do ar, com um limite de oito. O teste mobilizou 54 equipes [@cba2026].

A mudança que o banco descreve como o maior ganho de operação foi outra. Antes, oito grupos cuidavam cada um de uma camada, olhando o próprio painel. Depois, um time só, de ponta a ponta [@cba2026].

Ponha ao lado do Alameda. Uma composição de quatro fornecedores **cria** quatro painéis. O banco australiano comemorou ter acabado com oito. As duas escolhas podem estar certas, porque resolvem problemas diferentes: ele tinha um núcleo que já atendia em tempo real, e o que doía era operá-lo. O Alameda tem uma fila de cinco meses para lançar produtos. Pergunte primeiro o que dói.

## Domingo, quatro painéis verdes e catorze pessoas em uma ligação
De volta ao Alameda, um ano depois. Personagens, números e fornecedores são inventados.

A segunda peça entrou, a de limites. Em um domingo, às 11h, clientes começam a receber "tente de novo" ao pagar boletos. Alguns tentam, e o limite é reservado duas vezes. Íris chefia o plantão. Ela abre a ligação de emergência.

O fornecedor de limites mostra o painel: 100%. O de ofertas também. O do sistema antigo, onde as contas ainda moram, diz que nada mudou do lado dele. A nuvem está normal. Todos dizem a verdade. Catorze pessoas ficam na linha por **1h40**, até um analista de Íris pôr lado a lado os tempos e ver que a peça de limites esperava 2 segundos por um lançamento que, naquele domingo, levava 3. Foram 312 clientes.

Na segunda-feira, Bento pede a Amara que acione os contratos. Ela leu os dois no domingo. "Ninguém descumpriu nada."

```svg alt="Quatro caixas verdes com 100 por cento, limites, ofertas, antigo e nuvem, sobre uma faixa vermelha tracejada, a junta sem dono, que leva a 312 clientes que ouviram tente de novo" legenda="Os quatro painéis dizem a verdade. O que falhou está na faixa entre eles, que não aparece em nenhum. Números inventados."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="8" y="14" width="87" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="51.5" y="37" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="51.5" y="57" font-size="15" text-anchor="middle" fill="#a9b7c6">Limites</text><path d="M51 70V104" stroke="#a9b7c6" stroke-width="2.5"/><rect x="107" y="14" width="87" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="150.5" y="37" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="150.5" y="57" font-size="15" text-anchor="middle" fill="#a9b7c6">Ofertas</text><path d="M150 70V104" stroke="#a9b7c6" stroke-width="2.5"/><rect x="206" y="14" width="87" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="249.5" y="37" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="249.5" y="57" font-size="15" text-anchor="middle" fill="#a9b7c6">Antigo</text><path d="M249 70V104" stroke="#a9b7c6" stroke-width="2.5"/><rect x="305" y="14" width="87" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="348.5" y="37" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="348.5" y="57" font-size="15" text-anchor="middle" fill="#a9b7c6">Nuvem</text><path d="M348 70V104" stroke="#a9b7c6" stroke-width="2.5"/><rect x="8" y="104" width="384" height="44" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="200" y="131" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">a junta: sem dono, sem painel</text><path d="M200 148V175" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 184l-7 -12h14z" fill="#a9b7c6"/><rect x="60" y="184" width="280" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="206" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">312 clientes</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">ouviram “tente de novo”</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2s" repeatCount="indefinite" path="M200 148V178"/></circle></svg>
```

**O que cada pessoa carregava.** O representante de limites, Ulisses, temia que admitir ajuda abrisse precedente de graça; ele se ofereceu para mudar o tempo de espera, "como mudança de escopo". Íris tinha uma equipe que passou o domingo provando a inocência dos outros. Olívia via chegar uma despesa que não estava em nenhuma folha. E Bento tinha dito à diretoria, um ano antes, que com quatro peças o banco economizaria 20 mil por mês.

**As saídas possíveis**, com o preço de cada uma quando as quatro peças estiverem no ar:

1. **Um fornecedor responde pelo conjunto.** Um dos quatro vira integrador, por 12% sobre as outras faturas: são $0{,}12 \times 60 = 7{,}2$ mil por mês. É a mais barata na folha. O integrador passa a julgar os concorrentes dele, e a saber mais do seu banco do que você.
2. **O banco responde pelo conjunto.** Duas pessoas e uma escala de plantão, 28 mil por mês. O conhecimento fica em casa. É o que o estudo dos motores recomenda.
3. **Um acordo entre os quatro**, com uma medida da jornada inteira e reparação dividida. Custa meses de negociação, e só funciona se todos aceitarem medir juntos.

Bento fez a conta antes de todo mundo e ficou calado. A saída 2 custa 28. A economia prometida era de 20. **Com ela, o projeto não economiza nada.** Ele defendeu a saída 1 com mais energia do que o assunto pedia.

Foi Amara quem percebeu, e escolheu falar com ele no corredor, e não na reunião. "Você está escolhendo o integrador ou está protegendo o número?" Ele levou a noite para responder.

**O que a pesquisa diz.** Ravi Bapna e colegas estudaram arranjos com vários fornecedores que são concorrentes e dependem uns dos outros. Além do esforço na própria tarefa, cada um precisa fazer um esforço de **ajuda** para que os outros consigam fazer a deles. Quando só o resultado do conjunto é visível, fica difícil saber quem deixou de ajudar [@bapna2010, p. 789-790]. Os autores apontam acordos operacionais entre fornecedores e o modelo do guardião como caminhos a estudar, e não como solução provada [@bapna2010, p. 785]. Um estudo posterior, que também tem Bapna entre os autores, com 49.057 arranjos grandes, encontrou que a escolha entre um e vários fornecedores pesa no resultado, e que a escolha errada tende a terminar mal [@bapna2023]; lemos o resumo. Ele não diz que vários é melhor nem pior. Diz que depende, inclusive da capacidade do cliente. O número de pessoas de Íris faz parte da resposta.

**O que se decidiu.** O banco responde pela junta. O tempo de espera de cada peça passou a ser regra do Alameda, escrita em uma folha que os quatro assinam. A medida que vale é a do cliente: o boleto foi pago, uma vez, em até cinco segundos. E Bento voltou à diretoria.

Ele perdeu o número que tinha aprovado o projeto. Ganhou a chance de defendê-lo pelo motivo que ainda era verdade: o produto novo saiu em nove semanas, e não em cinco meses, porque a aprovação e o parecer também tinham mudado. A diretoria podia ter dito não. Seria uma resposta razoável, porque o que ela tinha comprado era economia.

::: exercicio Corrija o próprio número
Você é Bento. Escreva a mensagem à diretoria, em até seis frases, dizendo que a economia de 20 mil por mês não virá. Você quer que o projeto continue. Olívia recebe a mensagem junto.
:::
::: solucao
Uma versão: "Há um ano eu disse que quatro peças economizariam 20 mil por mês. Essa conta não incluía quem responde pela ligação entre elas, e um domingo com 312 clientes afetados mostrou que precisamos disso: custa 28 mil por mês. Com esse custo, o projeto deixa de economizar e passa a gastar 8 mil a mais do que o sistema de hoje. Ele continua valendo se lançar produtos em nove semanas valer mais do que isso; a área comercial apresenta esse número no dia 20. Se não valer, minha recomendação é parar na segunda peça e dizer quanto custa ficar assim. O erro da conta é meu, e a folha revisada com Olívia vai em anexo."

**Correção, de 0 a 5.** Diz o número antigo, o novo e a diferença (1). Diz o que faltou, sem culpar fornecedor nem plantão (1). Dá o motivo que ainda sustenta o projeto, com quem vai prová-lo e quando (1). Inclui a opção de parar (1). Assume o erro em uma frase, sem se humilhar (1). Esconder a correção em um anexo ou chamá-la de "ajuste de premissas" tira dois pontos.
:::

**Um degrau acima.** Um ano antes, a diretoria tinha dito: "queremos ver a economia já na primeira etapa". Bento ouviu, e trouxe economia. Olívia tinha avisado que faltavam linhas, e a ata registrou "a detalhar". Quem dirige recebe as contas que ensina os outros a fazer. Uma principal pergunta, na aprovação, quem responde pela junta e quanto isso custa, antes de olhar o total. Uma diretora faz mais: pergunta o que ficou de fora **e agradece a quem disser**, na frente de todos. A autoridade japonesa pôs a falta disso entre as causas de raiz de oito falhas.

## Quem paga pela liberdade de trocar
**A pessoa com cartão preso.** Em qualquer falha de composição, quem descobre primeiro é quem estava na fila. A medida da jornada existe para inverter essa ordem.

**O plantão.** Quatro fornecedores são quatro telefones, quatro idiomas de chamado, quatro horários de atendimento. A hora de investigação que era do fornecedor passa a ser de alguém da casa, em geral à noite.

**Quem sabia o sistema inteiro.** A pessoa que entendia o antigo do começo ao fim vira especialista em uma parte, ou em nenhuma. O conhecimento de conjunto, que o estudo dos motores mostra ser o mais valioso, é o dela. Ofereça a ela a junta, com cargo e com nome.

**O banco pequeno.** Os maiores negociam. Em conversas com bancos comunitários americanos, os autores do estudo ouviram que eles às vezes pagam o mesmo que os grandes pela implantação de um serviço novo [@kcmar2024, p. 5]. A liberdade de escolher peças é maior para quem tem equipe para juntá-las.

## Quando não compor
**A dor é o custo.** Se o objetivo é pagar menos, tente primeiro a renovação do contrato atual, com preço por módulo. É um projeto de semanas.

**Não há quem responda pela junta.** Sem duas ou três pessoas que entendam o conjunto e queiram ficar, um fornecedor único, com um contrato bem escrito, é mais honesto.

**O antigo não se divide.** Se ninguém consegue desenhar a linha onde a primeira peça sairia, o primeiro projeto é essa linha. Veja [aula:modular] e [aula:strangler].

**O banco está começando.** Quem não tem núcleo antigo pode contratar um inteiro, novo, e guardar a energia para o que o diferencia. A composição responde a um problema de quem já tem história.

# agora
## A folha de uma peça, preenchida
Uma por peça, antes de assinar. Exemplo do Alameda, fictício, para a peça de limites.

| Pergunta | Resposta |
|---|---|
| Que problema ela resolve | Mudar uma regra de limite leva 9 semanas |
| Medida que mostra se resolveu | Semanas entre o pedido e a regra no ar |
| O que o antigo deixa de cobrar quando ela entra | Nada até 2028, cláusula 7 |
| Mês mais caro que ela cria | 140 mil, na segunda etapa |
| Vale a pena se pararmos aqui? | Sim, se três mudanças de regra por ano saírem em duas semanas |
| Com quem conversa | Contas, ofertas, canal |
| Quanto espera por cada um, e o que responde se não vier | 5 s por contas; "estamos conferindo, não repita" |
| Que dado só ela guarda | Limites e reservas do dia |
| Até quando dá para voltar, e quanto leva | 30 dias; 4 horas, ensaiado em 12/3 |
| De quem ela depende por trás | Uma nuvem e dois fornecedores, listados |
| O que se testou derrubando | Contas fora por 10 minutos; ofertas seguiu no ar |
| Quem responde pela junta | Íris, com uma substituta |

Três respostas em branco são normais no primeiro mês. Se a linha da junta estiver em branco no dia da assinatura, não assine.

## Seis cláusulas que nascem desta aula
Leve à área jurídica como perguntas, e não como texto pronto.

1. Preço do antigo por módulo, com a data em que cai quando um módulo sai.
2. Tempo de espera e resposta de cada peça **para as outras peças**, e não só para o canal.
3. Dever de ajudar em uma investigação que envolva outro fornecedor, com horas incluídas.
4. Lista de fornecedores de trás, atualizada a cada mudança.
5. Revisão de preço e de escopo em prazo curto, e devolução dos dados em formato que outro consiga ler.
6. Aviso, com antecedência, de compra ou venda da empresa, e direito de sair nesse caso.

A terceira é a que falta quase sempre, e é a resposta prática ao problema da ajuda que ninguém mede.

## Uma manhã para saber se dá para começar
1. **Trinta minutos.** Peça a três pessoas do sistema antigo que desenhem, sem falar entre si, a linha onde a primeira peça sairia. Compare os três desenhos.
2. **Trinta minutos.** Leia o contrato do antigo com quem o administra. Anote a parte fixa.
3. **Trinta minutos.** Escreva a curva de custo com a parte fixa que você achou. Circule o mês mais caro.
4. **Trinta minutos.** Para cada etapa, responda: se pararmos aqui, terá valido?
5. **Trinta minutos.** Escreva o nome de quem responderá pela junta, e pergunte se a pessoa aceita.

Se os três desenhos do primeiro passo não se parecem, você já tem o resultado da manhã.

## Exercícios
::: exercicio 1. O corte
O antigo custa 300 por mês, há cinco peças, e cada uma custará 40. (a) A partir de que parte fixa a conta sobe desde a primeira etapa? (b) Com a parte fixa em 50%, qual é o mês mais caro e quanto se paga no fim?
:::
::: solucao
(a) A condição é $40 > 300(1-\varphi)/5 = 60(1-\varphi)$, isto é, $1-\varphi < 2/3$, ou $\varphi > 33{,}3\%$.

(b) Com $\varphi = 0{,}5$, cada etapa acrescenta $40 - 30 = 10$. O pico vem com quatro peças: $300 + 40 = 340$. No fim, $5 \times 40 = 200$. A economia é de 100 por mês, um terço da conta de hoje. O caminho é suave porque o desconto de 30 cobre quase toda a peça de 40.
:::

::: exercicio 2. Parar na segunda
No Alameda, com parte fixa de 100% e peça de 20, a diretoria decide parar na segunda etapa por tempo indeterminado. A área comercial diz que as duas peças rendem 25 e 10 por mês. (a) Foi um mau negócio? (b) E se a parte fixa fosse de 50%?
:::
::: solucao
(a) As duas peças custam $2 \times 20 = 40$ a mais por mês e rendem $25+10 = 35$. Perde-se 5 por mês. A primeira, sozinha, renderia $25-20 = +5$. A segunda rende 10 e custa 20: ela é que não se paga. Se o plano podia parar, a parada certa era na primeira.

(b) Cada peça custa a mais $20 - 12{,}5 = 7{,}5$. As duas, 15, e rendem 35. Parar na segunda deixa $+20$ por mês. O mesmo projeto, com a mesma tecnologia, muda de resposta por causa de uma cláusula.
:::

::: exercicio 3. Vale a pausa?
A equipe estima em 25% a chance de um defeito sério na primeira peça. Descobrir tarde custa 900; cedo, 200. O teste da pausa encontra o defeito em 80% das vezes em que ele existe. A pausa custa 240. (a) Vale, em média? (b) O que mudaria mais o resultado: um teste melhor ou uma pausa mais curta? (c) A diretora financeira aprova a pausa mesmo com a resposta (a). Ela errou?
:::
::: solucao
(a) O evitado é $0{,}25 \times 0{,}8 \times 700 = 140$. Menos que 240: em média, não vale, por 100.

(b) Um teste perfeito levaria o evitado a 175, e o saldo a $-65$. Uma pausa de três meses, com o mesmo teste, custaria 120, e o saldo iria a $+20$. Encurtar vale mais, **se** três meses bastarem para o defeito aparecer. Um erro que só se vê no fechamento do ano não aparece em nenhuma das duas.

(c) Não necessariamente. Ela pode estar comprando proteção contra o pior caso, de 900. O que ela deve à mesa é dizer isso: "sei que em média custa 100; pago para não arriscar 900 neste ano".
:::

::: exercicio 4. Ache a junta
Uma peça de cadastro avisa mudanças de endereço "em até 24 horas". A de cartões imprime a remessa toda noite, às 22h, com o endereço que tiver. Os dois contratos estão cumpridos. (a) Descreva o cliente prejudicado. (b) Escreva a regra da junta em uma frase. (c) Quem a assina?
:::
::: solucao
(a) Alguém que mudou o endereço às 10h da manhã e, às 22h, teve o cartão enviado para a casa antiga, com as 24 horas ainda em curso. Pode ser alguém que mudou justamente para se afastar de quem mora lá.

(b) "Nenhum cartão sai para um endereço alterado nas últimas 48 horas sem confirmação do cliente." A regra não pede que nenhuma peça seja mais rápida. Ela muda o que uma faz com a dúvida.

(c) Quem responde pela jornada do cartão no banco. Os dois fornecedores recebem a regra; nenhum pode criá-la sozinho.
:::

::: exercicio 5. Prove
Mostre que, se $c > A(1-\varphi)/n$ e o projeto para na etapa $k < n$ sem outro ganho, o prejuízo mensal cresce com $k$. Depois, dê a condição para que terminar compense, em $H$ meses contados do fim da troca, com cada etapa durando $m$ meses.
:::
::: solucao
Seja $\delta = c - A(1-\varphi)/n > 0$. O excesso mensal na etapa $k$ é $C(k)-A = k\delta$, crescente em $k$.

O gasto extra da travessia soma as etapas de 1 a $n-1$: $m\delta(1+2+\dots+(n-1)) = m\delta\,\frac{n(n-1)}{2}$. A economia do fim é $A - nc$ por mês. Terminar compensa quando
$$ H(A-nc) \ge m\,\delta\,\frac{n(n-1)}{2} $$
Se $nc \ge A$, nunca compensa por economia. Confira com a primeira passada: $m=6$, $\delta=20$, $n=4$ dão $6\times20\times6 = 720$; com economia de 20, $H = 36$ meses.
:::

## Um caso de qualificação: a cooperativa que recebeu um folheto
::: exercicio 6. "Sem núcleo em 24 meses"
A Cooperativa Mandacaru, fictícia, tem 220 mil associados e 34 pessoas em tecnologia. O sistema central custa 480 mil por mês e o contrato vence em 30 meses, com renovação de cinco anos. Uma consultoria propõe "coreless em 24 meses, seis peças, aderentes ao BIAN", por 65 mil mensais cada uma, com economia de 90 mil por mês. Fatos levantados:

- O contrato atual não tem preço por módulo. O fornecedor respondeu que "pode avaliar" um desconto de até 30% se metade sair.
- A reclamação número um dos associados é a demora para abrir conta: 11 dias. Sete deles são de análise de documentos, feita por pessoas.
- Duas pessoas conhecem o sistema central por inteiro. Uma se aposenta em 14 meses.
- Duas das seis peças propostas são da mesma empresa, comprada no ano passado.
- O presidente do conselho viu o folheto em um evento e pergunta por que a equipe "resiste ao futuro".
- A proposta não menciona quem integra.

Escreva a recomendação em uma página e a resposta ao presidente do conselho em três frases.
:::
::: solucao Uma resposta defensável, comentada
**A conta.** Seis peças a 65 são 390: economia de 90 no papel. Falta a junta. Com três pessoas e plantão, a 14 mil cada, são 42, e a economia cai para 48. Durante a travessia, sem desconto do antigo, a quinta etapa custa $480 + 5\times65 = 805$ mil por mês. É esse número que o conselho precisa ver.

**O prazo.** Vinte e quatro meses para seis peças, com o contrato vencendo em 30, deixa seis meses de folga para um tipo de projeto que um banco grande levou cinco anos para fazer. Se atrasar, a cooperativa renova por cinco anos na pior posição possível.

**O problema.** A dor dos associados é a abertura de conta, e sete dos onze dias são de gente conferindo documento. Nenhuma peça do folheto toca nisso.

**Recomendação.** (1) Melhorar a análise de documentos já, fora do sistema central. (2) Negociar agora, com 30 meses pela frente, uma renovação de dois anos com preço por módulo. (3) Pôr a pessoa que vai se aposentar e mais duas a desenhar onde a primeira peça sairia; esse desenho decide se haverá projeto. (4) Uma peça, uma medida e um ensaio de volta antes de falar em seis.

**Ao presidente.** "A ideia de poder trocar uma parte sem trocar tudo é boa, e queremos chegar lá. O folheto não diz quem responde pela ligação entre as peças nem quanto custa o mês mais caro, que é de 805 mil. Traremos as duas respostas e uma primeira peça na reunião de maio."

**Outra resposta defensável** troca o sistema inteiro por um novo, de um fornecedor, no vencimento. Com 34 pessoas e duas que conhecem o conjunto, talvez seja a mais realista. Quem a escolhe precisa dizer o que a cooperativa fará em cinco anos para não estar no mesmo lugar.

**Correção, de 0 a 10.** Acha o mês mais caro (2). Inclui a junta na conta (2). Liga a proposta ao problema dos associados, e diz que não o resolve (2). Usa a aposentadoria e o vencimento como relógios (2). Responde ao presidente sem defesa nem sermão (2). Chamar a proposta de golpe tira dois pontos: ela é incompleta, e a pergunta do presidente é legítima.
:::

## Uma pesquisa pequena e viável
**Pergunta.** Em falhas que envolvem mais de um fornecedor, quanto do tempo é gasto descobrindo de quem é o problema?

**Método.** Reúna os últimos 30 relatos de incidentes de uma organização, com autorização. Para cada um, marque três horas: o primeiro sintoma, o momento em que a causa foi localizada e o fim. Separe os que envolveram um fornecedor dos que envolveram dois ou mais. Duas pessoas marcam sem ver a resposta uma da outra.

**Medida.** A fração do tempo total antes de localizar a causa, com a mediana de cada grupo.

**Ameaças.** Incidentes com muitos fornecedores podem ser maiores por outros motivos: compare dentro da mesma gravidade. O relato é escrito depois, por quem estava lá. Trinta casos mostram tamanho grosso, e não diferença fina.

**Uso.** Se a fração for alta, você tem o preço da junta em horas, tirado da sua própria casa. É um argumento melhor do que qualquer número desta aula.

# lembrar
## O que está firme, e o que é escolha desta aula
| Afirmação | De onde vem |
|---|---|
| O coreless do BIAN é uma iniciativa com quatro conceitos demonstrados | Página oficial, lida em 30/12/2026 |
| A conta sobe desde a primeira peça se a peça custa mais do que o antigo desconta | Provado aqui, no modelo |
| Dois contratos cumpridos podem dar uma jornada quebrada | Provado aqui, com um exemplo |
| Um sistema em peças pode cair inteiro por um ponto comum | Um caso documentado |
| Dividir demais é um erro diferente de dividir de menos | Um modelo de computador |
| Quem compra peças precisa entendê-las | Estudo de motores de avião; a ponte para bancos é da aula |
| Os valores do Alameda e da Mandacaru | Inventados |
| "Escolha uma peça, meça, decida" | Escolha da aula, com o preço calculado |

**Até onde lemos.** Três obras foram lidas só no resumo: Schilling, Brusoni e colegas e o estudo de 2023 de Bapna e colegas. De Ethiraj e Levinthal lemos partes da versão de trabalho, e não o artigo publicado. A decisão do TCU foi lida em notícia. O caso do Mizuho vem de um resumo traduzido e da ordem da autoridade. Os casos do Nordea e do Commonwealth Bank são contados pelos próprios bancos. Não encontramos, nesta busca, um estudo independente de um banco que tenha trocado o sistema central por peças de fornecedores diferentes com o vocabulário do BIAN.

## O que ainda se discute
**Vocabulário comum é suficiente para trocar peças?** A Thoughtworks, consultoria que apoia a ideia, descreve o banco sem núcleo como livre de aprisionamento a fornecedor, e avisa no mesmo texto que o BIAN não resolve sozinho: faltam extensões próprias, acompanhar as versões e conhecer bem a arquitetura que se tem [@twcoreless]. O folheto costuma citar a primeira metade. A prova de que respeitar o arquivo não garante substituição está em [aula:bianapi].

**Quem deveria ser dono da junta?** O fornecedor guardião promete simplicidade e concentra poder. O banco como integrador guarda o conhecimento e paga por ele. Os autores que estudaram arranjos com vários fornecedores deixam a pergunta como agenda de pesquisa [@bapna2010, p. 785]. Esta aula escolheu o banco. Um banco de quarenta pessoas pode escolher o contrário com boas razões.

**O regulador vê quatro contratos ou um banco?** Para o cliente e para a autoridade, a responsabilidade é do banco. O caso do TSB mostra o que se cobra de quem não enxergou os fornecedores de trás [@pratsb2022, p. 83]. As regras brasileiras de contratação de serviços relevantes estão em [aula:cmn4893].

## Três problemas em aberto, e como investigar
1. **Alguém trocou a segunda peça?** A promessa é trocar de novo, e não montar uma vez. Método: acompanhar bancos que compuseram e registrar quantas peças foram substituídas em cinco anos, e quanto custou cada troca. Ameaça: só quem deu certo aceita contar.
2. **Quanto custa a junta?** Método: separar, no orçamento de tecnologia de alguns bancos, as horas de integração, teste conjunto e investigação. Ameaça: cada banco classifica essas horas de um jeito.
3. **Falhas ficam menores ou só mais frequentes?** Método: comparar duração e clientes afetados por incidente antes e depois da composição. Ameaça: a definição de incidente muda junto com o sistema.

## O que faria esta aula mudar de conselho
Um conjunto de bancos, com dados verificados por terceiros, em que a **segunda** troca da mesma peça tenha custado bem menos do que a primeira. Isso mostraria que a composição cria uma capacidade, e não só uma arquitetura. Ou um mercado em que os fornecedores de sistemas antigos vendam por módulo, com desconto automático: a parte fixa cairia, e a curva viraria do avesso. O estudo de Kansas City registra passos nessa direção, com contratos mais simples e serviços vendidos em separado [@kcmar2024, p. 5]. São anúncios dos fornecedores, e ainda não uma medida.

## Seis perguntas para a segunda-feira
1. Quanto do sistema antigo deixamos de pagar quando um módulo sai, e em que data?
2. Qual é o mês mais caro do plano, e quem o aprovou sabendo?
3. Se pararmos depois da próxima etapa, terá valido a pena?
4. Quem responde quando todos os painéis estão verdes e o cliente não consegue pagar?
5. Que nome aparece duas vezes na lista de fornecedores dos nossos fornecedores?
6. Que número eu já disse à diretoria e hoje sei que está errado?
