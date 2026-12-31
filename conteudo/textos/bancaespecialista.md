# ideia
## A banca mede você, e mede também a própria banca
No ensaio, a mesma resposta de Damião recebeu 2 de Ulisses e 4 de Marlene. Ele perguntou quem estava certo. A pergunta supõe que existe uma nota verdadeira e que alguém errou ao lê-la. Este texto parte de outra ideia: uma banca é um encontro entre o seu trabalho e três preocupações.

::: definicao Pergunta que aperta
Uma pergunta em que a resposta confortável é falsa, incompleta ou contradiz algo que você já disse. Ela quase sempre protege alguém que não está na sala. A definição é da aula.
:::

Responder bem não é escapar dela. É dizer a parte que incomoda, com o limite, e mostrar o que você faz com isso.

## Os dois papéis apertam em lugares diferentes
| | Tech lead | Especialista |
|---|---|---|
| O que a banca já aceita | Que o time dele funciona | Que ela sabe muito |
| Onde aperta | Fora do time; quem perdeu; o que ele não delegou | O que mudou por causa dela; onde o saber acaba; quem mais sabe |
| Fuga típica | "Nós fizemos" para tudo, até sumir | Uma explicação técnica de quatro minutos |
| O contrário da fuga | "Isto foi meu, isto foi de Samara, isto deu errado" | Uma frase para leigos, e a pergunta "ajuda se eu detalhar?" |
| A pergunta que decide | "O que acontece quando você não está?" | "Quando você esteve errada, quem descobriu?" |

A troca dessas perguntas também ensina. Pergunte à especialista quem perdeu uma discussão para ela. Pergunte ao tech lead onde acaba o que ele sabe. O degrau de cima cobra as duas coisas dos dois.

## O que fica com as aulas vizinhas
Como montar um simulado e tratar as notas está em [aula:simulado]. A régua de quem avalia, em [aula:rubrica]. A frase "não sei" em entrevistas, com os seus tipos, em [aula:naosei]. Contar uma lacuna, em [aula:lacunas]. O dossiê que a banca leu, em [aula:dossieespecialista]. Aqui, a banca do degrau: as perguntas dos dois papéis, a política entre as três cadeiras e o não.

# imagine
## A casa acerta na diferença dos olhares e esconde o quarto visitante
**Onde acerta.** As três visitas são sobre a casa e sobre a vida de quem visita. Quem bate no telhado já morou com goteira.

**Onde engana.** Quem vende uma casa quer fechar negócio. Numa banca, fechar negócio com uma promessa falsa é o pior resultado: você terá de morar nela.

**O que esconde.** Falta quem vai usar a casa e não foi convidado. Em Pedra Alta, são a enfermagem da noite, a recepção e as famílias dos animais. Uma resposta ótima traz para a sala alguém que não está nela: "a enfermeira Dalva diria outra coisa, e ela tem razão em parte".

# preveja
## "Especialista exagera menos, porque sabe o quanto não sabe"
Stav Atir, Emily Rosenzweig e David Dunning mostraram a pessoas listas de conceitos, alguns verdadeiros e outros inventados. Quem se considerava bom em finanças dizia conhecer mais conceitos **inventados** de finanças. O mesmo valia em outros assuntos, dentro de cada um. Avisar que havia termos falsos na lista não acabou com a relação. E, quando os pesquisadores fizeram pessoas se sentirem boas em geografia, elas passaram a reconhecer mais lugares que não existem [@atir2015].

O que cresceu ali foi a **sensação** de saber, e não o saber. Para Iara, a consequência é incômoda. A banca acabou de tratá-la como a maior especialista da sala. É exatamente nessa hora que uma palavra desconhecida parece familiar. O antídoto cabe em uma frase: "não conheço esse termo; o que ele quer dizer aí?".

## "Se eu disser a incerteza, perco a confiança"
Anne Marthe van der Bles e colegas testaram isso em cinco experimentos com 5.780 pessoas, um deles no site de notícias da BBC. As pessoas percebiam mais incerteza quando ela era dita. A confiança no número e em quem o dava caiu pouco, e sobretudo quando a incerteza vinha só em **palavras**. Em um dos experimentos, dita em palavras, a confiança na fonte caiu; dita com uma faixa de números, não [@bles2020].

É público lendo notícia, e não banca de promoção. A direção do conselho, ainda assim, é boa: "entre 73% e 98%" custa menos do que "mais ou menos, depende".

## "Três pessoas experientes chegam à nota certa"
Jan-Ole Hesselberg e colegas analisaram 134.991 avaliações de projetos em quatro financiadores da Noruega. Quanto do que varia entre as notas vem da proposta, e não de quem lê? Para uma avaliação só, a medida usada ficou entre 0,18 e 0,29. O nível costumeiramente chamado de bom é 0,75. E, dentro da mesma proposta, a maior parte da discordância não vinha de pessoas sempre duras ou sempre brandas: vinha do encontro daquela pessoa com aquela proposta [@hesselberg2026, tabela 6 e discussão].

