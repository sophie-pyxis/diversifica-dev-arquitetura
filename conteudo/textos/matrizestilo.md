# ideia
## A matriz responde a uma pergunta menor do que parece
A ata do Ipê diz "venceu módulos, 30 a 29". Parece uma resposta sobre arquitetura. É uma resposta sobre a ata: *com estes pesos e estas notas, qual soma é maior?* O caminho entre as duas coisas tem três trabalhos diferentes, e a mesma tabela costuma ser usada para os três.

| Trabalho | A pergunta | O que ele produz | O erro típico |
|---|---|---|---|
| Eliminar | Que opção quebra uma condição que não se negocia? | Uma lista menor | Dar nota para a condição, e deixá-la ser compensada |
| Ordenar | Com o que combinamos, quem soma mais? | Uma ordem e uma distância | Ler a ordem e esquecer a distância |
| Testar | Quanto precisamos ter errado para a ordem mudar? | Uma lista curta do que falta saber | Mexer em um número só e dizer "é firme" |

A [aula:tradeoff] trata do segundo trabalho por dentro: o que o peso quer dizer, por que uma opção dominada nunca vence, como um concorrente ruim troca o vencedor e em que peso, sozinho, a escolha vira. Aqui essas contas são ponto de partida. O assunto desta aula é o terceiro trabalho, quando as linhas da tabela são **estilos** e alguém precisa decidir se confia no resultado.

## Firme não quer dizer certa
Uma escolha pode resistir a todas as mudanças de peso e estar errada, porque faltou um critério. Outra pode virar com um sopro e ser ótima, porque as duas primeiras colocadas são igualmente boas. As duas palavras precisam andar separadas.

::: definicao Folga, pior caso e escolha firme
A **folga** é a diferença entre o total da primeira colocada e o da segunda. O **pior caso**, para um tamanho de erro combinado antes, é a menor folga que se consegue quando todos os números erram ao mesmo tempo, dentro desse tamanho, contra a primeira. A escolha é **firme para aquele erro** quando a folga no pior caso ainda é positiva.
:::

Repare no "para aquele erro". Dizer "a escolha é firme" sem dizer firme contra o quê é dizer pouco. "Firme para um erro de meio ponto em cada nota" é uma frase que alguém pode contestar.

Há outra confusão de nomes, e ela atrapalha a conversa com quem faz modelos em outras áreas. Andrea Saltelli e colegas separam duas perguntas. A **análise de incerteza** pergunta quanto o resultado é incerto. A **análise de sensibilidade** pergunta **quais** entradas são responsáveis por essa incerteza [@saltelli2019, p. 2-3]. Em economia, notam eles, o segundo nome é usado para a primeira pergunta [@saltelli2019, p. 10]. Em reuniões de arquitetura também. A frase da aula, "mexa nos pesos e veja se muda", mistura as duas, e isso não é grave desde que as duas sejam feitas: primeiro *muda?*, depois *por causa de quem?*.

## Uma linha de estilo é um tipo estranho de linha
Uma tabela de notebooks compara objetos prontos, que excluem uns aos outros e já foram medidos. Uma tabela de estilos não tem nenhuma dessas três garantias.

**Os estilos não se excluem.** Dá para ter módulos por dentro e um aviso por evento em uma borda. [aula:outrosestilos] mostra a conta de escolher por parte. Antes de comparar três linhas, pergunte se a quarta, uma mistura com fronteira escrita, não seria a melhor.

**A nota não é do estilo.** O 1 em operação que os serviços receberam descreve a rede Ipê de hoje, sem plantão. Em uma empresa com plantão e esteira prontos, o mesmo estilo receberia 3. Quem copia a nota de um catálogo copia a empresa de outra pessoa. O que há por trás dessas notas prontas está em [aula:estilos].

**A nota é uma promessa.** Mikael Svahnberg e Claes Wohlin insistem em duas palavras ao apresentar o método deles: o que se mede é o potencial **percebido**. O desenho detalhado, a implementação e até a organização da equipe podem afastar o sistema do que o estilo prometia [@svahnberg2005, p. 4-5 do arquivo].

Daí sai a primeira regra prática da aula. **Não ponha na linha o nome de um estilo. Ponha um desenho concreto, com a equipe que vai cuidar dele.** "Serviços" não tem nota de operação. "Quatro serviços no provedor que já usamos, cuidados por Omar e mais uma pessoa, sem plantão até março" tem.

## Vinte anos de tentativas de automatizar a escolha
A vontade de transformar a escolha de estilo em cálculo é antiga, e o que cada tentativa acrescentou ajuda a ver o que ficou faltando.

| Trabalho | O que acrescenta à soma | Como os números nascem |
|---|---|---|
| Svahnberg e colegas, Suécia, 2003 | Medir a discordância e usá-la como pauta de reunião [@svahnberg2003] | Comparação aos pares, por profissionais |
| Babu e colegas, Índia, 2010 | Deixar os critérios influenciarem uns aos outros, com uma rede em vez de uma árvore [@babu2010, p. 1-3] | Questionário pela internet [@babu2010, p. 5] |
| Santos, Universidade Federal do Rio de Janeiro, 2020 | Mudar os pesos conforme o perfil de quem pergunta, para achar o serviço mais crítico [@santos2020] | Vários critérios, comparados aos pares |

Todos chamam o resultado de apoio à decisão, e o primeiro é o mais cuidadoso com isso: a recomendação serve para acender a conversa, e não deve ser usada sem reflexão [@svahnberg2005, p. 4 do arquivo]. Nas partes que lemos dos três, a avaliação para no momento da escolha. Nenhuma volta anos depois para perguntar se o sistema escolhido se comportou como a nota dizia. A ausência é compreensível, porque o estudo levaria anos. Ela também limita o que se pode prometer: **a matriz organiza um julgamento, e ninguém mostrou que ela o melhora**. A [aula:tradeoff] reúne o pouco que se mediu.

## O que uma boa matriz entrega
Ela entrega três frases, e só a primeira tem um vencedor.

1. "Com o que combinamos, módulos ficam na frente por um ponto."
2. "A ordem troca se a entrega pesar 6, se a operação pesar 2, ou se qualquer nota dos módulos estiver um ponto alta demais."
3. "O que mais vale descobrir é quantos dias uma mudança espera, porque isso decide o peso da entrega."

A segunda frase tem uma surpresa. Estela perguntou pela entrega, e todo mundo olhou para a entrega. Ninguém perguntou pelo peso da operação, que Omar defendeu. Ele também está a um ponto da virada. A próxima parte começa por aí.

# imagine
## Os dois apartamentos ensinam a pergunta e escondem quem vai morar
**Onde a comparação acerta.** O valor do silêncio não estava na planilha nem na cabeça da pessoa. Apareceu quando ela viu que a escolha dependia dele. É o melhor serviço que uma matriz presta: transformar "não sei qual" em "não sei quanto vale o silêncio".

**Onde ela engana.** Um apartamento pode ser visitado antes. Você fecha a janela e escuta. Um estilo só mostra o barulho depois de meses de obra. O equivalente da visita é um experimento pequeno, e a parte "Quebre de propósito" discute o que ele consegue e o que não consegue responder.

**O que ela esconde.** Quem escolhe o apartamento dorme nele. No Ipê, Estela aprova o peso, Omar acorda com o telefone e Graça olha para a pessoa doente enquanto a tela gira. São três silêncios diferentes, e a planilha tem uma coluna só.

# preveja
## Mexer em um peso por vez parece prudente e deixa quase tudo de fora
Antes de ler, preveja. As notas do Ipê ficam paradas. Cada um dos três pesos pode subir 1, descer 1 ou ficar. São 27 combinações. Em quantas os módulos continuam na frente?

Quem só mexe em um de cada vez vê seis casos, além do inicial.

| Peso que muda | Desce 1 | Sobe 1 |
|---|---|---|
| Entrega, hoje 5 | módulos, por 3 | **serviços, por 1** |
| Operação, hoje 3 | **serviços, por 2** | módulos, por 4 |
| Rapidez, hoje 2 | empate | módulos, por 2 |

Dois casos viram e um empata. O programa conta os 27.

```python rodar
from itertools import product

pesos = (5, 3, 2)
modulos, servicos = (2, 4, 4), (4, 1, 3)


def folga(w):
    return sum(p * (a - b) for p, a, b in zip(w, modulos, servicos))


def contar(passo):
    placar = {"módulos": 0, "empate": 0, "serviços": 0}
    for troca in product((-passo, 0, passo), repeat=3):
        f = folga([p + t for p, t in zip(pesos, troca)])
        nome = "módulos" if f > 0 else "serviços" if f < 0 else "empate"
        placar[nome] += 1
    return placar


print("um ponto:  ", contar(1))
print("meio ponto:", contar(0.5))
```

Com um ponto, os módulos ficam na frente em 15 de 27. A imagem de "só vira se a entrega pesar 6" era otimista: ela via um corredor, e o prédio tem outros andares.

O hábito de mexer em um por vez é comum entre gente muito treinada. Saltelli e colegas leram os 280 artigos mais citados sobre análise de sensibilidade em 19 áreas, publicados entre 2012 e 2017. Nas análises de sensibilidade, 42% moviam uma entrada de cada vez [@saltelli2019, p. 18-22]. Eles listam os motivos, e vários são simpáticos: a pessoa confia no ponto de partida, e, se só uma coisa mudou, fica claro o que causou o efeito. Há um menos simpático. Mexer em tudo pode mostrar um resultado largo demais, que o dono do problema não quer ouvir [@saltelli2019, p. 12-13].

Os autores fazem uma ressalva que nos interessa muito: se o modelo for linear, um de cada vez é suficiente [@saltelli2019, p. 23]. A soma com pesos é linear nos pesos. Então por que falhou aqui? Porque a nossa pergunta não é "quanto muda a folga". É "quem vence", e **vencer é um sinal, e não uma quantidade**. Pequenos efeitos que sozinhos não viram nada viram juntos. A boa notícia é que, por ser linear, há um atalho exato, e a parte "Linha a linha" o demonstra.

## As notas começam a concordar com a favorita antes de a sala perceber
Imagine que as notas do Ipê foram dadas nesta ordem: primeiro, tudo sobre módulos; depois, tudo sobre serviços. Na segunda rodada, alguém já tinha simpatia pelos módulos. Isso mexe nas notas?

Dan Simon, Daniel Krawczyk e Keith Holyoak deram a voluntários a escolha entre duas ofertas de emprego e mediram, antes, durante e depois, quanto cada característica agradava. As preferências foram mudando para combinar com a escolha. As características da oferta vencedora passaram a valer mais do que valiam no começo, e as da perdedora, menos. E a mudança veio **antes** do compromisso com a escolha [@simon2004].

Traduza para a sala. A pessoa não falsifica a nota. Ela passa a achar, com sinceridade, que rapidez importa um pouco mais, porque a opção de que está gostando é rápida. Pesos e notas deixam de ser entradas da decisão e viram parte dela.

