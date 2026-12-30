# ideia
## São dois desenhos e uma tabela que os liga
A primeira passada disse "um modelo, dois vocabulários". Repare no que Aline fez entre uma reunião e outra. Ela não simplificou o desenho técnico a olho. Escreveu, ao lado de cada peça, o nome que o negócio usa, e deixou que as setas seguissem os nomes. O segundo desenho saiu da **tabela**.

Essa tabela é o assunto da aula. Ela é uma regra que leva cada peça da equipe a uma caixa da diretoria. Com ela escrita, dá para perguntar coisas que um desenho solto não responde: esta caixa junta o quê? Esta seta vem de onde? O que sumiu, e quem decidiu?

::: definicao Desenho fiel, nesta aula
Um desenho resumido é **fiel** ao detalhado quando existe uma tabela que leva cada peça a uma caixa, cada seta entre caixas tem pelo menos uma seta entre peças por trás dela, e nenhuma seta entre peças de caixas diferentes ficou sem aparecer ou sem um aviso de que foi omitida.
:::

A definição tem duas metades. A primeira impede inventar. A segunda impede esconder. A maior parte das conferências olha só a primeira: "tudo o que está aqui é verdade?". A segunda pergunta é a que protege quem decide: "o que é verdade e não está aqui?".

## Três operações, e cada uma tem o seu risco
Quem passa do desenho da equipe ao da diretoria faz três coisas, quase sempre ao mesmo tempo.

**Juntar.** Duas peças viram uma caixa. O risco é sugerir caminhos que não existem, e a parte com a conta mostra como isso acontece.

**Omitir.** Uma peça ou seta fica de fora. O risco é o fato omitido ser o que mudaria a decisão. O teste para isso está em [aula:visoes].

**Renomear.** "worker-gps" vira "Acompanhar caminhão". O risco é o nome prometer mais do que a peça faz. "Acompanhar" sugere tempo real; o programa talvez leia a posição a cada quinze minutos.

A pesquisa sobre redes grandes trata as duas primeiras como um campo próprio, o resumo de grafos. Yike Liu e colegas, da Universidade de Michigan, reuniram os métodos e listaram para que servem: guardar menos, consultar mais depressa e permitir que uma pessoa **enxergue** a rede sem o emaranhado de linhas [@liu2018, p. 1-2]. O desenho da diretoria é um resumo de grafo feito à mão, com uma diferença: o critério de juntar vem do que a pessoa decide, e não da forma da rede.

## Três ofícios que já viviam disso
**Quem faz mapas.** Um mapa de metrô endireita linhas e muda distâncias. Conserva a ordem das estações e as baldeações. O que ele guarda e o que ele distorce é escolha de projeto, com consequências medidas, que aparecem na parte sobre o que dá errado.

**Quem verifica programas.** Um sistema com estados demais é trocado por um modelo menor, que junta estados parecidos. Cong Tian e Zhenhua Duan resumem o contrato. O modelo menor preserva todos os comportamentos do original e **pode acrescentar comportamentos que não existiam**. Se uma falha aparece no modelo menor, é preciso conferir se ela é real. Quando não é, chama-se espúria, e o modelo ganha mais detalhe naquele ponto [@tian2011, p. 2].

**Quem modela processos de negócio.** Empresas guardam centenas de modelos detalhados, e pessoas diferentes pedem versões resumidas deles. Henrik Leopold e colegas notam que as técnicas de resumir deixavam uma tarefa para a pessoa: dar **nome** ao que foi juntado. Essa tarefa não pode ser pulada, porque boa parte do sentido de um modelo está nos nomes [@leopold2014, p. 2].

Os três ofícios chegaram à mesma tríade: juntar com regra, saber que falsidade a junção cria e cuidar do nome.

## O mesmo desenho, ou um para cada um?
Nem sempre são precisos dois. Um mapa de capacidades pode ser lido por arquitetura e por direção, cada grupo vendo nele uma coisa. Essa alternativa, com o estudo que a descreveu, está em [aula:catalogos]. Ela funciona quando os dois grupos olham para a mesma escala.

A teoria por trás das duas saídas é a dos objetos de fronteira, da primeira passada. Milagros Miceli e colegas a usaram para estudar documentos que circulam entre empresas, e tiraram dela um aviso que costuma faltar nas versões de manual. Projetar um objeto desses **não é um ato neutro**. Ele nasce dentro de relações de poder, que favorecem algumas leituras [@miceli2022, p. 26]. Quem escolhe os nomes das três caixas da Serra Clara está decidindo de que a diretoria vai conseguir falar.

## O diagrama de contexto já não é o desenho da diretoria?
Quem usa o C4 tem uma resposta pronta: mostre o nível mais alto. O guia oficial recomenda o diagrama de contexto a todas as equipes, diz que o público dele é todo mundo e o descreve como o tipo de desenho que se pode mostrar a pessoas não técnicas [@c4publicos]. É um bom começo, e muitas vezes chega.

Repare no que ele mostra: **pessoas e sistemas**. Na Serra Clara, seriam o produtor, o motorista, o sistema da cooperativa e o banco. O acompanhamento e o pagamento ficam dentro da mesma caixa. A pergunta da presidente, "se o acompanhamento falhar, o pagamento atrasa?", não tem onde ser respondida. O desenho de Aline não está acima do contexto nem abaixo dele. Ele corta o mesmo sistema por **capacidade**, um critério que o C4 deixa para você.

Subir de nível e trocar de vocabulário são movimentos diferentes. Subir junta peças pela construção: contêineres formam um sistema. Trocar junta pelo motivo: peças servem à mesma coisa que o negócio faz. Philippe Kruchten já observava, em 1995, que cada público entra pela visão que lhe interessa: quem gerencia projeto, pela de desenvolvimento; quem usa e quem compra, pela lógica [@kruchten1995, p. 14]. A pessoa não quer o mesmo desenho visto de mais longe. Quer outro corte.

## O que fica com as aulas vizinhas
Escolher quais visões um design precisa é da aula anterior, [aula:visoesconjunto]. Traduzir **texto** técnico sem perder o fato é de [aula:doisleitores]. Descobrir o que cada público faz com a informação é de [aula:audiencia]. A figura com uma conclusão só é de [aula:umponto], e a forma, a cor e os símbolos são de [aula:notacao]. Aqui o assunto é a ponte entre dois desenhos do mesmo modelo.

# imagine
## O concerto acerta na fonte comum e esconde quem escreve o programa
**Onde acerta.** A partitura e o programa saem da mesma obra. O programa não é uma partitura malfeita: tem o horário do intervalo, que nenhuma partitura tem. O desenho da diretoria também precisa de coisas que o da equipe não traz, como prazo e dinheiro.

**Onde engana.** No concerto, a música toca e desmente o programa errado na hora. Em um sistema, a diretoria pode olhar o desenho desatualizado por um ano sem que nada soe diferente.

**O que esconde.** Alguém resumiu quarenta minutos de música em uma linha, "Sinfonia em quatro movimentos". Quem não conhece a obra não sabe o que essa linha deixou de contar. A pessoa que recebe o resumo não vê o corte. Só quem corta pode avisar.

# preveja
## Prevemos que, se o desenho agradou, a diretoria entendeu
A reunião das dez correu bem. Todos olharam, comentaram e concordaram. O palpite natural é que entenderam.

Sebastian Kernbach, Martin Eppler e Sabrina Bresciani testaram uma situação parecida com 76 gestores. Todos assistiram à apresentação da mesma estratégia, de um serviço financeiro de uma montadora. O texto era idêntico. Mudava o apoio visual: uma lista de tópicos, uma metáfora desenhada ou um diagrama no tempo. Quem viu uma figura prestou mais atenção, **concordou mais**, lembrou melhor e avaliou melhor quem apresentava. No **entendimento** da estratégia, não houve diferença significativa [@kernbach2014].

Leia as duas últimas frases juntas. A figura aumentou a concordância sem aumentar a compreensão. Para quem quer aprovar um projeto, é uma ótima notícia. Para quem precisa de uma decisão bem tomada, é um alerta: o "sim" depois de um belo desenho vale menos do que parece. Só o resumo foi lido, e cada pessoa viu um formato só. O remédio não depende dos detalhes: depois do desenho, peça uma ação em vez de uma opinião. "Se o acompanhamento falhar no dia 5, o que a senhora faz?"

## Prevemos que esconder detalhe sempre ajuda
Juntar peças em caixas parece ajudar qualquer leitor. Oktay Turetken e colegas foram conferir com dois processos reais, grandes, mostrados de três formas a 60 profissionais de uma organização e a 140 estudantes. Uma versão trazia tudo aberto em uma folha. Outra, tudo aberto com grupos marcados. A terceira escondia partes em subprocessos, vistos à parte. A melhor para entender foi a **aberta**, com ou sem grupos. Esconder em outra folha atrapalhou [@turetken2019].

O resultado parece derrubar a aula, e na verdade a afina. As perguntas do experimento pediam seguir o processo, e a resposta estava espalhada pelas folhas. Uma revisão de 2025 sobre leitura de modelos descreve o mecanismo como duas forças opostas: juntar **alivia** a cabeça, e ter de ir e voltar entre folhas **cansa** [@moller2025]. Quem ganha depende da pergunta. Se ela cabe inteira no desenho de cima, o resumo vence. Se obriga a descer, o resumo vira um degrau a mais.

Daí uma regra de projeto: o desenho da diretoria precisa responder **sozinho** às perguntas da diretoria. Se a presidente tem de abrir o anexo para decidir, o corte foi feito no lugar errado. E, para a equipe, uma folha só, com as faixas marcadas como na primeira passada, costuma ser melhor do que caixas que se abrem.

