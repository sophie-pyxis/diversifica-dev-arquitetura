# ideia
## Currículo resume, dossiê deixa abrir
Um currículo diz onde você esteve. Um dossiê deixa alguém olhar o que você fez. No começo da carreira, essa diferença ajuda: Nilza tem uma linha de experiência na área e três trabalhos que qualquer pessoa pode abrir.

::: definicao Evidência conferível
Algo que outra pessoa consegue verificar sem precisar acreditar em você. Ela abre um arquivo, refaz uma conta, roda um programa ou pergunta a alguém que viu. Se para aceitar a frase é preciso confiar em quem escreveu, a frase é uma opinião. Opiniões podem entrar, com esse nome.
:::

A aula [aula:evidencia] separa fato, opinião e hipótese para quem vai a uma entrevista. Aqui o assunto é mais estreito: o que uma pessoa que está terminando o estágio tem para mostrar, e como mostrar sem inflar e sem se diminuir.

## Três sinais, e nenhum deles é velocidade
Quem avalia alguém para júnior não espera uma obra grande. Este curso propõe três sinais para esse degrau:

1. Você explica, com as suas palavras, o que o programa faz.
2. Você pergunta na primeira hora, e não no terceiro dia.
3. Você separa o que a inteligência artificial escreveu do que você conferiu.

Os três falam de confiança. Uma pessoa júnior vai trabalhar com menos companhia. Quem a recebe precisa saber que ela percebe quando não entendeu, que avisa cedo e que não entrega como seu algo que nunca leu. Os sinais são do curso. Cada empresa tem os dela, escritos ou não, e vale perguntar quais são antes de montar a pasta.

# imagine
## A cadeira se prova sentando; um programa, só em parte
A imagem da marceneira acerta em dois pontos. O objeto fala melhor do que o cartaz. E contar que uma perna veio pronta protege quem fez, porque a pergunta viria de qualquer jeito.

Ela falha em um. Quem senta em uma cadeira descobre na hora se ela aguenta. Um programa pode aceitar vinte fichas certas e errar na vigésima primeira, meses depois, em silêncio. Por isso, no dossiê de quem programa, a prova não é só "funciona". É "funciona nestes casos, conferi assim, e aqui não testei".

# preveja
## Fazer funcionar e saber explicar são duas habilidades
Muita gente aposta que quem escreveu um programa correto sabe explicá-lo. Teemu Lehtinen, Aleksi Lukkarinen e Lassi Haaranen testaram isso em um curso introdutório da Finlândia, feito para pessoas que já trabalhavam e queriam aprender algo novo. Depois de entregar um exercício, cada uma respondia a perguntas sobre o **próprio** programa [@lehtinen2021, p. 2 e 3].

No primeiro exercício, 72 programas passaram em todos os testes automáticos. Em 27 deles, a pessoa errou pelo menos uma pergunta sobre o que tinha acabado de escrever [@lehtinen2021, p. 4 e 5]. É mais de um terço.

E isso anunciava algo? No mesmo exercício, quem acertou o programa **e** as perguntas foi bem melhor nos quatro capítulos seguintes: mediana de 98% dos pontos, contra 50% de quem acertou só o programa. No segundo exercício, a diferença apareceu menor e podia ser acaso [@lehtinen2021, p. 5].

::: limite O tamanho desta conclusão
Foi um curso, com 125 pessoas que aceitaram participar, em inglês, que não era a língua materna de muitas delas. Parte das respostas erradas pode ser dificuldade de escrever em inglês, e os autores avisam disso. Errar a explicação não causou o mau resultado depois: as duas coisas andaram juntas. Repare também em um achado que faz bem a quem recomeça: idade e escolaridade não tiveram relação com acertar as perguntas [@lehtinen2021, p. 5].
:::

Para o dossiê, a consequência é prática. Um programa que funciona mostra metade. A outra metade é você, sem o arquivo aberto, dizendo o que a linha 9 faz.