Edward Russo reúne os estudos sobre essa distorção e traz duas informações úteis. A primeira: as pessoas não percebem. Quando ele explicou o efeito aos participantes e pediu que estimassem o próprio, a estimativa não teve quase nenhuma relação com o tamanho real [@russo2018]. A segunda: há dois jeitos de reduzi-lo em parte. Mostrar toda a informação de uma vez, em vez de em fila. E avaliar cada dado **antes** e em separado da decisão que ele vai alimentar [@russo2018].

Uma cautela de método. Martine Nurek e Olga Kostopoulou pediram a 50 médicas e médicos de família que pensassem em voz alta diante de casos. O apoio verbal ao diagnóstico favorito não mudou com o tipo de escala usada, e a crítica ao rival mudou [@nurek2016]. O efeito existe, e o jeito de medir também empurra o resultado.

Para a nossa folha, isso vira quatro regras baratas. A ligação com arquitetura é da aula, e nenhum desses estudos a testou.

1. **Preencha por coluna.** Dê a nota de operação dos três estilos, depois a de rapidez dos três. Quem preenche por linha constrói uma favorita.
2. **Degraus e pesos antes das notas, e nenhum total na tela até o fim.** Quem já viu o total sabe que peso o faria mudar. A ordem é discutível, e a parte "Linha a linha" explica por quê.
3. **Escreva sozinho, mostre junto.** A média de quatro notas iguais ditas em voz alta é a nota da primeira pessoa que falou.
4. **Escreva o que faria a nota ser outra.** "Dei 1 em operação porque não há plantão" pode ser conferido. "Dei 1" não pode.

## Especialistas não concordam sobre os estilos, e o desacordo tem endereço
Outra previsão que falha: "chamando gente experiente, as notas vão bater".

No estudo de Svahnberg e Wohlin, oito especialistas compararam cinco estilos em seis qualidades. Houve concordância, na maior parte, sobre três dos estilos e três das qualidades. Em manutenção e confiabilidade, houve sobretudo discordância [@svahnberg2005, p. 15 do arquivo]. [aula:outrosestilos] conta o caso do microkernel, o estilo que mais dividiu o grupo.

O que faz esse estudo valer a leitura é o destino do desacordo. Os autores não tiram a média e seguem. Eles usam a dispersão para achar **onde** conversar. No lugar de "discutimos a matriz por duas horas", a reunião recebe uma lista curta: esta nota, deste estilo, dividiu a sala.

A mesma ideia foi testada com uma empresa. A Danaher Motion Särö, na Suécia, faz programas para veículos que transportam cargas sozinhos em fábricas. Treze profissionais compararam três arquiteturas candidatas em cinco qualidades. Cada pessoa gastou cerca de uma hora com o questionário e três horas na reunião [@svahnberg2003, p. 9-11 do arquivo]. São 52 horas de trabalho, somando todo mundo.

A reunião tratou de vinte questões. Dez tinham saído de uma fórmula que mede a dispersão das respostas, e foram essas que renderam conversa. As outras dez, escolhidas olhando os gráficos, em geral tinham uma ou duas pessoas fora da maioria e acabaram em um comentário. Várias questões viraram investigação. E houve uma surpresa: a arquitetura C, que ninguém esperava ver tão bem, abriu a discussão sobre combinar partes dela com a B, a primeira colocada [@svahnberg2003, p. 11 do arquivo].

É um caso só, contado por quem criou o método, e a confiança das pessoas aumentou, o que não mostra que a escolha foi boa. Guarde o desenho da reunião. O produto mais útil da matriz foi a pauta.

# rodar
## O mapa de todos os pesos cabe em uma folha
A reunião discutiu um peso. Dá para olhar todos de uma vez. Suponha que a sala tenha dez pontos para repartir entre os três critérios, com pelo menos um para cada. São 36 repartições. O desenho mostra quem vence em cada uma.

```svg alt="Mapa em triângulo com 36 repartições de dez pontos. Módulos vencem em 27, à esquerda e no alto. Serviços vencem em 8, no canto de baixo à direita. Uma é empate. A ata, com entrega 5 e operação 3, está encostada na fronteira" legenda="Para a direita, a entrega pesa mais. Para cima, a operação. A rapidez fica com o que sobra dos dez pontos. Veja a que distância da fronteira está a moldura."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">operação</text><text x="26" y="56" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><rect x="44" y="36" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="56" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><text x="26" y="88" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><rect x="44" y="68" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="88" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="68" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="88" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><text x="26" y="120" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><rect x="44" y="100" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="120" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="100" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="120" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="128" y="100" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="147" y="120" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><text x="26" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><rect x="44" y="132" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="152" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="132" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="152" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="128" y="132" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="147" y="152" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="170" y="132" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="189" y="152" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><text x="26" y="184" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="44" y="164" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="184" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="164" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="184" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="128" y="164" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="147" y="184" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="170" y="164" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="189" y="184" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="212" y="164" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="231" y="184" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><text x="26" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="44" y="196" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="216" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="196" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="216" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="128" y="196" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="147" y="216" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="170" y="196" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="189" y="216" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="212" y="196" width="38" height="28" rx="5" fill="#173a30" stroke="#facc15" stroke-width="4"/><text x="231" y="216" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="254" y="196" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="273" y="216" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><text x="26" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="44" y="228" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="248" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="228" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="248" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="128" y="228" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="147" y="248" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="170" y="228" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="189" y="248" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="212" y="228" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="231" y="248" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><rect x="254" y="228" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="273" y="248" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><rect x="296" y="228" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="315" y="248" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><text x="26" y="280" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="44" y="260" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="280" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="260" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="280" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="128" y="260" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="147" y="280" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="170" y="260" width="38" height="28" rx="5" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="189" y="280" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">=</text><rect x="212" y="260" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="231" y="280" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><rect x="254" y="260" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="273" y="280" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><rect x="296" y="260" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="315" y="280" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><rect x="338" y="260" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="357" y="280" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><text x="63" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="105" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="147" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="189" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="231" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="273" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="315" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><text x="357" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="212" y="334" font-size="15" fill="#a9b7c6" text-anchor="middle">entrega</text><text x="388" y="60" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">M: módulos, 27</text><text x="388" y="84" font-size="15" fill="#f472b6" text-anchor="end" font-weight="700">S: serviços, 8</text><text x="388" y="108" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">moldura: a ata</text></svg>
```

Os módulos vencem em 27, os serviços em 8, e uma é empate. Os eventos não aparecem em nenhuma: são piores do que os serviços nos três critérios, e uma opção assim nunca vence.

O mapa diz três coisas que a soma não dizia.

**Onde a sala está.** A ata do Ipê (5, 3, 2) fica encostada na fronteira. Outra empresa, com pesos (3, 5, 2), estaria bem dentro da área dos módulos, e a mesma ata, com as mesmas notas, mereceria outra confiança.

**Para que lado fica a virada.** Dali, mover um ponto leva aos serviços de três jeitos: da operação para a entrega, da rapidez para a entrega, ou da operação para a rapidez. Em dois dos três, quem perde o ponto é a operação. Quem a defende segura a escolha. Omar deveria saber disso antes de sair para atender uma ligação.

**O que não adianta discutir.** Nenhuma repartição favorece os eventos. Se alguém na sala ainda acredita neles, o assunto é a nota, ou um critério que falta, e não o peso. No Ipê falta mesmo: ninguém pôs na folha "quantos sistemas novos vão querer saber de cada venda".

Não leia 27 em 36 como 75% de chance de acerto. A contagem trata todas as repartições como igualmente razoáveis, e a direção não acha isso. O mapa mostra **posição**, e não probabilidade.

## Quatro pessoas, quatro mapas, uma média que esconde a briga
Peça a cada pessoa da reunião que reparta os dez pontos sozinha. Os números são inventados, no espírito das falas de cada uma.

| Quem | Entrega | Operação | Rapidez | Quem vence | Por quanto |
|---|---|---|---|---|---|
| Estela, direção | 7 | 1 | 2 | serviços | 9 |
| Omar, operação | 2 | 7 | 1 | módulos | 18 |
| Lian, equipe 2 | 6 | 2 | 2 | serviços | 4 |
| Graça, balcão | 2 | 2 | 6 | módulos | 8 |
| **Média** | 4,25 | 3 | 2,75 | módulos | 3,25 |

A média entrega os módulos com alguma folga. A sala está dividida ao meio. Quem leva para a diretoria só a última linha está dizendo a verdade sobre a conta e escondendo a reunião.

Repare em quem decide o tamanho da folga. Omar sozinho pesa mais no resultado do que Estela e Lian juntos, porque a distância dele é maior. Não é injusto por si. É algo que o grupo precisa ver. Mostre as quatro linhas e faça uma pergunta por pessoa: *o que você sabe que os outros não sabem?* Lian sabe que a parte dele ficou pronta em uma terça e saiu na outra sexta. Esse é o dado que faltava, e nenhuma média o traria.

## Um ponto de folga não sobrevive ao arredondamento
Graça deu 4 em rapidez aos módulos. Se a escala tivesse casas decimais, ela talvez dissesse 3,7, ou 4,3. Todo número inteiro da folha esconde um arredondamento de até meio ponto para cada lado. Isso já é erro, mesmo que ninguém tenha errado nada.

Suponha que as notas verdadeiras estejam em qualquer lugar dessa faixa, com a mesma chance, e que uma não tenha relação com a outra. Os pesos ficam parados. Quantas vezes a primeira colocada na folha é mesmo a primeira?

```python rodar
from collections import Counter

pesos = (5, 3, 2)
# desvio de uma nota, em vigésimos: -0,45 até +0,45
desvios = range(-9, 10, 2)


def soma_dos_erros():
    dist = Counter({0: 1.0})
    for p in pesos:
        for sinal in (1, -1):  # nota de uma, nota da outra
            nova = Counter()
            for v, chance in dist.items():
                for d in desvios:
                    nova[v + sinal * p * d] += chance / 10
            dist = nova
    return dist


erros = soma_dos_erros()
for folga in (1, 2, 3, 4, 5, 6):
    firme = sum(c for v, c in erros.items() if 20 * folga + v > 0)
    print(f"folga {folga}: na frente de verdade em {100 * firme:.0f}% das vezes")
```

```svg alt="Barras. Com folga de 1 ponto, 64 por cento. Com 2, 77. Com 3, 87. Com 4, 94. Com 5, 98. Com 6, 99. A linha tracejada marca 50" legenda="Compare a primeira barra com a linha da moeda. Em verde, as folgas que passam de 90%. Resultado do programa acima, para os pesos 5, 3 e 2."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">na frente de verdade, em %</text><path d="M20 226H388" stroke="#a9b7c6" stroke-width="2"/><rect x="28" y="111" width="48" height="115" fill="#fb8b8b"/><text x="52" y="132.8" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">64</text><text x="52" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="88" y="87" width="48" height="139" fill="#fb8b8b"/><text x="112" y="109.4" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">77</text><text x="112" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="148" y="69" width="48" height="157" fill="#fb8b8b"/><text x="172" y="91.4" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">87</text><text x="172" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="208" y="57" width="48" height="169" fill="#34d399"/><text x="232" y="78.79999999999998" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">94</text><text x="232" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><rect x="268" y="50" width="48" height="176" fill="#34d399"/><text x="292" y="71.6" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">98</text><text x="292" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><rect x="328" y="48" width="48" height="178" fill="#34d399"/><text x="352" y="69.79999999999998" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">99</text><text x="352" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><path d="M20 136H388" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">folga na folha, em pontos</text><text x="200" y="292" font-size="15" fill="#facc15" text-anchor="middle">linha tracejada: cara ou coroa, 50</text></svg>
```

