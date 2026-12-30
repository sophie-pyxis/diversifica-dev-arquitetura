# ideia
## Um padrão é um argumento com uma forma no fim
A palavra veio de fora da computação. Christopher Alexander apresentou padrões na arquitetura de edifícios em 1974, e vinte anos depois o trabalho de Gamma e colegas levou a ideia para o projeto de programas [@khomh2018]. Na viagem, o que ficou famoso foi o desenho: caixas, setas e um nome. O desenho é a parte que menos decide.

::: definicao Padrão e pressão
Um **padrão de projeto** é um argumento em quatro partes: um *contexto*, um *problema* que se repete nele, as *forças* que puxam a solução em direções diferentes e uma *forma* que as equilibra, com as consequências dela. A **pressão** é a evidência de que as forças existem no seu programa hoje: um caso que chegou, um fornecedor que não obedece, um ambiente que exige outro objeto.
:::

Sem a pressão, a forma continua funcionando. Por isso nenhuma ferramenta acusa o uso sem motivo: o que falta é a primeira metade do argumento.

Os três padrões da aula respondem a pressões de tipos diferentes, e vale dizer com precisão **o que varia** em cada um:

| Padrão | O que varia | Quem escolhe | O que fica parado |
|---|---|---|---|
| strategy | uma parte do cálculo | quem chama | o cálculo em volta |
| adapter | a interface de algo que você não controla | o fornecedor | a interface que o seu código já usa |
| factory | qual objeto existe | a configuração ou o ambiente | o código que usa o objeto |

## A mesma ideia, três níveis de visibilidade
Peter Norvig mostrou em 1996 que o tamanho de um padrão depende da linguagem. Ele separou três níveis. O padrão **invisível** está tão dentro da linguagem que ninguém o nota. O **informal** é uma receita em prosa, reescrita a cada uso. O **formal** é código que se chama [@norvig1996, p. 7]. Dos 23 padrões do livro clássico, ele contou 16 com implementação qualitativamente mais simples em Lisp ou Dylan do que em C++, ao menos em alguns usos [@norvig1996, p. 9]. Strategy aparece entre os que se simplificam quando funções são valores, e abstract factory, entre os que se simplificam quando classes são valores [@norvig1996, p. 10].

Python está desse lado. O `cobrar(tarifa, valor)` da aula é strategy inteiro, e `{"teste": CartaoFalso}` é uma factory quase inteira. Quem traduz para Python um diagrama feito para C++ escreve classes que a linguagem não pede.

Hannemann e Kiczales fizeram o teste em outra direção. Reescreveram os 23 padrões em AspectJ, uma extensão do Java, e viram melhora de modularidade em 17. O interesse está em quais não melhoraram: abstract factory e factory method ficaram entre os que não ganharam nada, porque o Java comum já os resolvia bem com herança [@hannemann2002, p. 6 a 8]. O que é padrão em uma linguagem é um recurso em outra, e a lista muda com o recurso.

::: debate O que sobra de um padrão quando a linguagem o absorve?
**Quase nada, na parte do código.** Jeremy Gibbons sustenta que descrever padrões só em prosa e figuras mostra falta de expressividade nas linguagens correntes. Com funções que recebem funções e programas parametrizados pela forma dos dados, o código de alguns padrões vira biblioteca [@gibbons2006, p. 1].

**A outra metade fica.** O próprio Gibbons reconhece que há mais em um padrão: a motivação, os exemplos, as trocas, a história por trás. Sua técnica alcança só o lado que cabe em código, e ele não viu como incluir os padrões que criam objetos, como a factory [@gibbons2006, p. 8].
:::

As duas posições falam de metades diferentes do argumento. A *forma* de strategy desaparece em Python. A *decisão* de tirar a tarifa de dentro de `cobrar` continua tendo de ser tomada por alguém, e nenhuma biblioteca diz se a próxima tarifa virá.

## Parentes que têm a mesma cara
**Adapter e decorator** envolvem um objeto em outro. O adapter muda a interface e mantém o serviço. O decorator mantém a interface e acrescenta serviço. Se o seu adaptador começou a registrar, repetir e medir, ele virou os dois.

**Adapter e fachada** ficam na frente de outra coisa. O adapter obedece a uma interface que *já existe* no seu código. A fachada inventa uma interface nova, mais curta.

**Strategy e uma opção de sim ou não** variam o comportamento por parâmetro. A opção escolhe entre comportamentos que a função já conhece. A estratégia entrega um que ela não conhece. A aula [aula:abstracao] mostra o que acontece quando as opções se acumulam.

**Factory e contrato.** Decidir que a regra depende de um contrato, e não do cartão concreto, é assunto de [aula:inverter]. A factory resolve o que sobra: alguém, em algum lugar, precisa escrever o nome da classe concreta. Quando esse lugar é a borda do programa inteiro, a conversa passa para [aula:hexagonal].

# imagine
O adaptador de tomada acerta no motivo: ninguém o compra antes da viagem. Acerta também no lugar, porque ele fica entre duas coisas que você não pode mudar, a parede e o aparelho.

Ele engana em um ponto. O adaptador de viagem comum muda o **encaixe** e deixa passar a **tensão**. O pino entra, e um aparelho feito para 110 volts recebe 220. O erro da aula, `debitar_centavos(6)`, é igual: a chamada encaixa, e a grandeza está errada. Um adaptador de código tem de converter as duas coisas, e só a falta da primeira aparece na hora.

A analogia também esconde a strategy e a factory. Escolher a tarifa parece mais com trocar a lâmina de um processador de alimentos. Decidir qual cartão criar parece mais com a recepção que entrega a chave do quarto. Uma imagem só não serve às três.

# preveja
## Ninguém espera uma factory
Doze programadores receberam uma folha em branco e o pedido de criar um e-mail com a interface que quisessem imaginar. Os doze escreveram um construtor. Nenhum usou factory, nem disse ter pensado nisso [@ellis2007, p. 6]. Quando a interface pronta exigia uma factory, sete dos dez que chegaram a essa tarefa tentaram primeiro o construtor que não existia [@ellis2007, p. 6].

O tempo acompanhou a surpresa. Com objetos sem nenhum assunto, criar um por factory levou 7 minutos e 10 segundos (mediana), contra 1 minuto e 20 por construtor [@ellis2007, p. 6]. Com duas classes reais da biblioteca do Java, a que só se obtém por factory levou em média 20 minutos e 5 segundos, contra 9 e 31. Cinco dos doze não terminaram, todos por causa dela [@ellis2007, p. 7].

O detalhe mais instrutivo veio no fim. Perguntados sobre qual exemplo era *melhor*, seis escolheram o da factory e cinco o do construtor. Entre os seis, quatro raciocinaram que quem fez a biblioteca devia saber mais do que eles [@ellis2007, p. 9]. A complexidade foi lida como sinal de qualidade, até por quem tinha acabado de tropeçar nela.

São doze pessoas, em tarefas curtas, com uma biblioteca cheia de outras dificuldades. Em uma terceira tarefa, de achar um defeito, não houve diferença significativa entre factory e construtor [@ellis2007, p. 6]. O estudo mede quem **usa** uma interface pela primeira vez, e não quem a mantém. Para a sua `criar_cartao`, a lição é pequena e útil: ponha o nome da função onde a pessoa procuraria o construtor e faça a mensagem de erro dizer o que existe.