## A ajuda da máquina pode aumentar a certeza sem aumentar o saber
James Prather e colegas observaram 21 estudantes iniciantes resolvendo um problema com assistentes de inteligência artificial à disposição, com registro do movimento dos olhos e entrevista no fim. Vinte terminaram. O interessante é o caminho [@prather2024, p. 1].

Metade foi bem: usou as sugestões para escrever mais rápido o que já ia escrever, e ignorou as ruins. A outra metade, dez pessoas, teve dificuldade. Nove dessas dez chegaram ao fim com a ajuda da máquina, e a maioria parecia acreditar que tinha entendido mais do que entendeu [@prather2024, p. 21].

Uma delas resume o risco. Copiou a resposta inteira, passou nos testes e, na entrevista, elogiou o assistente por funcionar como um professor. A pesquisadora ou o pesquisador ao lado tinha visto outra coisa [@prather2024, p. 17 e 18].

O estudo é pequeno e aconteceu em uma universidade. As ferramentas mudam rápido. O que ele oferece a você é uma pergunta honesta, para fazer sozinha antes de escrever "eu fiz": **se tirassem o assistente agora, eu refaria isto? E explicaria?** Se a resposta for não, ainda pode entrar no dossiê. Com outra frase.

# rodar
## O programa de Nilza, e a linha que o assistente não perguntou
Você já sabe ler listas de dicionários e percorrer com `for`. Este é o miolo da primeira versão, a que o assistente sugeriu. As fichas são inventadas.

```python rodar
fichas = [
    {"material": "papelão", "peso": 148, "refugo": False},
    {"material": "papelão", "peso": 90, "refugo": True},
    {"material": "metal", "peso": 60, "refugo": False},
]
total = {}
for ficha in fichas:
    material = ficha["material"]
    total[material] = total.get(material, 0) + ficha["peso"]
print(total)
```

O programa roda, sem erro nenhum, e mostra 238 quilos de papelão. Nilza somou à mão e achou 148. Os 90 a mais são **refugo**, material que não se vende e não entra na conta de ninguém.

O assistente não errou a programação. Ele não sabia o que é refugo, porque ela não tinha contado. O conserto tem duas linhas:

```python rodar
fichas = [
    {"material": "papelão", "peso": 148, "refugo": False},
    {"material": "papelão", "peso": 90, "refugo": True},
    {"material": "metal", "peso": 60, "refugo": False},
]
total = {}
for ficha in fichas:
    if ficha["refugo"]:
        continue
    material = ficha["material"]
    total[material] = total.get(material, 0) + ficha["peso"]
print(total)
```

Essas duas linhas valem mais no dossiê do que as outras vinte e duas. Elas mostram algo que nenhum pedido ao assistente traria sozinho: Nilza conhece o galpão, desconfiou de um número e foi conferir.

## A ficha preenchida, com as três colunas
Cada trabalho do dossiê cabe em uma ficha como esta.

| Campo | O que Nilza escreveu |
|---|---|
| O que faz | Soma o peso das fichas por material, sem o refugo |
| Fiz eu | Escrita de 9 linhas, 3 exemplos inventados, correção do refugo |
| Escreveu o assistente | 15 linhas; 4 foram trocadas |
| Fez outra pessoa | Caio: a ideia do total por material e um teste com ficha vazia |
| Conferi assim | Somei 20 fichas à mão; uma diferença, que era o refugo |
| Quem revisou | Tainá, em duas rodadas. A segunda pediu nomes mais claros |
| Não funciona ainda | Peso escrito com vírgula. O programa para |
| Quem pode confirmar | Tainá e Caio |