Com um ponto de folga, a primeira colocada está mesmo na frente em 64% das vezes. É pouco melhor do que uma moeda. Para passar de 90%, a folga precisa ser de quatro pontos, em um total de trinta.

A suposição de independência é generosa. Se a mesma pessoa deu todas as notas e gosta de módulos, os erros vão para o mesmo lado, e a conta piora. Por isso o número serve de **piso de desconfiança**: abaixo de quatro pontos, nestes pesos, trate como empate, seja quem for que tenha preenchido.

Com outros pesos, o limite muda, e dá para achá-lo sem programa. Cada nota arredondada tem uma incerteza com variância $1/12$. A folga junta duas notas por critério, multiplicadas pelo peso, e as variâncias se somam:

$$ \sigma = \sqrt{2 \cdot \frac{1}{12} \sum_k w_k^2} = \sqrt{\frac{\sum_k w_k^2}{6}} $$

Para o Ipê, $\sum_k w_k^2 = 25 + 9 + 4 = 38$, e $\sigma \approx 2{,}5$. Se a soma dos erros se comporta mais ou menos como uma curva em sino, 90% de segurança pedem uma folga de $1{,}28\,\sigma \approx 3{,}2$. Como a folha só tem folgas inteiras, o limite é 4, o mesmo que o programa achou.

A fórmula conta outra coisa. Com cinco critérios de peso 2, a soma dos pesos continua 10, e $\sigma$ cai para 1,8. **Repartir a decisão em mais critérios diferentes reduz o ruído do arredondamento.** Só o do arredondamento. Se quem preencheu gosta de módulos e deu 0,3 a mais em cada nota deles, a folga ganha $0{,}3 \times 10 = 3$ pontos com três critérios ou com trinta. O erro sem direção se cancela quando se soma. O erro com direção se acumula. Por isso a matriz de quarenta linhas passa uma sensação de precisão que não tem: ela limpou o erro pequeno e guardou o grande.

Há ainda um efeito de escolher a maior entre várias. Com muitas opções quase iguais, a primeira colocada tende a ser a que teve sorte nas notas, e o total dela decepciona depois. [aula:adrmodelo] mostra a conta.

O que fazer com um empate declarado está na primeira passada: escolher o mais barato de desfazer e combinar a medida. O que esta conta acrescenta é o limite, escrito antes. "Empate é tudo o que ficar abaixo de quatro" vale se foi combinado antes da soma. Depois, é defesa.

## A mesma média, a mesma folga, e só em uma delas vale a pena medir
Estela perguntou quantos dias uma mudança espera. Duas semanas de medição atrasam a obra. Valem a pena? A matriz não responde, porque trata a incerteza como distância até a virada. Falta o outro lado: **quanto se perde se a escolha estiver errada**.

Ponha dinheiro. Os números são inventados, em milhares de reais por ano. Cada dia de espera por mudança custa 24. Ficar com módulos custa $24 \times D$, em que $D$ é a espera média. Ir para serviços custa 120, com plantão e esteira, qualquer que seja a espera. As duas empatam em $D = 5$, que é o limite que Estela pôs na ata.

Agora imagine duas empresas. As duas acreditam que a espera média é de 4,9 dias. As duas têm módulos na frente por 2,4.

| | O que cada uma acredita | Módulos, em média | Se soubesse antes | Quanto vale saber |
|---|---|---|---|---|
| Ipê | 1 dia (30%), 4 dias (40%) ou 10 dias (30%) | 117,6 | 81,6 | **36,0** |
| Vizinha | 4,6 dias (50%) ou 5,2 dias (50%) | 117,6 | 115,2 | **2,4** |

A coluna "se soubesse antes" troca, em cada caso, para a opção mais barata. No Ipê: $0{,}3 \times 24 + 0{,}4 \times 96 + 0{,}3 \times 120 = 81{,}6$. Na vizinha: $0{,}5 \times 110{,}4 + 0{,}5 \times 120 = 115{,}2$.

```svg alt="Dois quadros com a mesma média, 4,9 dias. No Ipê, barras em 1, 4 e 10 dias, e saber vale 36. Na vizinha, duas barras em 4,6 e 5,2, coladas na linha de empate, e saber vale 2,4" legenda="A cor diz quem vence em cada caso, e a altura, a chance. Na vizinha, a cor muda o tempo todo e quase não custa. No Ipê, a barra rosa está longe da linha: ali o erro é caro."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="12" y="24" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Ipê</text><text x="388" y="24" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">saber vale 36</text><path d="M30 110H388" stroke="#a9b7c6" stroke-width="2"/><path d="M200 36V116" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><rect x="60" y="74" width="24" height="36" fill="#34d399"/><rect x="156" y="62" width="24" height="48" fill="#34d399"/><rect x="348" y="74" width="24" height="36" fill="#f472b6"/><text x="40" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="104" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="168" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="232" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="296" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="360" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="12" y="162" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Vizinha</text><text x="388" y="162" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">saber vale 2,4</text><path d="M30 248H388" stroke="#a9b7c6" stroke-width="2"/><path d="M200 174V254" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><rect x="183" y="188" width="9" height="60" fill="#34d399"/><rect x="202" y="188" width="9" height="60" fill="#f472b6"/><text x="40" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="104" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="168" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="232" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="296" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="360" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="200" y="292" font-size="15" fill="#a9b7c6" text-anchor="middle">dias de espera; tracejado: empate, 5</text><rect x="60" y="304" width="14" height="14" rx="2" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="80" y="317" font-size="15" fill="#e6edf3" text-anchor="start">módulos</text><rect x="220" y="304" width="14" height="14" rx="2" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="240" y="317" font-size="15" fill="#e6edf3" text-anchor="start">serviços</text></svg>
```

As duas estão à mesma distância da virada. A escolha da vizinha é até mais **fácil de virar**: metade das possibilidades dela troca o vencedor, contra 30% no Ipê. E medir lá quase não vale nada, porque, vire ou não, a diferença é pequena. No Ipê, a chance menor esconde um erro grande.

James Felli e Gordon Hazen fizeram essa crítica à análise de sensibilidade comum em decisões médicas. As medidas habituais olham só se a decisão muda. Elas ignoram o tamanho do que se ganha ou se perde com a mudança, que muitas vezes é pequeno, e por isso exageram a sensibilidade. Os autores propõem usar o valor da informação perfeita, que junta as duas coisas [@felli1998]. A definição e outros usos desse valor estão em [aula:caso].

Quem não aceita dar porcentagens aos futuros pode comparar as opções pelo maior arrependimento, que não usa nenhuma; o exemplo está na mesma aula.

Traduzindo para a ata: **"está perto de virar" manda conversar; "erra caro se virar" manda medir**. São filas diferentes. Se a espera medida custar 10 mil em atraso, o Ipê deve medir, e a vizinha deve escolher hoje e seguir.

# linhas
## Linha 1: "peso 6" e "peso 5" só existem em companhia
Uma dúvida trava muitas reuniões. Se os pesos somam 10 e a entrega vai a 6, os outros precisam descer? A folha do Ipê deixou a soma ir a 11. Isso muda o resultado?

::: lema Os pesos só dizem proporções
Multiplicar todos os pesos pelo mesmo número positivo não muda a ordem das opções. Por isso, subir um peso deixando os outros parados e depois acertar a soma dá a mesma ordem que subir esse peso e encolher os outros na mesma proporção.
:::

::: demonstracao
Se cada peso $w_i$ vira $c\,w_i$, com $c > 0$, todo total vira $c$ vezes o que era, e a ordem se mantém. Para a segunda parte, sejam os pesos $(w_1 + t, w_2, \dots, w_n)$, de soma $S + t$. Dividi-los por $S + t$ e multiplicar por $S$ não altera a ordem, pelo que se provou. O resultado tem soma $S$, e os pesos $w_2, \dots, w_n$ aparecem todos multiplicados pelo mesmo fator $S/(S+t)$.
:::

O (6, 3, 2) da pergunta de Estela é o mesmo que 5,45, 2,73 e 1,82 em um total de dez. Ninguém precisa refazer a soma. O que muda de verdade é outra coisa: encolher os outros *na mesma proporção* é uma escolha. Se a entrega sobe porque alguém tirou só da operação, o resultado é outro, e mais severo com os módulos. Em (6, 2, 2), os serviços ganham por 4. **Quando alguém pedir mais peso para um critério, pergunte de quem sai.**

## Linhas 2 a 4: uma nota precisa de uma frase que alguém possa desmentir
"Operação: 1" não pode ser conferido nem corrigido daqui a seis meses. A tabela troca números por situações. É uma proposta para o Ipê, e os limites são inventados.

| Nota | Entrega separada | Operação leve | Resposta rápida |
|---|---|---|---|
| 4 | Uma equipe publica sem avisar ninguém | Quem está hoje cuida, no horário comercial | O balcão recebe a resposta na hora, sem sair do sistema |
| 3 | Avisa, e não espera | Precisa de um alerta a mais | Uma viagem pela rede |
| 2 | Espera uma data comum, por semana | Precisa de plantão um dia por semana | Duas ou três viagens |
| 1 | Espera a parte de outra equipe ficar pronta | Precisa de plantão todas as noites | A resposta chega depois |
| 0 | Só publica com todas paradas | Ninguém aqui sabe cuidar | Não há resposta garantida |

Escrever os degraus muda notas. O 3 dos eventos em entrega descreve quem "avisa, e não espera". E o 2 em rapidez deles não resiste: se a confirmação chega depois, é 1. Os eventos já estavam em último, e a correção não troca o vencedor. Fica o hábito de deixar a frase mandar no número.

Como escrever degraus que duas pessoas leem do mesmo jeito é o assunto de [aula:rubrica].

::: debate Pesos antes das notas, ou depois?
**Antes.** Os estudos sobre distorção mostram que a preferência contamina o que vem depois dela. Peso combinado sem saber quem ele favorece é mais difícil de ajeitar. É também o que Russo sugere: avaliar cada peça em separado da decisão [@russo2018].

**Depois.** Um peso só tem sentido quando se sabe o tamanho da diferença. "Operação vale 3" pode ser muito ou pouco, conforme as opções vão de "ninguém nota" a "plantão toda noite" ou só até "um alerta a mais". [aula:tradeoff] mostra o que acontece quando a faixa muda e o peso não.