Isso descreve Ulisses e Marlene. Ele não é duro. Ele é dono do padrão.

# rodar
## Quanto vale a média de três
Se uma avaliação só tem confiabilidade $r$, a média de $k$ avaliações independentes tem
$$ r_k = \frac{k\,r}{1 + (k-1)\,r} $$

É a fórmula de Spearman-Brown, a mesma usada no estudo norueguês [@hesselberg2026]. Com o maior valor encontrado lá, $r = 0{,}29$:

```svg alt="Barras: uma pessoa, 0,29; três, 0,55; cinco, 0,67; oito, 0,77. O nível considerado bom é 0,75" legenda="A confiabilidade da média cresce com o número de pessoas, e cada uma acrescenta menos que a anterior. Três ficam no meio do caminho."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#e6edf3">1 pessoa</text><rect x="14" y="31" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="31" width="84" height="15" rx="7" fill="#fb8b8b"/><text x="386" y="44" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">0,29</text><text x="14" y="72" font-size="15" text-anchor="start" fill="#e6edf3">3 pessoas</text><rect x="14" y="79" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="79" width="160" height="15" rx="7" fill="#facc15"/><text x="386" y="92" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">0,55</text><text x="14" y="120" font-size="15" text-anchor="start" fill="#e6edf3">5 pessoas</text><rect x="14" y="127" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="127" width="194" height="15" rx="7" fill="#6aaeff"/><text x="386" y="140" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">0,67</text><text x="14" y="168" font-size="15" text-anchor="start" fill="#e6edf3">8 pessoas</text><rect x="14" y="175" width="290" height="15" rx="7" fill="#1b2430"/><rect x="14" y="175" width="223" height="15" rx="7" fill="#34d399"/><text x="386" y="188" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">0,77</text><text x="200" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">nível considerado bom: 0,75</text></svg>
```

Com o menor, $r = 0{,}18$, três pessoas chegam a 0,40, e seriam precisas 14. Os autores estimam entre 8 e 15, conforme o financiador, para chegar a 0,75.

::: exemplo O que fazer com isso na véspera
A conta não diz que a banca é um sorteio. Diz que a nota de um dia tem ruído, e que parte dele não é seu. Três usos: não refaça a sua carreira por causa de um 2; peça que as notas sejam dadas em separado, antes da conversa; e, se foi por pouco, registre isso, porque outra tarde poderia ter dado outro resultado.
:::

::: limite Bancas de promoção não são financiadores
Lá, as pessoas leem uma proposta por escrito e muitas vezes não a discutem. Aqui, há conversa, conhecimento prévio e poucas candidaturas. Não encontramos, nesta busca, a mesma medida para promoções técnicas. O número serve de alerta, e não de previsão.
:::

Do outro lado, há jeitos de melhorar a banca. Uma revisão de 102 estudos sobre provas orais em cursos de saúde apontou a variação entre quem examina como o problema mais citado, em dois terços deles. As provas com perguntas e critérios combinados saíram melhor que as conversas livres. As soluções mais recomendadas foram treinar quem examina e padronizar [@torab2026]. Se a sua banca é uma conversa livre, você pode pedir, com educação, que os critérios sejam lidos no começo.

## Quem senta em cada cadeira
| Pessoa | O que precisa levar embora | Medo | O que a tranquiliza |
|---|---|---|---|
| Valquíria, clínica | Que o plantão vai melhorar | Ligar de novo para uma família | Você saber o que aconteceu com **aquele** animal |
| Ulisses, infraestrutura | Que não herdará mais um sistema órfão | Cinco padrões, um suporte | Você conhecer o custo do que propõe para ele |
| Marlene, gente e orçamento | Que consegue explicar a escolha aos outros candidatos | O precedente; perder Damião do time | Um fato que ela possa repetir |

Repare que nenhum dos três medos é sobre você. Essa é a melhor notícia da tabela.

## Os dois primeiros minutos são seus
Quase toda banca começa com "conte quem você é e por que está aqui". É a única parte que dá para preparar palavra por palavra. Muita gente a gasta com a própria biografia.

Uma abertura que funciona tem quatro frases. Damião:

*"Eu respondo pela direção técnica do time do prontuário há um ano e meio. Quando saio, o time decide: a lista está na página dois. O que me traz aqui é um problema que não cabe no meu time: três setores registram peso, e só dois falam a mesma língua. O que eu ainda não fiz foi negociar com quem não me conhece, e quero que vocês apertem aí."*

Iara:

*"Eu cuido de uma pergunta: quando o hospital pode confiar no modelo que ordena os exames. Duas decisões mudaram por causa dela, e vocês as têm por escrito. Eu errei com gatos, e a página conta como. O que eu quero no próximo papel é que essa pergunta seja feita antes de comprar, em qualquer sistema."*

