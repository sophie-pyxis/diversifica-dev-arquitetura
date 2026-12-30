# ideia
## Quatro letras são quatro perguntas sobre o que se sabe
A primeira passada separou os tipos pela ação que pedem. Existe uma separação anterior, que explica por que as ações são diferentes. Pegue qualquer frase da lista e faça duas perguntas. **Isto já é verdade ou mentira hoje?** E **depende de nós escolher?**

| Tipo | Já está decidido no mundo? | Depende de nós? | O que falta |
|---|---|---|---|
| Risco | não; pode acontecer | em parte | preparar |
| Suposição | sim, e não sabemos o resultado | não | olhar |
| Problema | sim, e sabemos | não | resolver |
| Decisão | sim, porque alguém escolheu | sim | lembrar o motivo |

A segunda linha é a que mais surpreende. "As fichas estão legíveis" não vai acontecer. **Já está** ou não está legível, neste momento, dentro das caixas. Ninguém muda isso com esforço. A única coisa que muda é o que a equipe sabe. Por isso a ação certa é tão barata: abrir vinte caixas e olhar. Uma equipe que trata suposição como risco cria um plano para o caso de as fichas não serem legíveis e passa semanas se preparando para um fato que podia ter conferido na terça-feira.

::: definicao Os quatro tipos, nesta aula
**Risco**: acontecimento futuro e incerto que afeta o objetivo. **Suposição**: afirmação que o plano usa como verdadeira sem que alguém a tenha conferido. **Problema**: fato presente e conhecido que atrapalha o objetivo. **Decisão**: escolha feita, com autora e motivo, que as outras pessoas podem usar como ponto de partida.
:::

As definições são desta aula. A frase que descreve o futuro também pode ser suposição, como "o preço do disco não vai subir". Nesse caso não há o que olhar hoje, e ela se comporta como risco. A regra prática: se dá para conferir agora, é suposição; se só o tempo confere, escreva como risco.

## As associações profissionais definem de outro jeito
O glossário da associação britânica de gerenciamento de projetos traz duas definições que vale comparar com as nossas. Suposições são afirmações **tomadas como fato**, sobre as quais o caso de negócio se justifica. E um problema é o que está rompendo, ou prestes a romper, a **tolerância delegada** a quem conduz o projeto; ele exige apoio da patrocinadora [@apm2026].

A segunda definição é mais estreita que a do museu, e a diferença é de poder. Para a associação, o disco cheio só vira problema da lista se Caio **não puder** resolvê-lo com o que tem. Se puder, é trabalho do dia. A linha existe para pedir ajuda a quem está acima. Lida assim, a reunião de Abel ganha outra cara. O disco estava na lista certa e com o dono errado: Caio era a pessoa de quem o assunto tinha fugido, e não a pessoa que podia encerrá-lo.

As duas leituras servem, e uma equipe precisa escolher. Com a definição larga, a lista mostra tudo o que está quebrado. Com a estreita, mostra só o que precisa subir. A larga cresce depressa. A estreita esconde coisas até que seja tarde. Uma saída é usar a larga para anotar e a estreita para decidir o que vai à reunião.

## O D muda de sentido, e ninguém sabe quem inventou a sigla
Em materiais de ferramentas e consultorias, o D aparece como decisão ou como dependência, e o A como suposição ou como ação. Procuramos a origem da sigla em artigos, teses e normas e não a encontramos. Também não encontramos um estudo que meça se equipes com essa lista entregam melhor. Diga isso a quem a apresentar como método comprovado. O que existe é pesquisa sobre **cada parte**, e é ela que esta aula usa.

A escolha entre decisão e dependência não é só de letra. Uma **dependência** é uma espera: alguém de fora precisa entregar algo. Ela tem prazo e pode falhar. Tem aula própria em [aula:dependencia]. Uma **decisão** não espera ninguém. Se o time precisa das duas, use cinco tipos e esqueça a sigla. Sigla bonita com linha no lugar errado sai cara.

## A suposição é a peça que falta em toda demonstração
De onde vem a ideia de que suposições merecem registro? Uma das respostas mais claras veio da engenharia de software. Pamela Zave e Michael Jackson, em 1997, separaram três tipos de frase em qualquer projeto. O **requisito** $R$ diz como queremos que o mundo fique. A **especificação** $S$ diz o que vamos construir. E o **conhecimento do domínio** $K$ descreve o mundo como ele é, façamos nós alguma coisa ou não; eles notam que essas frases costumam ser chamadas de suposições [@zave1997, p. 7]. O trabalho está completo quando se pode mostrar que:

$$ S, K \vdash R $$

O símbolo $\vdash$ quer dizer "permite concluir". O que construímos, **somado ao que é verdade sobre o mundo**, garante o que queremos [@zave1997, p. 20, 29].

Aplique ao museu. $R$: qualquer pessoa consegue ler no computador o que está na ficha. $S$: fotografar a frente de cada uma. Isso não garante $R$. Falta $K$: tudo o que importa está na frente, e a frente se lê. Se $K$ for falso, a equipe pode cumprir a especificação com perfeição, no prazo, e entregar vinte mil fotos inúteis.

A fórmula tem uma consequência incômoda. **Nenhum teste do que você construiu acha uma suposição falsa sobre o mundo.** As fotos estão nítidas, os arquivos abrem, o sistema passa em tudo. O erro está na outra metade.

## O direito já decidiu o que se pode supor sem provar
Nenhum trabalho confere tudo. A pergunta séria é **quem autoriza** a supor. O processo civil brasileiro precisou responder, porque um juiz também não pode investigar cada frase. O Código de Processo Civil lista os fatos que não dependem de prova: os notórios, os que uma parte afirma e a outra confessa, os admitidos por ambas como incontroversos e os que a lei presume [@cpc2015, art. 374]. Tudo o mais precisa de prova, e outro artigo distribui quem tem o encargo de trazê-la [@cpc2015, art. 373].

As quatro portas ajudam a examinar a lista de um projeto.

- **Notório.** "Todo mundo sabe" vale para a cidade ter um rio. Não vale para "todo mundo sabe que o banco de dados é copiado à noite".
- **Confessado pelo outro lado.** Quem perde com o fato o admite. "O fornecedor avisou que vai atrasar" é informação forte. "O fornecedor garante que não vai" vem de quem ganha, e pesa menos.
- **Incontroverso.** Todos na sala concordam. No tribunal, há duas partes com interesses opostos, e a concordância delas diz algo. Em uma equipe que pensa igual, a concordância diz pouco.
- **Presumido por regra.** Alguém com autoridade definiu que se pode partir dali. "A documentação do contrato vale até prova em contrário" é uma presunção assim. Ela não torna o fato verdadeiro. Diz só quem precisa se mexer se houver dúvida.

A última porta é a que a nave da parte sobre o que dá errado atravessou. A comparação com o tribunal é desta aula, e tem limite: o processo procura encerrar um conflito, e o projeto procura não se enganar.

## O que fica com as aulas vizinhas
Como escrever, dar nota e encerrar um **risco**, quantas linhas cabem na reunião e de quanto em quanto tempo olhar são assunto de [aula:registrorisco] e [aula:risco], no nível de negócio e liderança. O gatilho que faz rever uma decisão está em [aula:adrvivo], e o registro completo dela, em [aula:adr]. Aqui fica o que acontece **entre** as listas: como uma linha muda de tipo, o que cai quando uma suposição cai, qual testar primeiro e quem precisa ser a dona.

# imagine
## O que a geladeira ensina e o que ela esconde
**Onde acerta.** "Ver o vazamento" fica na porta porque a pergunta "de quem é este?" nunca foi feita. O bilhete não precisa de mais texto. Precisa de um nome.

**Onde engana.** Todos os bilhetes da porta são **tarefas**. Quem mora na casa sabe o que é leite e onde fica o mercado. Nenhum bilhete diz "supomos que o cano é do prédio, e não nosso". E é essa frase, que ninguém escreveu, que explica por que o vazamento está ali desde março: cada pessoa espera o síndico, e o síndico nunca ouviu falar do assunto.

**O que esconde.** A porta tem dono: é da casa. A lista de um projeto tem **leitores com interesses diferentes**. A empresa contratada lê "problema" como cobrança. A direção lê como fracasso. Quem escreveu pode ter hesitado dois dias antes de colar o bilhete. O tamanho da lista mede os problemas e mede também a coragem de quem os anota.

# preveja
## A suposição mais perigosa é a que ninguém vai listar
Peça a uma equipe que escreva as suposições do projeto. Quase sempre vêm as que já preocupam alguém: o fornecedor, a verba, a data. As que derrubam o plano ficam de fora, porque ninguém as reconhece como suposição. Um manual de técnicas de análise publicado pelo governo dos Estados Unidos descreve assim o obstáculo: são ideias tidas por verdadeiras, muitas vezes sem consciência disso, e por isso raramente examinadas [@primer2009, p. 7].

Há apoio de campo para a parte do "não reconhecemos". Chen Yang e colegas estudaram 24 arquitetas e arquitetos de software na indústria. Eles fazem suposições com frequência. O termo, porém, não é usado no dia a dia, as pessoas entendem coisas diferentes por ele, e a mesma frase muda de estado com o tempo: era válida e deixa de ser, ou o contrário [@yang2017]. Lemos o resumo.

Então não pergunte "quais são as nossas suposições?". A pergunta pede um conceito que a pessoa não usa. Pergunte: "**o que precisaria ser mentira para este plano dar errado mesmo com todo mundo trabalhando bem?**". Ou, diante de cada decisão: "por que não fizemos do outro jeito?". A resposta à segunda quase sempre começa com uma suposição.

## "Está na lista, então alguém cuida"
Essa previsão pode ser medida em um lugar onde listas são obrigatórias e públicas: as recomendações de auditoria interna. Cada uma tem texto, setor responsável e acompanhamento previsto. É uma lista de problemas com tudo o que os manuais pedem.

Rafael Frias estudou o Instituto Federal de Pernambuco. De 1.389 recomendações emitidas desde 2014, **13,25%** tinham sido atendidas. Outras 9,5% foram canceladas, 19,51% tiveram o acompanhamento encerrado e 7,63% seguiam pendentes. A maior parte, **50,11%**, nunca tinha sido acompanhada [@frias2021, p. 20]. Metade das linhas entrou na lista e não foi relida por ninguém.