```svg alt="Três faixas: fiz eu, a máquina escreveu, eu conferi. A última inclui o que não foi conferido, as vírgulas" legenda="A terceira faixa é a que se lê com mais atenção. Ela inclui o que ficou sem conferir."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="12" y="12" width="376" height="70" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="26" y="38" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Fiz eu</text><text x="26" y="65" font-size="14" text-anchor="start" fill="#e6edf3">9 linhas</text><text x="146" y="65" font-size="14" text-anchor="start" fill="#e6edf3">a regra do refugo</text><text x="280" y="65" font-size="14" text-anchor="start" fill="#e6edf3">3 exemplos</text><rect x="12" y="94" width="376" height="70" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><text x="26" y="120" font-size="17" text-anchor="start" fill="#c084fc" font-weight="700">A máquina escreveu</text><text x="26" y="147" font-size="14" text-anchor="start" fill="#e6edf3">15 linhas</text><text x="146" y="147" font-size="14" text-anchor="start" fill="#e6edf3">nomes de variáveis</text><text x="280" y="147" font-size="14" text-anchor="start" fill="#e6edf3">os comentários</text><rect x="12" y="176" width="376" height="70" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="26" y="202" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Eu conferi</text><text x="26" y="229" font-size="14" text-anchor="start" fill="#e6edf3">20 fichas à mão</text><text x="146" y="229" font-size="14" text-anchor="start" fill="#e6edf3">toda linha lida</text><text x="280" y="229" font-size="14" text-anchor="start" fill="#facc15">não: vírgulas</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M390 40V210"/></circle></svg>
```

Preencha na semana em que o trabalho acontece. Três meses depois, ninguém lembra quantas linhas trocou, e a memória tende a ser generosa.

## Como mostrar o sinal que não deixa arquivo
O primeiro sinal, explicar, se mostra na conversa. O terceiro está na ficha. E o segundo, perguntar cedo? Ele acontece em uma tarde qualquer e some.

Nilza achou três pedidos de ajuda antigos nas mensagens e copiou os horários, sem os nomes de clientes:

- **Março.** Travou às 14h e chamou às 15h40. Cem minutos.
- **Junho.** Travou às 10h15 e escreveu às 10h50, com o que tinha tentado. Trinta e cinco minutos.
- **Setembro.** Travou às 16h, escreveu às 16h20 e juntou uma hipótese. Era a hipótese certa.

Três casos não provam uma tendência, e ela mesma escolheu quais mostrar. Ela escreveu isso embaixo. Ainda assim, a pequena lista diz algo que "sou proativa" não diria: existe um começo ruim, uma mudança e a mensagem de cada dia para conferir. Pôr o caso ruim de março foi o que deu crédito ao de setembro.

## Três leitores, três velocidades
A mesma pasta vai passar por pessoas com tempos diferentes. Pense em cada uma ao arrumar a ordem.

**A presidente da cooperativa** tem um minuto. Ela lê as três primeiras linhas e quer saber que problema isso resolve. A primeira página abre com uma frase em palavras de quem não programa: "este programa confere a soma do papelão antes do pagamento".

**Quem revisa por dentro**, como Tainá, tem dez minutos e vai direto ao arquivo. Para ela, o que importa é abrir e rodar sem pedir ajuda. Nilza pediu a Caio que seguisse as instruções em outro computador. Ele travou no segundo passo: faltava dizer onde pôr as fichas de exemplo. Uma linha resolveu.

**Quem lê de fora**, em outra empresa, não sabe o que é refugo nem quem é Osvaldo. Para essa pessoa, cada termo da casa precisa de cinco palavras de explicação.

Se a pasta só puder agradar a um deles, escolha quem revisa. É a única leitura em que alguém confere de verdade, e é a que as outras duas costumam pedir emprestada: "Tainá, você viu? É bom mesmo?".

## A página em branco
Copie esta estrutura. Duas páginas chegam.