## Prevemos que uma dúvida no desenho vai virar pergunta
"Se não entenderem, perguntam." No estudo com ambiguidades plantadas em desenhos de processo, já citado na aula anterior, 44 pessoas fizeram 528 leituras. A ambiguidade foi identificada em 342, cerca de dois terços [@abbad2025]. O artigo usa esse número para separar os dados, e não como resultado principal. No resto, a pessoa respondeu à tarefa sem dizer que havia dois sentidos.

O mesmo trabalho separa quatro fontes de duplo sentido, e as quatro moram em desenhos de diretoria.

- **No arranjo.** Duas setas se encontram, e não dá para saber qual segue para onde.
- **No sentido.** "Pagar produtor" é calcular ou transferir?
- **Na notação.** Uma seta de duas pontas é troca de dados ou dependência dos dois lados?
- **Na palavra.** O artigo dá um exemplo em inglês, *schedule review*, que pode ser marcar uma revisão ou revisar uma agenda. Em português, "controle de rotas" tem o mesmo defeito.

Quem encontra a ambiguidade gasta esforço para resolvê-la. Quem não a encontra sai com um dos dois sentidos, seguro de que era o único. A presidente que entendeu "Pagar" como transferir não vai perguntar nada.

## Prevemos que quem é da área lê melhor
A equipe conhece o desenho técnico, e por isso confiamos na leitura dela. Karl-David Boutin e colegas compararam 15 analistas de negócio com 15 pessoas sem experiência na procura de erros em 75 modelos de processo. Houve poucas diferenças significativas. Especialistas reconheceram melhor os modelos sem erro e também **viram mais defeitos que não existiam** [@boutin2022].

São trinta pessoas, em uma tarefa de laboratório. A lição modesta é que experiência muda o tipo de engano, e não o elimina. Caio desconfiou do desenho da diretoria porque não achou o banco de rotas. O "defeito" que ele viu era uma junção correta. A tabela aberta sobre a mesa resolveu em um minuto o que a experiência dele não resolvia.

## Prevemos que quem conhece o sistema não se deixa levar pelo mapa
A última aposta é a mais arriscada: "a diretoria conhece a operação, então o desenho não muda nada". O melhor teste que encontramos vem do metrô de Washington. John Xu mostrou mapas diferentes da mesma rede a passageiros frequentes e a moradores que usavam menos o metrô. Quem andava sempre **também** mudou de rota conforme o desenho, e reagiu mais do que os outros a algumas mudanças sutis [@xu2017]. Os números estão na parte sobre o que dá errado. Conhecer o território não protege do mapa. Às vezes, é por conhecer o mapa antigo que a pessoa sente a mudança.

# rodar
## Trocar nomes é dividir as peças em grupos
A troca que Aline fez à mão tem uma forma exata. Chame de $V$ o conjunto de peças e de $E$ o de setas entre elas. A tabela de nomes é uma função $q$ que leva cada peça à sua capacidade. O desenho da diretoria tem uma caixa para cada capacidade e estas setas:

$$ E_q = \{\, (q(u), q(v)) : (u,v) \in E,\ q(u) \neq q(v) \,\} $$

Em palavras: uma seta entre peças vira seta entre caixas quando muda de caixa, e some quando fica dentro da mesma. Foi a conta da primeira passada: quatro setas, duas internas, duas que atravessam.

A fórmula já responde a uma dúvida comum. "Quantas setas a diretoria vê?" No máximo o número de setas que atravessam, e às vezes menos: se cinco peças de Acompanhar mandam algo a Pagar, as cinco viram **uma** seta. Ela pode esconder uma ligação frágil ao lado de quatro firmes. Quando isso importar, escreva na seta: "5 ligações, 1 manual".

## O que o resumo nunca perde
A presidente vai usar o desenho para seguir consequências: "se isto parar, o que mais para?". A primeira pergunta é se o resumo pode **esconder** uma consequência. Se a tabela foi aplicada sem omitir nada, não pode.

Diga que $u$ alcança $v$ quando existe um caminho de setas de $u$ até $v$.

::: teorema Toda consequência de baixo aparece em cima
Se a peça $u$ alcança a peça $v$, então a caixa $q(u)$ alcança a caixa $q(v)$ no desenho da diretoria, ou as duas são a mesma caixa.
:::

::: demonstracao
Tome um caminho $u = p_0, p_1, \dots, p_k = v$. Para cada passo, ou $q(p_i) = q(p_{i+1})$, e a caixa não muda, ou $(q(p_i), q(p_{i+1}))$ está em $E_q$, pela definição. Percorrendo os passos e pulando os que não mudam de caixa, obtém-se um caminho de setas de $q(u)$ até $q(v)$. Se todos os passos ficam na mesma caixa, $q(u) = q(v)$.
:::

É uma garantia forte. Um desenho tirado da tabela, sem cortes, pode ser usado para dizer "isto **não** é atingido". Se não há caminho entre as caixas, não há entre as peças. O mesmo não vale para um desenho em que alguém apagou uma seta para "ficar mais limpo". Uma única omissão sem aviso acaba com a garantia.

## O que o resumo às vezes inventa
A volta não vale. O desenho de cima pode mostrar uma consequência que não existe embaixo. Suponha que a Serra Clara tenha mudado. O serviço de rotas deixou de publicar na fila e passou a mandar a rota prevista para uma tela com mapa. O programa que lê o GPS também desenha nessa tela, e continua somando os litros para o pagamento.

```svg alt="Em cima, três caixas em linha: Planejar, Acompanhar e Pagar. Embaixo, dentro de Acompanhar, a tela recebe as rotas e o worker manda litros a Pagar, sem ligação da tela para o worker" legenda="Siga o caminho de cima: Planejar chega a Pagar. Agora siga embaixo, em vermelho: a rota entra na tela e para ali. Quem alimenta o pagamento é outra peça."
<svg viewBox="0 0 400 328" font-family="system-ui"><rect width="400" height="328" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">A diretoria vê um caminho</text><rect x="12" y="42" width="100" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="62.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Planejar</text><rect x="146" y="42" width="112" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="202.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Acompanhar</text><rect x="292" y="42" width="96" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="340.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pagar</text><path d="M112 63H136" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M146 63l-11 -6v12z" fill="#facc15"/><path d="M258 63H282" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M292 63l-11 -6v12z" fill="#facc15"/><text x="200" y="122" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Nas peças, ele não existe</text><rect x="12" y="138" width="100" height="176" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><rect x="146" y="138" width="112" height="176" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><rect x="292" y="138" width="96" height="176" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><text x="62.0" y="158" font-size="15" text-anchor="middle" fill="#a9b7c6">Planejar</text><text x="202.0" y="158" font-size="15" text-anchor="middle" fill="#a9b7c6">Acompanhar</text><text x="340.0" y="158" font-size="15" text-anchor="middle" fill="#a9b7c6">Pagar</text><rect x="18" y="172" width="88" height="38" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="62" y="196" font-size="15" text-anchor="middle" fill="#e6edf3">api-rotas</text><rect x="152" y="172" width="100" height="38" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="202" y="196" font-size="15" text-anchor="middle" fill="#e6edf3">tela-mapa</text><rect x="152" y="264" width="100" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="202" y="288" font-size="15" text-anchor="middle" fill="#e6edf3">worker-gps</text><rect x="298" y="264" width="84" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="340" y="288" font-size="15" text-anchor="middle" fill="#e6edf3">bi-leite</text><path d="M106 191H141" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M152 191l-11 -6v12z" fill="#fb8b8b"/><path d="M252 283H287" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M298 283l-11 -6v12z" fill="#34d399"/><path d="M202 264V221" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M202 210l-6 11h12z" fill="#34d399"/><text x="340" y="196" font-size="15" text-anchor="middle" fill="#fb8b8b">para aqui</text><path d="M298 191H264" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 4"/></svg>
```

A presidente olha as três caixas e conclui: "se o planejamento cair, o pagamento atrasa". Cada seta é verdadeira. A conclusão é falsa. A rota chega à tela e morre ali. O programa abaixo monta os dois desenhos e compara as respostas.

```python rodar
capacidade = {
    "api-rotas": "Planejar",
    "db-rotas": "Planejar",
    "fila-gps": "Acompanhar",
    "worker-gps": "Acompanhar",
    "tela-mapa": "Acompanhar",
    "bi-leite": "Pagar",
}
setas = [
    ("api-rotas", "db-rotas"),
    ("api-rotas", "tela-mapa"),
    ("fila-gps", "worker-gps"),
    ("worker-gps", "tela-mapa"),
    ("worker-gps", "bi-leite"),
]


def alcanca(inicio, setas):
    vistos, fila = set(inicio), list(inicio)
    while fila:
        atual = fila.pop()
        for de, para in setas:
            if de == atual and para not in vistos:
                vistos.add(para)
                fila.append(para)
    return vistos


def juntar(setas):
    pares = {(capacidade[a], capacidade[b]) for a, b in setas}
    return sorted((a, b) for a, b in pares if a != b)


def caixa_opaca(setas):
    cruzam = [(a, b) for a, b in setas if capacidade[a] != capacidade[b]]
    dentro = [(a, b) for a, b in setas if capacidade[a] == capacidade[b]]
    return [
        (capacidade[e], e, s)
        for e in sorted({b for _, b in cruzam})
        for s in sorted({a for a, _ in cruzam})
        if capacidade[e] == capacidade[s] and s not in alcanca([e], dentro)
    ]


print("setas da diretoria:", juntar(setas))
pecas = [p for p, c in capacidade.items() if c == "Planejar"]
print("no desenho dela, Planejar chega a Pagar:", "Pagar" in alcanca(["Planejar"], juntar(setas)))
print("nas peças, Planejar chega a Pagar:", "bi-leite" in alcanca(pecas, setas))
for caixa, entra, sai in caixa_opaca(setas):
    print(f"olhar dentro de {caixa}:")
    print(f"  {entra} não leva a {sai}")
```

