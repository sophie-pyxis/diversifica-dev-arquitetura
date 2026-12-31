# ideia
## Uma referência decide quando não deixa duas respostas de pé
A primeira passada ensinou a perguntar "se eu abrir esta fonte, vou achar isso?". A pergunta apanha a citação errada. Falta outra, mais fina: quando a fonte fala do assunto, ela **decide** ou só **limita**?

Pense em tudo o que o Banco Alameda poderia construir para receber um pagamento. São muitos desenhos. Uma referência risca alguns. O que sobra ainda pode dar respostas diferentes à mesma pergunta.

::: definicao Decidir, limitar e calar
Seja $D$ o conjunto dos desenhos em estudo e $R$ a parte deles que respeita uma referência, com ao menos um desenho. Seja $q$ uma pergunta que cada desenho responde, por exemplo "em quantos serviços?".

A referência **decide** $q$ quando todos os desenhos de $R$ dão a mesma resposta. Ela **cala** sobre $q$ quando toda resposta possível em $D$ ainda aparece em $R$. Ela **limita** nos casos do meio: risca algumas respostas e deixa duas ou mais.
:::

Aplicada ao exemplo: o BIAN decide que o nome do domínio é `PaymentRail` na versão 14.0. Cala sobre os 2 segundos. E o prazo do banco, que não é referência nenhuma, limita o número de serviços sem escolher um.

A definição tira o assunto do campo da opinião. Quem diz "o BIAN manda" está fazendo uma afirmação que se testa: **mostre dois desenhos que respeitam o BIAN e respondem diferente**. Se existem, ele não manda. A definição é desta aula, e a prova do que ela permite concluir está em "Linha a linha".

## O próprio guia lista o que deixa em aberto
O melhor argumento contra o "está no BIAN" costuma ser o BIAN. O guia de 2020 é franco sobre os seus limites. Lemos as partes que tratam disso e as juntamos em uma tabela, com as nossas palavras.

| Pergunta | O que o guia diz | Página | Efeito |
|---|---|---|---|
| Que responsabilidade é esta, e como se chama? | Cada domínio cobre uma função que não se repete em outro | 12 | Decide, para quem adota o mapa |
| A consulta pode mudar o registro? | Não, em nenhum aspecto | 37 | Decide |
| A resposta é imediata ou demora? | As duas coisas são possíveis | 37 | Cala |
| Qual protocolo e em que ordem se conversa? | Nada é presumido | 37 | Cala |
| Que formato tem a identificação do cliente? | Pode ser um padrão do setor ou uma chave própria | 44 | Cala |
| O que fazer nos erros? | Fica para quem constrói | 57 e 80 | Cala |
| Que desempenho e que segurança? | Não entram na descrição conceitual | 80 | Cala |
| Que domínios moram no mesmo aplicativo? | Depende de tantos fatores que prescrever é difícil | 85 e 86 | Cala |
| Centralizar ou repetir por país? | Há dois padrões, conforme a situação | 85 | Limita |
| Dois domínios podem dividir o armazenamento? | Pode acontecer, com acesso controlado | 97 | Cala |
| Os cenários publicados são obrigatórios? | São exemplos, fora do padrão formal | 26 | Não obriga |

Fonte: [@bianguia], nas páginas da tabela; a coluna "efeito" é leitura da aula. O guia tem seis anos, e a versão 14.0 é de 2026. As notas da versão mudam nomes e operações, e não encontramos nelas uma promessa de decidir essas perguntas [@bian14].

Repare na segunda linha. O BIAN decide uma coisa de **comportamento**: consultar não altera. Quem resume a aula como "o BIAN só dá nomes" erra para o outro lado. O caminho seguro é abrir a página, sempre.

## Quatro ferramentas de naturezas diferentes
As quatro referências parecem irmãs porque aparecem no mesmo slide. Elas respondem a tipos diferentes de pergunta, e confundir os tipos é a origem de quase toda briga sobre "qual usar".

| Referência | Natureza | Quem escreveu o conteúdo | O que muda de um banco para outro |
|---|---|---|---|
| BIAN | Modelo de conteúdo do setor | A associação e seus membros | Quais domínios usar e como agrupar |
| DDD | Modo de modelar com quem conhece o negócio | O seu time, na conversa | Tudo: a linguagem é local |
| C4 | Modo de desenhar o que executa e guarda | Quem mantém o sistema | O desenho inteiro |
| TOGAF | Método de trabalho e lista de produtos | A organização que o adapta | As etapas mantidas e o nome delas |

Só a primeira linha chega preenchida. As outras três são **modos de perguntar**. Eric Evans define o contexto delimitado como a descrição de uma fronteira, em geral um subsistema ou o trabalho de um time, dentro da qual um modelo vale [@evans2015, p. vi]. Simon Brown define o contêiner como algo que precisa estar rodando para o sistema funcionar [@c4container]. Nenhuma das duas frases diz onde está a fronteira do Alameda ou quantos programas ele roda.

O TOGAF faz o mesmo em escala maior. Ele se descreve como estrutura genérica, a adaptar a cada organização, e aceita que os seus produtos sejam trocados por outros mais específicos, vindos de outra referência [@togaf10, seção 3.15]. O guia do BIAN oferece a ponte pelo outro lado: compara o Service Domain aos blocos de construção de solução do TOGAF [@bianguia, p. 13]. Em 2013, as duas organizações publicaram um texto conjunto sobre usar método de uma e conteúdo da outra [@opengroup2013]. Está dito, portanto, por quem escreve: **conteúdo e método se somam**.

```svg alt="Quatro caixas. BIAN está cheia de cor, com conteúdo pronto. DDD, C4 e TOGAF estão vazias: jeitos de perguntar, de desenhar e de trabalhar" legenda="Leia a coluna colorida. Só o BIAN traz conteúdo do setor já escrito; as outras três são modos de trabalho que esperam o conteúdo da casa."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="12" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">O que cada uma entrega</text><rect x="12" y="44" width="112" height="46" rx="9" fill="#6aaeff" fill-opacity="1" stroke="#6aaeff" stroke-width="2.5"/><text x="68" y="73" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">BIAN</text><text x="138" y="64" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">conteúdo pronto</text><text x="138" y="84" font-size="15" text-anchor="start" fill="#a9b7c6">nomes e responsabilidades</text><rect x="12" y="102" width="112" height="46" rx="9" fill="#34d399" fill-opacity="0" stroke="#34d399" stroke-width="2.5"/><text x="68" y="131" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">DDD</text><text x="138" y="122" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">um jeito de perguntar</text><text x="138" y="142" font-size="15" text-anchor="start" fill="#a9b7c6">a fronteira sai da conversa</text><rect x="12" y="160" width="112" height="46" rx="9" fill="#c084fc" fill-opacity="0" stroke="#c084fc" stroke-width="2.5"/><text x="68" y="189" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">C4</text><text x="138" y="180" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">um jeito de desenhar</text><text x="138" y="200" font-size="15" text-anchor="start" fill="#a9b7c6">quem mantém preenche</text><rect x="12" y="218" width="112" height="46" rx="9" fill="#facc15" fill-opacity="0" stroke="#facc15" stroke-width="2.5"/><text x="68" y="247" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">TOGAF</text><text x="138" y="238" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">um jeito de trabalhar</text><text x="138" y="258" font-size="15" text-anchor="start" fill="#a9b7c6">a casa adapta as etapas</text><text x="200" y="298" font-size="15" text-anchor="middle" fill="#a9b7c6">Cheia: chega preenchida. Vazias: você preenche.</text></svg>
```

## O arquivo que responde pelo DDD sem ter perguntado
Aqui a história fica mais interessante. Desde a versão 12.0, o repositório público do BIAN traz duas famílias de arquivos. Uma usa o modelo de objetos da associação. A outra é ampliada com o ISO 20022 e **anotada para DDD** [@bianrepo].

Abrimos os 258 arquivos REST da segunda família, na versão 14.0. Na descrição dos 258 aparece a mesma frase: aquele Service Domain é também um *Bounded Context*. Cada parte do registro de controle é marcada como *Aggregate*, e cada operação, como *Service*. São exatamente 1.000 agregados anotados, com mediana de 4 por arquivo. A contagem é da aula, feita em 30 de dezembro de 2026 [@bianrepo].

Então o BIAN decide a fronteira do DDD? Leia a etiqueta com a definição de Evans ao lado. Ele manda fixar a fronteira em termos de organização dos times, de uso em partes da aplicação e de manifestações físicas, como bases de código e esquemas de banco [@evans2015, p. 2]. Um arquivo publicado em Frankfurt não conhece os times do Alameda, nem as bases de código, nem os esquemas. A etiqueta pode ser um bom **palpite inicial**. Não pode ser a descoberta.

Há um segundo motivo, de informação. Uma etiqueta serve para distinguir. Se todos os itens têm a mesma, ela não separa nenhum de nenhum. Saber que `FraudEvaluation` foi anotado como contexto não diz nada que não valha também para os outros 257. A pergunta que interessa ao time continua inteira: a fraude do Alameda e o pedido do Alameda usam a palavra "pagamento" no mesmo sentido?

