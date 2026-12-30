# ideia
## O Manifesto é um texto datado, escrito para unir gente que discordava
Entre 11 e 13 de fevereiro de 2001, dezessete pessoas se reuniram em uma estação de esqui em Utah. Vinham de métodos que competiam entre si: Extreme Programming, Scrum, DSDM, Crystal, Adaptive Software Development, Feature-Driven Development. Tinham em comum a recusa aos processos pesados, guiados por documentos. Quem conta é Jim Highsmith, um dos presentes, no relato publicado no próprio site do Manifesto [@historiaagil].

Três detalhes desse relato mudam o modo de ler a página.

- **O nome foi uma escolha de imagem.** Durante o ano 2000 falava-se em métodos "leves". Uma das pessoas convidadas reclamou que não queria ser chamada de peso-leve. "Ágil" venceu como rótulo de um grupo, e não como conclusão de um estudo.
- **O acordo surpreendeu quem o assinou.** Representantes de métodos diferentes chegaram a um texto comum, e um deles se disse surpreso com isso. A leitura da aula: foi possível porque as práticas ficaram de fora. O silêncio sobre reuniões, papéis e quadros é o preço do acordo.
- **O grupo se defendeu da caricatura já em 2001.** O relato diz que o movimento não é contra método, modelagem, documentação nem plano. É contra diagrama arquivado que ninguém abre e contra plano que finge não haver turbulência.

Guarde a consequência: o Manifesto é uma **declaração de valores de um grupo profissional**. Ele tem a autoridade de uma carta de princípios. Não tem a de uma norma, porque nenhuma instituição o impõe, nem a de um resultado científico, porque ele não relata medição nenhuma.

::: definicao Declaração de preferência
Uma frase da forma "valorizamos A mais que B" afirma três coisas ao mesmo tempo: que A tem valor, que B tem valor, e que, **quando os dois competem pelo mesmo recurso**, a escolha pende para A. Sem competição, a frase não manda escolher.
:::

Essa definição é da aula, tirada da ressalva que fecha o Manifesto: há valor nos itens da direita, e mais valor nos da esquerda [@historiaagil]. Ela já desfaz o erro mais comum. "Software em funcionamento mais que documentação abrangente" não responde à pergunta "devo documentar?". Responde a outra: "tenho um dia; termino a função que a clínica espera ou escrevo a página 40 do manual?".

## "Mais que" pode querer dizer três coisas, e cada uma leva a uma decisão
O texto não diz **quanto** mais. Quem o aplica precisa escolher uma leitura, e costuma fazê-lo sem perceber. A teoria da decisão ajuda a separar as três.

Chame de $a$ o quanto uma opção entrega do lado esquerdo e de $b$ o quanto entrega do lado direito.

1. **Leitura lexicográfica.** Compara-se $a$ primeiro; $b$ só desempata. Qualquer ganho em software, por menor que seja, vence qualquer perda em documentação.
2. **Leitura com pesos.** Vale $V = w\,a + (1-w)\,b$, com $w > 1/2$. Uma perda grande em $b$ pode superar um ganho pequeno em $a$.
3. **Leitura com piso.** Exige-se $b \ge b_{\min}$ e, respeitado o piso, maximiza-se $a$. O piso vem de fora: lei, contrato, segurança de quem usa.

::: exemplo Três leituras, duas decisões
A clínica tem um dia de trabalho. Opção X: termina a tela de reagendamento ($a = 6$) e não registra nada sobre receitas ($b = 0$). Opção Y: termina metade da tela ($a = 4$) e registra as decisões sobre receitas ($b = 8$). As notas são inventadas.

Pela leitura lexicográfica, X vence, porque 6 é maior que 4. Pela leitura com pesos e $w = 0{,}7$, X vale $0{,}7 \cdot 6 + 0{,}3 \cdot 0 = 4{,}2$ e Y vale $0{,}7 \cdot 4 + 0{,}3 \cdot 8 = 5{,}2$: vence Y. Pela leitura com piso, se a clínica é obrigada a registrar receitas, X nem concorre.
:::

Refaça a conta para outro peso. As duas opções empatam quando $6w = 4w + 8(1-w)$, ou seja, $w = 0{,}8$. Acima de 0,8 vence X; abaixo, Y. A discussão "somos ágeis ou não?" vira "quanto estamos dispostos a perder de registro para ganhar um pedaço de tela?". Essa pergunta tem resposta.

Muita gente lê o Manifesto como uma quarta coisa: "A **em vez de** B". Há um indício medido disso. Matton e colegas criaram em 2025 um questionário que pergunta, em separado, o quanto a pessoa concorda com cada lado das quatro frases. Entre 113 profissionais de TI, sobretudo da Bélgica, a concordância com o lado esquerdo e com o direito teve correlação negativa, de $-0{,}62$ [@matton2025, p. 5]. Os autores esperavam esse sinal e o tratam como prova de que a escala funciona. A leitura da aula vai além do estudo: se os dois lados têm valor, seria possível concordar muito com ambos, e quase ninguém o faz. A amostra é pequena, de um país só, e o questionário é novo.

## A ideia é décadas mais velha que o nome
Quem apresenta a iteração como novidade de 2001 erra a data em mais de quarenta anos. Larman e Basili reconstituíram essa história em 2003, com documentos e depoimentos [@larman2003]:

- Nos anos 1930, Walter Shewhart propunha ciclos curtos de planejar, fazer, estudar e agir para melhorar a qualidade (o assunto de [aula:pdca]).
- No início dos anos 1960, o software do projeto Mercury, da NASA, era feito em iterações de meio dia, com testes escritos antes de cada pequeno incremento.
- Em 1972, uma equipe da IBM fez o sistema de comando do primeiro submarino Trident, com mais de um milhão de linhas, em quatro iterações de cerca de seis meses. O atraso custaria US\$ 100 mil por dia.
- Nos anos 1970, o sistema LAMPS, da marinha americana, saiu em 45 entregas de um mês.
- Entre 1977 e 1980, o software principal do ônibus espacial saiu em 17 iterações ao longo de 31 meses, porque os requisitos mudavam no caminho.

```svg alt="Linha do tempo vertical com cinco marcos: Shewhart nos anos 1930, projeto Mercury nos anos 1960, submarino Trident em 1972, ônibus espacial a partir de 1977 e Manifesto Ágil em 2001" legenda="Leia de cima para baixo. Os quatro primeiros marcos já trabalhavam em ciclos. O ponto amarelo deu nome e força política a uma prática que existia havia décadas. Datas de Larman e Basili (2003); as décadas estão arredondadas."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M92 30V300" stroke="#475569" stroke-width="4" stroke-linecap="round"/><circle cx="92" cy="38" r="9" fill="#6aaeff"/><text x="76" y="44" font-size="16" fill="#6aaeff" text-anchor="end" font-weight="700">1930</text><text x="114" y="38" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Shewhart</text><text x="114" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">ciclos de testar e aprender</text><circle cx="92" cy="100" r="9" fill="#34d399"/><text x="76" y="106" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">1960</text><text x="114" y="100" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Projeto Mercury</text><text x="114" y="120" font-size="15" fill="#a9b7c6" text-anchor="start">iterações de meio dia</text><circle cx="92" cy="162" r="9" fill="#34d399"/><text x="76" y="168" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">1972</text><text x="114" y="162" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Submarino Trident</text><text x="114" y="182" font-size="15" fill="#a9b7c6" text-anchor="start">quatro ciclos de seis meses</text><circle cx="92" cy="224" r="9" fill="#34d399"/><text x="76" y="230" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">1977</text><text x="114" y="224" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Ônibus espacial</text><text x="114" y="244" font-size="15" fill="#a9b7c6" text-anchor="start">17 ciclos em 31 meses</text><circle cx="92" cy="286" r="9" fill="#facc15"/><text x="76" y="292" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">2001</text><text x="114" y="286" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Manifesto Ágil</text><text x="114" y="306" font-size="15" fill="#a9b7c6" text-anchor="start">o nome e a coalizão</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M92 38V286"/></circle></svg>
```

O capítulo mais irônico é o do modelo em cascata. O artigo de Winston Royce, de 1970, é citado como a origem dele. Larman e Basili mostram que Royce recomendava **fazer duas vezes**: um piloto primeiro, e a versão entregue como segunda, quando o projeto tivesse elementos novos [@larman2003, p. 48]. O desenho sequencial sobreviveu; a ressalva se perdeu. É o mesmo destino do Manifesto, com o sinal trocado: o quadro com quatro frases sobreviveu, e a ressalva sobre o lado direito se perdeu.

No Brasil, a chegada foi quase simultânea. Melo e coautores contam que as primeiras iniciativas, em São Paulo, no Rio e em Curitiba, surgiram por volta de 2001, com cursos universitários de Extreme Programming no mesmo ano e uma conferência em 2002 [@melo2013, p. 2-3]. Em uma tese de 2024 na USP, Ronaldo Nagai revisou a literatura e sustenta que o pensamento ágil mudou pouco em relação a fundamentos bem anteriores, ligados à manufatura enxuta, e que esses fundamentos são redescobertos e vendidos em ciclos [@nagai2024].

Então o que 2001 acrescentou? Na leitura da aula, duas coisas: um **nome** que permitiu reunir práticas dispersas, e uma **coalizão** com força para disputar a ideia de como se deve trabalhar. As duas são contribuições sociais, e não técnicas. Isso ajuda a entender por que o ágil se espalhou tão rápido e por que se esvazia com a mesma rapidez.

## Quatro grupos de pesquisa definem agilidade de quatro modos
Quando alguém diz "queremos ser ágeis", vale perguntar qual das definições está em uso, porque cada uma mede outra coisa.

**Agilidade como capacidade.** Kieran Conboy, em 2009, criticou os estudos da época por falta de clareza e de base teórica, e por ignorarem o que a manufatura e a administração já sabiam sobre o tema [@conboy2009]. A definição que ele propôs, citada por Melo e coautores, fala em criar mudança, acolhê-la e **aprender com ela**, contribuindo para o valor percebido pelo cliente em economia, qualidade e simplicidade [@melo2013, p. 2]. Repare no que falta: nenhuma prática aparece. E repare no que sobra: quem responde rápido a um pedido e não aprende nada com ele atende só a metade da definição.

**Agilidade como percepção.** Kuhrmann e colegas analisaram 556 respostas de uma pesquisa internacional e trataram o grau de agilidade como aquilo que participantes percebem em cada disciplina do projeto. Menos de 15% trabalhavam de modo só tradicional ou só ágil. As práticas pesavam mais que o método adotado, e nenhum método ou prática garantia ou impedia a agilidade [@kuhrmann2022, p. 1].

**Agilidade como concordância.** O estudo de Matton separa concordar com os valores e concordar com os princípios. As duas medidas andam juntas só em parte: o coeficiente de concordância entre as escalas foi 0,54, e a distância crescia entre as pessoas mais entusiasmadas [@matton2025, p. 6]. Dizer sim à "colaboração com o cliente" custa pouco. Dizer sim a conversar com o cliente todos os dias custa a agenda.