As três primeiras linhas mostram a divergência. As duas últimas dizem onde ela nasce: dentro de Acompanhar, a peça por onde a informação entra não leva à peça por onde ela sai. A caixa parece um corredor, e é formada por dois quartos sem porta entre eles.

O nome técnico para esse caminho, na verificação de programas, é espúrio. Ele tem um custo nas empresas. Uma diretoria que vê o caminho falso pede redundância para o planejamento "porque segura o pagamento", e o dinheiro vai para o lugar errado.

## Quando dá para confiar no caminho de cima
Existe uma condição simples de conferir que elimina os caminhos falsos. Chame de **entrada** de uma caixa a peça que recebe seta de fora, e de **saída** a peça que manda seta para fora.

::: teorema Caixas que deixam passar não criam caminho falso
Suponha que, dentro de cada caixa, toda entrada alcance toda saída usando só setas internas. Se a caixa $A$ alcança a caixa $C$ no desenho da diretoria, então alguma peça de $A$ alcança alguma peça de $C$.
:::

::: demonstracao
Seja $A = B_0, B_1, \dots, B_k = C$ um caminho de caixas. Cada seta de $B_i$ para $B_{i+1}$ tem por trás uma seta entre peças, de $x_i$ em $B_i$ para $y_{i+1}$ em $B_{i+1}$. Para $1 \le i \le k-1$, $y_i$ é uma entrada de $B_i$ e $x_i$ é uma saída. Por hipótese, $y_i$ alcança $x_i$ por dentro da caixa. Emendando, $x_0$ alcança $y_1$, que alcança $x_1$, que alcança $y_2$, e assim por diante até $y_k$. Logo $x_0$, em $A$, alcança $y_k$, em $C$.
:::

A condição vira uma pergunta para cada caixa do meio: **"o que entra aqui influencia tudo o que sai?"**. Só as caixas do meio importam; as das pontas não precisam deixar passar nada. Se a resposta for não, há três saídas honestas.

1. **Partir a caixa.** "Mostrar rota no mapa" e "Medir coleta" viram duas. É o que a verificação de programas chama de refinar.
2. **Escrever na seta.** "Planejar manda a rota *para consulta*."
3. **Dizer em voz alta**, quando a reunião não vai usar esse caminho.

A condição é suficiente, e não necessária: um desenho pode ter uma caixa fechada e nenhum caminho falso, porque outra rota liga as mesmas pontas. O programa aponta onde olhar. A decisão é sua.

::: limite O que "alcança" não conta
O teorema fala de haver caminho. Não fala de tempo, de quantidade nem de haver alternativa. Se a fila guarda dois dias de mensagens, o pagamento é alcançado e continua funcionando por dois dias. A pergunta "por quanto tempo aguenta?", que a primeira passada deixou com a equipe, continua com a equipe.
:::

## A mesma falha, contada nas duas folhas
Volte ao desenho original da primeira passada, com cinco peças e quatro setas, e aplique as ferramentas. Acompanhar é a única caixa do meio. A entrada dela é a fila, e a saída é o worker. A fila entrega ao worker, então a caixa deixa passar. O caminho de Planejar a Pagar é verdadeiro.

| Se parar | A equipe diz | A diretoria lê | As duas concordam? |
|---|---|---|---|
| fila-gps | worker-gps e bi-leite ficam sem dado novo | Acompanhar e Pagar são atingidos | Sim |
| db-rotas | Ninguém recebe dele. Só ele para | Planejar foi atingido, e talvez tudo | Não por inteiro |
| bi-leite | Só ele para | Pagar para | Sim |

A segunda linha ensina o limite que sobra mesmo em um desenho sem caminho falso. A diretoria só sabe dizer "Planejar parou". O banco de rotas é uma parte de Planejar, e parar uma parte não é parar o todo. O teorema fala de **alguma** peça de $A$, e não de qualquer peça. Na hora do incidente, a frase para a diretoria precisa dizer qual parte: "não conseguimos guardar rotas novas; as de hoje já saíram".

## Vale o trabalho de manter dois?
Aline cuida sozinha dos dois desenhos. Uma conta de guardanapo mostra quando o segundo se paga.

Seja $n$ o número de pessoas na sala, $e$ os minutos gastos explicando siglas em cada reunião e $k$ o número de reuniões por ano. O desenho técnico para todos consome $n \cdot e \cdot k$ minutos. Manter a tabela e a segunda folha consome $m$ minutos por ano. O segundo desenho compensa quando

$$ n \cdot e \cdot k > m $$

Com 8 pessoas, 5 minutos e 12 reuniões, são 480 minutos, ou 8 horas. Se a tabela pede 20 minutos por mês, são 4 horas por ano. O segundo desenho ganha. Com 3 pessoas e 2 reuniões, são 30 minutos, e não vale a pena.

Os números são inventados, e a conta deixa de fora o mais caro. Cinco de quinze minutos são um terço da reunião. O que se perde ali não é tempo de sala: é a pergunta que ninguém chegou a fazer.

## E se houver um terceiro desenho no meio?
A Serra Clara cresceu, e agora existe uma gerência de operações, que quer sete caixas. A diretoria continua com três. É melhor tirar o desenho da diretoria do da gerência, ou voltar às peças?

Se cada passagem é uma tabela **sem omissões**, dá no mesmo.

::: teorema Resumir em dois passos é resumir de uma vez
Seja $q_1$ a tabela que leva peças a caixas da gerência e $q_2$ a que leva caixas da gerência a caixas da diretoria. As setas obtidas em dois passos são as mesmas que se obtêm de uma vez com $q(v) = q_2(q_1(v))$.
:::

::: demonstracao
Uma seta $(X, Y)$, com $X \ne Y$, existe no desenho em dois passos quando há uma seta entre caixas da gerência $(M, N)$ com $q_2(M) = X$ e $q_2(N) = Y$. Essa seta existe quando há uma seta entre peças $(u, v)$ com $q_1(u) = M$, $q_1(v) = N$ e $M \ne N$. Então $q(u) = X$ e $q(v) = Y$, e $(X, Y)$ está no desenho feito de uma vez.

Na outra direção, se $(u, v)$ é uma seta entre peças com $q(u) = X \ne Y = q(v)$, então $q_1(u) \ne q_1(v)$, porque caixas iguais na gerência levariam à mesma caixa na diretoria. Logo a seta aparece no desenho do meio e depois no de cima.
:::

Com omissões, a igualdade acaba. Quem fez o desenho do meio cortou uma seta fraca por falta de espaço. Quem faz o de cima não tem como saber que ela existiu. **Cada degrau corta sobre o corte do anterior**, e nenhum deles vê a soma. Por isso a folha da diretoria sai da tabela e das peças, e não do slide da gerência. Se só houver o slide, peça a lista do que ele omitiu.

## Qual das duas falhas prefere quem decide?
Um desenho sem cortes erra para um lado só: pode assustar à toa, e nunca tranquiliza à toa. Um desenho com cortes silenciosos erra para os dois.

Os dois erros custam coisas diferentes. O alarme falso gasta uma conversa: alguém pergunta, Caio responde "não, isso para na tela", e pronto. A tranquilidade falsa aparece no dia da falha. Por isso a ordem de preferência desta aula é: primeiro **não omitir sem avisar**, depois tirar os caminhos falsos. Muita gente faz o contrário, e limpa o desenho até ele parecer claro.

Um exemplo com números inventados mostra o tamanho da diferença. Um desenho com um caminho falso provoca duas conversas de meia hora por ano. Custo: uma hora. Um desenho com uma seta cortada sem aviso faz a diretoria aprovar uma parada programada no planejamento "porque não afeta o resto". Se a chance de isso acontecer em um ano é de 5%, e o prejuízo é de 200 horas de trabalho para recontar litros, a perda esperada é de 10 horas. O erro que incomoda na reunião custa dez vezes menos que o que ninguém nota. Com os seus números, a razão muda. Refaça a conta antes de decidir o que cortar.

# linhas
## A tabela de nomes precisa de mais duas colunas
A folha da primeira passada tinha peça e nome de negócio. Para aguentar um ano, a tabela pede mais.

| Peça | Nome de negócio | O que o nome promete e a peça não faz | Quem confirmou, e quando |
|---|---|---|---|
| api-rotas, db-rotas | Planejar coleta | Nada a declarar | Benedito, 3 de março |
| fila-gps, worker-gps | Acompanhar caminhão | A posição atrasa até 15 minutos | Benedito, 3 de março |
| bi-leite | Pagar produtor | Só calcula. O pagamento sai do banco | Financeiro, 5 de março |

A terceira coluna é a que mais trabalha. Repare na última linha. O nome "Pagar produtor" estava na primeira passada, e a presidente o entendeu do jeito natural: esta caixa paga. A peça soma litros e calcula um valor. Se o banco falhar, a caixa está verde e ninguém recebeu. Os dados são fictícios, e o deslize é comum: **o nome descreve o propósito, e a peça faz uma parte dele**.

A quarta coluna resolve disputas. "Quem disse que isso se chama assim?" tem resposta, e a data mostra quando o acordo envelheceu.

## Colher os nomes, em uma conversa de quinze minutos
Os nomes já existem na boca de quem trabalha. Esta conversa serve para ouvi-los sem sugerir.

1. **"Conte o dia de um litro de leite, da fazenda ao dinheiro."** Uma história traz verbos. Anote os verbos.
2. **"Onde isso costuma dar errado?"** Cada resposta costuma ser uma caixa. As pessoas dão nome ao que quebra.
3. **"E quem você chama quando dá errado?"** Se duas falhas levam à mesma pessoa, talvez sejam uma caixa só.
4. **Leia os nomes de volta, sem mostrar peça nenhuma.** "Planejar coleta, acompanhar caminhão, pagar produtor. Faltou alguma coisa?"
5. **Só então ligue cada peça a um nome**, com alguém da equipe. As que não encontram lugar são o melhor resultado da conversa: ou são detalhe interno, ou fazem algo que o negócio não sabe que existe.

