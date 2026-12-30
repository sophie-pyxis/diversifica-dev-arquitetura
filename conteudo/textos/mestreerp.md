# ideia
## Quatro decisões que a palavra "integrar" esconde

"Integrar o cadastro de clientes" parece uma tarefa. São quatro decisões, com erros diferentes e donos diferentes.

| Decisão | Pergunta | Errar significa |
|---|---|---|
| **Casar** | Estas duas fichas falam da mesma empresa? | juntar duas empresas, ou deixar uma em duas |
| **Ligar** | Como lembramos disso amanhã? | descobrir tudo de novo a cada carga |
| **Juntar** | Se os valores diferem, qual aparece? | mostrar um valor que ninguém escreveu |
| **Mandar** | Quem pode mudar cada campo? | corrigir em um lugar e ver o erro voltar |

A pesquisa separa quase do mesmo jeito. Olivier Binette e Rebecca Steorts descrevem uma linha de montagem com quatro postos: alinhar os campos das duas fontes, separar as fichas em grupos para não comparar tudo com tudo, decidir que fichas são da mesma entidade e, no fim, produzir uma ficha que represente o grupo [@binette2022, p. 8]. O último posto deles é o nosso "juntar". O quarto item da nossa tabela não aparece ali, e a ausência ensina: *mandar* não é um problema de cálculo. É um acordo entre pessoas.

::: definicao Casar, ligar, juntar e mandar, nesta aula
Uma **ficha** é o que um sistema guarda sobre alguém. Uma **entidade** é a empresa ou a pessoa lá fora. **Casar** é decidir se duas fichas apontam para a mesma entidade. **Ligar** é guardar essa decisão, com a prova e a data. **Juntar** é escolher o valor que representa o grupo em cada campo. **Mandar** é ter permissão para gravar o campo, e responder por ele.
:::

A primeira passada fez as quatro em treze linhas de programa: a função `limpo` ajudou a casar, o `if` casou, o dicionário `dono` juntou. Ligar e mandar ficaram para a decisão de arquitetura. Vale manter essa separação na cabeça, porque a maioria das ferramentas vende as quatro com um nome só.

## "O mesmo" depende da pergunta

Antes de casar, é preciso dizer o que conta como um cliente. A resposta muda com quem pergunta.

- Para a **entrega**, cliente é um endereço com porta e horário.
- Para a **nota**, é um estabelecimento com CNPJ de 14 posições.
- Para o **crédito**, é quem paga. Muitas vezes, a empresa inteira.
- Para **vendas**, é a pessoa que decide a compra, ou a rede que decide por vinte lojas.

O próprio CNPJ guarda duas dessas respostas. As 8 primeiras posições são a **raiz**, a mesma para a matriz e para todas as filiais. As 4 seguintes são a **ordem**, que separa um estabelecimento do outro. As 2 últimas conferem a digitação [@receitacnpj, perguntas 21 a 23]. Comparar as 14 posições responde "é o mesmo estabelecimento?". Comparar as 8 primeiras responde "é a mesma empresa?". São duas perguntas, e um programa que usa uma no lugar da outra erra com convicção.

Dois hábitos antigos deixaram de ser seguros. A primeira inscrição com letras, gerada em 31 de julho de 2026, foi de uma **filial**: 00.000.000/E08G-12. A raiz tem só números, e a ordem tem letras [@receitanoticia]. Quem deduz "é a segunda filial" pelo número da ordem já não deduz nada. E a Receita avisa que o sufixo 0001 indica a matriz no momento da inscrição, mas a associação não é permanente: uma filial pode virar a matriz [@receitacnpj, pergunta 25]. O dado "é matriz" precisa de um campo próprio, com data.

::: exemplo Quatro clientes ou um?
A Padaria Sol tem três lojas com a mesma raiz e uma quarta, franqueada, com outra. Todas usam a mesma marca e compram pelo mesmo WhatsApp. São **quatro** lugares de entrega, **quatro** estabelecimentos para a nota, **duas** empresas para o crédito e **uma** negociação para vendas. Nenhuma das contagens está errada. Errado é guardar só uma e pedir que ela responda às quatro perguntas.
:::

```svg alt="Quatro lojas da Padaria Sol vistas por quatro áreas: a entrega conta quatro, a nota conta quatro, o crédito conta duas e vendas conta uma" legenda="Cada linha são as mesmas quatro lojas. Um contorno em volta é o que aquela área chama de um cliente. Compare a linha do crédito com a de vendas."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="10" y="46" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">entrega</text><text x="384" y="47" font-size="20" fill="#6aaeff" text-anchor="end" font-weight="700">4</text><rect x="112" y="14" width="52" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="170" y="14" width="52" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="228" y="14" width="52" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="300" y="14" width="52" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><path d="M118 33l5-12h30l5 12z" fill="#fb8b8b"/><rect x="121" y="34" width="34" height="24" fill="#cbd5e1"/><rect x="134" y="41" width="9" height="17" fill="#0f1419"/><path d="M176 33l5-12h30l5 12z" fill="#fb8b8b"/><rect x="179" y="34" width="34" height="24" fill="#cbd5e1"/><rect x="192" y="41" width="9" height="17" fill="#0f1419"/><path d="M234 33l5-12h30l5 12z" fill="#fb8b8b"/><rect x="237" y="34" width="34" height="24" fill="#cbd5e1"/><rect x="250" y="41" width="9" height="17" fill="#0f1419"/><path d="M306 33l5-12h30l5 12z" fill="#c084fc"/><rect x="309" y="34" width="34" height="24" fill="#cbd5e1"/><rect x="322" y="41" width="9" height="17" fill="#0f1419"/><text x="10" y="112" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">nota</text><text x="384" y="113" font-size="20" fill="#34d399" text-anchor="end" font-weight="700">4</text><rect x="112" y="80" width="52" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><rect x="170" y="80" width="52" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><rect x="228" y="80" width="52" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><rect x="300" y="80" width="52" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M118 99l5-12h30l5 12z" fill="#fb8b8b"/><rect x="121" y="100" width="34" height="24" fill="#cbd5e1"/><rect x="134" y="107" width="9" height="17" fill="#0f1419"/><path d="M176 99l5-12h30l5 12z" fill="#fb8b8b"/><rect x="179" y="100" width="34" height="24" fill="#cbd5e1"/><rect x="192" y="107" width="9" height="17" fill="#0f1419"/><path d="M234 99l5-12h30l5 12z" fill="#fb8b8b"/><rect x="237" y="100" width="34" height="24" fill="#cbd5e1"/><rect x="250" y="107" width="9" height="17" fill="#0f1419"/><path d="M306 99l5-12h30l5 12z" fill="#c084fc"/><rect x="309" y="100" width="34" height="24" fill="#cbd5e1"/><rect x="322" y="107" width="9" height="17" fill="#0f1419"/><text x="10" y="178" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">crédito</text><text x="384" y="179" font-size="20" fill="#facc15" text-anchor="end" font-weight="700">2</text><rect x="112" y="146" width="168" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="300" y="146" width="52" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><path d="M118 165l5-12h30l5 12z" fill="#fb8b8b"/><rect x="121" y="166" width="34" height="24" fill="#cbd5e1"/><rect x="134" y="173" width="9" height="17" fill="#0f1419"/><path d="M176 165l5-12h30l5 12z" fill="#fb8b8b"/><rect x="179" y="166" width="34" height="24" fill="#cbd5e1"/><rect x="192" y="173" width="9" height="17" fill="#0f1419"/><path d="M234 165l5-12h30l5 12z" fill="#fb8b8b"/><rect x="237" y="166" width="34" height="24" fill="#cbd5e1"/><rect x="250" y="173" width="9" height="17" fill="#0f1419"/><path d="M306 165l5-12h30l5 12z" fill="#c084fc"/><rect x="309" y="166" width="34" height="24" fill="#cbd5e1"/><rect x="322" y="173" width="9" height="17" fill="#0f1419"/><text x="10" y="244" font-size="16" fill="#f472b6" text-anchor="start" font-weight="700">vendas</text><text x="384" y="245" font-size="20" fill="#f472b6" text-anchor="end" font-weight="700">1</text><rect x="112" y="212" width="240" height="52" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><path d="M118 231l5-12h30l5 12z" fill="#fb8b8b"/><rect x="121" y="232" width="34" height="24" fill="#cbd5e1"/><rect x="134" y="239" width="9" height="17" fill="#0f1419"/><path d="M176 231l5-12h30l5 12z" fill="#fb8b8b"/><rect x="179" y="232" width="34" height="24" fill="#cbd5e1"/><rect x="192" y="239" width="9" height="17" fill="#0f1419"/><path d="M234 231l5-12h30l5 12z" fill="#fb8b8b"/><rect x="237" y="232" width="34" height="24" fill="#cbd5e1"/><rect x="250" y="239" width="9" height="17" fill="#0f1419"/><path d="M306 231l5-12h30l5 12z" fill="#c084fc"/><rect x="309" y="232" width="34" height="24" fill="#cbd5e1"/><rect x="322" y="239" width="9" height="17" fill="#0f1419"/><text x="200" y="300" font-size="15" fill="#a9b7c6" text-anchor="middle">roxa: a franqueada, com outra raiz</text></svg>
```

Os produtos fizeram escolhas diferentes sobre isso. No S/4HANA, da SAP, há uma ficha de parceiro de negócio que pode ter vários papéis ao mesmo tempo, como cliente e fornecedor, vários endereços e relações com outros parceiros. No SAP ERP anterior, as fichas de cliente e de fornecedor da mesma empresa não tinham ligação entre si, e cada uma aceitava um só endereço [@saplearning2026]. Um contrato público da TOTVS para troca de mensagens segue outro caminho e descreve cliente e fornecedor em um formato só [@totvscliente]. Ao ligar dois sistemas, descubra primeiro o que cada um chama de *um* cliente.