1. **Quem sou, em duas linhas.** O que faço hoje e o que procuro.
2. **Trabalho 1**, com a ficha completa. O que você explicaria com mais segurança.
3. **Trabalho 2**, com a ficha. De preferência, algo que outra pessoa usa.
4. **Um erro meu.** O que aconteceu, quem foi afetado, o que mudei.
5. **Três pedidos de ajuda**, com horário.
6. **O que ainda não faço sem companhia.**
7. **Quem pode confirmar**, com autorização de cada pessoa.

O item 6 é o que mais assusta e o que mais orienta uma boa contratação. Se a vaga exige justamente aquilo, é melhor que os dois lados saibam agora.

# linhas
## A rubrica de 0 a 5 para os três sinais
Uma **rubrica** é uma tabela que descreve como é cada nota. Use para se avaliar e depois peça a alguém que use com você. A comparação das duas notas ensina mais que qualquer uma delas.

| Nota | Explica com as suas palavras | Pergunta cedo | Separa a máquina do que conferiu |
|---|---|---|---|
| 0 | não tenta | esconde que travou | esconde que usou |
| 1 | lê o código em voz alta | conta dias depois | diz "usei um pouco" |
| 2 | explica com a tela aberta | conta no fim do dia, sem detalhe | diz quais partes, sem ter lido todas |
| 3 | explica sem a tela o caso comum | pergunta na primeira hora, com o que tentou | leu tudo e testou os casos comuns |
| 4 | prevê o que acontece se a entrada mudar | junta perguntas e respeita o tempo do outro | achou e consertou um erro da máquina |
| 5 | explica a quem não programa e diz onde a explicação falha | escreve a resposta para a próxima pessoa | diz o que não conferiu e o risco disso |

Para a maioria dos lugares, um 3 firme nos três sinais já é uma boa conversa sobre júnior. Essa régua é da aula, e não de uma pesquisa.

Só imprimir uma rubrica não ensina. Anders Jonsson, Ernesto Panadero e colegas compararam 15 estudos considerados de boa qualidade sobre o uso de rubricas para aprender. Nos que deram mais certo, duas coisas se repetiam: alguém explicava o que a rubrica dizia e como usá-la, e havia uma sequência de produzir, receber retorno e **refazer** [@jonsson2025]. Então deixe tempo para a segunda versão.

## O que não conta, mesmo sendo verdade
- **Horas.** "Trabalhei muito" descreve o custo, e não o resultado.
- **Lista de ferramentas.** Dez nomes de programa sem um trabalho ao lado contam que você leu dez nomes.
- **Certificado sem prática.** Vale como começo de conversa. Este curso, aliás, não dá certificado.
- **Número sem conta.** "40% mais rápido" pede a medida de antes, a de depois e quem mediu.
- **Elogio de memória.** "Todos gostaram." Troque por uma pessoa que aceite confirmar.
- **O que a máquina disse de você.** Um assistente elogia com facilidade.

## Dois papéis que a lei manda existir
Quem faz estágio no Brasil tem uma evidência que muita gente esquece de pedir. Na saída, a organização deve entregar o **termo de realização do estágio**, com um resumo das atividades, os períodos e a avaliação do desempenho [@lei11788, art. 9º]. E a organização também envia à escola, pelo menos a cada seis meses, um relatório de atividades que o estagiário tem de ver [@lei11788, art. 9º].

Peça os dois. Se o resumo vier vago ("atividades de informática"), ofereça um rascunho com os três trabalhos, e quem orienta corrige. Guarde a cópia assinada.

Dizer que a lei manda entregar não quer dizer que o estágio conte como experiência em toda seleção. O projeto que dizia isso foi vetado em maio de 2026, e o veto ainda não tinha sido apreciado pelo Congresso em 30 de dezembro [@veto2026]. Cada edital e cada empresa decide o que aceita.

## O que fica fora da pasta
Um dossiê sai do prédio. Antes de mandar, procure: nome, endereço ou ganho de pessoas; senhas; telas do sistema em uso; documentos que não são seus. Troque por dados inventados e diga isso. Peça autorização para mostrar o que foi feito dentro da organização, por escrito, a quem pode dar. Se a resposta for não, descreva o trabalho sem o arquivo e ofereça refazer um exemplo do zero.

