# ideia
## Uma borda é fina quando tudo o que ela faz pode ser desfeito
Você já viu que a borda traduz e o núcleo decide. Falta uma definição que permita conferir isso em um código que você nunca leu.

::: definicao Borda e núcleo
Um **núcleo** é uma função $f$ que recebe um pedido já entendido, de um conjunto $D$, e devolve uma decisão. Uma **borda** $i$ é formada por duas traduções. A leitura $\ell_i$ transforma o que chegou pelo canal (texto de endereço, argumentos de terminal, dicionário) em um elemento de $D$, ou recusa. A apresentação $a_i$ transforma a decisão na forma que o canal entende. A borda é **fina** quando o canal inteiro é a composição $a_i \circ f \circ \ell_i$ e nem $\ell_i$ nem $a_i$ dependem da regra.
:::

No programa da aula, o conjunto $D$ é o par idade e adulto. A leitura da página é a conversão do FastAPI. A leitura do comando é a do `argparse`. A ferramenta quase não tem leitura: ela abre o dicionário e passa adiante. Guarde esse "quase não tem", porque ele vai produzir uma falha real mais à frente.

A definição dá um teste mental. Troque a regra de 12 para 10 anos. Se alguma linha de $\ell_i$ ou de $a_i$ precisar mudar, a regra vazou.

## Três autores chegam à mesma fronteira por medos diferentes
A ideia de separar a regra de quem a aciona é antiga, e cada autor a defende por um motivo. O motivo muda o que cada um aceitaria deixar na borda.

**Cockburn teme não conseguir testar nem automatizar.** No texto de 2005, ele descreve a lógica de negócio que se infiltra na interface e lista três prejuízos: os testes passam a depender de detalhes visuais, o sistema acionado por pessoas não pode virar um processamento em lote, e outro programa não consegue acioná-lo [@cockburn2005]. Ele observa ainda que criar mais uma camada com a promessa de não pôr regra nela costuma falhar, porque nada detecta a quebra da promessa.

**Fowler teme a duplicação.** O padrão que ele chama de camada de serviço parte de um fato: sistemas de empresa têm várias entradas (telas, cargas de dados, integrações) que precisam das mesmas operações. Escrever a interação em cada uma repete muito código. A camada de serviço define a fronteira e o conjunto de operações disponíveis, e também controla a transação [@fowlerservice].

**Evans teme perder o modelo de vista.** Quando o código do domínio se espalha pela tela e pelo banco, uma mudança superficial na interface pode alterar uma regra, e mudar uma regra exige rastrear código de tela e de banco. O objetivo que ele põe acima dos outros é o isolamento, e ele próprio diz que a arquitetura hexagonal pode servir tão bem quanto camadas, ou melhor [@evans2015, p. 10].

| Autor | O que dói | Pergunta que ele faria ao seu código |
|---|---|---|
| Cockburn | Não dá para acionar sem a tela | Um teste consegue pedir isto sem abrir nada? |
| Fowler | A mesma interação escrita várias vezes | Quantas entradas repetem estes passos? |
| Evans | A regra some no meio do resto | Onde eu leio esta regra inteira? |

Os três concordam no desenho desta aula, e a diferença aparece nos casos de fronteira. Abrir e fechar a transação é núcleo para Fowler. Para uma leitura estrita de Evans, é tarefa de aplicação, e o domínio não deveria saber dela. Na prática, muitos sistemas têm duas partes dentro do que esta aula chama de núcleo: a operação (busca, decide, grava) e a regra pura. A aula de [aula:hexagonal] trata do lado de baixo, o do banco. Aqui importa o lado de cima.

## Discordância entre canais tem só duas causas
A definição serve para provar algo útil para quem investiga um defeito.

::: teorema Paridade entre bordas finas
Suponha que as bordas $i$ e $j$ sejam finas e usem a mesma versão do núcleo $f$, com os mesmos dados. Se as entradas $x$ e $y$ são lidas como o mesmo pedido, $\ell_i(x) = \ell_j(y)$, então os dois canais tomam a mesma decisão.
:::

::: demonstracao
Chame de $d$ o pedido comum. O canal $i$ calcula $f(\ell_i(x)) = f(d)$ antes de apresentar. O canal $j$ calcula $f(\ell_j(y)) = f(d)$. Como $f$ é a mesma função, com os mesmos dados, as duas decisões são iguais. A apresentação muda a forma e, por não depender da regra, não muda a decisão.
:::

O resultado parece pequeno. O valor está na versão ao contrário: **se dois canais discordam, então ou alguma borda não é fina, ou as leituras divergiram, ou a versão e os dados do núcleo não eram os mesmos.** A terceira hipótese some quando tudo é publicado junto, que é o preço aceito na decisão desta aula. Sobram duas, e elas pedem consertos diferentes:

- **Regra repetida.** Alguém copiou a decisão para dentro da borda. É a falha da parte "quebre" desta aula.
- **Leitura divergente.** Ninguém copiou nada. O mesmo texto virou dois pedidos diferentes.

A primeira é famosa. A segunda passa despercebida, porque quem procura por um `if` repetido não a encontra. O catálogo público de fraquezas CWE dá um nome a ela, conflito de interpretação: dois produtos tratam a mesma entrada de modos diferentes, e um age com base em uma ideia errada sobre o estado do outro [@cwe436].

```svg alt="Em cima, a mesma idade 12 passa pela regra maior ou igual a 12 e pela cópia maior que 12, e as respostas são pode e não pode. Embaixo, o mesmo texto false é lido como não e como sim antes de chegar a uma regra só" legenda="Duas doenças com o mesmo sintoma. Em cima, a regra foi escrita duas vezes. Embaixo, a regra é única e a diferença nasceu antes dela, na leitura."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#facc15">regra repetida</text><rect x="12" y="40" width="92" height="44" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="58.0" y="67.5" font-size="15" text-anchor="middle" fill="#e6edf3">idade 12</text><rect x="12" y="104" width="92" height="44" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="58.0" y="131.5" font-size="15" text-anchor="middle" fill="#e6edf3">idade 12</text><rect x="140" y="40" width="110" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="195.0" y="67.5" font-size="15" text-anchor="middle" fill="#e6edf3">regra ≥ 12</text><rect x="140" y="104" width="110" height="44" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="195.0" y="131.5" font-size="15" text-anchor="middle" fill="#e6edf3">cópia &gt; 12</text><rect x="290" y="40" width="98" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="339.0" y="67.5" font-size="15" text-anchor="middle" fill="#e6edf3">pode</text><rect x="290" y="104" width="98" height="44" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="339.0" y="131.5" font-size="15" text-anchor="middle" fill="#e6edf3">não pode</text><path d="M104 62L129.0 62.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(129.0 62.0) rotate(0.0)"/><path d="M250 62L279.0 62.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(279.0 62.0) rotate(0.0)"/><path d="M104 126L129.0 126.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(129.0 126.0) rotate(0.0)"/><path d="M250 126L279.0 126.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(279.0 126.0) rotate(0.0)"/><path d="M12 170H388" stroke="#94a3b8" stroke-dasharray="6 6" stroke-width="2"/><text x="200" y="196" font-size="15" text-anchor="middle" fill="#facc15">leitura divergente</text><rect x="12" y="212" width="92" height="44" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="58.0" y="239.5" font-size="15" text-anchor="middle" fill="#e6edf3">&quot;false&quot;</text><rect x="12" y="272" width="92" height="44" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="58.0" y="299.5" font-size="15" text-anchor="middle" fill="#e6edf3">&quot;false&quot;</text><rect x="140" y="212" width="110" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="195.0" y="239.5" font-size="15" text-anchor="middle" fill="#e6edf3">lê: não</text><rect x="140" y="272" width="110" height="44" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="195.0" y="299.5" font-size="15" text-anchor="middle" fill="#e6edf3">lê: sim</text><rect x="290" y="212" width="98" height="104" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="339.0" y="260.0" font-size="15" text-anchor="middle" fill="#e6edf3">uma</text><text x="339.0" y="279.0" font-size="15" text-anchor="middle" fill="#e6edf3">regra só</text><path d="M104 234L129.0 234.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(129.0 234.0) rotate(0.0)"/><path d="M250 234L279.0 234.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(279.0 234.0) rotate(0.0)"/><path d="M104 294L129.0 294.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(129.0 294.0) rotate(0.0)"/><path d="M250 294L279.0 294.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(279.0 294.0) rotate(0.0)"/></svg>
```