## Do "livro da vida" à conta de probabilidade

A ideia tem mais de oitenta anos. Em 1946, Halbert Dunn imaginou que cada pessoa tem um livro da vida, com o nascimento na primeira página e a morte na última, espalhado em repartições diferentes. Ele deu nome ao trabalho de reunir as páginas: *record linkage*, relacionamento de registros. Para Dunn, o problema era de organização. Bastaria um número único por pessoa e um índice central [@binette2022, p. 11].

O número único quase nunca existe em todos os lugares. Em 1959, Howard Newcombe e colegas ligaram 34.138 registros de nascimento a 114.471 registros de casamento do Canadá, sem identificador, somando pequenas evidências: sobrenome parecido, iniciais, província, idade. A avaliação da época indicou 98,3% dos pares verdadeiros encontrados e 0,7% de ligações erradas [@binette2022, p. 12].

Dez anos depois, Ivan Fellegi e Alan Sunter deram a isso uma teoria. Para cada par de fichas há três respostas possíveis: ligar, não ligar ou dizer que a evidência é insuficiente. Eles definiram em que sentido uma regra é a melhor [@fellegi1969]. A terceira resposta costuma ser lida como fraqueza do método. É a contribuição mais útil dele para quem trabalha em empresa: **"não sei" é uma saída prevista, com fila e com dona**. Na Serra Clara, a dona se chama Neide.

## O que as aulas vizinhas já resolveram

Boa parte do assunto "quem manda" está em outras aulas, e aqui só a usamos.

- O que é mandar em um dado, e por que dois números iguais podem ser um só: [aula:fonteverdade].
- O que se perde quando os dois lados gravam: [aula:bidirecional].
- Conferir totais todo dia entre dois sistemas: [aula:reconciliar].
- Que documento mora em cada sistema: [aula:erpcrm].
- Ligar aparelhos e contas de uma **pessoa**, com consentimento: [aula:identidade] e [aula:lgpd].
- Como se calcula e se valida o CNPJ com letras: [aula:nfe].

Esta aula fica com o encontro das duas listas: decidir se é o mesmo cliente, guardar a decisão e dividir os campos sem que ninguém perca o que é seu.

# imagine
## As duas listas acertam na divisão e enganam no tamanho

O casamento acerta no principal: ninguém pergunta qual lista é a verdadeira. Pergunta-se quem responde por comida e quem responde por mesa.

Ele engana em quatro pontos.

**A festa tem 120 convidados; o cadastro tem 40 mil.** Alguém percebe que Beth é Elizabeth porque conhece Beth. Em um cadastro, ninguém conhece todo mundo. O que era memória precisa virar regra.

**Convidado repetido custa um prato; cliente repetido custa um limite.** E o erro contrário, tomar duas Elizabeths por uma, sai mais caro: uma delas fica sem lugar. Os dois erros existem na festa e no cadastro, e nunca pesam o mesmo.

**As listas da festa são jogadas fora no domingo.** O cadastro continua vivo. Elizabeth muda de telefone, a padaria muda de dono, uma loja vira duas. A decisão "são a mesma" tem validade.

**Beth não perde nada quando descobrem que ela é uma só.** No cadastro, alguém pode perder. Se duas pessoas de vendas atendem as duas fichas, juntar as fichas tira o cliente de uma delas. A analogia esconde essa briga inteira, e a parte "Quebre de propósito" volta a ela.

# preveja
## "Nome e data de nascimento já dá para confiar"

A aposta mais comum é somar dois campos fracos e chamar de forte. Existe um caso medido, em escala de país.

Sharad Goel e colegas examinaram os registros de voto da eleição presidencial dos Estados Unidos de 2012. Cerca de três milhões de **pares** de votos tinham o mesmo nome, o mesmo sobrenome e a mesma data de nascimento. Quantos eram a mesma pessoa votando duas vezes? Pela estimativa dos autores, em 97% dos casos eram duas pessoas diferentes [@goel2020, p. 456 e 457]. Os outros 3% ainda podem ser, em boa parte, erro de anotação.

Como pode? Porque o número de pares cresce com o quadrado do número de fichas. Uma coincidência raríssima, multiplicada por trilhões de pares, acontece milhões de vezes.

O mesmo estudo traz o reverso. Quando os autores olharam pares de **inscrições**, e não de votos, com os mesmos três campos, de 70% a 75% eram da mesma pessoa [@goel2020, p. 466]. Gente que mudou de estado e deixou a inscrição velha para trás. Os campos são idênticos nos dois casos, e a chance muda de quase nada para quase três quartos. A diferença está na pergunta: ter duas inscrições é comum, votar duas vezes é raro.

Guarde isso, que vale para qualquer cadastro: **a força de uma coincidência depende de quão comum é a duplicata naquele lugar**. Dois "Padaria Sol" na mesma rua, depois de uma importação malfeita, devem ser a mesma. Dois "Padaria Sol" em estados diferentes, em um cadastro limpo, devem ser duas.

## "Nomes comuns são exceção"

No Rio de Janeiro, em 1998, Cláudia Coeli e Kenneth de Camargo estudaram a base de óbitos do município, com 59.065 registros. Silva era o último nome de 11,94% das pessoas. Os três últimos nomes mais comuns somavam cerca de 22%. Em uma base canadense que eles citam para comparar, os três primeiros somavam 1,4% [@coeli2002, p. 191 e 194]. Uma regra calibrada em um país erra em outro.

O programa usa as dez linhas mais frequentes das tabelas do artigo, para homens, e calcula quantos pares de fichas teriam primeiro e último nomes iguais por puro acaso.

```python rodar
primeiro = {
    "José": 8.73,
    "Antônio": 4.43,
    "João": 3.24,
    "Jorge": 2.50,
    "Luiz": 2.36,
    "Manoel": 2.27,
    "Carlos": 2.10,
    "Paulo": 2.01,
    "Francisco": 1.78,
    "Sebastião": 1.46,
}
ultimo = {
    "Silva": 11.94,
    "Santos": 5.99,
    "Oliveira": 3.86,
    "Souza": 3.62,
    "Costa": 1.94,
    "Pereira": 1.62,
    "Ferreira": 1.59,
    "Lima": 1.56,
    "Nascimento": 1.30,
    "Carvalho": 1.16,
}


def coincide(tabela):
    return sum((p / 100) ** 2 for p in tabela.values())


p = coincide(primeiro) * coincide(ultimo)
print(f"mesmo primeiro nome: {coincide(primeiro):.4f}")
print(f"mesmo último nome:   {coincide(ultimo):.4f}")
for n in (1_000, 10_000, 100_000):
    pares = n * (n - 1) // 2
    print(f"{n:7} fichas: {pares * p:9.0f} pares por acaso")
```

A conta supõe que primeiro e último nome são independentes e ignora todos os nomes fora das dez linhas. Dentro dessas suposições, com mil fichas já se esperam uns 150 pares iguais por acaso. Com cem mil, um milhão e meio. Multiplicar as fichas por dez multiplica as coincidências por cem.

Os dados são de pessoas. Para empresas, a troca é inferência desta aula, e ela é desconfortável: "Mercado São José", "Auto Peças Central" e "Padaria Sol" são o João da Silva do comércio.

## "Se o CNPJ é igual, acabou"

Quase. O CNPJ é o melhor campo que existe para empresa no Brasil, e ainda falha por caminhos que não são de cálculo:

- alguém usou o CNPJ da matriz para cadastrar a filial, porque era o que tinha à mão;
- alguém usou um CNPJ qualquer porque o campo era obrigatório;
- a empresa foi vendida, e a mesma marca continua no mesmo endereço com outro número;
- a ficha é de uma pessoa, de uma empresa de fora ou de um contato que ainda não comprou.

A primeira passada disse que o CNPJ identifica e o nome descreve. Complete assim: ele identifica **o que foi digitado**. Um campo obrigatório, em uma tela apressada, coleta números válidos e errados.

## "Duplicata é só bagunça"

A quarta previsão é a que atrasa todos os projetos: ficha repetida é feia, e o sistema funciona assim mesmo. Siga o dinheiro de uma só.

A Padaria Sol tem limite de 5 mil. A segunda ficha nasceu com 4 mil. O ERP confere o limite **por ficha**, e não por empresa. A dona pode dever 9 mil sem que nenhum aviso toque, e Edmilson acredita que o risco máximo é 5. Se as 38 duplicatas tiverem, em média, 4 mil na ficha extra, a empresa aceitou 152 mil de risco que ninguém aprovou. Os números são inventados; a multiplicação vale para os seus.

O mesmo desdobramento aparece em outros lugares. O desconto por volume não chega, porque as compras estão divididas. A cobrança liga para quem já pagou na outra ficha. O relatório de "clientes que pararam de comprar" acusa uma loja que compra toda semana com o outro código. Nenhum desses sintomas traz a palavra "duplicata". Eles chegam como reclamação de risco, de preço, de cobrança e de relatório, a quatro pessoas diferentes.

::: exemplo Antes de seguir, aposte
O ERP da Serra Clara tem 8 mil clientes. O CRM tem 11 mil. Neide encontrou 38 CNPJs que aparecem em mais de uma ficha do ERP. Aposte: quantas dessas 38 duplicatas nasceram de engano de digitação? Quantas de alguém que **sabia** que a ficha existia? Anote os dois números. A resposta do caso está em "Quebre de propósito".
:::

# rodar
## Quando falta o CNPJ, as evidências se somam