A ordem importa. Quem começa pelas peças pergunta "o que é o worker-gps para o senhor?" e recebe uma resposta educada e inútil.

## Onde achar o nome da caixa
Dar nome a um grupo de peças parece um detalhe de acabamento. Leopold e colegas examinaram como pessoas nomeiam modelos de processo em três coleções de empresas, com mais de mil modelos ao todo. Encontraram estratégias diferentes, com frequências que mudam muito de uma coleção para outra [@leopold2014, p. 6-7 e 19]. Adaptadas para caixas de arquitetura, por esta aula, ficam assim:

| De onde vem o nome | Na Serra Clara | Quando serve | Onde engana |
|---|---|---|---|
| Do objeto que todas tratam | "Caminhão" | As peças fazem muitas coisas com o mesmo objeto | Não diz o que se faz com ele |
| Da atividade principal | "Acompanhar caminhão" | Uma peça domina as outras | Esconde o que as menores fazem |
| Do resultado | "Posição conhecida" | Interessa o fim, e não o caminho | Parece garantia |
| De fora das peças | "Confiança do produtor" | O grupo só faz sentido pelo motivo | Ninguém sabe dizer se está funcionando |

A última linha é a favorita das apresentações e a mais arriscada. No estudo, nomes tirados do sentido geral, e não de um objeto ou atividade dominante, eram de 10% a 38%, conforme a coleção [@leopold2014, p. 19]. Um exemplo do mesmo trabalho mostra por que um programa não resolve isso. Em uma seguradora, um dos modelos não trazia a palavra "sinistro" em lugar nenhum. Uma pessoa da casa a poria no nome, porque conhece o contexto [@leopold2014, p. 25]. Quem usa o nome no trabalho é a fonte.

Três testes rápidos, propostos aqui, antes de aceitar um nome:

1. **"Isto pode parar?"** "Acompanhar caminhão" pode. "Confiança" não para em uma terça-feira às dez.
2. **"Quem telefona quando para?"** Se a resposta é uma pessoa do negócio, o nome é dela.
3. **"Você diria essa palavra para um produtor?"** Benedito diria "saber onde está o caminhão".

## Palavras que existem nas duas salas e querem dizer coisas diferentes
Sigla desconhecida provoca pergunta. O perigo maior está na palavra que **todos** conhecem. Os sentidos abaixo são exemplos da aula; confira os da sua empresa.

| Palavra | Na sala da equipe | Na sala da diretoria |
|---|---|---|
| Pronto | O código foi aceito | O produtor já usa |
| Tempo real | Em poucos segundos | Agora, sem exceção |
| Disponível | O programa responde | O serviço resolve o meu problema |
| Risco | Uma chance e um tamanho | Uma coisa ruim que vai acontecer |
| Cliente | O programa que chama outro | Quem paga |

Uma palavra dessas nunca entra sozinha em uma caixa ou seta. "Pronto" vira "em uso desde março". "Tempo real" vira "atraso de até 15 minutos". Na dúvida, troque a palavra por um número ou por uma data, que têm o mesmo sentido nas duas salas.

## O que o desenho da diretoria tem e o da equipe não
Até aqui, o desenho de cima parece o de baixo com menos coisas. Se for só isso, ele não paga a reunião. A presidente vai decidir sobre dinheiro, prazo e risco, e nenhum dos três está nas peças.

Três acréscimos cabem sem poluir:

- **Uma marca de estado** em cada caixa: funciona, em mudança, em risco. Com palavra, e não só com cor.
- **Um número por caixa**, o que a decisão pede: custo por mês, dias de atraso ou produtores afetados. Um só.
- **A pergunta da reunião**, escrita no alto: "Trocar o acompanhamento antes da safra ou depois?".

Existe evidência de que o vocabulário próprio para estratégia rende mais do que o emprestado. Rene Noel e colegas compararam, com 28 estudantes de graduação no Chile, uma linguagem feita para descrever estratégia de negócio e outra, de uso geral, para objetivos. Os modelos feitos com a primeira saíram mais corretos e mais **completos**. O tempo e a satisfação foram parecidos [@noel2023]. O estudo mede quem desenha, e não quem lê. Serve aqui como indício: quando se empurra "meta" e "responsável" para dentro de caixas que nasceram para outra coisa, partes do assunto ficam de fora.

O sinal de que o acréscimo passou do ponto é a legenda. Se o desenho da diretoria precisa de uma, alguma coisa entrou que era da equipe.

## A conferência de ida e volta
"Nada ali é mentira", disse Caio, depois de comparar seta por seta. O que ele fez tem método, com nome e uso industrial. Gail Murphy, David Notkin e Kevin Sullivan o propuseram para comparar o desenho que a equipe **acha** que tem com o que o código faz. A pessoa desenha as caixas, escreve a tabela que liga pedaços do código a elas, e o programa classifica cada seta em três grupos. Jens Knodel descreve a técnica e conta um uso de peso: um engenheiro da Microsoft desenhou a planilha Excel em 15 caixas e 19 ligações em um dia, e passou cerca de quatro semanas refinando [@knodel2010, p. 66-67].

| Resultado | Quer dizer | Na Serra Clara |
|---|---|---|
| Concordância | A seta está em cima e embaixo | Acompanhar informa Pagar |
| Ausência | Está em cima e não há nada embaixo | "Pagar avisa o produtor": combinado, nunca construído |
| Divergência | Está embaixo e ninguém desenhou em cima | worker-gps lê db-rotas direto |

A ausência constrange na reunião. A divergência é mais séria, porque ninguém pergunta por uma seta que não vê. No caso da planilha, a primeira comparação com o código mostrou 83 divergências, segundo a tese de João Arthur Brunet Monteiro [@monteiro2014, p. 27].

Aline não precisa de programa para cinco peças. Precisa de duas perguntas, na véspera, com Caio ao lado: "que seta daqui você não consegue me mostrar no sistema?" e "que ligação do sistema não está em nenhuma seta minha?".

## Um minuto de ensaio, com um teste que não deixa mentir
Às oito e meia, Aline mostrou a folha a Benedito por um minuto. Aquele minuto economizou a reunião. Dá para fazê-lo de um jeito que encontra mais problemas.

Mostre o desenho e **não explique**. Peça três coisas, nesta ordem.

1. **"Leia as setas em voz alta, como frases."** Se a frase sai torta, o verbo está errado. "Planejar *GPS* Acompanhar" não é uma frase.
2. **"Se esta caixa parar, o que mais para?"** Aponte a do meio. A resposta mostra que caminhos a pessoa enxerga. Compare com o sistema de verdade: é aqui que o caminho falso aparece, antes da sala cheia.
3. **"O que você acha que este desenho não conta?"** Quem trabalha no assunto quase sempre sabe. Benedito diria: "não diz que o caminhão às vezes fica sem sinal na serra".

Anote as palavras exatas da terceira resposta. Elas viram o rodapé.

O ensaio precisa ser com alguém do público, e não com um colega da equipe. Um colega completa o que falta sem perceber.

## Com que frequência refazer
A presidente pediu uma versão por mês. O sistema muda toda semana. As duas coisas combinam melhor do que parece, porque a maioria das mudanças semanais acontece **dentro** das caixas.

A tabela diz quando o desenho de cima precisa mudar. São só três casos: surgiu ou sumiu uma seta que atravessa caixas; uma peça nova não tem nome; um nome passou a prometer o que a peça não faz. Fora disso, a folha da diretoria continua verdadeira, e reenviá-la com data nova é uma resposta completa. Uma versão mensal idêntica à anterior também informa: nada que a senhora precise saber mudou.

Quando a folha mudar, mude **só** o que mudou. As caixas ficam no mesmo lugar, na mesma ordem, com a mesma cor. Quem já viu o desenho três vezes compara com a lembrança, e lê qualquer deslocamento como notícia. No experimento de Washington, foram justamente os passageiros frequentes que reagiram a uma linha endireitada [@xu2017]. Trocar a caixa Pagar de lado porque "ficou mais equilibrado" faz a presidente procurar o que aconteceu com o pagamento. E, quando algo mudou de verdade, uma frase no alto diz o quê.

O mesmo vale entre as duas folhas. Se Planejar está à esquerda para a diretoria, a faixa de Planejar fica à esquerda, ou no alto, para a equipe. Quem está nas duas reuniões, como Aline, consegue apontar de uma para a outra sem procurar.

## Quando uma peça serve a duas caixas
A primeira passada avisou que o modelo de um nome por peça tem limite. O caso chega cedo. O db-rotas guarda as rotas e, desde o mês passado, também os contratos dos produtores. Ele é de Planejar ou de Pagar?

Há quatro respostas possíveis, da mais barata à mais cara:

1. **Escolher a principal e anotar a outra.** Serve enquanto a segunda for pequena. O desenho mente um pouco, por escrito.
2. **Mostrar a peça como caixa própria**, com nome de negócio: "Cadastro de produtores e rotas". A diretoria passa a ver que duas capacidades dependem da mesma coisa. Quase sempre é a melhor.
3. **Desenhar a peça nas duas**, com a mesma marca. Funciona com uma peça e vira confusão com três.
4. **Separar a peça.** A dificuldade do desenho denunciou uma mistura do sistema.

Não escolha a quarta por causa do desenho. Escolha-a se as duas capacidades mudam em ritmos diferentes ou param juntas sem necessidade. O desenho é o sintoma.