```svg alt="Barras: 13,3% atendidas, 9,5% canceladas, 19,5% encerradas, 7,6% pendentes e 50,1% nunca acompanhadas" legenda="Para onde foram 1.389 recomendações de auditoria desde 2014. A última barra é a pergunta desta aula. Dados citados por Frias (2021); desenho desta aula."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="14" y="30" font-size="15" fill="#e6edf3" text-anchor="start">atendidas</text><rect x="14" y="37" width="74.19999999999999" height="16" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="96.19999999999999" y="51" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">13,3%</text><text x="14" y="76" font-size="15" fill="#e6edf3" text-anchor="start">canceladas</text><rect x="14" y="83" width="53.199999999999996" height="16" rx="3" fill="#94a3b8" stroke="none" stroke-width="2"/><text x="75.19999999999999" y="97" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">9,5%</text><text x="14" y="122" font-size="15" fill="#e6edf3" text-anchor="start">acompanhamento encerrado</text><rect x="14" y="129" width="109.256" height="16" rx="3" fill="#facc15" stroke="none" stroke-width="2"/><text x="131.256" y="143" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">19,5%</text><text x="14" y="168" font-size="15" fill="#e6edf3" text-anchor="start">não atendidas, ainda pendentes</text><rect x="14" y="175" width="42.727999999999994" height="16" rx="3" fill="#c084fc" stroke="none" stroke-width="2"/><text x="64.728" y="189" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">7,6%</text><text x="14" y="214" font-size="15" fill="#e6edf3" text-anchor="start">nunca acompanhadas</text><rect x="14" y="221" width="280.616" height="16" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="302.616" y="235" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">50,1%</text></svg>
```

Não generalize o número. O mesmo trabalho cita um tribunal estadual em que quase todas as recomendações haviam sido cumpridas; ali, porém, a auditoria foi buscar as provas por conta própria, já que os setores não respondiam [@frias2021, p. 39]. A diferença entre 13% e 99% não está na lista. Está em alguém que volta a ela.

## "Cada coisa é quase certa, então o plano é quase certo"
O plano do museu se apoia em dez suposições. Cada uma tem 95% de chance de ser verdadeira. Antes de ler, diga um número: qual a chance de **todas** serem?

$$ 0{,}95^{10} \approx 0{,}60 $$

Quatro vezes em dez, pelo menos uma está errada. Se elas forem independentes, a conta é essa. Se tiverem uma causa comum, como a mesma pessoa que garantiu tudo, a chance de estarem todas certas pode ser maior que 60%, e a de caírem juntas também.

A consequência é uma mudança de tom. "Acho que uma das nossas suposições é falsa" soa como pessimismo e é aritmética. O trabalho da equipe não é defender que todas são verdadeiras. É descobrir **qual** não é, enquanto custa pouco.

## "Testar suposições faz o time mudar de ideia toda hora"
Quem já viveu um projeto que troca de direção todo mês tem motivo para temer. Um conjunto de experimentos grande permite conferir. Arnaldo Camuffo e colegas reuniram quatro ensaios com sorteio, em três cidades europeias, com 759 empresas, de iniciantes a pequenas já estabelecidas. Um grupo sorteado recebeu um curso comum de negócios. O outro recebeu um curso comparável com uma prática a mais: escrever a teoria por trás da ideia, tirar dela hipóteses que pudessem falhar e testá-las antes de seguir.

Quem aprendeu a testar **desistiu mais** da ideia, com 9,8 pontos percentuais a mais de chance de encerrá-la [@camuffo2024, p. 12]. E mudou de rumo de outro jeito: ficou 8,3 pontos mais provável mudar **uma** vez, e menos provável mudar mais de duas [@camuffo2024, p. 16]. O medo não se confirmou. Testar reduziu o vaivém.

::: limite O que o estudo permite levar para um projeto
São donas e donos de empresas pequenas, e não equipes dentro de uma organização grande. Encerrar foi tratado como bom resultado, por poupar dinheiro de ideias fracas, e isso é uma interpretação: não sabemos quantas ideias boas morreram junto. No primeiro dos quatro ensaios, o efeito sobre a desistência foi pequeno e incerto; a precisão veio de somar os quatro. O museu, além disso, não pode "desistir" das fichas. O que se transfere é o mecanismo: hipótese escrita, teste que pode dar errado, decisão depois.
:::

# rodar
## O que cai quando uma suposição cai
Na reunião do museu, a pergunta que mudou tudo foi a de Abel: "o que acontece se for mentira?". Inês respondeu de memória, com um exemplo. Com seis linhas, a memória dá conta. Com quarenta, não dá, e existe um jeito de fazer a lista responder.

Jon Doyle resolveu esse problema no fim dos anos 1970, para programas que precisavam concluir coisas a partir de informação incompleta e voltar atrás depois. O programa dele guarda, junto de cada crença, a **razão** pela qual acredita nela. Quando uma suposição é desmentida, ele percorre as razões e descobre quais crenças ficaram sem apoio [@doyle1979]. A lista de um projeto pode fazer igual com uma coluna a mais: **apoia-se em**.

O programa abaixo tem quatro suposições e cinco decisões do museu, inventadas para a aula. Uma decisão pode ter mais de um motivo suficiente. Se um deles ficar inteiro, ela continua de pé.

```python rodar
apoios = {
    "fotografar só a frente": [["frente legível"]],
    "alugar uma câmera": [["fotografar só a frente"]],
    "número vira nome do arquivo": [["números únicos"]],
    "enviar à noite": [["rede aguenta"], ["disco externo"]],
    "devolver as caixas em junho": [["fotografar só a frente", "número vira nome do arquivo"]],
}


def de_pe(suposicoes):
    validas = set(suposicoes)
    mudou = True
    while mudou:
        mudou = False
        for decisao, motivos in apoios.items():
            sustentada = any(all(item in validas for item in motivo) for motivo in motivos)
            if decisao not in validas and sustentada:
                validas.add(decisao)
                mudou = True
    return validas


base = ["frente legível", "números únicos", "rede aguenta", "disco externo"]
antes = de_pe(base)
for caiu in base:
    depois = de_pe([s for s in base if s != caiu])
    perdidas = [d for d in apoios if d in antes - depois]
    print(f"se cair '{caiu}': {len(perdidas)}")
    for d in perdidas:
        print("   ", d)
```

Leia o resultado como um mapa de carga. Se a frente das fichas não se lê, caem três decisões, e uma delas é **devolver as caixas em junho**. Depois de devolvidas, conferir fica muito mais caro. Se os números se repetem, caem duas. Já a rede não derruba nada sozinha: enviar à noite também funciona com o disco externo.

Duas suposições com a mesma chance de estar erradas merecem atenção muito diferente, e nada no **texto** delas mostra isso. "A frente é legível" e "a rede aguenta" parecem irmãs na lista. A diferença está no que foi construído em cima.

```svg alt="Três suposições embaixo sustentam decisões em cima; a da frente legível derruba três, a dos números únicos derruba duas e a da rede, nenhuma" legenda="Embaixo, o que se supõe; em cima, o que se decidiu. A seta quer dizer “sustenta”, e a queda passa adiante por ela. A da rede é tracejada porque o disco externo também sustenta aquela decisão."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><rect x="130" y="12" width="140" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="200" y="31" font-size="15" fill="#e6edf3" text-anchor="middle">devolver</text><text x="200" y="49" font-size="15" fill="#e6edf3" text-anchor="middle">as caixas</text><rect x="14" y="104" width="118" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="73" y="123" font-size="15" fill="#e6edf3" text-anchor="middle">fotografar</text><text x="73" y="141" font-size="15" fill="#e6edf3" text-anchor="middle">só a frente</text><rect x="146" y="104" width="116" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="204" y="123" font-size="15" fill="#e6edf3" text-anchor="middle">número vira</text><text x="204" y="141" font-size="15" fill="#e6edf3" text-anchor="middle">o nome</text><rect x="276" y="104" width="112" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="332" y="123" font-size="15" fill="#e6edf3" text-anchor="middle">enviar</text><text x="332" y="141" font-size="15" fill="#e6edf3" text-anchor="middle">à noite</text><rect x="14" y="206" width="150" height="46" rx="8" fill="#3a1c22" stroke="#fb8b8b" stroke-width="2"/><text x="89" y="225" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">frente legível</text><text x="89" y="243" font-size="15" fill="#fb8b8b" text-anchor="middle">derruba 3</text><rect x="176" y="206" width="100" height="46" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="226" y="225" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">único</text><text x="226" y="243" font-size="15" fill="#facc15" text-anchor="middle">derruba 2</text><rect x="288" y="206" width="100" height="46" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="338" y="225" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">rede</text><text x="338" y="243" font-size="15" fill="#34d399" text-anchor="middle">derruba 0</text><path d="M110 104L154.0 65.3" stroke="#94a3b8" stroke-width="2.5"/><path d="M160 60L155.7 71.8L147.8 62.8z" fill="#94a3b8"/><path d="M60 206L60.0 160.0" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 152L66.0 163.0L54.0 163.0z" fill="#fb8b8b"/><path d="M218 206L209.5 159.9" stroke="#facc15" stroke-width="2.5"/><path d="M208 152L215.9 161.7L204.1 163.9z" fill="#facc15"/><path d="M204 104L200.7 68.0" stroke="#facc15" stroke-width="2.5"/><path d="M200 60L207.0 70.4L195.0 71.5z" fill="#facc15"/><path d="M338 206L334.6 160.0" stroke="#34d399" stroke-width="2.5" stroke-dasharray="5 5"/><path d="M334 152L340.8 162.5L328.8 163.4z" fill="#34d399"/><text x="200" y="280" font-size="15" fill="#a9b7c6" text-anchor="middle">a câmera alugada também cai com a frente</text></svg>
```

::: teorema Acrescentar um motivo nunca derruba uma decisão
Chame de $V(A)$ o conjunto do que fica de pé com o conjunto $A$ de suposições verdadeiras. Se $A \subseteq B$, então $V(A) \subseteq V(B)$. E, se uma decisão ganha um motivo suficiente a mais, nenhum $V(A)$ diminui.
:::

::: demonstracao
O programa parte de $A$ e acrescenta, em rodadas, toda decisão que tenha um motivo inteiro. Compare as rodadas a partir de $A$ e de $B$. No começo, o que está de pé com $A$ está contido no que está de pé com $B$. Suponha que isso valha até certa rodada. Uma decisão acrescentada na rodada seguinte, a partir de $A$, tem um motivo cujas peças estão todas de pé com $A$; pela suposição, estão de pé com $B$, e ela também entra lá. Por indução, a inclusão vale em todas as rodadas, e portanto no fim. Para a segunda parte, repita o argumento com o mesmo $A$ e os dois conjuntos de motivos: todo motivo antigo continua disponível, então tudo o que entrava continua entrando.
:::

O teorema dá uma saída que a equipe esquece. Diante de uma suposição pesada, testar é uma opção. A outra é **dar à decisão um segundo motivo**, que não dependa dela. O disco externo fez isso com a rede. Para as caixas, seria adiar a devolução de metade delas.