Das 11 mil fichas do CRM, muitas ainda não têm CNPJ. O contato ligou, pediu preço e não comprou. Para essas, a pergunta "é o mesmo cliente?" não tem resposta de sim ou não. Tem grau.

O método de Fellegi e Sunter usa duas perguntas por campo. Se as fichas **são** da mesma empresa, com que chance este campo concorda? Chame de $m$. Se são de empresas **diferentes**, com que chance ele concorda mesmo assim? Chame de $u$. O peso do campo é a razão entre as duas [@binette2022, p. 14]. Um nome comum tem $u$ alto e pesa pouco. Um telefone quase nunca coincide entre empresas diferentes, e pesa muito.

Depois se multiplica, e se corrige pela chance de saída: antes de olhar qualquer campo, quantos pares naquele grupo são duplicata? É o que faltava na conta dos votos.

```python rodar
from math import log2

# m: chance de concordar se é a mesma empresa
# u: chance de concordar se são empresas diferentes
campos = {"nome": (0.80, 0.02), "rua": (0.70, 0.01), "telefone": (0.60, 0.0005)}
ANTES = 1 / 500


def chance(concorda):
    razao = ANTES / (1 - ANTES)
    for campo, (m, u) in campos.items():
        razao *= m / u if concorda[campo] else (1 - m) / (1 - u)
    return razao / (1 + razao)


for campo, (m, u) in campos.items():
    print(f"{campo:8} concorda {log2(m / u):+5.1f} | discorda {log2((1 - m) / (1 - u)):+5.1f}")
JUNTAR_ERRADO, DEIXAR_DUPLA, REVISAR = 2000, 200, 5
for marcas in ("100", "110", "101", "111", "000"):
    concorda = dict(zip(campos, (c == "1" for c in marcas)))
    p = chance(concorda)
    custos = {"juntar": (1 - p) * JUNTAR_ERRADO, "separar": p * DEIXAR_DUPLA, "revisar": REVISAR}
    print(marcas, f"{p:7.2%}", min(custos, key=custos.get))
```

Os valores de $m$, $u$, custos e chance de saída são inventados. Cada linha com três marcas é um padrão: `110` quer dizer que nome e rua concordam e o telefone não. O peso aparece em base 2: cada ponto a mais dobra a razão a favor.

Compare `100` com `110`. Só o nome igual dá menos de 1% de chance. Nome e rua iguais dão 69%. Nenhum dos dois campos decide sozinho, e juntos ainda não decidem. É aí que entra Neide.

::: limite O que a conta supõe
Ela multiplica os campos como se fossem independentes, dado que as fichas são ou não da mesma empresa. Endereço e telefone de uma loja mudam **juntos** quando ela se muda, e a conta trata os dois desencontros como duas provas. A revisão de Binette e Steorts lista essa suposição entre as que não se espera que valham na prática [@binette2022, p. 17]. Trate o resultado como uma nota para ordenar a fila, e não como probabilidade para pôr em relatório.
:::

## Por que existem três respostas, e onde ficam as fronteiras

De onde veio o "revisar" do programa? De um cálculo de custo, com três valores que só o negócio conhece.

::: teorema As duas fronteiras
Seja $p$ a chance de as fichas serem da mesma empresa. Juntar errado custa $E$. Deixar duplicado custa $D$. Pedir que alguém revise custa $R$ e sempre acerta. A escolha de menor custo médio é:

- separar, se $p \le R/D$;
- juntar, se $p \ge 1 - R/E$;
- revisar, entre as duas,

desde que $R/D + R/E < 1$. Se a soma for 1 ou mais, revisar nunca é a melhor escolha.
:::

::: demonstracao
Juntar só custa quando as empresas são diferentes, então o custo médio é $(1-p)\,E$. Separar só custa quando são a mesma: $p\,D$. Revisar custa $R$ sempre. Revisar é melhor que separar quando $R < p\,D$, ou $p > R/D$. É melhor que juntar quando $R < (1-p)\,E$, ou $p < 1 - R/E$. As duas coisas ao mesmo tempo só acontecem se $R/D < 1 - R/E$, que é a condição do enunciado. Abaixo da primeira fronteira, separar custa no máximo $R$, e juntar custa mais que $R$, porque ali $p$ também está abaixo da segunda. Acima da segunda, o argumento é o mesmo com os papéis trocados. Se a condição falha, em todo $p$ uma das outras duas custa no máximo $R$.
:::

No programa, $E = 2000$, $D = 200$ e $R = 5$. As fronteiras são 2,5% e 99,75%. A faixa de revisão é larga, e não é simétrica: exige-se muito mais certeza para juntar do que para separar, porque juntar errado custa dez vezes mais.

O teorema é uma versão, com prova desta aula, de uma ideia de Benjamin Tepping, de 1968, que a revisão de Binette e Steorts descreve: escolher a ação de menor custo esperado leva a limites sobre a mesma razão de evidências [@binette2022, p. 15 e 16].

Ele muda a reunião. Em vez de discutir "que porcentagem de parecido é bom", as áreas discutem três perguntas que sabem responder: quanto custa um pedido na conta da padaria errada? Quanto custa um limite em dobro? Quanto custa uma hora de Neide?

```svg alt="Uma régua de 0 a 100 por cento de chance de ser a mesma empresa, com três faixas: separar até 2,5, revisar até 99,75 e juntar no fim" legenda="Ande da esquerda para a direita. A faixa do meio é a fila de Neide. A última é estreita porque juntar errado custa dez vezes mais. As larguras das pontas foram aumentadas para caber no desenho."
<svg viewBox="0 0 400 204" font-family="system-ui"><rect width="400" height="204" fill="#0f1419"/><rect x="20" y="70" width="70" height="54" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="92" y="70" width="226" height="54" rx="4" fill="#3a3213" stroke="#facc15" stroke-width="2"/><rect x="320" y="70" width="60" height="54" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="55" y="103" font-size="15" fill="#e6edf3" text-anchor="middle">separar</text><text x="205" y="95" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">revisar</text><text x="205" y="115" font-size="15" fill="#a9b7c6" text-anchor="middle">a fila de Neide</text><text x="350" y="103" font-size="15" fill="#e6edf3" text-anchor="middle">juntar</text><text x="91" y="54" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">2,5%</text><text x="319" y="54" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">99,75%</text><path d="M91 60V132M319 60V132" stroke="#e6edf3" stroke-width="2.5"/><text x="20" y="160" font-size="15" fill="#a9b7c6" text-anchor="start">0%</text><text x="380" y="160" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="200" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">chance de ser a mesma empresa</text><text x="20" y="188" font-size="15" fill="#6aaeff" text-anchor="start">deixar em dobro: 200</text><text x="380" y="188" font-size="15" fill="#34d399" text-anchor="end">juntar errado: 2.000</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M20 138H380"/></circle></svg>
```

## A fila também tem um custo que cresce

O $R$ do teorema não é um número parado. Neide revisa 40 casos por dia. Se a regra manda 60 por dia para ela, a fila cresce 20 por dia, e em um mês há 400 casos esperando. Durante a espera, cada um continua duplicado e cobra um pedaço de $D$.

Quando a fila não cabe, há três saídas. **Alargar as pontas** aceita mais erro. **Trazer um campo melhor**, como pedir o CNPJ no primeiro orçamento, estreita a faixa do meio sem aceitar erro. **Ordenar por valor** atende primeiro os casos que têm pedido aberto. A segunda é a mais barata, e quase sempre a última a ser proposta, porque depende de vendas.

Há um caminho que aproveita melhor o que ela responde. Diego de Araújo, em dissertação na Universidade Federal de Campina Grande, combinou vários algoritmos de casamento e pediu a uma pessoa que julgasse só pares escolhidos entre aqueles em que eles discordavam. O trabalho manual caiu muito, e o resultado ficou próximo ao da melhor abordagem conhecida, sem a superar [@araujo2019, p. 64]. Para a Serra Clara, a ideia serve sem o algoritmo: onde duas regras simples concordam, siga; onde discordam, pergunte.

## Limpar sem fechar a torneira

A primeira passada previu 30 dias úteis para revisar os 1.200 casos do começo. A conta vale para um estoque parado. O estoque não para: enquanto Neide limpa, a tela continua deixando criar.

Chame de $c$ quantas duplicatas nascem por dia e de $f$ quantas ela resolve. O estoque de 1.200 cai $f - c$ por dia. Se nascem 10 por dia e ela resolve 40, são 40 dias úteis, e não 30. Se nascem 30, são 120. Se nascem 40, ela trabalha para sempre e a fila não muda.

E depois que o estoque acaba? Se ninguém mexeu na tela, continuam nascendo 10 por dia, e o "projeto de limpeza" vira um emprego. Por isso a ordem importa: **feche a torneira antes de esvaziar o tanque**. Uma semana gasta em impedir a criação com CNPJ repetido rende mais do que um mês de revisão, e quase nunca é a parte que recebe verba, porque não produz um número para comemorar.

## Comparar tudo com tudo não cabe no dia

Falta uma conta de tamanho. São 8 mil fichas no ERP e 11 mil no CRM: 88 milhões de pares. O remédio é antigo e se chama **blocagem**: só comparar fichas que têm algo em comum, como a mesma cidade ou o mesmo começo de nome.

O risco é a ficha certa cair no grupo errado e nunca ser comparada. Coeli e Camargo mediram isso com 531 internações que tinham par conhecido entre 59.065 óbitos. Sem blocos, seriam 31 milhões de pares. A chave mais exigente, com som do primeiro nome, som do último nome e sexo, formou 12.753 pares e **perdeu 10,9%** dos verdadeiros. Cinco passadas em sequência, cada uma com outra chave sobre o que tinha sobrado, formaram 72.840 pares e não perderam nenhum [@coeli2002, p. 192 e 193].