## O palpite sobre o que fica barato
O segundo palpite comum é "com strategy, mudar ficou mais barato". Mais barato para *qual* mudança? Philip Wadler deu a imagem que resolve a dúvida: uma tabela em que os casos são linhas e as operações são colunas. Quando o programa é organizado por funções, acrescentar uma coluna custa pouco, e acrescentar uma linha obriga a mexer em todas as funções. Quando é organizado por classes, é o contrário [@wadler1998].

```svg alt="Tabela com três casos já escritos, adulto, estudante e idoso, e duas operações, cobrar e recibo. Uma linha nova, domingo, em roxo, acrescenta duas células; uma coluna nova, explicar, em amarelo, acrescenta três" legenda="Cada célula é um trecho que alguém precisa escrever. Com `if`, o código está agrupado por coluna, e a linha roxa espalha o trabalho. Com classes, está agrupado por linha, e quem espalha é a coluna amarela."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="226" y="22" font-size="15" fill="#a9b7c6" text-anchor="middle">operações</text><text x="146" y="44" font-size="15" fill="#e6edf3" text-anchor="middle">cobrar</text><text x="228" y="44" font-size="15" fill="#e6edf3" text-anchor="middle">recibo</text><text x="344" y="44" font-size="15" fill="#facc15" text-anchor="middle">explicar</text><text x="94" y="76" font-size="15" fill="#e6edf3" text-anchor="end">adulto</text><rect x="108" y="54" width="76" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" /><rect x="190" y="54" width="76" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" /><rect x="300" y="54" width="88" height="32" rx="5" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="344" y="76" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">+</text><text x="94" y="116" font-size="15" fill="#e6edf3" text-anchor="end">estudante</text><rect x="108" y="94" width="76" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" /><rect x="190" y="94" width="76" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" /><rect x="300" y="94" width="88" height="32" rx="5" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="344" y="116" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">+</text><text x="94" y="156" font-size="15" fill="#e6edf3" text-anchor="end">idoso</text><rect x="108" y="134" width="76" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" /><rect x="190" y="134" width="76" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" /><rect x="300" y="134" width="88" height="32" rx="5" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="344" y="156" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">+</text><text x="94" y="210" font-size="15" fill="#c084fc" text-anchor="end">domingo</text><rect x="108" y="188" width="76" height="32" rx="5" fill="#3a2a4d" stroke="#c084fc" stroke-width="2" /><text x="146" y="210" font-size="18" fill="#c084fc" text-anchor="middle" font-weight="700">+</text><rect x="190" y="188" width="76" height="32" rx="5" fill="#3a2a4d" stroke="#c084fc" stroke-width="2" /><text x="228" y="210" font-size="18" fill="#c084fc" text-anchor="middle" font-weight="700">+</text><rect x="300" y="188" width="88" height="32" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><text x="20" y="252" font-size="15" fill="#c084fc" text-anchor="start">linha nova: um caso</text><text x="20" y="276" font-size="15" fill="#facc15" text-anchor="start">coluna nova: uma operação</text><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="3s" repeatCount="indefinite" path="M108 204H266"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M344 54V166"/></circle></svg>
```

O programa conta quantos lugares já escritos mudam em cada situação.

```python rodar
def tocados(forma, novo, casos, operacoes):
    if forma == "if":
        return operacoes if novo == "caso" else 1
    return 1 if novo == "caso" else casos


print("forma     novo      lugares que mudam (5 casos, 2 operações)")
for forma in ["if", "classe"]:
    for novo in ["caso", "operação"]:
        print(f"{forma:<9} {novo:<9} {tocados(forma, novo, casos=5, operacoes=2)}")


def custo(forma, casos_novos, operacoes_novas, casos=5, operacoes=2):
    total = 0
    for _ in range(casos_novos):
        total += tocados(forma, "caso", casos, operacoes)
        casos += 1
    for _ in range(operacoes_novas):
        total += tocados(forma, "operação", casos, operacoes)
        operacoes += 1
    return total


for futuro in [(6, 0), (3, 1), (0, 2)]:
    print(futuro, "if:", custo("if", *futuro), "classe:", custo("classe", *futuro))
```

Leia as três últimas linhas como três futuros. Com seis tarifas novas e nenhuma operação nova, uma classe por tarifa ganha: 6 lugares contra 12. Com nenhuma tarifa nova e duas operações novas (imprimir o recibo, explicar o desconto), o `if` ganha de 2 a 10. Dizer "flexível" sem dizer em que direção não descreve um programa.

A contagem supõe que cada lugar custa o mesmo e ignora o risco de esquecer um. Se a linguagem ou um teste avisa quando falta um caso, os lugares do `if` ficam menos perigosos.

# rodar
## Quando vale construir antes da pressão
"Primeiro a pressão" pode ser posto em números. O modelo é desta aula e usa os custos que Fowler separa ao falar de funcionalidade presumida, em especial o de construir e o de carregar uma peça que ainda não serve [@fowleryagni].

Hoje, preparar a variação custa $F$. Enquanto a pressão não chega, a peça extra atrapalha a leitura e custa $C$ ao todo. Se você esperar e a pressão chegar, preparar depois custa $M$. A chance de ela chegar é $p$.

- Construir agora custa $F + C$, chegue ou não a pressão.
- Esperar custa $pM$ em média.

::: teorema Chance mínima para construir antes
Com $M > 0$, construir agora tem custo esperado menor quando, e só quando,
$$ p > p^* = \frac{F + C}{M}. $$
Se $M \le F + C$, esperar nunca é pior, qualquer que seja $p$.
:::

::: demonstracao
$F + C < pM$ equivale a $p > (F+C)/M$, porque $M > 0$. Se $M \le F + C$, então $p^* \ge 1$, e nenhuma probabilidade passa de 1.
:::

Com $F = 4$ e $C = 2$, números inventados:

```python rodar
def limiar(agora, carregar, depois):
    return (agora + carregar) / depois


print("mudar depois   construir antes compensa se a chance passar de")
for depois in [4, 6, 8, 12, 24]:
    p = limiar(agora=4, carregar=2, depois=depois)
    print(f"{depois:>12}   {f'{p:.0%}' if p < 1 else 'nunca'}")
```

A segunda frase do teorema é a mais útil. Para strategy em Python, $M$ é quase igual a $F$: trocar um `if` de dois casos por um dicionário de funções leva o mesmo trabalho hoje ou daqui a seis meses. Então $M \le F + C$, e a discussão sobre adivinhar o futuro termina antes de começar. **Quando mudar depois custa quase o mesmo, não há o que apostar.**

O caso contrário existe. Se `debitar_centavos` for chamado em quarenta arquivos, pôr um adaptador depois é uma migração ([aula:paralela]), e $M$ é várias vezes $F$. Uma interface publicada para outras equipes tem $M$ maior ainda. É por isso que o mesmo time pode, com coerência, recusar uma strategy presumida e aceitar um adaptador na fronteira com um fornecedor.

O modelo deixa de fora o risco: ele compara médias. Uma equipe que não suportaria pagar $M$ em uma semana ruim pode preferir pagar $F + C$ mesmo com $p < p^*$, como quem paga um seguro.