O modelo tem um limite. Ele trata cada motivo como inteiro ou perdido, e a vida tem meio-termo: 5% de fichas apagadas não derrubam a decisão de Inês, e 60% derrubam. Escreva o número que faz diferença junto da suposição.

## Qual testar primeiro?
O desafio da primeira passada comparou a perda esperada com o custo do teste e escolheu duas suposições para testar. Falta uma pergunta: se só uma pessoa pode testar, uma coisa de cada vez, por onde ela começa?

Depende do que acontece quando um teste falha. Imagine que **qualquer** falha obrigue a parar e refazer o plano. Então o objetivo é descobrir a má notícia, se houver, gastando o mínimo de dias. Cada teste $i$ custa $c_i$ dias e tem chance $q_i$ de falhar.

::: teorema Comece pela menor razão entre custo e chance de falhar
Se os testes são independentes e a primeira falha encerra a sequência, o tempo médio de teste é mínimo na ordem crescente de $c_i / q_i$.
:::

::: demonstracao
Tome uma ordem qualquer e dois testes vizinhos nela, $i$ e depois $j$. Chame de $P$ a chance de chegar até eles sem falha. A contribuição dos dois para o custo médio é $P\,(c_i + (1-q_i)\,c_j)$. Trocando os dois de lugar, passa a ser $P\,(c_j + (1-q_j)\,c_i)$. O que vem antes não muda. O que vem depois também não, porque a chance de passar pelos dois é $(1-q_i)(1-q_j)$ nas duas ordens. A diferença entre a primeira e a segunda é $P\,(q_j c_i - q_i c_j)$. Ela é positiva exatamente quando $c_i/q_i > c_j/q_j$. Então, sempre que dois vizinhos estão com a razão maior na frente, trocá-los reduz o custo. Trocando até não haver mais par assim, chega-se à ordem crescente, e nenhuma ordem é melhor que ela.
:::

O resultado é antigo e aparece na revisão de Tonguç Ünlüyurt sobre testes em sequência como o caso resolvido de que os outros partem [@unluyurt2025, p. 7]. A demonstração acima é a versão da aula. O programa confere com os números do museu, experimentando as seis ordens possíveis.

```python rodar
from itertools import permutations

testes = {
    "fichas legíveis": (2, 0.30),
    "números únicos": (1, 0.20),
    "rede aguenta": (3, 0.10),
}


def custo_medio(ordem):
    total, chance_de_chegar = 0, 1
    for nome in ordem:
        dias, falha = testes[nome]
        total += chance_de_chegar * dias
        chance_de_chegar *= 1 - falha
    return total


for ordem in sorted(permutations(testes), key=custo_medio):
    print(f"{custo_medio(ordem):.2f} dias:", " > ".join(ordem))
print()
for nome, (dias, falha) in testes.items():
    print(f"{nome}: {dias} / {falha} = {dias / falha:.1f}")
```

A melhor ordem começa pelos **números repetidos**, e não pelas fichas. O teste é mais curto, e 20% de chance de falhar em um dia rende mais notícia por dia que 30% em dois. A diferença para a segunda melhor ordem é de um décimo de dia. A diferença para a pior passa de um dia inteiro.

Na primeira passada, a solução pôs as fichas na frente. Não há contradição: as perguntas são diferentes. Lá, cada suposição tinha o próprio prejuízo, e as fichas têm o maior. Aqui, qualquer falha para tudo, e o tamanho do prejuízo sai da conta. Antes de copiar uma regra de ordem, diga em uma frase o que acontece quando um teste falha. Na dúvida, com testes tão curtos, faça os dois na mesma semana e guarde a energia para a discussão seguinte.

## Parar para testar ou seguir enquanto testa?
A equipe de fotografia chega amanhã, e a amostra de Inês leva dois dias. Alguém propõe esperar. Outra pessoa acha absurdo deixar todo mundo parado. Dá para separar as duas coisas.

Cada dia parado custa um dia de trabalho, com certeza. Cada dia trabalhado sobre uma suposição que pode ser falsa custa, em média, $q$ dias de trabalho a refazer, em que $q$ é a chance de ela ser falsa. Com $q = 0{,}30$, seguir por dois dias põe em jogo 0,6 dia em média. Parar custa 2.

Enquanto o que se faz puder ser refeito, **seguir enquanto se testa quase sempre ganha**, porque $q$ é menor que 1. A conta vira em três situações:

- o que se faz por cima **não pode ser refeito**: devolver a caixa, publicar, demolir;
- refazer custa **mais** que fazer: desmontar, avisar quem já usou, pedir desculpa;
- o teste **nunca acaba**: ninguém tem dona e data para ele, e os dias se somam.

A terceira é a armadilha. "Vamos seguindo e depois conferimos" é uma boa decisão no primeiro dia. No trigésimo, a perda esperada já é de nove dias, e ninguém lembra que havia algo a conferir. Seguir sem parar só é barato com um dia marcado para saber.

## Uma rodada de suposições em quarenta minutos
O manual de análise já citado traz um método de quatro passos: escrever a conclusão atual, listar as premissas ditas e não ditas, perguntar por que cada uma precisaria ser verdade e guardar só as indispensáveis [@primer2009, p. 9]. Adaptado ao museu, com tempos que são sugestão da aula:

1. **Cinco minutos.** Abel escreve no quadro o plano em uma frase: "em junho, as vinte mil fichas estarão pesquisáveis e as caixas, devolvidas".
2. **Dez minutos, em silêncio.** Cada pessoa completa três vezes a frase "isto só funciona se...". Sem conversar, para que a primeira ideia não vire a única.
3. **Dez minutos.** Todas as frases vão para o quadro. As repetidas ficam juntas. Repetição é um bom sinal; frase que só uma pessoa escreveu também é.
4. **Dez minutos.** Para cada frase, três perguntas: dá para conferir hoje? o que cai se for mentira? quem saberia dizer? Risque as que não derrubam nada.
5. **Cinco minutos.** As três que sobraram com mais carga ganham dona, teste e data. O resto vai para a lista, sem reunião.

Quem trabalha com as fichas todo dia precisa estar na sala. No museu, a pessoa que limpa a reserva técnica já tinha visto a umidade em uma das estantes. Ninguém havia perguntado, e ela achava que todo mundo sabia.

## A lista do museu, depois da rodada
Estas são as linhas que saíram dali. Os dados são fictícios. Repare que as últimas colunas mudam de tipo para tipo.

| Tipo | Linha | Dona | Data | O que encerra |
|---|---|---|---|---|
| Suposição | A frente se lê em pelo menos 95% das fichas. Sustenta: só a frente; câmera; devolver as caixas | Inês | conferir até 18 de março | amostra de 200, com as da estante úmida |
| Suposição | Nenhum número de ficha se repete. Sustenta: nome dos arquivos; devolver as caixas | Caio | conferir até 20 de março | busca por repetidos no livro de tombo |
| Problema | O disco encheu; falta a compra | Abel | 17 de março | espaço livre para duas semanas |
| Risco | O scanner pode chegar depois de abril | Naila | rever em 20 de março | chegou, ou a câmera dá conta |
| Decisão | Fotografar só a frente, porque o verso repete o carimbo | Inês | 2 de março | não encerra; cai se a primeira linha cair |

A última célula é a mais importante da tabela. A decisão aponta para a suposição, e a suposição aponta para a decisão. Quando Inês terminar a amostra, as duas linhas se resolvem juntas.

# linhas
## Como uma linha muda de tipo
As quatro listas são uma só vista em momentos diferentes. O que dá vida a ela são as passagens. Cada uma tem uma regra.

```svg alt="Suposição que era mentira e risco que aconteceu levam a problema; problema leva a decisão; decisão leva de volta a suposição" legenda="Siga as setas. A amarela, à esquerda, é a que fecha o ciclo: toda decisão nova cria algo que ninguém conferiu ainda."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><rect x="14" y="20" width="130" height="46" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="79" y="49" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">suposição</text><rect x="256" y="20" width="130" height="46" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="321" y="49" font-size="16" fill="#c084fc" text-anchor="middle" font-weight="700">risco</text><rect x="135" y="132" width="130" height="46" rx="8" fill="#3a1c22" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="161" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">problema</text><rect x="135" y="244" width="130" height="46" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="200" y="273" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">decisão</text><path d="M100 66L152.6 124.1" stroke="#94a3b8" stroke-width="2.5"/><path d="M158 130L146.2 125.9L155.1 117.8z" fill="#94a3b8"/><text x="116" y="104" font-size="15" fill="#e6edf3" text-anchor="end">era mentira</text><path d="M300 66L247.4 124.1" stroke="#94a3b8" stroke-width="2.5"/><path d="M242 130L244.9 117.8L253.8 125.9z" fill="#94a3b8"/><text x="284" y="104" font-size="15" fill="#e6edf3" text-anchor="start">aconteceu</text><path d="M200 178L200.0 234.0" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 242L194.0 231.0L206.0 231.0z" fill="#94a3b8"/><text x="212" y="214" font-size="15" fill="#e6edf3" text-anchor="start">uma escolha resolve</text><path d="M135 268H34V76" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M34 66l-6 11h12z" fill="#facc15"/><text x="44" y="214" font-size="15" fill="#facc15" text-anchor="start">e agora</text><text x="44" y="232" font-size="15" fill="#facc15" text-anchor="start">supomos que...</text></svg>
```

1. **Suposição que se confirma** vira fato e sai da lista. Anote como foi confirmada e quando. "Conferida em 200 fichas, 197 legíveis, em 18 de março" serve a quem perguntar em junho.
2. **Suposição que cai** vira problema, no mesmo dia, e leva junto a lista do que se apoiava nela. É a passagem mais esquecida. A equipe risca a suposição, com alívio por ter descoberto, e esquece as três decisões que ficaram sem chão.
3. **Risco que acontece** vira problema. A linha antiga se encerra com a data, e a nova aponta para ela. Assim dá para saber, depois, quais problemas tinham sido previstos.
4. **Problema que se resolve com uma escolha** gera uma decisão. "Compramos o disco maior" tem custo e motivo, e alguém vai perguntar por quê.
5. **Decisão tomada** cria suposições novas. Escolher fotografar só a frente **criou** a suposição sobre a frente. Este é o caminho de volta que faz da lista um ciclo. Toda decisão nova merece a pergunta: o que passamos a supor hoje?

Uma linha que muda de tipo não muda de lugar em silêncio. Quem a moveu avisa a dona nova. A passagem é o ponto em que as coisas se perdem, porque cada pessoa acha que a outra lista ficou com o assunto.