A lição é boa e barata. Não procure a chave perfeita. Use várias chaves imperfeitas que falham por motivos diferentes: raiz do CNPJ, telefone, CEP com número. Quem escapa de uma cai na outra. A avaliação usou uma base pequena de um hospital, e os autores avisam que a melhor sequência depende dos dados de cada lugar [@coeli2002, p. 195].

Programas mais novos trocaram os blocos por busca indexada. Um deles nasceu no centro de dados da Fiocruz na Bahia. No teste publicado, com registros brasileiros de nascimento e óbito, encontrou 99,87% dos pares verdadeiros, e 99,93% das ligações que fez estavam certas. No estudo de caso do mesmo artigo, em condições mais difíceis, a sensibilidade ficou em 92,5% [@barbosa2020, p. 1]. Quando um fornecedor mostrar o primeiro número, peça o segundo.

# linhas
## Linha 1: "quem manda" são quatro verbos, e a tabela tem um

O dicionário `dono` diz qual sistema fornece o valor. Quando duas pessoas discutem sobre um campo, quase sempre estão falando de verbos diferentes: quem **cria**, quem **altera**, quem **vê** e quem **decide** quando há dúvida. Preencha os quatro.

| Campo | Cria | Altera | Vê | Decide na dúvida |
|---|---|---|---|---|
| CNPJ | quem abre a ficha | Neide, com documento | todos | Neide |
| Razão social | vem do registro oficial | Neide | todos | Neide |
| Limite de crédito | Edmilson | Edmilson | Rita, sem editar | Edmilson |
| Telefone e contato | Rita | Rita | Edmilson | Rita |
| Endereço de entrega | Rita | Rita | expedição | expedição |
| Situação (ativo, bloqueado) | Edmilson | Edmilson | todos | Edmilson, com vendas ouvida |

Olhe a quinta linha. Quem altera o endereço é Rita, e quem decide na dúvida é a expedição, porque é o caminhão que volta. Se a tabela tivesse uma coluna só, essa diferença viraria uma briga por mês.

A última linha tem outro truque. "Bloqueado" parece um campo. São dois: bloqueado porque deve, e bloqueado porque fechou. O primeiro é do financeiro, muda toda semana e volta atrás. O segundo é um fato sobre a empresa. **Dois donos brigando por um campo é sinal de que ali moram dois campos.** Antes de escolher o vencedor, tente separar.

Os fornecedores não concordam sobre o ponto de partida. A documentação da Microsoft para ligar os seus produtos de vendas e de finanças promete a flexibilidade de manter o cliente em qualquer das aplicações, com integração nos bastidores [@msclientes]. A aula defende o contrário, com um dono por campo. As duas posições podem ser certas em lugares diferentes. Uma sincronização pronta, de um mesmo fornecedor, resolve o transporte. Ela não resolve quem responde quando o limite aparece alterado, e essa página não trata disso. Se você comprar a primeira, escreva a tabela assim mesmo.

## O campo cabe dos dois lados?

O contrato público da TOTVS para cliente e fornecedor traz, em cada campo, a tabela e o tamanho em cada linha de produto. O nome da entidade tem 40 posições em uma e 60 em outra; o nome reduzido, 20 e 12 [@totvscliente]. O contrato avisa em silêncio: um nome de 55 posições viaja de um produto para o outro e chega cortado.

Se depois ele voltar, o corte substitui o original. É a tradução que perde um pedaço, de [aula:bidirecional], em versão de cadastro. A defesa é a mesma: o lado que corta não devolve. E é mais um motivo para não casar por nome: "Comércio de Pães e Massas Nossa Senhora" não é igual a "Comércio de Pães e Massas Nossa Senhora das Graças Ltda".

## Linhas 5 e 6: padronizar não é validar

A função `limpo` deixa letras e números e passa tudo para maiúsculas. Isso torna comparável o que foi digitado de jeitos diferentes. Não garante que exista uma empresa ali: `limpo("teste")` devolve `TESTE`, e duas fichas com `TESTE` casam.

As letras criaram um engano novo. Antes de julho de 2026, uma letra O no lugar de um zero era um erro visível: letra não podia. Agora pode, e só os dígitos do fim denunciam. Felizmente, eles denunciam bem. No cálculo oficial, cada posição vale o código do caractere menos 48, e isso é multiplicado por um peso de 2 a 9 [@receitacnpj, pergunta 14]. O O vale 31 e o zero vale 0. A troca muda a soma em 31 vezes o peso, que nunca é múltiplo de 11, porque 11 é primo e não divide 31 nem número de 2 a 9. O resto da conta muda sempre, e quase sempre muda o dígito. Então a ordem é: padronizar, **conferir os dígitos**, e só depois comparar. [aula:nfe] faz a conta inteira.

## Quem dorme no CRM ainda não é cliente do ERP

O CRM guarda gente que pediu preço. O ERP guarda gente que compra. Levar todo contato para o ERP parece capricho de integração completa, e enche o cadastro de fichas sem CNPJ, sem endereço conferido e sem dono interessado.

A pergunta útil é **em que acontecimento a ficha atravessa**. Na Serra Clara, é o primeiro pedido. Antes dele, o contato mora só no CRM e pode ser incompleto à vontade. No pedido, três coisas precisam existir: CNPJ com os dígitos conferidos, endereço de entrega e quem paga. A exigência aparece quando a pessoa tem motivo para responder, e não na primeira conversa.

Falta um cuidado com o relógio. Rita fecha o pedido da segunda loja no mesmo minuto em que Valdir fecha o da primeira. Os dois programas perguntam ao ERP "existe?", os dois ouvem "não", e os dois criam. Perguntar antes não protege. Quem protege é o ERP, com uma regra de **CNPJ único** na própria base: o segundo pedido de criação é recusado, e o programa trata a recusa como "então já existe, vou ligar". Se o produto não deixa criar essa regra, faça todas as criações passarem por uma fila só. [aula:casoerpcrm] monta essa passagem inteira.

## Linha 8: casar é um momento, e a ligação é uma memória

O `if` da primeira passada compara os CNPJs toda vez. Funciona até o dia em que o CNPJ muda: a padaria troca de dono, o contador corrige um cadastro. O par que era certo ontem deixa de casar hoje, e o programa cria um cliente novo.

A tabela de ligação guarda a decisão, com quatro coisas a mais do que o par: desde quando, até quando, com que prova e quem decidiu. O programa mostra dois usos.

```sql rodar
create table ligacao(crm text, erp text, desde date, ate date,
  prova text, quem text);
insert into ligacao values
 ('C-10', 'E-771', '2026-02-01', null, 'CNPJ igual', 'programa'),
 ('C-11', 'E-802', '2026-02-01', '2026-09-14', 'nome e rua', 'Neide'),
 ('C-11', 'E-771', '2026-09-14', null, 'contrato social', 'Neide'),
 ('C-12', 'E-815', '2026-03-09', null, 'CNPJ igual', 'programa'),
 ('C-12', 'E-816', '2026-05-20', null, 'CNPJ igual', 'programa');
select crm, count(*) as fichas_no_erp,
  string_agg(erp, ' e ' order by erp) as quais,
  case when count(*) > 1 then 'parar' else 'seguir' end as acao
from ligacao where ate is null
group by crm order by crm;
select erp as em_agosto from ligacao
where crm = 'C-11' and desde <= '2026-08-01'
  and (ate is null or ate > '2026-08-01');
```

A primeira consulta acha C-12, ligado a duas fichas do ERP. É o "parar e chamar uma pessoa" da primeira passada, agora feito sobre a base inteira. Rode-a toda manhã, antes de abrir o expediente.

A segunda responde a uma pergunta que sempre chega: *em agosto, para qual ficha íamos quando o pedido era deste cliente?* C-11 foi ligado por nome e rua, e estava errado. Neide corrigiu em setembro. A ligação velha **não foi apagada**, foi encerrada. Sem ela, ninguém explicaria os pedidos de agosto que estão na conta da outra padaria, nem saberia quais mover.

Repare na coluna da prova. "Nome e rua" e "contrato social" são forças diferentes. Quando aparecer a próxima dúvida, dá para reler só as ligações fracas.

## Empresas mudam de vida, e a ligação precisa saber contar

Uma pessoa mantém a identidade ao se mudar. Uma empresa pode deixar de ser a mesma sem mudar de endereço. Os casos que mais confundem um cadastro são poucos, e vale decidir cada um antes que aconteça.

| O que aconteceu | O que fazer com as fichas | O erro comum |
|---|---|---|
| Mudou de nome, mesmo CNPJ | mesma ficha, nome novo com data | criar outra |
| Mudou de endereço | mesma ficha, endereço novo; o velho continua nas notas antigas | trocar o endereço de notas já emitidas |
| Abriu filial | ficha nova, ligada ao mesmo pagador | usar o CNPJ da matriz |
| Foi vendida, e o CNPJ continua | mesma ficha; **o crédito volta para análise** | manter o limite de quem saiu |
| Outra empresa assumiu o ponto, com CNPJ novo | ficha nova, com a anotação "sucede a" | juntar, e somar a dívida de uma na outra |
| Duas empresas viraram uma | uma continua, a outra é encerrada com data e apontada para ela | apagar a que acabou |

A quinta linha merece atenção. "Sucede a" não quer dizer "é a mesma". A padaria nova, no mesmo balcão, com o mesmo forno, pode não dever nada do que a anterior devia. Se deve ou não é pergunta jurídica, e a resposta muda conforme o negócio foi feito. O cadastro guarda os dois fatos e a relação entre eles. Quem interpreta é outra pessoa.