## O que o primeiro experimento mediu
Em 1997, Prechelt e colegas deram a 29 profissionais programas em duas versões. Uma usava padrões. A outra resolvia o mesmo problema de modo mais direto, sem a flexibilidade que a maioria das tarefas não pedia. É a pergunta desta aula, em laboratório [@prechelt2001, p. 1135].

| Tarefa | Com padrão (min) | Direta (min) | Quem ganhou |
|---|---|---|---|
| observer: mostrar mais uma tela, antes do curso | 46,6 | 18,5 | direta |
| observer: a mesma tarefa, depois do curso | 20,0 | 16,2 | direta |
| observer: aceitar telas novas com o programa rodando | 15,3 | 21,4 | padrão |
| visitor: avaliar a fórmula, depois do curso | 42,4 | 29,5 | direta |
| decorator: acrescentar uma função ao canal | 28,8 | 46,2 | padrão |
| decorator: criar um canal com duas funções | 6,4 | 3,0 | direta |
| abstract factory: acrescentar um tipo de saída | 37,5 | 32,0 | sem conclusão (p = 0,10) |

Os números vêm das páginas 1138 a 1142 [@prechelt2001, p. 1138 a 1142]. No observer, um programa avisa várias telas quando um dado muda. No visitor, cada operação nova vira um objeto que percorre os dados. No decorator, cada função extra é um objeto que envolve o canal.

```svg alt="Barras em minutos para cinco tarefas, com padrão e na versão direta: 46,6 e 18,5; 20,0 e 16,2; 15,3 e 21,4; 28,8 e 46,2; 6,4 e 3,0" legenda="Minutos médios no experimento de 1997: barra menor é melhor, e o valor em negrito é o vencedor. O padrão ganha quando a tarefa usa a flexibilidade que ele oferece e perde nas tarefas que não a usam."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><rect x="20" y="12" width="16" height="14" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="42" y="24" font-size="15" fill="#e6edf3" text-anchor="start">com padrão</text><rect x="200" y="12" width="16" height="14" rx="5" fill="#0f1419" stroke="#facc15" stroke-width="2" /><text x="222" y="24" font-size="15" fill="#e6edf3" text-anchor="start">versão direta</text><text x="20" y="56" font-size="15" fill="#a9b7c6" text-anchor="start">observer, antes do curso</text><rect x="20" y="62" width="298.24" height="14" rx="2" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="326.24" y="74" font-size="15" fill="#6aaeff" text-anchor="start">46,6</text><rect x="20" y="79" width="118.4" height="13" rx="2" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="146.4" y="91" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">18,5</text><text x="20" y="114" font-size="15" fill="#a9b7c6" text-anchor="start">observer, depois do curso</text><rect x="20" y="120" width="128" height="14" rx="2" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="156" y="132" font-size="15" fill="#6aaeff" text-anchor="start">20,0</text><rect x="20" y="137" width="103.68" height="13" rx="2" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="131.68" y="149" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">16,2</text><text x="20" y="172" font-size="15" fill="#a9b7c6" text-anchor="start">observer, telas em execução</text><rect x="20" y="178" width="97.92" height="14" rx="2" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="125.92" y="190" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">15,3</text><rect x="20" y="195" width="136.96" height="13" rx="2" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="164.96" y="207" font-size="15" fill="#facc15" text-anchor="start">21,4</text><text x="20" y="230" font-size="15" fill="#a9b7c6" text-anchor="start">decorator, função nova</text><rect x="20" y="236" width="184.32" height="14" rx="2" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="212.32" y="248" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">28,8</text><rect x="20" y="253" width="295.68" height="13" rx="2" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="323.68" y="265" font-size="15" fill="#facc15" text-anchor="start">46,2</text><text x="20" y="288" font-size="15" fill="#a9b7c6" text-anchor="start">decorator, criar o canal</text><rect x="20" y="294" width="40.96" height="14" rx="2" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="68.96" y="306" font-size="15" fill="#6aaeff" text-anchor="start">6,4</text><rect x="20" y="311" width="19.2" height="13" rx="2" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="47.2" y="323" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">3,0</text></svg>
```

As duas primeiras linhas valem o estudo. O mesmo padrão, a mesma tarefa: antes do curso, quem recebeu o observer levou duas vezes e meia o tempo da versão direta. Depois de um curso curto, a desvantagem caiu para 23%. O custo de um padrão depende de **quem lê**, e uma parte dele é paga em treinamento.

A terceira linha é a pressão chegando. Quando a tarefa pediu exatamente a flexibilidade que o padrão oferecia, ele venceu. Os autores chamam essa tarefa de injusta, e com razão [@prechelt2001, p. 1139].

A última linha é a que mais se aproxima da factory desta aula, e é a que menos ensina: a diferença pode ser acaso.

## O que mudou quando o repetiram
O experimento de 1997 foi feito em papel. Vokáč e colegas o repetiram com 44 profissionais pagos, de várias empresas, em um ambiente de programação de verdade [@vokac2004, p. 51]. Alguns resultados viraram.

- **Observer** deixou de atrapalhar. Antes do curso, a diferença se devia quase toda a uma pessoa. Depois dele, o grupo com o padrão levou 48% menos tempo, e na segunda tarefa, 72% menos [@vokac2004, p. 77 e 78].
- **Visitor** foi pior do que no original. A maioria nem o usou: 3 de 12 antes do curso, 4 de 10 depois. Na segunda tarefa, só 6 de 21 soluções ficaram corretas ou quase [@vokac2004, p. 80 e 81].
- **Decorator** confirmou a vantagem, com acertos melhores antes do curso e 49% menos tempo depois [@vokac2004, p. 82].
- **Abstract factory** continuou sem diferença de peso [@vokac2004, p. 87].

A conclusão deles cabe em uma frase: não há padrão bom ou ruim em geral; há o que combina com o problema e com as pessoas [@vokac2004, p. 50].

Uma terceira rodada, em quatro universidades, procurou o que explicava as divergências. Juntando 126 participantes, Krein e colegas concluíram que o decorator é preferível à solução mais simples na manutenção **desde que** quem mantém já conheça algo do padrão [@krein2015]. A variável que faltava na pergunta "padrões ajudam?" era o leitor.

# linhas
## Trocar o `if` por função é ir e voltar entre duas escritas da mesma coisa
A linha 5 pergunta o tipo, e a linha 10 aplica o que recebeu. Parecem ideias diferentes. São duas representações da mesma informação, e existe um procedimento mecânico que leva de uma à outra nos dois sentidos.

John Reynolds descreveu a ida em 1972, ao estudar interpretadores. Quer eliminar as funções usadas como valores? Troque cada uma por um registro que guarda as variáveis de que ela depende e escreva uma função `apply` que olha o registro e faz o que a função faria [@reynolds1998, p. 376 e 377]. Ele chamou o resultado de programa *desfuncionalizado* [@reynolds1998, p. 378]. Danvy e Nielsen retomaram a técnica quase trinta anos depois e a descrevem assim: cada função anônima vira um construtor de dados, e cada uso dela vira uma análise de casos [@danvy2001, p. 4].

O programa mostra três tarifas nas duas formas.