**Agilidade como ideia que viaja.** Ann Fugl-Meyer passou meses dentro da administração tributária da Dinamarca, com 38 entrevistas e perto de 250 horas de observação, para sua tese de 2023. Ela trata o ágil como uma ideia que é **traduzida** em cada lugar, e que muda o lugar enquanto é mudada por ele. Perto do time, papéis e cerimônias foram copiados quase sem alteração. Quanto mais longe do time, mais a ideia foi ajustada [@fuglmeyer2023, p. 281].

| Definição | Pergunta que ela faz | O que ela não vê |
|---|---|---|
| Capacidade (Conboy) | O que aprendemos e mudamos por causa disso? | Como medir "aprender" sem depender de opinião |
| Percepção (Kuhrmann) | Quão ágil cada atividade parece a quem a faz? | Se a percepção corresponde ao que chega a quem usa |
| Concordância (Matton) | A pessoa endossa os valores e os princípios? | O que ela faz na segunda-feira |
| Tradução (Fugl-Meyer) | No que a ideia virou aqui, e quem ganhou poder com ela? | Se o resultado para quem usa melhorou |

As definições não se contradizem: olham camadas diferentes. O erro está em medir uma e concluir sobre outra, como fez a clínica quando contou rituais e concluiu sobre agilidade.

## Uma teoria rival: não existe jeito melhor, existe jeito que combina
Até aqui o ágil apareceu como capacidade que qualquer organização deveria querer. A **teoria da contingência**, dos estudos de organizações, discorda da premissa. Burns e Stalker, em 1961, descreveram dois tipos de estrutura. A mecanicista tem tarefas especializadas, autoridade no centro e regras padronizadas. A orgânica tem equipes de várias funções, decisão espalhada e poucos controles. Nenhuma é superior: a primeira combina com ambiente estável, a segunda com ambiente instável.

Chegamos a essa obra por uma dissertação brasileira que a usa bem. Camila Franzolin estudou uma grande empresa de meios de pagamento. Em 2010 acabou a exclusividade das bandeiras de cartão, a concorrência entrou, e o ambiente estável virou instável. A autora lê a adoção do ágil como a tentativa de sair de uma estrutura mecanicista para uma orgânica, provocada por essa mudança de fora [@franzolin2019, p. 119]. Repare no que a teoria faz: ela explica por que a mesma empresa podia dispensar o ágil em 2005 e precisar dele em 2015, sem que ninguém tivesse ficado mais ou menos esclarecido.

A discordância tem consequência prática.

| Pergunta | Quem vê o ágil como ideal | Quem vê o ágil como ajuste |
|---|---|---|
| O time de folha de pagamento é "pouco ágil". E daí? | Falta maturidade | Talvez nada: a regra muda uma vez por ano |
| Dois métodos na mesma empresa? | Transição incompleta | Situação normal |
| O que medir primeiro? | Adesão às práticas | Velocidade com que o entorno muda |

O modelo da seção sobre ciclos, mais adiante, é uma versão em números da posição contingente: sem perda de validade, o ciclo longo vence. A contingência também tem críticos. Ela pode virar desculpa ("aqui é diferente") e supõe que alguém consiga ler o ambiente corretamente antes de escolher a estrutura. Use-a como pergunta de abertura: **o que, no nosso entorno, muda mais rápido do que conseguimos decidir?** Se nada muda, o ágil terá de se justificar por outro motivo.

## Cinco vizinhos com que o Manifesto é confundido
- **Scrum.** Um arcabouço com papéis, eventos e regras, anterior ao Manifesto. Sprint e reunião diária vêm dele, e a [aula:scrum] trata do assunto.
- **Velocidade.** O texto fala em entrega frequente e em ritmo sustentável. Entregar a coisa errada mais depressa não atende a nenhum princípio.
- **Ausência de plano.** Um dos lados direitos é "seguir um plano", e tem valor. Em um levantamento com cerca de mil projetos, os que usavam métodos ágeis planejavam no início tanto quanto os outros [@serradorresumo].
- **Entrega contínua e DevOps.** São capacidades técnicas que tornam barata a entrega frequente. Um time pode tê-las e não conversar com quem usa.
- **"Mentalidade ágil".** Expressão posterior, sem definição estável. Quando ela aparece em uma avaliação de desempenho, pergunte que comportamento observável está sendo pedido.

# imagine
## A horta acerta no motivo perdido e engana em três pontos
A analogia da horta mostra bem o que acontece quando a regra sobrevive ao motivo. Ela também simplifica, e cada simplificação esconde um problema real de equipe.

**A terra responde na hora; o uso, não.** Quem põe o dedo no solo sabe em um segundo se está úmido. Um time costuma esperar semanas para saber se a função ajudou alguém. Sem essa resposta, o horário fixo pode ser a melhor escolha disponível: uma cadência é um modo barato de garantir que alguém vá olhar. O ritual é defeito quando ninguém olha, e não por ter hora marcada.

**Na horta, quem rega é quem decide.** No trabalho, muitas vezes a pessoa sabe que a rega das oito é inútil e não tem autoridade para mudar. Dizer a ela "seja mais ágil" transfere para o indivíduo um problema que é de quem fez a regra.

**A planta não disputa o conceito de boa rega.** Diretoria, time, tutores e responsável técnica podem discordar sobre o que é valor. O Manifesto põe o cliente no centro e fala pouco de quem não é cliente nem time: a recepcionista que atende o telefone quando o aplicativo falha, por exemplo.

Use a analogia para abrir a conversa. Para decidir, volte às perguntas: o que esperamos aprender com esta prática, quem vai olhar e quem pode mudar o rumo?

# preveja
## Prever agilidade pela lista de práticas é o erro mais bem documentado
A previsão intuitiva é: mais práticas ágeis, mais agilidade, melhores resultados. Três estudos com desenhos diferentes mostram onde ela falha.

O de Kuhrmann e colegas cruzou 60 métodos e práticas com 11 disciplinas de projeto, o que dá 660 combinações. Em 146 houve mudança significativa no grau de agilidade percebido [@kuhrmann2022, p. 2]. Dito de outro modo, em 514 combinações, ou 78%, usar a prática não deslocou a percepção de forma detectável. A lista de práticas informa alguma coisa, e informa pouco.

O de Hanslo e Tanner, de 2026, perguntou a 208 profissionais, mais da metade em organizações africanas, sobre 18 fatores e três critérios de sucesso. O **nível de uso do ágil** não teve relação estatisticamente significativa com o sucesso. Tiveram: eficácia do time, gestão do projeto e governança [@hanslo2026, p. 7-9]. É uma pesquisa de percepção, com amostra de conveniência, e a ausência de significância não prova ausência de efeito. Mas ela tira a sustentação da regra "quanto mais ágil, melhor".