## Linhas 9 a 11: juntar três fichas, em qualquer ordem

Com duas fichas e um dono por campo, juntar é escolher. Com três ou mais, aparece uma pergunta nova: o resultado depende da ordem em que chegaram?

O programa junta as mesmas três fichas de limite nas seis ordens possíveis, com duas regras.

```python rodar
from itertools import permutations

fichas = [("2026-03-01", 5000), ("2026-08-10", 9000), ("2026-05-20", 7000)]


def mais_recente(a, b):
    return max(a, b)


def media(a, b):
    return (max(a[0], b[0]), (a[1] + b[1]) / 2)


def resultados(regra):
    finais = set()
    for a, b, c in permutations(fichas):
        finais.add(regra(regra(a, b), c)[1])
    return sorted(finais)


print("mais recente:", resultados(mais_recente))
print("média:       ", resultados(media))
```

"Fica o mais recente" dá sempre o mesmo valor. "Fica a média" dá três, conforme a ordem. Ninguém escreveu 6.500 em lugar nenhum. A culpa não é da média das três, que seria uma só. É de fazer a média **de duas em duas**, que é como as fichas chegam.

A pesquisa tem nome para as propriedades que evitam isso. Um grupo de Stanford tratou a comparação e a junção como caixas fechadas e listou o que elas precisam cumprir para o resultado não depender da ordem. Uma revisão recente resume as quatro propriedades e avisa: se a junção não for associativa, fica difícil interpretar a ficha final, porque ela depende da ordem em que as fichas se juntaram [@christophides2020, p. 14].

::: teorema A ordem não importa
Chame de $a \oplus b$ o resultado de juntar os valores $a$ e $b$. Se, para quaisquer valores,

$$ a \oplus a = a, \qquad a \oplus b = b \oplus a, \qquad (a \oplus b) \oplus c = a \oplus (b \oplus c), $$

então juntar um conjunto de fichas dá sempre o mesmo valor, em qualquer ordem, mesmo que alguma ficha chegue repetida.
:::

::: demonstracao
Pela terceira igualdade, os parênteses podem ir a qualquer lugar sem mudar o resultado, então a junção de uma sequência depende só da sequência. Pela segunda, dois vizinhos podem trocar de lugar, e trocas entre vizinhos produzem qualquer ordem. Ponha então as fichas repetidas lado a lado; pela primeira, cada bloco de iguais vale um só. Sobra a junção dos valores distintos, em uma ordem que não importa.
:::

"O maior", "o mais recente, com desempate fixo" e "a união das listas" cumprem as três. "A média", "o último que chegou" e "o primeiro que não está vazio" não cumprem: a primeira falha na associação, e as outras duas, na troca. Uma mensagem repetida, uma fila fora de ordem, e o cadastro muda sem que nada tenha mudado no mundo.

Cumprir as três é condição para ser **estável**, e não para ser **certo**. "O maior limite" é estável, e Edmilson não vai gostar.

## Linhas 12 e 13: parar também é uma resposta que se propaga

Suponha que o programa case fichas parecidas de duas em duas: A com B, B com C. Se A é B e B é C, então A é C. A lógica está certa, e o resultado pode ser um absurdo.

```python rodar
nomes = ["Padaria Sol", "Padaria Sola", "Padaria Solar", "Padaria Polar", "Padaria Popular"]


def distancia(a, b):
    antes = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        agora = [i]
        for j, y in enumerate(b, 1):
            agora.append(min(antes[j] + 1, agora[-1] + 1, antes[j - 1] + (x != y)))
        antes = agora
    return antes[-1]


for a, b in zip(nomes, nomes[1:]):
    print(f"{a} ~ {b}: {distancia(a, b)}")
print("pontas:", distancia(nomes[0], nomes[-1]))
```

O número é a distância de edição: quantas letras é preciso trocar, pôr ou tirar. Cada passo é pequeno. Com um limite de duas trocas, os cinco nomes caem em um grupo só, e Padaria Sol vira Padaria Popular.

O nome técnico é fecho transitivo, e a revisão citada há pouco é direta: a técnica encontra mais pares verdadeiros, é muito sensível a ruído, e nos experimentos que os autores resumem teve o pior acerto entre as formas de agrupar [@christophides2020, p. 19 e 20]. A saída prática é olhar o **grupo** antes de aceitá-lo. Três perguntas cobrem quase tudo: o grupo tem mais fichas do que o normal? As duas fichas mais distantes ainda se parecem? Há dois CNPJs de raiz diferente dentro dele? Um sim manda o grupo inteiro para Neide, e não só o último par.

```svg alt="Cinco nomes em corrente, de Padaria Sol a Padaria Popular, com uma ou duas letras de diferença entre vizinhos; uma linha direta entre as pontas marca cinco" legenda="Siga a corrente pela esquerda: cada salto é pequeno. Depois olhe a linha da direita, que compara as pontas."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="120" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">vizinhos</text><text x="330" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">pontas</text><rect x="40" y="36" width="150" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="115" y="59" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Sol</text><path d="M115 70v22" stroke="#a9b7c6" stroke-width="3"/><text x="136" y="87" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">1</text><rect x="40" y="92" width="150" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="115" y="115" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Sola</text><path d="M115 126v22" stroke="#a9b7c6" stroke-width="3"/><text x="136" y="143" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">1</text><rect x="40" y="148" width="150" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="115" y="171" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Solar</text><path d="M115 182v22" stroke="#a9b7c6" stroke-width="3"/><text x="136" y="199" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">1</text><rect x="40" y="204" width="150" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="115" y="227" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Polar</text><path d="M115 238v22" stroke="#a9b7c6" stroke-width="3"/><text x="136" y="255" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">2</text><rect x="40" y="260" width="150" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="115" y="283" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Popular</text><path d="M190 53H300V277H190" fill="none" stroke="#fb8b8b" stroke-width="4"/><text x="330" y="172" font-size="30" fill="#fb8b8b" text-anchor="middle" font-weight="700">5</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M190 53H300V277H190"/></circle></svg>
```

# quebre
## 8.185 pessoas com o nome errado

O erro da primeira passada ligou uma padaria à conta de outra. O mesmo desenho, em escala, chegou à Suprema Corte dos Estados Unidos.

A partir de 2002, uma das três grandes empresas de informação de crédito do país vendeu um aviso adicional. O programa comparava o nome do consumidor com uma lista do governo de pessoas suspeitas de terrorismo, tráfico e outros crimes graves. Se o primeiro e o último nome coincidiam, o relatório saía com um alerta de "possível correspondência". **Nenhum outro dado era comparado** [@scotus2021, p. 4 do voto]. Nem a data de nascimento.

O tribunal descreveu o resultado sem espanto: muitos falsos positivos, milhares de pessoas cumpridoras da lei que dividem o nome com alguém da lista [@scotus2021, p. 4 do voto]. Uma delas estava comprando um carro com a família quando o vendedor leu o alerta.

O processo reuniu 8.185 pessoas. A decisão, de 2021, tratou de quem tinha direito de pedir indenização na justiça federal. Ficaram as 1.853 cujo relatório tinha sido enviado a terceiros. As outras 6.332 tinham o mesmo alerta em sua ficha, guardado dentro da empresa, e o tribunal entendeu que, sem divulgação, o dano concreto não estava demonstrado [@scotus2021, p. 1 a 3 da ementa]. Foram cinco votos a quatro.

::: limite O que levar desse caso
É direito americano, sobre quem pode processar. Não diz que a comparação só por nome é aceitável enquanto ninguém vê, e nada garante que um tribunal brasileiro decidiria assim. Para o desenho, fica uma observação: o estrago cresceu quando a ligação errada **saiu** do sistema em que nasceu. Uma ligação duvidosa pode existir em uma fila de revisão. O perigo é publicá-la como fato.
:::

Repare também na expressão "possível correspondência". A empresa tinha a terceira resposta de Fellegi e Sunter, o "não sei". Ela a imprimiu no relatório e mandou para quem ia decidir a venda. "Não sei" precisa de uma pessoa que resolva **antes**, com dados melhores. Mandado adiante, vira acusação.

## O erro contrário: exigir que tudo seja igual

Depois de um caso desses, a tentação é ir para o outro extremo: só casa quando todos os campos são idênticos. Também há história sobre isso.

A revisão de Binette e Steorts conta o caso do estado da Geórgia, nos Estados Unidos. Uma lei exigia correspondência exata entre a inscrição de eleitor e os registros de outros órgãos. Um erro de digitação, um nome escrito de outro jeito ou um registro desatualizado podiam deixar a inscrição em suspenso. A revisão relaciona à regra cerca de 670 mil inscrições canceladas em 2017 e cita um estudo segundo o qual a lei pesava mais sobre eleitores não brancos [@binette2022, p. 4]. É a leitura dos autores sobre um tema em disputa judicial; não abrimos as fontes que eles citam.

O mecanismo interessa a qualquer cadastro. Uma regra rígida não erra por igual. Ela erra mais com quem tem nome que o sistema não sabe escrever, com quem mudou de nome, com quem mora em endereço sem número. No cadastro da Serra Clara, é a padaria do assentamento, sem CEP próprio. É a cliente registrada com o sobrenome de solteira.

Antes de apertar a regra, separe os recusados e olhe quem são. Se um grupo aparece mais do que aparece na clientela, o problema é da regra.

## Quando "vale a mais recente" apaga a ficha viva

A arquitetura da primeira passada recusou a regra "vale a mudança mais recente", porque o limite passaria de 5.000 para 9.000. Há um segundo defeito, e ele foi medido.