```python rodar
from dataclasses import dataclass


def desconto(quanto):
    return lambda valor: valor - quanto


def metade(valor):
    return valor / 2


@dataclass(frozen=True)
class Metade:
    pass


@dataclass(frozen=True)
class Desconto:
    quanto: int


def aplicar(tarifa, valor):
    match tarifa:
        case Metade():
            return valor / 2
        case Desconto(quanto):
            return valor - quanto
    raise ValueError(f"tarifa desconhecida: {tarifa}")


pares = [(metade, Metade()), (desconto(1), Desconto(1)), (desconto(3), Desconto(3))]
for funcao, dado in pares:
    assert all(funcao(v) == aplicar(dado, v) for v in range(100))
    print(dado, funcao(6), aplicar(dado, 6))
print("dados iguais:", Desconto(1) == Desconto(1))
print("funções iguais:", desconto(1) == desconto(1))
```

::: teorema As duas formas calculam o mesmo
Considere um programa em que as tarifas são funções criadas em um número finito de lugares do código, e em que o programa só faz três coisas com elas: criar, passar adiante e aplicar. Troque cada lugar de criação $i$ por um registro $(i, w)$, em que $w$ são os valores das variáveis livres naquele momento, e cada aplicação $t(v)$ por $\mathit{aplicar}(t, v)$, com um caso por lugar de criação contendo o corpo original. O novo programa produz os mesmos resultados, desde que as variáveis capturadas não mudem depois.
:::

::: demonstracao
Mantenha, durante as duas execuções, esta relação: onde a primeira tem a função criada no lugar $i$ com variáveis $w$, a segunda tem o registro $(i,w)$; os outros valores são iguais. Ela vale no início, porque ainda não há tarifas. Criar preserva a relação por construção. Passar adiante copia o valor nas duas. Aplicar executa, na primeira, o corpo $i$ com $w$ e o argumento; na segunda, `aplicar` escolhe o caso $i$ e executa o mesmo corpo com o mesmo $w$, que não mudou, e o mesmo argumento, com resultados relacionados. Por indução no número de passos, a relação vale até o fim, e o que é impresso, que não contém tarifas, coincide.
:::

A técnica é de Reynolds; a prova, neste caso restrito, foi escrita para a aula. O valor prático está no que muda **fora** do resultado:

| | Função | Registro com `aplicar` |
|---|---|---|
| tarifa nova | aparece em qualquer arquivo | exige abrir `aplicar` |
| comparar, gravar, mandar pela rede | não dá de modo direto | são dados |
| listar todas as tarifas | ninguém sabe quais existem | estão em um lugar |
| esquecer um caso | não se aplica | possível |

As duas últimas linhas da saída mostram a segunda linha da tabela: dois `Desconto(1)` são iguais, e duas funções com o mesmo corpo não são. Uma cooperativa que precisa **guardar no banco** qual tarifa foi cobrada precisa do registro, ou de um nome, e não da função. A escolha entre `if` e strategy é a escolha entre um conjunto fechado e um aberto, e os dois lados têm vantagem.

## O adaptador é um quadrado que precisa fechar
O conserto da aula multiplica por 100 e arredonda. Está certo? Para responder, é preciso dizer o que "certo" quer dizer.

::: definicao Adaptador correto
Seja $T$ a tradução dos valores antigos para os novos (reais para centavos). O adaptador está correto quando, para toda sequência de chamadas que a interface antiga aceita, traduzir e depois executar no objeto novo leva ao mesmo estado que executar no antigo e depois traduzir. E o que a interface antiga recusava, o adaptador também recusa, com o erro que o chamador já conhece.
:::

```svg alt="Quadrado de quatro estados: no alto, o cartão antigo passa de 20 para 14 reais ao debitar 6; embaixo, o novo passa de 2.000 para 1.400 centavos ao debitar 600; setas verticais multiplicam por 100" legenda="Há dois caminhos do canto de cima à esquerda até o de baixo à direita. O adaptador está certo quando os dois chegam ao mesmo lugar, para todo saldo e todo valor."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><rect x="20" y="20" width="130" height="58" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="85" y="45" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">antigo</text><text x="85" y="66" font-size="15" fill="#6aaeff" text-anchor="middle">saldo 20 reais</text><rect x="250" y="20" width="130" height="58" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="315" y="45" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">antigo</text><text x="315" y="66" font-size="15" fill="#6aaeff" text-anchor="middle">saldo 14 reais</text><rect x="20" y="170" width="130" height="58" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="85" y="195" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">novo</text><text x="85" y="216" font-size="15" fill="#34d399" text-anchor="middle">2.000 centavos</text><rect x="250" y="170" width="130" height="58" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="315" y="195" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">novo</text><text x="315" y="216" font-size="15" fill="#34d399" text-anchor="middle">1.400 centavos</text><path d="M150 49H238" stroke="#a9b7c6" stroke-width="2.5" fill="none" /><path d="M248 49l-12-6v12z" fill="#a9b7c6"/><text x="200" y="40" font-size="15" fill="#a9b7c6" text-anchor="middle">debita 6</text><path d="M150 199H238" stroke="#a9b7c6" stroke-width="2.5" fill="none" /><path d="M248 199l-12-6v12z" fill="#a9b7c6"/><text x="200" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">debita 600</text><path d="M85 78V158" stroke="#facc15" stroke-width="2.5" fill="none" /><path d="M85 168l-6-12h12z" fill="#facc15"/><text x="95" y="128" font-size="15" fill="#facc15" text-anchor="start">× 100</text><path d="M315 78V158" stroke="#facc15" stroke-width="2.5" fill="none" /><path d="M315 168l-6-12h12z" fill="#facc15"/><text x="305" y="128" font-size="15" fill="#facc15" text-anchor="end">× 100</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M85 78V199H248"/></circle><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M150 49H315V168"/></circle></svg>
```

A definição tem três obrigações, e a mais lembrada é só a primeira: nome, **valor** e **recusa**. Comece pelo valor. Quem escreveu `int(valor * 100)` no lugar de `round` tem um defeito que quase nenhum teste casual pega.

```python rodar
def cortar(valor):
    return int(valor * 100)


def arredondar(valor):
    return round(valor * 100)


def erradas(conta, ate):
    return [c / 100 for c in range(ate + 1) if conta(c / 100) != c]


for conta in [cortar, arredondar]:
    lista = erradas(conta, 10_000)
    print(conta.__name__, len(lista), "erradas; primeiras:", lista[:4])
```

De 10.001 quantias até 100 reais, 573 perdem um centavo com o corte, e a primeira é 0,29. O motivo é que 0,29 não tem representação exata em binário: o produto fica um pouco abaixo de 29, e `int` corta. Com `round`, nenhuma erra. Dez mil exemplos ainda não são todos; esta conta cobre o resto.

::: teorema O arredondamento devolve os centavos certos
Seja $c$ um inteiro entre 0 e $2^{50}$ e seja $x$ o número de ponto flutuante de 64 bits mais próximo de $c/100$. Então `round(x * 100)` é exatamente $c$.
:::

