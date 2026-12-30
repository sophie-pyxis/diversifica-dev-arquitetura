# ideia
## Um estilo é uma família de sistemas, e a família é definida por regras
A primeira passada comparou três cortes da mesma loja. O número de unidades é uma parte visível de um estilo, e não a mais importante. Dois sistemas podem ter uma unidade só e seguir estilos opostos. Um deles é dividido em camadas. O outro é um banco central com vários programas em volta.

David Garlan e Mary Shaw deram em 1993 a definição que o resto da área usa até hoje. Um estilo determina três coisas [@garlan1994, p. 6]:

::: definicao Estilo de arquitetura
1. um **vocabulário de componentes**, os tipos de peça que podem aparecer;
2. um **vocabulário de conectores**, os jeitos permitidos de uma peça falar com outra;
3. um conjunto de **restrições** sobre como as peças se combinam, por exemplo "nenhuma seta volta".

Um sistema *segue* o estilo quando usa só esse vocabulário e obedece a todas as restrições.
:::

Conector é a palavra que mais se perde na conversa. Chamada de função, mensagem em fila, tabela compartilhada e arquivo deixado em uma pasta são conectores. Na maioria dos desenhos de quadro, todos viram a mesma seta.

O texto de Garlan e Shaw circula em duas versões: um capítulo de livro, de 1993, e um relatório técnico da Universidade Carnegie Mellon, de janeiro de 1994, aberto a quem quiser ler. As páginas citadas aqui são as do relatório.

## Três definições, três trabalhos
A definição acima não é a única. A diferença entre as três mais citadas muda o que você faz com um catálogo.

**Dewayne Perry e Alexander Wolf** tinham escrito um ano antes. Para eles, a arquitetura é feita de elementos, forma e **razão**: o motivo de cada escolha faz parte dela [@perry1992, p. 40]. O estilo é o que se abstrai de várias arquiteturas concretas. Ele guarda decisões importantes e serve para duas coisas: restringir o desenho e coordenar quem desenha. Entre estilo e arquitetura não há linha rígida. A arquitetura de uma pessoa pode ser o estilo de outra [@perry1992, p. 45].

**Garlan e Shaw** deixaram a razão de fora e ficaram com o que se vê no desenho: peças, ligações e regras. Em troca, ganharam algo que se pode comparar e conferir.

**Roy Fielding**, na tese de doutorado de 2000 em que descreveu o estilo da web, deu mais um passo. Um estilo é um conjunto coordenado de restrições. As restrições **induzem propriedades**: você acrescenta uma regra e o sistema ganha ou perde alguma coisa. Logo, um catálogo deveria ser organizado pelas propriedades que cada estilo induz, e não pela forma do desenho [@fielding2000, seções 1.5 e 3.1].

A crítica dele aos catálogos anteriores cabe em uma frase: ninguém constrói software para obter uma forma. Uma classificação por forma não ajuda a achar o estilo que atende a uma necessidade [@fielding2000, seção 3.8]. O alvo era a classificação de Mary Shaw e Paul Clements, de 1997, que punha os estilos em um mapa de controle e dados, com quinze regras de bolso para escolher [@shaw1997, p. 10 e 11].

As três servem a momentos diferentes. Para **conversar**, use Garlan e Shaw. Para **escolher**, use Fielding. Para **rever a escolha daqui a três anos**, use Perry e Wolf, porque a razão é o que terá sumido.

```svg alt="Linha do tempo: 1972 Parnas; 1992 Perry e Wolf; 1993 Garlan e Shaw; 1995 peças que não combinam; 1996 Alexander; 2000 Fielding; 2020 a revisão de 232 estudos" legenda="De cima para baixo. A ideia começa com uma pergunta sobre mudança, vira catálogo e só depois procura medida. Os anos são os das obras citadas."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M66 20V252" stroke="#3b4757" stroke-width="3"/><text x="52" y="31" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="700">1972</text><circle cx="66" cy="26" r="7" fill="#a9b7c6"/><text x="82" y="31" font-size="15" text-anchor="start" fill="#e6edf3">Parnas: esconda a decisão</text><text x="52" y="68" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">1992</text><circle cx="66" cy="63" r="7" fill="#6aaeff"/><text x="82" y="68" font-size="15" text-anchor="start" fill="#e6edf3">Perry e Wolf: elementos, forma, razão</text><text x="52" y="105" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">1993</text><circle cx="66" cy="100" r="7" fill="#facc15"/><text x="82" y="105" font-size="15" text-anchor="start" fill="#e6edf3">Garlan e Shaw: o catálogo</text><text x="52" y="142" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">1995</text><circle cx="66" cy="137" r="7" fill="#fb8b8b"/><text x="82" y="142" font-size="15" text-anchor="start" fill="#e6edf3">Garlan: peças que não combinam</text><text x="52" y="179" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">1996</text><circle cx="66" cy="174" r="7" fill="#c084fc"/><text x="82" y="179" font-size="15" text-anchor="start" fill="#e6edf3">Alexander cobra a finalidade</text><text x="52" y="216" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">2000</text><circle cx="66" cy="211" r="7" fill="#34d399"/><text x="82" y="216" font-size="15" text-anchor="start" fill="#e6edf3">Fielding: some regras, meça o efeito</text><text x="52" y="253" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">2020</text><circle cx="66" cy="248" r="7" fill="#facc15"/><text x="82" y="253" font-size="15" text-anchor="start" fill="#e6edf3">232 estudos reunidos</text></svg>
```

## Padrão, estilo, tática e topologia
Quatro palavras se misturam nas reuniões.

- **Estilo** e **padrão arquitetural** são usados como sinônimos em boa parte da literatura. Siamak Farshidi e colegas, depois de revisar 232 estudos, os tratam como o mesmo conceito em formas de descrição diferentes [@farshidi2020, p. 2]. O padrão costuma vir com problema, contexto e solução. O estilo, com vocabulário e regras.
- **Padrão de projeto** resolve um problema local, dentro de uma peça.
- **Tática** melhora uma qualidade só: guardar resposta em memória para ganhar tempo, por exemplo.
- **Topologia de implantação** diz em quantas unidades o sistema é instalado. "Microsserviços" traz uma no nome. "Camadas" não traz nenhuma.

A última distinção corrige um atalho da primeira passada. Ela mediu os cortes pela topologia, porque era essa a dúvida da editora. A pergunta "monólito ou microsserviços?" é sobre unidades de entrega. A pergunta "camadas, eventos ou esteira?" é sobre conectores e regras. **São duas escolhas, e uma não responde à outra.** Um monólito por dentro pode ser qualquer coisa.

## De onde veio a palavra, e o que se perdeu no caminho
A ideia de padrão chegou ao software pelas mãos de um arquiteto de prédios, Christopher Alexander. Em 1996 ele foi convidado a falar no maior congresso de programação orientada a objetos da época. Elogiou o formato dos padrões que a plateia usava e contou o que os dele tinham a mais. Eles tinham um componente moral, buscavam a coerência do todo e eram generativos, ou seja, permitiam que as pessoas criassem por conta própria. Perguntou se os da plateia tornavam a vida melhor ou só o programa mais eficiente. Disse que tinha visto pouco sinal disso no que leu, e que talvez não soubesse ler aquela literatura [@alexander1996].

Fielding fez uma observação parecida por outro lado. Os padrões de Alexander tratam do que acontece em um lugar, da atividade e do sentimento das pessoas ali. Os estilos de software estariam mais perto disso do que os padrões de projeto, porque restringem o espaço para que certo comportamento surja [@fielding2000, seção 1.6].

Guarde a pergunta de Alexander para a última linha da sua ficha. Além de força, custo e contexto, cabe escrever: **para quem isto melhora a vida?** Na editora, a resposta era Rui, que quer o livro, e Keiko, que quer dormir.

## O catálogo, com um endereço para cada estilo
Esta tabela é um mapa. Cada linha foi escrita com a mesma pergunta: que regra define o estilo, e o que ela compra e cobra? As aulas indicadas fazem o trabalho completo.

| Estilo | A regra que o define | Força | Custo | Contexto em que compensa |
|---|---|---|---|---|
| Camadas, em [aula:camadas] | Cada nível só fala com o vizinho | Trocar um nível sem mexer nos outros | Pedido simples atravessa tudo | Regras e telas mudam em ritmos diferentes |
| Repositório central | Todos leem e escrevem no mesmo lugar | Dado coerente em um ponto | O formato vira contrato de todos | Várias ferramentas sobre o mesmo dado |
| Cliente e servidor | Quem pede não oferece; quem oferece não pede | Regra e dado protegidos em um lado | O servidor é ponto de fila e de queda | Muita gente, um dono do dado |
| Pipe-and-filter, em [aula:pipefilter] | Etapas sem estado comum, em sequência | Compor, trocar e testar cada etapa | Ruim para quem precisa voltar e corrigir | Transformar arquivos, sinais e cargas |
| Eventos, em [aula:eventos] | Quem avisa não sabe quem ouve | Acrescentar ouvinte sem mexer em quem avisa | Ordem e fim difíceis de enxergar | Fatos que interessam a muitos |
| Microkernel, em [aula:microkernel] | Núcleo pequeno, variação por contrato | Estender sem abrir o núcleo | Contrato errado prende todos | Produto com muitas variações |
| Monólito, em [aula:monolito] | Uma unidade de entrega | Uma transação, um lugar para procurar | Tudo sai junto | Equipe pequena, assunto em mudança |
| Monólito modular, em [aula:modular] | Uma unidade, fronteiras internas | Fronteira sem rede | Disciplina e teste | Fronteira ainda em descoberta |
| SOA, em [aula:soa] | Capacidade oferecida por contrato | Reúso entre áreas | Governança e barramento | Muitos sistemas que precisam conversar |
| Microsserviços, em [aula:micro] | Unidades pequenas, cada uma com seu dado | Entregar e escalar em separado | Rede, operação, consistência | Muitas equipes que se atrapalham |
| Serverless, em [aula:serverless] | A plataforma liga e desliga o código | Escala a zero, sem máquina para cuidar | Limites e dependência | Uso irregular |
| Space-based, em [aula:spacebased] | Dado quente na memória de vários nós | Absorve pico | Janela de perda, complexidade | Pico extremo e previsível |
| Micro-frontends, em [aula:microfront] | A tela é dividida por equipe | Entrega de tela sem fila | Peso e diferenças para quem usa | Muitas equipes na mesma tela |

As colunas de força, custo e contexto são um resumo da aula. As três primeiras linhas e as de pipe-and-filter e eventos se apoiam na discussão de vantagens e desvantagens de Garlan e Shaw [@garlan1994, p. 6 a 14]. As outras são desenvolvidas, com fontes, nas aulas indicadas. **Nenhuma célula é uma medida.** A parte "Quebre de propósito" mostra por quê.

# imagine
## O bufê que ninguém consegue copiar pela metade
Prato feito, rodízio e bufê acertam em um ponto: a comida é a mesma, e muda a forma de servir. A comparação esconde duas coisas.

A primeira é que o jeito de servir vem com regras que não aparecem na foto. No rodízio, quem serve passa pela mesa e a pessoa não levanta. Se metade dos clientes levanta para se servir, não existe "rodízio com um pouco de bufê": existe confusão no corredor. Um estilo também é assim. Ele dá a vantagem prometida enquanto as regras são cumpridas. **Quem adota o nome e quebra a regra paga o custo e não recebe a força.**

A segunda é que os restaurantes de verdade misturam. O prato vem da cozinha, e a salada fica no bufê. Funciona porque há um lugar claro onde um jeito termina e o outro começa. É a mesma condição para misturar estilos, e ela tem uma seção própria mais adiante.

E há algo que a comida não mostra. Trocar o jeito de servir leva uma semana de obra. Trocar o estilo de um sistema com cinco anos de dados leva mais, e quem paga raramente é quem escolheu.

## A outra comparação, a que os autores usaram
Perry e Wolf foram buscar a ideia nos prédios e trouxeram dois avisos junto [@perry1992, p. 42].

O primeiro: **estilo e engenharia andam juntos**. A leveza de uma capela gótica tardia não se obtém com a engenharia das igrejas românicas, de paredes grossas. Quem copia a aparência sem a técnica que a sustenta constrói uma ruína. Em software, a aparência é o desenho no quadro. A técnica é entregar sozinho, observar, voltar atrás.