# quebre
## Quem avalia também é gente, e o parecido agrada
Lauren Rivera estudou como empresas de elite de serviços profissionais escolhem quem contratar. Fez 120 entrevistas com quem contrata e acompanhou um comitê por dentro. Além de competência, avaliadores procuravam gente parecida com eles em lazer, histórias e jeito de se apresentar. Muitas vezes isso pesava mais do que diferenças de capacidade [@rivera2012].

São empresas muito distantes de uma cooperativa de reciclagem. O mecanismo, porém, pode existir em qualquer lugar: uma pessoa olha para outra e pensa "essa é das nossas". Nilza, aos 46, vinda do ônibus, não se parece com quem costuma ser contratado em informática. A aula [aula:viesavaliar] trata do problema do lado de quem avalia.

O que o dossiê faz por ela? Oferece um assunto que não é ela. Diante de um programa aberto, a conversa sai de "combina com a equipe?" e vai para "o que acontece se o peso vier vazio?". Não resolve a injustiça. Muda um pouco o terreno.

O acesso ao próprio estágio também não é igual. Em três universidades dos Estados Unidos, 40% de 536 estudantes de computação tinham feito pelo menos um. No desempenho acadêmico, não havia diferença significativa entre quem fez e quem não fez. Na condição econômica, sim [@kapoor2020]. Se você está montando um dossiê sem ter conseguido um estágio, a porta que não abriu diz pouco sobre a sua capacidade.

## Sem estágio, a pasta ainda se enche
Projetos de software abertos mostram o trabalho e a revisão em público. Em um programa internacional de iniciação, 85,7% das contribuições de 2.456 participantes foram aceitas depois de revisão. Entre os tipos de tarefa estavam documentação e correção de erros, e não só código novo [@popoola2024, p. 5 a 7]. Cada uma traz junto a conversa que melhorou o trabalho, visível para quem quiser conferir.

Um programa que ajuda a associação do bairro serve também, com a pessoa que o usa como testemunha. E os exercícios deste curso servem, se vierem com a ficha e com o que você mudou.

## Uma frase dita por você e outra dita sobre você
Quando a vaga abrir, haverá uma conversa sem Nilza na sala. Tainá, Fábio e a presidente da cooperativa vão falar dela por alguns minutos. O que for dito depende de quem viu o quê.

**Patrocinar** alguém é usar a própria reputação para abrir uma porta: "eu ponho o meu nome". É diferente de aconselhar. Ninguém obriga outra pessoa a patrocinar, e pedir isso de repente constrange. O que Nilza pode fazer é dar material. Ela manda a Tainá três linhas que cabem em uma fala, com os fatos e com os limites. E mostra o programa a Fábio **antes** da decisão, com uma pergunta de verdade: "o que faltaria para o senhor confiar nesta soma?".

Isso é política, no sentido simples da palavra: pessoas com interesses diferentes decidindo algo em comum. Fábio quer alguém que resolva o atraso dele. Tainá quer alguém que não precise de cinco horas dela por semana. A presidente quer saber quanto custa. Conhecer os interesses não é manipular. Manipular seria dizer a cada um uma coisa diferente. Nilza diz a mesma verdade aos três e responde à dúvida de cada um.

E Caio? Ele também quer a vaga, tem 19 anos e sabe mais programação. Os dois combinaram uma regra no café: cada um pode mostrar o trabalho comum, com a frase de autoria que ambos leram. Não resolveu a disputa. Impediu que ela estragasse o que construíram.

## A pasta de Caio tem o problema contrário
Caio programa desde os 14 anos e tem trinta e um projetos em uma página pública. Sete funcionam. A primeira versão da pasta dele trazia os trinta e um, com uma linha para cada.