Vlad Khononov dá a régua que falta. O contexto delimitado é a fronteira **mais larga** que ainda protege um modelo coerente; o microsserviço é a **mais estreita** que ainda se sustenta. Todo microsserviço cabe em um contexto, e nem todo contexto é um microsserviço [@khononov2021, p. 226 e 231]. No começo, ele sugere errar para o lado largo, porque mudar uma fronteira lógica custa menos do que mudar uma física [@khononov2021, p. 161]. É um livro de prática, e não um experimento. A sugestão contraria quem lê a anotação do arquivo como "258 contextos, logo 258 serviços".

## Uma ideia com trinta anos: montar o método com pedaços
Combinar referências tem nome na pesquisa. A **engenharia situacional de métodos** nasceu nos anos 1990 com um problema parecido: nenhum método servia inteiro a nenhum projeto. A proposta foi quebrar métodos em pedaços guardados em um acervo e montar, dentro de casa, o método de cada situação.

Brian Henderson-Sellers e Jolita Ralyté, em uma revisão da área, distinguem dois tamanhos de pedaço. O **fragmento** é um elemento só, de processo ou de produto. O **bloco** (*chunk*) junta um pedaço de processo com o produto que ele gera [@hendersonsellers2010, p. 427]. A distinção explica um defeito comum. O Alameda que pega do TOGAF só o desenho das fases levou processo sem produto. O que pega do BIAN só a lista de domínios levou produto sem processo: tem os nomes e não sabe quem decide usá-los.

Os mesmos autores registram a fraqueza do campo: já nos anos 1990 se lamentava a falta de dados empíricos, e o que veio depois foi sobretudo estudo de caso [@hendersonsellers2010, p. 429]. Guarde isso para "Quebre de propósito". Montar com pedaços é prática comum e bem descrita. Que uma montagem dê **resultado melhor** que outra é outra afirmação.

## O que fica com as vizinhas
Separar as três lentes e ligar uma peça a cada uma é de [aula:lentes]. Achar a fronteira com o time é de [aula:contexto2]. Os níveis do desenho estão em [aula:c4], e quantas caixas rodam, em [aula:c4cont]. O ciclo do TOGAF é de [aula:togaf], e tirar etapas sem perder proteção, de [aula:tailoring]. O preço de separar em serviços é de [aula:micro]. As doze decisões que faltam em **uma** operação foram contadas em [aula:bianapi]. Cobrar aderência de um fornecedor é de [aula:contratobian]. Aqui fica a junção: quem responde o quê, o que acontece quando duas referências falam juntas e o que fazer quando nenhuma fala.

# imagine
## O guia acerta no assunto e engana no tamanho do silêncio
A mala da viagem acerta em duas coisas. Cada objeto resolve uma parte, e o orçamento não vem em nenhum deles. Acerta também no gesto: abrir o guia, juntos, em vez de discutir de memória.

Ela engana em três pontos. **Primeiro**, faz o que falta parecer pequeno, um bilhete ao lado da mala. No trabalho, a parte de fora é a maior: na tabela da ideia, o guia calou em sete das onze perguntas. **Segundo**, os objetos da mala não brigam. Um mapa nunca contradiz um guia de conversação. Duas referências de arquitetura podem se contradizer, e um arquivo do BIAN já traz etiqueta de DDD. **Terceiro**, na viagem todos ganham se o hotel for bom. No banco, a frase "está no guia" às vezes protege alguém. Quem a apaga mexe com essa pessoa, e a mala não mostra isso.

Use a imagem para apresentar a ideia. Troque-a pela pergunta "que outro desenho também respeitaria este guia?" quando a decisão for a sério.

# preveja
## "Se o guia calou, estamos livres"
É a previsão mais comum depois da primeira passada, e metade dela está certa. O silêncio de **uma** referência não obriga a nada. Só que ninguém decide com uma referência só.

Faça o teste. O Alameda discute o que fazer se o canal externo parar. Há três desenhos: guardar os pedidos em uma fila, contratar um segundo canal ou não fazer nada. A regra de continuidade do banco diz: "pedido aceito não se perde". Ela aceita a fila e o segundo canal, e cala sobre qual. O orçamento diz: "não há verba para outro contrato". Ele aceita a fila e o nada, e também cala. Alguém que leu as duas normas separadamente responde "nenhuma manda usar fila", com razão.

As duas juntas mandam. Só a fila respeita as duas. **Dois silêncios podem somar uma decisão.** A prova está na próxima parte. A consequência prática é modesta e útil: antes de escrever "escolha nossa", cruze as restrições. Às vezes a escolha já foi feita por duas pessoas que nunca conversaram.

## "Mais referências, mais segurança"
Citar quatro padrões em vez de um parece quatro vezes mais sólido. Considere o que cada um acrescenta. Se o segundo diz o mesmo que o primeiro, não acrescentou nada. Se cala, também não. Se restringe, o espaço diminuiu, e isso pode ser bom ou ruim. Se contradiz, o espaço ficou **vazio**: nenhum desenho serve.

Um conjunto vazio de desenhos tem uma propriedade desconfortável. Como nele não há nenhum contraexemplo, qualquer frase sobre "todos os desenhos que respeitam as normas" passa a ser verdadeira. Quem quer a fila prova que as normas exigem a fila. Quem não quer prova o contrário. Por isso a definição pediu que $R$ tivesse ao menos um desenho. Quando duas referências se chocam, a saída não é citar uma terceira. É alguém com alçada dizer qual vale, e escrever.

## "É o padrão do setor"
Ícaro usou a frase para defender a fila. Ela mistura três afirmações, e cada uma pede uma prova diferente.

| A frase quer dizer | O que a sustentaria |
|---|---|
| Um documento do setor exige | A página do documento |
| A maioria faz assim | Uma pesquisa com amostra descrita |
| Pessoas que respeito recomendam | O nome delas e a razão que deram |

As três são legítimas. O defeito está em usar a força da primeira para uma crença da terceira. Steven Greenberg mostrou até onde isso vai. Ele mapeou 242 artigos e 675 citações em torno de uma hipótese biomédica e encontrou trabalhos sem dado nenhum que ampliavam a crença, resultados contrários pouco citados e hipótese que virou fato **só por ser citada** [@greenberg2009]. Era ciência, com revisão por pares. Uma folha de decisão não tem nem isso. O estudo é de um campo da medicina, e a passagem para a arquitetura é nossa.

## Antes de continuar, arrisque um número
Seis domínios, a exigência de não partir nenhum e liberdade para agrupar como quiser. Quantos desenhos diferentes respeitam o BIAN? Escreva um palpite. Quase todo mundo escreve algo entre 6 e 40. A resposta abre a próxima parte.

# rodar
## O BIAN deixa 203 desenhos de pé
Volte aos seis domínios da jornada de pagamento. O BIAN pede que cada um seja uma responsabilidade inteira. Ele não diz quais moram juntos. Então cada maneira de repartir seis itens em grupos respeita o guia. São 203. Uma aula vizinha chega ao mesmo número por outro caminho, olhando o que cai junto: [aula:c4cont].

O programa abaixo lista os 203 e acrescenta, um por um, fatos que só o Alameda conhece. Os fatos são inventados. Troque-os pelos seus.

```python rodar
def agrupar(itens):
    """Todas as formas de juntar os itens em serviços."""
    if not itens:
        return [[]]
    primeiro, *resto = itens
    saida = []
    for grupos in agrupar(resto):
        saida.append([[primeiro], *grupos])
        for i, g in enumerate(grupos):
            novo = [primeiro, *g]
            saida.append([*grupos[:i], novo, *grupos[i + 1 :]])
    return saida


def juntos(desenho, a, b):
    return any(a in g and b in g for g in desenho)


def filtrar(desenhos, vale):
    return [d for d in desenhos if vale(d)]


dominios = "acesso conta pedido fraude posição trilho".split()
desenhos = agrupar(dominios)
print("O BIAN dá os nomes. Sobram", len(desenhos))

fatos = [
    ("prazo: até 4 chamadas em fila", lambda d: len(d) <= 4),
    ("conta e posição mudam juntas", lambda d: juntos(d, "conta", "posição")),
    ("acesso é de outra equipe", lambda d: ["acesso"] in d),
    ("a equipe cuida de até 3", lambda d: len(d) <= 3),
]
for nome, vale in fatos:
    desenhos = filtrar(desenhos, vale)
    print(f"{nome}: sobram {len(desenhos)}")

separada = [d for d in desenhos if ["fraude"] in d]
print("com a fraude sozinha:", len(separada))
for d in separada:
    print(" | ".join(" + ".join(g) for g in d))
```

Leia a saída como um funil. O nome respeitado, sozinho, deixou 203 respostas. O prazo tirou só 16. Quem mais trabalhou foi um fato sem glamour: conta e posição mudam juntas. Ele derrubou o total de 187 para 51. Os quatro fatos do banco deixaram oito desenhos, e a folha de três serviços da primeira passada é um deles.