O segundo: **o material limita o estilo**. Ninguém faz um arranha-céu com postes e vigas de madeira. O material dos nossos estilos é o conector: a rede, a fila, a chamada na memória, a tabela. Cada um tem peso, resistência e jeito de quebrar. Um estilo que pede vinte conversas por pedido funciona com chamada na memória e não funciona com rede entre dois continentes. A forma é a mesma. O material não aguenta.

Fielding acrescenta uma observação que tira o romantismo da palavra. Citando um estudioso da arquitetura de prédios, ele lembra que "estilo" costuma ser o nome que a crítica dá depois. Na hora de construir, o que havia eram restrições: a pedra disponível, o costume do lugar, o gosto de quem pagava [@fielding2000, seção 1.5]. Vale para nós. Boa parte do que chamamos de estilo de um sistema foi, na origem, o prazo, a licença que a empresa já tinha e a pessoa que sabia fazer.

# preveja
## A conta da primeira passada tinha uma premissa escondida
A folha de Keiko dizia: cada unidade fica no ar 99,9% do tempo. Com quatro unidades, a compra cai para 99,60%. A conta está certa. A premissa merece um olhar demorado: por que **cada unidade** teria a mesma chance de falhar, qualquer que seja o tamanho?

Há dois tipos de falha, e eles puxam para lados opostos.

- **Falha da unidade:** a máquina, a rede, a instalação errada. Mais unidades, mais oportunidades de falhar.
- **Falha do módulo:** o defeito no código de pagamento. Ele existe junto ou separado. Dentro do monólito, derruba tudo. Sozinho, derruba o pagamento.

Antes de ler a próxima parte, responda: se **toda** falha fosse do segundo tipo, quantos minutos por mês a compra ficaria parada com uma unidade? E com quatro?

A maioria responde que quatro unidades são melhores para a compra. São iguais. A compra precisa dos quatro módulos em qualquer corte, e a chance de os quatro estarem bons não depende de onde ficam as paredes. O que muda é a vida de quem só queria olhar o catálogo.

## Por que o catálogo convida ao erro
Um catálogo mostra os estilos lado a lado, com a mesma altura e o mesmo número de linhas. Isso sugere três coisas falsas.

**Que as opções são alternativas.** Camadas e microsserviços aparecem em linhas vizinhas, como dois sabores. Dá para ter os dois ao mesmo tempo, porque respondem a perguntas diferentes.

**Que as notas são comparáveis.** "Escala: alta" em uma linha e "escala: média" em outra parecem medidas na mesma régua. Quase sempre são opiniões de pessoas diferentes sobre sistemas diferentes.

**Que o mais novo é o mais completo.** A posição na lista costuma seguir a data, e a data parece progresso.

Há também um motivo menos inocente, e ele foi medido. Jonas Fritzsch e colegas perguntaram a 591 profissionais de software sobre tecnologias em alta. Entre os que contratam, 60% concordaram que as modas influenciam as vagas que abrem. Entre os que constroem, 82% acreditavam que usar tecnologia em alta no trabalho os torna mais atraentes para outros empregadores [@fritzsch2021, p. 1]. É um questionário respondido por quem quis, e mede o que as pessoas dizem. Mostra, mesmo assim, que o estilo pode ser bom para o currículo e ruim para a editora. Tomás talvez nem percebesse a diferença. **Pergunte em voz alta: quem ganha se escolhermos este?**

## Como as pessoas escolhem de verdade
A primeira passada sugeriu uma ordem: contexto primeiro, força depois. A pesquisa mostra que a prática costuma ter outra. Klara Borowa e colegas perguntaram a 63 profissionais por que tomaram decisões de arquitetura, e entrevistaram 13. No resumo do estudo, as pessoas preferem o que já conhecem ou o que promete implementação rápida [@borowa2023, p. 1]. O motivo mais citado foi a facilidade de desenvolver. Desempenho e conhecimento anterior empataram, com 22% das pessoas cada um. Custo apareceu em 8 das 63 respostas, e escala, em 7 [@borowa2023, p. 8 e 9].

Dois detalhes ajudam a ler o catálogo com menos ingenuidade.

**A popularidade aparece, e o currículo quase não.** Oito pessoas citaram a popularidade da solução. Só duas disseram que queriam acrescentar algo ao currículo [@borowa2023, p. 9]. Compare com os 82% do estudo anterior, que acreditavam que a tecnologia em alta os tornava mais atraentes. As perguntas eram diferentes, e as pessoas também. Uma leitura possível é que o motivo existe e não é dito quando se pergunta pelo motivo. Outra é que ele pesa menos do que se imagina. Os dois estudos juntos não decidem.

**Escolher o conhecido não é preguiça.** Uma equipe que já operou um estilo sabe onde ele quebra de madrugada, e isso nenhuma tabela traz. O erro é usar o argumento sem dizê-lo. "Escolhemos este porque três de nós já o operaram por dois anos" é uma razão excelente, e cabe na ficha. "Escolhemos este porque é o melhor" esconde a mesma razão e impede a pergunta seguinte: e quando as três saírem?

# rodar
## Passo 1: transforme cada estilo em uma regra que responde sim ou não
Se um estilo é um conjunto de restrições, dá para escrever as restrições e perguntar a um desenho se ele as cumpre. O programa abaixo guarda a loja da editora como uma lista de setas e testa quatro regras.

- **Camadas:** cada peça só chama a do nível seguinte.
- **Esteira:** uma fila única, sem ramo.
- **Centro:** existe uma peça que participa de todas as ligações.
- **Sem volta:** seguindo as setas, nunca se retorna ao começo.

```python rodar
def camadas(ordem, setas):
    nivel = {peca: i for i, peca in enumerate(ordem)}
    return all(nivel[b] - nivel[a] == 1 for a, b in setas)


def esteira(setas):
    saem = [a for a, _ in setas]
    entram = [b for _, b in setas]
    unicos = len(set(saem)) == len(saem) == len(set(entram))
    return unicos and len(set(saem) - set(entram)) == 1


def centro(setas):
    pecas = {p for seta in setas for p in seta}
    return any(all(p in seta for seta in setas) for p in pecas)


def sem_volta(setas):
    resto = set(setas)
    while resto:
        chegam = {b for _, b in resto}
        livres = {s for s in resto if s[0] not in chegam}
        if not livres:
            return False
        resto -= livres
    return True


ordem = ["catalogo", "pedido", "pagamento", "envio"]
loja = list(zip(ordem, ordem[1:]))
casos = {
    "loja de hoje": loja,
    "envio avisa o pedido": [*loja, ("envio", "pedido")],
    "catálogo cobra direto": [*loja, ("catalogo", "pagamento")],
    "todos no banco": [(p, "banco") for p in ordem],
}
for nome, s in casos.items():
    niveis = ordem if "banco" not in str(s) else [*ordem, "banco"]
    vale = {
        "camadas": camadas(niveis, s),
        "esteira": esteira(s),
        "centro": centro(s),
        "sem volta": sem_volta(s),
    }
    cumpre = [k for k, v in vale.items() if v] or ["nada"]
    print(f"{nome:22}", ", ".join(cumpre))
```

O desenho de hoje cumpre três regras ao mesmo tempo. Isso já desmonta a ideia de que um sistema "tem um estilo". Ele satisfaz os estilos cujas regras cumpre, queira ou não.

Agora acrescente **uma seta**. O envio passa a avisar o pedido que o livro saiu, um pedido razoável de Lívia. O desenho deixa de cumprir todas as regras. Ninguém votou "vamos abandonar as camadas". A regra se foi com uma seta útil.

A terceira linha é mais sutil. O catálogo chama o pagamento direto, para mostrar o parcelamento. Ainda não há volta, e a regra das camadas caiu. A mudança no pagamento, que antes só chegava ao pedido, agora chega ao catálogo.

::: limite O que o programa não vê
Ele sabe que existe uma seta e não sabe de que tipo ela é. Trocar a chamada do envio por um aviso em fila muda o estilo do sistema e deixa a lista de setas igual. Um conferidor sério precisa guardar o conector junto com a seta. A automação desse tipo de regra é assunto de [aula:fitness].
:::

## Passo 2: cada regra a mais compra uma garantia e vende uma liberdade
As regras do programa se encaixam. Toda esteira cumpre a regra das camadas. Todo sistema em camadas é sem volta. Ao contrário, não vale.

```svg alt="Quatro molduras, uma dentro da outra: qualquer desenho, sem volta, camadas e esteira. Quanto mais para dentro, menos sistemas cabem e mais se garante" legenda="Cada moldura acrescenta uma regra. Para dentro, cabem menos desenhos, e quem entra ganha uma garantia a mais. Na última, o preço aparece em vermelho."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><rect x="8" y="8" width="384" height="232" rx="14" fill="#17202c" fill-opacity=".55" stroke="#a9b7c6" stroke-width="2.5"/><text x="22" y="32" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">qualquer desenho</text><rect x="30" y="44" width="340" height="184" rx="14" fill="#17202c" fill-opacity=".55" stroke="#6aaeff" stroke-width="2.5"/><text x="44" y="68" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">sem volta</text><rect x="52" y="80" width="296" height="136" rx="14" fill="#17202c" fill-opacity=".55" stroke="#facc15" stroke-width="2.5"/><text x="66" y="104" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">camadas</text><rect x="74" y="116" width="252" height="88" rx="14" fill="#17202c" fill-opacity=".55" stroke="#34d399" stroke-width="2.5"/><text x="88" y="140" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">esteira</text><text x="378" y="32" font-size="15" text-anchor="end" fill="#e6edf3">nada garantido</text><text x="356" y="68" font-size="15" text-anchor="end" fill="#e6edf3">há por onde começar</text><text x="334" y="104" font-size="15" text-anchor="end" fill="#e6edf3">mudança para na vizinha</text><text x="200" y="168" font-size="15" text-anchor="middle" fill="#e6edf3">composição passo a passo</text><text x="200" y="190" font-size="15" text-anchor="middle" fill="#fb8b8b">nenhuma volta para corrigir</text></svg>
```

Leia de fora para dentro. Um desenho qualquer não promete nada. Sem volta, há sempre uma peça que não depende de outra, e dá para entender, testar e ligar o sistema a partir dela. Em camadas estritas, a mudança na interface de uma peça chega à vizinha e para ali, se a vizinha mantiver a dela. Em esteira, o comportamento do todo é a composição dos passos.

Leia agora de dentro para fora: cada garantia foi paga com desenhos que ficaram proibidos. A esteira não tem como o último passo pedir uma correção ao primeiro. Para gerar o arquivo de etiquetas da noite, é perfeita. Para atender Rui, que errou o endereço, é inútil.

Esse é o jeito de ler força e custo juntos. **A força é a propriedade garantida pela regra. O custo é o que a regra proíbe.** Se uma ficha de catálogo traz a força e não diz que regra a produz, desconfie.

## Passo 3: pergunte que mudança você espera
Em 1972, David Parnas usou um problema pequeno para mostrar que a divisão de um programa deveria seguir as decisões que podem mudar [@garlan1994, p. 16]. O problema: receber linhas de texto e produzir um índice com todas as rotações de cada linha, em ordem alfabética. É o que está por trás do índice de assuntos no fim de um livro, e serve bem a uma editora.

Garlan e Shaw resolveram o mesmo problema em quatro estilos e compararam o que cada um suporta bem [@garlan1994, p. 16 a 22]. Nenhum ganha em tudo. A versão com memória comum usa bem o espaço e sofre com qualquer mudança de formato. A de objetos isola o formato e sofre quando entra uma etapa nova. A de esteira aceita etapa nova e espalha o formato por todos os filtros.

O programa abaixo é um modelo dessa comparação. Para cada peça, anotamos que decisões ela **conhece**: o formato do dado, a ordem das etapas, quem é o vizinho. Uma mudança toca todas as peças que conhecem a decisão alterada.

```python rodar
estilos = {
    "memória comum": {
        "ler": {"formato"},
        "girar": {"formato", "ordem"},
        "ordenar": {"formato", "ordem"},
        "mostrar": {"formato"},
        "mestre": {"ordem", "vizinho"},
    },
    "objetos": {
        "linhas": {"formato"},
        "girar": {"vizinho"},
        "ordenar": {"vizinho"},
        "mostrar": {"vizinho", "ordem"},
    },
    "esteira": {
        "ler": {"formato"},
        "girar": {"formato"},
        "ordenar": {"formato"},
        "mostrar": {"formato"},
        "montagem": {"ordem", "vizinho"},
    },
}


def tocadas(estilo, decisao):
    return sum(decisao in sabe for sabe in estilos[estilo].values())


def esperado(estilo, pesos):
    return sum(p * tocadas(estilo, d) for d, p in pesos.items())


futuros = {
    "muda o formato": {
        "formato": 0.8,
        "ordem": 0.1,
        "vizinho": 0.1,
    },
    "muda a sequência": {
        "formato": 0.1,
        "ordem": 0.5,
        "vizinho": 0.4,
    },
}
for nome, pesos in futuros.items():
    notas = {e: esperado(e, pesos) for e in estilos}
    print(nome)
    for e, n in sorted(notas.items(), key=lambda par: par[1]):
        print(f"  {e:14} {n:.1f} peças por mudança")
```