O terceiro é mais antigo e mais instrutivo. MacCormack, Verganti e Iansiti estudaram 29 projetos de software para internet, de 17 empresas, com a qualidade avaliada por 14 especialistas independentes [@maccormack2001]. No [artigo que resume o estudo](https://sloanreview.mit.edu/article/productdevelopment-practices-that-work-how-internet-companies-build-software), dois resultados aparecem lado a lado. Pôr cedo na mão de clientes uma versão com poucas funções explicava mais de um terço da variação na qualidade. O **número** de versões beta não tinha relação com a qualidade. O que importava era a intensidade do trabalho com quem testava.

Eis a diferença entre valor e ritual, medida: a primeira conversa cedo faz diferença; repetir a cerimônia, por si, não.

## Zero mudanças em um mês é evidência fraca contra uma prática
A parte curta mandou o relatório e a ata para uma conversa, e não para o lixo. Há uma razão estatística para esse cuidado.

Suponha que uma prática mude uma decisão importante, em média, $\lambda$ vezes por mês, e que essas ocasiões apareçam de forma independente. Pelo modelo de Poisson, a chance de passar $t$ meses sem nenhuma é

$$ P(0 \text{ em } t) = e^{-\lambda t} $$

Tome uma prática que vale a pena por um evento raro: uma revisão de segurança que pega um problema sério a cada três meses. Então $\lambda = 1/3$, e a chance de um mês vazio é $e^{-1/3} \approx 0{,}72$. Em quase três de cada quatro meses, a anotação da clínica acusaria "nenhuma decisão mudou", e a prática estaria funcionando.

Quanto tempo esperar? Para que a ausência seja surpreendente, com chance menor que 5%, é preciso $e^{-\lambda t} \le 0{,}05$, o que dá $t \ge \ln 20 / \lambda \approx 3/\lambda$. No exemplo, nove meses.

| A prática muda uma decisão a cada | Chance de um mês vazio | Meses vazios até desconfiar (5%) |
|---|---|---|
| 1 semana ($\lambda \approx 4{,}3$) | 1% | menos de 1 |
| 1 mês ($\lambda = 1$) | 37% | 3 |
| 3 meses ($\lambda = 1/3$) | 72% | 9 |
| 1 ano ($\lambda = 1/12$) | 92% | 36 |

Daí sai um critério de uso. Para práticas que **prometem** efeito frequente, como a reunião diária, um mês vazio já é sinal forte. Para práticas que existem por um evento raro, como simulado de incidente, revisão de acesso ou registro exigido por lei, a contagem mensal é o instrumento errado. Avalie-as pelo dano que evitam e pela probabilidade dele. O modelo supõe ocasiões independentes e ritmo constante; na vida real elas vêm em blocos, o que pede ainda mais paciência.

## Quem prevê bem pergunta pelo mecanismo
A tese de Nagai testou uma ideia próxima desta aula. Com um modelo de equações estruturais, ele conclui que o **entendimento dos fundamentos** da agilidade se associa ao sucesso em projetos, e que acumular experiência e treinamentos, sozinho, não é o que faz a diferença [@nagai2024]. Lemos o resumo da tese, e não o texto completo, então não discutimos amostra nem tamanho do efeito.

Na prática, troque a pergunta "vocês fazem retrospectiva?" por "o que precisaria ser verdade para a retrospectiva ajudar, e isso é verdade aqui?". A segunda pergunta expõe o mecanismo: as pessoas podem falar sem medo, alguém tem autoridade para mudar, sobra tempo para testar a mudança. Se um elo falta, dá para prever o fracasso antes de marcar a reunião.

# rodar
## Um modelo pequeno: decisões envelhecem, e cada ciclo tem um custo
Por que entregar aos poucos ajudaria? A resposta de cartaz é "porque o mundo muda". Ela é incompleta: se só a mudança contasse, o melhor ciclo seria o menor possível. Existe uma força contrária, o custo fixo de cada volta: planejar, integrar, testar, publicar, reunir pessoas.

Monte o modelo com três quantidades:

- $c$, o tamanho do ciclo em semanas, isto é, o tempo entre decidir algo e ver esse algo em uso;
- $\delta$, a taxa com que as decisões perdem validade por semana (um pedido que deixou de fazer sentido, uma regra que mudou);
- $h$, o custo fixo de cada ciclo, em semanas de trabalho.

A fração do tempo que vira trabalho útil é o produto de duas partes: a que sobra depois do custo fixo e a que ainda vale quando chega.

$$ U(c) = \left(1 - \frac{h}{c}\right) e^{-\delta c}, \qquad c > h $$

::: teorema O melhor ciclo é finito quando há perda de validade
Com $h > 0$ e $\delta > 0$, a função $U$ tem um único máximo em $c > h$, no ponto

$$ c^{*} = \frac{h + \sqrt{h^{2} + 4h/\delta}}{2} $$

Com $\delta = 0$, $U$ cresce sempre com $c$: o melhor é um ciclo só.
:::

::: demonstracao
Como $U > 0$ para $c > h$, maximizar $U$ equivale a maximizar $\ln U = \ln(1 - h/c) - \delta c$. A derivada é

$$ \frac{d \ln U}{dc} = \frac{h}{c(c-h)} - \delta $$

O primeiro termo decresce de $+\infty$ (perto de $c = h$) até 0. Logo, para $\delta > 0$, a derivada se anula uma única vez, passando de positiva a negativa: é o máximo. Igualando a zero, $c^2 - hc - h/\delta = 0$, cuja raiz positiva é a fórmula do enunciado. Para $\delta = 0$ a derivada é sempre positiva, e $U$ não tem máximo finito.
:::

A tabela abaixo traz a fração útil para quatro ciclos e quatro taxas de perda, com meia semana de custo por ciclo. Os valores são inventados para mostrar o formato da curva.

| Perda por semana | Ciclo de 2 semanas | De 4 | De 13 | De 52 | Melhor ciclo |
|---|---|---|---|---|---|
| 0% | 75% | 88% | 96% | 99% | um só |
| 2% | 72% | 81% | 74% | 35% | 5,3 semanas |
| 5% | 68% | 72% | 50% | 7% | 3,4 semanas |
| 10% | 61% | 59% | 26% | 1% | 2,5 semanas |

Refaça uma casa no papel, a do ciclo de 4 semanas com perda de 2%. Depois do custo fixo sobra $1 - 0{,}5/4 = 0{,}875$. Do que chega, ainda vale $e^{-0{,}02 \times 4} = 0{,}923$. O produto é 0,81, ou 81%. O melhor ciclo dessa linha é $(0{,}5 + \sqrt{0{,}25 + 100})/2 = 5{,}3$ semanas. Em uma planilha, troque o custo fixo pelo do seu time e veja para onde o melhor ciclo anda.

Agora leia a tabela por linha. Sem perda de validade, o ciclo de um ano vence: 99% contra 88% do ciclo de quatro semanas. Com 5% de perda por semana, o ciclo de um ano entrega 7% de trabalho ainda válido, e o de quatro semanas, 72%. Com 10%, o de duas semanas passa à frente do de quatro.

```svg alt="Gráfico com três curvas de trabalho útil conforme o tamanho do ciclo. Sem perda, a curva sobe até perto de 100%. Com 2% de perda por semana, tem pico perto de 5 semanas e cai para 35% em 52. Com 10%, tem pico em 2,5 semanas e cai para perto de zero" legenda="Siga cada curva da esquerda para a direita. As bolinhas marcam o melhor ciclo. Quanto mais rápido as decisões perdem validade, mais curto é o melhor ciclo e mais caro é errar para o lado longo. Valores do modelo, com custo fixo de meia semana."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M56 30V226H390" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M56 36H390" stroke="#334155" stroke-width="1" stroke-dasharray="3 5"/><text x="50" y="41" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><path d="M56 131H390" stroke="#334155" stroke-width="1" stroke-dasharray="3 5"/><text x="50" y="136" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="138" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">13</text><text x="220" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">26</text><text x="302" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">39</text><text x="384" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">52</text><polyline points="59.8,194.3 61.0,154.8 62.3,131.0 63.6,115.2 64.8,103.9 66.1,95.4 67.3,88.8 68.6,83.5 69.9,79.2 71.1,75.6 72.4,72.5 73.6,69.9 74.9,67.7 78.0,63.1 81.2,59.8 84.3,57.1 87.5,55.0 90.7,53.3 93.8,51.8 96.9,50.6 100.1,49.6 103.2,48.7 106.4,47.9 109.5,47.2 112.7,46.6 115.8,46.0 119.0,45.5 122.1,45.0 125.3,44.6 128.4,44.3 131.6,43.9 134.8,43.6 137.9,43.3 141.1,43.0 144.2,42.8 147.3,42.6 150.5,42.3 153.6,42.1 156.8,41.9 159.9,41.8 163.1,41.6 166.2,41.4 169.4,41.3 172.6,41.1 175.7,41.0 178.8,40.9 182.0,40.8 185.2,40.6 188.3,40.5 191.4,40.4 194.6,40.3 197.8,40.2 200.9,40.1 204.0,40.0 207.2,40.0 210.3,39.9 213.5,39.8 216.7,39.7 219.8,39.7 222.9,39.6 226.1,39.5 229.2,39.5 232.4,39.4 235.5,39.3 238.7,39.3 241.8,39.2 245.0,39.2 248.2,39.1 251.3,39.1 254.4,39.0 257.6,39.0 260.8,38.9 263.9,38.9 267.0,38.8 270.2,38.8 273.4,38.8 276.5,38.7 279.6,38.7 282.8,38.6 285.9,38.6 289.1,38.6 292.2,38.5 295.4,38.5 298.5,38.5 301.7,38.4 304.9,38.4 308.0,38.4 311.1,38.3 314.3,38.3 317.4,38.3 320.6,38.3 323.8,38.2 326.9,38.2 330.1,38.2 333.2,38.2 336.3,38.1 339.5,38.1 342.6,38.1 345.8,38.1 348.9,38.0 352.1,38.0 355.2,38.0 358.4,38.0 361.6,38.0 364.7,37.9 367.8,37.9 371.0,37.9 374.1,37.9 377.3,37.9 380.4,37.8 383.6,37.8" fill="none" stroke="#34d399" stroke-width="3"/><polyline points="59.8,194.7 61.0,155.9 62.3,132.9 63.6,117.8 64.8,107.2 66.1,99.5 67.3,93.6 68.6,89.1 69.9,85.5 71.1,82.6 72.4,80.3 73.6,78.4 74.9,76.9 78.0,74.2 81.2,72.5 84.3,71.6 87.5,71.3 90.7,71.3 93.8,71.5 96.9,72.0 100.1,72.6 103.2,73.4 106.4,74.2 109.5,75.1 112.7,76.1 115.8,77.1 119.0,78.2 122.1,79.3 125.3,80.5 128.4,81.6 131.6,82.8 134.8,83.9 137.9,85.1 141.1,86.3 144.2,87.5 147.3,88.7 150.5,89.9 153.6,91.1 156.8,92.3 159.9,93.5 163.1,94.7 166.2,95.9 169.4,97.1 172.6,98.3 175.7,99.5 178.8,100.7 182.0,101.8 185.2,103.0 188.3,104.1 191.4,105.3 194.6,106.4 197.8,107.5 200.9,108.7 204.0,109.8 207.2,110.9 210.3,112.0 213.5,113.1 216.7,114.1 219.8,115.2 222.9,116.3 226.1,117.3 229.2,118.4 232.4,119.4 235.5,120.4 238.7,121.5 241.8,122.5 245.0,123.5 248.2,124.5 251.3,125.4 254.4,126.4 257.6,127.4 260.8,128.3 263.9,129.3 267.0,130.2 270.2,131.2 273.4,132.1 276.5,133.0 279.6,133.9 282.8,134.8 285.9,135.7 289.1,136.6 292.2,137.4 295.4,138.3 298.5,139.2 301.7,140.0 304.9,140.9 308.0,141.7 311.1,142.5 314.3,143.3 317.4,144.1 320.6,145.0 323.8,145.7 326.9,146.5 330.1,147.3 333.2,148.1 336.3,148.9 339.5,149.6 342.6,150.4 345.8,151.1 348.9,151.8 352.1,152.6 355.2,153.3 358.4,154.0 361.6,154.7 364.7,155.4 367.8,156.1 371.0,156.8 374.1,157.5 377.3,158.2 380.4,158.8 383.6,159.5" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="9 5"/><polyline points="59.8,196.2 61.0,160.2 62.3,140.0 63.6,127.7 64.8,119.8 66.1,114.7 67.3,111.4 68.6,109.3 69.9,108.2 71.1,107.7 72.4,107.7 73.6,108.0 74.9,108.7 78.0,111.2 81.2,114.6 84.3,118.3 87.5,122.3 90.7,126.3 93.8,130.4 96.9,134.4 100.1,138.4 103.2,142.2 106.4,146.0 109.5,149.6 112.7,153.0 115.8,156.4 119.0,159.6 122.1,162.7 125.3,165.6 128.4,168.5 131.6,171.2 134.8,173.7 137.9,176.2 141.1,178.6 144.2,180.8 147.3,183.0 150.5,185.0 153.6,187.0 156.8,188.8 159.9,190.6 163.1,192.3 166.2,193.9 169.4,195.5 172.6,196.9 175.7,198.3 178.8,199.7 182.0,200.9 185.2,202.1 188.3,203.3 191.4,204.4 194.6,205.4 197.8,206.4 200.9,207.4 204.0,208.3 207.2,209.1 210.3,209.9 213.5,210.7 216.7,211.5 219.8,212.2 222.9,212.8 226.1,213.5 229.2,214.1 232.4,214.7 235.5,215.2 238.7,215.7 241.8,216.2 245.0,216.7 248.2,217.1 251.3,217.6 254.4,218.0 257.6,218.4 260.8,218.7 263.9,219.1 267.0,219.4 270.2,219.8 273.4,220.1 276.5,220.3 279.6,220.6 282.8,220.9 285.9,221.1 289.1,221.4 292.2,221.6 295.4,221.8 298.5,222.0 301.7,222.2 304.9,222.4 308.0,222.6 311.1,222.7 314.3,222.9 317.4,223.0 320.6,223.2 323.8,223.3 326.9,223.5 330.1,223.6 333.2,223.7 336.3,223.8 339.5,223.9 342.6,224.0 345.8,224.1 348.9,224.2 352.1,224.3 355.2,224.4 358.4,224.5 361.6,224.5 364.7,224.6 367.8,224.7 371.0,224.7 374.1,224.8 377.3,224.9 380.4,224.9 383.6,225.0" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="3 5"/><circle cx="89.1" cy="71.2" r="6" fill="#facc15"/><circle cx="71.8" cy="107.6" r="6" fill="#fb8b8b"/><text x="250" y="58" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">sem perda</text><text x="218" y="94" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">perde 2% por semana</text><text x="172" y="176" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">perde 10% por semana</text><text x="222" y="274" font-size="15" fill="#a9b7c6" text-anchor="middle">tamanho do ciclo, em semanas</text><text x="56" y="18" font-size="15" fill="#a9b7c6" text-anchor="start">trabalho ainda útil</text></svg>
```

## O que o modelo ensina sobre a hora de não iterar
**A virada acontece cedo.** Em que taxa de perda o ciclo de 4 semanas empata com o de 52? Igualando $U(4)$ e $U(52)$, chega-se a $\delta = \ln(0{,}9904/0{,}875)/48 \approx 0{,}26\%$ por semana, cerca de 13% ao ano. Um projeto em que mais de um oitavo das decisões perde validade em doze meses já ganha com ciclos curtos, se o custo por ciclo for esse.

**O custo fixo é uma alavanca.** Se o time reduz $h$ de meia semana para um décimo, com $\delta = 5\%$, o melhor ciclo cai de 3,4 para 1,5 semana, e a fração útil sobe de 72% para 87%. Automatizar testes e publicação serve ao valor "responder a mudanças" pela via econômica: torna barato mudar de ideia. É por isso que o nono princípio, sobre excelência técnica, não é um adendo.

**Taxas diferentes convivem no mesmo produto.** Na clínica, a tela de agendamento muda com o gosto dos tutores; o registro de vacinas segue norma estável. Um ciclo único para as duas é um erro de quem quer uniformidade. O que custa caro desfazer pede outro cuidado, assunto da [aula:emergente].

::: limite O que ficou de fora
O modelo supõe que toda decisão perde validade no mesmo ritmo, que nada se aprende dentro do ciclo e que a entrega em uso revela o erro. Ele ignora irreversibilidade, dependência entre partes e gente cansada de recomeçar. Sirva-se dele para discutir ordem de grandeza e direção. Não o use para "calcular a sprint ideal" de um time real.
:::

## Em laboratório, iterar ajudou, e as condições importam
O modelo é uma dedução. Há evidência experimental de que o fluxo iterativo produz melhor trabalho? Kagan, Jost, Schiffels e Lieberum fizeram uma série de experimentos com 638 participantes em uma universidade alemã. Em uma tarefa inspirada em palavras cruzadas, parte das pessoas terminava um componente e depois o outro; outra parte podia alternar [@kagan2026, p. 9-11].

Quem trabalhou de modo iterativo teve desempenho entre 14 e 28 pontos percentuais maior nas regressões com controles. A explicação que os autores sustentam é interessante: alternar entre partes evita que a pessoa fique refinando a primeira boa ideia. E o efeito aparecia mesmo quando o tempo dedicado a cada parte era igual, então não se tratava de administrar melhor o relógio.

As condições de contorno valem mais que a manchete [@kagan2026, p. 26-27]:

- a vantagem era grande no começo e diminuía, ou se invertia, na segunda metade do tempo;
- quando o resultado era a soma das partes, e não a parte mais fraca, os dois modos empatavam;
- em problemas "lisos", em que melhorar aos poucos leva ao ótimo, não houve diferença;
- quem começou pela parte mais fácil, em sequência, também empatou.

Traduzindo para o trabalho, com a cautela de quem sai de um jogo de doze minutos para um projeto de meses: iterar rende mais quando o problema é novo, quando o produto vale tanto quanto a pior das partes e quando há risco de se apaixonar pela primeira solução. Um serviço repetido, de caminho conhecido, ganha pouco. O estudo é individual, com estudantes, e está em versão preliminar; os próprios autores dizem que as tarefas são um recorte da inovação real.

::: experimento Meça a validade das suas decisões
Pegue 20 itens que o time decidiu fazer há três meses. Para cada um, responda: sabendo o que sabemos hoje, decidiríamos igual? Se 5 dos 20 mudaram em 13 semanas, a perda semanal estimada é $\delta = -\ln(15/20)/13 \approx 2{,}2\%$. Anote também o custo fixo de uma entrega, em dias. Compare o seu ciclo com $c^{*}$ e trate a diferença como pergunta, porque vinte itens dão uma estimativa grosseira.
:::

# linhas
## Os quatro valores, lidos como hipóteses
Um valor não se prova. Mas cada frase do Manifesto carrega uma aposta sobre como o trabalho funciona, e apostas podem ser examinadas. Para cada uma, veja o mecanismo, a evidência e o ponto em que ela falha.

### Pessoas e interações mais que processos e ferramentas
**A aposta:** em trabalho incerto, a conversa resolve o que o procedimento não previu.

**A evidência:** a revisão sistemática de Dybå e Dingsøyr, que partiu de 1996 trabalhos e ficou com 36, conclui que o apoio mais forte e mais relevante para a prática vem dos poucos estudos com times maduros, e aponta para fatores humanos: autonomia individual equilibrada com autonomia do time e responsabilidade perante a empresa, confiança, habilidade de convivência [@dyba2008, p. 852].

**Onde falha:** processo também protege pessoas. Uma regra escrita de plantão impede que a escala caia sempre sobre quem não sabe dizer não. Tratar todo processo como burocracia costuma favorecer quem já tem voz na sala.

### Software em funcionamento mais que documentação abrangente
**A aposta:** só o uso mostra se entendemos o problema; papel aprovado dá uma certeza falsa.

**A evidência:** o estudo de MacCormack vai nessa direção, com a versão inicial na mão de clientes explicando uma parte grande da qualidade final [@maccormack2001].

**Onde falha:** software funcionando mede o passado. Quem vai manter, auditar ou operar precisa de registro. E há fatos que o software não mostra: por que uma alternativa foi recusada, que risco foi aceito e por quem. O adjetivo da frase, "abrangente", faz diferença: o alvo é o volume sem leitor.

### Colaboração com o cliente mais que negociação de contratos
**A aposta:** ninguém especifica bem, de antemão, o que ainda não viu.

**A evidência:** clientes relatavam satisfação com as oportunidades de opinar e de mudar. Só que o papel de cliente presente em tempo integral se mostrou estressante e insustentável por períodos longos [@dyba2008, p. 850]. A colaboração tem um custo que recai sobre uma pessoa, e quase nunca aparece no orçamento.

**Onde falha:** quando os interesses divergem de fato. Contrato é o que resta quando a boa vontade acaba. Entre empresas, e no setor público, a frase precisa virar cláusula: como se aceita, como se muda, como se sai. Veja [aula:clausulas].

### Por que nenhum contrato consegue ser completo
A economia tem uma teoria inteira sobre a terceira frase do Manifesto, premiada em 2016. Oliver Hart partiu de uma constatação: as partes quase nunca conseguem escrever, de antemão, o que fazer em cada situação futura. Contratos são **incompletos**. O que se pode escrever é outra coisa: **quem tem o direito de decidir** quando surgir o que não estava previsto [@nobel2016]. Quem fica com esse direito leva vantagem na negociação seguinte, e por isso investe mais.

Leia o Manifesto com essa lente. A frase deixa de opor boa vontade a papel. Ela passa a dizer: em trabalho de descoberta, a lista de entregas é a parte do contrato que envelhece primeiro. Então gaste a tinta na regra de decisão: quem reordena a lista, quem aceita, como se encerra, de quem é o software.

Bengt Holmström, que dividiu o prêmio, acrescenta um alerta. Quando a pessoa tem várias tarefas e o pagamento depende só da que se mede sem esforço, ela abandona as outras [@nobel2016]. Um contrato que paga por ponto entregue compra pontos, e a qualidade que ninguém mede vai embora. Com a sprint paga por calendário acontece o inverso: a medição some, e resta confiar.

| Contrato | O que acontece com o imprevisto | Risco principal |
|---|---|---|
| Escopo e preço fechados | Aditivo, disputa | Entregar o combinado, já inútil |
| Pagamento por tempo ou por sprint | Quem contrata redireciona | Pagar por presença |
| Pagamento por resultado em uso | A empresa contratada decide como | Resultado depende de coisas que ela não controla |
| Curto, com saída barata | Uma das partes sai | Perder conhecimento a cada troca |

Nenhuma linha é a "contratação ágil". A última carrega uma ideia que as outras escondem: o direito de sair sem ruína vale como instrumento de colaboração. Quem pode ir embora é ouvido. A escolha é de desenho, com apoio jurídico, e a [aula:saida] trata do assunto.

### Responder a mudanças mais que seguir um plano
**A aposta:** o custo de mudar pode ser mantido baixo ao longo do projeto.

**A evidência:** uma crença antiga da engenharia diz que corrigir tarde custa muito mais. Menzies e colegas testaram essa ideia em 171 projetos de 2006 a 2014 e não encontraram apoio para ela: o esforço de resolver um problema em fase posterior não era maior de forma consistente nem substancial [@menzies2016, p. 1]. Isso favorece a aposta. Mas leia o aviso que os autores põem no começo: todos os projetos usavam um mesmo processo disciplinado, criado pela instituição em que dois deles trabalhavam; os projetos eram pequenos ou médios, com mediana de 46 dias; e o que se mediu foi defeito antes da entrega [@menzies2016, p. 3; @menzies2016, p. 10].

**Onde falha:** em decisões que criam dependentes. Um defeito em uma tela é barato de corrigir; um formato de dado que quarenta sistemas já leem, não. "O custo de mudar é baixo" é uma propriedade que se constrói em algumas partes do sistema, e não uma verdade geral.

## Os doze princípios formam cinco famílias, e algumas brigam entre si
A segunda página do Manifesto traz doze princípios. A tabela os agrupa e propõe, para cada família, uma pergunta que se responde com um fato. O agrupamento e as perguntas são da aula; a numeração segue a ordem do texto original.

| Família | Princípios | Pergunta verificável |
|---|---|---|
| Valor cedo e sempre | 1, 3, 7 | Em que data algo novo chegou a quem usa, e quem confirmou que serviu? |
| Mudança bem-vinda | 2, 10 | O que deixamos de fazer neste mês porque aprendemos algo? |
| Gente que conversa e confia | 4, 5, 6, 11 | Que decisão o time tomou sozinho? Qual precisou subir, e por quê? |
| Ritmo e técnica | 8, 9 | Daria para manter esta semana por um ano? O que ficou mais difícil de mudar? |
| Aprender sobre si | 12 | Que combinado mudou depois da última conversa sobre o nosso jeito de trabalhar? |

Os princípios não são um pacote sem atrito. Três tensões aparecem em quase todo time:

- **Mudança a qualquer hora (2) contra ritmo sustentável (8).** Acolher pedido tardio é vantagem para quem pede. Se nada sai da lista quando algo entra, a vantagem é paga com hora extra. A saída é o décimo princípio, o do trabalho que se deixa de fazer: toda entrada pede uma saída.
- **Entrega frequente (3) contra excelência técnica (9).** No modelo da parte anterior, as duas se reforçam, porque a boa técnica baixa o custo do ciclo. No curto prazo elas competem pelas mesmas horas. Sem uma parcela combinada para a técnica, vence a entrega, e o custo do ciclo sobe em silêncio.
- **Time que se organiza (11) contra patrocinador que cobra data.** Autonomia sobre o *como* não inclui, sozinha, autonomia sobre o *quê* e o *quando*. Dizer "vocês são auto-organizados" a quem recebeu prazo e escopo fechados nomeia uma liberdade que não existe.

O sexto princípio merece uma nota histórica. Ele aponta a conversa face a face como o modo mais eficaz de passar informação ao time. Em 2001, a alternativa habitual era o documento ou o telefone. Hoje há times inteiros espalhados por fusos. A leitura da aula é preservar o motivo, que é a riqueza da troca e a resposta imediata, sem transformar presença física em prova de comprometimento. Quem cuida de alguém, mora longe ou se concentra melhor em silêncio não é menos ágil. A [aula:assincrono] mostra como decidir sem reunir.

## O oitavo princípio tem a evidência mais incômoda
O princípio do ritmo sustentável diz que patrocinadores, quem desenvolve e quem usa deveriam conseguir manter o passo por tempo indefinido. Costuma ser lido como gentileza. A pesquisa sobre pressão de prazo sugere que ele é uma escolha entre dois resultados.

Kuutila e colegas examinaram 5.414 fontes e ficaram com 102 trabalhos sobre pressão de tempo em software. A maioria dos estudos de melhor qualidade relata as duas coisas juntas: a produtividade **sobe** e a qualidade **cai** [@kuutila2020, p. 1]. É por isso que a pressão se renova. Quem aperta vê o ganho nesta semana. O custo aparece meses depois, em outro indicador e, muitas vezes, em outra equipe.

O efeito sobre pessoas segue o mesmo desenho de prazo curto e longo. Há relatos de mais motivação no começo, e de estresse, infelicidade e esgotamento quando a pressão continua [@kuutila2020, p. 31]. A mesma revisão encontra estudos em que métodos ágeis reduziram hora extra e ajudaram a lidar com o estresse, com ciclos curtos no lugar de um grande prazo final [@kuutila2020, p. 30; @kuutila2020, p. 51]. Isso reforça a leitura de que o ciclo curto protege quando alivia o prazo grande, e machuca quando é somado a ele.

Uma pergunta para levar à liderança: **quando apertamos o prazo na última vez, medimos a qualidade três meses depois?** Quase ninguém mede. Sem essa medida, a organização só enxerga a metade boa do efeito e aprende a lição errada.

## Ler o texto original é parte do método
Uma boa prova de que o time discute o Manifesto, e não a fama dele, é a capacidade de responder a três perguntas com a página aberta:

1. Que frase do texto sustenta esta prática? Se nenhuma, ela pode ser útil do mesmo jeito, só que o argumento "porque é ágil" cai.
2. O que há de valor no lado direito, aqui, neste mês?
3. Que princípio esta prática **prejudica**? Toda prática custa a algum deles.

# quebre
## O ritual sobrevive porque rende legitimidade
Por que uma organização mantém reuniões que não mudam nada? A resposta mais influente vem da sociologia e é anterior ao software ágil. Em 1977, John Meyer e Brian Rowan argumentaram que organizações adotam estruturas também por elas serem vistas como o jeito certo de trabalhar. Essas estruturas funcionam como mitos: trazem legitimidade, recursos e estabilidade, ajudem ou não a atividade. Para preservar a legitimidade sem atrapalhar o trabalho, a estrutura é **desacoplada** do que se faz, e a inspeção dá lugar à confiança e à boa-fé [@meyer1977].

Boxenbaum e Jonsson, revisando quarenta anos dessa linha, tiram um corolário que serve de teste: quem se desacopla evita ser examinado de perto, ou tenta controlar o exame [@boxenbaum2017, p. 8]. Traduza para o time: se a pergunta "o que mudou por causa disso?" causa irritação, há um indício de que a prática está ali para ser vista.

```svg alt="Duas caixas separadas por um elo partido. Em cima, o que se mostra: diária, quadro e nota 100%. Embaixo, o que acontece: 75 dias sem novidade em uso" legenda="Compare a caixa de cima com a de baixo. O elo partido é o desacoplamento: a estrutura visível e o trabalho seguem separados enquanto ninguém os compara. Perguntar o que mudou por causa de cada prática refaz o elo."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="14" width="372" height="100" rx="12" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="200" y="40" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">O que se mostra</text><rect x="28" y="54" width="108" height="44" rx="8" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="82" y="82" font-size="15" fill="#e6edf3" text-anchor="middle">diária</text><rect x="146" y="54" width="108" height="44" rx="8" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="200" y="82" font-size="15" fill="#e6edf3" text-anchor="middle">quadro</text><rect x="264" y="54" width="108" height="44" rx="8" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="318" y="82" font-size="15" fill="#e6edf3" text-anchor="middle">nota 100%</text><path d="M200 114V134M200 156V176" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M186 140l28 10M186 150l28 -10" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><text x="228" y="150" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">ninguém compara</text><rect x="14" y="176" width="372" height="100" rx="12" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="200" y="202" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">O que acontece</text><text x="200" y="232" font-size="16" fill="#e6edf3" text-anchor="middle">75 dias sem novidade em uso</text><text x="200" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">quem marca consulta não percebeu nada</text></svg>
```

Três pressões empurram para a cópia, segundo a mesma tradição. Aplicadas ao ágil, na leitura da aula: a **coercitiva**, quando a matriz ou o edital exige; a **imitativa**, quando se copia a empresa admirada porque ninguém sabe ao certo o que funciona; a **normativa**, quando a formação e os certificados da profissão ensinam um modo como o correto. Nenhuma delas pergunta se o problema da clínica pede aquela prática.

A tese de Fugl-Meyer mostra o fenômeno por dentro e corrige uma simplificação. Na administração tributária dinamarquesa, o ágil era defendido como caminho necessário para virar uma organização legítima de tecnologia. Havia mito, portanto. Mas havia também mudança de verdade: times que se organizam, outro modo de entregar, e uma redistribuição de poder em que profissionais de TI ganharam terreno sobre gerentes e especialistas em tributos [@fuglmeyer2023, p. 283-284]. "É só teatro" e "é pura melhoria" erram do mesmo modo, porque dispensam olhar quem passou a decidir o quê.

## Uma explicação rival: o ritual gruda porque faz o grupo existir
A explicação pela legitimidade olha para fora: a prática agrada a quem observa. A psicologia social oferece outra, que olha para dentro. Lucas Gren reviu práticas ágeis comuns à luz de duas teorias antigas: a da **identidade social**, em que parte de quem somos vem dos grupos a que pertencemos, e a da **socialização**, que descreve como alguém entra em um grupo, é aceito e muda de papel nele [@gren2020, p. 2-3].

Por esse caminho, a reunião diária em frente ao quadro faz algo que a contagem de decisões não capta. Juntar pessoas de áreas diferentes no mesmo encontro frequente reduziria a rivalidade entre "nós" e "eles" e ajudaria a formar uma ideia comum do trabalho [@gren2020, p. 4]. O autor avisa que falta testar isso em equipes de software: é uma proposta, com apoio em outras áreas.

As duas explicações preveem coisas diferentes, e dá para separá-las.

| Se o ritual existe por... | Quando ninguém de fora olha | Quando o time muda de gente |
|---|---|---|
| Legitimidade | A prática afrouxa | Continua igual, por ser exigida |
| Pertencimento | A prática continua | Fica mais importante por um tempo |

A consequência para a clínica é de cuidado. Antes de cortar uma prática que "não muda nada", pergunte se ela é o único momento em que a pessoa recém-chegada é vista. Se for, o corte economiza horas e cobra em isolamento, e ninguém ligará uma coisa à outra. Dá para manter a função com outra forma: um café sem pauta custa menos que uma reunião de situação e assume o que é.

## A medicina já testou a diferença entre ter a lista e usar a lista
Em 2009, um estudo em oito hospitais de oito cidades, de Seattle a Ifakara, introduziu uma lista de 19 itens para a equipe conferir em cirurgias. A morte até trinta dias caiu de 1,5% para 0,8%, e as complicações, de 11% para 7% [@haynes2009]. Poucas intervenções tão baratas mostraram tanto. Sistemas de saúde no mundo todo passaram a exigir a lista.

A província canadense de Ontário a adotou em toda a rede. Urbach e colegas compararam os três meses antes e os três depois, em 101 hospitais, com mais de 200 mil procedimentos. A morte foi de 0,71% para 0,65%, e as complicações, de 3,86% para 3,82%. Nenhuma das diferenças foi estatisticamente significativa [@urbach2014].

A mesma lista, dois resultados. As explicações possíveis são as mesmas que cabem ao ágil:

- **Quem adota por escolha é diferente.** Os oito hospitais participavam de um programa, com apoio e atenção. Ontário generalizou.
- **O ponto de partida pesa.** Onde morriam 1,5%, havia mais a ganhar do que onde morriam 0,71%.
- **Marcar não é conferir.** O estudo de Ontário perguntou aos hospitais quando a lista foi adotada, e não observou como era usada em cada sala. A equipe pode ter marcado os itens sem conversar.
- **O primeiro estudo pode ter exagerado.** Comparar antes e depois, sem grupo de controle, deixa entrar qualquer outra melhoria do período. Isso vale também para o segundo.

O paralelo com software é da aula. Ele ajuda por um motivo: em cirurgia, o desfecho é contado por gente de fora e ninguém discute o que é morrer. Mesmo assim, foi preciso uma rede inteira para descobrir que exigir a prática não reproduz o efeito. Em software, em que o desfecho é relatado por quem adotou, a dúvida deveria ser maior.

A lista não ficou inútil. O próprio objetivo dela, segundo o estudo de 2009, era melhorar a comunicação da equipe. Obrigar o papel é possível. Obrigar a conversa, não.

## A nota de agilidade erra de três maneiras ao mesmo tempo
O 100% da clínica reúne três defeitos que vale separar, porque cada um tem conserto próprio.

1. **Mede presença, e não efeito.** O conserto é olhar para o que chegou a quem usa.
2. **Soma coisas que não se compensam.** Ter quadro não compensa não entregar. Uma média esconde o componente que está em zero, e o produto vale o que vale a pior parte.
3. **Vira meta.** Assim que a nota decide bônus, cumprir o ritual fica mais barato que resolver o problema. É o tema da [aula:goodhart].

Modelos de maturidade ágil em cinco níveis sofrem dos três. Eles ajudam quando servem de roteiro para conversa dentro do time. Fazem mal quando comparam times ou justificam contratação.

## "Ágil funciona" é uma afirmação com menos apoio do que parece
Procure a base da frase e você encontrará degraus muito diferentes.

| Estudo | Desenho e amostra | O que permite dizer | O que não permite |
|---|---|---|---|
| Dybå e Dingsøyr (2008) | Revisão de 33 estudos primários até 2005 | Há relatos de ganho em satisfação e adaptação | A força da evidência foi classificada como **muito baixa** |
| Serrador e Pinto (2015) | Questionário, 1.002 projetos | Mais uso de ágil acompanha mais sucesso relatado | Causa: quem respondeu descreveu projetos que já sabia terem dado certo ou errado |
| Kuhrmann e outros (2022) | Questionário, 556 respostas | Práticas pesam mais que o rótulo do método | Efeito sobre resultado: mediu percepção de agilidade |
| Hanslo e Tanner (2026) | Questionário, 208 pessoas | Time, gestão e governança se associam ao sucesso | Que o nível de ágil não importe em outro contexto |
| Kagan e outros (2026) | Experimentos, 638 participantes | Alternar causou melhora em certas tarefas | O tamanho disso em um projeto com gente, prazo e política |

O primeiro caso merece a leitura completa. Dos 33 estudos, 25 não tinham uma forma de recrutar participantes adequada ao objetivo, e 23 não comparavam com outro grupo. Os três que viram ganho de produtividade no ágil tampouco garantiam comparação sem viés [@dyba2008, p. 850-851]. É uma revisão antiga, dominada por Extreme Programming, e a pesquisa melhorou depois.

O segundo mostra uma ameaça sutil. As pessoas convidadas descreviam um projeto mais bem-sucedido e um menos [@serradorresumo]. Quem lembra de um sucesso tende a lembrá-lo como flexível e colaborativo. A memória do resultado colore a memória do método.

## Dois números que andam juntos podem não se tocar
Há uma explicação ainda mais simples para a correlação entre ágil e sucesso: uma terceira coisa puxa as duas. Organizações com gente experiente, patrocínio e pouca pressa artificial adotam ágil com mais facilidade **e** entregam melhor, com qualquer método.

Imagine esse mundo com números. O ágil, aqui, não causa nada: tanto ele quanto o sucesso dependem de uma base comum, que ninguém mediu.

| Parte da nota | Peso na nota de ágil | Peso na nota de sucesso |
|---|---|---|
| Base comum (experiência, patrocínio) | 0,6 | 0,6 |
| Parte própria, sem ligação com a outra | 0,8 | 0,8 |

A conta cabe em três linhas. Suponha que a base e as partes próprias variem sem ligação entre si, todas com variância 1.

1. A variância de cada nota é $0{,}6^2 + 0{,}8^2 = 0{,}36 + 0{,}64 = 1$.
2. As duas notas só têm a base em comum. A covariância entre elas é $0{,}6 \times 0{,}6 = 0{,}36$.
3. Com variância 1 dos dois lados, a correlação é a própria covariância: **0,36**.

Agora compare só projetos com a mesma base. O que sobra em cada nota é a parte própria, e uma não sabe da outra: a correlação é **zero**. Um sorteio de 20 mil projetos inventados, feito para esta aula, deu 0,36 para todos e 0,01 para os de base quase igual.

A correlação de 0,36 sai de um mundo em que adotar ágil não muda o resultado de nenhum projeto. Quando comparamos projetos com base parecida, ela some. Um questionário que não meça a base verá o 0,36 e escreverá que ágil melhora projetos.

Isso não prova que o efeito real seja zero. Prova que o dado de correlação não distingue os dois mundos. Para separá-los seria preciso comparar projetos parecidos, acompanhar os mesmos times antes e depois, ou sortear quem muda primeiro.

## Um caso público em que o nome não salvou
Em 2010, o ministério britânico do trabalho e pensões começou o Universal Credit, que juntaria vários benefícios sociais em um. O método tradicional levaria o lançamento a abril de 2015. O ministério queria outubro de 2013 e optou por uma abordagem ágil, a primeira vez em um programa desse porte. O National Audit Office, órgão de auditoria, examinou o programa em 2013 [@nao2013, p. 7-8; @nao2013, p. 30-31].

O que a auditoria registrou:

- dificuldade de encaixar o ágil nos contratos, na governança e no controle que já existiam;
- ausência, por todo o programa, de uma visão detalhada de como o serviço funcionaria, apesar de avisos repetidos;
- **nenhuma medida adequada de progresso**;
- mentalidade de fortaleza na equipe e uma cultura de só relatar boas notícias;
- 34 milhões de libras em ativos de TI dados como perdidos, 17% do total.

Quem é a favor e quem é contra o ágil usa esse caso, e os dois leem pela metade. O método foi escolhido para caber em uma data cuja origem o ministério não soube explicar, e o escritório do governo responsável por projetos considerou que, até a reformulação de 2013, o ágil **nunca** havia sido adotado de forma apropriada ali [@nao2013, p. 31]. Leia de volta os princípios. O sétimo fala em software funcionando como medida de progresso, e não havia medida. O quinto fala em confiança, e só circulava notícia boa.

O caso não prova que ágil fracassa nem que teria dado certo se fosse "de verdade". Este segundo argumento é uma armadilha: se todo fracasso é explicado por falta de pureza, nenhuma evidência poderia contar contra o método. O que o caso mostra é mais modesto e mais útil. Trocar o vocabulário sem mexer em contrato, prazo, medida e liberdade de dar má notícia deixa o risco onde estava, com a desvantagem de que ele fica mais difícil de enxergar.

## Um segundo caso, contado como vitória, também tem dois lados
O FBI, a polícia federal americana, tentava trocar seu sistema de investigação desde o começo dos anos 2000. A primeira tentativa foi abandonada. A segunda, o Sentinel, começou em 2006, atrasou e encareceu. Em 2010 o órgão tirou da empresa contratada a gestão e boa parte do desenvolvimento, e adotou um plano ágil de 48 semanas [@charette2010]. O sistema entrou em uso em julho de 2012. É um dos exemplos mais repetidos de que ágil funciona no governo.

Quem audita conta uma história mais rica. Na semana 44 das 48 previstas, a metade das funções planejadas estava pronta, e o plano cresceu para 68 semanas [@charette2012]. O sistema chegou, portanto, com um atraso que os ciclos curtos deixaram **visível** cedo, e não com o prazo cumprido. Ver o atraso antes do fim já tem valor: dá tempo de decidir.

Dois anos depois do lançamento, a inspetoria perguntou a quem usava [@oig2014]:

- a maioria disse que o sistema melhorou o trabalho do órgão como um todo e o compartilhamento de informação;
- a maioria dos agentes especiais disse que ele **diminuiu** sua produtividade diária, por causa do tempo gasto indexando documentos;
- só 42% de quem usava a busca encontrava com frequência o que precisava;
- o orçamento passou de 451 para 551,4 milhões de dólares, somando operação, manutenção e funções novas.

Compare com o Universal Credit. Nos dois, a palavra "ágil" aparece no meio de um programa em apuros. Em um, contrato e controle ficaram como estavam. No outro, o órgão mudou quem decidia: trouxe o desenvolvimento para dentro. É uma diferença de **direito de decisão**, e não de cerimônia, e casa com a leitura econômica do contrato incompleto. Dois casos não provam essa explicação, e há muitas outras diferenças entre eles.

O detalhe da indexação merece ficar na memória. Alguém conferiu, a cada duas semanas, que a função estava pronta. Pelo visto, faltou medir quanto ela pesava para quem investigava. Função aceita e função que ajuda são coisas distintas, até em um projeto que deu certo.

## Quem paga quando a prática vira controle
O Manifesto fala em ambiente e confiança. A pesquisa sobre trabalho pergunta se a promessa se cumpre, e para quem.

Hodgson e Briand acompanharam um time de um estúdio de jogos no Canadá, com entrevistas e observação. O título do artigo já traz o diagnóstico, ao falar em ilusões de autonomia: a liberdade do time ágil é examinada dentro de relações de poder financeiras e organizacionais que ele não controla [@hodgson2013]. Visibilidade é o ponto delicado. Um quadro que mostra o trabalho a quem o faz ajuda a coordenar. O mesmo quadro, lido por quem avalia, vira vigilância de hora em hora.

Do outro lado, Pfeiffer, Sauer e Ritter estudaram casos de desenvolvimento de software e concluíram que métodos ágeis **podem** proteger contra o estresse e contra a autoexploração. O espaço seguro, dizem, é frágil e precisa de respaldo da organização [@pfeiffer2019]. Meier e colegas, com pesquisas de 2014 e 2016, viram que o estresse continuava comum em times ágeis, sobretudo entre pessoas com menos experiência, e que evitá-lo se associava a práticas colaborativas e técnicas em conjunto [@meier2018].

Os três estudos não brigam. O efeito sobre as pessoas depende de quem pode dizer não. Uma verificação honesta cabe em três perguntas:

- Quando entra um pedido novo no meio do ciclo, algo sai? Quem decide o quê?
- Os dados do time são usados para comparar pessoas?
- Alguém já parou uma prática porque ela fazia mal, e o que aconteceu com essa pessoa?

## Quando a agilidade chega por circular
Uma empresa fictícia de manutenção de elevadores tem 14 times de tecnologia. Em março, todos receberam esta mensagem:

*"A partir de 30 de junho, os 14 times trabalharão de forma ágil. Reunião diária às 9h30, sprint de duas semanas, quadro no modelo único. Otávio, da transformação, acompanhará a adesão. Não haverá exceções."*

O time de Rosana faz o sistema que manda técnicos aos prédios. Há três anos, às 6h40, ela e dois colegas falam por dez minutos com quem está saindo para a rua. É ali que se descobre que o endereço aparece cortado na tela, ou que uma peça mudou de código. Às 9h30, os técnicos estão dentro de um poço de elevador. A circular criou uma reunião diária e, sem saber, acabou com a que servia.

Rosana responde na mesma tarde: "isso é teatro". Vale parar antes de lhe dar razão inteira.

**Celina**, a diretora que assinou, passou por um vexame em dezembro. Três times disseram que tudo ia bem até a véspera, e o conselho soube do atraso por um cliente. Ela quer enxergar os 14 do mesmo jeito. **Otávio** já viu "cada um faz como quer" virar desculpa para ninguém mostrar nada, e o seu contrato será avaliado pela adesão. **Edmar**, o desenvolvedor mais novo do time de Rosana, não acha a circular um teatro. Com ela, haveria uma lista à vista. Hoje a ordem do trabalho mora na cabeça de Rosana, e ele descobre as prioridades quando erra. Quem defende o jeito do time também defende, às vezes, o próprio lugar nele.

A resposta que chegou a Celina foi escrita por Noa, principal da área. Ela tinha dois caminhos razoáveis à mão. O primeiro era cumprir e consertar depois: a ordem protege os times pequenos de anos de discussão, e a base comum ajuda quem muda de equipe. O segundo era pedir que cada time escolhesse: preserva o que funciona, e deixa Edmar sem a lista e Celina sem resposta. Noa separou o que a circular tinha misturado:

- **Igual para todos, sem exceção.** Uma lista de trabalho visível, em ordem. A cada quinze dias, algo em uso mostrado a quem usa. Atraso avisado no dia em que se sabe.
- **De cada time, por escrito.** Que reuniões faz, a que horas e com quem. Uma linha diz o que cada uma permite mudar.
- **Data para rever.** Em 90 dias, comparam-se avisos de atraso e novidades em uso. Ninguém conta reuniões.

O preço apareceu logo. Celina perdeu a frase "100% dos times ágeis", que já estava no rascunho da apresentação ao conselho. Cinco times pediram arranjos próprios, e dois ouviram não: um queria mostrar o trabalho uma vez por semestre. E Rosana teve de escrever a lista, em ordem, à vista de Edmar. Foi a parte de que ela menos gostou.

**O que a pesquisa diz sobre mandar.** Riemenschneider, Hardgrave e Davis perguntaram a 128 pessoas que desenvolviam software, em uma grande organização, se pretendiam seguir a metodologia que ela havia implantado. A ordem da empresa pesava. Pesavam também a utilidade percebida, a compatibilidade com o jeito de trabalhar e a opinião de colegas e chefias [@riemenschneider2002]. Em outro artigo de campo, os mesmos nomes encontraram os quatro fatores de novo, e a ordem era o de influência direta **mais fraca**. A conclusão deles é que mandar não garante o uso continuado [@hardgrave2003].

Isso não autoriza a frase "ordem não funciona". Ela funcionou, em parte. Lemos os dois resumos; os estudos medem intenção declarada, são anteriores à expansão do ágil e vêm cada um de uma só organização, talvez a mesma. O que sustentam é mais modesto: se a prática não parece útil nem cabe no dia, a circular compra a presença e pouca coisa além dela. Por isso a pergunta de Noa aos 14 times foi "o que isto atrapalha que hoje funciona?", e não "vocês concordam?".

::: exercicio A resposta à circular
O seu time recebeu uma ordem parecida, e uma das práticas exigidas acaba com algo que funciona. Escreva a resposta a quem assinou, em até oito frases. Depois escreva uma frase sobre o que você, pessoalmente, perde se a ordem valer.
:::
::: solucao
Uma versão: "Celina, o objetivo de ver atrasos cedo é bom, e apoiamos. Às 9h30, os técnicos estão em serviço; a nossa conversa com eles é às 6h40 e mudou 11 itens da lista no último trimestre. Propomos manter esse horário. A lista em ordem e a demonstração a cada quinze dias, adotamos já na segunda. Se em 90 dias você souber de um atraso nosso por outra pessoa, passamos ao modelo único sem discutir. Pode responder até sexta?" E a frase pessoal: "perco a liberdade de mudar a ordem do trabalho sem explicar".

**Correção, de 0 a 5.** Reconhece o problema real de quem mandou (1). Mostra com um fato o que a prática atual muda (1). Aceita alguma parte que custa ao próprio time (1). Oferece um critério que pode dar razão ao outro lado (1). A frase pessoal nomeia uma perda verdadeira, e não uma virtude disfarçada (1).
:::

**Um degrau acima.** Quem é principal traduz a ordem em dois ou três resultados inegociáveis e leva a tradução a quem assinou, antes que 14 times inventem 14 obediências. Uma diretora reconhece o caminho da circular. Em dezembro, três times esconderam um atraso porque o último a avisar tinha sido chamado à sala dela. A resposta foi exigir reuniões, e reunião nenhuma conserta o que acontece com quem avisa. O combinado sobre o que conta como pronto, que também muda de sentido quando vem de cima, está em [aula:dod].

## No Brasil, o dado conta sobre expectativa, cultura e contrato
A pesquisa nacional mais citada é a de Melo e coautores, com 471 respostas colhidas em 2011. O principal motivo para adotar ágil era aumentar a produtividade, marcado como muito importante ou mais por 91%. A iniciativa vinha sobretudo dos times e de lideranças técnicas, e não da alta direção [@melo2013, p. 12-13]. A amostra é de conveniência, reunida em listas e eventos da comunidade, o que tende a ouvir quem já gosta do tema. E o motivo declarado contrasta com o texto de 2001, que fala em valor para o cliente e em simplicidade, e não em produzir mais.

Quatorze anos depois, a dissertação de José Renato Carpi, na Unicamp, ouviu profissionais experientes para ordenar os desafios da cultura ágil em organizações brasileiras. O maior foi a própria cultura organizacional; o menor, a execução dos projetos. O autor interpreta que as empresas acreditam já saber executar [@carpi2025]. A dissertação de Isaque Vacari, na PUCRS, entrevistou quatro equipes de duas organizações públicas e concluiu que a adoção é possível, com barreiras como o hábito de detalhar tudo no início e a falta de experiência [@vacari2015].

Um caso do setor financeiro completa o quadro. Na empresa de meios de pagamento estudada por Franzolin, as maiores barreiras foram a cultura burocrática, a falta de participação dos clientes e o estilo de gestão controlador [@franzolin2019, p. 6]. O detalhe da segunda é instrutivo. Um dos entrevistados era, ele mesmo, o cliente interno, e atribuiu a pouca participação à falta de tempo. Áreas interessadas deixavam de mandar representante [@franzolin2019, p. 111]. O valor "colaboração com o cliente" falhava por agenda, e não por convicção: ninguém tinha liberado as horas de ninguém.

A mesma pesquisa ajuda a desfazer um preconceito. Havia na empresa a ideia de que contratar gente jovem resolveria. Só que metade ou mais dos respondentes entre 20 e 40 anos também relatava dificuldade com o ágil, e a autora conclui que a idade não garante domínio [@franzolin2019, p. 114]. São poucos respondentes, em uma empresa só. Serve de alerta contra um atalho, e não de estatística.

No setor público, o valor "colaboração mais que contrato" encontra a lei. O Tribunal de Contas da União levantou os riscos de contratar com métodos ágeis e concluiu que a adoção é **viável**. Entre os riscos listados estão a adaptação que desvirtua a essência do método, a exigência de artefatos desnecessários, o pagamento repetido pela mesma funcionalidade, a falta de entrega em produção para uso real e a forma de pagamento não baseada em resultado [@tcu2013]. É uma lista de rituais sem valor, escrita por um órgão de controle.

A norma seguinte foi além. A Portaria SGD/MGI nº 750, de 2023, vale para órgãos federais do sistema de TI do Executivo. Seu art. 4º pede que a contratação de desenvolvimento se paute, **preferencialmente**, por metodologia ágil. O art. 5º admite, entre as formas de pagamento, valor fixo por sprint executada, vinculado a níveis mínimos de serviço [@portaria750].

Note a tensão. Pagar por sprint compra capacidade e simplifica a gestão, e paga pelo calendário. Quem impede que a sprint vire um ritual remunerado é o nível de serviço: se ele medir documento entregue, o contrato compra teatro; se medir função em uso com qualidade, compra resultado. Lemos o corpo da portaria em um repositório jurídico, sem os anexos, e não verificamos alterações posteriores além das que ele mostra. Antes de contratar, consulte a versão vigente e a área jurídica.

# agora
## Para segunda-feira: uma página que separa valor de ritual
Antes dos exercícios, o instrumento. Ele cabe em uma folha e substitui a nota de agilidade. Preencha com o time, uma linha por prática. As três primeiras estão preenchidas com o caso da clínica.

| Prática | Serve a que valor | Promete o quê | Sinal de que cumpriu | Com que frequência | Quem pode mudar | Decisão e data |
|---|---|---|---|---|---|---|
| Relatório semanal | Nenhum que saibamos | Diretoria informada | Alguém decidiu algo com ele | Semanal | Time e diretoria | Vira uma linha; rever em 30 dias |
| Ata | Registro exigido | Prova da decisão sobre receitas | Encontramos o registro quando pedido | Raro | Responsável técnica | Manter só essa parte |
| Conversa com tutores | Colaboração | Corrigir o rumo cedo | Um item entrou ou saiu da lista | Semanal | Time | Manter |

A coluna **com que frequência** vem da conta de Poisson: ela impede de condenar em um mês o que existe para o evento raro. A coluna **quem pode mudar** vem dos estudos sobre controle: se a resposta é "ninguém aqui", o problema está fora do time, e a folha deve ir para quem tem a autoridade.

**Quando não usar.** Se o time acabou de passar por demissão ou punição, a folha será lida como lista de cortes. Cuide disso antes ([aula:segpsico]). Se uma lei exige a prática, a pergunta muda para como cumprir a lei com menos desperdício, e quem interpreta a lei é a área jurídica.

## Quatro objeções que vão aparecer, e o que responder
**"Se eu tirar o relatório, perco o controle."** Pergunte qual decisão o relatório alimentou nos últimos três meses. Se houve alguma, preserve a informação que a sustentou e corte o resto. Se não houve, o controle já não existia. Ofereça em troca algo melhor: ver a função em uso, a cada duas semanas.

**"Nosso setor é regulado, aqui não dá para ser ágil."** A regra diz o que precisa ficar registrado e por quanto tempo. Raramente diz em que ordem trabalhar. Leve a lista de registros obrigatórios à área jurídica, inclua-os na definição do que é estar pronto e siga com ciclos curtos. A leitura com piso, da primeira parte, foi feita para este caso.

**"Já tentamos, e não funcionou."** É a objeção mais valiosa. Pergunte o que foi mudado além das reuniões: quem decidia, como se pagava, o que se media. Se a resposta for "nada", a tentativa testou o ritual. Se a resposta for concreta, você acaba de ganhar o diagnóstico que faltava.

**"Então me dê uma data."** Dê uma faixa, com o que ela supõe, e diga em que dia a faixa vai ficar mais estreita. O Manifesto põe a resposta à mudança acima do plano, e não manda esconder o plano. Quem se recusa a falar de prazo em nome do ágil confirma o preconceito de quem perguntou. As aulas de [aula:faixa] e [aula:previsao] mostram como fazer a conta.

Em todas, a forma da resposta é a mesma. Reconheça o que a pessoa protege, porque quase sempre é algo do lado direito e tem valor. Depois mostre um jeito mais barato de proteger a mesma coisa.

## Exercícios
::: exercicio 1. Básico: ache o valor
Para cada frase, diga que valor do Manifesto ela invoca e se o usa bem: (a) "somos ágeis, então não escrevemos o motivo das decisões"; (b) "mostramos a tela a três recepcionistas antes de terminar"; (c) "o contrato fecha escopo, prazo e preço, e a gente responde a mudanças".
:::
::: solucao
(a) Invoca software mais que documentação, e usa mal: lê "mais que" como "em vez de". O motivo da decisão é o registro curto que o software não mostra. (b) Invoca colaboração e software em funcionamento, e usa bem, desde que algo possa mudar depois da conversa. (c) Invoca responder a mudanças, e a promessa é vazia: com os três lados fechados, toda mudança será paga em qualidade ou em hora extra. Uma das três precisa ficar aberta.
:::
::: exercicio 2. Intermediário: o peso que decide
Duas opções para a próxima semana, com notas de 0 a 10 para valor ao usuário ($a$) e segurança do registro ($b$): P = (8, 2) e Q = (5, 6). Para que pesos $w$ do lado esquerdo P vence? O que muda se a clínica exigir $b \ge 4$?
:::
::: solucao
P vence quando $8w + 2(1-w) > 5w + 6(1-w)$, isto é, $6w + 2 > 6 - w$, logo $w > 4/7 \approx 0{,}57$. Qualquer pessoa que valorize a esquerda com clareza escolhe P. Com o piso, P sai da disputa seja qual for o peso, e Q é a resposta. A discussão útil é sobre o piso: ele vem de uma obrigação real ou de um receio que ninguém examinou?
:::
::: exercicio 3. Intermediário: quanto esperar
Uma revisão de acesso acha um problema sério a cada seis meses, em média. A diretoria quer cortá-la porque ficou quatro meses sem achar nada. Qual a chance disso acontecer com a revisão funcionando? Que informação falta para decidir?
:::
::: solucao
$\lambda = 1/6$ por mês e $t = 4$, então $e^{-4/6} \approx 0{,}51$. É como tirar cara. O silêncio não diz quase nada. Falta o custo da revisão, o dano esperado de um problema não achado e a chance de outro controle o pegar. Se o dano médio é de R\$ 60 mil e a revisão custa R\$ 4 mil por mês, ela se paga em média: por mês evita $60/6 = 10$ mil e custa 4 mil. Os valores são inventados.
:::
::: exercicio 4. Avançado: o ciclo certo para duas partes
Na clínica, a tela de agendamento perde 8% das decisões por semana e o módulo de vacinas perde 0,5%. O custo fixo por ciclo é de 0,5 semana. Calcule $c^{*}$ para cada um. O time propõe um ciclo único de quatro semanas. Quanto cada parte perde em fração útil?
:::
::: solucao
Para a tela, $c^{*} = (0{,}5 + \sqrt{0{,}25 + 2/0{,}08})/2 \approx 2{,}76$ semanas, com fração útil de 65,7%. Em quatro semanas ela cai para 63,5%. Para vacinas, $c^{*} = (0{,}5 + \sqrt{0{,}25 + 2/0{,}005})/2 \approx 10{,}25$ semanas, com 90,4%; em quatro semanas, 85,8%.

A perda do ciclo único é de cerca de 2 pontos em um caso e quase 5 no outro. A curva é achatada perto do máximo, então errar o ciclo por pouco custa pouco. O ganho de um calendário só, com menos coordenação, pode compensar. O erro caro está nos extremos: ciclo de um ano para a tela daria menos de 2% de trabalho ainda válido.
:::
::: exercicio 5. Avançado: critique o estudo
Uma consultoria publica: "ouvimos 1.200 gestores; empresas com alta maturidade ágil têm 60% mais sucesso". Liste quatro razões para não concluir que o ágil causou o sucesso e desenhe a comparação que você pediria.
:::
::: solucao
(1) A mesma pessoa informou maturidade e sucesso, e a impressão geral contamina as duas respostas. (2) Uma terceira coisa, como patrocínio ou experiência, pode puxar ambas. (3) Quem fracassou e abandonou o ágil talvez nem tenha respondido. (4) Quem publica vende a solução, e "maturidade" foi definida por ela. Falta ainda dizer o que é "60% mais": diferença de pontos ou de razão, sobre que base.

A comparação melhor: escolher vinte times parecidos, medir antes o tempo entre decisão e uso e a satisfação de quem usa, relatada **por quem usa**; sortear dez para mudar agora e dez para mudar em seis meses; comparar as duas curvas. É o desenho de entrada escalonada. Continua imperfeito, porque os times conversam entre si.
:::

::: exercicio 6. Avançado: o que Ontário permite concluir
No estudo de Ontário, a razão de chances de morte depois da lista foi 0,91, com intervalo de 95% entre 0,80 e 1,03. (a) A frase "a lista não funciona" é correta? (b) Supondo que o valor verdadeiro fosse 0,91, quantas mortes a menos haveria em 100 mil cirurgias, com risco inicial de 0,71%? (c) Traduza a situação para um estudo sobre ágil.
:::
::: solucao
(a) Não. O intervalo inclui 1, então o dado é compatível com nenhum efeito, e inclui também uma queda de 20% e um aumento de 3%. A frase correta é "não se demonstrou efeito, e um efeito grande como o de 2009, perto de metade, fica fora do intervalo". (b) Com risco tão pequeno, a razão de chances é quase igual à razão de riscos: $0{,}71\% \cdot 0{,}91 \approx 0{,}65\%$. São cerca de 64 mortes a menos em 100 mil. Um efeito "não significativo" pode importar muito, se for real. (c) Um questionário que não acha relação entre ágil e sucesso também não prova que ela não exista. Olhe o intervalo: ele exclui o efeito que o fornecedor promete? Se exclui, já dá para decidir, mesmo sem saber o valor exato.
:::

::: exercicio 7. De qualificação: a prefeitura que quer ser ágil
**O caso, fictício.** A Secretaria de Saúde de uma cidade média tem um aplicativo de marcação de consultas feito por uma empresa contratada. O contrato paga valor fixo por sprint de duas semanas. Os dados do último ano:

- 24 sprints pagas, todas com ata, demonstração e relatório aprovados;
- 3 versões chegaram aos postos de saúde, em abril, maio e novembro;
- nota de satisfação da equipe da Secretaria com a empresa: 9,1 de 10;
- nas recepções, 41% das consultas ainda são marcadas em papel, eram 44% no ano anterior;
- a empresa diz que a homologação da Secretaria leva 11 semanas; a Secretaria diz que recebe versões com defeito;
- a controladoria elogiou a documentação e recomendou renovar.

A secretária pergunta: "devemos renovar, trocar de empresa ou abandonar o ágil?". Escreva um parecer de até duas páginas. Aponte o que os dados sustentam, o que não sustentam, sua recomendação e o que faria você mudar de ideia.
:::
::: solucao
**O que os dados sustentam.** Há desacoplamento: 24 ciclos de cerimônia e 3 de uso. O pagamento está preso ao calendário, e ele foi cumprido. A mudança no resultado que importa, de 44% para 41%, é pequena, e sem saber a variação de um ano para outro nem se mais postos aderiram, não dá para atribuí-la ao aplicativo.

**O que não sustentam.** Que a empresa seja ruim: 11 semanas de homologação explicariam sozinhas um intervalo longo. Que a Secretaria seja culpada: versões com defeito também explicariam a demora. As duas versões podem ser verdadeiras e se alimentar: homologação lenta junta mudanças, versões maiores trazem mais defeitos, e mais defeitos deixam a homologação mais lenta. A nota 9,1 mede a relação com a equipe da Secretaria, e não o serviço à recepção. O elogio da controladoria atesta documento.

**Uma recomendação defensável.** Prorrogar por prazo curto, com três mudanças: (1) nível de serviço ligado a uso, como número de postos com a versão nova em até três semanas depois de pronta; (2) uma pessoa de um posto de saúde com horas liberadas para participar da homologação; (3) medir, por três meses, o tempo em cada etapa entre pronto e em uso, para descobrir onde a fila está. A área jurídica diz se o contrato vigente permite alterar o nível de serviço ou se é preciso nova contratação.

**Outra igualmente defensável.** Não renovar e licitar de novo, se o contrato não puder mudar ou se já houver registro formal de defeitos recorrentes. O custo é uma transição de meses com o papel ainda vivo nas recepções.

**O que mudaria a recomendação.** Se a medição mostrar que oito das onze semanas são espera por uma assinatura, o problema é da Secretaria, e trocar de empresa não resolve. Se mostrar retrabalho por defeito em toda versão, a empresa não entrega o que foi pago.

**Como corrigir.** Dois pontos por separar ritual de uso com os números do caso; dois por recusar a atribuição de culpa com os dados disponíveis; dois por propor medida que diferencie as hipóteses; dois por considerar contrato, controle e recepção como interessados legítimos; um por declarar o custo da opção escolhida; um por dizer o que a faria mudar. Quem responde "abandonar o ágil" ou "faltou ser ágil de verdade" sem tratar a homologação perde os seis primeiros.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em times que revisam suas práticas com a folha acima, o intervalo entre entregas em uso diminui mais do que nos que não revisam?

**Método.** Série temporal interrompida com grupo de comparação, em 8 a 12 times de uma mesma organização. Metade usa a folha no primeiro trimestre; a outra, no segundo. O sorteio decide quem começa.

**Dado.** Datas de entrada em uso, tiradas do registro de publicação, e não de entrevista. Junte a contagem de práticas alteradas e uma pergunta mensal anônima sobre carga de trabalho.

**Ameaças à validade.** Os times conversam e o segundo grupo se antecipa. O período tem férias e fechamento de ano. Entregar mais vezes pode ser conseguido fatiando o mesmo trabalho, então registre também se alguém usou. Com dez times, só um efeito grande será detectável: calcule o poder antes e publique o resultado mesmo se for nulo.

**Ética.** Nada de comparação entre pessoas. Os times recebem os próprios dados primeiro e podem sair.

# lembrar
## O que está em disputa hoje
::: debate O Manifesto precisa ser reescrito?
Vinte e cinco anos depois, há quem proponha substitutos. Britto e colegas, da Ericsson, publicaram em 2026 um manifesto para desenvolvimento em larga escala com inteligência artificial. Ele copia até a forma, com cinco frases do tipo "A sobre B": contexto compartilhado e conhecimento vivo sobre reuniões e documentos estáticos, intenção humana e execução por IA sobre passagens manuais entre papéis, e assim por diante [@britto2026, p. 1].

O texto é uma proposta de praticantes, e não um resultado. Ele tem o mérito de mostrar que o motivo de 2001 continua valendo quando a ferramenta muda, e o risco de repetir a história: uma forma atraente, que se espalha antes de alguém medir. Leia-o com a grade desta aula: que aposta cada frase faz, com que mecanismo, e o que contaria contra ela?

Do outro lado estão os que acham que o problema nunca foi o texto. A tese de Nagai propõe voltar aos fundamentos e critica o uso indiscriminado do ágil como remédio para qualquer doença de projeto [@nagai2024].
:::

::: debate Ágil é método, mentalidade ou projeto de poder?
Kuhrmann e colegas concluem que a agilidade não se define só no nível do processo [@kuhrmann2022]. Fugl-Meyer aceita que é método e mentalidade e acrescenta um terceiro termo: é também um conjunto de crenças de gestão que reorganiza quem manda, e por isso não é inocente [@fuglmeyer2023, p. 285]. As posições levam a perguntas distintas na hora de adotar. A primeira pergunta que práticas nos ajudam. A segunda pergunta também quem perde espaço, e se essa pessoa foi ouvida.
:::

## Três problemas em aberto, e como investigá-los
::: aberto Existe efeito causal do ágil sobre o resultado, e de que tamanho?
A revisão de Dybå e Dingsøyr pedia estudos melhores em 2008. Hanslo e Tanner, em 2026, ainda sugerem replicar com amostra maior e mais equilibrada entre regiões [@hanslo2026, p. 9].

*Como atacar:* entrada escalonada de times, com medida de resultado que não venha de quem adotou. *Ameaça:* ágil não é um tratamento único, e cada time faz o seu. Talvez a pergunta certa seja sobre um componente de cada vez, como fez o experimento sobre alternância [@kagan2026].
:::
::: aberto Concordar com o valor prevê fazer?
Matton e colegas dizem que falta ligar as escalas a critérios externos, como desempenho e eficácia do time, e validá-las em outros países [@matton2025, p. 7].

*Como atacar:* aplicar as duas escalas em times brasileiros e observar, por três meses, as decisões registradas. *Ameaça:* responder ao questionário já muda o comportamento, e a tradução das frases altera o que elas pedem.
:::
::: aberto Como contratar valor sem comprar ritual?
O levantamento do TCU nomeou os riscos em 2013, e a portaria de 2023 abriu o pagamento por sprint com nível de serviço [@tcu2013; @portaria750]. Nesta busca não encontramos avaliação que compare as formas de remuneração quanto ao que chegou a quem usa.

*Como atacar:* os contratos e as ordens de serviço são públicos. Dá para comparar o intervalo entre versões em uso conforme o tipo de pagamento. *Ameaça:* órgãos mais capazes podem escolher certas formas, e a base comum volta a confundir a comparação.
:::

## O que faria esta aula mudar de conclusão
A aula sustenta que a prática precisa mostrar a que valor serve. Três achados a obrigariam a recuar:

1. Um estudo com sorteio que mostrasse ganho em times que adotam o pacote inteiro sem discutir motivos. A discussão, então, seria dispensável.
2. Evidência de que a cadência fixa, sozinha, melhora resultados mesmo quando nada parece mudar. Existe um sinal parcial disso em laboratório, tratado na [aula:scrum].
3. Dados mostrando que perguntar "o que mudou?" faz times abandonarem práticas de proteção contra evento raro. A pergunta causaria o dano que a tabela de Poisson tenta evitar.

Até lá, a versão curta serve. O Manifesto é uma carta de preferências, escrita por um grupo, em uma época. Ele ajuda a escolher quando duas coisas boas disputam a mesma hora. O resto é trabalho do time: escolher a prática, dizer o que espera dela e olhar.