```svg alt="Cinco barras que encolhem: 203 desenhos só com o BIAN, 187 com o prazo, 51 com conta e posição juntas, 14 com o acesso separado e 8 com o limite da equipe" legenda="De cima para baixo, cada barra soma um fato do banco. O maior corte vem da segunda para a terceira. Os números são os do programa."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="12" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Desenhos que ainda cabem</text><text x="12" y="58" font-size="15" text-anchor="start" fill="#a9b7c6">só o BIAN</text><rect x="12" y="66" width="300" height="18" rx="4" fill="#6aaeff"/><text x="322" y="81" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">203</text><text x="12" y="108" font-size="15" text-anchor="start" fill="#a9b7c6">+ prazo: até 4 chamadas</text><rect x="12" y="116" width="276" height="18" rx="4" fill="#34d399"/><text x="298.355" y="131" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">187</text><text x="12" y="158" font-size="15" text-anchor="start" fill="#a9b7c6">+ conta e posição mudam juntas</text><rect x="12" y="166" width="75" height="18" rx="4" fill="#34d399"/><text x="97.3695" y="181" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">51</text><text x="12" y="208" font-size="15" text-anchor="start" fill="#a9b7c6">+ acesso é de outra equipe</text><rect x="12" y="216" width="21" height="18" rx="4" fill="#34d399"/><text x="42.6897" y="231" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">14</text><text x="12" y="258" font-size="15" text-anchor="start" fill="#a9b7c6">+ a equipe cuida de até 3</text><rect x="12" y="266" width="12" height="18" rx="4" fill="#facc15"/><text x="33.8227" y="281" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">8</text></svg>
```

Duas lições saem daí. A primeira: **a pergunta certa em uma revisão raramente é "o que o padrão diz?"**. É "qual fato nosso corta mais?". A segunda está na última linha. Se alguém exigir que a fraude rode sozinha, sobra **um** desenho, e nele a conta e os pagamentos ficam no mesmo serviço. Pouca gente esperaria isso. A exigência parecia pequena e decidiu o resto.

::: limite O que o funil não prova
O modelo aceita ou recusa, sem meio-termo. "A equipe cuida de até três" é uma opinião com número, e trocá-la por quatro muda o resultado. O prazo supõe chamadas em fila com 25 milissegundos fixos. Em paralelo, a conta é outra. E sobrar um desenho não o torna bom: torna-o o único que respeita o que você escreveu. Se ele parece ruim, desconfie de um dos fatos.
:::

## Uma decisão com três donos, do pedido à folha
A folha corrigida dizia "escolha do banco, com motivo, dono e data". Falta ver a forma inteira. A decisão agora é outra: **onde fica o saldo que a pessoa vê depois de pagar**. Leia a coluna da direita antes da do meio.

| Parte da decisão | O que ficou escrito | De onde veio |
|---|---|---|
| Nomes | `CurrentAccount` e `PositionKeeping`, versão 14.0 | BIAN |
| Consultar o saldo altera algo? | Não | BIAN, guia de 2020, p. 37 |
| "Saldo" quer dizer o quê? | Para a conta: disponível agora. Para a posição: soma dos lançamentos | Conversa com os dois times, 12 de maio |
| Um modelo ou dois? | Um contexto, com duas palavras diferentes para os dois saldos | Os times, depois de três exemplos que davam números distintos |
| O que roda | Um serviço e um banco de dados | Escolha do banco, mostrada em um desenho C4. Motivo: os dois mudam no mesmo ato |
| Quem aprova | Dona da conta corrente; arquitetura consultada | Rito do banco, inspirado no TOGAF |
| Quanto o saldo pode atrasar | Zero para quem acabou de pagar; até 1 minuto no extrato | Escolha do banco. Motivo: 214 ligações em abril perguntando se o Pix saiu |
| Quando rever | Quando a posição precisar de outro ritmo de publicação, ou em 30 de novembro | Escolha do banco |

Os números são inventados. Conte as origens: duas linhas vêm do BIAN, duas de conversa, uma do rito e três são escolhas assinadas. O C4 não aparece como origem: ele mostrou a escolha, e não a fez. A proporção é típica do exercício, e não uma estatística.

A linha mais valiosa é a terceira. O BIAN separa os dois domínios, e a etiqueta do arquivo diria "dois contextos". Os times descobriram que usavam a mesma palavra para coisas diferentes, e que precisavam mudar as duas no mesmo ato. Ficaram com um contexto e duas palavras. Outro banco, com times em cidades diferentes, poderia ficar com dois. Os dois respeitariam o guia.

## A ordem em que se pergunta muda o que se encontra
As quatro referências não têm ordem obrigatória. A ordem que você escolhe, porém, decide quem fala primeiro, e quem fala primeiro costuma fixar o vocabulário.

| Começar por | Você ganha | Você corre o risco de |
|---|---|---|
| BIAN | Lista pronta, comparável com fornecedores e outros bancos | Desenhar um banco genérico |
| Conversa de DDD | O que é próprio da casa aparece cedo | Batizar com nome local algo que o setor já nomeou |
| Desenho do que roda | Os pés no chão: o que existe hoje | Chamar de arquitetura o acaso acumulado |
| Rito de aprovação | Patrocínio e alçada claros | Três meses de documentos sem uma decisão |

O Alameda aprendeu a começar pela **decisão que está travada** e a usar a lente que a destrava. Se a briga é de nome, BIAN. Se duas áreas usam a mesma palavra e discordam, conversa. Se ninguém sabe o que cai junto, desenho. Se todos concordam e nada anda, rito.

O Bank Albilad, da Arábia Saudita, relata um caminho parecido. O banco já usava TOGAF e ArchiMate e concluiu que eles cuidam de método e de notação, sem trazer um mapa de serviços bancários. Ficou com o BIAN para o conteúdo, ao lado dos outros. Em vez de catalogar o banco inteiro, começou por quatro jornadas de alto valor, e escreveu um glossário entre os termos do BIAN e os nomes locais dos produtos, mantendo pequenas as diferenças [@albilad2026, p. 2]. É um relato enviado a um prêmio da própria associação, com números informados pelo banco. Ele mostra que a combinação existe. Não mede se foi melhor que outra.

## Dez dias úteis para usar as quatro sem afogar ninguém
O roteiro abaixo é proposta da aula, para um time de seis pessoas e **uma** decisão. Os tempos são estimativa, e a coluna da direita é a que impede o excesso.

| Dia | Trabalho | Lente | Pare quando |
|---|---|---|---|
| 1 | Escrever a decisão em uma frase e quem será afetado | Nenhuma | Alguém de fora entender a frase |
| 2 | Achar os nomes dos domínios envolvidos, com versão | BIAN | Houver nome para cada responsabilidade, ou "local" |
| 3 e 4 | Duas conversas com exemplos reais, uma palavra difícil por vez | DDD | Três exemplos seguidos não trouxerem surpresa |
| 5 | Desenhar o que roda hoje e as duas alternativas | C4 | Quem mantém disser "é isso" |
| 6 | Levantar os fatos da casa: prazo, queda, equipe, verba | Nenhuma | Cada fato tiver origem |
| 7 | Cruzar fontes e fatos; procurar choque e redundância | A régua desta aula | O campo "juntas" estiver preenchido |
| 8 | Mostrar a quem será afetado, antes de publicar | Nenhuma | As correções de fato entrarem |
| 9 | Decidir, com quem tem alçada | Rito, do TOGAF ou da casa | Houver assinatura |
| 10 | Publicar a folha e marcar a revisão | Rito | A data estiver na agenda de alguém |

Quatro dias não usam lente nenhuma, ou usam só a régua. Isso surpreende quem esperava um método. É o ponto da aula posto em calendário: as referências ajudam nos dias 2 a 5, 9 e 10. Os dias 1, 6 e 8 são seus.

## O que cada um dos quatro entregou em outra casa
O OTP, grupo húngaro com doze bancos, conta uma história em que o limite do BIAN fica visível pelo que ele **fez bem**. Na Sérvia, a equipe mapeou quatro módulos de um sistema de 25 anos. Apareceram 77 domínios, e 23 deles estavam em mais de um módulo [@otp2026, p. 2]. O mapa mostrou o que o banco construía duas vezes.

Agora procure no relato quem decidiu **o que fazer** com os 23. Não foi o mapa. Uma fila de consolidação foi criada, com prioridades. O acordo entre países pediu contatos locais, oito oficinas entre grupos e um roteiro comum de avaliação. A atenção da diretoria veio quando uma nota de aderência entrou na revisão trimestral que libera dinheiro [@otp2026, p. 2]. O grupo nomeia quatro obstáculos e diz que nenhum era técnico.

É a tabela das naturezas em funcionamento. O conteúdo do setor produziu uma **lista**. Transformar lista em mudança exigiu método, gente e orçamento.

# linhas
## Linhas 1 a 4, relidas com a régua
A folha de Ícaro tinha quatro linhas. A primeira passada marcou duas certas e duas erradas. Com a definição de decidir, limitar e calar, cada uma pede um tratamento próprio.

**Linha 1, o nome.** O BIAN decide, com uma condição que faltou: a **versão**. `PaymentRail` existe na 14.0. Na 13.0, o arquivo se chamava `PaymentRailOperations` [@bianrepo]. Sem a versão, a mesma frase é verdadeira para um leitor e falsa para outro.

**Linha 2, a fronteira.** O DDD não decide nada aqui, e a folha o citou como se decidisse. Ele deu o modo de achar. Quem decidiu foi o time, em três conversas. A forma honesta é "decidido pelo time, com perguntas do DDD, notas anexas".

**Linha 3, o prazo.** O guia admite resposta imediata e resposta demorada [@bianguia, p. 37]. Cala por inteiro. A fonte certa é Benedita.

**Linha 4, a fila.** O guia inclui filas em uma lista de recursos a considerar, sem impor nenhum [@bianguia, p. 87]. Este é o caso traiçoeiro: a palavra **está** na página. Quem procurar "queue" vai achar. Citar uma lista de sugestões como se fosse ordem é um erro que a busca por palavra não pega. É preciso ler o verbo da frase.