Tainá abriu três ao acaso. Dois não rodavam sem um arquivo que só existia no computador dele. "Eu sei que você sabe", ela disse. "A pasta não sabe." Caio cortou para dois projetos, escreveu como abrir cada um e pediu a Nilza que testasse no computador da balança.

O sinal fraco dele era outro: perguntar cedo. Nos primeiros meses, ele tinha perdido dois dias somando o refugo sem avisar que não conhecia a palavra. A vontade era deixar isso de fora. Ele pôs, com a mensagem de agora ao lado, e explicou o que mudou: hoje lista as palavras que não conhece antes de escrever a primeira linha.

As duas pastas ficaram parecidas no formato e muito diferentes no conteúdo. A de Nilza é forte no trabalho e honesta sobre o código. A de Caio é forte no código e honesta sobre o trabalho. Quem está começando costuma copiar o dossiê de alguém admirado. Copie o formato. O que convence é a parte que só poderia ser sua.

## Confiar demais na máquina, justo no que você ainda não sabe
Hao-Ping Lee e colegas perguntaram a 319 pessoas que usam inteligência artificial no trabalho quando elas param para pensar criticamente sobre a resposta. Quem confiava mais na ferramenta relatava pensar menos. Quem confiava mais em si mesma, para aquela tarefa, relatava pensar mais [@lee2025].

São relatos, e não medidas do que cada um fez. Mas veja a posição de quem começa: pouca confiança em si, muita na máquina. É a combinação em que menos se confere. Por isso a coluna "conferi assim" tem de existir na ficha, mesmo que a resposta seja "ainda não sei como conferir". Essa é uma ótima pergunta para levar a Tainá.

# agora
## Exercícios
::: exercicio 1. Fato, opinião ou enfeite
Classifique e conserte: (a) "Tenho perfil analítico"; (b) "Fábio usou o programa em dois fechamentos"; (c) "Reduzi os erros drasticamente"; (d) "Acho que a lista ajudou quem chegou".
:::
::: solucao
(a) Enfeite. Troque por um caso: "percebi que a soma do papelão não batia e achei o refugo". (b) Fato, conferível com Fábio. (c) Enfeite com cara de medida. Se não houve contagem, escreva "não medi". (d) Opinião, e bem apresentada, porque diz "acho". Fica melhor com o fato ao lado: "duas pessoas usam; uma fez três perguntas no primeiro dia".
:::

::: exercicio 2. Explique sem abrir
Escolha um programa seu de até 30 linhas. Feche o arquivo e grave dois minutos de explicação. Depois abra e compare. Marque cada linha que você esqueceu ou explicou errado.
:::
::: solucao
Use a primeira coluna da rubrica. Se você contou o que cada linha **diz**, está perto de 1 ou 2. Se contou o que o programa **faz** e o que aconteceria com uma entrada diferente, está entre 3 e 4. As linhas esquecidas costumam ser as que você copiou. Reescreva uma delas do seu jeito.
:::

::: exercicio 3. A frase de autoria
Você e uma colega fizeram um programa. O assistente escreveu quase tudo, ela teve a ideia, você testou e achou dois erros. Escreva a frase de autoria em até três linhas e diga a quem mostraria antes.
:::
::: solucao
"Ideia e pedido inicial: Lúcia. Código: quase todo do assistente; lemos juntas. Testes e correção de dois erros: eu. Os testes estão no arquivo ao lado." Mostre primeiro a Lúcia. Se ela discordar de uma palavra, mude a palavra ou registre as duas versões. De 0 a 5: cita a outra pessoa; cita a máquina com tamanho; diz a sua parte com verbo concreto; aponta onde conferir; foi lida por quem aparece nela.
:::