::: demonstracao
Em ponto flutuante de 64 bits, cada operação arredonda com erro relativo de no máximo $u = 2^{-53}$. Logo $x = \frac{c}{100}(1+\delta_1)$, e o produto calculado é $y = 100x(1+\delta_2) = c(1+\delta_1)(1+\delta_2)$, com $\lvert\delta_1\rvert, \lvert\delta_2\rvert \le u$. O erro é
$$ \lvert y - c\rvert \le c(2u+u^2) \le 2^{50}(2^{-52}+2^{-106}) = 2^{-2} + 2^{-56} < \frac{1}{2}. $$
O inteiro mais próximo de $y$ é $c$. Para $c = 0$, tudo é zero.
:::

A hipótese importa: $x$ é *uma* quantia convertida uma vez. Se o valor chega como soma de muitas parcelas em ponto flutuante, os erros se acumulam, e a garantia some. O remédio é guardar dinheiro em centavos inteiros ou em decimal, e deixar a conversão para a borda.

## O que os tipos não veem: a ordem das chamadas
Um cartão mais novo pede que a sessão seja aberta antes de debitar. Nome e unidade estão certos, e mesmo assim falta algo.

```python rodar
class CartaoNovo:
    def __init__(self):
        self.aberta = False
        self.extrato = []

    def abrir(self):
        self.aberta = True

    def debitar_centavos(self, centavos):
        if not self.aberta:
            raise RuntimeError("sessão fechada")
        self.extrato.append(centavos)

    def fechar(self):
        self.aberta = False


class SoTraduz:
    def __init__(self, novo):
        self.novo = novo

    def debitar(self, valor):
        self.novo.debitar_centavos(round(valor * 100))


class TraduzEOrdena(SoTraduz):
    def debitar(self, valor):
        self.novo.abrir()
        try:
            super().debitar(valor)
        finally:
            self.novo.fechar()


for Adaptador in [SoTraduz, TraduzEOrdena]:
    novo = CartaoNovo()
    try:
        Adaptador(novo).debitar(6)
        print(Adaptador.__name__, novo.extrato, "aberta:", novo.aberta)
    except RuntimeError as erro:
        print(Adaptador.__name__, "falhou:", erro)
```

Yellin e Strom estudaram esse caso. Eles acrescentam à interface as restrições de ordem, que chamam de *protocolo*, e mostram que comparar protocolos descobre uma classe de erros que o sistema de tipos sozinho não acha. Também definem o que é um adaptador bem formado e geram adaptadores a partir de uma descrição da correspondência entre as interfaces [@yellin1997].

O `finally` do segundo adaptador é parte da correção: sem ele, uma cobrança que falha deixa a sessão aberta, e a próxima chamada encontra um estado que a interface antiga nunca produzia. A pergunta para revisar um adaptador é: *que estados o objeto novo tem e o antigo não tinha?* Cada um deles precisa de um dono, e o dono é o adaptador.

## A factory guarda uma lista, e a lista pode estar incompleta
O dicionário `CARTOES` da solução é um conjunto fechado: quem abre o arquivo vê todos. A versão aberta deixa cada classe se inscrever.

```python rodar
FABRICAS = {}


def fabrica(nome):
    def guardar(classe):
        if nome in FABRICAS:
            raise ValueError(f"nome repetido: {nome}")
        FABRICAS[nome] = classe
        return classe

    return guardar


def criar(nome):
    if nome not in FABRICAS:
        raise ValueError(f"desconhecido: {nome}; há {sorted(FABRICAS)}")
    return FABRICAS[nome]()


@fabrica("rua")
class Cartao:
    pass


print(type(criar("rua")).__name__)
try:
    criar("teste")
except ValueError as erro:
    print(erro)


@fabrica("teste")
class CartaoFalso:
    pass


print(type(criar("teste")).__name__)
```

O comportamento da última parte é o que interessa. `teste` não existia, e passou a existir quando a linha com `@fabrica("teste")` foi *executada*. Em um projeto real, essa linha está em outro arquivo, e o arquivo precisa ser importado por alguém. Se ninguém o importar, a classe está escrita, revisada e fora da lista. Por isso a mensagem de erro mostra o que há: ela é a única pista.

A troca é a mesma das tarifas. O dicionário escrito à mão obriga a editar um arquivo e mostra tudo. O registro automático não obriga a editar nada e depende de um efeito invisível. A aula [aula:explicito] trata dessa preferência. Para dois cartões, o dicionário vence. O registro começa a valer quando quem acrescenta casos não pode mexer no seu código, como em um sistema de extensões.

# quebre
## Três estratégias que viraram uma
Quem descobre que tarifa é função logo quer criar várias em um laço.

```python rodar
tarifas = {}
for nome, desconto in [("idoso", 6), ("estudante", 3), ("domingo", 1)]:
    tarifas[nome] = lambda valor: valor - desconto
print({nome: cobrar(6) for nome, cobrar in tarifas.items()})


def com_desconto(desconto):
    return lambda valor: valor - desconto


for nome, desconto in [("idoso", 6), ("estudante", 3), ("domingo", 1)]:
    tarifas[nome] = com_desconto(desconto)
print({nome: cobrar(6) for nome, cobrar in tarifas.items()})
```

Na primeira versão, as três tarifas cobram 5. As funções não guardam o *valor* de `desconto`: guardam o acesso à variável, e quando são chamadas o laço já terminou com 1. É a hipótese do teorema, "as variáveis capturadas não mudam depois", violada. O conserto cria uma função para cada volta, com a sua própria variável. Não aparece erro nenhum, e um teste que só confere a última tarifa passa.

## Um adaptador que faltou custou uma sonda
Em setembro de 1999, a sonda Mars Climate Orbiter se perdeu ao chegar a Marte. O programa que calculava o efeito de pequenas manobras entregava os impulsos em libras-força segundo. O programa de navegação os lia como newtons segundo, que era o combinado no documento de interface. O efeito foi subestimado 4,45 vezes [@nasa1999, p. 16].

A comissão que investigou apontou como causa-raiz o uso da unidade errada no arquivo [@nasa1999, p. 7]. O detalhe que interessa a esta aula: **a interface estava escrita e correta**. O formato encaixava, os números eram plausíveis, e nada no arquivo dizia a unidade. A recomendação foi verificar o uso coerente de unidades e auditar o cumprimento da especificação em todos os dados trocados [@nasa1999, p. 16].

Não seria honesto dizer que um adapter teria salvado a missão. A comissão listou outras causas que contribuíram, entre elas um erro no modelo das variações de velocidade que passou sem ser notado e uma manobra de correção que não foi feita [@nasa1999, p. 7]. O que o caso mostra é que a parte difícil do adaptador é o significado, e que ele merece um teste com um valor conhecido dos dois lados.

## O dublê que aceita o que o real recusa
A factory da aula entrega um cartão falso em teste. O falso é uma segunda implementação do mesmo contrato, e pode divergir.

```python rodar
class Real:
    def __init__(self):
        self.total = 0

    def debitar(self, valor):
        if valor <= 0:
            raise ValueError("valor precisa ser positivo")
        self.total += round(valor * 100)


class FalsoSolto:
    def __init__(self):
        self.total = 0

    def debitar(self, valor):
        self.total += round(valor * 100)


def respeita(Cartao):
    cartao = Cartao()
    cartao.debitar(6)
    if cartao.total != 600:
        return "total errado"
    for ruim in [0, -6]:
        try:
            cartao.debitar(ruim)
            return f"aceitou {ruim}"
        except ValueError:
            pass
    return "cumpre o combinado"


for Cartao in [Real, FalsoSolto]:
    print(Cartao.__name__, "->", respeita(Cartao))
```