## Quatro verbos separam a ordem da ideia
A linha 4 ensina uma leitura que serve para qualquer norma. Antes de citar, copie para a folha o **verbo** da fonte, e não o assunto.

| O texto diz | Força | Como citar |
|---|---|---|
| deve, é obrigatório | Decide ou limita | "A norma exige..." |
| recomenda-se | Limita, com saída justificada | "Seguimos a recomendação" ou "saímos dela porque..." |
| pode, considere, por exemplo | Cala | "A ideia veio de...; a escolha é nossa" |
| não trata do assunto | Cala | Não cite |

O guia do BIAN separa os seus próprios níveis. O padrão formal são os domínios e as suas operações; os cenários e os desenhos de tela servem de ilustração e podem ser mudados por quem os usa [@bianguia, p. 26]. Citar um cenário publicado como "o jeito BIAN de abrir conta" é promover um exemplo a norma.

## O que se pode provar sobre juntar referências
As três afirmações seguintes valem para qualquer referência, e não só para estas quatro. Elas usam $D$, $R$ e $q$ da definição.

::: teorema Decisão tomada continua tomada
Se a referência $R$ decide $q$ com a resposta $a$, e $S$ é outra referência tal que $R \cap S$ tem ao menos um desenho, então $R \cap S$ decide $q$ com a mesma resposta $a$.
:::

::: demonstracao
Todo desenho de $R \cap S$ é também um desenho de $R$. Todos os desenhos de $R$ respondem $a$. Logo todos os de $R \cap S$ respondem $a$. Como há ao menos um, $R \cap S$ decide $q$, e a resposta é $a$.
:::

Em palavras: acrescentar uma referência nunca devolve uma liberdade que outra tirou. Quem está preso por uma norma não se solta citando a segunda. Só se solta mudando a primeira ou saindo dela por escrito.

::: teorema Dois silêncios podem somar uma decisão
Existem $D$, $q$, $R$ e $S$ tais que $R$ cala sobre $q$, $S$ cala sobre $q$, e $R \cap S$ decide $q$.
:::

::: demonstracao
Seja $D$ formado por três desenhos: fila, segundo canal e nada. Seja $q$ a pergunta "usa fila?". As respostas possíveis são sim e não. Tome $R$ com fila e segundo canal: nele aparecem sim e não, logo $R$ cala. Tome $S$ com fila e nada: aparecem sim e não, logo $S$ cala. A interseção tem um só desenho, a fila, e nele a resposta é sim. Logo $R \cap S$ decide.
:::

```svg alt="Dois círculos que se cruzam. O da continuidade tem segundo canal e fila; o do orçamento tem fila e nada. Só a fila está nos dois" legenda="Tampe um círculo de cada vez: sobram duas opções. Destampe os dois e olhe o meio."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><circle cx="150" cy="130" r="92" fill="#6aaeff" fill-opacity=".18" stroke="#6aaeff" stroke-width="2.5"/><circle cx="250" cy="130" r="92" fill="#c084fc" fill-opacity=".18" stroke="#c084fc" stroke-width="2.5"/><text x="92" y="26" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">não perder pedido</text><text x="308" y="26" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">não gastar mais</text><text x="104" y="126" font-size="15" text-anchor="middle" fill="#e6edf3">segundo</text><text x="104" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">canal</text><text x="200" y="136" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">fila</text><text x="296" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">nada</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">Cada círculo aceita duas respostas.</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Os dois juntos aceitam uma.</text></svg>
```

É o exemplo de "Preveja", agora com a certeza de que não era um truque. O corolário interessa a quem revisa: conferir as fontes **uma a uma**, como Zuleica fez, é necessário e não é suficiente. É preciso perguntar também o que elas dizem juntas.

::: teorema Respostas opostas não têm acordo por citação
Se $R$ decide $q$ com a resposta $a$, e $S$ decide $q$ com a resposta $b$ diferente de $a$, então nenhum desenho respeita as duas.
:::

::: demonstracao
Suponha que exista um desenho em $R \cap S$. Por estar em $R$, ele responde $a$. Por estar em $S$, responde $b$. Um desenho dá uma só resposta a $q$, e $a \neq b$. Contradição. Logo $R \cap S$ é vazio.
:::

A volta é falsa, e vale saber. Duas referências podem ser incompatíveis sem que nenhuma decida nada sozinha: cada uma limita de um lado, e as sobras não se encontram. Esse choque é o mais difícil de achar, porque nenhuma das duas páginas parece culpada. O exercício 5 pede um exemplo.

::: limite Onde o modelo é mais limpo que a vida
Normas têm frases vagas, e às vezes não há como dizer se um desenho as respeita. O modelo supõe uma resposta clara, sim ou não. Supõe também que $D$ foi bem listado. A melhor saída pode ser um quarto desenho em que ninguém pensou. Se a interseção ficar vazia, antes de brigar pela norma, procure um desenho novo.
:::

## Quais fontes merecem ficar na folha
A folha de Ícaro pecava por citar errado. Existe o defeito oposto, mais elegante: citar **demais**. Uma decisão com sete fontes parece sólida, e o leitor não sabe qual delas segura o peso. Se amanhã uma cair, a decisão cai junto?

::: definicao Justificativa mínima
Um conjunto de fontes é uma justificativa mínima da pergunta $q$ quando, juntas, elas decidem $q$, e quando retirar qualquer uma delas deixa $q$ em aberto.
:::

::: teorema Toda decisão sustentada tem uma justificativa mínima dentro
Se um conjunto finito de fontes decide $q$, algum subconjunto dele é uma justificativa mínima de $q$.
:::

::: demonstracao
Comece com o conjunto inteiro, que decide $q$. Se existe uma fonte cuja retirada ainda deixa $q$ decidida, retire-a e repita. A cada passo o conjunto perde um elemento, e ele é finito, logo o processo para. Quando para, o conjunto ainda decide $q$, e nenhuma retirada preserva a decisão. É a definição de justificativa mínima.
:::

A prova é também uma receita de revisão: tampe uma linha da folha com a mão e pergunte se a decisão continuaria de pé. Se continua, aquela linha é contexto, e não motivo.

O programa faz isso com os seis domínios. Desta vez há uma exigência de segurança mais forte, inventada: acesso e fraude rodam sozinhos, cada um no seu serviço.

```python rodar
from itertools import combinations


def agrupar(itens):
    if not itens:
        return [[]]
    a, *resto = itens
    saida = []
    for d in agrupar(resto):
        saida.append([{a}, *d])
        for i, g in enumerate(d):
            saida.append([*d[:i], {a, *g}, *d[i + 1 :]])
    return saida


D = agrupar("acesso conta pedido fraude posição trilho".split())
fontes = {
    "BIAN": lambda d: True,
    "prazo": lambda d: len(d) <= 4,
    "transação": lambda d: any({"conta", "posição"} <= g for g in d),
    "segurança": lambda d: {"acesso"} in d and {"fraude"} in d,
    "equipe": lambda d: len(d) <= 3,
}


def respostas(nomes, pergunta):
    ficam = [d for d in D if all(fontes[n](d) for n in nomes)]
    return {pergunta(d) for d in ficam}


def minimas(pergunta):
    achadas = []
    for tamanho in range(len(fontes) + 1):
        for c in combinations(fontes, tamanho):
            maior = any(set(m) <= set(c) for m in achadas)
            if not maior and len(respostas(c, pergunta)) == 1:
                achadas.append(c)
    return achadas


perguntas = {
    "quantos serviços?": len,
    "conta mora com pedido?": lambda d: any({"conta", "pedido"} <= g for g in d),
    "fraude mora com acesso?": lambda d: any({"fraude", "acesso"} <= g for g in d),
}
for nome, q in perguntas.items():
    todas = sorted(respostas(fontes, q))
    print(nome, "resposta com tudo:", todas)
    for m in minimas(q):
        print("   precisa citar:", " + ".join(m) or "nada")
```

O resultado incomoda, e é o que se quer. Para "conta mora com pedido?", o motivo verdadeiro é a segurança somada ao tamanho da equipe. A folha teria citado o BIAN, porque o assunto é domínio, e a transação, porque ela fala de conta. Nenhum dos dois aparece na lista. O BIAN não aparece em lista nenhuma: ele deu os nomes com que a pergunta foi feita, o que é valioso, e não segurou resposta alguma.

Pode haver mais de uma justificativa mínima para a mesma resposta. É boa notícia: a decisão tem dois apoios independentes, e perder um não a derruba.

## A linha da fraude: quando a etiqueta do arquivo é citada como fronteira
Imagine que a folha volte com uma linha nova: "Fronteira: `FraudEvaluation` é um contexto separado. Fonte: arquivo DDD do BIAN 14.0, linha da descrição". Zuleica abre o arquivo, e **está lá**. A regra "vou achar isso?" aprova.

É aqui que a régua desta aula trabalha mais do que a da primeira passada. Três perguntas desmontam a citação sem ofender quem a trouxe.

1. **A fonte podia saber?** A definição de contexto fala dos seus times e das suas bases de código. A associação não os conhece.
2. **A etiqueta separa este item dos outros?** Não: os 258 têm a mesma.
3. **Que desenho ela risca?** Nenhum. O guia diz que um aplicativo costuma juntar vários domínios [@bianguia, p. 85]. Fraude junto do pedido continua respeitando o BIAN.