**Onde cada um tem razão.** O segundo argumento pede que se conheça a **faixa**, e não as opções. Os degraus escritos resolvem o impasse. Com o 0 e o 4 descritos, a pergunta do peso fica completa antes de qualquer nota: *quanto vale sair de "ninguém aqui sabe cuidar" para "quem está hoje cuida", comparado com sair de "só publica com todas paradas" para "publica sem avisar ninguém"?* A ordem então é: degraus, pesos, notas, total. A conciliação é da aula.
:::

## Linha 5: o pior caso se acha critério por critério
A ata mostra a folga, 1. Falta saber quanto erro ela aguenta quando tudo erra junto. São nove números na folha para duas opções: três pesos e seis notas. Testar todas as combinações parece muito trabalho. Há um atalho exato.

::: teorema Erro só nos pesos, erro só nas notas
Sejam $F$ a folga, $w_k$ os pesos e $d_k$ a diferença entre as notas da primeira e da segunda no critério $k$.

1. Se cada peso pode errar até $\varepsilon$, a menor folga possível é $F - \varepsilon \sum_k \lvert d_k \rvert$.
2. Se cada nota pode errar até $\delta$, a menor folga possível é $F - 2\delta \sum_k w_k$.
:::

::: demonstracao
A folga é $\sum_k w_k d_k$. No primeiro caso, trocar $w_k$ por $w_k + e_k$, com $\lvert e_k \rvert \le \varepsilon$, soma $\sum_k e_k d_k$. Cada parcela vale no mínimo $-\varepsilon \lvert d_k \rvert$, e chega a esse valor quando $e_k$ tem o sinal contrário ao de $d_k$. Como cada $e_k$ é escolhido sem depender dos outros, todas as parcelas chegam ao mínimo ao mesmo tempo.

No segundo, a diferença $d_k$ muda em no máximo $2\delta$: a nota da primeira desce $\delta$, e a da segunda sobe $\delta$. A folga perde $2\delta w_k$ em cada critério, também de modo independente.
:::

No Ipê, $F = 1$ e as diferenças são $-2$, $3$ e $1$, com soma de tamanhos igual a 6. Os pesos aguentam um erro de $1/6$ de ponto cada um. As notas aguentam $1/(2 \times 10) = 0{,}05$. **Cinco centésimos de ponto por nota**, em uma escala em que ninguém usou meio ponto.

O caso da Danaher mostra o outro extremo. Pelos números publicados, a arquitetura B fez 0,475, e a C, 0,338 [@svahnberg2003, p. 10 do arquivo]. Refizemos a conta. A C só é melhor em custo, que pesava 24,6%. Para ela passar à frente, encolhendo os outros na mesma proporção, o custo teria de pesar 72%. Uma sala que discute se o custo é 25% ou 35% não está discutindo a escolha.

Se pesos e notas erram juntos, a conta continua separada por critério: em cada um, calcule os quatro produtos com o peso no máximo e no mínimo e a diferença no máximo e no mínimo, e fique com o menor. Some os menores. O motivo é que cada critério tem o seu peso e as suas notas, e o produto de dois números que variam em faixas atinge o mínimo em uma das quatro pontas.

::: exemplo Uma folga que aguenta
Com os mesmos pesos, uma opção com notas (4, 3, 4) contra outra com (2, 2, 3) tem folga 15. Deixe cada peso errar 1 ponto **e** cada nota errar 0,25. O pior caso é $4 \times 1{,}5 + 2 \times 0{,}5 + 1 \times 0{,}5 = 7{,}5$. Com erro de meio ponto em cada nota, ainda sobram 4. Esta escolha é firme, e dá para dizer contra o quê.
:::

## Linha 6: um por vez pode nunca encontrar uma vencedora
O teorema resolve duas opções. Com muitas, mexer em um peso por vez pode esconder um estilo inteiro. O exemplo usa números publicados: as notas que os oito especialistas de Svahnberg e Wohlin deram a cinco estilos em seis qualidades [@svahnberg2005, p. 19 do arquivo].

| | Microkernel | Quadro comum | Camadas | MVC | Canos e filtros |
|---|---|---|---|---|---|
| Eficiência | 0,274 | 0,186 | 0,110 | 0,121 | 0,309 |
| Funcionalidade | 0,228 | 0,261 | 0,179 | 0,188 | 0,144 |
| Uso | 0,121 | 0,134 | 0,274 | 0,319 | 0,152 |
| Confiabilidade | 0,207 | 0,103 | 0,270 | 0,239 | 0,180 |
| Manutenção | 0,124 | 0,171 | 0,283 | 0,198 | 0,225 |
| Portabilidade | 0,194 | 0,077 | 0,366 | 0,157 | 0,207 |

O programa faz dois testes. No primeiro, parte de pesos iguais e varia **um** deles de 0 a 100%, encolhendo os outros. No segundo, reparte dez pontos de todos os jeitos possíveis.

```python rodar
from collections import Counter

notas = {
    "microkernel": (274, 228, 121, 207, 124, 194),
    "quadro comum": (186, 261, 134, 103, 171, 77),
    "camadas": (110, 179, 274, 270, 283, 366),
    "MVC": (121, 188, 319, 239, 198, 157),
    "canos e filtros": (309, 144, 152, 180, 225, 207),
}


def vence(pesos):
    return max(notas, key=lambda e: sum(p * n for p, n in zip(pesos, notas[e])))


def um_por_vez():
    achou = Counter()
    for k in range(6):
        for pct in range(0, 101, 5):
            pesos = [(100 - pct) / 5] * 6
            pesos[k] = pct
            achou[vence(pesos)] += 1
    return achou


def reparte(pontos, partes):
    if partes == 1:
        yield (pontos,)
        return
    for x in range(pontos + 1):
        for resto in reparte(pontos - x, partes - 1):
            yield (x,) + resto


um = um_por_vez()
todos = Counter(vence(p) for p in reparte(10, 6))
total = sum(todos.values())
for e in notas:
    print(f"{e:16} um por vez: {um[e]:3}   todos: {100 * todos[e] / total:4.1f}%")
```

O microkernel nunca aparece no teste de um por vez. Quem parasse ali o riscaria da lista. Ele vence em 6% das repartições, e dá para adivinhar quais: as que valorizam eficiência **e** funcionalidade juntas. Em eficiência sozinha perde dos canos e filtros. Em funcionalidade sozinha perde do quadro comum, um arranjo em que várias peças leem e escrevem no mesmo lugar. Nas duas somadas, é o melhor: $0{,}274 + 0{,}228 = 0{,}502$, contra 0,453 e 0,447.

É o retrato de uma boa opção do meio, e o teste mais comum não a enxerga.

Há um argumento geométrico para isso piorar com mais critérios. Saltelli e colegas comparam um cubo com a esfera que cabe dentro dele, porque mexer em um por vez nunca sai da esfera. Em três dimensões, a esfera ocupa cerca de metade do cubo. Em dez, 0,25% [@saltelli2019, p. 11-12]. Uma matriz com dez critérios e teste de um por vez examinou uma parte minúscula do que poderia acontecer.

```svg alt="Grade de 25 pares de pesos, com entrega de 3 a 7 e operação de 1 a 5. Uma cruz amarela marca os nove casos do teste de um por vez. O pior valor da cruz é menos 5, e o pior da grade, no canto, é menos 9" legenda="O número é a folga dos módulos, com rapidez em 2. Procure o pior caso dentro da cruz e depois no canto de baixo à direita."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">operação</text><text x="60" y="61" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><rect x="80" y="36" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="106" y="60" font-size="15" fill="#34d399" text-anchor="middle">+11</text><rect x="138" y="36" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="164" y="60" font-size="15" fill="#34d399" text-anchor="middle">+9</text><rect x="196" y="36" width="52" height="36" rx="5" fill="#173a30" stroke="#facc15" stroke-width="3.5"/><text x="222" y="60" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+7</text><rect x="254" y="36" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="280" y="60" font-size="15" fill="#34d399" text-anchor="middle">+5</text><rect x="312" y="36" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="338" y="60" font-size="15" fill="#34d399" text-anchor="middle">+3</text><text x="60" y="103" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="80" y="78" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="106" y="102" font-size="15" fill="#34d399" text-anchor="middle">+8</text><rect x="138" y="78" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="164" y="102" font-size="15" fill="#34d399" text-anchor="middle">+6</text><rect x="196" y="78" width="52" height="36" rx="5" fill="#173a30" stroke="#facc15" stroke-width="3.5"/><text x="222" y="102" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+4</text><rect x="254" y="78" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="280" y="102" font-size="15" fill="#34d399" text-anchor="middle">+2</text><rect x="312" y="78" width="52" height="36" rx="5" fill="#2a3139" stroke="#a9b7c6" stroke-width="1.5"/><text x="338" y="102" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="60" y="145" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="80" y="120" width="52" height="36" rx="5" fill="#173a30" stroke="#facc15" stroke-width="3.5"/><text x="106" y="144" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+5</text><rect x="138" y="120" width="52" height="36" rx="5" fill="#173a30" stroke="#facc15" stroke-width="3.5"/><text x="164" y="144" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+3</text><rect x="196" y="120" width="52" height="36" rx="5" fill="#173a30" stroke="#facc15" stroke-width="3.5"/><text x="222" y="144" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+1</text><rect x="254" y="120" width="52" height="36" rx="5" fill="#3d2738" stroke="#facc15" stroke-width="3.5"/><text x="280" y="144" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">−1</text><rect x="312" y="120" width="52" height="36" rx="5" fill="#3d2738" stroke="#facc15" stroke-width="3.5"/><text x="338" y="144" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">−3</text><text x="60" y="187" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="80" y="162" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="106" y="186" font-size="15" fill="#34d399" text-anchor="middle">+2</text><rect x="138" y="162" width="52" height="36" rx="5" fill="#2a3139" stroke="#a9b7c6" stroke-width="1.5"/><text x="164" y="186" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><rect x="196" y="162" width="52" height="36" rx="5" fill="#3d2738" stroke="#facc15" stroke-width="3.5"/><text x="222" y="186" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">−2</text><rect x="254" y="162" width="52" height="36" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><text x="280" y="186" font-size="15" fill="#f472b6" text-anchor="middle">−4</text><rect x="312" y="162" width="52" height="36" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><text x="338" y="186" font-size="15" fill="#f472b6" text-anchor="middle">−6</text><text x="60" y="229" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="80" y="204" width="52" height="36" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><text x="106" y="228" font-size="15" fill="#f472b6" text-anchor="middle">−1</text><rect x="138" y="204" width="52" height="36" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><text x="164" y="228" font-size="15" fill="#f472b6" text-anchor="middle">−3</text><rect x="196" y="204" width="52" height="36" rx="5" fill="#3d2738" stroke="#facc15" stroke-width="3.5"/><text x="222" y="228" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">−5</text><rect x="254" y="204" width="52" height="36" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><text x="280" y="228" font-size="15" fill="#f472b6" text-anchor="middle">−7</text><rect x="312" y="204" width="52" height="36" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><text x="338" y="228" font-size="15" fill="#f472b6" text-anchor="middle">−9</text><text x="106" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="164" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="222" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="280" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="338" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><text x="222" y="286" font-size="15" fill="#a9b7c6" text-anchor="middle">entrega</text><text x="222" y="310" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">moldura amarela: um por vez</text></svg>
```