## Da conversa para a lista, frase por frase
Ninguém fala em linhas. As pessoas falam em frases misturadas, e transformar uma na outra é a habilidade mais prática desta aula. Este é um trecho inventado de conversa no museu, com o que cada frase vira.

| Quem | O que disse | O que é |
|---|---|---|
| Naila | "O scanner deve chegar em abril, eles nunca atrasam." | **Risco** disfarçado de certeza. "Nunca atrasam" é a suposição por trás, e dá para conferir com quem já comprou deles |
| Caio | "Eu já resolvi o disco, falta só a compra." | **Problema** aberto. "Só" esconde a parte que falta |
| Inês | "O verso é tudo carimbo, então combinamos de não fotografar." | **Decisão**, com motivo. E uma suposição: que é carimbo em todas |
| Abel | "Vamos ficar de olho na umidade." | Ainda não é nada. Quem olha, onde, e o que faria ao ver? |
| Naila | "Seria bom ter mais gente." | Um desejo. Pergunte o que deixa de ser feito hoje por falta de gente |

Três palavras funcionam como sinal. **"Só"** costuma cobrir o que falta. **"Sempre"** e **"nunca"** costumam cobrir uma suposição. **"A gente"** costuma cobrir uma linha sem dona. Quem anota não precisa interromper com um conceito. Uma pergunta curta resolve: "falta de quem?", "como sabemos?", "quem de nós?".

Leia as linhas em voz alta no fim e pergunte a cada pessoa se é isso mesmo. A tradução é uma interpretação, e quem traduz tem poder. "Não temos gente" pode sair no papel como "resistência da equipe", e a pessoa que falou não vai se reconhecer.

## "Confirmado" tem degraus
Encerrar uma suposição pede dizer **como** ela foi conferida. Quatro degraus, do mais fraco ao mais forte.

1. **Alguém disse.** Vale o que vale a pessoa, e depende do que ela ganha com a resposta.
2. **Está em um documento.** O documento diz como deveria ser. Na sonda de Marte, a unidade certa estava no documento, e o arquivo trazia outra.
3. **Foi medido em uma amostra.** Diz como é, em parte dos casos. Pergunte quem escolheu a amostra: as fichas mais fáceis de pegar costumam ser as mais bem guardadas.
4. **Foi visto no uso real.** Alguém fez a tarefa inteira, com os dados de verdade, até o fim.

Não é preciso chegar ao quarto em tudo. Suposição que não derruba nada fica bem no primeiro. A que sustenta devolver as caixas não pode parar no segundo. Escreva o degrau ao lado da palavra "confirmada", e a lista passa a mostrar onde a certeza é emprestada.

Os degraus são uma ordenação desta aula. Nos dois casos de Marte contados adiante, o erro morava entre o segundo degrau e o terceiro: o papel dizia uma coisa, e o equipamento fazia outra.

## Quatro campos em todas, e um próprio de cada tipo
Todas as linhas têm texto, dona, data e situação. A tentação é parar aí, com uma planilha uniforme. O campo que gera ação é o quinto, e ele é diferente em cada tipo.

| Tipo | O quinto campo | Frase que ele impede |
|---|---|---|
| Risco | o sinal que avisaria | "Ninguém poderia ter previsto" |
| Suposição | o que se apoia nela | "Era só um detalhe" |
| Problema | o que falta, e de quem | "Estamos trabalhando nisso" |
| Decisão | o motivo, em uma linha | "Alguém decidiu isso, não sei quem" |

"O que falta, e de quem" foi a pergunta que destravou o disco. "Estamos trabalhando nisso" descreve esforço. "Falta a assinatura do Abel" descreve uma distância, e uma pessoa pode percorrê-la.

## Três datas que se confundem
A coluna "data" esconde três ideias. A do risco da Naila é de **revisão**: quando olhar de novo. A do disco é de **prazo**: quando precisa estar resolvido. A da suposição é de **validade**: até quando a equipe aceita seguir sem saber.

A terceira quase nunca é escrita, e é a mais útil. Ela sai de uma pergunta simples: em que dia vai acontecer a primeira coisa difícil de desfazer que depende disto? As caixas voltam em junho. A câmera é alugada em 23 de março. Então a suposição vence no dia 22, e não "quando der".

Misturar as três produz a reunião que Inês conhecia. Uma linha com data de revisão vencida pede um olhar de dois minutos. Uma com prazo vencido pede ajuda. Uma suposição vencida pede que **alguém pare** a decisão que ia se apoiar nela. As três ficam vermelhas na planilha, com a mesma cor.

## A aviação adia problemas, e põe um relógio em cada um
Adiar um problema não é desleixo. Um avião pode decolar com certos equipamentos sem funcionar. O que torna isso aceitável é a forma. Cada empresa aérea tem uma **lista de equipamentos mínimos**, aprovada pela agência de aviação civil. Ela diz quais itens podem ficar inoperantes, em que condições e **por quanto tempo**. Se o conserto não vai caber no prazo, por motivo fora do controle da empresa, ela precisa pedir uma extensão **antes**, e o pedido é individual, para cada item. A agência aprova ou não [@anac2026].

Compare com a lista do escritório. Quatro diferenças ensinam.

**O prazo foi decidido antes do defeito.** Quem está atrasado, com o avião cheio, não discute se uma semana é muito. No projeto, a gravidade costuma ser negociada por quem tem pressa, no pior momento.

**Quando o prazo acaba, a permissão acaba junto.** No museu, uma linha vencida continua lá, com a data em vermelho, e o trabalho segue igual.

**Prazo novo é um ato, com quem aprova.** Não é uma célula que se edita. Alguém de fora da pressa precisa concordar, uma linha por vez. Prorrogar 127 linhas de uma vez, como no caso que veremos na próxima parte, seria impossível nesse desenho.

**O que não está na lista não pode esperar.** Uma equipe copia isso em uma frase: "sem espaço em disco, dado pessoal exposto e risco a alguém nunca são adiados".

O rigor do avião não cabe em um projeto de fichas. O que se copia é a ideia: **problema adiado precisa de uma consequência automática quando o prazo vence**. Pode ser pequena. "Se o disco não chegar até sexta, a fotografia para" já muda a conversa de quarta-feira.

## A dona precisa ter o que falta
Na primeira passada, a linha do disco mudou de Caio para Abel. A regra por trás é curta: **a dona de uma linha é a pessoa mais próxima do trabalho que consegue, sozinha, fazer a próxima coisa acontecer.** As duas metades importam. Só a primeira põe o nome de quem não pode. Só a segunda empurra tudo para a direção, que não sabe do assunto e vira gargalo.

Um teste de três perguntas, feito em voz alta, antes de escrever o nome:

- O que precisa acontecer em seguida?
- Você pode fazer isso sem pedir licença a ninguém?
- Se não, de quem é o "sim"? A linha é dessa pessoa, até o "sim". Depois volta.

Repare que a dona muda **durante** a vida da linha. Abel tem o disco até a assinatura. Caio tem de volta quando a caixa chega. Um campo com o nome da dona de hoje vale mais que um com a "responsável geral", que nunca muda e nunca age.

Quem anota a linha também não deve virar dona por castigo. Se apontar um problema custa ficar com ele, as pessoas aprendem a não apontar. Escreva "visto por" em um campo separado e agradeça.

## A lei das licitações usa o mesmo critério para escolher a dona
A regra da dona que pode agir tem uma versão jurídica no Brasil. A Lei 14.133, das licitações, permite que o contrato traga uma matriz de riscos, que reparte entre o governo e a empresa o que pode dar errado depois da assinatura. E diz com que critério repartir: a natureza do risco, quem se beneficia do que foi contratado e **a capacidade de cada lado para melhor gerenciá-lo** [@lei14133, art. 103, § 1º]. Em obras e serviços de grande vulto, a matriz é obrigatória [@lei14133, art. 22, § 3º].

O terceiro critério é o teste das três perguntas com outra roupa. O contrato não pergunta de quem é a culpa nem quem manda mais. Pergunta quem está em melhor posição para evitar ou aguentar o problema.

A lei acrescenta uma peça que falta nas listas de escritório: a alocação tem **preço**. Os riscos entregues à empresa entram no valor do contrato [@lei14133, art. 103, § 3º]. Dentro de um time também há preço, e ninguém o escreve. Dar a Caio a linha do disco custa horas dele. Se a semana já estava cheia, algo vai sair dela. Pergunte o quê, na hora em que o nome é escrito. Uma linha aceita sem abrir espaço para ela é uma promessa feita com o tempo de outra tarefa.

A comparação para aí. Um contrato opõe duas partes que podem ir à justiça. Um time quer que a informação circule, e tratar cada linha como cláusula faz as pessoas esconderem o que sabem. Quem for usar a matriz em uma contratação real precisa de apoio jurídico.

## Que prova encerra cada tipo
Fechar sem prova é o jeito mais comum de uma lista mentir. A prova muda conforme o tipo.

- **Suposição**: um número, uma amostra ou um documento, com data. "O fornecedor confirmou" exige a pergunta: confirmou o quê, por escrito?
- **Problema**: o efeito sumiu para quem sofria. O disco comprado não encerra. Encerra a fotografia trabalhando com espaço.
- **Risco**: passou o momento em que podia acontecer, ou ele foi eliminado de propósito. A conversa completa está em [aula:registrorisco].
- **Decisão**: não se encerra. É substituída por outra, que diz qual caiu.

Existe um quinto desfecho legítimo e raro: **desistir**. "Não vamos resolver; aceitamos fotos sem nome padronizado em 300 fichas; decidido por Abel." É uma decisão. A linha sai da lista dos problemas e entra na das escolhas. Difere de deixar vencer, que tem o mesmo efeito e nenhum autor.

## A melhor suposição é a que se confere sozinha
Uma pessoa confere uma vez. Depois o mundo muda, e a suposição volta a ser suposição. "Nenhum número se repete" era verdade no dia da busca, e na semana seguinte entraram fichas de outra coleção.

Quando for barato, troque a linha por um **teste que roda no lugar onde a suposição é usada**. No museu, o programa que grava a foto pode recusar um nome que já existe e avisar Caio. A suposição deixa de depender da memória de alguém. A planilha que recebe datas pode rejeitar a que não estiver no formato combinado. O arquivo que chega de outra equipe pode trazer a unidade escrita, e quem lê pode parar se ela não for a esperada. Uma conferência assim, na entrada do cálculo da trajetória, teria feito a pergunta que ninguém fez; é uma inferência desta aula, e o relatório recomenda verificações de unidade em termos mais gerais [@mco1999, p. 7].