## Vizinhos com que a borda fina é confundida
**Borda fina não é borda sem trabalho.** Ler bem uma entrada pode exigir dezenas de linhas. O que define a espessura é a presença da regra, e não a contagem de linhas.

**Núcleo único não é serviço único.** Um núcleo pode ser uma biblioteca usada por três programas. Transformá-lo em serviço é outra decisão, com o preço que a aula [aula:chamardireto] calcula.

**Validar não é decidir.** "A idade precisa ser um número inteiro" é forma. "Quem tem menos de 12 anos precisa de um adulto" é regra. Entre as duas há uma zona cinzenta: "a idade não pode ser negativa" é forma ou regra? A parte das linhas dá um critério.

# imagine
## O quadro na parede acerta na regra e esconde a leitura
A imagem da piscina acerta no essencial: um quadro só, consultado por todos, não envelhece em um dos cantos.

Ela esconde a outra metade do problema. Imagine que o telefone receba a frase "ele faz 12 no sábado", que o portão peça um documento e que o quiosque tenha um botão de 0 a 99. Os três olham o mesmo quadro, e mesmo assim podem responder diferente, porque entenderam idades diferentes. O quadro garante a regra. Ninguém ali garante a escuta.

Ela engana em mais um ponto. No prédio, há uma pessoa em cada posto, com bom senso para estranhar uma idade de 200 anos. No programa, a borda aceita o que você mandou aceitar.

# preveja
## "Três programas que usam `int` entendem os mesmos números"
Esse palpite é razoável e está errado. As leituras da página e do comando prometem um número inteiro. Antes de rodar, diga quais destes seis textos as duas aceitam: `11`, ` 11` com espaço, `1_1`, `11.0`, `١١` (onze em algarismos arábico-índicos) e `11 anos`.

```python rodar
import argparse
from pydantic import TypeAdapter, ValidationError

pagina = TypeAdapter(int)
leitor = argparse.ArgumentParser(exit_on_error=False)
leitor.add_argument("idade", type=int)


def pela_pagina(texto):
    try:
        return pagina.validate_python(texto)
    except ValidationError:
        return "recusa"


def pelo_comando(texto):
    try:
        return leitor.parse_args([texto]).idade
    except argparse.ArgumentError:
        return "recusa"


print("texto     página   comando")
for texto in ["11", " 11", "1_1", "11.0", "١١", "11 anos"]:
    print(f"{texto!r:<9} {pela_pagina(texto)!s:<8} {pelo_comando(texto)}")
```

Elas concordam em quatro e discordam em dois. A página aceita `11.0` e recusa `١١`. O comando faz o contrário. As duas aceitam `1_1` como onze, o que surpreende quem nunca viu o Python tratar o sublinhado como separador de dígitos.

Nenhuma está com defeito. A documentação do Pydantic, a biblioteca que o FastAPI usa para ler parâmetros, publica uma tabela de conversões no modo permissivo e no modo estrito [@pydantictabela]. O `argparse` chama a função que você passou, aqui o `int` do Python. São duas gramáticas para "número inteiro", e ninguém do projeto escolheu nenhuma delas.

## "O valor falso chega como falso"
Agora o campo do adulto. A página lê um texto. A ferramenta do agente recebe um dicionário e o abre com `**`, como no programa da aula. Uma criança de 11 anos está sozinha, e o texto diz isso.

```python rodar
from pydantic import TypeAdapter, ValidationError


def pode_nadar(idade, com_adulto=False):
    return idade >= 12 or com_adulto


def pela_pagina(texto):
    try:
        return bool(pode_nadar(11, TypeAdapter(bool).validate_python(texto)))
    except ValidationError:
        return "recusa"


def pela_ferramenta(texto):
    return bool(pode_nadar(**{"idade": 11, "com_adulto": texto}))


for texto in ["true", "false", "no", "não"]:
    print(f"{texto!r:<8} página: {pela_pagina(texto)!s:<7} ferramenta: {pela_ferramenta(texto)}")
```

Leia a segunda linha. O texto `"false"` faz a página recusar a entrada e faz a ferramenta **liberar a criança**. O motivo: em Python, qualquer texto que não seja vazio conta como verdadeiro em um `or`. A regra é a mesma, está em um lugar só, e a resposta é o oposto da correta.

A documentação do `argparse` avisa do mesmo tropeço: usar `bool` como conversor transforma `"False"` em `True`, porque só o texto vazio vira falso [@argparse]. Um modelo de linguagem que preencha o campo com o texto `"false"`, em vez do valor booleano, cai exatamente aqui. O programa curto da aula tem esse defeito: ele confia que os tipos do dicionário já estão certos. A parte das linhas conserta.

# rodar
## Quanto tempo duram três cópias iguais
A parte curta diz que uma cópia esquecida envelhece. Dá para pôr números nisso, com um modelo pequeno e honesto sobre o que supõe.

Há $c$ canais, um deles é o original e os outros $c - 1$ têm uma cópia da regra. A cada mudança da regra, a equipe esquece cada cópia com probabilidade $q$, sem relação entre os esquecimentos, e nunca volta para corrigir. A chance de todos os canais ainda concordarem depois de $m$ mudanças é

$$ P(c, m) = (1 - q)^{(c-1)\,m} $$

```python rodar
def em_dia(copias, esquece, mudancas):
    return (1 - esquece) ** ((copias - 1) * mudancas)


print("mudanças   2 canais   3 canais   5 canais")
for mudancas in (1, 5, 10, 20):
    linha = [f"{em_dia(c, 0.05, mudancas):>8.0%}" for c in (2, 3, 5)]
    print(f"{mudancas:>8}", *linha)
```

Com 5% de esquecimento, um número inventado para a conta, três canais ainda concordam depois de dez mudanças em 36% dos casos. O expoente mostra a parte que não depende do número escolhido: canais e mudanças se **multiplicam**. Acrescentar um canal a uma regra que muda toda hora custa mais do que acrescentá-lo a uma regra parada.