O remédio não exige programa. **Teste os cantos que alguém defenderia.** Peça a cada pessoa da sala a repartição dela, como na tabela das quatro pessoas. São combinações de verdade, com dona, e costumam ficar longe do centro.

## Depois da linha 6: a segunda rodada serve para inventar uma linha
A ata termina com uma pergunta sobre peso. Há outra, que rende mais: *que linha nova ganharia de todas estas?*

Stuart Pugh, que deu nome a uma matriz muito usada em engenharia, trabalhava assim, em rodadas. Daniel Frey e colegas simularam em computador uma equipe que trabalha desse modo. Entre uma rodada e outra, ela pode combinar dois candidatos: pega um dos melhores e procura outro que seja forte exatamente onde ele é fraco [@frey2008, p. 51]. A conclusão deles é que um par de combinações nascidas da leitura da matriz valem mais do que todo o cuidado com a coerência da conta [@frey2008, p. 56]. É um modelo, com suposições fortes: nele, a combinação herda o melhor dos dois lados, e os autores avisam que na vida real nem toda mistura é possível.

A mesma simulação traz um número sobre erro. Se a incerteza ao avaliar é do mesmo tamanho da diferença entre as opções, escolher a de maior valor estimado entrega em média cerca de 75% do que a melhor entregaria [@frey2008, p. 54]. A conta pode estar perfeita e a escolha perder um quarto do valor, porque a entrada era ruim.

Faça o exercício com o Ipê. Leia a folha por coluna e procure pares opostos. Módulos são fortes em operação e rapidez, e fracos em entrega. O que os serviços têm de bom em entrega vem de **uma** coisa: cada equipe publica sozinha. Existe um jeito de publicar partes em separado mantendo um sistema só? Existem alguns, como deixar a parte nova desligada até a hora certa, e [aula:branchabs] trata deles. Se isso levar a entrega dos módulos de 2 para 3, o total vai a 35, sem plantão nenhum.

A discussão entre 30 e 29 consumiu uma hora. A linha que faz 35 não estava na folha.

# quebre
## Quanto teria de pesar o plantão para a soma funcionar?
A opção impossível venceu porque o plantão ficou no rodapé. Uma pessoa prática sugere: "ponha o plantão como critério, com um peso bem alto". Quanto seria alto o suficiente?

Suponha que quem cumpre a condição ganhe 4 e quem não cumpre ganhe 0, com peso $P$. Descumprir custa $4P$. Os outros critérios, com pesos de soma $W$ e notas de 0 a 4, podem devolver no máximo $4W$. Para garantir que nenhuma nota futura compense a falta, é preciso $P > W$. No Ipê com a entrega em 6, $W = 11$: o plantão teria de pesar mais do que **todos os outros critérios juntos**.

Um critério que pesa mais do que o resto somado já não é um critério. É um filtro disfarçado, com uma desvantagem: na próxima matriz, alguém acrescenta duas linhas, $W$ cresce, e a proteção some sem aviso. Filtro escrito como filtro não envelhece assim.

Mas o filtro também merece uma pergunta, e ela costuma faltar: *esta condição é do mundo ou é do orçamento?* "Remédio controlado exige registro" é do mundo. "Não temos plantão" é do orçamento, e tem preço: a proposta da primeira passada falava em 6 mil por mês. Trate a segunda assim: tire a opção da lista e, ao lado, escreva quanto custa trazê-la de volta. São 72 mil por ano. A diretoria pode achar barato. Se a opção sumir sem o preço, ninguém terá recusado nada, porque ninguém soube.

## Uma matriz com seis critérios, pesos e um vencedor
Em 2012, a agência nuclear dos Estados Unidos, a NNSA, precisava rever a escolha de uma instalação para processar urânio. O projeto anterior era de 2007, estimado entre 1,4 e 3,5 bilhões de dólares, e os custos tinham subido muito. A equipe fez uma nova análise de alternativas. Havia seis alternativas, seis critérios, pesos em porcentagem e um programa comercial que comparava cada alternativa com todas as outras. Venceu a de maior nota. A faixa aprovada foi de 4,2 a 6,5 bilhões [@gao2014, p. 11 e 28].

Vista de longe, é uma matriz bem-feita. O órgão de controle do Congresso, o GAO, leu os papéis [@gao2014, p. 27-28].

- O grosso da análise foi feito em **três dias**.
- As seis alternativas eram variações da mesma ideia, um prédio só. Segundo as pessoas do projeto, a equipe estava "casada" com ela.
- Continuar como estava não foi considerado.
- Os benefícios de cada alternativa não foram quantificados.
- Ninguém testou o que acontecia com as estimativas se as suposições principais mudassem.

Em dezembro de 2013, uma revisão independente do Departamento de Defesa estimou a alternativa escolhida em 9,8 bilhões, mais de 50% acima do topo da faixa. No mesmo mês, os responsáveis propuseram outra coisa: prédios menores e separados. Em abril de 2014, uma revisão por pares recomendou algo parecido. A família de soluções que a matriz não tinha olhado passou a ser o plano [@gao2014, p. 11-12].

```svg alt="Três linhas. Em 2007, faixa de 1,4 a 3,5 bilhões. Em 2012, de 4,2 a 6,5. Em 2013, um ponto em 9,8" legenda="As duas faixas foram estimadas pela agência, e o ponto, por quem não era dela. A matriz de 2012 escolheu a melhor de seis versões da mesma ideia. Dados do GAO (2014, p. 11)."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">custo estimado, em bilhões de dólares</text><text x="20" y="50" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">2007</text><rect x="69" y="58" width="74" height="26" rx="4" fill="#6aaeff"/><text x="105.75" y="77" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1,4 a 3,5</text><text x="20" y="112" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">2012</text><rect x="167" y="120" width="80" height="26" rx="4" fill="#facc15"/><text x="207.25" y="139" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">4,2 a 6,5</text><text x="20" y="174" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">2013, revisão independente</text><circle cx="363" cy="194" r="9" fill="#fb8b8b"/><text x="347.0" y="200" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">9,8</text><path d="M20 214H388" stroke="#a9b7c6" stroke-width="2"/><path d="M20 210v8" stroke="#a9b7c6" stroke-width="2"/><text x="20" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><path d="M90 210v8" stroke="#a9b7c6" stroke-width="2"/><text x="90" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><path d="M160 210v8" stroke="#a9b7c6" stroke-width="2"/><text x="160" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><path d="M230 210v8" stroke="#a9b7c6" stroke-width="2"/><text x="230" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><path d="M300 210v8" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><path d="M370 210v8" stroke="#a9b7c6" stroke-width="2"/><text x="370" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text></svg>
```

O que a matriz fez de errado? Quase nada. Ela comparou bem seis versões da mesma resposta. **O erro estava na lista de linhas, e nenhuma conta sobre pesos o encontraria.** O teste dos cantos, o arredondamento e o valor de saber mais trabalham todos dentro da tabela.

O GAO comparou três análises da agência com 24 boas práticas. A melhor delas atendeu a 11, e a do urânio, a 6 [@gao2014, p. 22 e 27]. Quatro práticas servem quase sem adaptação a uma escolha de estilo [@gao2014, p. 14-15]:

1. fazer a análise sem uma solução decidida de antemão;
2. incluir a alternativa de continuar como está;
3. registrar por que cada opção foi eliminada;
4. testar as estimativas contra riscos e mudanças nas suposições.

::: limite O que este caso não prova
Não prova que uma análise melhor teria evitado o aumento de custo: obras nucleares únicas são difíceis de estimar para qualquer um. Também não diz que os prédios separados foram melhores; o relatório é de 2014 e para aí. E quem avalia tem um papel: o GAO existe para achar falhas. O que ele documenta é que a tabela estava completa e a busca, não.
:::

A pergunta para a sua folha: *se todas as linhas fossem proibidas amanhã, o que faríamos?* Se a resposta for uma linha que não estava lá, a matriz começou cedo demais. No Ipê, as três linhas são três estilos para um sistema **novo**. Ninguém escreveu "arrumar o que existe".

## O alarme do método tocou, e a conta seguiu
Métodos mais elaborados do que a soma trazem alarmes embutidos. Eles só protegem quem olha. Um artigo de 2010 serve de exemplo, porque publicou todos os números.

Os autores comparam quatro estilos para um programa pequeno e famoso, que gera um índice de palavras. Usam uma rede de comparações aos pares: "canos e filtros é 9 vezes melhor do que camadas em desempenho", e assim por diante. Esse tipo de método calcula um índice de incoerência das respostas. O próprio artigo dá o limite: 0,08 quando há quatro opções, e acima dele a comparação deve ser excluída ou refeita [@babu2010, p. 3]. Três páginas depois, a tabela de desempenho aparece com índice **0,245** e entra na conta [@babu2010, p. 6].

Canos e filtros vencem, com 0,067, contra 0,051 de um desenho por tipos de dado. A maior nota deles, em desempenho, vem da tabela que o alarme condenou. O artigo não testa o que aconteceria sem ela e afirma que o resultado é melhor do que o de outras abordagens, sem mostrar uma comparação [@babu2010, p. 7].

Refizemos o caso com a soma mais comum, usando os pesos e as notas da pesquisa que o artigo publica. Canos e filtros fazem 166, e os tipos de dado, 148. O vencedor é o mesmo. A lição não é que a resposta estava errada. **Uma conta de sete páginas e uma de um minuto chegaram ao mesmo lugar, e a mais longa deu a impressão de ter provado mais.**

Leve duas perguntas para qualquer matriz com método de nome próprio: *que alarme este método tem, e o que ele marcou?* E: *a soma de um minuto dá o mesmo vencedor?* Se der, use a curta. Se não der, a diferença entre as duas é o assunto da reunião.

## A nota mudou porque a empresa mudou
A primeira passada avisa: com nota 2 em operação, os serviços vencem com o peso atual. São 32 a 30. Isso faz da nota de operação algo que se pode **comprar**, e não um fato sobre serviços.

Ponha a mesma folha em duas datas. Os números são inventados.

| | Hoje | Daqui a um ano, com plantão e esteira |
|---|---|---|
| Módulos: entrega, operação, rapidez | 2, 4, 4 | 2, 4, 4 |
| Serviços: entrega, operação, rapidez | 4, 1, 3 | 4, 3, 3 |
| Total dos módulos | **30** | 30 |
| Total dos serviços | 29 | **35** |

Uma matriz com uma data só obriga a uma resposta só. Com duas, aparece um caminho: módulos com fronteira hoje, investimento em operação durante o ano, e uma data para refazer a folha. A ordem importa. Preparar a operação serve aos dois futuros. Separar em serviços antes dela serve a um.

Cuidado com o otimismo da segunda coluna. Ela descreve uma empresa que ainda não existe, e quem a preenche costuma ser quem quer chegar lá. Escreva ao lado de cada nota futura quem vai produzi-la, com que dinheiro e até quando. Nota futura sem dono é desejo.