As duas dizem papel, prova, problema e lacuna. A última frase convida a banca para o ponto fraco. É um convite arriscado, e muda a conversa: o assunto difícil passa a ser de todos.

## Dez perguntas, com três respostas cada
### Para o tech lead
**1. "O que acontece com o seu time se você subir?"**
- *Fraca:* "Eles vão sentir, mas dão conta." Vaga, e com uma pitada de vaidade.
- *Boa:* "Quitéria assume. Ela já responde nas minhas ausências."
- *Ótima:* "Quitéria assume, e aceitou. Falta ela conduzir uma negociação de prazo sem mim. Marcamos duas até novembro." Diz o que ainda falta, com data.

**2. "Por que não usa o padrão da universidade?"**
- *Fraca:* "Porque é ruim."
- *Boa:* "Porque no plantão ele pede senha a cada 5 minutos, e as pessoas passaram a compartilhar a senha."
- *Ótima:* "Pelo que acabei de dizer. E o meu desvio tem custo: são duas coisas para você manter, Ulisses. Escrevi o que faria eu voltar ao padrão." Mostra que viu a conta do outro.

**3. "Quem perdeu uma discussão para você?"**
- *Fraca:* "Ninguém."
- *Boa:* "Samara, nos testes do módulo de doses."
- *Ótima:* "Samara. Eu tinha razão no risco e errei no jeito: avisei em vez de perguntar. Ela me disse isso dois meses depois. Hoje mostro a dúvida antes da decisão." Assume sem se flagelar.

**4. "Conte algo que você não delegou e deveria."**
- *Fraca:* "Sou muito perfeccionista." É um elogio com fantasia de defeito.
- *Boa:* "As decisões sobre o banco de dados. Segurei por seis meses."
- *Ótima:* "O banco de dados. Segurei porque gosto. Heitor sabia mais, e só descobri nas minhas férias." Dá o motivo verdadeiro.

**5. "Dois diretores pedem coisas opostas para sexta. E aí?"**
- *Fraca:* "Eu priorizo."
- *Boa:* "Mostro aos dois o que cabe e peço que decidam."
- *Ótima:* "Ponho os dois na mesma conversa, com o custo de cada caminho e a minha recomendação. Se não decidirem até quarta, digo o que farei na falta de decisão." Evita ser mensageiro entre eles.

### Para a especialista
**6. "Explique o seu trabalho para a minha mãe."**
- *Fraca:* "É um modelo de classificação que..."
- *Boa:* "O sistema põe os exames mais urgentes no começo da fila."
- *Ótima:* "Ele tenta adivinhar que animal não pode esperar. Acerta quase sempre e erra com cachorro comprido. O meu trabalho é saber onde ele erra antes de alguém se machucar." Inclui o limite na primeira explicação.

**7. "Por que eu deveria confiar em um modelo que você não entende por dentro?"**
- *Fraca:* "A precisão é alta."
- *Boa:* "Porque conferimos 200 exames da primeira versão com Noemi, e 70 dos 120 urgentes combinados para a nova."
- *Ótima:* "Você não precisa confiar nele. Precisa confiar no jeito de descobrir quando ele erra. O jeito é este, e já achou dois erros." Troca o objeto da confiança.

**8. "Quando você esteve errada, quem descobriu?"**
- *Fraca:* "Eu mesma percebi e corrigi."
- *Boa:* "A emergência, com os gatos."
- *Ótima:* "A emergência. Eu tinha dito que funcionava em gatos sem ter olhado. Levei cinco meses para escrever isso na página. Hoje, frase minha sem conferência sai com a palavra *palpite*." Conta o erro e a demora.

**9. "Não é mais barato comprar pronto?"**
- *Fraca:* "O pronto não é bom."
- *Boa:* "Pode ser. Preciso ver o que o fornecedor testou."
- *Ótima:* "Pode ser. Pedi a três fornecedores em que animais testaram. Um respondeu. Uma auditoria de 71 produtos achou que 45 não informavam nada em público. Se um deles mostrar os dados, eu recomendo comprar." Aceita perder o próprio objeto de trabalho.

**10. "E se o que você sabe não importar daqui a dois anos?"**
- *Fraca:* "Sempre vai importar."
- *Boa:* "Aprendo outra coisa."
- *Ótima:* "O modelo pode sumir. Saber conferir uma ferramenta que decide sobre um animal não some tão cedo. E, se sumir, eu gostaria de ser a primeira a dizer." Fala sem medo do assunto que a sustenta.

O número da pergunta 9 vem da auditoria de David Brundage, que olhou só documentação pública [@brundage2026]. Se for usar um dado na banca, saiba também o limite dele. Ulisses vai perguntar.