Três cuidados. O aviso precisa chegar a uma dona, ou vira ruído. O teste confere só o que alguém pensou em conferir. E a linha não some da lista: ela muda para "conferida automaticamente por ___; quem recebe o aviso é ___". No dia em que alguém desligar o teste para acelerar o programa, essa frase dirá o que se perdeu.

## Como escrever a data para que a planilha não minta
A falha do contrato do scanner tem uma cura mais funda que formatar a coluna. Texto se ordena da esquerda para a direita. "20/02" põe na frente o pedaço que menos importa. Se a data for escrita do maior pedaço para o menor, com zeros, a ordem do texto **é** a ordem do tempo.

::: teorema Ano, mês e dia, com zeros, ordenam sozinhos
Escreva cada data como `AAAA-MM-DD`, com quatro algarismos no ano e dois no mês e no dia. A ordem alfabética dessas palavras coincide com a ordem das datas.
:::

::: demonstracao
Todas as palavras têm dez caracteres, e os traços estão nas mesmas posições. A ordem alfabética compara a primeira posição em que duas palavras diferem. Se ela está no ano, os anos têm a mesma quantidade de algarismos, e o primeiro algarismo diferente decide qual número é maior; a data de ano maior vem depois, seja qual for o resto. Se os anos são iguais, a diferença está no mês, e o mesmo argumento vale com dois algarismos. Se mês e ano coincidem, está no dia. Nos três casos, a palavra que vem depois é a data que vem depois.
:::

Os zeros não são enfeite. A última linha do programa mostra o que acontece sem eles.

```python rodar
br = ["09/03/2026", "16/03/2026", "20/02/2026", "05/01/2027"]
iso = ["2026-03-09", "2026-03-16", "2026-02-20", "2027-01-05"]
print("dia primeiro:", sorted(br))
print("ano primeiro:", sorted(iso))
print("sem zero:", sorted(["2026-3-9", "2026-10-1"]))
```

Sem o zero, outubro aparece antes de março. O formato com ano primeiro é também o que menos se confunde entre países: "03/04" é abril em um lugar e março em outro. Em lista que circula, escreva `2026-03-04`, ou o mês por extenso.

# quebre
## Uma nave se perdeu com as quatro letras em jogo
Em setembro de 1999, a sonda Mars Climate Orbiter chegou a Marte e nunca mais respondeu. A causa ficou famosa: um programa em terra entregava a força dos propulsores em libras, e quem calculava a trajetória lia newtons. Um número era 4,45 vezes o outro. A história costuma parar aí, como piada sobre unidades. O relatório da comissão de investigação conta outra, e ela tem as quatro letras desta aula.

**A suposição.** A documentação exigia unidades métricas. Quem modelava a trajetória supôs que o dado vinha como a documentação mandava [@mco1999, p. 6]. Era uma suposição razoável, e conferi-la levaria pouco. Havia uma segunda, mais larga: a equipe de navegação imaginava que a sonda era muito parecida com a anterior, a Mars Global Surveyor, e por isso não procurou conhecer as diferenças [@mco1999, p. 22].

**A decisão que não viajou.** Uma das diferenças era importante. Os painéis solares da nova sonda eram assimétricos, e a pressão da luz do Sol a fazia girar. Previa-se virá-la todo dia para compensar. Estudos concluíram que não era preciso, e a manobra foi retirada do plano. Com isso, os propulsores passaram a ser acionados de 10 a 14 vezes mais do que a navegação esperava. A decisão e o efeito dela **não foram comunicados** à equipe de navegação [@mco1999, p. 21]. Cada acionamento somava um pouco do erro de unidade.

**O problema fora da lista.** Durante a primavera e o verão de 1999, quem trabalhava no cálculo notou que as contas não batiam. A preocupação foi relatada informalmente [@mco1999, p. 13]. Existia um sistema de registro para isso, com nome próprio: Incidente, Surpresa, Anomalia. A equipe usou e-mail. A comissão escreveu que a falta de uso do registro contribuiu para que o problema escapasse pelas frestas [@mco1999, p. 22]. Parte da equipe nem sabia para que o registro servia [@mco1999, p. 24].

**O risco com resposta de papel.** Havia uma quinta manobra de correção, reservada para emergência. Pouco antes da chegada, alguém pediu que fosse feita. O pedido foi discutido em voz alta e não foi atendido: as análises e os testes que ela exigia nunca tinham sido concluídos [@mco1999, p. 19]. O plano existia no cronograma e não existia no mundo.

A sonda devia passar a 226 quilômetros da superfície. Os cálculos feitos depois indicaram 57. O mínimo para sobreviver era 80 [@mco1999, p. 13-14].

```svg alt="Três alturas sobre Marte: 226 km planejados, 80 km de mínimo e 57 km calculados depois" legenda="As alturas estão em escala entre si. A linha tracejada é o limite. O erro não foi grande diante da viagem; foi grande diante da margem."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><path d="M0 240Q200 224 400 240V300H0z" fill="#7c3f2a"/><text x="200" y="272" font-size="16" fill="#ffd9c7" text-anchor="middle" font-weight="700">Marte</text><path d="M150 46.7H388" stroke="#34d399" stroke-width="3"/><text x="142" y="51.68000000000001" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">226 km</text><text x="268" y="39.68000000000001" font-size="15" fill="#34d399" text-anchor="middle">altura planejada</text><path d="M150 166.4H388" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="142" y="164.4" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">80 km</text><text x="268" y="159.4" font-size="15" fill="#facc15" text-anchor="middle">mínimo para sobreviver</text><path d="M150 185.3H388" stroke="#fb8b8b" stroke-width="3"/><text x="142" y="197.26" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">57 km</text><text x="268" y="202.26" font-size="15" fill="#fb8b8b" text-anchor="middle">altura calculada depois</text><path d="M60 46L60.0 176.0" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 184L54.0 173.0L66.0 173.0z" fill="#fb8b8b"/><text x="72" y="112" font-size="15" fill="#fb8b8b" text-anchor="start">diferença:</text><text x="72" y="131" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">169 km</text></svg>
```

Olhe o que **não** faltou. Não faltou gente competente, nem quem percebesse, nem sistema de registro, nem plano de emergência. Faltaram as passagens. A suposição não tinha quem a conferisse. A decisão não levou aviso a quem dependia dela. O problema não chegou à lista onde alguém com poder o veria.

::: limite Cuidado com a clareza de quem lê depois
O relatório foi escrito sabendo o fim. Em qualquer projeto há dezenas de contas que não batem, e a maioria não é nada. A comissão teve pouco tempo: publicou em novembro, para proteger a sonda seguinte, que pousaria em dezembro. Não se prova que o registro teria salvado a nave. Prova-se menos, e é suficiente: havia informação para fazer a pergunta, e nenhum caminho que a levasse a quem podia parar.
:::

## A nave seguinte tinha a lista corrigida e caiu por outra suposição
A comissão correu para salvar a segunda sonda, a Mars Polar Lander, que pousaria em dezembro. Pediu conferência das unidades, treino no registro de anomalias, reunião diária. A nave também se perdeu. O relatório sobre ela é tão instrutivo quanto o primeiro, e é menos citado.

A causa provável foi esta. Os pés da sonda tinham sensores para avisar que ela tocara o chão, e o aviso desligava os motores. Quando os pés se abriam, ainda no alto, o tranco podia gerar um sinal falso de toque. O programa guardou o sinal. A 40 metros de altura, ele passou a prestar atenção nos sensores, encontrou o "toque" guardado e cortou os motores [@mpl2000, p. 26].

Agora a parte que interessa. O sinal falso **era conhecido**: aparecera nos testes de abertura dos pés. Mas quem projetava o programa não sabia dele. A exigência de ignorar o sensor antes dos 40 metros existia, sem dizer o motivo, e se perdeu na passagem para o documento do programa [@mpl2000, p. 121-122]. Na revisão, bem frequentada, ninguém levantou o assunto. A pessoa responsável pelo sensor não estava presente [@mpl2000, p. 124].

Três lições para a sua folha.

**Uma regra sem motivo se perde.** "Não ler o sensor antes de 40 metros" parecia detalhe. "Porque a abertura dos pés gera um toque falso" ninguém cortaria. É o quinto campo da decisão.

**A lista corrige o último desastre.** A equipe conferiu unidades, que era o erro da vez anterior. Uma rodada de suposições precisa começar do plano de hoje, e não do susto de ontem.

**Quem sabe precisa estar na sala.** Nenhum formato de lista substitui a pessoa que viu o sinal no teste. Pergunte, no convite: quem já tocou nisto que nós só conhecemos por documento?

A comissão considerou que havia pouca dúvida sobre a causa, e avisou que faltavam dados para excluir as outras, porque a nave não transmitia durante a descida [@mpl2000, p. xi].

## Uma folha de pagamento que já sabia a resposta
O segundo caso tem listas de sobra. Em 2016, o governo do Canadá trocou o sistema que pagava seus servidores. Um ano depois, havia 494.500 pedidos de acerto pendentes e 520 milhões de dólares canadenses em pagamentos errados, para mais ou para menos [@canada2018, p. 2].

A economia prometida dependia de uma suposição. Cada atendente cuidava, em média, de 184 fichas de servidores. Com o centro único, seriam 200. Com o sistema novo, 400. Em julho de 2015, meses **antes** da entrada em operação, o ministério mediu: eram 150. A auditoria registra que a expectativa de dobrar foi mantida, quando o resultado pedia rever a suposição [@canada2018, p. 9].

Este é um caso diferente do da sonda. A suposição estava escrita. Foi testada. **O teste a desmentiu, e nada aconteceu.** A linha não virou problema, porque ninguém a moveu.

O resto segue o padrão. De 111 funções examinadas pela auditoria, 30 tinham sido retiradas ou adiadas. Das que sobraram, um quinto não passou nos testes e não foi testado de novo. O piloto, que mostraria o sistema em uso real, foi cancelado porque o sistema tinha defeitos graves demais para um piloto [@canada2018, p. 4-5]. Quando catorze órgãos disseram estar muito preocupados, a direção do projeto respondeu à alta administração que os problemas estavam resolvidos ou tinham procedimento para resolver [@canada2018, p. 13].

E a quarta letra: a decisão de pôr o sistema no ar **não foi documentada**, o que contrariava as regras do próprio projeto [@canada2018, p. 13].

Há uma lição sobre a coluna "situação". "Resolvido" e "tem procedimento para resolver" são coisas distintas, e a mesma frase juntou as duas. Se a lista tivesse um campo com a prova, a segunda não caberia.

::: limite De quem é este relato
A fonte é o relatório da comissão de contas públicas do parlamento, que resume a auditoria. A auditoria existe para achar falhas, e o parlamento, para cobrar o governo. O caso também não mostra que uma lista melhor evitaria o desastre: as pessoas que decidiam tinham a informação, conforme a auditoria, e escolheram o prazo. Lista nenhuma resolve isso. Ela torna a escolha visível, com nome e data.
:::