## Três critérios, uma preocupação
Depois da reunião, alguém melhora a folha: além de "entrega separada", põe "autonomia das equipes", com peso 3. Os módulos recebem 2 e os serviços, 4. O placar vai a 41 a 36 para os serviços.

Ninguém mudou de opinião. A mesma preocupação entrou duas vezes. É o parente, dentro da matriz, dos dois sinais que contam a mesma história, de [aula:outrosestilos]. Um teste curto: *consigo imaginar um estilo que vá bem em um destes critérios e mal no outro?* Se ninguém na sala consegue dar o exemplo, é um critério só, com dois nomes. O efeito do formato da lista sobre os pesos está em [aula:tradeoff].

## O experimento responde à nota, e às vezes apaga a pergunta
Quando uma nota decide, a saída honesta é testar. Bruno Antognolli e Fabio Petrillo estudaram as provas de conceito, os experimentos curtos que servem para isso. Procuraram na literatura acadêmica quem descrevesse **como** fazê-las. De 172 documentos, nenhum atendeu ao critério. Os artigos contavam o resultado, e não o processo [@antognolli2026, p. 4].

O caso que eles relatam ensina mais do que a definição. Um banco comparou duas ferramentas para controlar mudanças em tabelas. Uma se saiu melhor em auditoria e em desfazer mudanças. A equipe preferia a outra, mais parecida com o que já fazia. O experimento mostrou uma terceira coisa: usando as mudanças do jeito que aquela equipe escreve, em SQL direto, a vantagem de desfazer **desaparecia**, e era preciso trabalho manual nas duas. A escolhida foi a preferida da equipe [@antognolli2026, p. 10].

Leia como matriz. A nota "desfaz mudanças: melhor" era verdadeira na ficha e falsa naquela casa. Nenhuma discussão de peso descobriria isso.

São dois casos, avaliados por quem criou o método, e os autores pedem mais validação [@antognolli2026, p. 14]. Eles dão nome também a um defeito comum: o experimento que decide a arquitetura e não deixa registro nenhum [@antognolli2026, p. 12]. Daqui a um ano, alguém lerá "operação: 3" sem saber que um teste de três dias, com um décimo da carga, está por trás do número.

Um experimento de estilo tem limites próprios, e estes são da aula. Ele responde bem a perguntas de rapidez e de encaixe com o que já existe. Responde mal a "quantos dias uma mudança vai esperar", porque a espera nasce de três equipes em meses, e não de duas pessoas em duas semanas. Para essa, o dado bom é o passado: abra a lista de mudanças do último semestre.

## Para que serve uma matriz que ninguém vai obedecer
Nem toda matriz existe para decidir. Ann Langley acompanhou o uso de análises formais em três organizações e encontrou quatro finalidades: informar, comunicar, dirigir e controlar, e simbolizar. A conclusão dela é que análise e conversa andam entrelaçadas, e não em lados opostos [@langley1989]. O uso muda conforme quem pede, quem faz e quem recebe.

Isso muda a pergunta de "a matriz é honesta?" para "a que esta matriz serve, e todos aqui sabem?".

| Finalidade | Quando é legítima | Quando engana |
|---|---|---|
| Informar | A escolha ainda está aberta | A escolha já foi feita, e a sala não sabe |
| Comunicar | Mostrar à diretoria o que a equipe já concluiu, dizendo que concluiu | Apresentar como resultado da conta o que foi o ponto de partida |
| Dirigir | Fazer três equipes olharem os mesmos critérios | Usar os critérios para calar quem discorda |
| Simbolizar | Marcar que a decisão foi tratada com cuidado | Ser o único cuidado que houve |

Uma matriz feita depois da escolha pode ser útil. Ela força a escrever o preço. Só precisa de uma linha no alto: *"Já preferíamos módulos. Preenchemos esta folha para procurar motivos contra."* E o motivo contra precisa aparecer. Uma folha posterior sem nenhum achado contrário é propaganda.

## Três ajustes, todos defensáveis
Uma roda-gigante de orla vai trocar o sistema que controla as cabines. Há dois desenhos na folha: **A**, serviços alugados da empresa-mãe do grupo, e **B**, módulos feitos pela equipe da casa. Anísio, analista com contrato até março, preencheu a matriz. A roda-gigante, as pessoas e os números desta cena são fictícios.

A pasta guardou as versões.

| Versão | O que mudou, e o motivo escrito | A | B |
|---|---|---|---|
| 1 | primeira folha | 20 | 29 |
| 2 | Operação de A, de 1 para 3: "o grupo dá suporte" | 28 | 29 |
| 3 | Peso do custo, de 3 para 2: "o orçamento já está garantido" | 26 | 26 |
| 4 | Prazo de B, de 3 para 2: "a equipe está em férias em janeiro" | 26 | 24 |

Entre uma versão e outra houve uma visita de Humberto, o diretor, sempre educada: "Dá mais uma olhada naquela nota?". Na quarta, ele disse: "agora está coerente".

Leia os motivos com calma. Os três são verdadeiros. Ninguém mentiu, e nenhuma nota é absurda sozinha. O teste que esta aula ensina, uma frase que alguém possa desmentir, passa nas três linhas.

### O que ficou no caderno
O defeito está no que não foi mudado. Anísio tinha no caderno mais duas dúvidas, tão boas quanto as outras. A integração de B merecia 3, e não 2, porque a bilheteria já usa os mesmos dados. E o custo de A merecia 1, e não 2, porque o aluguel sobe todo ano. As duas favorecem B. Ninguém as pediu, e ele não ofereceu.

Com as cinco correções, A faz 24 e B faz 25. Pelos critérios desta aula, é empate. A folha não foi falsificada. **A procura por erros parou no instante em que a conta chegou aonde se queria.**

Isso dá um alarme barato: guarde as versões e olhe a direção dos ajustes. Três na mesma direção não provam nada, porque três moedas também caem iguais uma vez em cada quatro. Mas pedem a pergunta: "que correção faríamos se o resultado tivesse saído ao contrário?".

### Cada um na sua cadeira
Humberto tem uma razão que não contou. O contrato do grupo inclui a manutenção dos motores com desconto de R\$ 180 mil por ano, e ele depende de A. É um motivo legítimo e grande. Só que não é um critério da folha, e ele ficou sem graça de dizer que a matriz tinha sido pedida depois da escolha.

Cândida, chefe de Anísio, percebeu na versão 3. Calou-se porque achou que Anísio tinha concordado. Anísio calou-se porque achou que ela sabia. E Mauro, que lidera a equipe da casa, receberá uma folha segundo a qual o trabalho dele é pior, com números que não são o motivo.

Há estudos sobre isso em obras públicas. Bent Flyvbjerg reúne dois deles, em que profissionais contaram, em entrevista, como previsões foram refeitas até servir. Em um dos relatos, a estimativa para uma linha de bonde era de dois a três mil passageiros por dia; uma autoridade eleita queria de doze a quinze mil e, diante da recusa, pediu que outra pessoa "revisasse" a conta. Em outro, um planejador ajustou tudo a contragosto. A obra decepcionou, e o político culpou a equipe que fez as contas [@flyvbjerg2005, p. 14 e 15].

Cuidado com o tamanho da prova. São relatos escolhidos de obras grandes, com dinheiro público em disputa, e o próprio texto lista explicações rivais: erro técnico e otimismo sincero [@flyvbjerg2005, p. 8 e 9]. Humberto cabe melhor no otimismo do que na mentira. O que vale para Anísio é o final da história: quando a conta falha, o nome na folha é o de quem a preencheu.

### O que Anísio podia fazer
Podia entregar a versão 4 e ficar em paz até março. Podia recusar em público, e teria razão por uma tarde. Ou podia separar as duas coisas que a folha misturava. Mandou a Cândida e a Humberto, juntos:

"Anexo as quatro versões e uma quinta, com duas correções que eu não tinha mostrado. A quinta dá 24 a 25, um empate. Se existe um motivo fora destes critérios para preferir A, sugiro escrevê-lo na primeira linha, assinado por quem decide. A folha então serve para mostrar o que A nos custa. Prefiro não enviar a versão 4 sozinha."

Humberto levou dois dias para responder. Escreveu a linha: "Escolhemos A pelo contrato do grupo, que vale R\$ 180 mil por ano. Nos critérios técnicos, os desenhos empatam." Mauro não gostou da decisão, e pôde discutir a verdadeira.

O preço é de Anísio. Ele constrangeu um diretor, e o contrato dele vence em março. Nenhuma aula deve chamar isso de pequeno. Foi por isso que ele escreveu aos dois, e não só a um, e ofereceu uma saída que Humberto podia assinar. Se o pedido fosse para esconder um risco às pessoas nas cabines ou alterar documento de uma licitação, a conversa seria outra, e o lugar dela é o canal de ética, o de segurança ou o jurídico.

::: exercicio "Dá mais uma olhada naquela nota"
Sua gerente pede, pela terceira vez, que você reveja uma nota, sempre da mesma opção. Escreva a resposta, em até cinco frases.
:::
::: solucao
Uma versão: "Revi: a nota sobe de 2 para 3, porque o suporte existe mesmo. Aproveitei para passar pelas outras com o mesmo cuidado, e duas da opção B também mudam. O resultado novo é 24 a 25, dentro do nosso limite de empate. Se há um motivo para preferir A que não está na folha, posso ajudar a escrevê-lo, porque aí ele decide às claras. As versões estão todas na pasta, com a data e a razão de cada mudança."

**Correção, de 0 a 5.** Aceita a correção que é justa (1). Aplica o mesmo cuidado às outras opções (2). Convida a dizer o motivo de fora, sem acusar (1). Deixa o rastro à vista (1). Zero para quem altera a nota sem registrar, mesmo que ela esteja certa.
:::

**Um degrau acima.** Uma principal pede para ver as versões, e não a última folha. Uma diretora, no lugar de Humberto, descobre que nunca pediu uma mentira: pediu "mais uma olhada" três vezes, e o cargo fez o resto. Se a decisão já está tomada, dizer isso no primeiro dia poupa a equipe de provar o contrário do que pensa.

## Quem não está nas colunas
Graça falou da pessoa doente na frente do balcão. O critério "rapidez" veio dela, e depois virou um 2 de peso. Três presenças costumam sumir nessa passagem.

**Quem usa e não decide.** Se o estoque cai às dez, os três estilos deixam a pessoa do balcão em situações diferentes. Nenhuma coluna pergunta o que ela consegue dizer ao cliente.

**Quem vai cuidar e ainda não foi contratado.** A nota de operação supõe alguém. Se essa pessoa é Omar, ela dorme menos. A coluna diz "1", e não "Omar".

**Quem vai desfazer.** O custo da volta raramente entra, porque ninguém na sala planeja voltar. Ele pode ser uma linha: "quantas semanas para sair deste desenho, daqui a dois anos". Para como estimar, veja [aula:reversivel].