## As duas folhas, prontas
**Para a diretoria, no alto:** "Trocar o acompanhamento dos caminhões antes ou depois da safra?"

| Caixa | Estado | Número que importa | Se parar |
|---|---|---|---|
| Planejar coleta | Funciona | 300 fazendas por dia | A rota de amanhã sai à mão |
| Acompanhar caminhão | Em risco | 2 paradas no último mês | O cálculo do pagamento atrasa |
| Pagar produtor | Funciona | Dia 10 de cada mês | Produtor sem receber |

**Rodapé:** "Tirado do desenho técnico de 3 de março. Não mostra: a posição atrasa até 15 minutos; o pagamento em si sai do banco. Detalhe com Caio."

**Para a equipe:** o desenho com as cinco peças em faixas, com o nome da capacidade em cada faixa, como na primeira passada. No rodapé: "A diretoria viu três caixas e duas setas. A decisão dela foi trocar depois da safra".

A última frase fecha o circuito, e quase todo mundo a esquece. A equipe precisa saber o que foi mostrado e o que foi decidido com base nisso. Se alguém notar que a decisão se apoiou em um caminho falso, esse é o momento de avisar.

## Como falar dez linhas em um minuto
O desenho não apresenta a si mesmo. A abertura abaixo segue a ordem que a aula defende: decisão, caminho, risco, o que não está ali.

"A decisão de hoje é trocar o acompanhamento dos caminhões antes ou depois da safra. Aqui estão as três partes do trabalho: planejar a coleta, acompanhar o caminhão e pagar o produtor. O pagamento depende do acompanhamento: é esta seta. O acompanhamento parou duas vezes no último mês. Se trocarmos agora, corremos o risco de uma parada na safra. Se esperarmos, continuamos com este. Este desenho não mostra que a posição atrasa até quinze minutos, nem que o dinheiro sai pelo banco. O Caio tem o desenho completo aqui ao lado. O que a senhora precisa saber para decidir?"

São pouco mais de cem palavras. A última frase é uma pergunta aberta, e vale mais do que "alguma dúvida?", que costuma receber silêncio.

# quebre
## O mapa que muda a viagem de quem conhece o caminho
O mapa do metrô de Londres ensinou o mundo a desenhar redes. Linhas retas, ângulos fixos, estações espaçadas por igual. Ele guarda a ordem das paradas e abre mão das distâncias. É um desenho para o público tirado de um modelo técnico, e alguém mediu o que acontece com quem o usa.

Uma revisão de 2020 sobre mapas de transporte conta o estudo de Zhan Guo com viagens reais em Londres. A distância **no mapa** previa a rota escolhida melhor do que a distância na cidade. Em um dos trajetos, 40% das pessoas pegavam o caminho menos eficiente, que no desenho parecia tão bom quanto o outro [@wu2020]. Ninguém mentiu para elas. O desenho disse "são parecidos", e não eram.

O experimento de Washington, que a parte das previsões anunciou, permite ver o efeito de cada traço. Há duas travessias do rio. Uma vivia lotada. A outra tinha espaço. Xu mostrou a passageiros frequentes três versões da mesma rede e perguntou a rota.

```svg alt="Barras: no mapa com distâncias reais, 64 por cento escolhem a linha amarela; no mapa oficial, 72; no mapa com a linha endireitada, 84" legenda="Porcentagem das viagens pela linha com espaço livre, entre passageiros frequentes. A rede é a mesma nas três barras. Só o traço mudou."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Viagens na linha com espaço, %</text><text x="20" y="58" font-size="15" text-anchor="start" fill="#94a3b8">distâncias reais</text><rect x="20" y="66" width="237" height="24" rx="4" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="278.8" y="84" font-size="15" text-anchor="middle" fill="#94a3b8" font-weight="700">64</text><text x="20" y="120" font-size="15" text-anchor="start" fill="#6aaeff">mapa oficial</text><rect x="20" y="128" width="266" height="24" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="308.40000000000003" y="146" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">72</text><text x="20" y="182" font-size="15" text-anchor="start" fill="#34d399">linha endireitada</text><rect x="20" y="190" width="311" height="24" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="352.8" y="208" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">84</text></svg>
```

No mapa com as distâncias verdadeiras, 63,8% das viagens usavam a linha com espaço. No oficial, 72,4%. Em uma versão em que essa linha perdeu uma curva, subiu mais 11,2 pontos [@xu2017]. Nenhum trem mudou.

Depois, o autor entrevistou 26 pessoas nas estações. Cerca de dois terços, 65%, acreditavam que o mapa retratava a cidade como ela é [@xu2017]. É o dado que mais importa aqui. **Quem recebe um resumo não sabe que é um resumo**, a menos que alguém diga.

::: limite O que transportar
O experimento de Washington foi feito em tela, com escolhas hipotéticas e participantes voluntários; o de Londres usou viagens feitas de verdade. Passageiros escolhem rota em segundos, e uma diretoria discute. O que atravessa é o mecanismo: a pessoa lê a **forma** do desenho como informação. Duas caixas próximas parecem ligadas. Uma caixa grande parece importante. Uma linha curta parece rápida.
:::

Para a Serra Clara, isso vira uma conferência de dois minutos. O tamanho das caixas quer dizer alguma coisa? E a distância? Se não querem, deixe-as iguais, ou alguém vai ler o que você não escreveu.

## O mapa de que gostaram mais não foi o que funcionou melhor
Rony Arteaga Velasquez, na Universidade de Brasília, desenhou três mapas esquemáticos das linhas de ônibus do Plano Piloto e pediu a 79 estudantes que planejassem uma viagem em cada um. Depois, perguntou a opinião deles.

| Mapa | Viagens planejadas com erro, de 79 | Nota de aceitação |
|---|---|---|
| 1 | 13 | 47,7 |
| 2 | 8 | 44,9 |
| 3 | 12 | 48,3 |

O mapa 2 teve menos erros e a **menor** aceitação. O mapa 3 foi o preferido e teve metade a mais de erros que o melhor [@arteaga2015, p. 98-102].

As diferenças são pequenas, o trabalho não testou se podiam ser acaso, e a amostra é de estudantes de engenharia de um só departamento. Tome como ilustração, e não como prova. Ela combina com o que os gestores de Kernbach mostraram: gostar e compreender andam separados. Quando a presidente diz "adorei esse desenho", agradeça e pergunte o que para se a caixa do meio parar.

## Uma linha em um slide, e ninguém perguntou
O caso da cápsula Genesis aparece na aula anterior pelo lado de quem comparou desenhos. O relatório da NASA guarda outra lição, que é desta aula: como a gerência ficou sabendo.

O teste que teria mostrado os sensores invertidos foi cancelado. A única documentação de que a gerência do projeto e a engenharia de sistemas foram avisadas é **um marcador**, em uma apresentação feita em duas revisões. Ele dizia, em tradução livre: abordagem do teste de 3 g da caixa validada; passou para teste de unidade; teste separado desnecessário [@genesis2005, p. 32].

Compare com o que aconteceu de verdade.

| O marcador disse | O fato, segundo o relatório |
|---|---|
| "Validada" | A conferência que restou era comparar desenhos |
| "Passou para teste de unidade" | O teste de unidade via se a corrente passava, e não a direção do sensor |
| "Desnecessário" | A direção ficou sem teste. É a leitura da aula, a partir das duas linhas de cima |

A gerência supôs que haveria um substituto capaz de verificar a direção [@genesis2005, p. 32]. A suposição era razoável para quem leu só a linha.

```svg alt="Embaixo, teste cancelado e direção não conferida; no meio, uma linha de slide; em cima, a gerência supõe que outro teste vai mostrar a direção" legenda="Leia de baixo para cima. A palavra que subiu está em amarelo. O fato que faria a gerência perguntar, em vermelho, ficou embaixo, e nada na folha de cima avisava que ele existia."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">O que subiu e o que ficou</text><rect x="40" y="42" width="320" height="56" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><text x="200" y="64" font-size="15" text-anchor="middle" fill="#a9b7c6">gerência</text><text x="200" y="86" font-size="15" text-anchor="middle" fill="#e6edf3">outro teste vai mostrar a direção</text><path d="M200 132V109" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M200 98l-6 11h12z" fill="#facc15"/><rect x="40" y="132" width="320" height="56" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="154" font-size="15" text-anchor="middle" fill="#a9b7c6">uma linha, em duas revisões</text><text x="200" y="176" font-size="15" text-anchor="middle" fill="#facc15">“teste separado desnecessário”</text><path d="M200 222V199" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M200 188l-6 11h12z" fill="#94a3b8"/><rect x="40" y="222" width="320" height="78" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">no projeto</text><text x="200" y="266" font-size="15" text-anchor="middle" fill="#fb8b8b">teste da direção: cancelado</text><text x="200" y="288" font-size="15" text-anchor="middle" fill="#fb8b8b">a direção ficou sem teste</text></svg>
```

Ninguém se lembrava de ter discutido a linha. A comissão conclui que, se alguém tivesse perguntado o que ela queria dizer, as falhas provavelmente teriam sido descobertas [@genesis2005, p. 32].

A frase é a versão para a diretoria de um fato técnico. Ela cumpre a primeira metade da definição de fidelidade, com boa vontade: cada palavra tem algo por trás. Falha na segunda. Uma mudança que **retirava uma proteção** foi contada como se fosse uma arrumação.

Daqui sai a regra mais importante desta aula. **Quando o que sumiu é uma proteção, um teste ou uma alternativa, a versão da diretoria diz o que sumiu, com essa palavra.** "Cancelamos o teste que mostraria a direção dos sensores. No lugar, vamos comparar desenhos." A frase tem quase o mesmo tamanho, e provoca a pergunta certa.