## A lista onde as linhas morrem de velhice
Volte à auditoria interna brasileira, com um caso recente e de números públicos. Em 2026, o Instituto Federal Fluminense revisou 310 recomendações antigas. Atendidas: 40, ou 13%. Canceladas por perda de sentido: 35. Para 127, foi dado **prazo novo**. E 108, mais de um terço, foram encerradas como não implementadas, por terem passado do limite de tempo, com uma expressão que vale guardar: **assunção tácita do risco** pela gestão [@iff2026, p. 4].

Leia devagar. A recomendação apontava uma fragilidade. O tempo passou. A regra diz que, passado tempo suficiente, considera-se que a gestão aceitou o risco. Ninguém disse "aceito". O silêncio disse, como em [aula:assincrono], e aqui ele encerrou 108 linhas.

A regra tem defesa. Uma lista que nunca encerra nada também mente, e o relatório argumenta que fechar as antigas libera esforço para as que ainda importam [@iff2026, p. 5]. O encerramento é honesto, porque a palavra usada é "não implementada". O que falta é o ato: alguém que olhe as 108 e escreva, com o nome, quais aceita.

O prazo novo merece a mesma pergunta da primeira passada: o que vai ser diferente desta vez? Dar data nova a 41% de uma lista é o gesto de "manter com Caio", repetido 127 vezes. Pode ser certo, se algo mudou. Se nada mudou, em um ano as linhas estarão no outro grupo.

Por que as linhas não andam? Frias perguntou a quem audita e a quem é auditado, no instituto de Pernambuco. Saíram 33 fatores. Entre os que os dois lados apontaram estão falta de estrutura, dificuldade de relacionamento entre setores, dependência de outras instâncias, mudança de gestão, outras prioridades e falta de conhecimento de quem precisava agir [@frias2021, p. 124-125]. Um auditor citou a ausência de prazo como uma das causas [@frias2021, p. 123]. Só uma parte disso se conserta escrevendo melhor. O resto é poder, gente e tempo, e a lista apenas mostra onde eles faltam.

## Uma lista mais completa, e nenhum indicador melhor
Se a lista estivesse sempre em dia, o resultado melhoraria? Parece que sim. Na medicina, alguém testou, com sorteio.

O prontuário tem a sua lista de problemas, e ela sofre do que você imagina. Em dez instituições de três países, Adam Wright e colegas procuraram pessoas cujo exame indicava diabetes e viram se a doença estava na lista. A proporção foi de 60,2% a 99,4%, com média de 78,2% [@wright2015]. Um dos traços das melhores era a responsabilidade dividida: a lista não dependia só de médicas e médicos.

Depois, o grupo construiu um aviso. Quando os dados sugeriam uma doença fora da lista, o sistema propunha acrescentá-la com um toque. Quatro redes de saúde sortearam quem veria o aviso. A lista melhorou muito: 4,6 vezes mais problemas acrescentados. E os indicadores de qualidade do cuidado, medidos em uma das redes, **não mudaram** de forma significativa [@wright2023].

::: debate O que o experimento diz sobre listas de projeto?
**Contra a lista:** ela pode ficar perfeita sem que ninguém seja mais bem cuidado. Registrar não é tratar.
**A favor:** a equipe do estudo lembra que a lista serve a outras coisas, como avisar quem atende em seguida, e que os indicadores usados talvez não captem isso. Quem já sabia do diabetes talvez já tratasse dele.
**A leitura desta aula:** o aviso resolveu a **anotação**. Não mexeu em quem age, com que tempo e com que poder. É a mesma distância entre a linha do disco com o nome de Caio e a linha com o nome de Abel. Se a sua melhoria for só na lista, espere um resultado só na lista.
:::

Para quem coordena, o estudo sugere uma medida. Não conte quantas linhas estão preenchidas. Conte quantas **mudaram algo fora da lista** no último mês. No museu, a reunião de nove minutos mudou duas.

## A planilha muda o que você escreveu
A Inês confiou em uma ordem errada. O problema é maior que o dela, e a ciência o mediu em público. Programas de planilha convertem sozinhos certos textos em datas. Um gene chamado SEPT2 vira 2 de setembro. Mark Ziemann e colegas examinaram artigos de 18 revistas de genética, de 2005 a 2015, e acharam nomes de genes estragados em 704 dos 3.597 artigos com listas em planilha: um em cada cinco [@ziemann2016].

O aviso foi muito divulgado. Alguns genes foram **rebatizados** para escapar da conversão. Cinco anos depois, uma busca mais ampla e com detector melhor, em artigos de 2014 a 2020, encontrou erros em 3.436 de 11.117: 31% [@abeysooriya2021]. As duas taxas não se comparam diretamente, porque o método mudou. A conclusão modesta é suficiente: saber do defeito não o eliminou.

Para a lista do projeto, três cuidados. Escreva a data com o ano primeiro. Confira um código que pareça data, como "MAR-3" para a terceira caixa da coleção Marítima. E, uma vez por mês, leia dez linhas da planilha contra a memória de quem as escreveu. Se três estiverem erradas, o problema da semana é a planilha.

## Uma técnica recomendada em toda parte e pouco testada
A rodada de suposições soa como bom senso, e é honesto dizer quanto se sabe dela. O manual do governo dos Estados Unidos a recomenda e a ilustra com um caso contado depois do fato: uma série de crimes em 2002 em que se supôs, cedo demais, quem era o autor e que carro dirigia [@primer2009, p. 8]. Um exemplo escolhido por quem já sabe o fim mostra como a técnica **poderia** ter ajudado. Não mostra que ajuda.

Stephen Coulthart foi conferir. Em sua tese de doutorado, na Universidade de Pittsburgh, ele ouviu 80 analistas de um órgão de inteligência: um em cada três nunca usava essas técnicas. Na revisão que fez de uma amostra da literatura, encontrou apoio de moderado a forte para três delas. A verificação de suposições **não está** entre as três [@coulthart2015]. Lemos o resumo. Falta de prova não é prova de que não funciona; pode ser que ninguém tenha medido.

O estudo de Camuffo dá apoio indireto, em outro terreno. O que se pode afirmar hoje: escrever hipóteses e testá-las mudou decisões em experimentos com empresas pequenas. Que uma lista de suposições melhore projetos é plausível e não está demonstrado. A rodada custa quarenta minutos. Faça-a pelo preço, e meça.

## Uma máquina que acha as suposições
Suposições ficam escritas onde ninguém as procura. Chen Yang e colegas leram os comentários no código de nove ferramentas de aprendizado de máquina e acharam 3.084 frases em que alguém dizia estar supondo algo, espalhadas por 1.775 arquivos. Uma delas, sobre copiar dados entre dispositivos, era falsa em certos casos. O problema que ela causou seguia aberto havia mais de 17 meses, com treze pessoas envolvidas [@yang2021, p. 1].

Um estudo posterior do mesmo grupo pediu a programas que reconhecessem suposições em textos de dois projetos. Um modelo menor, treinado para isso, acertou muito, com medida F1 de 0,96. Os modelos de conversa, sem treino específico, ficaram entre 0,62 e 0,89 [@yang2024, p. 1, 22]. São versões que já mudaram, e textos de um só tipo de projeto.

Há um limite que nenhum número desses mostra. Os programas acham suposições **escritas**. A que derrubou a sonda não estava em lugar nenhum como suposição: estava na documentação como exigência cumprida. Use a máquina para varrer atas e mensagens e trazer candidatas. Deixe para as pessoas a pergunta "isto só funciona se...".

## Quem perde com uma lista bem feita
- **Quem tem o nome na linha.** Um problema com nome e data é uma ferramenta de trabalho e, nas mãos erradas, uma ficha de desempenho. Se a lista aparecer uma única vez em uma avaliação de pessoal, ela acaba no dia seguinte. Escreva essa regra no alto da folha.
- **Quem não foi à reunião.** Linhas pousam em ausentes. Nenhum nome entra sem um "sim" da própria pessoa.
- **Quem faz o trabalho invisível.** Organizar a lista, cobrar com jeito e avisar as donas toma horas. Costuma cair sempre na mesma pessoa, e quase nunca aparece como trabalho. Reveze ou reconheça.
- **Quem está fora do projeto.** "Problema: moradores reclamam do barulho" põe a dor de alguém como obstáculo ao objetivo. Reescreva do lado de quem sofre e veja se a dona continua a mesma.

## Quando não usar
Em um time de quatro pessoas que conversa todo dia, um quadro de tarefas e uma folha de decisões resolvem. Em um incidente, quem comanda decide, e a lista vem depois. Quando a contratante exige a lista para provar diligência, mantenha a dela, curta, e a sua, útil, e diga às pessoas qual é qual. E, quando as linhas voltam todo mês com data nova, pare de escrever. O problema não está na lista. Leve à direção **uma** linha, a que mais dói, com a pergunta: vamos resolver ou vamos aceitar?

# agora
## Exercícios, da linha ao projeto
::: exercicio 1. Que tipo é?
Classifique e reescreva, se preciso: (a) "O sistema novo aceita acentos"; (b) "Pode faltar energia no dia da mudança"; (c) "O contador está sem acesso desde segunda"; (d) "Vamos usar o modelo da outra escola"; (e) "A prefeitura vai liberar a verba em agosto"; (f) "Falta comprometimento da equipe".
:::

::: solucao
(a) **Suposição**: dá para testar hoje, com um nome acentuado. (b) **Risco**. (c) **Problema**; falta escrever de quem é o acesso. (d) **Decisão**, sem motivo. Escreva "porque já passou pela inspeção" e pergunte o que ela passa a supor: que as duas escolas têm a mesma regra.

(e) É um caso misto. Se a verba **já foi** aprovada, é suposição, e um telefonema confere. Se ainda vai ser votada, é risco. A frase esconde qual dos dois. (f) Nenhum dos quatro. É um julgamento sobre pessoas, sem fato. Pergunte o que aconteceu: "três tarefas venceram sem aviso em maio". Isso é um problema, e a causa ainda não se sabe.
:::

::: exercicio 2. A dona certa
"Problema: o relatório não fecha porque o setor de compras não envia os dados. Dona: Lívia, estagiária que faz o relatório. Prazo: sexta." Aplique o teste das três perguntas e reescreva.
:::

::: solucao
O que precisa acontecer em seguida? Compras enviar os dados. Lívia pode fazer isso sozinha? Não. De quem é o "sim"? De quem chefia compras, ou de alguém que possa pedir a essa pessoa. A linha vira: "falta o arquivo de maio, com compras. Dono: Otávio, chefe do setor de relatórios, até combinar com compras. Quarta-feira. Depois, Lívia fecha o relatório até sexta".