O modelo é pessimista em um ponto, porque equipes descobrem e corrigem cópias. E é otimista em outro, porque supõe que alguém sabe quantas cópias existem.

## O que se mediu em sistemas de verdade
**Entre a tela e o servidor.** Alkhalaf e colegas construíram uma ferramenta que transforma a validação do navegador e a do servidor em autômatos e compara os dois. Das sete aplicações, uma tinha duas entradas em que o servidor aceitava textos que a tela recusava, o caso perigoso. Os desencontros do outro tipo, em que a tela aceita algo que o servidor recusa, passaram de duzentos, e 141 vinham de uma aplicação que não validava nada na tela [@alkhalaf2012, p. 9]. O estudo é pequeno e os autores o chamam de preliminar.

**Entre o aplicativo de celular e o servidor.** Mendoza e Gu extraíram de 10.000 aplicativos gratuitos as regras de entrada que o aplicativo impõe e montaram pedidos que as violavam. Sinalizaram 4.562 aplicativos. Em uma amostra de mil pedidos inválidos, um por aplicativo sinalizado, 884 foram aceitos pelo servidor [@mendoza2018, p. 9]. Leia o número com cuidado: ele vale para aplicativos **já sinalizados**, e um pedido aceito não prova que houve dano. O que ele mostra é que a regra vivia só na tela.

**Entre a aplicação e o banco.** Yang e colegas estudaram 12 aplicações conhecidas feitas com Ruby on Rails. Entre 114 problemas reais ligados a restrições de dados, 21% nasceram de restrições diferentes em lugares diferentes. Nas versões atuais, as ferramentas deles acharam 133 casos em que a aplicação e o banco impunham limites que se contradiziam [@yang2020, p. 1]. Nem toda contradição é igual: em 84 delas a aplicação era a mais rigorosa, o que pode até ser proposital, e em 4 era o banco, o caso em que a pessoa preenche um campo permitido e recebe uma falha [@yang2020, p. 9]. Os autores concluem que a inconsistência é provavelmente inevitável se depender do esforço manual [@yang2020, p. 5].

Três pesquisas, três pares de canais, o mesmo desenho: duas validações que deveriam ser uma. Nenhuma delas mediu bordas de agente, que são o canal mais novo.

## O agente é a borda em que a cópia mora em um texto
Quando a ferramenta de um agente não confere a regra, a equipe costuma escrever a regra nas instruções do modelo. É uma cópia como as outras, com uma diferença: ela está em português corrido, e quem a executa acerta com alguma probabilidade.

O banco de testes τ-bench simula atendimento em loja e em companhia aérea. O agente recebe a política em texto e um conjunto de ferramentas. Algumas restrições estão programadas nas ferramentas. Outras, não, e dependem do agente [@yao2024, p. 3]. Em uma análise manual de falhas do melhor modelo daquele momento na loja, um quarto era decisão errada diante da política [@yao2024, p. 7-8].

Um estudo de 2026 isolou o que interessa a esta aula. Reddy, Challaram e Basu separam dois tipos de ferramenta: a **permissiva**, que executa qualquer chamada bem formada, e a que **impõe as próprias condições**. No domínio aéreo, de ferramentas permissivas, 78% das falhas de um modelo barato eram estados errados e silenciosos: a ferramenta executou o proibido e ninguém acusou erro. Pôr uma verificação determinística antes da gravação elevou o acerto de 29,6% para 42,0%. No domínio da loja, em que as ferramentas já se protegem, a mesma ideia não ajudou [@reddy2026, p. 1].

Dois detalhes do estudo merecem atenção. O primeiro é a constância. Exigindo cinco acertos em cinco tentativas da mesma tarefa, o modelo sozinho cai de 29,6% para 8,0%, e com as verificações fica em 26,0% [@reddy2026, p. 5]. Quem testou uma vez e viu funcionar não testou. O segundo é a mentira. Em uma tarefa em que a pessoa alega um motivo falso para cancelar, a versão com verificação acertou 16 de 16, e a versão sem ela, no máximo 1 de 16 [@reddy2026, p. 5]. A conversa convence um modelo. Não convence uma consulta ao banco.

A recomendação deles para esse segundo caso é a tese desta aula, vinda de outro campo: dispensar a verificação repetida, ou pôr a política dentro da ferramenta [@reddy2026, p. 6]. Os limites também importam. É um domínio positivo só, com um modelo principal, e os autores contam que uma das quatro verificações acertava em 5% dos disparos. Uma regra determinística errada erra sempre.

```svg alt="Dois caminhos lado a lado. À esquerda, o agente pede algo proibido, a ferramenta executa e fica um estado errado sem aviso. À direita, a ferramenta confere a regra, recusa, explica e nada muda" legenda="O mesmo pedido errado, duas ferramentas. Compare o que sobra no fim de cada coluna: um erro que ninguém vê ou uma recusa que dá para corrigir."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="100" y="26" font-size="15" text-anchor="middle" fill="#fb8b8b">permissiva</text><text x="300" y="26" font-size="15" text-anchor="middle" fill="#34d399">se protege</text><path d="M200 14V256" stroke="#94a3b8" stroke-dasharray="6 6" stroke-width="2"/><rect x="20" y="42" width="160" height="42" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="100.0" y="68.5" font-size="15" text-anchor="middle" fill="#e6edf3">agente pede errado</text><path d="M100 84L100.0 103.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(100.0 103.0) rotate(90.0)"/><rect x="220" y="42" width="160" height="42" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="300.0" y="68.5" font-size="15" text-anchor="middle" fill="#e6edf3">agente pede errado</text><path d="M300 84L300.0 103.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(300.0 103.0) rotate(90.0)"/><rect x="20" y="114" width="160" height="42" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="100.0" y="140.5" font-size="15" text-anchor="middle" fill="#e6edf3">executa</text><path d="M100 156L100.0 175.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(100.0 175.0) rotate(90.0)"/><rect x="20" y="186" width="160" height="62" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="100.0" y="213.0" font-size="15" text-anchor="middle" fill="#e6edf3">estado errado</text><text x="100.0" y="232.0" font-size="15" text-anchor="middle" fill="#e6edf3">sem aviso</text><rect x="220" y="114" width="160" height="42" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="300.0" y="140.5" font-size="15" text-anchor="middle" fill="#e6edf3">confere a regra</text><path d="M300 156L300.0 175.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(300.0 175.0) rotate(90.0)"/><rect x="220" y="186" width="160" height="62" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="300.0" y="213.0" font-size="15" text-anchor="middle" fill="#e6edf3">recusa e explica;</text><text x="300.0" y="232.0" font-size="15" text-anchor="middle" fill="#e6edf3">nada mudou</text></svg>
```

# linhas
## Onde termina a forma e começa a regra
A linha que separa leitura e decisão precisa de um critério que duas pessoas apliquem do mesmo jeito. Este é o da aula, montado a partir dos autores citados:

1. **Quem mudaria isto?** Se a resposta é uma portaria, um contrato ou a área de negócio, é regra e vai para o núcleo.
2. **Vale para um canal que ainda não existe?** Se sim, é regra. Se depende de o canal ser terminal ou página, é borda.
3. **O núcleo ficaria errado sem isto?** Se um pedido sem essa conferência levasse o núcleo a uma decisão absurda, o núcleo precisa conferir, mesmo que a borda já tenha conferido.

"A idade não pode ser negativa" passa no teste 2 e no teste 3. Por isso a solução do desafio da aula a põe no núcleo, com um erro próprio. "O texto precisa virar um número" falha no teste 2: um canal que já recebe números não precisa disso.

O terceiro teste tem um custo que convém assumir. Ele permite conferir duas vezes a mesma condição de **forma**: a borda, para responder bem; o núcleo, para se proteger. Isso não é a cópia perigosa enquanto a conferência da borda for derivada da mesma definição. A cópia perigosa é a escrita à mão em outro lugar.

## Ler tudo antes de decidir qualquer coisa
A pesquisa em segurança tem um nome para a borda grossa. Momot, Bratus, Hallberg e Patterson chamam de leitura espalhada o hábito de misturar conferências de entrada com o processamento, na esperança de que alguma delas pegue o caso ruim. O programa perde a capacidade de recusar a entrada inválida antes de agir [@momot2016, p. 3]. A recomendação deles é reconhecer a entrada inteira primeiro e só então deixar a lógica da aplicação começar [@momot2016, p. 5].

Eles testaram a ideia em um caso real. Das 47 vulnerabilidades registradas na biblioteca de criptografia OpenSSL entre janeiro de 2015 e junho de 2016, estimam que 35 teriam sido evitadas por um projeto melhor da leitura de entradas [@momot2016, p. 2]. É uma classificação feita pelos próprios autores da proposta, então leia como ordem de grandeza.

O exemplo mais próximo desta aula é o do Android. Uma parte do instalador conferia a assinatura do pacote, outra parte instalava, e as duas liam o arquivo compactado com programas diferentes. Dava para montar um pacote que a primeira aprovava e do qual a segunda instalava outro conteúdo. O conserto acabou incluindo ler os pacotes com o mesmo leitor [@momot2016, p. 4]. A regra de segurança estava correta o tempo todo. A leitura é que era dupla.

O mesmo trabalho explica por que comparar duas leituras é difícil em geral. Decidir se duas gramáticas livres de contexto descrevem a mesma linguagem é um problema sem algoritmo geral. Para a classe das determinísticas, a equivalência é decidível [@momot2016, p. 3-4]. Tradução para o nosso caso: se a sua entrada é um punhado de campos com tipos e limites, dá para comparar canais por inteiro, e foi o que Alkhalaf e colegas fizeram com autômatos. Se a sua entrada é uma minilinguagem inventada, talvez ninguém consiga provar que dois leitores concordam. É um argumento forte a favor de entradas pequenas e sem criatividade.

## O pedido como tipo: uma leitura para todas as bordas
O conserto da leitura divergente é o mesmo da regra repetida: escrever uma vez. O pedido vira um tipo, com limites, e cada borda só entrega valores a ele.

```python rodar
from pydantic import BaseModel, ConfigDict, Field, ValidationError


class Pedido(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", frozen=True)
    idade: int = Field(ge=0, le=130)
    com_adulto: bool = False


def pode_nadar(pedido):
    return pedido.idade >= 12 or pedido.com_adulto


def ferramenta(argumentos):
    try:
        pedido = Pedido(**argumentos)
    except ValidationError as erro:
        campos = sorted({str(e["loc"][0]) for e in erro.errors()})
        return f"corrija: {', '.join(campos)}"
    return "pode" if pode_nadar(pedido) else "precisa de um adulto"


print(ferramenta({"idade": 11}))
print(ferramenta({"idade": 11, "com_adulto": "false"}))
print(ferramenta({"idade": True}))
print(ferramenta({"idade": 11, "sou_da_coordenacao": True}))
```

Três escolhas nesse tipo merecem comentário.

**Estrito.** `strict=True` desliga as conversões de cortesia. O texto `"false"` é recusado, e não interpretado. `True` no lugar da idade também é recusado, embora o Python trate `True` como o número 1.

**Fechado.** `extra="forbid"` recusa campos que ninguém pediu. Sem isso, um argumento inventado pelo modelo some em silêncio, e a pessoa acha que ele teve efeito.

**A resposta diz o que corrigir.** O protocolo MCP separa dois erros. O de protocolo indica um pedido mal formado. O de execução volta como resultado, marcado como erro, com informação para o modelo se corrigir e tentar de novo; erros de validação e de negócio entram aqui [@mcptools]. A mesma especificação obriga o servidor a validar todas as entradas e a ter controle de acesso.

A borda do terminal e a da página recebem textos, e um tipo estrito recusaria o texto `"11"`. Elas continuam convertendo, e essa conversão é o trabalho legítimo delas. O que muda é que o resultado passa pelo mesmo `Pedido`. A tolerância fica explícita, em um lugar por canal, e nunca chega ao núcleo.

::: debate Ser tolerante com a entrada: virtude ou dívida?
A máxima clássica da internet manda ser rigoroso no que se envia e tolerante no que se recebe. A RFC 9413, do Internet Architecture Board, reconhece o papel dela no início da rede e descreve o custo: tolerar o inesperado adia o trabalho de resolver a incompatibilidade, e o adiamento pode aumentar a conta final, porque as implementações vão divergindo [@rfc9413]. Momot e colegas são mais duros e contam o processamento permissivo de entrada inválida entre as causas de vulnerabilidade [@momot2016, p. 2].

Quem tem razão depende de quem controla os dois lados. Se você publica a borda e o cliente, a tolerância não compra nada: conserte o cliente. Se o cliente é de outra empresa e já existe, a recusa quebra gente de verdade. Nesse caso, a tolerância é uma decisão com data para acabar, escrita na borda daquele canal. Esta conciliação é da aula, não das obras.
:::

## A resposta também é uma tradução, e perde informação
A apresentação recebe menos atenção do que a leitura e também erra. O programa da aula devolve 1 para "não pode". No desafio, 2 significa pedido inválido. Essa separação tem precedente: o padrão POSIX define que o comando `grep` termina com 0 quando achou, 1 quando não achou e um número maior que 1 quando houve erro [@posixgrep].

A distinção que nenhuma borda pode perder é entre **"a resposta é não"** e **"não consegui responder"**. Se as duas viram o mesmo código, quem automatiza por cima trata uma queda do banco como criança barrada, ou o contrário.

| Situação no núcleo | Página | Comando | Ferramenta do agente |
|---|---|---|---|
| Pode | 200, `true` | 0 | "pode" |
| Não pode | 200, `false` | 1 | "precisa de um adulto" |
| Pedido inválido | 422 | 2 | erro com o campo a corrigir |
| Defeito nosso | 500 | outro número, maior que 2 | erro sem detalhes internos |

Perder a explicação também é um defeito medido. No estudo das 12 aplicações, 20 dos 114 problemas eram de entrega: a regra funcionava, e a borda não contava o motivo. Em 12 deles, alguém tinha trocado a mensagem específica por uma genérica [@yang2020, p. 8]. Em um deles, a pessoa que publicava um texto longo recebia "falha ao publicar", e o núcleo sabia o tamanho máximo o tempo todo.