## A planta baixa é uma língua estrangeira
Existe um desenho técnico que todo mundo acha que sabe ler: a planta de um apartamento. Dois trabalhos brasileiros foram conferir com quem vai morar.

Michel Souza, na Universidade Estadual Paulista, mostrou os móveis de uma cozinha a moradores de conjuntos do programa Minha Casa Minha Vida, em Araçatuba. Usou três formas: desenho à mão, desenho técnico em 2D e modelo em 3D. O desenho técnico foi o **pior** dos três para essas pessoas, e o modelo em 3D foi de longe o melhor, na compreensão e na experiência relatada [@souza2018]. Ivana Castro, na Universidade Federal do Maranhão, testou projetos de interiores com quinze pessoas idosas. Uma das formas era a planta "humanizada", com cor, móveis e texturas. Mesmo assim ela não permitiu entender direito o projeto. As perspectivas em 3D ajudaram mais, e o passeio virtual, mais ainda [@castro2016].

O segundo resultado é o que interessa a Aline. **Enfeitar o desenho técnico não o traduz.** A planta com sofá e tapete continua sendo uma casa cortada na altura da janela, vista de cima, algo que ninguém nunca viu. O obstáculo não era a aparência. Era a convenção.

O equivalente em arquitetura de sistemas é o diagrama de contêineres com ícones coloridos, fundo suave e o logotipo da empresa. Benedito continua sem saber o que é uma fila. Trocar o ícone não muda a pergunta que o desenho responde.

Os dois estudos são pequenos, foram lidos no resumo e tratam de espaços, em que a pessoa pode comparar com uma casa de verdade. Um sistema não tem passeio virtual. O mais próximo é narrar um dia: "são seis da manhã, o caminhão sai...". A narração põe a pessoa **dentro** do desenho, como o passeio fazia.

## Para quem está fora da casa, trocar nomes não é suficiente
Entre equipe e diretoria, há anos de convivência. Benedito sabe o que é uma coleta. Quando o segundo leitor é o público, a distância é maior, e há pesquisa brasileira sobre isso.

Priscila Engiel, na Universidade Federal do Estado do Rio de Janeiro, tratou de modelos de processo de serviços públicos mostrados a quem usa o serviço. São desenhos feitos por especialistas, em notação própria, para pessoas que não têm obrigação nenhuma de conhecê-la. Ela propôs um catálogo de características e um roteiro para transformar o modelo interno em um que a pessoa entenda, e o avaliou em processos de uma universidade pública [@engiel2012]. Lilian Mendes Cunha, na mesma universidade, continuou por um caminho mais difícil: explicar **restrições**, o que não pode acontecer, em vez de sequências. Ela pediu a pessoas do público que pensassem em voz alta diante do modelo, e relata que as versões enriquecidas foram entendidas [@cunha2017].

Lemos só os resumos. Duas ideias já se aproveitam. A adaptação é um **catálogo de operações repetíveis**, e não um talento. E a prova é feita com a pessoa falando enquanto lê, o que mostra onde ela tropeça. "Ficou claro?" não mostra.

Os dois trabalhos lembram também um grupo que a primeira passada não ouviu. Trezentas fazendas entregam leite e esperam o dia 10. Se a cooperativa mostrar um desenho do sistema a elas, ele não será o da diretoria. A pergunta de uma produtora é "como confiro que meus litros foram contados?", e não há caixa para isso em nenhuma das duas folhas.

## Um mostra o que existe, o outro mostra o que foi prometido
Há uma contradição entre as duas folhas que nenhuma tabela de nomes pega, porque os nomes estão certos. A equipe desenha o sistema de **hoje**. A diretoria recebe o de **dezembro**, com a seta "Pagar avisa o produtor" que ainda vai ser construída. As duas folhas são honestas, e quem as compara acha que alguém mentiu.

Acontece sem má intenção. O desenho da diretoria nasce em uma conversa sobre futuro, e ninguém volta para dizer que parte já existe. Três meses depois, a presidente conta a um produtor que ele vai receber aviso no celular.

A cura é uma palavra em cada seta que ainda não existe: **previsto**, com a data. Traço diferente ajuda, e a palavra é o que conta, porque sobrevive à fotocópia e a quem não distingue o tracejado. Na conferência de ida e volta, esse caso aparece como ausência. A pergunta certa diante de uma ausência é "ainda não, ou nunca?".

## Um desenho também serve para esconder a briga
Todo este texto supõe boa-fé. A pesquisa sobre desenhos em organizações encontrou usos menos inocentes.

Alice Comi e Eero Vaara acompanharam um projeto de arquitetura de edifício que virou disputa. Viram pessoas usando desenhos de quatro maneiras diante das divergências: para trazê-las à tona, para construir pontes, para **impedir** que aparecessem e para **diminuí-las**. As escolhas afetaram as relações de poder e o próprio projeto [@comi2022].

O desenho da diretoria é um lugar perfeito para as duas últimas. Uma caixa única chamada "Plataforma" pode esconder que duas áreas não concordam sobre quem manda nela. Um nome neutro evita a conversa. Às vezes isso é sabedoria, porque nem toda reunião é o lugar da briga. Quem desenha precisa ao menos **saber** que está fazendo isso. O teste cabe em uma pergunta: há alguém que, ao ver este desenho, diria "não foi isso que combinamos"?

O nome neutro também pode esconder um efeito sobre alguém. A caixa "Acompanhar caminhão" é, para quem dirige, um programa que registra onde a pessoa esteve o dia inteiro. O nome escolhido pela diretoria e pela equipe não conta isso. Alguém da cooperativa deveria perguntar aos motoristas que nome eles dariam.

## A folha da diretoria é um recorte, e diz isso
Na assembleia, a presidente anuncia aos produtores: "o acompanhamento novo fica pronto em duas semanas". Caio, no fundo da sala, gela. O desenho técnico dizia: duas semanas para **ligar os aparelhos**, com seis de ensaio antes de confiar neles. A folha da diretoria trazia "troca: 2 semanas".

Ninguém mentiu. Aline encurtou a frase para caber. A presidente leu o que estava escrito. E Caio passou a dever uma data que nunca deu. A folha tinha virado um **segundo documento**, com uma afirmação que não existia no primeiro.

Na prática da autora, a folha curta é um recorte: ela **não acrescenta nada**, traz a versão de onde saiu e diz qual das duas vale se divergirem. O rodapé que esta aula já pediu ganha uma linha:

*Recorte do desenho técnico, versão 7, de 3 de março. Em caso de diferença, vale o desenho técnico, e quem achar a diferença avisa Aline.*

E a conferência ganha uma pergunta. Para cada número e cada data da folha, Aline põe ao lado o lugar do original em que eles aparecem. O que não tem lugar é invenção, mesmo que seja uma boa invenção.

| na folha | no desenho técnico, versão 7 |
|---|---|
| 300 fazendas por dia | seção 1 |
| 2 paradas no último mês | anexo de falhas |
| troca: 2 semanas | **não existe**; a seção 5 diz 2 de instalação e 6 de ensaio |

A série que publica os padrões da internet trabalha assim. Cada documento tem **uma versão definitiva**, e as outras, em página da web, texto puro ou PDF, saem dela [@rfc9720, seções 1.3 e 2]. A diferença ajuda a pensar: lá, todas as versões têm o mesmo conteúdo, e aqui a folha omite de propósito. Por isso a nossa precisa dizer também o que ficou de fora.

**A regra tem um limite.** "Vale o desenho técnico" resolve diferença de fato. Não dá à equipe o poder de mudar o original em silêncio e depois dizer que a diretoria leu a versão errada. A decisão tomada com a folha é outro registro, com data. Se a versão 8 contrariar o que a diretoria decidiu, a folha volta à mesa antes de a obra andar.

### De quem foi a culpa?
Aline pode seguir três caminhos naquela tarde.

- **Esperar.** Talvez dê para fazer em duas semanas. Se não der, a cobrança cairá em Caio.
- **Mandar a versão corrigida a todos, sem comentário.** Está certo no papel, e a presidente descobre sozinha que falou errado em público.
- **Ligar para a presidente antes de escrever.** "A folha estava errada, e o erro foi meu. São oito semanas. Quer avisar os produtores hoje, ou prefere que eu mande a correção em meu nome?"

A terceira custa mais a Aline, e deixa cada coisa com quem a fez. O medo dela é real: admitir um erro diante da presidente pode custar o convite para a próxima reunião. O silêncio custaria a confiança de Caio, que ela só notaria quando ele parasse de avisar.

A presidente também tem interesse em jogo. Ela deu a palavra. A saída que Aline leva inclui o que dizer aos produtores: "os aparelhos chegam em duas semanas; o pagamento passa a depender deles em oito". É verdade, e serve para quem ouviu a primeira frase.

O **crédito** segue a mesma regra. Quando a folha é elogiada, o rodapé mostra o nome de Caio, porque a parte difícil é dele. Lembre o que Comi e Vaara viram no projeto disputado: um desenho pode expor uma divergência ou escondê-la [@comi2022]. Uma folha sem origem esconde. Não encontramos estudo que meça se o rodapé evita anúncios errados.

::: exercicio Ache o que a folha inventou
O original diz: "o ensaio com 12 caminhões reduziu os atrasos; faltam os 40 da serra". A folha diz: "atrasos resolvidos em toda a frota". A diretoria já elogiou a folha por mensagem. Escreva a frase corrigida e a mensagem que você mandaria.
:::
::: solucao
Frase: "no ensaio com 12 caminhões, os atrasos caíram; os 40 da serra ainda não foram testados". Mensagem: "Obrigada pelo retorno. A folha disse mais do que o ensaio mostrou, e eu a corrigi: falta testar a serra, onde o sinal é pior. Isso muda alguma decisão já tomada?".