# linhas
## Anatomia de um "não sei"
Marlene pergunta quanto custa manter o modelo por três anos. Iara responde em 30 segundos:

*"Não sei. Sei o primeiro ano: 380 horas de conferência, das minhas anotações, mais o contrato. O contrato muda em agosto, e o fornecedor não informou o preço. Para três anos, eu diria entre 900 e 1.300 horas de gente, e o valor do contrato fica em branco. Trago na sexta o que o fornecedor responder. Até lá, eu não aprovaria nada além de um ano."*

Cada pedaço tem uma função. "Não sei" vem primeiro, para que ninguém espere um número escondido. O que ela sabe tem **origem**: as anotações. A faixa diz o tamanho da ignorância. O branco fica em branco. A data é curta. E a última frase é a mais madura: diz o que **não decidir** com o que se sabe hoje.

Há dois "não sei" que enfraquecem. O que se desculpa: "ah, desculpa, eu devia saber isso". E o que se esconde: "isso teria de ser visto com mais profundidade". O primeiro pede consolo à banca. O segundo não diz nem que não sabe.

Em entrevistas com profissionais de cirurgia na Dinamarca, saber o próprio limite e chamar ajuda na hora certa apareceu entre o que mais pesava para confiar em alguém [@hesseldal2025]. Uma banca faz, em meia hora, uma versão pequena desse julgamento. Ela dá pouca importância ao que você ignora. Quer saber se você **avisa**.

## Contar o pior primeiro
Iara tem um ponto fraco conhecido: os três exames que o modelo deixou para trás. Esperar a pergunta ou falar antes?

Lara Dolnik, Trevor Case e Kipling Williams estudaram a tática em júris simulados. Revelar primeiro a informação ruim diminuiu o seu peso no julgamento, mesmo sem enfeitá-la. O efeito **sumiu** quando a outra parte avisou o júri de que a tática estava sendo usada [@dolnik2003].

O achado tem dois lados, e a aula fica com o segundo. Falar antes funciona. E, como manobra, é frágil: quem percebe o truque para de se impressionar. A saída é não fazer dela um truque. Conte o ponto fraco porque a banca precisa dele para decidir, com o tamanho verdadeiro, e pare de falar. "Deixou para trás 3 de 30. Um deles esperou quatro horas. Ele ficou bem, e podia não ter ficado."

## Quando a mesma pergunta volta três vezes
Quem avalia bem não aceita a primeira resposta. Pergunta de novo, um degrau abaixo. Este trecho é do ensaio, com Ulisses:

**Ulisses:** Você disse que o time decide sem você. Me dê um exemplo.
**Damião:** Em março, trocaram a ordem de duas entregas enquanto eu estava fora.
**Ulisses:** Quem decidiu?
**Damião:** Quitéria, com Samara.
**Ulisses:** E você teria feito igual?
**Damião:** Não. Eu teria mantido a ordem.
**Ulisses:** E quem estava certo?
**Damião:** Elas. Eu não sabia que o laboratório ia mudar de prédio.

Damião não caiu porque o exemplo era **verdadeiro**. Uma história emprestada ou enfeitada aguenta a primeira pergunta e quebra na terceira. O melhor preparo para a sequência não é decorar respostas. É escolher cinco episódios que você viveu de perto e reler o que foi escrito na época.

Três frases ajudam quando a sequência aperta:

- "Desse detalhe eu não lembro. O que eu lembro é..."
- "Posso separar o que eu vi do que me contaram?"
- "Você está perguntando pelo caso ou pela regra?"

A especialista tem uma versão própria do aperto. A pergunta desce até um ponto em que ninguém na sala consegue conferir a resposta. Ali ela pode dizer qualquer coisa. É o melhor momento para dizer: "daqui para baixo, vocês teriam de acreditar em mim; a pessoa de fora que pode conferir é a pesquisadora que revisou a página".

## Uma resposta, da nota 2 à nota 5
A pergunta de Valquíria era: "o que o seu time fez pela internação neste ano?". Damião a respondeu três vezes em uma semana.

**Primeira versão, nota 2.** *"A gente melhorou bastante coisa, principalmente a tela, e o pessoal da internação está bem mais satisfeito."* É verdade, e não há um fato que se confira. "Mais satisfeito" foi alguém que elogiou no corredor.

**Segunda versão, nota 3.** *"A espera por exame urgente caiu de 3 horas para 1 hora e 10, com a tela nova e a ordem da fila."* Tem fato e origem. Falta o limite. Valquíria poderia responder: "contratei uma pessoa em maio".

**Terceira versão, nota 5.** *"A espera por exame urgente caiu de 3 horas para 1 hora e 10. A ordem da fila é de Iara e de Noemi; a tela é nossa. Você contratou uma pessoa no mesmo período, e não sei quanto é dela. O que não melhorou foi a madrugada de domingo, e é por ali que eu começaria."*