A segunda linha costuma gerar discussão: a página deveria devolver 403? Aqui, não. A pergunta foi "pode entrar?", e a resposta "não" é um sucesso da consulta. Seria 403 se a pessoa que pergunta não tivesse direito de fazer a pergunta.

## Um teste que lê a estrutura, e não o resultado
Cockburn reclamou da falta de um mecanismo que detecte a quebra da promessa. Hoje ele cabe em poucas linhas. O programa abaixo lê o código como árvore, sem executá-lo, e procura três sinais: o que cada módulo importa, se chama a regra e se compara algo com um número fixo.

```python rodar
import ast

nucleo = """
def pode_nadar(idade, com_adulto=False):
    return idade >= 12 or com_adulto
"""
borda_boa = """
from nucleo import pode_nadar
def ferramenta(pedido):
    return "pode" if pode_nadar(**pedido) else "precisa de um adulto"
"""
borda_com_copia = """
from nucleo import pode_nadar
def ferramenta(pedido):
    if pedido["idade"] > 12:
        return "pode"
    return "precisa de um adulto"
"""


def sinais(codigo):
    arvore = ast.parse(codigo)
    traz = {n.module for n in ast.walk(arvore) if isinstance(n, ast.ImportFrom)}
    chama = {
        n.func.id
        for n in ast.walk(arvore)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
    }
    numeros = [
        n.comparators[0].value
        for n in ast.walk(arvore)
        if isinstance(n, ast.Compare) and isinstance(n.comparators[0], ast.Constant)
    ]
    return traz, "pode_nadar" in chama, numeros


for nome, codigo in [
    ("núcleo", nucleo),
    ("borda boa", borda_boa),
    ("borda com cópia", borda_com_copia),
]:
    traz, chama, numeros = sinais(codigo)
    print(f"{nome}: importa {sorted(traz)}, chama a regra: {chama}, compara com {numeros}")
```

A terceira linha denuncia a cópia por dois sinais: a borda importa a regra sem chamá-la e compara com 12 por conta própria. É uma heurística. Uma borda pode comparar com um número por razão legítima, e uma cópia pode se esconder em uma tabela. Use-a para chamar alguém para olhar, com lista de exceções escritas.

O motivo para deixar isso rodando sempre está em um estudo brasileiro. Na tese de doutorado defendida na UFCG, Brunet acompanhou violações de regras de arquitetura ao longo das versões de quatro sistemas de código aberto. Parte do que era corrigido voltava: 11%, 20% e 23% das violações corrigidas em três deles, e 94% no quarto, o Ant [@brunet2014, p. 43]. Consertar uma vez não encerra o assunto.

# quebre
## O teste que passa ao lado do erro
O `> 12` no lugar de `>= 12` só erra em um número. Que testes o pegam?

::: teorema Dois pontos vigiam um limite
Considere regras do tipo "idade $\ge k$", com $k$ inteiro, e a regra correta com $k = c$. O par de testes $\{c-1,\ c\}$ distingue a regra correta de todas as outras. E qualquer conjunto de testes que distinga a regra correta de todas as outras contém $c-1$ e $c$.
:::

::: demonstracao
Suficiência. Se $k > c$, a regra errada recusa a idade $c$, que a correta aceita. Se $k < c$, então $k \le c-1$, e a regra errada aceita $c-1$, que a correta recusa. Nos dois casos, um dos dois testes discorda.

Necessidade. A regra com $k = c+1$ difere da correta em uma idade só, $c$. Sem testar $c$, ela passa. A regra com $k = c-1$ difere da correta somente em $c-1$. Sem testar $c-1$, ela passa.
:::

O `> 12` é a regra com $k = 13$, então o teorema o cobre. O programa confere quatro cópias erradas contra três escolhas de teste e calcula a chance do sorteio às cegas.

```python rodar
def discordam(copia, idades):
    return any((idade >= 12) != copia(idade) for idade in idades)


copias = {
    "idade > 12": lambda i: i > 12,
    "idade >= 11": lambda i: i >= 11,
    "idade >= 10": lambda i: i >= 10,
    "idade >= 18": lambda i: i >= 18,
}
testes = {"8 e 30": [8, 30], "11 e 13": [11, 13], "11 e 12": [11, 12]}

for nome, idades in testes.items():
    achadas = [c for c, regra in copias.items() if discordam(regra, idades)]
    print(f"teste com {nome}: pega {len(achadas)} de {len(copias)}", achadas)

for quantos in (10, 69, 230):
    print(quantos, "idades sorteadas:", f"{1 - (99 / 100) ** quantos:.0%} de chance de cair no 12")
```

Testar com 8 e 30 anos parece cuidadoso, um de cada lado, e não pega nenhuma. Sorteando idades de 0 a 99, são precisas 69 para ter meia chance de cair no 12. **O limite é da regra, então quem conhece o limite escreve o teste, e ele vale para todas as bordas.**

```svg alt="Duas fileiras de idades de 7 a 18. Na regra correta, as bolas ficam cheias a partir do 12. Na cópia, a partir do 13. Um retângulo amarelo marca o 12, única coluna diferente" legenda="Bola cheia quer dizer que pode entrar. As duas fileiras são iguais em todas as idades, menos na coluna marcada."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="14" y="40" font-size="15" text-anchor="start" fill="#34d399">regra: 12 ou mais</text><circle cx="28" cy="66" r="11" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><circle cx="59" cy="66" r="11" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><circle cx="90" cy="66" r="11" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><circle cx="121" cy="66" r="11" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><circle cx="152" cy="66" r="11" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><circle cx="183" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="214" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="245" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="276" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="307" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="338" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><circle cx="369" cy="66" r="11" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><text x="14" y="146" font-size="15" text-anchor="start" fill="#fb8b8b">cópia: mais de 12</text><circle cx="28" cy="172" r="11" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="59" cy="172" r="11" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="90" cy="172" r="11" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="121" cy="172" r="11" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="152" cy="172" r="11" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="183" cy="172" r="11" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="214" cy="172" r="11" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="245" cy="172" r="11" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="276" cy="172" r="11" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="307" cy="172" r="11" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="338" cy="172" r="11" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="369" cy="172" r="11" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2.5"/><text x="28" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="59" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><text x="90" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="121" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="152" y="110" font-size="15" text-anchor="middle" fill="#facc15">11</text><text x="183" y="110" font-size="15" text-anchor="middle" fill="#facc15">12</text><text x="214" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">13</text><text x="245" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">14</text><text x="276" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="307" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">16</text><text x="338" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">17</text><text x="369" y="110" font-size="15" text-anchor="middle" fill="#a9b7c6">18</text><rect x="168" y="48" width="30" height="142" rx="9" fill="none" stroke="#facc15" stroke-width="3"/><text x="200" y="218" font-size="15" text-anchor="middle" fill="#facc15">só o 12 discorda</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">testar 8 e 30 não mostra nada</text></svg>
```

## Pares de campos escondem o que cada campo mostra
Trocar uma entrada por vez também engana. A ferramenta abaixo esqueceu o adulto. Quem testar só a idade não vê nada.