**Correção, de 0 a 5.** Diz quantos e onde (1). Não troca "caíram" por "resolvidos" (1). Corrige no mesmo dia e assume a autoria (1). Pergunta se alguma decisão se apoiou no erro (2).
:::

**Um degrau acima.** Uma principal confere a cadeia: que frases da diretoria não têm origem em documento nenhum? Uma diretora cria a saída antes do erro. Na hora de anunciar, ela diz "segundo a versão 7", e agradece em público a quem a corrigir.

## Quem alimenta o desenho e não aparece nele
Miceli e colegas passaram dois anos e meio com trabalhadoras e trabalhadores de duas empresas, uma na Argentina e outra na Bulgária, que classificam dados para sistemas de inteligência artificial. A documentação desses projetos vinha pronta de cima. Quando as pessoas que fazem o trabalho puderam opinar, pediram outra coisa: que a informação **voltasse**, com espaço para dizer que uma instrução não funciona, e que o documento trouxesse dados sobre a tarefa, a equipe e o pagamento [@miceli2022, p. 2].

As autorias contam uma falha do próprio estudo, e ela serve de aviso. Os primeiros modelos de documento foram conduzidos pelos gestores das empresas, e saíram com as prioridades deles. Só depois das oficinas com quem trabalha surgiram necessidades que não tinham aparecido [@miceli2022, p. 27].

Um desenho em dois vocabulários tem dois lados. Há outros. Quem dirige o caminhão, quem ordenha e quem atende o telefone quando o pagamento atrasa também têm palavras para as peças. Não é preciso um desenho para cada grupo. É preciso que a tabela de nomes tenha passado pela mão de alguém que não está em nenhuma das duas reuniões.

::: debate Um desenho traduzido ou uma diretoria que aprende a ler?
**A favor da tradução.** O tempo da diretoria é curto e a decisão é dela. Exigir que aprenda o que é uma fila é transferir o trabalho para quem tem menos tempo.

**A favor de ensinar.** Cada tradução é um filtro, e quem traduz ganha poder. Uma presidente que sabe o que é uma fila faz perguntas que nenhuma tabela previu. Cinco minutos por reunião, durante três reuniões, viram conhecimento que fica.

**Em que condição cada lado acerta.** Traduza quando a decisão é pontual ou o público muda sempre. Ensine quando as mesmas pessoas vão decidir sobre o mesmo sistema por anos. A melhor saída costuma ser traduzir e ensinar **uma palavra por reunião**, a que mais apareceu nas perguntas. Nos dois casos, o desenho técnico fica ao alcance de quem quiser ver.
:::

# agora
## Exercícios, da troca de nomes à demonstração
::: exercicio 1. Quantas setas sobram?
Uma escola tem as peças: form-web e api-mat (Matricular aluno), fila-bol (Cobrar mensalidade), worker-bol (Cobrar mensalidade) e db-notas (Registrar notas). Setas: form-web chama api-mat; api-mat publica em fila-bol; fila-bol entrega a worker-bol; api-mat cria ficha em db-notas; worker-bol consulta db-notas. Quantas caixas e quantas setas a direção vê? Escreva cada seta como frase.
:::
::: solucao
Três caixas. Duas setas são internas: form-web para api-mat, e fila-bol para worker-bol. Três atravessam, entre pares diferentes, e aparecem: "Matricular aluno manda a cobrança para Cobrar mensalidade", "Matricular aluno abre a ficha em Registrar notas" e "Cobrar mensalidade consulta Registrar notas".

A última merece uma pergunta antes da reunião: por que a cobrança lê notas? Talvez seja o desconto por desempenho. A troca de nomes tornou visível uma ligação que, em siglas, passaria sem comentário.
:::

::: exercicio 2. O nome promete demais?
Para cada par, diga o que o nome promete e a peça não faz, e proponha um nome ou um aviso: (a) uma peça que tira cópia dos dados toda noite, chamada "Proteger dados"; (b) uma peça que envia mensagem e não confere a entrega, chamada "Avisar cliente"; (c) uma peça que compara nome e documento com uma lista, chamada "Garantir identidade".
:::
::: solucao
(a) Promete segurança em geral. A peça permite recuperar o que existia ontem. "Guardar cópia diária", com o aviso "perde até um dia". (b) Promete que o cliente soube. "Enviar aviso", ou o nome original com "não confirmamos a leitura". (c) "Garantir" é o verbo mais perigoso da lista. "Conferir documento em lista" diz o que acontece.

O padrão: verbos de resultado (proteger, avisar, garantir) escondem o quanto. Verbos de ação mostram. Quando o negócio insiste no verbo de resultado, a terceira coluna da tabela carrega a diferença.
:::

::: exercicio 3. Ache o caminho falso
Capacidades: Receber pedido (P), Atender (A), Entregar (E). Setas entre peças: p1 manda a a1; a1 manda a a2; a3 manda a e1; a2 manda a a3. (a) O desenho da diretoria tem caminho de P a E? Ele é verdadeiro? (b) Retire a seta de a2 para a3 e responda de novo. (c) Que caixa você olharia, e o que faria com ela?
:::
::: solucao
(a) P chega a A, e A chega a E. Embaixo, p1, a1, a2, a3, e1: o caminho existe. (b) O desenho da diretoria **não muda**, porque a seta retirada era interna. O caminho continua lá, e agora é falso: a rota para em a2. (c) A caixa Atender. A entrada é a1 e a saída é a3, e a1 deixou de alcançar a3. Partir em duas, com nomes do negócio, por exemplo "Registrar atendimento" e "Liberar entrega".

O item (b) é o mais importante. Uma mudança interna deixou o desenho da diretoria igual, letra por letra, e mudou o que se pode concluir dele. Comparar os dois desenhos seta por seta não pega isso. Só a pergunta "o que entra influencia o que sai?" pega.
:::

::: exercicio 4. A omissão que tranquiliza
Prove que, se o desenho da diretoria foi feito com a tabela e depois **uma** seta entre caixas foi apagada, pode existir uma consequência real que não aparece. Depois diga quando apagar a seta não esconde nada.
:::
::: solucao
Um exemplo prova a possibilidade. Peças $u$ e $v$, em caixas diferentes $A$ e $B$, com a única seta $(u, v)$. O desenho tem a seta de $A$ para $B$. Apagada, $A$ não alcança $B$ em cima, e $u$ alcança $v$ embaixo.

Apagar a seta de $A$ para $B$ não esconde consequência quando ainda existe outro caminho de $A$ até $B$ no desenho. Toda conclusão do tipo "alcança" continua a mesma, porque qualquer caminho que usasse a seta apagada pode usar o outro. É o que se faz ao desenhar só as ligações que não se deduzem das demais. Mesmo nesse caso algo se perde: o leitor deixa de saber que a ligação é direta. Escreva isso no rodapé, se importar.
:::

::: exercicio 5. A condição é necessária?
O teorema diz: se toda entrada alcança toda saída em cada caixa do meio, não há caminho falso. Dê um exemplo em que a condição **falha** e ainda assim nenhum caminho do desenho de cima é falso.
:::
::: solucao
Caixas $A = \{a\}$, $B = \{b_1, b_2\}$ e $C = \{c\}$. Setas: $a$ para $b_1$, $b_2$ para $c$, e $a$ para $c$ direto. A caixa $B$ tem entrada $b_1$ e saída $b_2$, sem ligação entre elas: a condição falha. Os caminhos de cima são $A$ a $B$, $B$ a $C$ e $A$ a $C$. Embaixo, $a$ alcança $b_1$; $b_2$ alcança $c$; e $a$ alcança $c$ pela seta direta. Todos verdadeiros.

O exemplo mostra como usar a condição: ela dispara um alerta, e uma pessoa verifica. Tratar o alerta como erro faria partir caixas sem necessidade.
:::

::: exercicio 6. Traduza o corte
Reescreva para a diretoria, em até duas frases, sem jargão e sem perder o que importa: "Failover automático do db-prod desabilitado temporariamente; restore validado em homologação; janela de manutenção reaprovada".
:::
::: solucao
Uma versão boa: "Desligamos, por enquanto, a troca automática para o banco de reserva. Se o principal cair, alguém precisa agir à mão, e o tempo até voltar ainda não foi medido no sistema de verdade".

O que ela faz: diz o que **sumiu**, diz a consequência e diz o que não se sabe. "Restore validado em homologação" virou a segunda parte da segunda frase, porque o ensaio foi em outro ambiente. "Janela reaprovada" saiu: não muda nada para quem decide.

Uma versão ruim, e comum: "Backup validado e manutenção aprovada". Cada palavra tem algo por trás, e a proteção retirada desapareceu. É a linha da cápsula, em outra empresa.
:::

## Um caso de qualificação: a ponte que a diretoria não viu
::: exercicio 7. O parecer sobre as duas folhas
Uma cooperativa de crédito fictícia, a Vale do Sal, decide se vai desligar por doze horas o sistema "Cadastro de associados" para uma mudança. A diretoria recebeu um desenho com quatro caixas em linha: Cadastro, Análise, Crédito e Cobrança. Ela aprovou a parada "porque só o Cadastro para". Na noite da mudança, a Cobrança enviou 1.900 boletos com endereço em branco.

A comissão recebeu:

1. O desenho técnico tem 23 peças e uma seta de db-cad, do Cadastro, direto para o gerador de boletos, da Cobrança. No desenho da diretoria, ela não aparece.
2. Quem fez o desenho escreveu em um e-mail: "tirei a seta Cadastro-Cobrança porque cruzava tudo e ficava feio".
3. O desenho mostra Cadastro, Análise, Crédito, Cobrança em sequência. A diretora de riscos diz: "se eu seguisse as setas, chegaria à Cobrança. Me disseram que era só a ordem do processo".
4. Uma analista da cobrança avisou, dois dias antes, em um grupo de mensagens: "boleto puxa endereço na hora". Ninguém respondeu.
5. A gerência propõe que, de agora em diante, a diretoria receba o desenho técnico completo.
6. Um fornecedor propõe gerar o desenho da diretoria automaticamente, todo dia.