A conclusão não é "ignore o arquivo". A anotação é uma hipótese de graça: ela sugere começar a conversa supondo dois modelos. Escreva assim: "hipótese inicial tirada do arquivo; confirmada, ou não, na conversa de tal dia".

## O que separa e o que junta, quando a referência já calou
Se o BIAN deixa 203 desenhos, com que critérios se escolhe? Neal Ford e colegas organizam a resposta em duas listas. Há seis motivos para **separar**: funções sem relação, partes que mudam em ritmos diferentes, partes que crescem em ritmos diferentes, falhas que não podem se espalhar, segurança mais rígida em uma parte e expansão prevista. E há quatro para **juntar**: transação única, conversa constante entre as partes, código comum e dados que não se separam. O erro frequente, dizem, é olhar só a primeira lista [@fordhardparts2021, p. 187, 188 e 197].

Aplique ao par conta e posição do Alameda. Motivo para separar: a posição cresce mais, no fim do mês. Motivo para juntar: as duas mudam no mesmo ato. A folha pesou a transação acima do crescimento e disse isso. Outro banco pode pesar ao contrário e ter razão.

Repare no que a lista não contém: "são domínios diferentes no catálogo". O motivo "funções sem relação" chega perto, e pergunta pelo que o **seu** serviço faz.

```svg alt="Balança com dois pratos. O de juntar, com a mudança no mesmo ato, está mais baixo; o de separar, com o crescimento diferente, está mais alto. Fora da balança, tracejado: são dois domínios" legenda="O prato mais baixo pesou mais nesta casa. Embaixo, tracejado, o argumento que costuma ser usado e que não entra na conta."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Conta e posição: junto ou separado?</text><path d="M200 48V196M150 200H250" stroke="#a9b7c6" stroke-width="4"/><path d="M70 86L330 64" stroke="#a9b7c6" stroke-width="4"/><path d="M70 86V108M330 64V86" stroke="#a9b7c6" stroke-width="2.5"/><rect x="8" y="108" width="150" height="74" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="83" y="130" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">juntar</text><text x="83" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">mudam no</text><text x="83" y="170" font-size="15" text-anchor="middle" fill="#a9b7c6">mesmo ato</text><rect x="242" y="86" width="150" height="74" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="317" y="108" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">separar</text><text x="317" y="128" font-size="15" text-anchor="middle" fill="#a9b7c6">crescem em</text><text x="317" y="148" font-size="15" text-anchor="middle" fill="#a9b7c6">ritmos diferentes</text><text x="83" y="204" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">pesou mais</text><text x="317" y="182" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">pesou menos</text><rect x="60" y="222" width="280" height="36" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="7 5"/><text x="200" y="245" font-size="15" text-anchor="middle" fill="#a9b7c6">“são dois domínios”: não pesa</text></svg>
```

## Uma citação completa cabe em uma linha
Cada referência envelhece de um jeito, e a citação precisa dizer de qual retrato fala.

| Referência | O que muda | Como citar |
|---|---|---|
| BIAN | Uma versão por ano; nomes e operações mudam | "BIAN 14.0, família de arquivos tal, `PaymentRail`" |
| Guia do BIAN | Lemos a edição de 2020; versões novas podem existir | "Guia de APIs semânticas 8.1, p. 37" |
| TOGAF | Edições, com partes que mudam de lugar | "TOGAF, 10ª edição, introdução, seção 3.15" |
| DDD | O livro e a referência de 2015 são estáveis; a **sua** fronteira muda | "Conversa de 12 de maio, notas anexas" |
| C4 | É um site, sem número de versão visível na página que lemos | "c4model.com, lido em 30/12/2026" |

A linha do DDD é diferente de propósito. O que se cita ali não é o autor do método. É a conversa em que o time decidiu. Citar Evans como fonte da sua fronteira é como citar a gramática como fonte do que você disse.

## A linha que falta: quem assina quando ninguém decide
Toda pergunta em que as referências calam tem de cair em alguém. Sem isso, ela cai em quem escreve o código às seis da tarde de sexta.

| Pergunta calada | Quem costuma ter o dado | Quem assina |
|---|---|---|
| Quanto tempo a pessoa espera? | Atendimento e produto | Dona do produto |
| O que acontece se cair? | Operação e risco | Quem responde pela continuidade |
| Junto ou separado? | Times que mantêm | Arquitetura da solução, com os times |
| Em que tecnologia? | Engenharia | Engenharia, dentro do que a casa já opera |
| Quem pode ver o dado? | Privacidade e segurança | Quem a norma ou a política aponta |

A tabela é proposta da aula. As alçadas de verdade são assunto de [aula:alcada]. O ponto é outro: **o silêncio de uma referência é uma pergunta com destinatário**. A folha do Alameda ganhou uma coluna para ele.

# quebre
## "Um serviço por caixinha" tem defensores, e eles merecem ser lidos
O time do Alameda copiou o mapa e estourou o prazo. Seria cômodo tratar isso como descuido de iniciante. Há quem defenda a regra "uma caixa do modelo, um microsserviço" com argumento e com protótipo.

Fabiana Caravieri, em dissertação na Unesp, propôs automatizar processos de negócio com **um microsserviço para cada atividade** do modelo. A razão é a correspondência: quando a área muda uma atividade, sabe-se qual programa mudar. Ela construiu um serviço extra de controle, com memória temporária para evitar custo e congestionamento de rede, e aplicou a sistemática a três casos práticos [@caravieri2019, p. 72, 112 e 113]. O caminho funcionou nos casos dela. E repare no serviço extra: ele é o preço da correspondência, pago à vista.

Do outro lado, Philip Warfvinge estudou uma grande empresa farmacêutica, com 8 entrevistas e dados de 110 repositórios. As pessoas percebiam mais trabalho quando os serviços eram mais finos: publicar e combinar com outros times. Contavam também que, em serviços com requisitos que mudam depressa, adiavam a divisão de propósito, porque separar dá trabalho [@warfvinge2024, p. 8, 11 e 33]. É uma empresa só, e percepção não é cronômetro.

Famke Driessen tentou medir. Em três projetos, comparou seis métricas com o julgamento de quem fez as mudanças. A que melhor apontou serviços a **juntar** foi simples: quais deles mudam no mesmo pacote de alterações. Em sistemas com poucos serviços, as métricas ficaram menos confiáveis [@driessen2023].

Os três trabalhos discordam menos do que parece. Eles respondem a perguntas diferentes: dá para fazer, quanto custa conviver, como saber depois. Nenhum usou o BIAN. E nenhum autoriza "o mapa separa assim, logo separo assim".

O que a pesquisa sabe em conjunto é pouco. Fredy Vera-Rivera e colegas partiram de 326 artigos sobre tamanho de microsserviço e ficaram com 29. Quase metade validou a proposta em casos inventados. As propriedades medidas foram sobretudo de execução, como desempenho; manutenção apareceu menos. A conclusão deles usa a imagem do Velho Oeste: não há definição comum nem comparação entre métodos [@verarivera2021]. A busca é de julho de 2020 e envelheceu. Quem cita "a literatura recomenda" para o tamanho de um serviço precisa dizer qual dos 29.

## Combinar é a regra, e ainda não sabemos se ajuda
Paolo Tell e colegas analisaram uma pesquisa internacional sobre métodos de desenvolvimento, com 1.467 respostas. Entre as 845 que marcaram os métodos usados, 792 marcaram mais de um. São 94%. O uso combinado não mostrou relação com o tamanho da empresa nem com o setor [@tell2019, p. 5]. Combinar, portanto, não é sinal de confusão nem de sofisticação. É o normal.

Três cuidados. A pesquisa é sobre métodos de desenvolvimento, como Scrum e Kanban, e não sobre BIAN e TOGAF. A amostra é de conveniência, e as autorias avisam [@tell2019, p. 9]. E ela mede **uso**, sem dizer se quem combina entrega melhor.

No Brasil, Rodrigo Espindola juntou as duas perguntas em uma pesquisa com organizações sobre nove instrumentos de qualidade, entre eles COBIT, ITIL e CMMI. Achou companhia: entre quem estava implantando ITIL, 28,3% implantavam COBIT; entre quem não pretendia adotar ITIL, 5,3% [@espindola2011, p. 233]. Quando foi ver se um instrumento vinha com menos problemas de gestão, a resposta ficou fraca. Para o caso do PNQ, um dos nove, os dados não permitiram afirmar associação com menos falta de visão integrada [@espindola2011, p. 236]. Referências andam juntas. Isso mostra moda, exigência de cliente ou utilidade, e o número não separa as três.

A tese dele nasceu de outro incômodo, que serve bem a esta aula: cada padrão é escrito por um grupo diferente, sem que combinar com os outros seja prioridade. Daí vocabulários, níveis de abstração e granularidades que não encaixam [@espindola2011, p. 28]. O encaixe não vem de fábrica. Alguém paga por ele em cada organização.

## Quando cada regra está certa e o conjunto faz mal
O melhor estudo que encontramos sobre somar referências não é de arquitetura. É de medicina, onde o problema tem corpo.