O estudo sobre votos examinou uma regra de limpeza usada nos Estados Unidos: achou duas inscrições com o mesmo nome e a mesma data de nascimento, cancele a **mais antiga**. Parece sensato. Em 2012, entre as duplicatas confirmadas por um número de documento, a inscrição mais antiga tinha sido usada para votar, sozinha, em 2.542 casos. Os votos duplos eram 7 [@goel2020, p. 466 e 467]. Os autores concluem que a regra atrapalharia mais de 300 votos legítimos para cada voto duplo evitado.

Por que a mais antiga estava viva? Entre outros motivos, porque os estados preenchiam a data com sentidos diferentes: uns guardavam o dia da inscrição, outros o da última mudança. E porque gente vai embora e volta [@goel2020, p. 466 e 467].

Leve para o cadastro as duas lições. **A data de alteração diz quando alguém mexeu, e não quem está certo.** Uma importação de sábado à noite deixa 8 mil fichas "mais recentes". E, antes de encerrar uma ficha duplicada, pergunte qual está **em uso**: qual tem pedido aberto, nota do mês, título a receber. A ficha feia, de 2014, com o endereço velho, pode ser a que sustenta tudo.

## Juntar leva um segundo, e separar pode ser impossível

Se a ficha juntada guarda um só telefone dos dois que havia, o outro sumiu. Nenhum programa o traz de volta a partir do que sobrou: duas histórias diferentes chegaram ao mesmo resultado. E os pedidos feitos depois da junção não dizem de qual das duas padarias eram.

O remédio é não destruir. Mantenha as fichas originais, crie um número de grupo e aponte as fichas para ele. "Juntar" passa a ser escrever um ponteiro. "Separar" passa a ser encerrá-lo. É o que a tabela de ligação já faz.

Nem todo produto permite isso. Alguns oferecem uma função de unir que apaga ou desativa uma das fichas. Antes de usar, faça o teste de cinco minutos em um ambiente de ensaio: junte duas fichas inventadas, com pedido e contato, e tente voltar. O que não voltar, copie antes.

## A padaria que era de duas pessoas

Agora a resposta da aposta. Das 38 duplicatas do ERP, Neide descobriu que 16 eram engano. As outras 22 tinham uma coisa em comum: o sistema tinha avisado "já existe cliente com este CNPJ", e alguém clicou em continuar. A cena é composta e fictícia.

Uma das 22 é a Padaria Sol. Rita atende a loja do bairro há seis anos. Valdir, que cobre o interior, conheceu a dona em uma feira e vendeu para a segunda loja, em outra cidade. O aviso apareceu. Ele criou a ficha assim mesmo, com o CNPJ da matriz, porque a filial ainda não tinha saído.

Neide manda a lista das 22 para as áreas, com uma frase: *"vou juntar na sexta"*. Em uma hora, o telefone toca.

- "Neide, deixa a Sol fora disso", diz Valdir. "Pelo menos até fechar o trimestre."
- "São duas fichas do mesmo CNPJ, Valdir."
- "São duas **lojas**. E, se você juntar, ela vira cliente da Rita."

Edmilson, em cópia, responde a todos: as duas fichas somam 9 mil de limite, e ele aprovou 5 mil. Quer a junção hoje.

Rita não escreve nada. Conta a Neide, no café, que acha que Valdir fez de propósito.

É tentador resolver com uma regra: CNPJ igual, junta. Edmilson tem razão, o sistema fica limpo, e Neide perde Valdir como fonte para sempre. Antes disso, ela faz a pergunta que muda a conversa: *o que cada um perde se for uma ficha só?*

**Edmilson** não perde nada. Ele quer um limite por quem **paga**. **Valdir** perde o cliente que trouxe, e com ele a comissão do trimestre e o bônus de cliente novo. **Rita** teme perder espaço em uma conta que construiu. **Neide** perde as tardes: quem junta e separa é ela, e ninguém está medindo isso.

A briga não é sobre identidade. Todos concordam que é a mesma empresa. O programa obrigava uma única ficha a responder a três perguntas: *quem paga*, *quem atende* e *quem trouxe*. Separadas, elas quase não brigam:

- um cliente **pagador**, a empresa, com o limite de 5 mil;
- dois **locais de entrega**, cada um com quem o atende: Rita no bairro, Valdir no interior;
- um registro de **origem**, com a data e o nome de quem abriu cada loja.

Neide propõe isso na quinta. É melhor do que as duas propostas que estavam na mesa, e tem preço. O ERP deles guarda quem atende **por cliente**, e não por loja: até a mudança sair, daqui a seis semanas, os pedidos do interior vão aparecer no relatório de Rita, e alguém acerta à mão no fim do mês. O limite cai de 9 para 5 mil na sexta, e a loja do interior, que tinha 3.200 em aberto, para de receber até a dona ligar. E falta decidir se segunda loja é cliente novo para efeito de bônus. Isso Neide não decide. Ela escreve a pergunta, com as 22 linhas anexadas, e manda para Aurora, a diretora comercial.

O que a pesquisa ajuda a ver? Minkyung Kim e colegas acompanharam 461 pessoas que vendiam e cobravam 129.839 empréstimos em um banco de microcrédito no México [@kim2018, p. 13]. Elas sabiam sobre os clientes coisas que o banco não sabia. O incentivo para trazer clientes novos as levou a usar esse conhecimento contra o banco, aceitando clientes piores. Um segundo incentivo, ligado à manutenção, moderou o efeito [@kim2018, p. 6]. É outro setor, outro país e outra decisão, e ninguém ali criava ficha duplicada. A ponte até Valdir é desta aula: quando a meta paga pelo "novo", o novo aparece.

E, em um município, Riikka Vilminko-Heikkinen e Samuli Pekkola seguiram por 32 meses dois projetos de dados mestres. Segundo o resumo, os papéis e as responsabilidades foram mudando ao longo do caminho, e a noção de quem é dono influiu em como o próprio projeto andou [@vilminko2019]. A tabela de donos não se preenche em uma reunião. Ela se negocia, caso a caso, e a Padaria Sol é um dos casos.

::: exercicio A resposta de Neide
Valdir pediu para esperar o trimestre. Escreva a resposta de Neide, em até cinco frases. Um ponto para cada item:

1. Diz o que não vai esperar, e por quê, com o número.
2. Reconhece o que ele trouxe, sem perguntar se foi de propósito.
3. Separa o que ela decide do que não decide.
4. Diz a quem a outra parte vai, e quando ele poderá falar.
5. Avisa do efeito na loja dele **antes** de acontecer.
:::

::: solucao
Uma que recebe 5: "Valdir, o limite não pode esperar: as duas fichas somam 9 mil, e o aprovado é 5. Junto a parte de crédito na sexta, e a loja do interior continua sua para atender, porque você a abriu, e isso vai ficar registrado. Com 3.200 em aberto, ela pode travar no próximo pedido; ligue para a dona hoje, e eu peço ao Edmilson que olhe o caso dela primeiro. Se segunda loja conta como cliente novo, não sou eu que decido: mandei a pergunta para a Aurora com os 22 casos. Ela responde na terça, e pus o seu nome para ser ouvido antes."

Uma que recebe 1: "É a regra. CNPJ igual, uma ficha só. Reclame com a diretoria." O número não aparece, e a loja descobre o bloqueio no balcão.
:::

E Rita? Neide volta ao café. "Se ele fez de propósito, eu não sei. Sei que o aviso deixava continuar, e que 22 vezes alguém continuou. Três eram suas." Rita ri, sem graça. Duas eram do dia em que o sistema travou, e ela não quis perder o pedido.

**Um degrau acima.** Aurora abre a lista das 22 e reconhece a própria letra. O bônus de cliente novo é dela, do ano passado, criado para acordar uma equipe parada. Funcionou. Ele também passou a pagar por ficha criada, e o sistema não sabia distinguir. Quem dirige pode mandar consertar o cadastro todo mês, para sempre, ou pode mudar a frase da meta: *novo é a raiz de CNPJ que não comprou nos últimos doze meses*. Antes de assinar, uma boa diretora pergunta a Neide quanto tempo essa limpeza toma, e põe a resposta na conta da campanha. Seriam 22 fichas a 3 minutos, uma hora. As ligações, as mensagens e o café levaram três dias.

## Pedir para uma inteligência artificial decidir

Em testes publicados em 2025, Ralph Peeters, Aaron Steiner e Christian Bizer pediram a modelos de linguagem que dissessem se duas descrições eram da mesma coisa. Os melhores fizeram isso com pouco ou nenhum exemplo de treino, com resultado comparável ao de modelos treinados com milhares, e se saíram melhor diante de itens nunca vistos [@peeters2025, p. 1].

Três ressalvas pertencem à mesma frase. Os dados eram produtos e publicações, e não empresas brasileiras. Sem treino, a nota do melhor modelo foi de 76 a 98, em uma escala até 100, conforme o conjunto de dados [@peeters2025, p. 5]. E pequenas mudanças no texto do pedido alteravam bastante o resultado de vários modelos; não existe um texto que seja o melhor para todos [@peeters2025, p. 1, 2 e 4].

Pelo teorema das duas fronteiras, há lugar para isso no **meio** da régua: ler os casos duvidosos, juntar indícios, escrever uma justificativa e pôr a fila em ordem. A ponta de "juntar" exigia 99,75% de certeza. E ligar fichas de pessoas em um serviço externo é entregar dados pessoais a outra empresa: [aula:lgpd] vem antes do teste.

## Quando o cadastro central atrapalha