A terceira leva 25 segundos. Cresceu em uma frase, e ela não é sobre Damião. A madrugada de domingo é o problema que Valquíria tem na cabeça desde o começo da reunião. Ele só soube porque, no treino, perguntou à pessoa que fazia o papel dela: "o que você queria ter ouvido?".

Repare também no que saiu entre a primeira e a última: "a gente", "bastante", "principalmente", "bem mais". Nenhuma dessas palavras fazia falta.

## A pergunta de gente e política
Marlene pergunta a Damião: "Samara é mais antiga e também queria. Por que ela não está nesta cadeira?"

É a pergunta mais difícil da tarde. Ele pode cair de quatro jeitos: diminuir Samara; elogiá-la tanto que o elogio soe falso; dizer que não sabe, quando sabe; ou contar o que ela lhe disse em particular.

A resposta que ele treinou:

*"Ela é a melhor pessoa do hospital no cálculo de doses, e metade da regra do peso é dela. Se ela quis se candidatar, eu não sei dizer por que não está aqui; essa resposta é dela. O que eu sei é que, na minha chegada, ninguém explicou a ela por que fui eu. Eu falei com ela no mesmo dia, e não consertei isso sozinho. Se eu subir, a vaga de tech lead abre, e eu gostaria que o hospital dissesse, antes, como vai escolher."*

O que ela faz: dá um fato sobre Samara, e não um adjetivo. Recusa falar por ela. Assume o que era dele. Devolve ao hospital o que é do hospital. E transforma uma pergunta sobre o passado em um pedido sobre o futuro.

O preço: Celeste está na sala e ouviu que não explicou a escolha. Damião a avisou na véspera que diria isso. **Nunca use a banca para contar à sua gerente algo que ela não sabia.**

## Quando as três discordam entre si
Valquíria quer a versão nova do modelo já. Ulisses quer esperar o padrão da universidade. Os dois olham para Iara. É tentador achar um meio-termo na hora, e um meio-termo improvisado costuma ser a soma dos defeitos.

Ela faz três movimentos:

1. **Diz que a discordância existe.** "Vocês dois têm razões que não cabem juntas neste semestre."
2. **Dá o preço de cada caminho com quem paga.** "Ligar já põe o risco nos animais de corpo comprido. Esperar põe a demora em quem chega na sexta à noite."
3. **Diz quem decide e o que ela recomenda.** "A decisão é da clínica. Eu recomendo ligar só para as raças já conferidas, em outubro, fora do padrão, com data para voltar a ele."

Ulisses não gosta. Diz: "então o padrão perde sempre". Ela poderia rebater. Responde: "desta vez perde, e eu escrevo por quê e até quando". A banca não esperava que ela convencesse os dois. Esperava ver o que ela faz quando não convence.

# quebre
## Seis respostas que afundam
- **A que ataca quem não está.** "O time anterior deixou uma bagunça." Alguém da banca era do time anterior.
- **A que só diz "nós".** Depois do quinto "nós", Marlene pergunta: "e você?".
- **A que só diz "eu".** Depois do quinto "eu", ela pergunta: "sozinho?".
- **A que responde a outra pergunta.** Muitas vezes é nervosismo. "Respondi ao que você perguntou?" conserta em cinco segundos.
- **A longa.** Dois minutos é muito. Diga a resposta, uma razão, e pare. O silêncio que vem depois é da banca, e não seu.
- **A que promete para agradar.** A aula já mostrou a conta: 3 semanas, depois de 10.

## A banca também erra
Uma pessoa da banca pode olhar o telefone, repetir a pergunta que já foi respondida, ou perguntar o que não devia. "Você pretende ter filhos?" não é uma pergunta sobre staff. Nem religião, idade, saúde ou voto.

Você tem o direito de não responder. Uma forma possível: "Prefiro ficar no que é do papel. Se a sua preocupação é disponibilidade para o plantão, posso falar dela." Depois, anote as palavras e a hora, e leve ao canal formal. Se quiser orientação sobre o que a lei diz, procure o sindicato ou uma pessoa advogada; esta aula não substitui nenhum dos dois.

Se você está **na** banca e ouve isso, interrompa. "Essa pergunta não vai entrar na nossa nota." Deixar para comentar depois põe o peso em quem está sendo avaliado.

## Coragem para quem tem pouco a perder
Dizer "ainda não" a uma diretora é mais barato para Iara, que o hospital inteiro conhece, do que para quem está em experiência. Haidee Gray e colegas ouviram isso em clínicas veterinárias: antes de falar, as pessoas pesam segurança, esforço e chance de adiantar [@gray2026]. Uma banca que dá nota alta à franqueza deveria perguntar quem, naquela casa, pode ser franco sem pagar por isso.

Se a sua posição é frágil, a franqueza continua possível em outra forma: a pergunta. "O que a senhora precisaria ver para esperar duas semanas?" diz quase o mesmo e expõe menos.