Escreva um parecer de uma página: o que falhou em cada desenho, o que responder às duas propostas, e que regra adotar. Diga o que ainda falta saber.
:::
::: solucao Uma resposta defensável, comentada
**O que falhou.** Duas coisas, e elas se somam. Uma seta entre caixas foi apagada por estética, sem aviso. E as setas que ficaram tinham dois sentidos possíveis: ordem do processo ou dependência. A diretora leu dependência, perguntou, e recebeu a resposta de que era ordem. A resposta estava certa para as setas desenhadas e deixou de fora a que tinha sido apagada. Se as setas tivessem verbo, "Cadastro *fornece endereço a* Cobrança" seria a mais importante da folha.

Pelo teorema, apagar aquela seta só seria inofensivo se outro caminho de **dependência** ligasse as duas caixas. Havia um caminho desenhado, e ele foi declarado como sendo de outra natureza.

**À proposta de entregar o desenho completo.** Vinte e três peças dariam à diretoria a seta que faltou, no meio de dezenas de outras. A informação existiria, e a chance de alguém notá-la em uma reunião é pequena. A diretora de riscos já tinha feito a pergunta certa com quatro caixas. O problema foi a resposta. Deixe o completo no anexo, com o nome de quem o explica.

**À proposta de gerar todo dia.** Um programa não apagaria a seta por estética, o que é um ganho real. Ele depende da tabela de nomes, que precisa de gente, e não sabe dizer se a seta é ordem ou dependência se ninguém escrever. Teste primeiro com esta mudança: o desenho gerado teria mostrado Cadastro ligado à Cobrança?

**A regra.** Quatro linhas. Toda seta tem verbo. Toda omissão vai para o rodapé, com o motivo. Antes de aprovar uma parada, alguém de cada caixa **atingida ou vizinha** responde "o que acontece com você?". E a folha da diretoria é conferida por quem opera, e não só por quem desenha.

**Pessoas.** A analista da cobrança sabia, e o aviso dela não tinha para onde ir. O parecer pede um canal, e não um elogio. Quem apagou a seta seguiu um conselho comum, o de limpar o desenho. A falha é da regra que não existia. E os 1.900 associados precisam ser avisados, com um prazo que não os prejudique.

**O que falta saber.** Se houve outra seta apagada. Quantos boletos venceram antes da correção. Quem respondeu à diretora, e com base em que desenho.

**Outra resposta boa discordaria** sobre o anexo. Em decisões de parada, a diretoria poderia receber uma **terceira** folha: só as caixas e setas ligadas à que vai parar, com todas as peças. É uma visão a mais, com um uso só, e talvez seja a certa.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Diagnóstico | "Faltou comunicação" | Aponta a seta apagada | Separa a omissão do duplo sentido das setas |
| Proposta da gerência | Aceita, por ser "transparente" | Mostra que completo não é o mesmo que lido | Propõe onde o completo ajuda |
| Proposta do fornecedor | Aceita ou recusa em bloco | Diz do que o programa depende | Usa o próprio incidente como teste |
| Regra | "Revisar melhor" | Verbo e rodapé | Inclui a conferência por quem é atingido |
| Pessoas | Procura culpa | Menciona a analista | Dá destino ao aviso e cuida dos associados |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Um rodapé com "o que este desenho não mostra" reduz conclusões falsas em quem decide?

**Método.** Prepare um desenho de quatro caixas com um caminho falso e uma seta omitida. Sorteie os participantes em três grupos: desenho sem aviso, desenho com o rodapé, e desenho com o rodapé mais a caixa partida em duas. Faça a todos as mesmas seis perguntas do tipo "se isto parar, aquilo é atingido?", com as opções sim, não e "não dá para saber por aqui".

**Dado.** Acertos por tipo de pergunta, uso da terceira opção e confiança declarada em cada resposta.

**Análise.** O resultado que interessa é a confiança nas respostas **erradas**. Um rodapé que diminui a confiança sem aumentar o acerto ainda ajuda, porque leva a pessoa a perguntar.

**Ameaças à validade.** Quem participa de experimento lê rodapé mais do que quem está em reunião. Repita uma parte com o desenho projetado por um minuto. Estudantes não decidem sobre dinheiro; inclua gente que decide, mesmo que seja pouca. E três grupos pedem uma amostra maior: com um efeito médio, cerca de 53 pessoas por grupo, com 80% de poder e teste de 5%.

**Ética.** Empresa e dados fictícios. Resultados individuais não vão para chefias.

# lembrar
## O que está firme, o que foi medido e o que é conselho
**Firme, porque é prova.** Um desenho tirado de uma tabela, sem omissões, nunca esconde uma consequência. Ele pode inventar uma. Se cada caixa do meio deixa passar da entrada à saída, não inventa. Resumir em dois passos dá o mesmo que resumir de uma vez, enquanto ninguém omitir nada.

**Medido, com limites.** Uma figura aumentou a atenção, a concordância e a lembrança de gestores, e não o entendimento. Esconder partes de um processo em outras folhas atrapalhou a leitura. O traço de um mapa mudou a rota escolhida até por quem o usava sempre. Cerca de dois terços dos entrevistados em estações achavam que o mapa era fiel à cidade.

**Conselho de quem faz.** As colunas extras da tabela, os testes do nome, o ensaio de um minuto e a regra de dizer o que sumiu são propostas desta aula, apoiadas nesses estudos e no caso da cápsula.

**Sem medida que tenhamos encontrado.** Se uma diretoria que recebe um desenho traduzido decide melhor do que uma que recebe o técnico, em empresas reais. O experimento com gestores mediu reação e memória, e não a qualidade da decisão.

## A discussão de fundo: o que a diretoria tem o direito de não saber?
Uma posição diz que o desenho de cima deve conter só o necessário para decidir. Tudo a mais é ruído, e cobrar que a diretoria leia o resto é transferir responsabilidade.

Outra diz que quem escolhe o necessário já decidiu metade. A linha da cápsula era, para quem a escreveu, o necessário. O corte da seta feia também.

A saída desta aula fica no meio, com um critério assimétrico. Sobre o que **funciona**, resuma à vontade. Sobre o que **deixou de proteger**, o que não foi testado e o que foi cortado do desenho, avise sempre, com poucas palavras. O silêncio de quem recebe só pode ser lido como concordância se a pessoa sabia o que havia para perguntar.

## Três perguntas abertas
::: aberto O desenho para gestores melhora a decisão ou só o clima?
**Por que está aberta:** o experimento com 76 gestores encontrou mais concordância e melhor avaliação de quem apresenta, sem diferença no entendimento [@kernbach2014].
**Método:** a mesma decisão, com uma resposta melhor que a outra segundo um critério fixado antes, apresentada com desenho traduzido, desenho técnico ou texto.
**Ameaça:** casos com resposta certa são raros em estratégia. **O que mudaria a conclusão:** acerto maior com o desenho, e não só mais acordo.
:::

::: aberto Quando a folha única vence a hierarquia?
**Por que está aberta:** a revisão de 2025 descreve resultados mistos sobre dividir modelos em partes, com duas forças que puxam para lados opostos [@moller2025].
**Método:** variar quantas folhas a resposta exige, de uma a quatro, e achar o ponto em que o resumo deixa de ajudar.
**Ameaça:** ferramentas com zoom mudam o custo de ir e voltar. **O que mudaria a conclusão:** um zoom bem feito que apague a desvantagem.
:::

::: aberto Quem deve ter a palavra final sobre os nomes?
**Por que está aberta:** Miceli e colegas mostram que o documento muda quando quem trabalha participa [@miceli2022, p. 27], e Comi e Vaara, que o desenho pode esconder divergência [@comi2022]. Não encontramos estudo que compare nomes escolhidos pela direção, pela equipe e por quem usa.
**Método:** três tabelas para o mesmo sistema, feitas em separado; depois, medir em qual delas mais pessoas de cada grupo apontam a caixa certa diante de um problema.
**Ameaça:** nomes já em uso têm vantagem. **O que mudaria a conclusão:** três tabelas quase iguais.
:::

## O que faria esta aula mudar de conselho
Se um estudo mostrasse que diretorias decidem melhor com o desenho técnico, depois de um treino curto, a tradução viraria uma etapa provisória. E, se programas passarem a responder "se isto parar, o que mais para?" direto do sistema, o desenho perde essa função e fica com outra: mostrar do que se está falando. A tabela de nomes continua necessária nos dois futuros, porque alguém precisa ligar a palavra da pergunta à peça certa.

## Leve isto para a segunda-feira
1. Pegue o último desenho mostrado à diretoria. Para cada caixa, escreva as peças por trás. Uma caixa sem peça é uma promessa: marque "previsto".
2. Para cada caixa do meio, pergunte: o que entra aqui influencia tudo o que sai?
3. Procure no desenho os verbos de resultado: garantir, proteger, avisar. Escreva ao lado o que a peça não faz.
4. Acrescente um rodapé com três linhas: de onde saiu, em que data e o que não mostra.
5. Releia o último aviso que você mandou para cima. Alguma proteção sumiu e virou "ajuste"? Mande a frase completa hoje.

**Quando não usar.** Se a diretoria tem três pessoas que cresceram na área técnica, um desenho serve para todos, e a tabela é trabalho à toa. Em um incidente, ninguém deve parar para desenhar: use as frases do desafio da primeira passada. E, se a decisão não depende de como as partes se ligam, como escolher entre dois preços, um desenho atrapalha. Leve uma tabela.