O contraste também é justo. Risto Silvola e colegas entrevistaram oito empresas de alta tecnologia e três consultorias especialistas. Os desafios que apareceram no resumo foram definição pouco clara do que é dado mestre, qualidade ruim, dono mal definido, práticas sem coerência e integração entre aplicações [@silvola2011]. Quatro desses cinco não se compram. Um cadastro central, instalado em uma casa que ainda não sabe quem responde por cada campo, é um terceiro lugar para discordar.

A conversa sobre isso raramente começa em casa. Na Serra Clara, começou com uma apresentação de Tomé, de uma consultoria, depois de uma queixa de Edmilson. Quarenta telas, uma "visão única do cliente" e 300 mil por ano. A cena, de novo, é inventada.

Tomé não estava enganando ninguém. O produto faz o que ele mostrou, e uma empresa com nove sistemas teria bons motivos para comprá-lo. Ele é pago por projeto, e a proposta de "uma tabela e uma tela melhor" não existe no catálogo dele. Edmilson queria uma solução que não dependesse de convencer vendas. Era essa a parte da oferta que mais o atraía, e a única que nenhum produto entrega.

Neide fez uma pergunta só, com a lista das 38 na mão: *"me mostre o que o sistema faria com a Padaria Sol"*. Tomé respondeu com honestidade: o produto acharia as duas fichas, proporia juntar e esperaria uma regra dizendo quem ganha em cada campo. A regra, disse ele, é levantada com as áreas nas primeiras doze semanas.

Doze semanas de reunião eram exatamente o que ninguém queria fazer de graça. A decisão foi fazer a tabela de donos primeiro, em casa, e guardar a proposta. Edmilson perdeu a solução que não exigia conversa. Tomé perdeu a venda daquele ano e deixou o telefone. E a empresa assumiu um custo que não aparece em orçamento nenhum: doze encontros, com gente que preferia não se encontrar.

A pergunta de Neide serve para qualquer demonstração de fornecedor. Leve três casos seus, dos piores, e peça para ver.

Comece pela tabela de ligação. Se daqui a um ano houver cinco sistemas criando clientes, ela é o primeiro capítulo do cadastro central, e não trabalho perdido.

# agora
## Cinco consultas antes de ligar qualquer coisa

Reserve uma manhã. Cada pergunta cabe em uma consulta curta em cada sistema, e as respostas decidem o projeto.

1. **Quantos clientes têm CNPJ vazio, repetido ou inválido?** É o tamanho da fila de Neide.
2. **Quantas raízes têm mais de uma ordem?** São as redes. Aqui se decide a unidade: loja, empresa ou grupo.
3. **Quantas fichas foram criadas nos últimos doze meses e nunca compraram?** Muitas são contatos, e contato não precisa ir ao ERP.
4. **Quantas fichas mudaram no mesmo dia?** Um dia com milhares de mudanças é uma importação, e a data de alteração daquele dia não vale nada.
5. **Quem criou as duplicatas, e o sistema avisou?** Pergunte para consertar a tela e a meta, e não para apontar alguém.

## A folha de uma página

| Item | Serra Clara, preenchido |
|---|---|
| Cliente, para o ERP, é | a raiz do CNPJ que paga |
| Cliente, para o CRM, é | a loja que compra, ligada a um pagador |
| Quando a ficha passa do CRM ao ERP | no primeiro pedido, com CNPJ conferido |
| Quem cria no ERP | o programa, se achar zero fichas com a raiz; Neide, no resto |
| O que faz com uma ficha | atualiza só os campos cujo dono é o CRM |
| O que faz com duas ou mais | para, avisa Neide e mostra as fichas lado a lado |
| Como se desfaz | encerra a ligação com data, prova e nome |
| Prazo da fila | um dia útil com pedido aberto, cinco sem pedido |
| O que olhamos toda segunda | ligações abertas em dobro, fila acima do prazo, fichas criadas apesar do aviso |

A última linha mede três coisas que ninguém melhora fazendo o contrário do que se quer. "Número de duplicatas eliminadas", a medida mais comum, premia quem junta demais.

## A reunião da tabela de donos, em 50 minutos

A tabela de quatro verbos não nasce por mensagem. Ela também não precisa de um comitê. Um formato que funciona com quatro ou cinco pessoas:

1. **Antes.** Separe só os campos em que os dois sistemas discordam hoje. Costumam ser menos de dez. Leve três fichas reais em que cada discordância aparece, com nomes trocados.
2. **Primeiros 5 minutos.** Diga o que a reunião decide e o que não decide. "Hoje escolhemos quem altera cada campo. Comissão não está em pauta, e quem está com essa dúvida vai ter resposta de tal pessoa, em tal dia."
3. **30 minutos.** Para cada campo, uma pergunta: *quando este valor está errado, quem fica sabendo primeiro, e quem paga?* Quem paga é um bom candidato a dono. Quem fica sabendo primeiro precisa de um jeito de avisar.
4. **10 minutos.** Os campos em que duas pessoas querem mandar. Tente dividir em dois. Se não der, escreva os dois nomes e leve a uma pessoa acima, com um dia marcado.
5. **Últimos 5.** Cada dono lê em voz alta o que vai fazer quando alguém apontar um erro. É aqui que se descobre quem aceitou o título e não o trabalho.

Quem não falou na reunião costuma ser quem digita. Pergunte a essa pessoa, em separado e antes, quais campos ela preenche com um ponto ou com zeros para conseguir passar de tela. A lista dela vale mais do que a ata.

## Uma tela que evita metade do trabalho

O produto costuma trazer algo pronto. No Salesforce, uma regra de correspondência diz como comparar, e uma regra de duplicidade diz o que fazer quando há semelhança: avisar ou impedir. As regras padrão combinam comparação exata e aproximada, e a documentação avisa que uma delas, a de rua, funciona melhor com dados da América do Norte [@sftrailhead]. Teste com endereços brasileiros antes de confiar.

Avisar ou impedir? É o teorema das duas fronteiras de novo. Com CNPJ igual, impeça e ofereça a ficha que já existe, com um botão "é outra loja desta empresa". Foi a falta desse botão que fez Valdir continuar. Com nome parecido, avise. E, nos dois casos, registre quem seguiu em frente e o motivo escolhido em uma lista curta. Em um mês, os motivos mostram o que falta na tela.

## Quanto confiar depois de olhar 100 pares

O programa juntou 3 mil pares sozinho. Você sorteou 100, conferiu com documento e não achou nenhum erro. O que pode dizer? Não é "zero erros".

Se a taxa verdadeira de erro fosse $e$, a chance de 100 pares sorteados saírem todos limpos seria $(1-e)^{100}$. Pergunte que taxa ainda seria compatível com isso em 5% das vezes: $(1-e)^{100} = 0{,}05$ dá $e \approx 3\%$. Então, com 95% de confiança, a taxa é de **até 3%**. Em 3 mil pares, até uns 90 podem estar errados, com a amostra inteira limpa.

O atalho é dividir 3 pelo tamanho da amostra. Com 300 conferidos sem erro, o teto cai para 1%. Para afirmar 0,1%, seria preciso conferir uns 3 mil, isto é, todos.

A conta tem duas utilidades. Ela mostra se a promessa cabe: a fronteira de 99,75% do programa pede erro abaixo de 0,25%, e 100 pares limpos não provam isso. E ela diz onde gastar a conferência. Sorteie mais entre as ligações que movem dinheiro e menos entre as que só mudam um telefone. Peça a duas pessoas que julguem sem ver a decisão do programa. Quando elas discordam entre si, você achou um caso que **nenhuma** regra resolverá com aqueles campos.

## Exercícios

::: exercicio 1. Qual das quatro?
Diga se cada frase fala de casar, ligar, juntar ou mandar:

a) "O telefone do ERP está velho, mas eu não consigo mudar."
b) "Essa é a mesma padaria que mudou de nome?"
c) "O sistema já sabia que era a mesma, e perguntou de novo."
d) "Aparece um limite de 7 mil que ninguém aprovou."
:::

::: solucao
a) Mandar: falta permissão, ou falta dono. b) Casar. c) Ligar: a decisão foi tomada e não foi guardada. d) Juntar: provável média ou soma de valores de fichas diferentes. Se você marcou "mandar" em d), também faz sentido como causa: alguém deixou o programa decidir um campo que é de Edmilson.
:::

::: exercicio 2. Quantos pares?
Um cadastro tem 20 mil fichas. a) Quantos pares há para comparar? b) Com blocos de 50 fichas em média, todos do mesmo tamanho, quantos sobram? c) Uma coincidência que acontece em 1 a cada 10 milhões de pares diferentes apareceria quantas vezes em a)?
:::

::: solucao
a) $20000 \times 19999 / 2 = 199.990.000$. b) São 400 blocos com $50 \times 49 / 2 = 1.225$ pares: 490 mil, ou 0,25% do total. c) Umas 20 vezes. "Uma em dez milhões" parece prova, e em 20 mil fichas ela ainda engana vinte vezes.
:::

::: exercicio 3. Mude as fronteiras
Edmilson diz que juntar errado custa 2.000, deixar duplicado custa 40 e revisar custa 5. a) Ache as fronteiras. b) Um par com 10% de chance deve ir para onde? c) O que acontece se o custo de revisar subir para 40, porque a fila lotou?
:::

::: solucao
a) $R/D = 5/40 = 12{,}5\%$ e $1 - R/E = 99{,}75\%$. b) Separar: 10% está abaixo de 12,5%. c) $R/D = 1$: a soma $R/D + R/E$ passa de 1, e revisar deixa de ser a melhor escolha em qualquer caso. Entre as outras duas, juntar compensa quando $(1-p) \times 2000 < p \times 40$, ou $p > 98{,}04\%$. A fila lotada mudou a regra sem que ninguém decidisse. É por isso que o custo de Neide pertence à reunião.
:::