Siobhan Dumbreck e colegas pegaram 12 diretrizes clínicas nacionais do Reino Unido, cada uma boa no seu assunto, e perguntaram: o que acontece com quem tem duas doenças e segue as duas? Partindo só da diretriz de diabetes tipo 2, encontraram 133 interações potencialmente sérias entre os remédios recomendados por ela e os recomendados pelas outras. Com a de insuficiência cardíaca, foram 111. Com a de depressão, 89. Poucas estavam sinaladas nas próprias diretrizes [@dumbreck2015].

Dez anos antes, Cynthia Boyd e colegas tinham feito o mesmo exercício com uma paciente hipotética de 79 anos e cinco doenças comuns. A maioria das diretrizes não dizia como adaptar a recomendação a quem tem várias doenças [@boyd2005]. Lemos só o resumo.

Três coisas atravessam para a nossa aula, e uma não. Atravessa a **origem do choque**: cada documento é escrito por um grupo que olha uma coisa de cada vez. Atravessa o **lugar do choque**: ele aparece na pessoa que recebe tudo junto, e nunca no comitê que escreveu uma parte. Atravessa o **remédio** que Dumbreck sugere: quem escreve deveria olhar as combinações mais frequentes. Não atravessa o tamanho. São interações *potenciais*, contadas em documentos, e não danos medidos. Nada disso diz quantos choques há entre as normas do seu banco.

Quem recebe tudo junto, em um banco, é o time de seis pessoas que entrega a cada quinze dias. Ele segue a norma de segurança, a de continuidade, a de dados, a de compras e o mapa do BIAN. Cada dono de norma aprova a sua parte. O campo "o que elas dizem juntas" existe para que alguém olhe o paciente.

## Ler um prêmio como quem lê um currículo
Em 2026, o BIAN publicou estudos de caso saídos de um prêmio da própria associação. São a melhor fonte aberta que achamos sobre uso recente, e têm um filtro óbvio: ninguém inscreve o projeto que largou. Leia três frases com lápis.

**"A taxa de reúso subiu de 15% para 20%."** É do Bank Albilad, com a palavra "aproximadamente" no próprio texto [@albilad2026, p. 3]. São cinco pontos, em um programa que juntou BIAN, treinamento, testes automáticos e revisão no ponto de publicação. Quanto é do BIAN? O relato não separa.

**"Cerca de 30% menos esforço de integração."** É da Keppri, em um piloto para três países. A associação teve a honestidade de anotar: linha de base e método não foram informados, e ninguém mediu de fora [@keppri2026, p. 3]. Um número sem base não é pequeno nem grande.

**"Um sprint mais lento poupou meses."** Também é da Keppri, e é a parte mais útil. As APIs antigas não tinham a granularidade do BIAN. Em vez de torcer o modelo ou reescrever o sistema, a equipe pôs uma fachada de significado na frente do que existia [@keppri2026, p. 2]. A decisão de **onde** pôr a fachada não estava no BIAN. Estava na conversa com quem mantinha os sistemas antigos. O padrão disso é de [aula:acl].

O Standard Bank, da África do Sul, acrescenta um limite de assunto. Pela avaliação do próprio banco, o BIAN cobria perto de 80% das capacidades de seguros de que ele precisava, e não trazia produtos de seguro formais. Em vez de inventar em casa, o banco pediu a extensão e assumiu o trabalho [@stdbank2026, p. 1 e 2]. A versão 14.0 acrescentou três domínios da área [@bianland]. É uma quinta resposta para o silêncio de uma referência, além de decidir em casa: **ajudar a preenchê-la**. Custa anos, e serve para quem tem tamanho.

## A fonte errada que mantinha a paz
A folha do pagamento foi corrigida na primeira passada. Ícaro trocou "BIAN" por "escolha do banco" e escreveu o motivo: "se o canal externo parar, os pedidos ficam guardados". Dois dias depois, ele procura Zuleica no corredor.

**Ícaro:** "Preciso te contar uma coisa. Eu sabia que não estava no BIAN."

**Zuleica:** "Então por que escreveu?"

**Ícaro:** "Porque o motivo de verdade é que o canal caiu onze vezes no trimestre. Quem cuida do canal é a equipe do Celso. Quando pus isso no rascunho, ele me ligou. A auditoria lê as folhas. 'BIAN' era a única fonte que não machucava ninguém."

A cena é composta e fictícia, e o número é inventado. Ela muda o problema de lugar. A citação errada não era ignorância. Era um **acordo de paz**, feito sem que ninguém o chamasse assim.

Celso, quando Zuleica o ouve, também tem um lado. O contrato do canal foi renovado pelo plano mais barato, com atendimento só em horário comercial. Ele avisou por escrito. Quem escolheu foi o comitê de custos. As onze quedas aparecem no relatório dele, com o nome dele, e a escolha do plano não aparece em lugar nenhum. "Escreve lá que o canal cai, e em seis meses eu sou o gerente do canal que cai."

Zuleica quer a folha verdadeira, porque é o trabalho dela, e porque já viu a consequência: no ano anterior, alguém retirou uma proteção de outro sistema por achar que ela só existia "para seguir o padrão". Ninguém aqui está de má-fé. Ícaro protege um colega e a entrega. Celso se protege de levar sozinho uma decisão dos outros. Zuleica protege quem vai ler a folha em 2029.

**O que a pesquisa diz, dos dois lados.** Eric Eisenberg argumentou, em 1984, que a clareza total não é sempre a melhor medida de uma boa comunicação dentro das organizações. A ambiguidade usada de propósito permite que pessoas com objetivos diferentes trabalhem sob a mesma frase, e facilita mudanças. O mesmo texto diz o preço: ela também **preserva posições privilegiadas** [@eisenberg1984]. Lemos só o resumo. "BIAN" fez as duas coisas: deixou a fila ser construída e escondeu do comitê de custos o efeito da economia dele.

John Meyer e Brian Rowan descreveram, em 1977, organizações que adotam estruturas pela legitimidade que elas dão. As estruturas se soltam do trabalho de todo dia, e no lugar da inspeção fica a confiança de que tudo vai bem [@meyer1977]. Também aqui lemos o resumo. A passagem para uma folha de decisão é nossa, e cabe: um padrão respeitado é a legitimidade mais barata da sala.

**As saídas que Zuleica considerou**, cada uma com o seu preço:

Deixar "BIAN" protege Celso hoje. A folha continua falsa, e a fila pode ser retirada por alguém que a ache decorativa.

Escrever "escolha do banco", sem motivo, é verdade e não ensina nada. Serve por uma semana, com data. Vira esconderijo se ficar.

Escrever "o canal do Celso cai" é verdade e é injusto, porque a frase aponta a última pessoa da corrente.

Ela escolhe uma quarta. O motivo entra como **fato com origem e com a decisão que o antecede**: "O canal externo ficou indisponível onze vezes no trimestre (registro de incidentes). O plano contratado não prevê atendimento fora do horário comercial (decisão do comitê de custos, 8 de fevereiro). Por isso o pedido precisa sobreviver à queda." Celso lê a frase **um dia antes** de ela ser publicada, pode corrigir o fato e não pode apagá-lo.

O preço existe. O comitê de custos fica incomodado e pergunta por que uma folha técnica cita uma ata. A folha sai com uma semana de atraso. Celso aceita e não agradece: o relatório de quedas continua com o nome dele. E Ícaro precisa dizer, na revisão, "eu pus uma fonte que eu sabia errada". Zuleica combina com ele que a frase será dele, dita antes de alguém perguntar.

Se a folha tratasse de uma fraqueza de segurança, a resposta seria outra: o detalhe vai para o registro restrito, e a folha aponta para ele. Se Celso estivesse sofrendo retaliação, o assunto sairia da folha e iria para o canal próprio da casa.

**Um degrau acima.** Quem dirige as áreas leria outra coisa. O mesmo documento serve para aprender e para cobrar, e as pessoas perceberam. Por isso a verdade ficou cara e o nome do padrão ficou barato. Enquanto a auditoria ler as folhas procurando nomes, outras dirão "BIAN". O conserto que só a direção pode fazer é separar as duas leituras e registrar as decisões **dela** com o mesmo rigor: a folha do canal deveria ter nascido no comitê de custos.

## O mesmo mapa, lido de quatro jeitos, pode funcionar
Até aqui a ambiguidade apareceu como problema. Falta a defesa. Susan Leigh Star e James Griesemer estudaram um museu de zoologia do começo do século XX, onde cientistas, colecionadores amadores e administradores trabalhavam juntos sem concordar sobre o sentido do trabalho. Parte da explicação está no que chamaram de **objetos de fronteira**: coisas flexíveis o bastante para cada grupo usar do seu jeito e firmes o bastante para manter a mesma identidade entre todos [@star1989]. Lemos o resumo.

O mapa do BIAN na parede pode ser isso. Compras lê uma lista para comparar fornecedores. Engenharia lê responsabilidades. A diretoria lê investimento. Ninguém precisa da mesma leitura para apontar a mesma caixa.

Então onde está o limite? Na passagem de **apontar** para **decidir**. Enquanto o mapa serve para que todos falem da mesma caixa, a folga ajuda. Quando alguém usa a caixa para concluir quem perde a equipe, que serviço será desligado ou que prazo vale, a folga vira armadilha, porque cada um assinou uma coisa diferente. A regra prática da aula: para conversar, o nome serve; para decidir, o nome vem com o verbo, a página e a assinatura.

## Quando a folha vira carimbo
A folha de quatro partes resolve um problema e pode criar outro. Três sinais de que morreu:

- **Todas as linhas têm fonte e nenhuma tem dúvida.** Uma folha viva traz ao menos uma "hipótese, conferir até".
- **O motivo é igual em folhas diferentes.** "Escalabilidade" em doze serviços é o novo "BIAN".
- **Ninguém foi à fonte.** Sorteie uma linha por mês e abra a página na frente de todos. Se a fonte cala, corrija sem procurar culpado.

## Quem paga quando a referência fala no lugar das pessoas
**Quem não lê inglês nem conhece o modelo.** "Está no BIAN" encerra a conversa para quem atende o balcão. Benedita tinha a resposta desde o começo e ninguém perguntou a ela, porque havia uma citação no lugar da pergunta.

**Quem discorda com razão.** Contra uma pessoa se argumenta. Contra "o padrão do setor" se passa por teimoso. A citação vazia gasta a reputação de quem pergunta.

**Quem chega depois.** Herda uma regra sem autor e não sabe se pode mudá-la.

## Quando não usar as quatro
- **Uma equipe, um sistema, nenhum fornecedor.** Um desenho do que roda e três linhas de motivo bastam para começar.
- **A lei já respondeu.** A norma é a fonte, e nenhuma das quatro a substitui.
- **A decisão se desfaz em uma tarde.** O registro custa mais do que o erro.
- **A reunião quer um juiz.** Se duas áreas pedem que "o BIAN decida" de quem é a fraude, o problema é de alçada. Leve-o a quem a tem.

# agora
## A folha que diz quem respondeu, preenchida
Este é o modelo do Alameda depois da conversa com Celso. O caso é fictício. Use-o em uma decisão que esteja travada agora, e não em todas.

| Campo | Exemplo preenchido |
|---|---|
| Decisão, em uma frase | O pedido de pagamento entra em uma fila antes de ir ao canal externo |
| O que cada referência diz, com o verbo | BIAN, guia de 2020, p. 87: filas **a considerar**. Não exige |
| O que elas dizem juntas | Continuidade ("não se perde") mais orçamento ("sem segundo canal") só deixam a fila |
| Fatos nossos, com origem | Onze quedas no trimestre, registro de incidentes |
| Decisão que veio antes desta | Plano sem atendimento noturno, comitê de custos, 8 de fevereiro |
| Alternativa recusada e motivo | Segundo canal: resolveria melhor, sem verba neste ano |
| Quem assina e quem foi ouvido | Dona de pagamentos assina; operação leu um dia antes |
| O que faria rever | Verba para o segundo canal, ou três meses sem queda |

O campo que mais rende é o terceiro. Ele obriga a cruzar as fontes, e não só a conferi-las.

## A pergunta de dois minutos para qualquer citação
Quando alguém disser "o padrão manda", faça três perguntas, nesta ordem e com curiosidade verdadeira:

1. "Você me mostra a página?" Leiam juntos. Copie o verbo.
2. "Que desenho ela nos proíbe?" Se nenhum, a fonte calou.
3. "O que nos fez querer isso antes de achar a página?" Aqui costuma estar o motivo.

A terceira pergunta pode tocar em um acordo de paz. Se a pessoa hesitar, pare e procure-a depois, em particular.

## Exercícios
::: exercicio 1. Decide, limita ou cala?
Classifique, com a definição da aula. O conjunto em estudo são os desenhos de uma tela de saldo. (a) O guia do BIAN sobre se consultar pode alterar o registro. (b) O guia do BIAN sobre quantos milissegundos a consulta pode levar. (c) Uma norma interna que diz "dado de cliente só em região aprovada", com três regiões aprovadas, sobre a região. (d) A etiqueta de contexto em `CurrentAccount` sobre quantos serviços construir.
:::

::: solucao
(a) Decide: a resposta é não, em todo desenho que respeita o guia. (b) Cala: qualquer tempo aparece entre os desenhos que o respeitam. (c) Limita: risca as regiões não aprovadas e deixa três. Se só uma fosse aprovada, decidiria. (d) Cala: um aplicativo pode juntar vários domínios, e a etiqueta não risca nenhum agrupamento.

Quem respondeu "limita" em (d) pode ter pensado que um domínio não deve ser partido. É um bom ponto. Ele limita o que fica **dentro** de um serviço, e não a quantidade.
:::

::: exercicio 2. Refaça o funil
No programa do funil, a equipe cresce e passa a cuidar de até quatro serviços. O prazo e os outros fatos continuam. Sem rodar, responda: o número de desenhos aumenta ou diminui? Qual fato deixa de cortar? Depois confira na saída já mostrada.
:::

::: solucao
Aumenta. O fato "até quatro serviços" não corta mais nada, porque o prazo já impunha até quatro. O total fica onde estava antes desse corte: 14 desenhos, a linha do acesso.

A lição está na redundância. Dois fatos podem dizer a mesma coisa com palavras diferentes, e a folha parece mais fundamentada do que é. Quando o prazo mudar, porém, o fato da equipe volta a trabalhar. Por isso os dois ficam registrados.
:::

::: exercicio 3. Ache o verbo
Uma colega escreve: "Usaremos máquina de estados, como determina o BIAN". Você abre o guia e encontra a máquina de estados em uma lista de abordagens a considerar, na página 87. Reescreva a frase da colega. Depois diga em que caso a frase original estaria certa.
:::

::: solucao
"Usaremos máquina de estados para o ciclo de vida do pedido. O guia do BIAN a sugere entre várias abordagens; escolhemos por causa dos dois erros de estado de março, e a dona é a equipe de pagamentos."

A original estaria certa se **outra** norma do banco dissesse que toda sugestão da página 87 é obrigatória. Então a fonte seria essa norma, e não o BIAN. Uma organização pode transformar em regra o que o setor sugere. Precisa dizer que o fez.
:::

::: exercicio 4. A carta para quem foi protegido
Escreva a mensagem de Ícaro para Celso, em até 90 palavras, antes de a folha ser corrigida. Ela precisa dizer que a fonte vai mudar, qual frase vai entrar, o que Celso pode corrigir e até quando.
:::

::: solucao
Uma resposta possível: "Celso, na folha da fila eu escrevi 'BIAN' como motivo, e não é verdade. Vou corrigir na quinta e dizer na revisão que o erro foi meu. A frase nova está abaixo: cita as onze quedas e também a decisão do plano, de 8 de fevereiro, para ninguém ler isso como falha da sua equipe. Se algum número estiver errado ou faltar contexto, me diga até quarta às 17h. O fato fica; a forma eu ajusto com você. Prefere que eu te ligue?"

**Correção, de 0 a 5.** Um ponto para cada item: assume o erro sem explicar demais; mostra a frase exata; diz o que pode e o que não pode mudar; dá prazo; cita a decisão anterior, para que a culpa não caia na última pessoa. Tire um ponto se a mensagem pedir desculpas em nome de outra pessoa ou prometer que ninguém vai perguntar.
:::

::: exercicio 5. O choque sem culpado
Dê um exemplo de duas referências que não admitem nenhum desenho em comum e em que **nenhuma** decide sozinha a pergunta "quantos serviços?". Depois explique por que esse choque demora mais a ser achado do que duas respostas opostas.
:::

::: solucao
Tome desenhos com 1, 2, 3 ou 4 serviços. A regra de operação diz "no máximo dois". A regra de segurança diz "no mínimo três, para separar acesso, conta e pagamento". A primeira deixa 1 e 2. A segunda deixa 3 e 4. Nenhuma decide, porque cada uma admite duas respostas. A interseção é vazia.

Demora mais porque cada dono de regra tem razão em dizer "eu não estou impondo um número". Duas respostas opostas ficam visíveis em uma linha da folha. Limites que não se encontram só aparecem quando alguém põe as duas regras lado a lado. Se a sua folha tem um campo "o que dizem juntas", é ali que isso aparece.
:::

::: exercicio 6. Prove e limite
Prove que, se $R$ cala sobre $q$, então toda referência $S$ que contém $R$, isto é, que admite ao menos os mesmos desenhos, também cala. Diga o que isso significa para quem quer trocar um padrão rígido por outro mais frouxo.
:::

::: solucao
Seja $a$ uma resposta que aparece em $D$. Como $R$ cala, existe um desenho de $R$ que responde $a$. Esse desenho também está em $S$, porque $S$ contém $R$. Logo $a$ aparece em $S$. Isso vale para toda resposta $a$, portanto $S$ cala.

Em palavras: se o padrão mais rígido já não respondia, o mais frouxo não vai responder. Quem está insatisfeito com o silêncio do BIAN sobre desempenho não resolve o problema adotando um documento ainda mais geral. Precisa de um mais específico, ou de uma decisão própria.
:::

::: exercicio 7. Tampe uma linha com a mão
Uma folha diz: "O extrato roda separado da conta. Motivos: (1) são domínios diferentes no BIAN; (2) o extrato recebe vinte vezes mais consultas e já derrubou a conta duas vezes; (3) arquitetura moderna recomenda serviços pequenos; (4) o time do extrato publica toda semana, e o da conta, todo mês". Ache uma justificativa mínima e diga o que fazer com as outras linhas.
:::

::: solucao
Tampe a linha 1: a decisão continua. Tampe a 3: continua. Tampe a 2 e deixe só a 4: ainda há um motivo de separação, o ritmo diferente. Tampe a 4 e deixe só a 2: também há, a falha que se espalha. Então (2) sozinha e (4) sozinha são duas justificativas mínimas, **se** a organização aceita qualquer uma das duas como suficiente. É preciso perguntar.