O vencedor muda de um futuro para o outro. Se o que muda é o formato, os objetos vencem com folga: 1,2 peça por mudança contra 3,4 e 3,6. Se o que muda é a sequência, a esteira vence. **O catálogo não tem o melhor estilo. Tem o melhor estilo para uma aposta sobre o futuro.** Os pesos 0,8 e 0,1 são inventados. Os seus podem sair do histórico: conte, nas últimas trinta mudanças, quantas mexeram no formato de algum dado e quantas mexeram na ordem das coisas.

::: limite O modelo é da aula
A lista do que cada peça conhece foi montada por nós a partir da discussão de Garlan e Shaw, e não medida em código. Tocar uma peça também não custa sempre o mesmo. O modelo serve para comparar apostas, e não para prever dias de trabalho.
:::

## Passo 4: refaça a conta da queda com as duas causas
O programa separa a falha da unidade, com chance $u$, da falha do módulo, com chance $m$. Calcula os minutos parados no mês para duas pessoas: quem compra, que precisa de tudo, e quem só olha o catálogo.

```python rodar
CORTES = {1: 4, 2: 2, 4: 1}


def compra(unidades, u, m):
    return (1 - u) ** unidades * (1 - m) ** 4


def vitrine(unidades, u, m):
    return (1 - u) * (1 - m) ** CORTES[unidades]


mes = 30 * 24 * 60
causas = {
    "só a unidade falha": (0.001, 0),
    "só o módulo falha": (0, 0.001),
    "metade de cada": (0.0005, 0.0005),
}
print("minutos parados no mês: compra / vitrine")
for nome, (u, m) in causas.items():
    linha = [f"{mes * (1 - f(n, u, m)):4.0f}" for n in CORTES for f in (compra, vitrine)]
    pares = [f"{a} /{b}" for a, b in zip(linha[::2], linha[1::2])]
    print(f"{nome:20}", *pares, sep=" | ")
```

A primeira linha repete a primeira passada: 43, 86 e 173 minutos para a compra. A segunda conta outra história. Quando o defeito está no módulo, a compra para 173 minutos com qualquer corte.

```svg alt="Barras em pares para 1, 2 e 4 unidades, quando a falha vem do módulo. A compra fica parada 173 minutos nos três casos. O catálogo para 173, 86 e 43 minutos" legenda="A barra vermelha não muda: a compra precisa dos quatro módulos em qualquer corte. A azul cai: o corte protege quem só quer olhar."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M30 24V206H390" stroke="#94a3b8" stroke-width="2" fill="none"/><rect x="48" y="50.3" width="42" height="155.7" fill="#fb8b8b" opacity=".85"/><text x="69" y="44.3" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">173</text><rect x="96" y="50.3" width="42" height="155.7" fill="#6aaeff" opacity=".85"/><text x="117" y="44.3" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">173</text><text x="93" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">1 unidade</text><rect x="164" y="50.3" width="42" height="155.7" fill="#fb8b8b" opacity=".85"/><text x="185" y="44.3" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">173</text><rect x="212" y="128.6" width="42" height="77.4" fill="#6aaeff" opacity=".85"/><text x="233" y="122.6" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">86</text><text x="209" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">2 unidades</text><rect x="280" y="50.3" width="42" height="155.7" fill="#fb8b8b" opacity=".85"/><text x="301" y="44.3" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">173</text><rect x="328" y="167.3" width="42" height="38.7" fill="#6aaeff" opacity=".85"/><text x="349" y="161.3" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">43</text><text x="325" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">4 unidades</text><rect x="60" y="244" width="14" height="14" fill="#fb8b8b"/><text x="80" y="257" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">compra</text><rect x="220" y="244" width="14" height="14" fill="#6aaeff"/><text x="240" y="257" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">olhar o catálogo</text><text x="8" y="16" font-size="15" text-anchor="start" fill="#a9b7c6">minutos parados no mês</text></svg>
```

Duas conclusões para levar à reunião. A primeira: **separar não torna a compra mais disponível em nenhuma das linhas**. Quem promete isso está contando com outra mudança junto, como o envio por mensagem do exercício da primeira passada. A segunda: separar protege quem precisa de menos. O valor disso depende de quanta gente só olha. Na maioria das lojas, é quase todo mundo.

A pergunta que decide deixa de ser "quantas unidades?" e passa a ser "o que caiu nas últimas dez vezes: a máquina ou o código?". Essa resposta existe, está nos registros da equipe e não está em catálogo nenhum.

# linhas
## Mais regras, menos sistemas, mais garantias
O passo 2 da parte anterior tem uma forma exata, e ela explica por que todo estilo tem preço.

Seja $D$ o conjunto de todos os desenhos possíveis com certas peças. Uma **restrição** é uma condição que cada desenho cumpre ou não. Para um conjunto de restrições $R$, chame de $S(R)$ os desenhos que cumprem todas. Uma **propriedade** é garantida por $R$ quando vale em todo desenho de $S(R)$. Chame de $G(R)$ o conjunto das propriedades garantidas.