```python rodar
from itertools import product


def pode_nadar(idade, com_adulto=False):
    return idade >= 12 or com_adulto


def rota(idade, com_adulto):
    return {"pode": pode_nadar(idade, com_adulto)}


def comando(idade, com_adulto):
    return 0 if pode_nadar(idade, com_adulto) else 1


def ferramenta(idade, com_adulto):
    return "pode" if idade >= 12 else "precisa de um adulto"


ler_decisao = [
    ("rota", rota, lambda r: r["pode"]),
    ("comando", comando, lambda r: r == 0),
    ("ferramenta", ferramenta, lambda r: r == "pode"),
]

for idade, adulto in product([0, 11, 12, 130], [False, True]):
    esperado = pode_nadar(idade, adulto)
    for nome, borda, decisao in ler_decisao:
        if decisao(borda(idade, adulto)) != esperado:
            print(f"{nome} discorda: idade {idade}, com adulto {adulto}, esperado {esperado}")
```

A tabela combina quatro idades com as duas respostas sobre o adulto, e passa as oito combinações pelas três bordas. O núcleo faz o papel de gabarito, e isso traz um limite: **se a regra do núcleo estiver errada, as três bordas concordam no erro e o teste fica verde.** Paridade mede acordo. Correção precisa de exemplos escritos a partir da portaria.

## O caminho lateral que ninguém conferiu
A pior falha de borda não troca um limite. Ela esquece a pergunta "quem é você?". O catálogo CWE descreve o caso: o produto exige autenticação e tem um caminho ou canal alternativo que não exige [@cwe288].

Yip e colegas, no MIT, mostram como isso nasce sem descuido grosseiro. No fórum phpBB, a tela que mostra uma mensagem conferia a permissão de leitura. A tela de **responder** citava a mensagem original e deixava responder mesmo quem não podia ler. Com um segundo caminho até o mesmo dado, a conferência ficou de fora. Com 23 linhas presas ao dado, e não a cada tela, o sistema deles barrou uma falha conhecida e três que ninguém conhecia [@yip2009, p. 10-11]. A tese de doutorado de Yip desenvolve a ideia de fazer a política acompanhar o dado dentro do servidor [@yiptese].

É a versão moderna de um princípio de 1975. Saltzer e Schroeder pedem mediação completa: todo acesso a todo objeto precisa ser conferido, inclusive na partida, na recuperação e na manutenção [@saltzer1975]. O comando de terminal feito "só para a equipe" é o caminho de manutenção de hoje.

Para a borda fina, a consequência é uma divisão em duas perguntas:

- **Quem pede?** É assunto da borda. Cookie, token e usuário do sistema operacional são línguas de cada canal.
- **Essa pessoa pode?** É assunto do núcleo. A borda entrega a identidade como parte do pedido, e a decisão fica em um lugar.

O agente traz uma armadilha própria. A identidade que vale é a da pessoa em nome de quem ele age, e ela tem de vir da sessão. Se o `usuario_id` for um argumento que o modelo preenche, um texto malicioso na conversa pode escolher outro.

## As bordas que ninguém chama de borda
Página, comando e agente vêm logo à cabeça. As outras portas costumam ficar fora do desenho.

- **O processamento agendado**, que roda de madrugada e chama o banco direto.
- **O consumidor de mensagens**, que recebe um pedido de outro sistema.
- **A importação de planilha**, feita uma vez e mantida por anos.
- **A pessoa que administra o banco** e corrige um registro com um comando SQL.

As duas últimas aparecem no estudo de Yang e colegas. Um sistema tinha programas que contornavam as regras da aplicação para importar dados de outros programas de fórum, e quatro problemas de outro nasceram de alterações feitas direto no banco [@yang2020, p. 7]. Um núcleo em Python não protege nenhum desses dois caminhos. Para o que não pode ser violado de jeito nenhum, como um valor único ou obrigatório, o banco é a última borda, e repetir a regra nele é uma cópia que vale o preço. Gere-a a partir da mesma definição quando puder.

## "É só no app, é uma linha"
As bordas também têm chefes. Cada canal responde a uma área, com uma meta, e a cópia da regra muitas vezes nasce de um pedido no corredor. A cena é composta e fictícia, com números inventados.

Uma empresa de balsas deixa cancelar a reserva de um carro, com devolução do dinheiro, até 24 horas antes. A regra mora no núcleo, e três bordas a chamam: aplicativo, telefone e balcão. Breno, diretor do canal digital, encontra Kelly no elevador. "Dá para pôr até 2 horas, só no app? É uma linha." Kelly responde: "dá, sim". À tarde, escreve um `if` na borda do aplicativo.

Três semanas depois, Josué atende duas famílias no balcão. As duas iam na mesma balsa, e as duas desistiram três horas antes. Uma cancelou pelo aplicativo e recebeu de volta. A outra foi até ele, e não recebe. "Mas é a mesma empresa?", pergunta a mãe. Josué não tem resposta, porque ninguém lhe contou.

### Cada um com a sua conta
Breno tem uma meta de reservas pelo aplicativo, e as pessoas reclamam do prazo de 24 horas. O pedido dele é bom, e tem dado por trás.

Odete, que cuida do telefone e do balcão, viu as ligações subirem e achou que era a chuva. Quando descobre, sente que foi passada para trás. Breno não pensou nela. Isso não é o mesmo que pensar em prejudicá-la.

Kelly sabia que a regra devia morar no núcleo. Disse sim em quatro segundos, a um diretor, em um elevador.

### Quem pede não sente o peso do pedido
Vanessa Bohns, Mahdi Roghanizad e Amy Xu estudaram pessoas que sugerem a outras uma ação errada, como contar uma mentira leve ou fazer um pequeno ato de vandalismo. Em quatro estudos, quem sugeria subestimou a própria influência, porque não percebia o desconforto que seria dizer não [@bohns2013]. Lemos o resumo. Eram estudantes e participantes pela internet, parte deles diante de histórias imaginadas. O pedido de Breno também não é antiético. A aula leva daí uma hipótese, e não uma medida: se um colega já pesa sem saber, um diretor pode pesar mais, e sair do elevador achando que ouviu uma avaliação técnica.

A responsabilidade não passa inteira para ele. Kelly podia ter dito uma terceira coisa, além de sim e não.

### Se a exceção é da empresa, ela mora no núcleo
| Caminho | Ganha | Perde |
|---|---|---|
| Manter o `if` no aplicativo | a meta de Breno, já | duas respostas para a mesma pergunta, e a palavra de Josué |
| Voltar às 24 horas em tudo | uma regra só | o que Breno descobriu sobre quem reserva |
| Levar o prazo a quem responde pela regra, e mudar no núcleo | uma decisão que vale nos três canais, ou uma diferença assumida | 12 dias, e a vantagem exclusiva do aplicativo |

O terceiro caminho obriga a fazer a conta que ninguém tinha feito. Um cancelamento a 2 horas da saída quase nunca é ocupado por outro carro. São, em média, 3 vagas vazias por viagem, a R\$ 85, em 8 viagens por dia: R\$ 2.040 por dia. A 6 horas, a maior parte volta a ser vendida. Breno, Odete e a área financeira escolhem 6 horas, nos três canais.