O conserto não é pôr mais pesos. É ler o resultado em voz alta como história, com nomes: "escolhemos que Omar atenda de dia, que Lian espere pela data comum, e que Graça tenha a resposta na hora". Se alguém citado se assusta, a matriz ainda não acabou.

## Quando a matriz não compensa
- **A opção é única.** Se um filtro deixou uma linha só, não há o que somar. Escreva o filtro.
- **A volta custa menos do que a reunião.** Experimente.
- **Falta saber o que o sistema precisa fazer.** Pesos sobre requisitos que ninguém tem são ficção com casas decimais.
- **A discordância é sobre valores ou poder.** Se duas áreas disputam quem manda, a disputa vai aparecer nos pesos, e lá é mais difícil de resolver do que às claras.
- **O caso pede mistura.** Se cada parte do sistema tem a sua dor, uma matriz para o sistema inteiro escolhe o estilo médio, que pode não servir a nenhuma.

# agora
## A folha do Ipê, refeita
A ata original tinha seis linhas. Esta cabe em uma página e responde às três frases da primeira parte. Os números são os da aula.

| Campo | Ipê |
|---|---|
| Decisão e prazo | Desenho do novo sistema de pedidos; diretoria, amanhã |
| Já tínhamos favorita? | Lian, módulos. Estela, serviços. Escrito antes das notas |
| Condições que eliminam | Sem plantão noturno, sai o que exige plantão. Preço de criar um: 6 mil por mês |
| Linhas | Arrumar o atual; módulos; módulos com aviso por evento só no estoque; serviços, com plantão |
| Critérios | Entrega, operação, rapidez. Cada nota com a frase que a justifica |
| Pesos | Um por pessoa, e a média ao lado |
| Resultado | Módulos 30, serviços 29 |
| Erro que aguenta | Peso: 1/6 de ponto. Nota: 0,05. Limite de empate combinado: 4 |
| Leitura | **Empate** |
| O que decide | Dias de espera por mudança. Até 5, módulos |
| Quem mede, até quando | Lian; seis meses de mudanças passadas; duas semanas |
| Critério de desempate | O mais barato de desfazer |
| Quem paga | Omar, sem mudança; Lian, que continua esperando a data comum |

A primeira linha nova, "arrumar o atual", não tem nota ainda. Está ali para ninguém repetir o caso do urânio.

## Uma hora, quatro pessoas, uma folha
1. **Dez minutos, em silêncio.** Cada pessoa escreve a favorita e o motivo. Depois lê em voz alta. A favorita declarada incomoda menos do que a escondida.
2. **Dez minutos.** Condições que eliminam, e o preço de cada uma que seja do orçamento. A lista de linhas, com "continuar como está" e pelo menos uma mistura.
3. **Dez minutos.** O que é 0 e o que é 4 em cada critério. Depois, os pesos, um conjunto por pessoa, e o limite de empate.
4. **Quinze minutos.** Notas por coluna, cada um na sua folha, com a frase. Mostrem juntos. Conversem **só** sobre as notas em que a distância passar de um ponto.
5. **Cinco minutos.** Somem. Leiam quem vence com os pesos de cada pessoa.
6. **Dez minutos.** A nota ou o peso que decide: quem descobre, como, até quando, e o que cada resultado vai significar.

O roteiro junta ideias dos estudos citados e não foi testado como conjunto. Se só houver vinte minutos, façam os passos 2 e 6.

## Como contar a espera sem esperar seis meses
O número que decide a folha do Ipê já existe, espalhado. Lian pode achá-lo em dois dias, com estas regras. Elas são da aula, e cada uma evita um engano comum.

1. **Escreva a definição antes de abrir os dados.** "Espera" vai do dia em que a parte ficou pronta e testada até o dia em que chegou às lojas, contando só dias úteis.
2. **Pegue todas as mudanças dos últimos seis meses**, e não as lembradas. A que esperou dez dias é famosa por ter esperado dez dias.
3. **Anote o motivo da espera em uma palavra**: outra equipe, aprovação, teste, calendário. Só a primeira conta para a nossa pergunta. Se o motivo mais comum for aprovação, nenhum estilo ajuda.
4. **Mostre a mediana, a média e a lista.** Se elas contam histórias diferentes, procure o que há de especial nas maiores.
5. **Conte também o que não aconteceu.** Pergunte a cada equipe que mudança ela deixou de fazer porque ia esperar. Isso não entra no número. Entra em uma linha embaixo dele.
6. **Combine a leitura.** Até 5, módulos. Acima de 5, a folha é refeita com peso 6. Entre 4 e 6, empate, e vale o mais barato de desfazer. Escrito e assinado antes de Lian começar.

A sexta regra protege Lian. Sem ela, quem não gostar do número vai discutir a definição.

## O que Estela leva à diretoria
Uma matriz não se lê em voz alta. Isto se lê, em um minuto. Os números são os da aula.

::: exemplo O texto de um minuto
Recomendamos módulos, com fronteira entre as três partes, por seis meses. É uma escolha por empate: na nossa folha, módulos e serviços ficam a um ponto, e um ponto está dentro do nosso erro. Desempatamos pelo que é mais barato de desfazer.

O que nos faria mudar é um número que ainda não temos: quantos dias uma mudança pronta espera por outra equipe. Se passar de cinco, os serviços compensam. Lian traz esse número em duas semanas, a partir do que já aconteceu neste semestre.

Serviços pedem plantão à noite, que custa 72 mil por ano. Não estamos recusando esse gasto. Estamos dizendo que ele só se paga se a espera for longa.

Quem sente a escolha: Lian continua esperando a data comum, e Omar continua sem ser chamado de madrugada.
:::

Quatro parágrafos, e a palavra "matriz" não aparece. A folha vai em anexo, para quem quiser contestar uma nota. Repare no que a diretoria pode fazer com esse texto: aprovar, pedir o número antes, ou comprar o plantão. As três são decisões. "Módulos venceram por 30 a 29" só permite concordar.

## No serviço público federal, a folha tem regra
Quem trabalha em um órgão federal brasileiro não escolhe se vai comparar. A Instrução Normativa SGD/ME nº 94, de 2022, exige que a contratação de soluções de tecnologia passe por um estudo preliminar com **análise comparativa de soluções**. Além do aspecto econômico, entram os qualitativos: o que outros órgãos adotaram, as alternativas do mercado, a adaptação do ambiente, os modelos de prestação do serviço, a ampliação ou a troca do que já existe [@in94, art. 11, II].

Duas exigências combinam com esta aula. A comparação de custos considera só as soluções viáveis, e as inviáveis precisam ficar **registradas** no estudo [@in94, art. 11, III e § 1º]. É a separação entre filtro e soma, com o motivo da eliminação por escrito. E a memória de cálculo precisa permitir que alguém confira de onde veio cada preço [@in94, art. 11, III, b].

Há uma ausência, no artigo que lemos: ele não manda testar o que acontece se um peso ou uma estimativa estiver errada. Nada impede a equipe de acrescentar a linha "erro que aguenta". A norma trata de contratação, e não de desenho interno, e esta leitura não é orientação jurídica. Para um processo real, vale a redação vigente e a assessoria do órgão. Pesos em licitação por técnica e preço são assunto de um exercício de [aula:tradeoff].

## Exercícios
::: exercicio 1. Quanto erro esta folha aguenta?
Um laboratório compara dois desenhos com pesos 4, 3 e 3. O desenho A tem notas 4, 3 e 2. O B tem 2, 3 e 4. (a) Quem vence, e com que folga? (b) Que erro igual em todos os pesos produz empate, no pior caso? (c) E em todas as notas? (d) Que peso não muda nada, por mais que se mexa nele?
:::

::: solucao
(a) A faz $16 + 9 + 6 = 31$. B faz $8 + 9 + 12 = 29$. Folga 2.

(b) As diferenças são 2, 0 e $-2$, com soma de tamanhos 4. O erro é $2/4 = 0{,}5$ por peso: com 3,5 e 3,5, os dois empatam.

(c) $2/(2 \times 10) = 0{,}1$ por nota.

(d) O segundo, porque a diferença nele é zero. A discussão sobre esse peso pode ser cancelada, com uma ressalva: se a **nota** de um dos dois mudar, ele passa a importar.
:::

::: exercicio 2. Prove que os cantos chegam
Os pesos de uma matriz podem variar, cada um, entre um mínimo e um máximo. As notas são fixas. Prove: se a opção A vence B em todos os cantos, isto é, em todas as combinações em que cada peso está no mínimo ou no máximo, então A vence B em qualquer ponto da faixa. Por que isso não garante que o teste de um por vez seja suficiente?
:::

::: solucao
A folga $\sum_k w_k d_k$ é uma soma em que cada parcela depende de um peso só. Fixe os outros pesos. Como função de $w_k$, a folga é uma reta, e uma reta em um intervalo atinge o menor valor em uma das pontas. Então, partindo de um ponto qualquer, dá para levar o primeiro peso até uma ponta sem aumentar a folga, depois o segundo, e assim até o último. Chega-se a um canto com folga menor ou igual à do ponto inicial. Se a folga é positiva em todos os cantos, é positiva no ponto inicial.

O teste de um por vez visita pontos em que só um peso está na ponta e os outros estão no meio. Com dois pesos ou mais, esses pontos não são cantos. No Ipê, com um ponto de variação, o pior canto é $(6, 2, 1)$, com folga $-12 + 6 + 1 = -5$. O pior caso de um por vez era $-2$.
:::

::: exercicio 3. O peso que não protege
Uma equipe decidiu que "guardar o registro por vinte anos" é obrigatório e pôs isso como critério, com peso 8 e notas 0 ou 4. Os outros pesos somam 10, com notas de 0 a 4. (a) Construa um caso em que vence uma opção que não guarda o registro. (b) Que peso mínimo evitaria isso para sempre? (c) O que você proporia?
:::

::: solucao
(a) A opção que descumpre pode fazer até $10 \times 4 = 40$ nos outros. A que cumpre faz $8 \times 4 = 32$ mais o que tiver. Se tiver menos de 8 nos outros, por exemplo nota 0,5 em média, soma 37 e perde.

(b) Mais de 10. E "para sempre" é otimista: um critério novo com peso 2 já exigiria mais de 12.

(c) Tirar da soma. Escrever como condição, com a fonte da obrigação e quem confere. Se a condição tiver preço, escrever o preço.
:::

::: exercicio 4. Medir ou escolher hoje?
Ficar com módulos custa 24 mil por ano para cada dia de espera. Serviços custam 120 mil. A equipe acha que a espera é de 2 ou de 8 dias, com a mesma chance. (a) Qual a escolha pela média? (b) Quanto valeria saber o número exato? (c) Uma medição de duas semanas custa 10 mil e acerta em 80% dos casos, para os dois lados. Vale?
:::

::: solucao
(a) A média é 5 dias, ou 120 mil: empate com os serviços.

(b) Sabendo, paga-se 48 com 2 dias e 120 com 8 dias, média de 84. Vale $120 - 84 = 36$ mil.