::: exercicio 4. A regra que depende da ordem
Uma equipe propõe: "se os telefones diferem, fica o que tiver mais dígitos; se empatar, fica o que já estava". A regra é estável? Mostre com um exemplo, e conserte.
:::

::: solucao
Não. Com `3333-1111` e `3333-2222`, empatados, o resultado é o que estava primeiro: a troca de ordem muda a resposta, e a segunda igualdade do teorema falha. Conserto: desempatar por algo que pertence ao valor, e não à chegada, como a data de confirmação com o cliente e, em último caso, a ordem alfabética. Melhor ainda: guardar os dois, com a origem de cada um. Telefone é uma lista, e a união das listas cumpre as três igualdades.
:::

::: exercicio 5. O campo que concordava consigo mesmo
Um ateliê de instrumentos musicais, fictício, quer dizer ao novo CRM a "faixa de desconto" de cada escola de música. A faixa está no ERP e no CRM antigo, e os dois batem em 100% dos 640 clientes. A gerente conclui: "está certo, pode copiar". Em uma conversa, alguém conta que a faixa sai de uma planilha, toda virada de semestre, e é colada nos dois.

a) O que os 100% provam? b) Que pergunta deveria vir antes de "qual sistema tem o dado"? c) O que você levaria para o CRM novo?
:::

::: solucao
a) Que a cola funcionou. Os dois valores nasceram da mesma planilha; a concordância entre eles não diz nada sobre a faixa estar certa. b) **Quem escreveu, e a partir de quê?** c) Os dados que formam a faixa, como compras do semestre e número de alunos, e a regra escrita, para calcular no lugar certo. A faixa colada vai com um rótulo, "importada em tal data", ou não vai. Se ninguém souber refazer a conta para 20 clientes sorteados, pare: não há dado mestre ali, há um costume. A prática da autora é marcar, campo por campo, quem **escreve** o valor antes de decidir quem manda nele. [aula:fonteverdade] explica por que dois números iguais podem ser um só.
:::

## Questão de qualificação: duas cooperativas, um cadastro

::: exercicio 6. A fusão das cooperativas de café
Duas cooperativas fictícias se uniram. A Alta tem um ERP com 9 mil clientes, todos com CNPJ ou CPF conferido. A Baixa tem 6 mil, 30% sem documento, e um CRM que a equipe de vendas adora. Os dados:

- Uma amostra de 300 pares com nome e cidade iguais entre as duas bases foi revisada: 210 eram o mesmo cliente.
- 400 clientes da Baixa são produtores rurais, pessoas físicas, com crédito de confiança, sem papel.
- A diretoria quer "uma base só até a safra", em 90 dias.
- Há uma pessoa para revisar, Noel, da Baixa, que conhece os produtores pelo nome. Ele revisa 50 casos por dia.
- O sistema da Alta exige documento para criar cliente.

Escreva até uma página: o que casar primeiro, com que regra; o que fazer com quem não tem documento; o que é decisão de Noel e o que não é; que número prometer à diretoria.
:::

::: solucao
Mais de uma resposta se defende. As boas costumam ter o que segue.

**A amostra.** 210 em 300 são 70%. Nome e cidade iguais **não** autorizam juntar: três em cada dez pares seriam duas pessoas em uma ficha. Também não autorizam descartar. É uma chave para formar a fila. Quem usou os 70% como "alta confiança" e juntou automaticamente perde a questão.

**Ordem.** Primeiro os 4.200 da Baixa com documento: casam por CNPJ ou CPF conferido, sem Noel, e o que der dois ou mais para. Depois os 1.800 sem documento. A 50 por dia, são 36 dias úteis se todos forem para a fila, e cabem nos 90 dias corridos, com pouca folga e uma pessoa só. Comece por quem tem crédito aberto e por quem compra na safra.

**Os produtores sem papel.** Exigir documento de um dia para o outro corta o crédito de 400 pessoas na véspera da safra. O sistema da Alta foi desenhado para outro tipo de cliente, e a regra dele não é neutra. Saídas defensáveis: uma ficha provisória, com limite igual ao de hoje, responsável e prazo; e a ida até o produtor para registrar, em vez de esperar que ele venha.

**Noel.** Ele decide se duas fichas são a mesma pessoa, e registra a prova. Ele não decide o limite. E ele é um risco: o que sabe não está escrito em lugar nenhum. A primeira semana deveria ser com alguém ao lado, anotando. É dado pessoal, então o que se anota precisa de finalidade, e [aula:lgpd] ajuda a escolher o que fica de fora.

**A promessa.** "Uma base só em 90 dias" pode ser cumprida juntando mal. Prometa: 100% dos clientes com pedido na safra ligados, com prova; zero crédito cortado por falta de papel; e a lista do que ficou para depois, com data.

**Correção, de 0 a 10.** Três pontos para o uso correto dos 70%; dois para a ordem com a conta da fila; dois para os produtores tratados como clientes, e não como sujeira no dado; dois para separar o que é de Noel; um para uma promessa que não se cumpre juntando demais.
:::

## Uma pesquisa pequena

**Pergunta.** Em empresas que vendem para outras empresas, que parte das fichas duplicadas foi criada **depois** de um aviso do sistema, e isso muda quando a meta de cliente novo muda?

**Método.** Três ou quatro empresas que guardem o registro dos avisos. Para cada duplicata confirmada: houve aviso? quem seguiu, em que semana do trimestre, com que meta em vigor? Compare os meses antes e depois de uma mudança de meta, se houver uma.

**Ameaças.** Empresas mudam a meta e a tela na mesma época. Uma duplicata só é "confirmada" se alguém a encontrou, e se procura mais onde já se desconfia. E a pesquisa não pode virar lista de culpados: publique por equipe grande, nunca por pessoa.

# lembrar
## O que está firme e o que é acordo

**Demonstrado aqui, com as suposições à vista:** onde ficam as fronteiras entre separar, revisar e juntar, dados três custos; e que propriedades fazem o resultado não depender da ordem.

**Medido por outras pessoas:** quanto engana casar por nome e data em um país; quanto se perde com uma só chave de blocos em uma base brasileira; quantas fichas vivas a regra "fica a mais recente" encerraria em um cadastro de eleitores. Em cadastro de empresas, não encontramos nesta busca uma medida aberta equivalente.

**Escolha, e não descoberta:** o que conta como um cliente, quem manda em cada campo, quanto vale um erro. Nenhum algoritmo responde a isso, e todos os algoritmos dependem disso.

## O debate: consertar o cadastro ou conviver com a dúvida?

::: debate Uma ficha de ouro ou um grupo com probabilidade?
**A tradição da empresa** quer uma ficha única e correta, a "ficha de ouro". Sistemas precisam de um valor para emitir a nota. A pergunta "talvez" não cabe em um campo.

**A tradição da estatística** responde que a decisão de casar tem erro, e esconder o erro contamina tudo o que vem depois. Binette e Steorts defendem propagar a incerteza até a análise final, e lembram que avaliar esses métodos fora de bases de brinquedo continua difícil [@binette2022, p. 7 e 28].

As duas cabem na mesma casa, em mesas diferentes. A nota precisa de um CNPJ. O relatório de "quantos clientes temos" pode dizer *entre 7.400 e 7.700*, e é mais honesto assim. O erro é emitir nota com "talvez", ou levar um número redondo para o conselho sem dizer quantas fichas estavam na fila.
:::

## Perguntas em aberto

::: aberto Como saber se casou bem, sem conhecer a resposta
Para medir acerto, é preciso ter pares já julgados, e julgar custa caro. Araújo reduziu o trabalho e não superou o método de comparação [@araujo2019, p. 64]. Binette e Steorts tratam a coleta de julgamentos sem viés como um campo de pesquisa em si [@binette2022, p. 28]. Um caminho para a sua empresa: sorteie 100 pares por mês, das três faixas da régua, e peça a duas pessoas que julguem sem ver a nota do programa.
:::

::: aberto Ligar sem invadir
Os mesmos autores escrevem que casar fichas vai contra a privacidade por natureza, porque junta o que estava separado [@binette2022, p. 29]. Para empresas o risco é menor. Para o produtor rural, a profissional autônoma e o contato com nome e celular, é o mesmo de qualquer pessoa. Falta um critério simples para dizer quando **não** ligar é a decisão certa.
:::

::: aberto O efeito da meta sobre o cadastro
Sabe-se que incentivo muda o que vendedores fazem com o que sabem [@kim2018, p. 6]. Não encontramos medida de quanto da duplicidade nasce de metas, e não de engano. A pesquisa proposta na parte anterior começa por aí.
:::

## O que faria esta aula mudar de conselho

Se um dia houver um identificador confiável, preenchido em todas as fichas e conferido na origem, a conta de evidências perde a importância, e sobra a tabela de donos.

Se a sua empresa tiver muitos sistemas criando clientes, com áreas que já concordam sobre quem responde pelo quê, o cadastro central passa a valer o preço.

E, se a mesma pessoa cuida do crédito e da venda, metade da tabela de donos é cerimônia. Em uma empresa de cinco pessoas, uma lista só, bem cuidada, vence todas as arquiteturas desta aula.

## Para levar

- Pergunte primeiro: o mesmo **o quê**? Loja, empresa, quem paga ou quem decide.
- Coincidência não é prova. Quanto maior o cadastro, menos ela vale.
- "Não sei" é resposta, desde que tenha fila, prazo e dona.
- Guarde a ligação com prova e data, e nunca apague a antiga.
- Dois donos em um campo costumam ser dois campos.
- Quando a duplicata insiste em voltar, leia a meta de quem a cria.