A linha original deixava uma estagiária responsável por outro setor. Na sexta, o atraso seria dela. A nova põe a conversa entre duas pessoas de mesmo peso.
:::

::: exercicio 3. O que cai?
Um bazar de escola tem as decisões: D1, "fazer no pátio", apoiada em S1, "não vai chover", ou em S2, "a tenda chega a tempo"; D2, "convidar três turmas", apoiada em D1 e em S3, "o pátio comporta 200 pessoas"; D3, "contratar som", apoiada em D1. O que cai se só S1 for falsa? E se S1 e S2 forem? Qual suposição você testaria primeiro?
:::

::: solucao
Só S1 falsa: D1 continua de pé pela tenda, e nada cai. S1 e S2 falsas: caem D1, D2 e D3. S3 falsa: cai só D2.

S3 é a primeira a testar. Ela já é verdadeira ou falsa hoje, medir o pátio leva uma hora, e nenhum outro motivo a substitui. S1 não é suposição: é risco, porque só o dia dirá. A resposta à chuva é cuidar de S2, com um telefonema e um sinal. O exercício mostra por que a tenda vale mais que a previsão do tempo: ela é um segundo motivo.
:::

::: exercicio 4. A ordem dos testes
Três suposições: A custa 4 dias e tem 50% de chance de ser falsa; B custa 1 dia e 10%; C custa 2 dias e 40%. Qualquer falha para o plano. Ache a melhor ordem e o tempo médio. A partir de que chance de falha B deveria ser a primeira?
:::

::: solucao
As razões são $4/0{,}5 = 8$, $1/0{,}1 = 10$ e $2/0{,}4 = 5$. A ordem é C, A, B. O tempo médio: $2 + 0{,}6 \times 4 + 0{,}6 \times 0{,}5 \times 1 = 2 + 2{,}4 + 0{,}3 = 4{,}7$ dias. Começar pelo teste mais curto, B, C, A, daria $1 + 0{,}9 \times 2 + 0{,}9 \times 0{,}6 \times 4 = 4{,}96$.

B passa à frente de C quando $1/q < 5$, isto é, com mais de 20% de chance de falhar. "Comece pelo mais rápido" é uma regra boa só quando as chances são parecidas.
:::

::: exercicio 5. Quando testar não compensa
Mostre que, se nenhum resultado do teste mudaria o que a equipe vai fazer, o teste não deve ser feito, por mais provável que seja a suposição estar errada. Depois dê uma exceção.
:::

::: solucao
Seja $a$ a ação planejada. O valor do teste é a diferença entre o resultado médio de escolher **depois** de saber e o de escolher agora. Se, para cada resultado possível, a melhor ação continua sendo $a$, os dois são iguais, e o teste vale zero. Como custa algo, o saldo é negativo.

A exceção está fora da conta: avisar alguém. Mesmo que o museu vá fotografar só a frente de qualquer jeito, saber que 10% estão apagadas permite dizer isso a quem vai pesquisar. A ação "contar a verdade" também é uma ação. Quem monta o modelo costuma esquecê-la na lista.
:::

::: exercicio 6. Leia a lista de outra pessoa
Uma lista fictícia tem 48 linhas: 30 riscos, 2 suposições, 14 problemas e 2 decisões. Nenhuma linha mudou de tipo em seis meses. O que você desconfia e o que pergunta primeiro?
:::

::: solucao
Três desconfianças. Com 14 problemas e nenhum risco que tenha virado problema, ou os problemas eram todos inesperados, ou ninguém liga uma linha à outra. Duas suposições para um projeto inteiro indicam que a pergunta não foi feita. E 14 problemas em seis meses sem uma decisão nova sugerem que as escolhas estão sendo tomadas fora da lista.

Primeira pergunta, dirigida a quem trabalha, e não a quem preenche: "qual foi a última escolha difícil que vocês fizeram, e onde está escrita?". Ela abre as outras. Evite começar pelos 30 riscos. É a parte mais arrumada e a que menos informa.
:::

::: exercicio 7. O painel que melhorou
Depois de um mutirão, um painel fictício mostra: linhas com dona, de 40% para 100%; linhas com data, de 55% para 100%; tempo médio de uma linha aberta, de 60 para 9 dias. A direção quer premiar o time. Que três verificações você faria antes, e que resultado de cada uma mudaria a sua opinião?
:::

::: solucao
1. **Quantas donas sabem que são donas?** Sorteie dez linhas e pergunte. Se metade não souber, os 100% são digitação. 2. **Como as linhas fecharam?** Separe resolvidas, canceladas e reabertas com outro número. Um tempo médio de nove dias pode ser um mutirão de cancelamentos, como na lista do Fluminense. 3. **O que mudou fora da lista?** Peça a quem sofria com três dos problemas fechados que diga se melhorou.

Se as três resistirem, o resultado é bom. O experimento com prontuários mostra por que a terceira é indispensável: lá, o preenchimento subiu muito, e os indicadores de cuidado ficaram onde estavam. Quanto ao prêmio, cuidado com o alvo. Premiar linhas fechadas ensina a fechar linhas.
:::

## Um caso de qualificação: a merenda e o aplicativo
::: exercicio 8. O caso
Uma rede fictícia de 40 escolas vai trocar o pedido de merenda em papel por um aplicativo, em 1º de agosto. Hoje é 10 de julho. Você herda a coordenação e esta lista, com seis linhas:

1. Suposição: "todas as escolas têm internet". Sem dona. Sem data.
2. Risco: "resistência das cozinheiras". Dona: Marli, supervisora. Rever em agosto.
3. Problema: "o aplicativo não aceita pedido de dieta especial". Dono: fornecedor. Situação: "em tratamento". Aberto em 2 de maio.
4. Decisão: "o papel acaba em 31 de julho". Sem autora.
5. Suposição: "as cozinheiras pedem uma vez por semana". Dona: Marli. Confirmada.
6. Problema: "faltam 12 tablets". Dono: Renato, da informática. Prazo: 5 de julho.

Fatos adicionais, inventados. O piloto foi feito em três escolas do centro. Marli confirmou a linha 5 perguntando a duas diretoras. São 61 crianças com alergia grave ou diabetes. A nutricionista-chefe soube da linha 3 ontem. A secretária de educação já anunciou a data na rádio. O fornecedor responde que a dieta especial "está prevista para a próxima versão".

Você tem uma reunião de trinta minutos com a secretária amanhã. Escreva: (1) a lista reescrita; (2) o que cai se cada suposição cair; (3) o que você leva à reunião e o que pede; (4) o que não dá para saber até lá.
:::

::: solucao Uma resposta defensável, comentada
**(1) A lista.** A linha 3 vai para o topo e muda de dona. O fornecedor não pode ser dono de um problema da rede: ele não responde pelas crianças. Dona: a nutricionista-chefe, que tem o conhecimento, junto com quem coordena, que pode manter o papel. "Em tratamento" vira "sem data; previsto para a próxima versão". A linha 2 não é risco; é um julgamento. O fato por trás precisa ser buscado: o que as cozinheiras disseram? A linha 4 ganha autora e motivo, ou deixa de ser decisão. A linha 5 volta a ser suposição: duas diretoras não são as cozinheiras, e ninguém perguntou nas escolas afastadas. A linha 6 está vencida há cinco dias; falta saber de quem é o "sim" da compra. A linha 1 ganha dona e data: ligar para 40 escolas leva um dia.

**(2) O que cai.** Se a internet falhar em algumas escolas, cai o uso do aplicativo **nelas** e cai a linha 4 inteira, porque o papel acaba para todas. Se os pedidos forem mais frequentes, cai a rotina desenhada e talvez o contrato de entrega. A decisão que todas as linhas sustentam é a 4. É ela que está em perigo, e não o aplicativo.

**(3) A reunião.** Uma frase primeiro: "a partir de 1º de agosto, 61 crianças ficam sem um modo seguro de pedir a comida delas". Depois, uma decisão a pedir, com três opções. Manter o papel só para dieta especial, em todas as escolas, até a versão nova ser testada pela nutricionista: preserva a data e cria dois caminhos. Começar só com as escolas conferidas: mais lento, mais seguro. Adiar tudo: o mais limpo e o mais caro para quem anunciou. **Recomendo juntar as duas primeiras.** Preço: dois processos por alguns meses e trabalho dobrado na cozinha. Revisão: quando a dieta especial passar em teste com casos reais, e não quando a versão sair.

O dano possível aqui é a saúde de uma criança. Ele não entra na conta de perda esperada nem é negociado contra a data.

**(4) O que não se sabe.** Quantas escolas têm internet na cozinha, que não é o mesmo que na secretaria. Se o fornecedor tem data. O que as cozinheiras pensam. Diga as três à secretária, com o dia em que cada uma terá resposta.

**Outra resposta também se sustenta:** adiar tudo por um mês. É melhor se as ligações mostrarem muitas escolas sem condição, porque dois processos em quarenta cozinhas também produzem erro. A escolha depende de um dado que se obtém em um dia. Dizer isso à secretária é parte da resposta.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Prioridade | Trata as seis por ordem | Põe a dieta no topo | Mostra que ela torna insegura a decisão da linha 4 |
| Tipos | Mantém os da lista | Corrige a 5 | Corrige a 2 e a 5 e diz que fato falta em cada uma |
| Donas | Cobra o fornecedor | Troca a dona da 3 | Separa quem sabe, quem pode e quem faz |
| Pedido | "Precisamos de apoio" | Três opções com preço | Recomenda, dá condição de revisão e diz o que não sabe |

## Uma folha para começar hoje
Copie, apague os exemplos e use. Cabe em uma página de propósito.

- **No alto:** o que este projeto quer entregar, em uma frase. E: "esta folha não é usada para avaliar pessoas".
- **Suposição:** isto só funciona se ___. Sustenta ___. Confere ___, até o dia ___, porque nesse dia vamos ___.
- **Risco:** pode acontecer ___. O sinal seria ___. Quem olha é ___, de novo no dia ___.
- **Problema:** aconteceu ___, e quem sofre é ___. Falta ___, de ___. Até o dia ___. Estará resolvido quando ___.
- **Decisão:** escolhemos ___, porque ___. Quem decidiu foi ___, no dia ___. Agora supomos que ___.

O último espaço liga a última linha à primeira. Se ele ficar em branco em todas as decisões, a folha está sendo preenchida, e não usada.

## Cinco sinais na segunda, e o que fazer com a resposta que não veio
A lista do museu tem agora 38 linhas. Inês não relê todas. Na segunda, antes de abrir as mensagens, ela procura cinco sinais, em dez minutos. O hábito é prática da autora.