Repare no que a arquitetura fez aqui. Ela não decidiu o prazo. Também não proibiu que os canais fossem diferentes: "no aplicativo, 2 horas" seria uma regra legítima, se alguém respondesse por ela, e entraria no núcleo com o canal como dado do pedido. O que ela impediu foi uma regra sem dono.

Kelly apaga o `if` e diz a Breno: "eu respondi rápido demais no elevador. Era uma linha de código e uma decisão de três áreas". Ele perde a exclusividade e espera 12 dias por algo que teve em uma tarde. Odete ganha um lugar na conversa, e também um trabalho: treinar 14 pessoas de balcão. A família de Josué recebe o dinheiro, por decisão dela.

::: exercicio Responda no elevador
Uma pessoa com cargo alto pede uma exceção em um canal só e diz que "é uma linha". Escreva a resposta falada, em até quatro frases, e uma pergunta.
:::
::: solucao
Uma versão: "A linha dá para escrever hoje. O que eu não sei é o que o balcão vai dizer a quem pedir a mesma coisa. Se for uma regra da empresa, ponho em um lugar só e vale onde vocês decidirem. Mando em uma hora o que precisa ser respondido. Quem mais responde por esse prazo além de você?"

**Correção, de 0 a 5.** Não finge que é tecnicamente difícil (1). Mostra o efeito em alguém que não está no elevador (2). Oferece um próximo passo com hora (1). Pergunta de quem é a regra (1). Se você já disse sim, a versão que vale é a mensagem de volta no mesmo dia: "respondi rápido, e falta uma coisa".
:::

**Um degrau acima.** Uma principal cria um caminho curto para o "é uma linha": quem pede, que canal, quem responde pela regra, resposta em um dia. Sem isso, o elevador vence. Um diretor no lugar de Breno aprende algo sobre a própria frase. Dita por ele, "dá para pôr?" não chega como pergunta. Vale completar: "e o que você precisaria me dizer para eu desistir?".

## Quando a regra muda, o dado antigo vira um canal
O teorema da paridade supõe a mesma regra. O tempo quebra essa condição. Ao apertar um limite, você cria dois grupos de dados, e o antigo passa a falar uma língua que o núcleo novo recusa.

Doze dos 114 problemas do estudo eram disso. Em um sistema, a exigência de senha mais longa impediu de entrar quem tinha uma senha antiga e curta. Em outro, o limite do título caiu de 30 para 20 letras, e uma pessoa que corrigiu um detalhe em um título antigo, de 28, não conseguiu salvar [@yang2020, p. 1, 8].

O erro é aplicar a regra de **entrada** no caminho de **leitura**. Uma regra nova vale para pedidos novos. Para os dados que já existem, há uma decisão a tomar: aceitar como estão, converter ou pedir correção na próxima edição. É uma decisão de negócio, e ela pertence ao núcleo, com a data de vigência ao lado. A aula [aula:paralela] mostra como mudar um formato em etapas.

## A evidência contra a borda grossa é menor do que se repete
O estudo que a aula cita merece uma leitura crítica, porque costuma ser usado para provar mais do que prova. Aniche e colegas ouviram desenvolvedores, montaram um catálogo de seis problemas de aplicações MVC e mediram 100 projetos feitos com Spring. O chamado controlador cérebro, com controle de fluxo demais, foi o problema mais citado por quem respondeu e aparecia em 7,4% dos controladores [@aniche2017, p. 7, 17].

Comparado com classes sem problema, ele tinha chance de mudar 3,72 vezes maior e chance de receber correção de defeito 3,42 vezes maior, em razão de chances. Só que controladores assim são grandes, e classes grandes mudam mais. Quando os autores compararam só classes grandes entre si, a razão para mudança caiu para 1,81 e continuou significativa. **A de defeitos caiu para 1,34 e deixou de ser significativa** [@aniche2017, p. 20]. A tese de doutorado que originou o trabalho, na USP, defende algo mais amplo: cada papel na arquitetura tem distribuição própria de métricas, e julgar um controlador com a régua de uma classe qualquer engana [@anichetese].

O que dá para afirmar, então: controlador com muita lógica muda mais, mesmo descontando o tamanho. Que ele cause mais defeitos por ser controlador, esse estudo não mostra.

Com a cópia de código acontece algo parecido. Juergens e colegas examinaram cinco sistemas com quem os mantinha. Dos grupos de cópias que divergiram sem intenção, metade continha uma falha: 107 de 203 [@juergens2009, p. 8]. Já Wagner e colegas, em três sistemas Java de uma empresa, acharam falha documentada em 17% dos grupos divergentes, e os desenvolvedores mudavam juntas a maior parte das cópias [@wagner2016, p. 1, 9]. Os dois números não se contradizem: o primeiro tem no denominador só as divergências **não intencionais**, e o segundo conta todas. A diferença que resta aponta para a mesma explicação que Wagner sugere, a de que a equipe sabia das cópias. A cópia perigosa é a que ninguém lembra que existe. A aula [aula:abstracao] discute quando repetir é a escolha certa.

::: limite O que não encontramos
Não encontramos nesta busca um estudo que compare, no mesmo sistema, a taxa de defeitos antes e depois de reunir a regra de vários canais em um núcleo. O argumento a favor se apoia em estudos de partes do problema e em uma conta. É bom, e não é uma medida direta.
:::

# agora
## Exercícios, do aquecimento à prova de qualificação

::: exercicio 1. Forma ou regra?
Classifique cada conferência e diga onde ela mora: (a) o e-mail tem um `@`; (b) o cupom só vale até sexta; (c) o arquivo tem no máximo 5 MB; (d) o pedido tem ao menos um item; (e) o texto da data está no formato ano, mês e dia.
:::
::: solucao
(a) Forma, com um cuidado: se vários canais recebem e-mail, a definição vai para o tipo do pedido. (b) Regra: a área de negócio muda a data, e ela vale em qualquer canal. (c) Depende da razão. Se é para proteger o servidor web, é borda. Se é do contrato com o cliente, é regra. A pergunta "quem mudaria isto?" separa os dois casos. (d) Regra, porque um pedido vazio levaria o núcleo a um estado absurdo. (e) Forma, na borda: o núcleo recebe uma data, e não um texto.
:::

::: exercicio 2. Quantos testes?
A piscina ganha uma segunda faixa: até 5 anos, só com adulto dentro da água; de 6 a 11, com adulto na borda; de 12 em diante, sem adulto. Quais idades você testa? Prove que nenhuma pode sair.
:::
::: solucao
Há dois limites, 6 e 12. Pelo teorema, cada um pede o par vizinho: 5 e 6, 11 e 12. São quatro idades. Se você tirar o 5, a regra com limite em 5 passa despercebida, pois só difere da correta naquela idade. O mesmo argumento vale para 6 contra o limite em 7, para 11 contra o limite em 11 e para 12 contra o limite em 13. Se a combinação com adulto importa, cada idade é testada com e sem adulto, e viram oito casos.
:::