O falso aceita debitar zero. Todos os testes passam com ele, e o erro aparece na rua. O conserto é rodar o **mesmo** conjunto de verificações contra as duas classes, que é o assunto de [aula:substituir]. Sem isso, uma factory de teste é uma forma organizada de testar outro programa.

## Padrões reduzem defeitos? Depende de qual, e a causa não está provada
Na mesma tese em que repetiu o experimento, Vokáč acompanhou por três anos um produto comercial em C++ de 500 mil linhas e comparou, semana a semana, as classes que participavam de padrões com as demais [@vokac2004, p. 139].

| Padrão | Razão de chances de defeito | Intervalo de 95% |
|---|---|---|
| factory | 0,63 | 0,51 a 0,77 |
| template method | 0,72 | 0,52 a 1,00 |
| observer | 1,55 | 1,26 a 1,91 |

Os valores estão na página 161 e já descontam o tamanho da classe [@vokac2004, p. 161]. Classes ligadas a uma factory tinham menos defeitos. É tentador ler "use factory e tenha menos defeitos", e o autor avisa que a correlação não garante causa [@vokac2004, p. 160]. A explicação dele vai em outro sentido: factory é usada em trechos mais compactos e menos ligados entre si, e observer, em trechos centrais e complicados [@vokac2004, p. 139]. O padrão seria um **sinal** do tipo de código, e não um remédio.

Há uma contradição dentro da própria tese, e o autor a aponta: observer foi bem no experimento e mal no produto [@vokac2004, p. 35]. Os dois resultados podem ser verdadeiros. No laboratório, o programa tinha 441 linhas. No produto, o mesmo padrão ligava partes grandes do sistema.

## Especialistas também não acham que ajudam em tudo
Khomh e Guéhéneuc pediram a 20 pessoas com longa experiência que avaliassem o efeito de cada padrão sobre a qualidade [@khomh2008, p. 6]. A tabela mostra a parte que respondeu "positivo" para os padrões desta aula.

| Padrão | Estender | Reutilizar | Compreender |
|---|---|---|---|
| strategy | 77% | 42% | 69% |
| adapter | 50% | 67% | 50% |
| abstract factory | 100% | 46% | 38% |
| factory method | 73% | 60% | 45% |

Os números são das tabelas 4 a 6 [@khomh2008, p. 10 a 12]. Todos veem ganho de extensão em abstract factory, e pouco mais de um terço vê ganho de compreensão. É o mesmo retrato do experimento de Ellis, por outro caminho. São opiniões de poucas pessoas, e cada célula tem menos de vinte respostas.

A tese de Cheng Zhang ouviu mais gente: 206 respostas aproveitáveis, na maioria de pessoas experientes, somadas a um mapeamento com 20 estudos primários [@zhang2011, resumo]. Ela confrontou as promessas feitas em nome dos padrões com a evidência. Encontrou apoio para "dão um vocabulário comum" e "encorajam boas práticas". Não encontrou apoio para "melhoram a habilidade de novatos". Para "aumentam produtividade e qualidade", os estudos se contradizem [@zhang2011, p. 200]. Só poucas pessoas tinham usado padrões na fase de manutenção [@zhang2011, p. 200], que é justamente onde a promessa de flexibilidade teria de aparecer.

::: debate Na dúvida, padrão ou código direto?
**Padrão.** Prechelt e colegas, depois de achar resultados nos dois sentidos, recomendam o padrão como escolha inicial quando não há motivo claro para o contrário, porque requisitos inesperados aparecem com frequência [@prechelt2001, p. 1143].

**Com cautela.** Khomh e Guéhéneuc concluem que padrões podem atrapalhar a manutenção e devem ser usados com cuidado [@khomh2008, p. 1].

**Depende de quem vai manter.** Vokáč e Krein apontam o conhecimento do leitor como a variável que decide [@vokac2004, p. 93; @krein2015].
:::

Esta aula fica com a terceira posição e acrescenta a conta: quando adiar custa pouco, a escolha inicial é o código direto. A recomendação de Prechelt nasceu de programas em C++, em que transformar um `switch` em classes depois custa caro. Em Python, para strategy, custa pouco. É uma inferência da aula, e nenhum dos experimentos a testou.

## Dezessete comentários sobre um `if`
Quando especialistas discordam em uma tabela, a discordância é um dado. Em uma revisão de código, ela vira uma relação entre duas pessoas, e uma delas costuma ter mais anos de casa. A empresa de manutenção de elevadores desta história é inventada.

Vicente está no time há um ano. Ele manda para revisão 38 linhas: um elevador avisa a central quando há problema na porta ou no motor, e um `if` escolhe a mensagem. Dalila, com doze anos de experiência, comenta: "isso pede uma strategy, com factory". Vicente pergunta se precisa. Ela responde: "é o jeito certo". Outros comentários seguem: nome de variável, ordem dos métodos, aspas.

São 17 comentários em seis dias. Vicente refaz tudo, e o código passa a ter 112 linhas. Um terceiro colega entra na conversa: "por que tanta classe para dois casos?". Vicente pensa em desistir da mudança. Um elevador com defeito na porta continua avisando por telefone.

### O que cada um trouxe para a conversa
Dalila já manteve um programa em C++ com quarenta casos em um `switch`. Cada tipo novo levava uma semana e quebrava outro. O comentário dela é uma lembrança, escrita como lei. Vicente quer ver a mudança no ar, e não sabe se discordar vai parecer arrogância. Ele obedeceu ao que não entendeu, e o time perdeu a pergunta que ele tinha.

Pavlína Wurzel Gonçalves, Gül Çalıklı e Alberto Bacchelli entrevistaram 22 pessoas sobre conflitos em revisão. Todas menos uma tinham vivido algum [@goncalves2022, p. 12 da versão do arXiv]. Uma parte importante era sobre legibilidade e estilo, e uma das pessoas descreveu colegas que tratam o gosto pessoal como se fosse o da empresa inteira [@goncalves2022, p. 13 da versão do arXiv]. A experiência cria hierarquia: quem começa costuma aceitar, e quem tem mais tempo pode ficar rígido. Com isso, o conhecimento novo se perde [@goncalves2022, p. 19 e 20 da versão do arXiv].

O mesmo estudo impede a conclusão apressada de que conflito é defeito. Várias pessoas o descreveram como útil, e uma lembrou que revisão sem tensão nenhuma também pode ser revisão que não aconteceu [@goncalves2022, p. 12 da versão do arXiv]. São entrevistas, com gente que os autores alcançaram pela própria rede. Elas mostram o que existe, e não com que frequência.

### Uma pergunta separa gosto de motivo
A pergunta é: **que caso, de hoje ou já marcado, dá errado com o código como está?**

| Comentário | Caso que dá errado | Destino |
|---|---|---|
| usar strategy e factory | nenhum: a central não prevê tipo novo neste ano | fica anotado, com o gatilho "terceiro tipo" |
| trocar aspas e ordem dos métodos | nenhum | vai para o formatador automático, e ninguém mais comenta |
| o `else` trata qualquer outro tipo como motor | aviso com tipo `cabo` chama a equipe errada | corrige agora |