| Sinal | O que Inês achou nesta segunda |
|---|---|
| Item parado há dias | O contrato da câmera, igual há oito dias |
| Pedido sem dona | "Alguém precisa ver o seguro das caixas" |
| Documento sem revisão perto do prazo | O texto de devolução das caixas, para quinta |
| Semana acima das horas | Caio, com três linhas que vencem na quarta |
| Decisão falada que não foi escrita | Abel disse no corredor que a sala 2 fecha em maio |

Os cinco avisam **antes** do dia do prazo. Mas repare no nome de Caio. Inês pode levar a tabela à reunião e perguntar por que tudo está com ele. Seria um jeito rápido de ensinar as pessoas a não pôr o próprio nome em linha nenhuma.

Ela vai até a mesa dele. "Três coisas suas vencem na quarta. Foi escolha, ou foi acúmulo?" Foi acúmulo. Duas linhas tinham caído ali porque ele falou do assunto primeiro. Uma volta para Abel, que tem a assinatura. A outra depende de uma resposta de fora.

É aqui que a lista costuma travar. A fábrica das caixas ainda não disse que umidade elas aguentam. Naila quer parar a devolução até a resposta chegar: "se a caixa estraga a ficha, não tem volta". Abel quer seguir: "a transportadora está paga". Os dois protegem algo caro.

| Saída | A favor | Contra |
|---|---|---|
| Parar tudo até a fábrica responder | Nenhuma ficha corre risco | Quatro etapas esperam por uma pergunta que só afeta uma |
| Seguir como se a resposta fosse boa | O calendário anda | O palpite vira fato, e ninguém lembra que era palpite |
| Usar uma resposta provisória, a mais cuidadosa, e segurar só o que depende dela | Quase tudo anda | O provisório custa mais, e pode ficar para sempre |

Escolheram a terceira. A linha deixou de ser "pergunta em aberto" e ganhou cinco partes:

- **O que falta, e por quê:** a umidade máxima da caixa; o manual não diz.
- **Quem fornece:** a fábrica, pelo contato de Naila, até dia 27.
- **O que vale até lá:** o menor limite entre as caixas que o museu já usa.
- **O que fica preso:** só a estante úmida. As outras três seguem.
- **Quando o provisório acaba:** no dia 27. Se não houver resposta, Abel escolhe entre medir em um laboratório e trocar de caixa.

A última parte impede que o cuidado vire hábito. Sem ela, em dois anos alguém perguntará por que a estante úmida nunca foi devolvida.

Olhar toda semana ajuda? Há boa evidência de que **acompanhar o próprio progresso** ajuda a cumprir metas. Benjamin Harkin e colegas reuniram 138 estudos com sorteio e 19.951 participantes: o efeito médio foi de 0,40, que por convenção fica entre pequeno e médio. Era maior quando o progresso ficava registrado e quando era contado a outras pessoas [@harkin2016]. Lemos o resumo. São metas de cada pessoa, e não linhas de um projeto. O estudo também não pergunta o que acontece quando "contar aos outros" significa expor alguém à chefia. Por isso a ronda de Inês começa em uma mesa, e não em um telão.

**O preço da escolha.** O limite provisório obrigou a equipe a usar um desumidificador que talvez não fosse preciso. E dez minutos toda segunda são de Inês. Eles entraram na descrição do trabalho dela, para que não virassem favor.

::: exercicio A sua ronda de segunda
Procure os cinco sinais em uma lista de trabalho de verdade. Escolha uma pergunta sem resposta e escreva as cinco partes da linha. Depois escreva a primeira frase que diria à pessoa cujo nome mais apareceu.
:::
::: solucao
Um exemplo de linha: "Falta o número de inscritos, porque a inscrição fecha dia 30. Fornece: secretaria, até dia 31. Até lá vale 80, o máximo da sala. Fica presa só a compra dos lanches. Dia 31, sem número, compramos para 60 e avisamos." Primeira frase: "Vi quatro linhas suas nesta semana. O que você tiraria daqui, se pudesse?".

**Correção, de 0 a 5.** Os sinais vêm da lista, e não da memória (1). A resposta provisória está marcada como provisória, com data para acabar (1). Diz o que fica preso e o que anda (1). O provisório erra para o lado menos perigoso (1). A frase abre uma conversa, e não uma cobrança (1).
:::

**Um degrau acima.** Quem é principal lê os provisórios vencidos de vários projetos: eles mostram onde a casa funciona à base de palpite. Uma diretora olha o sinal da semana acima das horas e faz a pergunta que ninguém abaixo pode fazer: qual destas três coisas eu paro de pedir?

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em projetos que mantêm listas de suposições, com que frequência uma suposição cai, quanto tempo leva para virar problema registrado e o que acontece com as decisões que dependiam dela?

**Método.** Estudo de rastros em projetos de código aberto e em listas publicadas por órgãos públicos. Selecione, por palavras como "assume" e "supõe", frases em comentários, discussões e atas. Duas pessoas classificam em separado e medem a concordância.

**Dado.** Para cada suposição: data em que foi escrita, data em que foi desmentida, se houve, data do primeiro registro do problema e número de mudanças ligadas a ela. Ao menos 300 suposições em dez projetos.

**Análise.** Tempo até cair, com curva de sobrevivência, já que muitas não terão caído até o fim do estudo. Compare as escritas em lugar visível com as escritas só no código.

**Ameaças à validade.** Só aparecem as suposições que alguém escreveu, e as piores são as outras. Projeto que escreve mais pode ser mais cuidadoso em tudo. E "desmentida" depende de alguém ter percebido.

**Ética.** Os rastros são públicos, e as pessoas não esperavam ser estudadas. Publique resultados por projeto, sem nomes de quem escreveu a suposição errada.

# lembrar
## O que está firme, o que é razoável e o que falta medir
**Firme.** Uma especificação cumprida não garante o resultado sem o conhecimento do mundo que a completa; é uma questão de lógica. A melhor ordem de testes, quando a primeira falha encerra tudo, segue a razão entre custo e chance. Datas com o ano primeiro ordenam sozinhas. E listas obrigatórias, com responsável e texto, podem ter a maioria das linhas sem ninguém olhando: os números de Pernambuco e do Fluminense são públicos.

**Razoável.** Escrever hipóteses e testá-las muda decisões, com bons experimentos em empresas pequenas. As passagens entre tipos são o ponto fraco: casos grandes mostram isso, e casos escolhidos pelo desastre não provam regra.

**Falta medir.** Se manter esta lista melhora projetos; o experimento mais próximo, em prontuários, melhorou a lista e não os indicadores [@wright2023]. Se separar os quatro tipos ajuda mais que uma lista só. Quantas suposições uma equipe consegue achar das que importam.

## O debate de fundo: registrar ou conversar?
Um lado diz que o problema é **registro**. A sonda se perdeu com a dúvida presa em e-mails. A decisão canadense não deixou papel. Escreva, e o assunto terá onde ser cobrado.

O outro diz que o problema é **relação**. A mesma comissão que pediu o uso do registro pediu também uma reunião diária de quinze minutos com todos juntos, gente de uma equipe sentada na outra e autorização para insistir até que o assunto fosse encerrado [@mco1999, p. 23]. No Canadá, os avisos chegaram por escrito a quem decidia.

Os dois têm razão em parte, e o que decide é **onde a informação para**. Se para em uma pessoa que não sabe a quem contar, falta registro. Se chega a quem pode e nada acontece, mais registro só documenta a recusa. Antes de criar outra coluna, siga o último problema grave de trás para a frente e veja em que mesa ele parou.

## Três perguntas abertas
::: aberto Verificar suposições melhora o resultado de um projeto?
**Por que está aberta:** Coulthart encontrou apoio para três técnicas de análise, e esta não é uma delas [@coulthart2015]. Camuffo e colegas acharam efeito em decisões de empresas pequenas [@camuffo2024].
**Método:** experimento com equipes sorteadas para fazer, ou não, uma rodada de quarenta minutos no início e na metade do projeto.
**Dado:** quantas suposições caíram, em que semana, e o retrabalho em dias.
**Ameaça:** quem faz a rodada também conversa mais; dê ao outro grupo quarenta minutos de conversa livre.
**O que mudaria a conclusão:** se a conversa livre render igual, o mérito é do tempo junto, e não da técnica.
:::

::: aberto Por que uma suposição desmentida continua no plano?
**Por que está aberta:** no caso canadense, a medida existia sete meses antes, e a expectativa não mudou [@canada2018, p. 9]. A auditoria descreve o fato e não mede a causa.
**Método:** estudo de casos pareados: projetos em que uma medida contrária apareceu e mudou o plano, e projetos em que não mudou.
**Dado:** quem recebeu a medida, em que forma, quanto faltava para a data pública e quanto já se havia gastado.
**Ameaça:** os casos em que o plano mudou raramente viram relatório.
**O que mudaria a conclusão:** se a data anunciada em público for o fator principal, a lista importa menos que o calendário de anúncios.
:::

::: aberto Dá para achar suposições que ninguém escreveu?
**Por que está aberta:** os programas estudados reconhecem frases que declaram supor algo [@yang2024]. As que mais custam não têm frase.
**Método:** dar a pessoas e a modelos de linguagem o plano inicial de projetos já encerrados e pedir o que precisaria ser verdade; comparar com o que de fato caiu.
**Dado:** quantas das que caíram foram previstas, e quantas falsas pistas vieram junto.
**Ameaça:** o modelo pode ter lido sobre o desfecho; use projetos sem relato público.
**O que mudaria a conclusão:** se as listas trouxerem muito acerto e pouca pista falsa, a rodada pode começar por elas.
:::

## O que faria esta aula mudar de conselho
Se um bom experimento mostrar que uma conversa livre acha tantas suposições quanto a rodada, fique com a conversa. Se mostrar que listas com quatro tipos são menos lidas que uma lista só, junte tudo e guarde a pergunta "o que se apoia nisto?". E se as equipes que mais registram forem as que menos resolvem, o conselho passa a ser o contrário: menos linhas e mais telefonemas.

## Para a segunda-feira
1. Pegue a decisão mais cara do seu projeto e complete: "ela só funciona se...". Pare na terceira frase.
2. Escolha a frase que dá para conferir hoje. Confira.
3. Abra a lista e procure uma suposição já desmentida que ninguém moveu. Quase sempre há uma.
4. Em cada problema, troque "em andamento" por "falta ___, de ___".
5. Olhe os nomes. Risque os de quem não pode fazer a próxima coisa e vá conversar com quem pode.

Se só der tempo para uma, faça a terceira. É a linha em que a equipe já pagou pela resposta e ainda não a usou.