## Peça antes o que você precisa para se sair bem
Uma banca mede o que consegue ver. Se a sala, o horário ou o formato atrapalham, ela mede o obstáculo.

Peça com antecedência, em uma linha, sem precisar explicar a sua vida: as perguntas gerais por escrito, intérprete, legenda, uma pausa no meio, luz melhor, participar a distância, uma cópia grande da página, tempo para tomar nota antes de responder. Quase todos esses ajustes melhoram a banca para qualquer pessoa.

Durante a conversa, também dá para pedir. "Posso pensar dez segundos?" é uma frase inteira. "Pode repetir com outras palavras?" também. Falar em uma segunda língua é um caso em que as duas deveriam ser combinadas no começo.

Se você organiza a banca, ofereça a lista a todos os candidatos, com as mesmas palavras. Quem precisa não terá de ser a única pessoa a pedir.

## Quando você está do outro lado da mesa
Neste degrau, você será chamado a perguntar. Quatro cuidados, tirados do que vimos até aqui:

1. **Diga o que é bom antes de começar.** "Queremos ouvir um caso, o que deu errado e o que você faria hoje." Isso não entrega a resposta. Tira a vantagem de quem já conhecia o jogo.
2. **Pergunte o mesmo às pessoas, na mesma ordem,** e só depois siga as pistas de cada uma.
3. **Anote a frase, e não a impressão.** "Disse que ninguém perdeu" serve na discussão. "Pareceu arrogante" não serve.
4. **Procure a pergunta que você não faria a outra pessoa.** Se só uma candidata ouviu "e você aguenta a pressão?", a pergunta conta mais sobre você.

O terceiro cuidado responde ao que o estudo norueguês encontrou: a maior parte da diferença nasce do encontro entre uma pessoa e um caso [@hesselberg2026]. Ela não some. Com a frase anotada, os outros conseguem ver de onde veio.

## O ensaio com a máquina
Um assistente gera vinte perguntas em um minuto, e algumas são boas. Peça que ele faça o papel de Ulisses, com o medo de Ulisses. Dois limites. Não cole ali dado interno, nome de gente nem de paciente. E desconfie do elogio: a máquina costuma achar a sua resposta "clara e bem estruturada". Quem ouviu você dizer "o padrão é ruim" na frente do dono do padrão reage de outro jeito.

## O não, ainda na sala
Às vezes a banca diz na hora. O que fazer nos 60 segundos seguintes:

1. Respire e agradeça o tempo, sem dizer que concorda.
2. Faça **uma** pergunta: "que prova mudaria a decisão de vocês?".
3. Peça para conversar em outro dia: "quero ouvir o resto com calma. Pode ser na quinta?".
4. Não negocie, não explique de novo, não peça desculpas por ter tentado.

O que vem nas semanas seguintes está em [aula:dossieespecialista]. Um dado do estudo de Ambrose e Cropanzano ajuda aqui. Perto da decisão, o quanto o processo pareceu justo pesava mais do que o quanto o resultado pareceu justo; um ano depois, a ordem se invertia [@ambrose2003]. Quem conduz a banca pode fazer, nesses 60 segundos, algo que ainda importa: dizer o motivo de modo que a pessoa consiga repeti-lo.

E há um não que protege você. Se a banca percebeu que o papel de staff tiraria Iara do assunto que ela ama, e disse isso, vale ouvir antes de discutir.

## Um degrau acima
Quem é **staff** entra na banca sabendo que as três discordâncias da tarde são trabalho, e não obstáculo. O conflito entre a pressa da clínica e o padrão da universidade não vai ser resolvido na sala. Alguém terá de cuidar dele por meses. A pergunta que esse degrau faz é: "quem fica com isto na segunda-feira?". Veja [aula:bancastaff].

Quem **dirige** montou a banca. Escolheu três pessoas que disputam o mesmo orçamento e esperou que concordassem sobre alguém. Pôs na mesma sala a gerente e a pergunta sobre a escolha que ela não explicou. E pode corrigir três coisas baratas: critérios escritos antes, notas em separado, e o motivo dado por escrito a quem ouviu não. A quarta é mais cara. Se ninguém na casa jamais ouviu "ainda não" de uma especialista sem que ela pagasse por isso, a pergunta sobre coragem não deveria estar na lista.

# agora
## Uma hora de treino com colegas
**Antes (10 minutos).** Escolha três pessoas. Dê a cada uma um cartão: quem você é, o que precisa levar embora, do que tem medo. Quem vai treinar não lê os cartões.

**Rodada 1 (15 minutos).** Cinco perguntas. Quem faz o papel da banca **não ajuda** e não sorri para consolar.

**Notas (5 minutos).** Em silêncio, cada pessoa escreve a sua, de 0 a 5, por resposta.