A terceira linha estava no meio dos 17 comentários, com o mesmo tom dos outros. Era o único defeito, e Dalila o viu. **O gosto escondeu o achado.** Vicente respondeu às aspas e não percebeu o `else`.

A conta da aula encerra a primeira linha. Em Python, criar a variação depois custa quase o mesmo que agora. Então esperar nunca é pior. Dalila não estava errada sobre o passado: no programa em C++, mudar depois custava caro. O que mudou foi o $M$.

### O combinado, e o que se perde com ele
O time adota três marcas nos comentários: **bloqueia**, com o caso que dá errado; **sugiro**, com o motivo; **gosto**, que ninguém precisa responder. Só a primeira impede a entrada.

Há um custo, e Dalila o nomeia: "às vezes eu sei que vai dar problema e não sei dizer qual". Experiência chega primeiro como incômodo. Se só o que tem caso pronto vale, uma parte desse saber fica de fora. Por isso o "sugiro" precisa ser lido em voz alta uma vez por semana, com ela contando a história do `switch`. E Vicente perde um abrigo: não pode mais dizer que mudou porque mandaram.

::: exercicio Responda sem ceder nem brigar
Você recebeu "isso pede uma strategy, é o jeito certo", de alguém mais experiente. Você não vê motivo e pode estar errado. Escreva a resposta, em até cinco frases.
:::
::: solucao
Uma versão: "Quero entender o caso que você está vendo. Hoje são dois tipos, e a central não prevê outro neste ano. Pelo que calculei, trocar depois leva duas horas, o mesmo que agora. Se você já viu isso crescer de um jeito que eu não imagino, me conta, porque muda a decisão. Se não, deixo o `if` e anoto que o terceiro tipo pede a troca."

**Correção, de 0 a 5.** Pergunta pelo caso antes de contestar (1). Traz um fato e uma estimativa, e não outra preferência (2). Diz o que o faria mudar de ideia (1). Propõe um fim com gatilho, para o assunto não voltar toda semana (1). "Prefiro assim" vale zero, e "tudo bem, vou mudar" também: nos dois casos ninguém ficou sabendo o motivo.
:::

**Um degrau acima.** Uma principal lê os próprios comentários do mês e conta quantos traziam um caso. É um número desconfortável e só dela. Mateus, que lidera a área, mostrava no painel a média de comentários por revisão como sinal de cuidado. Dalila tinha a maior média. Ele pediu volume e recebeu volume, com o único defeito perdido lá dentro, enquanto o aviso da porta esperava seis dias.

## Padrões também envelhecem
Um padrão bem aplicado acumula, com os anos, métodos e ligações que não fazem parte dele. Isaac Griffith chama isso de sujeira de padrão (*design pattern grime*) e fez sete experimentos com 26 formas dela, em 16 tipos de padrão, medindo o efeito sobre manutenibilidade e dívida técnica [@griffith2021, resumo]. Em geral, quanto mais sujeira, maior a dívida estimada, com exceções por tipo [@griffith2021, p. 279 e 280].

O próprio autor relata o limite mais importante. A sujeira foi *injetada* por um programa, e ao comparar com sistemas reais apareceu uma distância entre o que se injeta e o que acontece [@griffith2021, resumo]. As medidas também vêm de um modelo de qualidade, e não de horas de trabalho.

::: limite O que falta saber
Os experimentos usaram tarefas de minutos ou poucas horas, em programas de centenas de linhas. Nenhuma fonte lida para esta aula mediu strategy ou adapter isoladamente em um experimento controlado. O que se diz aqui sobre esses dois se apoia na opinião de especialistas, no modelo e nas demonstrações, e não em tempo medido de manutenção.
:::

# agora
Os exercícios sobem de dificuldade. Tente cada um antes de abrir a solução.

::: exercicio Qual pressão?
Para cada situação, diga se há pressão, qual padrão responde a ela e o que você faria hoje.
1. O posto de saúde envia lembretes por SMS. A direção "talvez um dia" queira e-mail.
2. O coral recebe a lista de cantoras em uma planilha com colunas em outra ordem e datas no formato americano. A planilha vem de outra instituição.
3. O sistema da biblioteca precisa gravar em disco na produção e em memória nos testes.
4. A oficina calcula mão de obra de quatro modos, e cada filial pede um novo a cada dois meses.
:::

::: solucao
1. Não há pressão. Uma função `enviar_lembrete` que fala com o SMS resolve. Se o e-mail vier, trocar custa pouco.
2. Há: um formato que você não controla. Adapter, com nome, **valor** (a data!) e recusa. Teste com 3 de abril, em que dia e mês trocados passam sem erro.
3. Há: o objeto depende do ambiente. Factory, ou ainda menos: criar o objeto na entrada do programa e passá-lo como argumento.
4. Há: casos novos com ritmo, pedidos por pessoas diferentes. Strategy com funções em um dicionário.
:::

::: exercicio Preencha a tabela
Um programa tem 4 formas de pagamento e 3 operações (cobrar, estornar, imprimir). (a) Quantas células tem a tabela de Wadler? (b) Em uma organização com `if`, quantos lugares já escritos mudam ao acrescentar uma forma? E em uma com classes, ao acrescentar uma operação? (c) O que um teste pode verificar para que nenhuma célula seja esquecida?
:::

::: solucao
(a) $4 \times 3 = 12$.
(b) Com `if`, 3: uma vez em cada operação. Com classes, 4: um método em cada classe.
(c) Um teste percorre todos os pares de forma e operação e confere que nenhum cai no caso "desconhecido". Ele não diz se a célula está certa, e diz se existe. É barato e cobre o erro mais comum das duas organizações.
:::

::: exercicio Antes ou depois?
Preparar um adaptador hoje custa 3 dias. Carregá-lo sem uso custa 1 dia por ano, e a decisão será revista em 2 anos. Se o fornecedor mudar e não houver adaptador, a migração custa 20 dias. (a) Que chance de mudança em 2 anos justifica construir agora? (b) E se o código já chama o fornecedor em um lugar só, e a migração custar 4 dias?
:::

::: solucao
(a) $p^* = (3 + 2)/20 = 25\%$.
(b) $M = 4 \le 5 = F + C$. Esperar nunca é pior. Chamar o fornecedor em um lugar só já deu quase todo o benefício, sem nenhuma classe. Essa é uma saída frequente: reduza $M$ em vez de apostar em $p$.
:::

::: exercicio O adaptador na volta
O cartão novo devolve o saldo em centavos, e o código antigo espera `saldo()` em reais, com `SaldoInsuficiente` quando falta dinheiro. O novo devolve `-1` nesse caso. Liste as obrigações do adaptador e aponte a que um teste de caminho feliz não pega.
:::

::: solucao
Na ida: nome e valor vezes 100, com `round`. Na volta: dividir por 100 e trocar `-1` por `SaldoInsuficiente`. A perigosa é a última. Sem ela, o adaptador devolve `-0.01`, que é um número, segue adiante e pode ser somado a um total. Um valor especial que cabe no tipo do resultado normal é invisível para quem não o conhece. O teste que pega é o que provoca a falta de saldo no objeto novo.
:::