::: exercicio 3. A ferramenta que mente
A ferramenta de um agente devolve "pedido processado" tanto quando a gravação funciona quanto quando a regra recusa. A equipe diz que o modelo entende pelo contexto. Explique o defeito com a definição de borda e proponha a correção.
:::
::: solucao
A apresentação $a_i$ deixou de ser capaz de separar duas decisões: "aceito" e "recusado" viraram o mesmo texto. Quem lê não consegue recuperar a diferença, por mais atento que seja, porque a informação não está lá. É parente do erro silencioso que Reddy e colegas descrevem [@reddy2026, p. 1]. Lá, o estado fica errado sem aviso. Aqui, o estado fica certo e o aviso é falso. Correção: um resultado distinto para cada decisão, com a recusa marcada como erro de execução e o motivo que permite corrigir. O teste a escrever: decisões diferentes têm de gerar textos diferentes.
:::

::: exercicio 4. Quando o núcleo único atrapalha
A equipe do aplicativo publica todo dia. A do balcão publica a cada três meses, depois de treinar pessoas. A regra é a mesma, e a portaria muda uma vez por ano. Vale manter um núcleo só?
:::
::: solucao
Vale, com uma mudança na forma de entregar. O núcleo vira uma biblioteca com versão, e a regra da portaria recebe a data de vigência como dado: `pode_nadar(pedido, em=data)`. Os dois canais podem carregar a regra nova antes da data, cada um no seu ritmo, e a troca acontece no mesmo dia. O que quebra a paridade, segundo o teorema, é usar versões diferentes de $f$. Pôr a vigência dentro de $f$ faz as duas versões concordarem em toda data já conhecida. O risco que sobra é um canal não ter recebido a versão nova até a véspera, e isso se vigia com uma consulta à versão publicada em cada canal.
:::

::: exercicio 5. Nível de qualificação
Uma empresa tem 40 operações, cada uma em até quatro canais, e quer um certificado de paridade. (a) Formule a propriedade a verificar. (b) Mostre que testar cada canal contra o núcleo é suficiente para comparar canais entre si, e diga o que se ganha em número de comparações. (c) Dê uma classe de entradas para a qual a propriedade pode ser provada e outra para a qual isso não tem algoritmo geral. (d) Aponte uma falha que o certificado deixa passar.
:::
::: solucao
(a) Para cada operação e cada canal $i$, existe um modo $v_i$ de ler a decisão na resposta, tal que, para toda entrada $x$ aceita por $\ell_i$, $v_i(\text{canal}_i(x)) = f(\ell_i(x))$; e, para textos aceitos por dois canais, $\ell_i(x) = \ell_j(x)$.

(b) Se os canais $i$ e $j$ concordam com $f$ no pedido $d$, a decisão de $i$ é $f(d)$ e a de $j$ também, logo concordam entre si. Com quatro canais são 4 comparações por caso em vez de 6, e o ganho cresce: $c$ contra $c(c-1)/2$.

(c) Entradas descritas por autômatos finitos ou, mais em geral, por gramáticas determinísticas: a equivalência entre leitores é decidível. Entradas livres de contexto em geral: a equivalência é indecidível [@momot2016, p. 3-4]. Para um leitor escrito em uma linguagem de programação qualquer, nem a primeira pergunta tem método geral.

(d) O núcleo errado, que todos obedecem. Também passam efeitos fora da decisão, como um canal que grava auditoria e outro não, a menos que eles entrem na definição de resposta.
:::

## Roteiro de pesquisa pequeno e viável
**Pergunta.** Em sistemas com mais de um canal, quantos desencontros vêm de regra repetida e quantos vêm de leitura divergente?

**Método.** Escolha de 10 a 20 projetos abertos em Python com página e comando sobre as mesmas operações. Para cada operação, gere entradas a partir dos limites declarados, passe por todos os canais e registre as discordâncias. Duas pessoas classificam cada uma, sem ver a resposta da outra, e você informa o grau de acordo.

**Dado.** A tabela de discordâncias, com a linha do código que explica cada uma.

**Ameaças.** Projetos abertos com dois canais podem ser mais organizados que a média. Entradas geradas podem não aparecer na vida real, então relate também a gravidade. E a classificação depende de julgamento.

**O que mudaria a conclusão desta aula.** Se quase tudo viesse de leitura divergente, o conselho principal deixaria de ser "não copie a regra" e passaria a ser "compartilhe o tipo do pedido".

# lembrar
## O que está em debate
**Quanto validar em cada lado.** Pedir que a tela não valide nada elimina a cópia e piora o uso: a pessoa só descobre o erro depois de enviar. Alkhalaf e colegas lembram as duas razões que convivem, resposta rápida na tela e segurança no servidor, e que a conferência do servidor nunca pode ser a mais fraca das duas [@alkhalaf2012, p. 2-4]. Uma saída é gerar as duas a partir de uma definição. Ela funciona bem para tipos e limites, e mal para regras que consultam dados.

**Regra no texto ou no código.** Zwerdling e colegas, da IBM, propõem compilar a política escrita em código de guarda, que roda antes de cada ferramenta, com revisão de especialistas no caminho [@zwerdling2025, p. 3]. Isso cria uma camada nova entre o agente e a operação. Pela leitura desta aula, ela é valiosa quando você não pode mudar a ferramenta. Quando pode, a regra pertence à própria operação, onde a página e o comando também a encontram.

**O que fazer quando a própria verificação falha.** No estudo de Reddy e colegas, se a verificação desse erro, a chamada seguia: preferiram não criar recusas falsas [@reddy2026, p. 3]. Saltzer e Schroeder defendem o contrário para proteção, que a falta de permissão explícita signifique recusa [@saltzer1975]. A escolha depende do que custa mais. Em uma piscina, liberar por engano uma criança sozinha custa mais que pedir para ela esperar. Escreva a escolha, porque o padrão silencioso de muitas bibliotecas é um dos dois.

**Como descobrir as regras de arquitetura de um sistema antigo.** Maffort, na UFMG, usou o histórico do código para inferir violações sem que alguém escrevesse todas as regras antes, com precisão entre 51% e 63% nos quatro sistemas avaliados [@maffort2014]. Perto de metade dos avisos era alarme falso. Isso ajuda uma pessoa a procurar e não serve para barrar uma publicação.

::: aberto Bordas de agente resistem à troca de modelo?
Reddy e colegas encontraram um sinal de que a violação de política persiste em um modelo mais forte, e avisam que é evidência sugestiva, com cinco repetições e sem replicação [@reddy2026, p. 1, 7]. A pergunta segue aberta: a necessidade de impor a regra na ferramenta diminui quando o modelo melhora? **Método possível:** as mesmas tarefas, com ferramentas permissivas e com ferramentas que se protegem, em várias gerações de modelos. **Medida:** a proporção de estados errados silenciosos, separada da taxa de acerto. **Ameaça:** as tarefas públicas podem ter entrado no treino dos modelos.
:::

## O que levar para a próxima revisão de código
- Troque o valor da regra em pensamento. Que arquivos mudam?
- Passe o mesmo texto estranho por todos os canais. Eles leem a mesma coisa?
- Confira se "não" e "não consegui" têm respostas diferentes em cada canal.
- Pergunte de onde vem a identidade em cada caminho, incluindo o de manutenção.