::: exercicio 4. Depois de um não
A cooperativa escolhe Caio. A presidente diz a Nilza: "gostamos muito, foi por pouco". O estágio dela termina em dois meses. Escreva o que ela faz em três momentos: no mesmo dia, naquela semana e até o fim do estágio. Inclua uma coisa que ela decide **não** fazer.
:::
::: solucao
**No mesmo dia.** Agradece, diz que gostaria de entender melhor e pede uma data para isso. Não discute a decisão com a emoção alta. Dá os parabéns a Caio, se conseguir; se não conseguir hoje, amanhã.

**Naquela semana.** Faz duas perguntas que se respondem com fatos: "o que Caio mostrou que eu não mostrei?" e "o que eu precisaria mostrar, até quando, para uma próxima vaga, se houver?". Anota. Se ouvir "nada, foi por pouco", pergunta se há outra vaga prevista, e aceita que talvez não haja.

**Até o fim.** Pede o termo de realização, acerta a autorização para levar os três trabalhos e começa a procurar fora. Entrega o programa a Caio com uma página explicando o que não funciona.

**O que não faz.** Diminuir o trabalho de Caio, ou parar de aprender com ele. Também não promete ficar por um "quem sabe".

De 0 a 5: pergunta com fato; tem data; cuida da relação com Caio; protege o futuro fora dali; reconhece a perda sem transformá-la em sentença sobre si.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** A coluna "conferi assim" faz a pessoa achar mais erros da máquina?

**Método.** Estudantes recebem três programas curtos escritos por um assistente, com um erro de sentido em cada um, como o do refugo. Por sorteio, metade preenche a ficha completa, e metade, uma ficha sem essa coluna. Compare quantos erros cada grupo acha.

**Ameaças.** A coluna pode só gastar mais tempo; registre os minutos. Erros plantados não são iguais aos reais. Quem conhece o assunto do programa acha o erro por outro caminho, então pergunte antes.

# lembrar
## O que está firme e o que não está
**Firme.** O que a lei manda entregar no fim do estágio, na data da leitura. Que, em um curso, parte de quem fez o programa funcionar não soube explicá-lo.

**Bem apoiado, com limites.** Que ter estágio no currículo rende alguns convites a mais: em um experimento belga, 22,9% contra 20,4% [@baert2021, p. 7]. Ninguém mediu ali o efeito de um dossiê.

**Mudando depressa.** O que se espera de quem começa quando a máquina escreve código. Os estudos daqui são de 2024 e 2025, com ferramentas que já mudaram.

**Sem resposta nesta busca.** Não encontramos um experimento que comparasse candidatos a júnior com e sem uma ficha de autoria como a desta aula.

**Até onde lemos.** Das dez obras desta aula, quatro foram lidas só no resumo: Rivera, Kapoor e Gardner-McCune, Lee e colegas, Jonsson e colegas. Delas, a aula só afirma o que o resumo diz.

## Subir não é obrigatório, e a hora pode ser outra
Talvez você monte a pasta e descubra que quer mais seis meses ao lado de alguém. Ou que prefere a balança e as pessoas à tela, e usa o que aprendeu ali. O dossiê serve também para isso: ele mostra a você do que gostou.

## Um degrau acima
**No degrau júnior**, a pasta muda de assunto. Saem as provas de que você entende o que fez. Entram as entregas sem companhia, os erros achados pelos seus próprios testes e os prazos que você avisou que não cumpriria. A aula [aula:dossiejunior] mostra como.

**Quem dirige** olha para os dois dossiês e percebe um problema que não estava em nenhum. Nilza conhece o trabalho, Caio conhece a máquina, e a cooperativa só tem dinheiro para uma pessoa. A escolha é dela, e dói de qualquer jeito. O que está ao seu alcance é outra coisa: dizer os critérios **antes** de ler as pastas, explicar a decisão com fatos a quem não ficou e não usar a esperança de alguém para ganhar mais dois meses de trabalho. A frase "foi por pouco" consola quem fala. Quem ouve precisa saber pouco do quê.