A linha 1 vira contexto: "nomes do BIAN 14.0". A linha 3 sai. Ela não cita fonte e serviria a qualquer decisão. E a linha 2 merece o número exato e a data das duas quedas, porque é ela que alguém vai contestar.
:::

## Um caso de qualificação
::: exercicio 8. Três pareceres sobre a fraude
O Banco Alameda comprou a Cooperativa Ipê. Os dois têm avaliação de fraude. O comitê quer saber, em duas semanas, se haverá um serviço ou dois. Chegam três pareceres. Todos os fatos são inventados.

**Parecer A, da consultoria:** "O BIAN tem um só domínio `FraudEvaluation`. Logo, um serviço." Anexa o arquivo DDD da versão 14.0.

**Parecer B, da Ipê:** "Somos outro contexto. No crédito rural, 'operação suspeita' inclui safra e estação do ano." Anexa 40 casos, dos quais 12 seriam avaliados de outro modo pela regra do Alameda.

**Parecer C, da operação:** "Um serviço a menos economiza 90 mil reais por ano." A nota de rodapé diz que o cálculo supõe a mesma equipe nos dois casos.

**Outros dados.** O tempo de resposta do serviço do Alameda sobe no fim do mês. A Ipê tem três pessoas de fraude; duas podem sair se "perderem" o serviço. O diretor que patrocinou a compra prometeu "uma plataforma só". A privacidade ainda não opinou sobre juntar os dados.

Escreva uma recomendação de até uma página. Diga o que cada parecer decide, limita ou cala; o que você recomenda; o que falta; e como tratar a promessa do diretor.
:::

::: solucao
Não há resposta única. Uma defensável:

**O que cada parecer faz.** O A cala. O domínio único diz que a responsabilidade é uma por instalação do modelo, e o próprio guia prevê repetir um domínio em partes da organização, com um centro ou com consolidação [@bianguia, p. 84 e 85]. O B limita: 12 de 40 casos mostram dois modelos, se a amostra não foi escolhida para isso. Pergunte como os 40 foram sorteados. O C cala sobre o significado e traz um número que depende de uma suposição escondida.

**Recomendação.** Duas regras de avaliação, com uma entrada comum e um registro comum. Se rodam em um serviço ou dois, decide-se depois de medir o fim do mês e de ouvir a privacidade. O nome dos dois é o mesmo no BIAN, e isso não é contradição.

**O que falta.** Uma amostra sorteada de casos dos dois lados, avaliada pelas duas regras. A conta do C refeita com a perda de duas pessoas. A posição da privacidade antes de qualquer cópia.

**A promessa.** "Uma plataforma só" pode ser cumprida com uma entrada e um registro. Diga isso ao diretor **antes** do comitê, com a frase que ele poderá usar, e com o que ela não quer dizer. Não o deixe descobrir em público.

**As três pessoas da Ipê.** Elas detêm o conhecimento que o parecer B mostrou. A recomendação precisa dizer quem cuida da regra rural, e com que alçada.

**Critérios de correção.** Separar o que cada fonte decide do que ela cala (3 pontos); usar os 12 em 40 com cuidado de amostra (2); tratar gente e conhecimento como parte do desenho (2); achar a suposição do C (1); cuidar da promessa sem mentir (1); dizer o que mudaria a decisão (1). Perde ponto quem decide por citação, a favor ou contra.
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Nas folhas de decisão de uma organização, quantas citações de padrão são sustentadas pela página citada?

**Método.** Sorteie 40 citações de folhas dos últimos dois anos. Duas pessoas, sem conversar, abrem a fonte e classificam: decide, limita, cala, não encontrada. Calcule a concordância. Discuta as divergências e registre o motivo.

**O que esperar.** Mais "cala" do que "não encontrada". A palavra costuma estar na página, com outro verbo.

**Ameaças.** Folhas arquivadas são as mais cuidadas. Quem classifica pode ter escrito algumas. E a versão da fonte pode ter mudado: use a da época.

**Cuidados.** Não publique autoria. O objetivo é melhorar a folha. Se o resultado virar nota de pessoa, na próxima vez as fontes serão mais vagas.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Grau | Por quê |
|---|---|---|
| O guia de 2020 não fixa protocolo, tempo, formato nem desempenho | Firme | Está escrito, com página |
| Os 258 arquivos da família DDD chamam o domínio de contexto | Firme para a 14.0 | Contagem que qualquer pessoa repete |
| Acrescentar uma referência não devolve liberdade; dois silêncios podem decidir | Provado | Segue da definição |
| Usar vários métodos juntos é a prática comum | Boa evidência, em outro assunto | 1.467 respostas sobre desenvolvimento |
| Regras boas uma a uma podem se chocar juntas | Provado como possibilidade; medido em medicina | Teorema da aula e 12 diretrizes clínicas |
| Serviço mais fino dá mais trabalho às equipes | Indício | Um estudo de caso e três projetos |
| Combinar BIAN, DDD, C4 e TOGAF melhora o resultado | Aposta | Só achamos relatos de quem fez |

**Até onde lemos.** Das 27 obras do texto longo, 4 foram lidas só no resumo: Boyd, Eisenberg, Meyer com Rowan e Star com Griesemer. Das outras lemos partes, ditas na nota de cada uma. O arquivo do BIAN foi lido por programa, e poucos deles por inteiro, com os olhos.

## O BIAN deveria decidir mais?
**A favor.** Cada banco responde sozinho às mesmas perguntas, e as respostas não combinam. Um padrão que fixasse formatos, erros e tempos daria a troca de fornecedor que todos querem.

**Contra.** O próprio guia descreve o dilema: se a especificação é geral demais, o significado fica ambíguo; se é detalhada demais, impõe limites que alguns fornecedores não conseguem cumprir [@bianguia, p. 75 e 76]. E um padrão que decide desempenho decide também quem tem dinheiro para segui-lo.

**Onde cada lado tem razão.** Entre instituições, quando existe uma autoridade, decidir mais funciona. O Open Finance brasileiro fixa o que o BIAN deixa em aberto, e a comparação está em [aula:bianapi]. Dentro de um banco, o silêncio é espaço para a estratégia. A pergunta útil é **quem deveria preencher este silêncio**, e nem sempre é a associação.

## Uma máquina que cita o padrão com confiança
Assistentes de linguagem escrevem "segundo o BIAN" com a mesma fluência com que escrevem o resto. Duas razões pedem cuidado especial aqui. O nome do domínio costuma existir, e isso dá crédito ao que vem depois. E o arquivo agora traz etiquetas de DDD, que a máquina pode repetir como se fossem a sua fronteira.

O remédio é o mesmo de Zuleica: a página, o verbo, o desenho proibido. Peça à máquina as três coisas. Depois abra a página você. Este conselho é da aula, e não o testamos com medida.

## Problemas em aberto
::: aberto Quanto uma combinação de referências ajuda?
**Pergunta.** Times que registram a origem de cada escolha revertem menos decisões por mal-entendido?
**Método.** Dois grupos de times da mesma empresa, um com a folha e outro com o registro de costume, por um ano. Sorteie quem começa.
**Dado.** Decisões refeitas, com o motivo classificado por quem não sabe o grupo.
**Ameaça.** A folha pode só mudar o que se conta, e não o que acontece.
:::

::: aberto Dá para achar por programa os choques entre normas?
**Pergunta.** Se cada norma interna virar um filtro sobre desenhos, um programa encontra as interseções vazias antes do projeto?
**Método.** Traduzir vinte normas de uma organização em regras e comparar com os conflitos que as pessoas já conhecem.
**Ameaça.** Traduzir uma frase vaga em filtro já é decidir. O erro pode estar na tradução.
:::

::: aberto A etiqueta de contexto ajuda ou atrapalha?
**Pergunta.** Mostrar a anotação DDD do BIAN antes da conversa muda a fronteira que o time encontra?
**Método.** Dois grupos modelam o mesmo caso, um com o arquivo na mesa desde o começo e outro só no fim.
**Ameaça.** Quem recebe um palpite tende a ficar perto dele. É justamente o efeito que se quer medir, e ele se mistura com a experiência das pessoas.
:::

São perguntas da aula. Em nossas buscas não encontramos estudo que as responda para o BIAN, e isso não prova que não haja.

## Para a segunda-feira
1. Pegue uma decisão recente que diga "conforme o padrão". Abra a página e copie o verbo.
2. Escolha uma pergunta que as suas referências calam e escreva ao lado o nome de quem responde.
3. Cruze duas normas da casa que nunca aparecem na mesma reunião. Procure o que elas decidem juntas.
4. Confira se alguma fonte errada está protegendo alguém. Se estiver, converse com essa pessoa primeiro.
5. Ponha a versão ao lado de todo nome do BIAN.

## O que faria esta aula mudar de opinião
Se uma versão futura do BIAN fixar tempos, formatos ou agrupamentos, a tabela da ideia muda de linha, e "está no BIAN" passa a ser resposta para mais perguntas. Se aparecer um estudo com comparação mostrando que uma combinação supera outra, a palavra "aposta" sai. E se o seu banco adotar o BIAN como norma interna, com exceções aprovadas por alguém, a fonte muda de nome: passa a ser a norma da casa, que pode decidir o que a associação deixou em aberto.