::: exercicio Quando classes ganham (nível de qualificação)
Há $n \ge 2$ casos e $m \ge 1$ operações. Cada mudança futura é um caso novo com probabilidade $q$ e uma operação nova com probabilidade $1-q$. Na organização com `if`, um caso novo toca $m$ lugares e uma operação nova toca 1. Na organização com classes, 1 e $n$. (a) Ache o valor de $q$ em que as duas empatam na próxima mudança. (b) O que acontece quando $m = 1$? (c) A decisão da aula, funções em um dicionário para uma única operação, está errada?
:::

::: solucao
(a) O custo esperado com `if` é $qm + (1-q)$ e com classes é $q + (1-q)n$. Classes ganham quando $q(m-1) > (1-q)(n-1)$, isto é,
$$ q > q^* = \frac{n-1}{n+m-2}. $$

(b) Com $m=1$, $q^* = 1$. A contagem de lugares **nunca** favorece as classes: com uma operação só, um caso novo também toca um lugar no `if`.

(c) A contagem não justifica a decisão, e a decisão não se apoia nela. O modelo mede *quantos* lugares mudam. A restrição da cooperativa é *quem* muda: pessoas diferentes pedem tarifas quase todo mês, e com o `if` todas editam a mesma função, com risco de uma quebrar a da outra. Separar as tarifas isola o teste e a revisão de cada uma. O exercício mostra um uso honesto de modelo: ele descartou um argumento que parecia bom e obrigou a dizer qual é o verdadeiro.

```python rodar
from fractions import Fraction as F


def esperado(forma, q, casos, operacoes):
    novo_caso, nova_operacao = (operacoes, 1) if forma == "if" else (1, casos)
    return q * novo_caso + (1 - q) * nova_operacao


def limiar(casos, operacoes):
    return F(casos - 1, casos + operacoes - 2)


for casos, operacoes in [(5, 1), (5, 2), (5, 5), (3, 8)]:
    q = limiar(casos, operacoes)
    iguais = [esperado(f, q, casos, operacoes) for f in ("if", "classe")]
    assert iguais[0] == iguais[1]
    print(casos, "casos,", operacoes, f"operações: classes ganham acima de {float(q):.0%}")
```
:::

::: experimento Roteiro de pesquisa para uma tarde
**Pergunta.** Os pontos de extensão do seu projeto foram usados?

**Método.** Liste as interfaces, classes abstratas, dicionários de estratégias e factories. Para cada um, conte quantas implementações de produção existem hoje (as de teste em separado) e, no histórico, quando a segunda apareceu.

**Medida.** A proporção com uma implementação só, e o tempo entre a criação do ponto e a segunda implementação.

**Ameaças.** Um ponto com uma implementação pode existir por causa dos testes, e isso é um motivo. Pontos removidos não aparecem na contagem de hoje. O histórico pode ter começado depois do projeto.

**O que fazer com o resultado.** A proporção de pontos que receberam a segunda implementação é uma estimativa de $p$ para a sua equipe. Use-a na conta do primeiro teorema, no lugar do palpite.
:::

# lembrar
## Modelos de linguagem reconhecem padrões? Depende do que se mede
::: debate Três medidas, três retratos
**Pan e colegas: mal.** Pediram a modelos de linguagem que dissessem qual entre 12 padrões estava em arquivos de 48 repositórios. O melhor acertou 38,81% no total, com 53,33% em Java e no máximo 29,73% em Python. Singleton e factory eram os palpites mais frequentes quando o modelo errava [@pan2025, p. 2 e 3].

**Pandey e colegas: bem.** Usaram modelos menores para transformar código Java em vetores e classificaram cada trecho pelos vizinhos mais parecidos. O melhor chegou a F1 médio de 0,91 [@pandey2025, p. 1].

**Machado e colegas: a geração falha em um quinto dos casos.** Em 150 programas pedidos a três assistentes, com padrões de criação de objetos, a taxa de falhas críticas foi de 22,67% [@machado2025].
:::

Os números não se contradizem, porque as tarefas são diferentes. No segundo estudo, o classificador tinha exemplos rotulados de um conjunto selecionado de projetos Java. No primeiro, o modelo respondia sem exemplos, sobre arquivos de projetos variados. A diferença entre Java e Python combina com o argumento de Norvig: se em Python strategy é uma função passada adiante, há menos desenho para reconhecer. É uma hipótese desta aula, e os autores do estudo citam outras, como a sintaxe e a exposição no treinamento.

Para quem usa assistentes, a consequência é modesta. Nenhum dos três estudos perguntou se o padrão **devia** estar ali. Um assistente que gera uma factory correta para um produto só acertou a forma e errou a aula.

## Problemas em aberto
::: aberto A teoria que falta
Dez anos depois do seu estudo, Khomh e Guéhéneuc perguntaram onde estão as teorias que explicam o efeito dos padrões, e propuseram estudar quais padrões as pessoas usam de fato [@khomh2018].
**Pergunta.** Que mecanismo liga a forma de um padrão ao tempo de quem mantém?
**Método.** Prever, antes do experimento, o resultado de cada tarefa a partir de duas quantidades: quantos lugares mudam e quantos precisam ser lidos.
**Dado.** Os programas e tarefas de Prechelt, já repetidos em várias universidades.
**Ameaça.** Com tão poucas tarefas, uma teoria com dois parâmetros se ajusta a quase tudo. É preciso prever tarefas novas.
:::

::: aberto O leitor como variável
**Pergunta.** Quanto conhecimento de um padrão é preciso para que ele deixe de custar tempo? Krein mostrou que a experiência e o conhecimento resolvem boa parte das divergências entre estudos, para decorator [@krein2015]. Para strategy, adapter e factory, não encontramos nesta busca um estudo equivalente.
**Método.** Repetições pequenas e coordenadas em vários lugares, com o conhecimento medido antes por um teste, e não por autoavaliação.
**Ameaça.** Quem conhece padrões costuma ter mais experiência em tudo. As duas coisas precisam variar em separado.
:::

::: aberto Sugerir o padrão e avaliar se compensa
Beluzzo notou que as abordagens que encontrou na literatura para inserir padrões não avaliavam antes se o padrão traria benefício, e construiu uma que mostra métricas de qualidade ao lado de cada sugestão [@beluzzo2018].
**Pergunta.** Métricas calculadas antes da mudança preveem o esforço das mudanças seguintes?
**Método.** Aplicar a sugestão a uma versão antiga de um projeto e comparar quantos lugares as mudanças reais posteriores teriam tocado com e sem o padrão.
**Ameaça.** Métricas de acoplamento e tamanho mudam por construção quando se cria uma classe, o que as torna um juiz parcial.
:::

## O que faria esta aula mudar de opinião
**"Strategy em Python cabe em uma função" e "as duas formas calculam o mesmo".** Está demonstrado, nas condições do teorema. Nenhum estudo muda isso.

**"Primeiro a pressão, depois o padrão".** Segue do modelo quando mudar depois custa pouco. Um estudo que medisse o custo real de introduzir strategy, adapter e factory mais tarde, em projetos Python, e achasse valores altos, inverteria o conselho para esses casos.

**"Um padrão custa leitura".** É a afirmação com mais apoio experimental, e a que mais depende de quem lê. Em uma equipe em que todas as pessoas conhecem o vocabulário, o custo pode sumir, e o nome do padrão vira economia de explicação.