::: teorema Troca entre liberdade e garantia
Se $R \subseteq R'$, então $S(R') \subseteq S(R)$ e $G(R) \subseteq G(R')$.
:::

::: demonstracao
Um desenho em $S(R')$ cumpre todas as restrições de $R'$, e portanto todas as de $R$, que estão entre elas. Logo está em $S(R)$. Isso prova a primeira parte.

Seja $p$ uma propriedade em $G(R)$: ela vale em todo desenho de $S(R)$. Como $S(R')$ está contido em $S(R)$, $p$ vale também em todo desenho de $S(R')$. Logo $p \in G(R')$.
:::

O teorema é curto e tem três consequências que valem mais do que ele.

**Não há estilo sem custo.** Acrescentar uma restrição que garante algo novo elimina pelo menos um desenho: aquele em que a propriedade não valia. Se o seu caso está entre os eliminados, o custo é seu.

**"Flexível" e "garantido" puxam para lados opostos.** Um estilo que não proíbe nada não garante nada. Quando um folheto anuncia um estilo que serve para tudo, ele está dizendo, sem querer, que não promete coisa alguma.

**Combinar pode dar em nada.** Juntar dois estilos é unir as restrições: $S(R_1 \cup R_2) = S(R_1) \cap S(R_2)$. As garantias se somam, e a interseção pode ser vazia. "Nenhuma peça conhece a seguinte" e "a primeira peça confirma o resultado da última antes de responder" não têm desenho que cumpra as duas. A equipe que promete as duas vai descobrir isso no código.

Fielding construiu a tese em cima dessa mecânica. Ele parte do estilo nulo, sem restrição alguma, e acrescenta uma regra por vez, anotando o que cada uma melhora e o que piora [@fielding2000, seção 3.1.3 e capítulo 5]. É um jeito de projetar que você pode copiar em uma tarde. Só escreva a regra seguinte quando souber dizer qual propriedade ela compra.

## O caso mais conhecido: a web, uma regra por vez
O capítulo 5 da tese de Fielding é o melhor exemplo que conhecemos de um estilo construído em público. Ele parte do nada e acrescenta seis regras. A tabela resume a derivação, com o ganho e o preço que o próprio autor aponta [@fielding2000, p. 77 a 85].

| Regra acrescentada | O que ela compra | O que ela cobra |
|---|---|---|
| Separar quem pede de quem oferece | As duas partes evoluem sem combinar datas | (o autor não destaca preço neste passo) |
| Cada pedido traz tudo o que é preciso para entendê-lo | Recuperar-se de falhas, crescer, observar | Repetir dados a cada pedido; o servidor controla menos |
| Toda resposta diz se pode ser guardada | Menos viagens, menos espera | Risco de mostrar algo velho |
| A mesma interface para tudo | Peças independentes, intermediários que entendem a conversa | Menos eficiente que um formato sob medida |
| Níveis que só enxergam o vizinho | Proteger, repartir carga, esconder sistema antigo | Mais espera por passagem |
| Mandar código para o outro lado executar (opcional) | Acrescentar função depois da entrega | Menos visibilidade do que acontece |

Três coisas nessa tabela servem para qualquer sistema.

**A ordem conta uma história.** A segunda regra encarece a rede, e a terceira existe em parte para pagar essa conta. A quinta traz espera, e o autor lembra que a memória compartilhada nos níveis intermediários pode compensá-la [@fielding2000, p. 83]. Um estilo bom não é uma lista de regras boas. É um conjunto em que uma regra paga a dívida da outra.

**Uma regra pode ser opcional.** A última só traz benefício, e só cobra, onde se sabe que ela está em vigor [@fielding2000, p. 84 e 85]. É um modo honesto de lidar com o cliente que não aceita uma parte do acordo.

**O contexto entra no texto.** A interface única foi desenhada para transferir documentos grandes, o caso comum da web, e o autor diz que ela não é a melhor para outras interações [@fielding2000, p. 82]. Quem usa o mesmo estilo para mil mensagens pequenas por segundo está fora do contexto declarado. O estilo não falhou. Foi levado para onde não prometeu nada.

Tente fazer essa tabela para o seu sistema. A maioria das equipes consegue preencher a primeira coluna e trava na terceira.

## Por que camadas seguram a mudança, e por que cobram em tempo
Garlan e Shaw dizem que, em camadas, uma mudança afeta no máximo as duas camadas vizinhas [@garlan1994, p. 11]. Vale ver o que é preciso supor para isso ser verdade.

::: teorema Alcance de uma mudança em camadas estritas
Suponha que cada camada use só a interface da camada seguinte, e que uma camada só mude a própria interface se quem escreve decidir mudá-la. Então uma mudança interna em uma camada, com a interface mantida, não obriga nenhuma outra a mudar. Uma mudança na interface da camada $i$ obriga, no máximo, a camada $i-1$, que a usa.
:::

::: demonstracao
Uma camada precisa mudar quando algo que ela usa mudou. A camada $j$ usa só a interface de $j+1$. Se a mudança em $i$ não altera a interface de $i$, nada que alguém usa mudou. Se altera, a única camada que usa essa interface é $i-1$. Ela pode ser adaptada por dentro e manter a própria interface, e então nada mais muda.
:::

Repare no verbo *pode*. O teorema diz que a mudança **pode** parar na vizinha, e não que vai parar. Se a informação nova precisa aparecer na tela, ela atravessa todas as interfaces do caminho. Acrescentar um campo "observação do cliente" a um sistema de quatro camadas costuma mexer nas quatro. As camadas isolam bem a troca de **como** e isolam mal a chegada de um **quê** novo.

O custo sai da mesma regra. Se o pedido passa por $k$ camadas e cada passagem custa $c$, a resposta paga pelo menos $(k-1)\,c$, mesmo quando as do meio não têm nada a dizer. Com chamada de função, $c$ é tão pequeno que ninguém nota. Com rede entre as camadas, $c$ pode ser milhares de vezes maior. **O mesmo estilo tem outro custo quando muda o conector.** É mais um motivo para nunca avaliar um estilo sem dizer que conector ele usa.

Richards e Ford têm um nome para o pedido que atravessa as camadas sem que nenhuma faça nada, o ralo (*sinkhole*), e sugerem olhar a proporção: perto de 20% dos pedidos é aceitável, e 80% indica que o estilo não serve ao problema [@richardsford, p. 138-139]. É regra de bolso, sem estudo citado ali. A proporção, porém, está nos seus registros e se conta em uma tarde. Deixar o pedido pular camadas alivia a espera e dificulta a mudança, dizem eles. É a troca do teorema.

## A conta da queda, com as duas causas
O programa do passo 4 usou uma fórmula. Aqui está a prova de que a compra não ganha com o corte.

::: teorema O corte não ajuda quem precisa de tudo
Sejam $n$ unidades, cada uma com chance $u$ de estar parada por motivo próprio, e $M$ módulos, cada um com chance $m$ de parar a unidade em que mora. Tudo independente. A chance de uma operação que precisa dos $M$ módulos dar certo é
$$ A(n) = (1-u)^n\,(1-m)^M, $$
e ela não cresce quando $n$ cresce. Para uma operação que precisa de um módulo só, que divide a unidade com outros $k-1$, a chance é $(1-u)(1-m)^k$, e ela cresce quando $k$ diminui.
:::

::: demonstracao
A operação completa exige as $n$ unidades de pé, com chance $(1-u)^n$, e nenhum dos $M$ módulos com defeito, com chance $(1-m)^M$. O segundo fator não depende de $n$. O primeiro é multiplicado por $1-u \le 1$ a cada unidade nova, então não cresce.

A operação parcial exige uma unidade de pé e nenhum defeito nos $k$ módulos que moram nela. O fator $(1-m)^k$ aumenta quando $k$ diminui, porque $1-m \le 1$.
:::

O teorema depende da independência e da falta de atalho. Duas coisas o contornam na prática. A primeira é deixar de precisar: se o envio vira uma mensagem que espera, a compra passa a depender de três módulos. A segunda é ter cópias: uma segunda cópia da unidade muda $u$ para algo perto de $u^2$ e não muda $m$, porque o defeito está nas duas cópias. O caso da padaria, em [aula:monolito], é exatamente esse.

Richards e Ford chegam perto por outra via. Dizem que serviços independentes tendem a tolerar bem as falhas, e que isso se perde quando eles conversam demais [@richardsford, p. 263]. São as nossas duas fórmulas: a primeira parte da frase vale para quem precisa de pouco, e a segunda, para a compra.

O conceito deles que mais ajuda aqui é o *quantum*: a parte que se instala sozinha, com o banco de que depende e com tudo o que espera resposta na hora [@richardsford, p. 92-93]. Vários serviços sobre um banco só formam um quantum [@richardsford, p. 175]. E pôr uma fila no meio não separa nada se quem enviou fica parado até a resposta chegar [@richardsford, p. 208-209]. Na editora, mandar a cobrança por mensagem e segurar Rui na tela até ela voltar deixa a conta como estava.

Em um livro seguinte, com mais dois coautores, eles refinam a ideia e separam o acoplamento *estático*, o que a peça precisa ter para funcionar, do *dinâmico*, as conversas durante o trabalho [@ford2022, p. 28-29]. São duas perguntas para a sua conta: o que precisa existir para esta peça ligar? E quem precisa estar de pé para este pedido terminar?

## O mesmo sistema visto por dois estilos
Um estilo é uma lente. Garlan e Shaw mostram isso com um exemplo que todo mundo achava resolvido: o compilador, o programa que traduz código em instruções de máquina.

Nos anos 1970, ele era desenhado como uma esteira: ler, analisar, otimizar, gerar. O desenho já nascia incompleto, porque uma tabela de símbolos ficava fora da fila e todas as etapas mexiam nela. Com o tempo, a árvore que representa o programa virou o centro de tudo. As pessoas continuaram a desenhar a esteira. Os autores redesenharam o mesmo compilador como um repositório central com ferramentas em volta. A figura nova acomodava algo que a antiga não conseguia mostrar: editores e analisadores que usam a mesma árvore [@garlan1994, p. 26 e 27].

O sistema não mudou entre um desenho e outro. Mudou o que ficou fácil de enxergar e, por isso, o que ficou fácil de acrescentar.

Há uma técnica nisso. **Desenhe o seu sistema em dois estilos diferentes antes de discutir a troca.** Se o segundo desenho explica melhor o que as pessoas já fazem todo dia, talvez a mudança necessária seja no desenho, e não no código. A loja da Folha Miúda, desenhada como esteira, mostra o caminho do pedido. Desenhada como repositório, mostra que quatro módulos leem a mesma tabela de livros. A segunda figura é a que avisa do problema do ano que vem.

## Onde um estilo termina e outro começa
Sistemas de verdade são heterogêneos, e Garlan e Shaw descrevem três formas de mistura [@garlan1994, p. 15 e 16]:

1. **Por dentro:** uma peça de um estilo é, por dentro, organizada em outro. Um serviço em uma arquitetura de eventos pode ser feito em camadas.
2. **Por conector:** uma peça usa conectores de estilos diferentes. Um filtro de uma esteira que também lê uma configuração em um repositório.
3. **Por nível:** um nível inteiro da descrição é detalhado em outro estilo.

A primeira é a mais segura, porque a parede da peça esconde a mistura. A segunda é a que mais causa surpresa, porque a peça deixa de cumprir a regra que dava a força. O filtro que lê uma configuração externa já não é independente: rode-o de novo amanhã e o resultado pode ser outro.

Uma regra prática da aula, sem estudo por trás: escreva, para cada mistura, a frase "deste ponto para dentro valem estas regras; para fora, aquelas". Se a frase não sai, a fronteira não existe.

## Como um estilo morre sem ninguém votar
O programa da parte anterior mostrou uma seta derrubando três regras. Em um sistema real, isso leva meses e tem fases que dá para reconhecer. A sequência é da aula, montada a partir do teorema da troca.

1. **A exceção útil.** Alguém precisa de um dado hoje e fura uma regra em um ponto. O sistema ainda tem quase toda a força.
2. **A exceção vira caminho.** Outras pessoas copiam o que funcionou. A garantia já não vale, porque garantia que falha às vezes não é garantia. O custo do estilo continua inteiro.
3. **O nome fica.** A equipe ainda diz "é em camadas". Quem chega acredita e projeta contando com uma força que não existe.
4. **O incidente.** Uma mudança que "só podia afetar a vizinha" derruba a tela de outra equipe.

A fase cara é a segunda, e ela é silenciosa. O teorema explica: retirar uma restrição de $R$ pode retirar propriedades de $G(R)$ e não devolve o que se pagou por elas. Durante um tempo, a equipe tem o pior dos dois mundos.

Três sinais aparecem cedo e custam pouco para observar. A lista de exceções cresce e não encolhe. Mudanças pequenas tocam peças que o desenho diz que são distantes. E duas pessoas experientes, perguntadas em separado, desenham setas diferentes. O último é o mais barato: dez minutos e duas folhas de papel.

Quando os sinais aparecem, há duas saídas honestas. Consertar as exceções e voltar ao estilo, com uma verificação automática que segure a regra, como as de [aula:cincofitness]. Ou admitir que o sistema mudou de estilo, escrever qual é o novo e atualizar o que se espera dele. A saída desonesta é a comum: manter o nome e deixar a surpresa para quem chegar.

## O estilo também desenha a equipe
Uma última propriedade que o desenho não mostra. As regras de um estilo dizem quem pode mudar o quê sem perguntar a ninguém, e isso é uma regra sobre pessoas. Em camadas, quem cuida da tela depende de quem cuida da regra para quase toda novidade. Em unidades por assunto, uma equipe faz a novidade inteira e depende das outras para o que é comum. É a diferença entre dividir por técnica e dividir por domínio, que Richards e Ford usam para separar os estilos que descrevem [@richardsford, p. 103-104].

Por isso a mesma escolha funciona em uma empresa e emperra em outra de tamanho igual. A relação entre a forma da organização e a forma do sistema tem história, evidência e exageros próprios, tratados em [aula:conway]. Para a ficha, uma pergunta é o bastante: **com este estilo, quantas mudanças comuns uma equipe termina sem esperar por outra?** Pegue as dez últimas e conte.

# quebre
## O que está por trás das estrelinhas do catálogo
Muitos catálogos trazem uma tabela com estilos nas linhas, qualidades nas colunas e uma nota em cada célula. O mais citado em cursos e entrevistas é o de Mark Richards e Neal Ford. Lemos as partes que explicam as notas, e não as reproduzimos. Uma estrela quer dizer que o estilo dá pouco apoio à característica. Cinco, que ela é um dos seus pontos fortes [@richardsford, p. 139]. Os dois autores justificam as notas em texto, a partir do que o estilo favorece ou atrapalha. Nas partes lidas, não há amostra nem medição por trás delas. Eles mesmos dizem que as notas apontam tendências [@richardsford, p. 263] e que, como autores, não têm como dizer qual estilo usar, porque a escolha depende do contexto [@richardsford, p. 267]. O livro é mais cuidadoso do que o uso que se faz da tabela. E a pergunta vale para qualquer uma: **de onde vem o número?**

Siamak Farshidi, Slinger Jansen e Jan Martijn van der Werf fizeram o levantamento mais amplo que encontramos. Procuraram estudos sobre padrões arquiteturais publicados de 1990 a 2019, ficaram com 232 e extraíram o efeito de 29 padrões sobre 40 qualidades [@farshidi2020, p. 1 e 10]. Avaliaram também a qualidade de cada estudo com onze perguntas. Uma delas era: havia um grupo de comparação? Em 10,34% dos casos, sim. Em 89,66%, não [@farshidi2020, p. 11].

```svg alt="Duzentos e trinta e dois pontos, um por estudo. Vinte e quatro estão acesos: os que tinham grupo de comparação" legenda="Cada ponto é um estudo da revisão. Os amarelos compararam com alguma coisa. A nota de um estilo em um catálogo raramente vem de um ponto amarelo."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><circle cx="16" cy="50" r="5.5" fill="#facc15"/><circle cx="29.1" cy="50" r="5.5" fill="#facc15"/><circle cx="42.2" cy="50" r="5.5" fill="#facc15"/><circle cx="55.3" cy="50" r="5.5" fill="#facc15"/><circle cx="68.4" cy="50" r="5.5" fill="#facc15"/><circle cx="81.5" cy="50" r="5.5" fill="#facc15"/><circle cx="94.6" cy="50" r="5.5" fill="#facc15"/><circle cx="107.7" cy="50" r="5.5" fill="#facc15"/><circle cx="120.8" cy="50" r="5.5" fill="#facc15"/><circle cx="133.9" cy="50" r="5.5" fill="#facc15"/><circle cx="147" cy="50" r="5.5" fill="#facc15"/><circle cx="160.1" cy="50" r="5.5" fill="#facc15"/><circle cx="173.2" cy="50" r="5.5" fill="#facc15"/><circle cx="186.3" cy="50" r="5.5" fill="#facc15"/><circle cx="199.4" cy="50" r="5.5" fill="#facc15"/><circle cx="212.5" cy="50" r="5.5" fill="#facc15"/><circle cx="225.6" cy="50" r="5.5" fill="#facc15"/><circle cx="238.7" cy="50" r="5.5" fill="#facc15"/><circle cx="251.8" cy="50" r="5.5" fill="#facc15"/><circle cx="264.9" cy="50" r="5.5" fill="#facc15"/><circle cx="278" cy="50" r="5.5" fill="#facc15"/><circle cx="291.1" cy="50" r="5.5" fill="#facc15"/><circle cx="304.2" cy="50" r="5.5" fill="#facc15"/><circle cx="317.3" cy="50" r="5.5" fill="#facc15"/><circle cx="330.4" cy="50" r="4" fill="#3b4757"/><circle cx="343.5" cy="50" r="4" fill="#3b4757"/><circle cx="356.6" cy="50" r="4" fill="#3b4757"/><circle cx="369.7" cy="50" r="4" fill="#3b4757"/><circle cx="382.8" cy="50" r="4" fill="#3b4757"/><circle cx="16" cy="67" r="4" fill="#3b4757"/><circle cx="29.1" cy="67" r="4" fill="#3b4757"/><circle cx="42.2" cy="67" r="4" fill="#3b4757"/><circle cx="55.3" cy="67" r="4" fill="#3b4757"/><circle cx="68.4" cy="67" r="4" fill="#3b4757"/><circle cx="81.5" cy="67" r="4" fill="#3b4757"/><circle cx="94.6" cy="67" r="4" fill="#3b4757"/><circle cx="107.7" cy="67" r="4" fill="#3b4757"/><circle cx="120.8" cy="67" r="4" fill="#3b4757"/><circle cx="133.9" cy="67" r="4" fill="#3b4757"/><circle cx="147" cy="67" r="4" fill="#3b4757"/><circle cx="160.1" cy="67" r="4" fill="#3b4757"/><circle cx="173.2" cy="67" r="4" fill="#3b4757"/><circle cx="186.3" cy="67" r="4" fill="#3b4757"/><circle cx="199.4" cy="67" r="4" fill="#3b4757"/><circle cx="212.5" cy="67" r="4" fill="#3b4757"/><circle cx="225.6" cy="67" r="4" fill="#3b4757"/><circle cx="238.7" cy="67" r="4" fill="#3b4757"/><circle cx="251.8" cy="67" r="4" fill="#3b4757"/><circle cx="264.9" cy="67" r="4" fill="#3b4757"/><circle cx="278" cy="67" r="4" fill="#3b4757"/><circle cx="291.1" cy="67" r="4" fill="#3b4757"/><circle cx="304.2" cy="67" r="4" fill="#3b4757"/><circle cx="317.3" cy="67" r="4" fill="#3b4757"/><circle cx="330.4" cy="67" r="4" fill="#3b4757"/><circle cx="343.5" cy="67" r="4" fill="#3b4757"/><circle cx="356.6" cy="67" r="4" fill="#3b4757"/><circle cx="369.7" cy="67" r="4" fill="#3b4757"/><circle cx="382.8" cy="67" r="4" fill="#3b4757"/><circle cx="16" cy="84" r="4" fill="#3b4757"/><circle cx="29.1" cy="84" r="4" fill="#3b4757"/><circle cx="42.2" cy="84" r="4" fill="#3b4757"/><circle cx="55.3" cy="84" r="4" fill="#3b4757"/><circle cx="68.4" cy="84" r="4" fill="#3b4757"/><circle cx="81.5" cy="84" r="4" fill="#3b4757"/><circle cx="94.6" cy="84" r="4" fill="#3b4757"/><circle cx="107.7" cy="84" r="4" fill="#3b4757"/><circle cx="120.8" cy="84" r="4" fill="#3b4757"/><circle cx="133.9" cy="84" r="4" fill="#3b4757"/><circle cx="147" cy="84" r="4" fill="#3b4757"/><circle cx="160.1" cy="84" r="4" fill="#3b4757"/><circle cx="173.2" cy="84" r="4" fill="#3b4757"/><circle cx="186.3" cy="84" r="4" fill="#3b4757"/><circle cx="199.4" cy="84" r="4" fill="#3b4757"/><circle cx="212.5" cy="84" r="4" fill="#3b4757"/><circle cx="225.6" cy="84" r="4" fill="#3b4757"/><circle cx="238.7" cy="84" r="4" fill="#3b4757"/><circle cx="251.8" cy="84" r="4" fill="#3b4757"/><circle cx="264.9" cy="84" r="4" fill="#3b4757"/><circle cx="278" cy="84" r="4" fill="#3b4757"/><circle cx="291.1" cy="84" r="4" fill="#3b4757"/><circle cx="304.2" cy="84" r="4" fill="#3b4757"/><circle cx="317.3" cy="84" r="4" fill="#3b4757"/><circle cx="330.4" cy="84" r="4" fill="#3b4757"/><circle cx="343.5" cy="84" r="4" fill="#3b4757"/><circle cx="356.6" cy="84" r="4" fill="#3b4757"/><circle cx="369.7" cy="84" r="4" fill="#3b4757"/><circle cx="382.8" cy="84" r="4" fill="#3b4757"/><circle cx="16" cy="101" r="4" fill="#3b4757"/><circle cx="29.1" cy="101" r="4" fill="#3b4757"/><circle cx="42.2" cy="101" r="4" fill="#3b4757"/><circle cx="55.3" cy="101" r="4" fill="#3b4757"/><circle cx="68.4" cy="101" r="4" fill="#3b4757"/><circle cx="81.5" cy="101" r="4" fill="#3b4757"/><circle cx="94.6" cy="101" r="4" fill="#3b4757"/><circle cx="107.7" cy="101" r="4" fill="#3b4757"/><circle cx="120.8" cy="101" r="4" fill="#3b4757"/><circle cx="133.9" cy="101" r="4" fill="#3b4757"/><circle cx="147" cy="101" r="4" fill="#3b4757"/><circle cx="160.1" cy="101" r="4" fill="#3b4757"/><circle cx="173.2" cy="101" r="4" fill="#3b4757"/><circle cx="186.3" cy="101" r="4" fill="#3b4757"/><circle cx="199.4" cy="101" r="4" fill="#3b4757"/><circle cx="212.5" cy="101" r="4" fill="#3b4757"/><circle cx="225.6" cy="101" r="4" fill="#3b4757"/><circle cx="238.7" cy="101" r="4" fill="#3b4757"/><circle cx="251.8" cy="101" r="4" fill="#3b4757"/><circle cx="264.9" cy="101" r="4" fill="#3b4757"/><circle cx="278" cy="101" r="4" fill="#3b4757"/><circle cx="291.1" cy="101" r="4" fill="#3b4757"/><circle cx="304.2" cy="101" r="4" fill="#3b4757"/><circle cx="317.3" cy="101" r="4" fill="#3b4757"/><circle cx="330.4" cy="101" r="4" fill="#3b4757"/><circle cx="343.5" cy="101" r="4" fill="#3b4757"/><circle cx="356.6" cy="101" r="4" fill="#3b4757"/><circle cx="369.7" cy="101" r="4" fill="#3b4757"/><circle cx="382.8" cy="101" r="4" fill="#3b4757"/><circle cx="16" cy="118" r="4" fill="#3b4757"/><circle cx="29.1" cy="118" r="4" fill="#3b4757"/><circle cx="42.2" cy="118" r="4" fill="#3b4757"/><circle cx="55.3" cy="118" r="4" fill="#3b4757"/><circle cx="68.4" cy="118" r="4" fill="#3b4757"/><circle cx="81.5" cy="118" r="4" fill="#3b4757"/><circle cx="94.6" cy="118" r="4" fill="#3b4757"/><circle cx="107.7" cy="118" r="4" fill="#3b4757"/><circle cx="120.8" cy="118" r="4" fill="#3b4757"/><circle cx="133.9" cy="118" r="4" fill="#3b4757"/><circle cx="147" cy="118" r="4" fill="#3b4757"/><circle cx="160.1" cy="118" r="4" fill="#3b4757"/><circle cx="173.2" cy="118" r="4" fill="#3b4757"/><circle cx="186.3" cy="118" r="4" fill="#3b4757"/><circle cx="199.4" cy="118" r="4" fill="#3b4757"/><circle cx="212.5" cy="118" r="4" fill="#3b4757"/><circle cx="225.6" cy="118" r="4" fill="#3b4757"/><circle cx="238.7" cy="118" r="4" fill="#3b4757"/><circle cx="251.8" cy="118" r="4" fill="#3b4757"/><circle cx="264.9" cy="118" r="4" fill="#3b4757"/><circle cx="278" cy="118" r="4" fill="#3b4757"/><circle cx="291.1" cy="118" r="4" fill="#3b4757"/><circle cx="304.2" cy="118" r="4" fill="#3b4757"/><circle cx="317.3" cy="118" r="4" fill="#3b4757"/><circle cx="330.4" cy="118" r="4" fill="#3b4757"/><circle cx="343.5" cy="118" r="4" fill="#3b4757"/><circle cx="356.6" cy="118" r="4" fill="#3b4757"/><circle cx="369.7" cy="118" r="4" fill="#3b4757"/><circle cx="382.8" cy="118" r="4" fill="#3b4757"/><circle cx="16" cy="135" r="4" fill="#3b4757"/><circle cx="29.1" cy="135" r="4" fill="#3b4757"/><circle cx="42.2" cy="135" r="4" fill="#3b4757"/><circle cx="55.3" cy="135" r="4" fill="#3b4757"/><circle cx="68.4" cy="135" r="4" fill="#3b4757"/><circle cx="81.5" cy="135" r="4" fill="#3b4757"/><circle cx="94.6" cy="135" r="4" fill="#3b4757"/><circle cx="107.7" cy="135" r="4" fill="#3b4757"/><circle cx="120.8" cy="135" r="4" fill="#3b4757"/><circle cx="133.9" cy="135" r="4" fill="#3b4757"/><circle cx="147" cy="135" r="4" fill="#3b4757"/><circle cx="160.1" cy="135" r="4" fill="#3b4757"/><circle cx="173.2" cy="135" r="4" fill="#3b4757"/><circle cx="186.3" cy="135" r="4" fill="#3b4757"/><circle cx="199.4" cy="135" r="4" fill="#3b4757"/><circle cx="212.5" cy="135" r="4" fill="#3b4757"/><circle cx="225.6" cy="135" r="4" fill="#3b4757"/><circle cx="238.7" cy="135" r="4" fill="#3b4757"/><circle cx="251.8" cy="135" r="4" fill="#3b4757"/><circle cx="264.9" cy="135" r="4" fill="#3b4757"/><circle cx="278" cy="135" r="4" fill="#3b4757"/><circle cx="291.1" cy="135" r="4" fill="#3b4757"/><circle cx="304.2" cy="135" r="4" fill="#3b4757"/><circle cx="317.3" cy="135" r="4" fill="#3b4757"/><circle cx="330.4" cy="135" r="4" fill="#3b4757"/><circle cx="343.5" cy="135" r="4" fill="#3b4757"/><circle cx="356.6" cy="135" r="4" fill="#3b4757"/><circle cx="369.7" cy="135" r="4" fill="#3b4757"/><circle cx="382.8" cy="135" r="4" fill="#3b4757"/><circle cx="16" cy="152" r="4" fill="#3b4757"/><circle cx="29.1" cy="152" r="4" fill="#3b4757"/><circle cx="42.2" cy="152" r="4" fill="#3b4757"/><circle cx="55.3" cy="152" r="4" fill="#3b4757"/><circle cx="68.4" cy="152" r="4" fill="#3b4757"/><circle cx="81.5" cy="152" r="4" fill="#3b4757"/><circle cx="94.6" cy="152" r="4" fill="#3b4757"/><circle cx="107.7" cy="152" r="4" fill="#3b4757"/><circle cx="120.8" cy="152" r="4" fill="#3b4757"/><circle cx="133.9" cy="152" r="4" fill="#3b4757"/><circle cx="147" cy="152" r="4" fill="#3b4757"/><circle cx="160.1" cy="152" r="4" fill="#3b4757"/><circle cx="173.2" cy="152" r="4" fill="#3b4757"/><circle cx="186.3" cy="152" r="4" fill="#3b4757"/><circle cx="199.4" cy="152" r="4" fill="#3b4757"/><circle cx="212.5" cy="152" r="4" fill="#3b4757"/><circle cx="225.6" cy="152" r="4" fill="#3b4757"/><circle cx="238.7" cy="152" r="4" fill="#3b4757"/><circle cx="251.8" cy="152" r="4" fill="#3b4757"/><circle cx="264.9" cy="152" r="4" fill="#3b4757"/><circle cx="278" cy="152" r="4" fill="#3b4757"/><circle cx="291.1" cy="152" r="4" fill="#3b4757"/><circle cx="304.2" cy="152" r="4" fill="#3b4757"/><circle cx="317.3" cy="152" r="4" fill="#3b4757"/><circle cx="330.4" cy="152" r="4" fill="#3b4757"/><circle cx="343.5" cy="152" r="4" fill="#3b4757"/><circle cx="356.6" cy="152" r="4" fill="#3b4757"/><circle cx="369.7" cy="152" r="4" fill="#3b4757"/><circle cx="382.8" cy="152" r="4" fill="#3b4757"/><circle cx="16" cy="169" r="4" fill="#3b4757"/><circle cx="29.1" cy="169" r="4" fill="#3b4757"/><circle cx="42.2" cy="169" r="4" fill="#3b4757"/><circle cx="55.3" cy="169" r="4" fill="#3b4757"/><circle cx="68.4" cy="169" r="4" fill="#3b4757"/><circle cx="81.5" cy="169" r="4" fill="#3b4757"/><circle cx="94.6" cy="169" r="4" fill="#3b4757"/><circle cx="107.7" cy="169" r="4" fill="#3b4757"/><circle cx="120.8" cy="169" r="4" fill="#3b4757"/><circle cx="133.9" cy="169" r="4" fill="#3b4757"/><circle cx="147" cy="169" r="4" fill="#3b4757"/><circle cx="160.1" cy="169" r="4" fill="#3b4757"/><circle cx="173.2" cy="169" r="4" fill="#3b4757"/><circle cx="186.3" cy="169" r="4" fill="#3b4757"/><circle cx="199.4" cy="169" r="4" fill="#3b4757"/><circle cx="212.5" cy="169" r="4" fill="#3b4757"/><circle cx="225.6" cy="169" r="4" fill="#3b4757"/><circle cx="238.7" cy="169" r="4" fill="#3b4757"/><circle cx="251.8" cy="169" r="4" fill="#3b4757"/><circle cx="264.9" cy="169" r="4" fill="#3b4757"/><circle cx="278" cy="169" r="4" fill="#3b4757"/><circle cx="291.1" cy="169" r="4" fill="#3b4757"/><circle cx="304.2" cy="169" r="4" fill="#3b4757"/><circle cx="317.3" cy="169" r="4" fill="#3b4757"/><circle cx="330.4" cy="169" r="4" fill="#3b4757"/><circle cx="343.5" cy="169" r="4" fill="#3b4757"/><circle cx="356.6" cy="169" r="4" fill="#3b4757"/><circle cx="369.7" cy="169" r="4" fill="#3b4757"/><circle cx="382.8" cy="169" r="4" fill="#3b4757"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">232 estudos sobre estilos</text><circle cx="20" cy="203" r="5.5" fill="#facc15"/><text x="34" y="208" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">24 tinham grupo de comparação</text></svg>
```

Vinte e quatro em 232. O resto descreve um sistema, relata uma experiência, argumenta. Isso não torna os estudos inúteis. Torna indevida a palavra "medido".

O levantamento traz mais dois avisos. O primeiro: **os estudos discordam**. Sobre a eficiência de pipe-and-filter, os autores citam três trabalhos que a tratam como ponto forte e um que a trata como ponto fraco, e concluem que pode ser as duas coisas [@farshidi2020, p. 15]. O segundo: mesmo onde há acordo, ele não é total. Sobre reúso em camadas, 17 de 20 estudos falam em força, dois apontam dificuldades e um diz que é fraqueza [@farshidi2020, p. 17].

Quem lê só a célula vê "reúso: alto". Quem lê a origem vê dezessete opiniões fundamentadas, três discordâncias e nenhuma medida do seu sistema.

## Quando alguém mede, a resposta é "depende de quê"
Há experimentos, poucos e recentes. Eles tratam de padrões menores que um estilo, porque esses cabem em um laboratório.

**Desempenho.** Willem Meijer, Catia Trubiani e Aldeida Aleti montaram um sistema de referência na nuvem e mediram três padrões, entre eles pipes and filters, contra previsões de um modelo matemático. O comportamento geral bateu. Os números absolutos, nem sempre: no caso de pipes and filters, o desvio médio chegou a 18%. O desempenho da sequência é limitado pela etapa mais lenta, e **qual etapa é a mais lenta muda com a mistura de pedidos** [@meijer2024, p. 29 a 31 do manuscrito]. Uma nota fixa de desempenho para o estilo não tem como registrar isso.

**Energia.** Xingwen Xiao, Chushu Gao e Justus Bogner testaram três táticas e três padrões em uma loja virtual de demonstração, com três níveis de carga. Todos reduziram o consumo em pelo menos um nível, em até 5,6%. O tempo de resposta piorou até 25,9% em uns e melhorou até 72,5% em outros. Três técnicas pioraram a manutenção [@xiao2025, p. 1]. A mesma técnica mudou de sinal conforme a carga: trocar o intermediário de rede deixou a resposta 25,9% mais lenta com pouca carga e 11,5% mais rápida com carga média [@xiao2025, p. 7]. Uma célula de tabela teria de escolher um dos dois números. E até o resumo de um artigo perde coisa: ele fala em melhora de até 72,5%, e a tabela do próprio texto traz 81,5% em uma das cargas.

**Opinião de quem usa.** Guilherme Vale e colegas entrevistaram nove profissionais sobre 14 padrões. Boa parte dos ganhos e perdas relatados coincidia com a documentação, e apareceram outros que ela não trazia. Um detalhe chama a atenção: quando os autores pediam uma **métrica** para cada qualidade, as pessoas costumavam responder com uma **técnica** para melhorá-la, e era preciso perguntar de novo [@vale2022, p. 1 e 6]. São nove entrevistas, e a cena é conhecida. Perguntamos "como você mede escala?" e ouvimos "usamos escalonamento automático".

**Questionário.** Robin Lichtenthäler e colegas perguntaram a 42 profissionais que características de sistemas em nuvem afetam que qualidades. O modelo que os autores tinham tirado da literatura se confirmou em parte e precisou ser revisto. Eles avisam que há poucas respostas por característica para comparar a **força** dos efeitos [@lichtenthaler2023, p. 1 e 7]. É a informação que um catálogo com cinco estrelas finge ter.

::: debate Então o catálogo serve para quê?
Uma posição: sem medida, a tabela é folclore, e folclore com notas é pior, porque parece ciência. Outra: conhecimento de quem construiu cem sistemas vale muito, mesmo sem grupo de comparação, e ninguém vai construir o mesmo banco duas vezes para comparar.

Esta aula fica com a segunda, com uma condição. O catálogo é uma lista de **perguntas**, feita por gente experiente. "Este estilo costuma sofrer com ordem dos eventos" é uma ótima pergunta para o seu caso. "Este estilo tem nota 2 em simplicidade" não é uma resposta. Quem usa pesos e notas para decidir encontra, em [aula:matrizestilo], o jeito de testar se o resultado aguenta uma mudança nas notas.
:::

## Caso 1: quatro peças boas, cinco anos de trabalho
Em 1995, David Garlan, Robert Allen e John Ockerbloom contaram um projeto próprio. Eles precisavam de um ambiente de desenho e resolveram montá-lo com quatro produtos prontos: um banco de dados, um construtor de telas, um sistema de avisos entre programas e um mecanismo de chamada remota. Todos usavam linguagens compatíveis, todos já tinham sido usados em outros projetos, e a equipe tinha o código-fonte. A primeira versão que funcionou levou dois anos e perto de cinco pessoas-ano. Ficou enorme, lenta e difícil de manter [@garlan1995, p. 2].

A causa que eles encontraram foi de estilo. Três dos quatro produtos supunham ser o dono do ciclo principal do programa, cada um de um jeito, e os ciclos não combinavam [@garlan1995, p. 4]. O banco supunha que todas as ferramentas falavam só com ele, em estrela, e nunca entre si [@garlan1995, p. 5]. Nenhuma dessas suposições estava escrita.

Os autores deram ao problema o nome de **descasamento arquitetural** e insistiram em um ponto: quem fez os produtos não era preguiçoso nem incompetente [@garlan1995, p. 3]. Cada peça estava certa dentro do estilo que supunha. O erro morava entre elas.

É um relato de uma equipe sobre si mesma, sem comparação, e tem mais de trinta anos. Continua útil porque a pergunta que ele ensina não envelheceu. Antes de comprar uma peça, pergunte: **ela supõe que manda, que obedece ou que ninguém manda?** Quem já juntou um sistema de gestão que quer chamar todo mundo com um agendador que também quer sabe a resposta.

## Caso 2: quatro tentativas para um osciloscópio
O relatório de Garlan e Shaw traz um caso industrial que merece mais fama. A Tektronix fabrica osciloscópios, aparelhos que mostram sinais elétricos em uma tela. O programa dentro deles crescia, cada divisão da empresa começava do zero, e trocar de modo demorava. Um projeto conjunto procurou um estilo comum. Foram quatro tentativas [@garlan1994, p. 22 a 25].

1. **Objetos.** A equipe listou os tipos de dado: onda, sinal, medida. Ficou clara a lista e não ficou claro como as peças se encaixavam. A medida pertence à onda ou fica fora dela?
2. **Camadas.** Sinal embaixo, tela em cima. O desenho agradou à primeira vista e era o modelo errado: quem usa um osciloscópio precisa mexer em todas as camadas, e não só na de cima.
3. **Esteira.** O sinal entra e é transformado passo a passo até virar imagem. Combinava com o jeito como as engenheiras e os engenheiros já pensavam. Faltava dizer por onde a pessoa interfere.
4. **Esteira com controles.** Cada filtro ganhou uma entrada de ajuste, separada do caminho do sinal. A pessoa muda o ajuste, e o sinal continua a correr.

A quarta serviu de base para a geração seguinte de aparelhos, segundo os autores. É o relato de quem participou da pesquisa, sem uma empresa de comparação.

O valor está nas três primeiras. Cada uma foi abandonada por um motivo que dá para escrever em uma linha, e o motivo veio de **observar quem usa o aparelho**. Nenhuma tabela de notas teria dito que camadas não servem para osciloscópio. Repare também no resultado: o estilo final não está em catálogo nenhum com aquele nome. É um estilo conhecido, adaptado. Os autores concluem que os estilos puros costumam precisar disso [@garlan1994, p. 26].

## Caso 3: o nome que sobreviveu sem as regras
Fielding descreveu o REST em 2000 como um conjunto de restrições com motivos. Dezessete anos depois, ele e colegas escreveram um balanço. O estilo influenciou a web e muitas pesquisas. Também virou palavra da moda, usada para defender argumentos variados, confundida com o simples uso de HTTP e criticada por não ser uma ferramenta de programação [@fielding2017].

O caso mostra a doença mais comum dos estilos famosos. O nome viaja mais rápido do que as regras. A equipe diz "é REST", "é microsserviço", "é orientado a eventos", e a frase encerra a conversa em vez de abri-la.

O remédio cabe em uma pergunta de um minuto: **qual regra deste estilo nós não cumprimos, e que força perdemos com isso?** Uma equipe que responde está usando o estilo. Uma que se ofende está usando o nome.

## Caso 4: nem o autor sabe dizer que estilo é
Se um estilo fosse uma propriedade nítida do código, um programa conseguiria reconhecê-lo. João Pedro Moura e Breno Miranda, da Universidade Federal de Pernambuco, tentaram. O programa deles lê aplicativos escritos em Kotlin e deduz o padrão usado na organização das telas. Comparado com o que os autores dos aplicativos declararam, acertou 67 de 96, ou 69,8%, bem acima do sorteio [@moura2026, p. 1 e 8].

Os três em cada dez que sobram têm duas leituras. O programa pode ter errado. Ou o autor declarou um padrão e escreveu outro. Os próprios pesquisadores citam desenhos híbridos e código que se afastou do plano entre as dificuldades [@moura2026, p. 1]. O estudo não separa as duas causas, e nós também não. As duas são razão para conferir o estilo no código antes de discutir sobre ele.

Outra pesquisa brasileira olhou para o que acontece quando uma máquina melhora o desenho. Thainá Mariani, na Universidade Federal do Paraná, mostrou que programas de busca que reorganizam uma arquitetura para melhorar suas métricas podem quebrar as regras do estilo no caminho. Ela criou operações que as respeitam e relatou soluções melhores com o estilo preservado [@mariani2015]. Troque "programa de busca" por "assistente que escreve código", e o aviso fica atual: **a métrica melhora, e o estilo some sem ninguém ter decidido**. A transposição é nossa.

## Seis leituras erradas de uma ficha
| O que se lê | O que costuma ser verdade | A pergunta que conserta |
|---|---|---|
| "Escala: alta" | Uma parte escala, se a carga estiver nela | Que parte recebe a carga, e ela consegue crescer sozinha? |
| "Baixo acoplamento" | O código não se conhece; o formato da mensagem, sim | Se eu mudar este campo, quem descobre, e quando? |
| "Tolerante a falhas" | Uma falha fica isolada, se alguém decidiu o que mostrar no lugar | O que a pessoa vê quando esta peça está fora? |
| "Simples" | Há poucas peças; a complexidade está dentro delas | Quanto tempo leva para alguém novo mudar algo com segurança? |
| "Usado por empresas grandes" | Elas têm gente para sustentá-lo | Quantas pessoas cuidam só da plataforma lá? |
| "Evolui bem" | Evolui bem na direção que o estilo previu | Que mudança seria a pior possível para este estilo? |

A última pergunta é a que mais rende. Todo estilo tem uma mudança que o destrói: a etapa que precisa voltar, na esteira; o campo que atravessa tudo, nas camadas; a gravação que precisa valer em dois lugares, nos serviços. Quem conhece a pior mudança do próprio estilo reconhece o pedido perigoso no dia em que ele chega, e negocia antes de aceitar.

## Quando não abrir o catálogo
Há situações em que comparar estilos é um jeito de adiar. Se a equipe ainda não sabe o que o sistema precisa fazer, a aposta sobre a mudança não existe, e a escolha será por gosto. Comece com o que for mais barato de desfazer; [aula:reversivel] trata dessa conta. Se a dor é uma consulta lenta ou um disco cheio, o remédio é local, e trocar de estilo seria tratar uma unha com cirurgia. E se a decisão já foi tomada por alguém com poder para isso, uma comparação encenada gasta a confiança das pessoas. É melhor pedir que a razão seja escrita e trabalhar nos custos.

## Quem paga quando o estilo é escolhido pelo nome
Volte à mesa da editora. Tomás quer quatro peças, e há um motivo honesto: independência. Há também o que a pesquisa sobre currículos mostrou. Ninguém precisa agir de má-fé para que o interesse de quem constrói pese mais do que o de quem usa.

Quem não está na mesa costuma pagar primeiro. A pessoa do atendimento, que passa a consultar três telas para responder uma pergunta. Quem entra na equipe dois anos depois e herda quatro unidades sem saber por quê. Quem fica de plantão. Um estilo distribui trabalho e incômodo entre pessoas, e uma ficha que só fala de qualidades do sistema esconde isso.

Uma linha a mais resolve metade do problema: **quem acorda, quem espera e quem consulta mais telas se escolhermos este**. É a pergunta de Alexander, em tamanho de segunda-feira.

## O estilo que já tinha sido anunciado
Há um caso mais delicado do que escolher pelo nome: descobrir que o nome já foi prometido em público. A cena é fictícia, em uma cooperativa que faz vinho com a uva de 340 famílias.

Na assembleia de novembro, Renan, gerente de tecnologia, disse ao microfone: "vamos ser a primeira vinícola da região com arquitetura orientada a eventos". Houve palmas. O presidente repetiu a frase a um jornal. Na segunda-feira, a equipe de cinco pessoas soube pelo jornal.

O sistema de hoje é em camadas, uma unidade só. Na safra, os caminhões chegam, a balança pesa, o laboratório mede o açúcar, e o pagamento sai no dia 10. A safra começa em sete semanas.

### O que a palavra comprou, de verdade
Seria cômodo rir de Renan. Olhe antes para a caixa de entrada dele. Em março, a vaga aberta para "manutenção de sistema" recebeu 3 candidaturas. A mesma vaga, em dezembro, com a palavra nova, recebeu 19. Duas pessoas da equipe tinham sondado outras empresas, e uma desistiu de sair. O nome já está rendendo, e o sistema ainda não mudou uma linha.

Barry Staw e Lisa Epstein estudaram algo parecido em grandes empresas, com técnicas de gestão da moda, como qualidade total e equipes. As empresas associadas a elas **não** tiveram desempenho econômico melhor. Mesmo assim, eram mais admiradas, vistas como mais inovadoras e mais bem administradas, e quem as presidia ganhava mais [@stawepstein2000]. Lemos o resumo. São técnicas de gestão, e não estilos de software, e a ligação não prova que a moda causou a admiração. Serve para levar Renan a sério: parecer moderno tem retorno, e ele não cai no mesmo bolso de quem fica de plantão.

### As sete semanas cabem em uma conta
Gil, que coordena a equipe, não respondeu "isso é moda". Fez a conta:

| Item | Semanas de uma pessoa |
|---|---|
| Disponível até a safra: 5 pessoas por 7 semanas | 35 |
| Preparação obrigatória da safra | 14 |
| **Sobra** | **21** |
| Passar o sistema inteiro para eventos | 26 |
| Passar só o trecho da balança ao aviso do produtor | 8 |

O sistema inteiro não cabe. O trecho cabe, e deixa 13 semanas de folga. Além disso, ele tem um motivo que não depende do jornal: hoje, quando o laboratório para, a balança para junto, e a fila de caminhões chega à estrada. Pesar e avisar sem esperar o laboratório é um uso honesto do estilo.

Há uma pergunta que separa os dois casos: **se ninguém pudesse saber o nome do que fizemos, ainda faríamos isto?** Para a balança, a equipe disse sim. Para o pagamento, que precisa fechar centavo por centavo no dia 10, disse não.

### A frase, em três versões
Gil levou a Renan a tabela e três maneiras de contar.

1. *"A arquitetura orientada a eventos ficará para depois da safra."* É verdadeira, e deixa Renan sozinho com a promessa.
2. *"Já somos orientados a eventos"*, dita depois de ligar uma fila qualquer. Todos ficam bem até a primeira visita técnica.
3. *"Nesta safra, a pesagem passa a funcionar por eventos: o caminhão não espera mais o laboratório. O pagamento continua como está, porque precisa fechar exato. Em maio, com os dados da safra, decidimos o próximo trecho."*

Renan ficou com a terceira, depois de um silêncio comprido. Ela custa a ele uma correção diante de quem aplaudiu. Custa à equipe manter dois estilos ao mesmo tempo, com mais um tipo de defeito para conhecer às cinco da manhã. E custa a quem chegou pela vaga: 19 pessoas leram uma promessa maior do que o trabalho. Gil mudou o anúncio antes da primeira entrevista.

Gil também cedeu. Ele achava que nem a balança precisava mudar neste ano, e disse isso por escrito. Perdeu a discussão e assumiu o prazo.

::: exercicio Corrija o anúncio sem desmentir ninguém
A diretora de uma rede de creches anunciou aos pais que "o sistema agora é em microsserviços". A equipe tem três pessoas, e só o módulo de fotos vai ser separado, porque enche o disco. Escreva o anúncio corrigido, em até três frases, para os mesmos pais.
:::
::: solucao
Uma versão: "As fotos das crianças passam a ficar em um serviço separado, para que o envio delas não deixe mais a agenda lenta. A agenda, a matrícula e os recados continuam onde estão, porque funcionam bem juntos. Em junho contamos se a lentidão acabou."

**Correção, de 0 a 5.** Diz o que muda para quem lê (2). Diz o que não muda e por quê (1). Não usa um nome que o sistema não cumpre (1). Marca quando o resultado será contado (1). O nome do estilo não faz falta aos pais; se aparecer, precisa ser verdadeiro.
:::

**Um degrau acima.** Uma principal chega antes da assembleia: oferece à gerência uma frase que seja boa de dizer **e** que o sistema cumpra. Uma diretora presta atenção no que aplaude. Naquela noite, a cooperativa aplaudiu o nome de um estilo. Ninguém tinha aplaudido, em março, a safra que fechou sem uma fila na estrada, e Renan estava lá para ouvir a diferença.

# agora
## Uma ficha que você preenche em vinte minutos
Use esta ficha para cada estilo que chegar à mesa, inclusive o de hoje. Ela foi preenchida para a proposta de Tomás, com quatro unidades.

| Pergunta | Resposta para a Folha Miúda, quatro unidades |
|---|---|
| Que regra define o estilo? | Cada módulo é instalado sozinho e guarda o próprio dado |
| Que propriedade a regra garante? | Mudar um módulo não obriga a instalar os outros |
| O que a regra proíbe? | Gravar pedido e pagamento de uma vez só |
| Que mudança estamos apostando que virá? | A transportadora muda as regras todo mês |
| De onde vem essa aposta? | Do histórico: 9 das últimas 12 mudanças foram no envio |
| Que regra já sabemos que vamos quebrar? | O relatório da noite lê os quatro bancos direto |
| Que força perdemos com isso? | O formato de cada banco vira contrato do relatório |
| Quem acorda, quem espera, quem consulta mais telas? | Três pessoas para quatro unidades; o atendimento passa a olhar duas telas |
| O que nos faria voltar? | Dois meses em que os quatro mudem sempre juntos |

A ficha fez o trabalho antes da votação. A quarta e a quinta linhas dizem que só **um** módulo muda sozinho. É o argumento para as duas unidades, e não para quatro. Os números são inventados.

## Uma reunião de 45 minutos para escolher um estilo
1. **Cinco minutos.** Cada pessoa desenha, sozinha, o sistema de hoje. Comparem os desenhos. Se forem muito diferentes, a reunião já tem outro assunto, e ele é mais urgente.
2. **Dez minutos.** Leiam as últimas doze mudanças e as últimas cinco quedas. Escrevam em uma frase a aposta: "o que mais vai mudar é…".
3. **Quinze minutos.** Preencham a ficha acima para **dois** estilos, sendo um deles o atual. O atual sempre entra. Ele tem uma vantagem que nenhum outro tem: já se sabe onde ele quebra.
4. **Dez minutos.** Troquem de lado. Quem defendeu um estilo escreve o pior dia dele, com hora e nome de quem atende.
5. **Cinco minutos.** Escrevam o que faria voltar atrás e quem vai olhar esse sinal. Marquem a data.

O roteiro é uma proposta da aula, sem estudo que o compare com outros. Se só houver tempo para um passo, escolham o 2.


## Exercícios
::: exercicio 1. Que estilo é este?
Uma clínica fictícia tem um sistema em que cinco programas (agenda, prontuário, cobrança, estoque e relatórios) leem e gravam nas mesmas tabelas. No quadro, a equipe desenhou cinco caixas em fila, com setas de uma para a outra, e escreveu "arquitetura em camadas". (a) Que estilo o código segue? (b) Que força a equipe acredita ter e não tem? (c) Que força ela tem e não percebe?
:::

::: solucao
(a) Repositório central: o conector real é a tabela compartilhada, e não a seta desenhada.

(b) Acredita que mudar a agenda afeta só o prontuário. Na verdade, mudar a tabela de pessoas afeta os cinco.

(c) O dado é coerente em um ponto só. A cobrança nunca discorda da agenda sobre quem é a paciente. Também fica fácil acrescentar um sexto programa que leia tudo. Se a clínica trocar esse desenho por serviços com dados próprios, perderá isso primeiro, e convém que ninguém descubra depois.
:::

::: exercicio 2. A seta que parecia inofensiva
No programa do passo 1, a equipe quer que o envio avise o pedido sem perder a regra "sem volta". (a) Proponha dois desenhos. (b) Rode o programa com cada um. (c) O que cada um cobra?
:::

::: solucao
(a) *Primeiro:* o envio grava a situação em uma peça nova, `situacao`, e o pedido a consulta. As setas são `envio → situacao` e `pedido → situacao`. *Segundo:* o envio publica um aviso em uma peça `avisos`, e o pedido assina. Se a seta representa "quem chama quem", o desenho depende de quem inicia: `envio → avisos` e `pedido → avisos`.

(b) Escreva as setas de cada caso e acrescente a peça nova ao fim de `niveis`. Os dois passam em "sem volta" e falham em "camadas" e "esteira".

(c) No primeiro, o pedido precisa perguntar de tempos em tempos, e a informação chega atrasada. No segundo, há uma peça a mais para operar e a ordem dos avisos deixa de ser óbvia. No programa, os dois ficam com as mesmas setas. A diferença entre eles é o conector, que a lista de setas não guarda. É o limite descrito no passo 1.
:::

::: exercicio 3. De quem é a queda
Nos últimos doze meses, a loja parou dez vezes: três por falha de máquina e sete por defeito no módulo de pagamento, sempre depois de uma entrega. Noventa e cinco por cento das visitas só olham o catálogo. (a) Separar o pagamento em uma unidade ajuda a compra? (b) Ajuda quem visita? (c) Proponha algo mais barato que ataque as sete quedas.
:::

::: solucao
(a) Não. A compra precisa do pagamento onde quer que ele esteja. Pelo teorema, o fator dos módulos não muda, e a unidade nova acrescenta uma causa de falha.

(b) Muito. As sete quedas deixam de derrubar o catálogo para 95% das visitas. As três de máquina continuam, agora em duas unidades.

(c) As sete quedas vieram depois de entregas. Voltar à versão anterior em dois minutos, ou entregar primeiro para uma parte pequena das pessoas, reduz a duração das sete para todo mundo, inclusive para quem compra. Custa menos que separar e não impede separar depois. A resposta completa diz as duas coisas: o corte protege a vitrine; a volta rápida protege a compra.
:::

::: exercicio 4. Garantias que não cabem juntas
Uma proposta promete: "arquitetura orientada a eventos, em que cada serviço publica sem saber quem ouve, e a pessoa recebe na tela a confirmação de que todos os setores processaram o pedido". (a) Escreva as duas restrições. (b) Mostre que nenhum desenho cumpre as duas. (c) Que promessa mais fraca cabe?
:::

::: solucao
(a) $r_1$: quem publica não conhece os ouvintes, nem quantos são. $r_2$: a resposta à pessoa só sai depois que todos os ouvintes confirmam.

(b) Para cumprir $r_2$, alguém precisa saber quem são "todos", para saber quando parar de esperar. Se é quem publica, $r_1$ cai. Se é uma terceira peça que conhece a lista, então ela conhece os ouvintes, e a lista precisa ser atualizada a cada ouvinte novo. A força prometida, acrescentar ouvinte sem avisar ninguém, desapareceu. Com $r_1$ entendida para o sistema inteiro, a interseção é vazia.

(c) "A pessoa recebe na hora a confirmação de que o pedido foi registrado, e vê cada setor confirmar conforme acontece". Os setores que confirmam são uma lista conhecida, e outros podem ouvir sem entrar nela. Perdeu-se a confirmação única. Ganhou-se um desenho que existe.
:::

::: exercicio 5. Mude a aposta
No programa do passo 3, os pesos do primeiro futuro são 0,8, 0,1 e 0,1. (a) Mantendo os pesos de ordem e vizinho iguais entre si, a partir de que peso do formato os objetos passam a vencer a esteira? (b) O que isso diz sobre a escolha?
:::

::: solucao
(a) Chame de $f$ o peso do formato e de $(1-f)/2$ cada um dos outros. Objetos: o formato toca 1 peça, a ordem toca 1 e o vizinho toca 3. O esperado é $f + 4(1-f)/2 = 2 - f$. Esteira: o formato toca 4, a ordem 1 e o vizinho 1. O esperado é $4f + (1-f) = 1 + 3f$. Os objetos vencem quando $2 - f < 1 + 3f$, isto é, $f > 0{,}25$.

(b) Com três decisões possíveis, um quarto das mudanças no formato já é o suficiente para virar a escolha. A decisão é sensível à aposta e pouco sensível ao ajuste fino: se o histórico mostra 60% ou 80%, a resposta é a mesma. Só vale discutir casas decimais perto de 25%.
:::

::: exercicio 6. Construa um estilo do nada
Uma cooperativa de costura, fictícia, vai fazer um sistema para receber encomendas em feiras onde a internet falha. Partindo do estilo nulo, acrescente três regras, uma por vez. Para cada uma, diga o que ela compra, o que cobra e qual regra seguinte paga essa cobrança.
:::

::: solucao
Uma derivação possível, entre várias.

*Regra 1:* cada celular guarda as próprias encomendas e funciona sozinho. Compra: vender sem internet. Cobra: duas pessoas podem prometer a mesma peça única.

*Regra 2:* peças únicas são repartidas antes da feira, e cada celular só vende as suas. Compra: ninguém promete o que é da outra. Cobra: uma peça parada em um celular não pode ser vendida no outro.

*Regra 3:* quando há sinal, os celulares trocam a lista do que foi vendido, e quem tem uma peça parada pode cedê-la. Compra: menos peça parada. Cobra: a cessão precisa de um acordo explícito, e uma troca pode chegar atrasada.

O que se avalia é a corrente: cada regra responde a uma cobrança da anterior. Quem começa por "um servidor central com cópia nos celulares" também pode chegar a um bom desenho, desde que diga o que acontece na feira sem sinal. Quem escreve três vantagens e nenhuma cobrança não derivou um estilo. Fez um folheto.
:::


::: exercicio 7. Qualificação: a rede de bibliotecas
A Rede Jatobá, fictícia, tem 12 bibliotecas municipais e um sistema de 9 anos, com uma unidade e um banco. A equipe tem cinco pessoas. A nova secretária recebeu de uma consultoria a proposta "migrar para microsserviços orientados a eventos". Os dados:

- A consultoria mostra uma tabela em que o estilo proposto tem nota 5 em escala, 5 em evolução e 2 em simplicidade. O atual tem 1, 2 e 5. A soma é 12 a 8. A fonte da tabela é "experiência do time".
- Das últimas 40 mudanças, 26 mexeram na tabela de empréstimos, e 19 dessas mexeram também na tela e no relatório.
- O sistema caiu quatro vezes no ano: três por falta de espaço em disco e uma por defeito.
- Nas férias de janeiro, o acesso ao catálogo é seis vezes maior que o normal, e a consulta fica lenta. Empréstimos não aumentam.
- Uma lei municipal nova exige que o histórico de leitura de cada pessoa seja apagado 30 dias depois da devolução.
- Um dos cinco desenvolvedores disse, em conversa particular, que quer sair em seis meses e que gostaria de aprender eventos antes.

Escreva um parecer de até uma página. Há mais de uma resposta defensável.
:::

::: solucao
**O que os dados dizem.** A tabela da consultoria soma opiniões sem origem e trata as três qualidades como se valessem o mesmo. Se simplicidade tiver peso dobrado, dá 14 a 13. Com peso triplo, 16 a 18, e o vencedor muda. Ela não pode ser o argumento.

As mudanças andam juntas: em 19 de 26, banco, tela e relatório. Um corte em serviços por essas linhas faria uma mudança virar três entregas combinadas. As quedas são de disco. A dor real é uma só: a consulta ao catálogo em janeiro, uma leitura, em um ponto.

**Resposta A.** Manter a unidade. Pôr uma cópia de leitura do catálogo, com memória, ligada em dezembro e desligada em fevereiro. Alarme de disco. Atacar as 19 mudanças triplas com um módulo de empréstimos de interface clara, por dentro. Rever em um ano.

**Resposta B.** Separar só o catálogo público em uma unidade própria, porque ele tem outro ritmo de carga e outro público, e deixar o resto junto. É mais trabalho que A e deixa o catálogo de pé quando o sistema interno cair. Cinco pessoas cuidam de duas unidades.

**A lei.** É o dado que mais aperta o estilo e o que a proposta não menciona. Em eventos, o histórico de empréstimos tende a ficar copiado em cada ouvinte e guardado na fila. Apagar em 30 dias passa a exigir apagar em todos. Com um banco só, é uma rotina. Isso não proíbe eventos. Exige que o aviso não leve o nome da pessoa.

**A conversa particular.** Não entra no parecer. Não é sua para contar, e usá-la exporia o colega. O que cabe escrever é o risco geral, sem nome: o conhecimento está em cinco pessoas, e um estilo novo sem quem o opere é frágil. Vale também pensar, fora do documento, em como oferecer aprendizado a quem quer, em um projeto pequeno.

**Critérios de correção (10 pontos).** Questiona a origem das notas e testa a soma com outro peso (2). Lê as 19 mudanças conjuntas como argumento contra aquele corte (2). Separa a dor de janeiro do resto (1). Percebe o efeito da lei sobre cópias de dados (2). Protege a conversa particular e ainda trata o risco (1). A recomendação tem gatilho de revisão (1). Reconhece o que a proposta tem de bom, por exemplo o caso em que as bibliotecas passassem a ter equipes próprias (1). Quem recusa a proposta dizendo que "microsserviço é moda" acerta a conclusão e perde metade dos pontos.
:::

## Um projeto de pesquisa que cabe em cinco meses
**Pergunta.** As notas que profissionais dão a estilos arquiteturais concordam entre si mais do que concordariam ao acaso?

**Método.** Reúna de 20 a 30 pessoas com experiência em pelo menos dois estilos. Dê a todas três descrições de sistema, com uma página cada. Metade recebe a descrição com o nome do estilo. A outra metade, a mesma descrição com as regras e sem o nome. Cada pessoa dá notas de 1 a 5 em quatro qualidades e escreve uma linha de justificativa.

**Medidas.** Concordância entre avaliadores em cada qualidade, por exemplo com o alfa de Krippendorff. Diferença média das notas com e sem o nome. Proporção de justificativas que citam uma regra do estilo.

**Ameaças.** Quem aceita participar gosta do assunto. Três descrições não representam os sistemas que existem. A pessoa pode reconhecer o estilo sem o nome: pergunte no fim qual ela achou que era. Escreva antes que diferença seria grande o bastante para importar.

**O que mudaria a prática.** Se a concordância for baixa, tabelas com notas de uma pessoa só deveriam sair das reuniões. Se for alta com o nome e baixa sem ele, o que medimos foi fama.

# lembrar
## Forma ou efeito: o debate por baixo de todo catálogo
Há duas maneiras de organizar o conhecimento sobre estilos, e elas continuam em disputa.

Uma organiza pela **forma**. Que peças, que ligações, que controle. É a tradição de Garlan, Shaw e Clements [@garlan1994; @shaw1997]. Ela permite reconhecer, nomear, conferir por programa e ensinar. O preço, apontado por Fielding, é que a pessoa com um problema não encontra a porta de entrada.

A outra organiza pelo **efeito**. Que propriedade cada regra traz. É a tradição de Fielding, e a revisão de Farshidi e colegas é a sua versão em grande escala [@fielding2000; @farshidi2020]. Ela responde à pergunta de quem escolhe. O preço é que o efeito depende do sistema, da carga e do conector. O próprio Fielding avaliou os estilos para **um** tipo de aplicação, avisou que as conclusões valiam para ele e chamou a própria tabela de simplificação grosseira [@fielding2000, seções 3.1.2 e 3.1.3].

A divisão é menos limpa do que parece, e vale dar crédito a quem foi criticado. O artigo de Shaw e Clements termina com uma lista que parte do **problema**, e não da forma. Os autores a apresentam como solução provisória, até que alguém organize o conhecimento de cada área [@shaw1997, p. 10 e 11]. Três exemplos, com nossas palavras:

- Se o trabalho se divide em etapas seguidas, pense em esteira. Se cada etapa pode começar antes de a anterior terminar, mais ainda.
- Se a representação do dado deve mudar durante a vida do programa, pense em tipos abstratos, que prendem a mudança em poucas peças.
- Se há motivo para quem avisa não conhecer quem ouve, pense em eventos.

A segunda regra diz o mesmo que o nosso programa do passo 3 calculou: quando a aposta é na mudança de formato, os objetos vencem. O programa acrescenta o que a frase não diz, que é o ponto em que a resposta vira. Nenhuma das quinze regras fala de quantas pessoas cuidam do sistema, do que a empresa já opera ou de quem acorda. Em 1997, o contexto ainda era o do problema técnico. A linha da ficha que pergunta pela equipe foi acrescentada depois, pela experiência de muita gente, e continua sem uma tabela que a meça.

Cada uma tem razão em uma hora. Use a forma para descobrir em que estilo você **está**. Use o efeito para decidir para onde **ir**. A maioria das reuniões começa pela segunda pergunta sem ter respondido à primeira.

## O que está em aberto
::: aberto Quanto de uma nota é o estilo, e quanto é o resto?
Os experimentos que encontramos medem padrões pequenos em um sistema de demonstração [@meijer2024; @xiao2025]. Falta saber quanto da diferença entre dois sistemas reais vem do estilo e quanto vem da equipe, da linguagem, da idade do código. **Como investigar:** o mesmo conjunto de requisitos, construído por várias equipes em dois estilos, com as mesmas mudanças pedidas depois. **Ameaça:** com estudantes, o sistema é pequeno; com profissionais, o custo é alto e poucas equipes participam. Um resultado com oito equipes ainda seria mais do que temos.
:::

::: aberto Dá para reconhecer o estilo no código com confiança?
O programa de Moura e Miranda acertou cerca de sete em cada dez padrões de tela em Kotlin [@moura2026, p. 1]. Se o reconhecimento melhorar, a pergunta "que estilo este sistema segue hoje?" passa a ter resposta diária, e a perda de um estilo vira alarme. **Como investigar:** separar o erro do programa do erro da pessoa, pedindo a dois especialistas que classifiquem os casos em que programa e autor discordam. **O que mudaria a conclusão desta aula:** se os especialistas também discordassem entre si, o estilo seria menos uma propriedade do código e mais um acordo de quem olha.
:::

::: aberto A fama do estilo muda a avaliação dele?
Sabemos que a moda pesa em vagas e currículos [@fritzsch2021, p. 1]. Não encontramos, nesta busca, um estudo que meça se o **nome** do estilo muda a nota que especialistas dão ao mesmo desenho. O projeto da parte "Agora você" tenta isso em pequena escala.
:::

## O que levar desta aula
**Estilo é regra.** Peças permitidas, ligações permitidas, combinações proibidas. Sem a regra, sobra o nome.

**A força é o que a regra garante. O custo é o que ela proíbe.** Leia os dois na mesma frase.

**Unidades de entrega e estilo de ligação são duas escolhas.** Responda às duas.

**Aposte em uma mudança.** Nenhum estilo suporta bem todas. Procure a sua aposta no histórico.

**Pergunte o que caiu.** Separar unidades não ajuda quem precisa de todas. Ajuda quem precisa de poucas.

**Trate a nota como pergunta.** De 232 estudos reunidos, cerca de um em dez tinha com o que comparar.

**Diga qual regra vocês já quebram.** A equipe que sabe responder está usando o estilo.