**Conversa (10 minutos).** Comecem pela resposta em que as notas mais diferiram. A pergunta é "o que você ouviu?", e não "quem está certo?".

**Rodada 2 (10 minutos).** Só as duas piores respostas, de novo.

**Fim (10 minutos).** Quem treinou diz o que vai mudar: **uma** coisa. Trocam de cadeira.

## A semana antes
| Quando | O que fazer | Quanto tempo |
|---|---|---|
| Sete dias | Primeira rodada de treino | 1 hora |
| Seis dias | Reler o registro dos cinco episódios que você vai contar | 40 minutos |
| Cinco dias | Avisar quem aparece nas suas respostas, inclusive a sua gerente | 30 minutos |
| Quatro dias | Escrever a abertura e dizê-la em voz alta três vezes | 20 minutos |
| Três dias | Segunda rodada, só com as piores respostas | 40 minutos |
| Dois dias | Escrever os seus três "não sei" mais prováveis, com as quatro partes | 30 minutos |
| Véspera | Nada novo. Combinar com alguém uma conversa para depois, qualquer que seja o resultado | 5 minutos |

A linha dos cinco dias é a mais esquecida. Damião contou a Samara o que diria se perguntassem dela. Ela corrigiu uma palavra: "eu não *queria* o seu lugar; eu *esperava*". Ele mudou a palavra. Se a pergunta não viesse, a conversa já teria valido.

A última linha parece conforto e é preparo. Quem combinou o depois entra na sala com um pouco menos em jogo.

## A folha de notas
| Nota | O que se ouve |
|---|---|
| 0 | Não respondeu, ou inventou |
| 1 | Respondeu com adjetivo ou culpou alguém |
| 2 | Verdade, sem fato que se confira |
| 3 | Um fato, sem o limite ou sem o custo |
| 4 | Fato, limite e custo, e fala do medo de quem perguntou |
| 5 | Tudo isso, em menos de um minuto, e não contradiz as outras respostas |

Para um "não sei", a mesma folha vale: 2 se for só a confissão; 4 se tiver o que se sabe e como descobrir; 5 se disser também o que não decidir até lá.

## Mais doze perguntas para sortear
Para os dois: o que você faria diferente se começasse hoje? Que decisão sua foi desfeita? Quem não vai gostar da sua promoção? O que você parou de fazer? O que a sua gerente diria que lhe falta? Por que agora?

Para o tech lead: que regra do seu time você aboliu? Quem do time você não conseguiu ajudar?

Para a especialista: que pergunta lhe fizeram que você nunca respondeu? Quem sabe mais do que você nisto?

Para quem quer ver a política: a quem você deve um favor? O que você não diria se Celeste não estivesse aqui, e já combinou com ela?

## Exercícios
::: exercicio 1. Dê nota e conserte
Pergunta de Ulisses à especialista: "se você sair amanhã, quem mantém isto?". Resposta: "Está tudo documentado, e o time é excelente." Dê uma nota pela folha e reescreva para um 4.
:::
::: solucao
Nota 1 ou 2. "Tudo documentado" é adjetivo com cara de fato, e ninguém confere em uma reunião.

Uma versão 4: "A conferência, a residente e mais quatro pessoas mantêm; fizeram duas rodadas sem mim. O contato com o fornecedor ainda é só meu, e isso é um risco. Custa umas seis horas passar para alguém. Eu passaria para o seu time, se você aceitar."

**Correção de 0 a 5.** Um ponto: nota justificada. Um: nomeia quem mantém. Um: admite o que ainda é só dela. Um: dá o custo. Um: fala do medo de Ulisses, que é herdar.
:::

::: exercicio 2. A conta da banca
Uma empresa usa bancas de duas pessoas, com confiabilidade de 0,29 para uma avaliação. A diretora pergunta quanto melhora se passar para quatro, e se vale o custo. Responda em até cinco frases.
:::
::: solucao
Com duas, $2 \times 0{,}29/(1 + 0{,}29) \approx 0{,}45$. Com quatro, $4 \times 0{,}29/(1 + 3 \times 0{,}29) = 1{,}16/1{,}87 \approx 0{,}62$. Melhora, e ainda fica abaixo de 0,75.

Uma resposta em cinco frases: "Dobrar a banca sobe a confiança na média de 0,45 para 0,62, se as nossas avaliações se comportarem como as de um estudo com financiadores. Não sei se se comportam. Antes de dobrar, eu gastaria uma tarde escrevendo critérios e pediria notas em separado. Isso custa menos e também ajuda. Se ainda houver muita diferença, aí sim eu chamaria mais gente."

Pontos por dizer de onde veio o 0,29 e por não tratar o número como da empresa.
:::