(c) Se a medição diz "2 dias", isso é verdade em 80%: módulos custam em média $0{,}8 \times 48 + 0{,}2 \times 192 = 76{,}8$, e são escolhidos. Se diz "8 dias", módulos custariam $0{,}2 \times 48 + 0{,}8 \times 192 = 163{,}2$, e escolhem-se os serviços, por 120. A média é $(76{,}8 + 120)/2 = 98{,}4$. A medição vale $120 - 98{,}4 = 21{,}6$ mil e custa 10. Vale.

Note que a matriz diria "empate" e pararia. Um empate com muito dinheiro dos dois lados é exatamente quando medir compensa mais.
:::

## Um caso de qualificação: a central de exames
::: exercicio 5. A folha que chegou pronta
A Central de Exames Girassol, fictícia, recebe pedidos de 14 hospitais e devolve resultados. São cinco equipes e três pessoas na operação, com plantão até as 22h nos dias úteis. Uma consultoria entregou esta matriz e recomenda "serviços ligados por eventos". Os números são inventados.

| Critério | Peso | Módulos | Serviços | Eventos |
|---|---|---|---|---|
| Evoluir em separado | 4 | 2 | 4 | 4 |
| Operação | 2 | 4 | 2 | 1 |
| Resposta ao hospital | 2 | 4 | 3 | 4 |
| Custo | 2 | 4 | 2 | 3 |
| **Total** | | **32** | **30** | **32** |

O relatório diz: "eventos vencem no critério de maior peso, o que desempata".

**O que você descobriu em dois dias.**
- As notas foram dadas por uma pessoa só. A consultoria revende a plataforma de eventos.
- Nas mudanças do último semestre, a espera por outra equipe teve mediana de 3 dias e média de 11. Dois lançamentos congelados no fim do ano puxam a média.
- Nove hospitais querem ser avisados quando o resultado sai. Os outros cinco consultam a cada dez minutos e não podem mudar neste ano.
- Uma das três pessoas da operação sai em março.
- Uma regra interna diz que nenhum resultado pode ser perdido nem entregue duas vezes sem aviso.
- Ninguém avaliou melhorar o sistema atual.

Escreva a recomendação em até duas páginas. Diga o que a matriz informa e o que não informa, o que muda com os fatos novos, sua escolha, quem paga por ela e o que a faria mudar.
:::

::: solucao Uma resposta defensável, comentada
**O que a folha informa.** Empate entre módulos e eventos, com serviços a dois pontos. Pelo tamanho dos pesos, uma folga dessas não sobrevive ao arredondamento. "Vence no critério de maior peso" não desempata: esse peso já está na soma, e contá-lo de novo é usá-lo duas vezes.

**O que ela não informa.** Quem deu as notas tinha interesse no resultado. Isso não as torna falsas, e obriga a refazê-las com as cinco equipes, por coluna, com a frase ao lado. Falta a linha "melhorar o atual". Falta a condição sobre perder ou repetir resultados, que é filtro.

**O que os fatos mudam.**
- *Operação.* Com duas pessoas a partir de março, a nota 1 dos eventos é otimista. Se cair para 0, e a dos módulos para 3, os dois vão a 30, e o empate continua. O que muda é o risco para as pessoas.
- *Evoluir em separado.* Mediana 3 e média 11 contam histórias diferentes. Na maioria das vezes a espera é curta. O problema grande são os dois congelamentos, e eles têm causa conhecida, um calendário. Mudar o calendário custa menos do que mudar o estilo.
- *Resposta.* Nove hospitais querem aviso, e cinco não podem recebê-lo. O estilo não é um só para todos.
- *Filtro.* Com eventos, "não perder nem repetir sem aviso" exige guardar cada aviso até a confirmação e reconhecer repetições. É possível, e é trabalho. Precisa aparecer no custo.

**Escolha.** Módulos com fronteira, e eventos em **um** lugar: o aviso de resultado pronto, para os nove hospitais. Os cinco continuam consultando. É uma mistura com borda escrita, e a matriz nem a tinha como linha. Junto, acabar com o congelamento de fim de ano ou reduzi-lo a uma semana.

**Quem paga.** As cinco equipes continuam com uma data comum. A operação cuida de uma peça nova, o que exige repor a pessoa que sai antes de março.

**O que faria mudar.** Mediana de espera acima de 5 dias, medida sem congelamento, por três meses. Ou os cinco hospitais restantes pedindo aviso, junto com sistemas novos querendo ouvir os mesmos fatos.

**Outra resposta defensável.** Pedir quatro semanas: refazer as notas, reunir as mudanças do semestre e experimentar o aviso com um hospital. Vale se a escolha for cara de desfazer e se a data permitir. O pedido precisa dizer o que cada resultado vai significar.

**Resposta fraca.** Trocar os pesos até desempatar. Ou recusar os eventos porque a consultoria tem interesse: o interesse manda conferir, e não decide.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Leitura do empate | Aceita o desempate pelo maior peso | Diz que é empate | Mostra que o peso seria contado duas vezes e quanto erro a folha aguenta |
| Espera | Usa a média de 11 | Nota a diferença para a mediana | Separa o calendário do estilo e propõe mexer no mais barato |
| Interesse | Ignora ou acusa | Pede novas notas | Refaz por coluna, com frases, e mantém a opção na lista |
| Linhas | Três | Acrescenta o atual | Acrescenta o atual e uma mistura com fronteira |
| Pessoas | Não aparecem | Cita a saída de março | Condiciona o plano à reposição e diz quem espera |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Preencher a matriz por coluna, em vez de por linha, reduz a tendência de as notas acompanharem a favorita?

**Método.** Recrute de 60 a 80 pessoas com alguma experiência em desenho de sistemas. Dê a todas o mesmo caso, com três estilos e quatro critérios. Sorteie metade para preencher por estilo e metade por critério. Antes, peça uma favorita provisória. Depois das notas, peça os pesos.

**Medida.** Para cada pessoa, a diferença entre a nota média da favorita e a das outras. Compare os grupos. Registre a hipótese e o tamanho de efeito que importaria antes de coletar.

**Ameaças à validade.** Declarar a favorita pode criar o efeito que se quer medir: deixe um terço sem declarar. O caso escrito é mais limpo do que a vida. E notas menos favoráveis à favorita não são, por si, melhores: sem gabarito, o estudo mede coerência, e não acerto.

**Ética.** Diga ao final o que foi testado. Não use notas de avaliação de desempenho nem casos reais da empresa de quem participa.

# lembrar
## O que está firme, e o que ainda é aposta
| Afirmação | Que apoio tem |
|---|---|
| Só as proporções entre pesos importam | Provado |
| O pior caso de erros em pesos ou notas tem fórmula de uma linha | Provado, para soma com pesos |
| Mexer em um por vez pode nunca mostrar uma vencedora | Demonstrado com as notas publicadas de um estudo |
| Preferências mudam para combinar com a escolha, antes do compromisso | Medido em experimentos com escolha de emprego |
| Avaliar por coluna reduz isso em arquitetura | Aposta da aula, apoiada em estudos de outras áreas |
| Medir a discordância rende uma pauta melhor | Um caso industrial, relatado por quem criou o método |
| Quem usa matriz escolhe estilos melhores | Não encontramos quem tenha medido |

## Um por vez é suficiente ou é um erro?
Duas revisões sérias dão conselhos opostos, e vale entender por quê.

::: debate Que teste de sensibilidade fazer?
**Suficiente, na maioria das vezes.** Henk Broekhuizen e colegas reuniram 569 estudos sobre incerteza em decisões com vários critérios, com olhos na saúde. Concluem que variar os valores de modo direto deve ser o bastante para a maior parte das decisões, porque é intuitivo e pouco trabalhoso. Métodos mais complexos entram quando várias entradas incertas precisam mudar juntas ou dependem umas das outras [@broekhuizen2015].

**Um erro comum.** Para Saltelli e colegas, mexer em um por vez deixa sem exame quase todo o espaço do que poderia acontecer, a menos que o modelo seja linear [@saltelli2019, p. 11-12, 23].

**Onde cada um tem razão.** Os dois concordam na condição: o problema aparece quando muitas coisas são incertas ao mesmo tempo. A discordância é sobre a frequência disso. Em uma matriz de estilos, **todas** as notas e todos os pesos são incertos, o que nos põe no caso difícil. Em compensação, a conta é uma soma, e o pior caso sai em uma linha, sem sorteio nem programa. A saída para a segunda-feira junta as duas posições: use a fórmula do pior caso, que é tão barata quanto um por vez e não tem o defeito dele. Esta conciliação é da aula.
:::

## O que continua em aberto
::: aberto A escolha feita com matriz envelhece melhor?
**Por que está aberta:** os métodos que lemos medem o acordo, a confiança ou a coerência no dia da escolha. Antognolli e Petrillo pedem estudos ao longo do tempo para as provas de conceito, pelo mesmo motivo [@antognolli2026, p. 13-14]. **Como investigar:** reunir registros de decisão com matriz e sem, e contar, em três anos, quantas escolhas foram desfeitas e a que custo. **Ameaça:** equipes que fazem matrizes podem ser as que já trabalham com mais cuidado.
:::

::: aberto Qual combinação de métodos para qual dificuldade?
**Por que está aberta:** Davide Falessi e colegas compararam técnicas de decisão para arquitetura, concluíram que nenhuma é a melhor e apresentaram o trabalho como uma primeira tentativa de decidir como decidir [@falessi2011]. **Como investigar:** dar o mesmo caso a grupos com métodos diferentes e registrar que dificuldade cada um encontrou, em vez de só o resultado. **Ameaça:** aprender um método novo no dia do experimento o prejudica.
:::

::: aberto As notas de estilo podem vir de dados?
**Por que está aberta:** as notas publicadas que usamos são a percepção de oito pessoas, e os autores avisam que outros candidatos concretos dariam números diferentes [@svahnberg2005, p. 18-19 do arquivo]. **Como investigar:** em uma empresa com vários sistemas, comparar a nota dada antes com medidas de depois: dias de espera por mudança, chamadas fora de hora, tempo de resposta. **Ameaça:** o sistema muda, e a medida de depois fala também da equipe e do ano.
:::

## Leve para a próxima matriz
1. As linhas são desenhos concretos, com equipe, e incluem "continuar como está"?
2. O que elimina ficou fora da soma, com o preço ao lado?
3. Cada nota tem uma frase que alguém poderia desmentir?
4. O limite de empate foi combinado antes de somar?
5. Quem vence com os pesos de cada pessoa?
6. Que número, se eu soubesse, mudaria a escolha, e quanto custa errar?
7. Lendo o resultado com nomes de pessoas, alguém se assusta?

**O que mudaria esta aula.** Um estudo que acompanhasse escolhas por anos e mostrasse que grupos sem matriz erram menos, ou igual. Um conjunto de notas de estilo medidas, e não percebidas, que valesse de uma empresa para outra. Ou a prova de que, com gente experiente, a preferência não mexe nas notas. Até lá, a matriz fica com um papel modesto e bom: mostrar à sala qual pergunta ainda está sem resposta.