::: exercicio 3. Um não sei com quatro partes
Alguém pergunta: "quantos animais foram prejudicados por erro do sistema no ano passado?". Você não sabe. Responda em voz alta, em 40 segundos.
:::
::: solucao
**Correção de 0 a 5.** Um ponto para cada: disse que não sabe na primeira frase; deu o que sabe, com origem ("temos 14 registros da internação; registro não é dano"); disse como descobriria e com quem; marcou data; disse o que não concluir até lá.

Tire um ponto se a resposta defendeu o sistema antes de reconhecer os animais. Pergunta sobre dano pede cuidado antes de método.
:::

## Exercício de qualificação
::: exercicio Uma banca partida ao meio
Uma escola técnica avalia Joaquim, tech lead, para staff. Notas em separado: 5, 5 e 1. A pessoa que deu 1 é a única que trabalhou com ele, há três anos, e diz que ele "não escuta". As que deram 5 leram um dossiê com quatro provas conferidas, nenhuma com mais de um ano. O comitê precisa decidir hoje, porque a verba vence. Joaquim não sabe da nota 1.

Você preside. O que faz na próxima hora, o que registra e o que diz a Joaquim, nos dois desfechos?
:::
::: solucao
**O que não fazer.** Tirar a média e dizer 3,7. Descartar o 1 por ser antigo. Tratar o 1 como verdade por ser de quem o conhece.

**Na próxima hora.** Pedir à pessoa do 1 o episódio: o que aconteceu, quando, quem mais viu. Perguntar às outras duas se alguma das quatro provas mostra Joaquim mudando de ideia por causa de alguém. Se houver tempo, uma pergunta a Joaquim, igual à que se faria a qualquer candidato: "conte uma vez em que alguém mudou a sua decisão". Não revelar quem levantou o ponto.

**Decidir.** Promover se defende: há prova recente, e a crítica tem três anos. Não promover se defende menos com verba vencendo, a não ser que o episódio seja grave. Em qualquer caso, registrar o dissenso com o episódio, e não com o adjetivo.

**A Joaquim.** Se sim: "houve uma preocupação com escuta, de um episódio antigo; queremos ver tal sinal em seis meses". Se não: o mesmo motivo, a prova que mudaria a decisão, e a data de uma nova conversa.

**Critérios, de 0 a 5.** (1) Pede fato por trás do 1 **e** por trás dos 5. (2) Trata a data das informações dos dois lados. (3) Dá a Joaquim a chance de falar do ponto, sem expor a pessoa. (4) Decide e registra o dissenso. (5) Escreve uma frase que Joaquim consiga repetir.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em ensaios de banca, dar as notas em separado antes da conversa aumenta a diferença entre elas, e a pessoa avaliada acha o retorno mais útil?

**Método.** Vinte ensaios gravados com autorização. Em metade, sorteada, as notas são dadas depois da conversa; na outra, antes. Compare a distância entre as notas e uma avaliação curta do retorno, dada uma semana depois.

**Ameaças.** Vinte é pouco. Colegas são mais gentis que uma banca. Gravar muda o que se diz, e a gravação é um dado de quem aparece nela: combine quem vê e quando apaga.

# lembrar
## O que está firme, o que se discute e o que é escolha desta aula
**Mais firme.** Avaliações de pessoas competentes sobre o mesmo texto discordam muito; o estudo norueguês confirma o que outros já tinham visto [@hesselberg2026]. Provas orais com perguntas e critérios combinados são mais confiáveis que as livres, em uma revisão com muitos estudos pequenos [@torab2026].

**Apoiado em experimentos, em outro contexto.** Sentir-se especialista aumenta a chance de dizer que conhece o que não existe [@atir2015]. Incerteza dita em números custa pouca confiança [@bles2020].

**Transposição da aula.** Levar júri simulado, leitor de notícia e financiador de pesquisa para uma banca de promoção. As situações se parecem em algo e diferem em muito.

**Escolha da aula.** As dez perguntas, as respostas ótimas, a folha de 0 a 5 e o roteiro de uma hora.

**Até onde lemos.** Das 9 obras desta aula, três foram lidas só no resumo.

## Três perguntas em aberto
1. Treinar com perguntas difíceis melhora o desempenho na banca, ou melhora só a calma? Para apresentações, [aula:simulado] traz o que se sabe.
2. A mesma franqueza recebe a mesma nota conforme quem fala? Não encontramos esse teste para bancas técnicas.
3. Depois de quantas respostas uma banca já decidiu?

## O que faria esta aula mudar de conselho
Um estudo com bancas reais mostrando que quem admite o limite recebe notas menores **e** que essas notas preveem melhor o trabalho depois.

## Para guardar
- Ache o medo. Ele quase nunca é sobre você.
- Não sei, sei isto, descubro assim, volto na sexta.
- Uma resposta só, para as três cadeiras.
- Nunca conte à sua gerente, na banca, o que ela não sabia.
- Um não é um dado com ruído. Pergunte que prova o mudaria.
