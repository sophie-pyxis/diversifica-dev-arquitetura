# ideia
## Uma palavra vaga ainda diz alguma coisa
"Milhões" não diz quanto. Também não é vazio: exclui dez mil e exclui dez bilhões. Quem lê a palavra como enfeite joga fora essa informação. Quem a lê como número inventa uma que ela não tem.

A filosofia separa dois defeitos que a conversa mistura. Uma palavra **ambígua** tem sentidos diferentes, e quem falou sabe qual queria: "banco" de sentar ou de guardar dinheiro. Uma palavra **vaga** tem um sentido só, com casos de fronteira que ninguém consegue decidir, nem quem falou [@sorensen2022, seções 1 e 2]. Quatro milhões por dia são "milhões"? São. E novecentos mil? Não há resposta certa esperando por você.

A diferença muda a pergunta. Diante da ambígua, pergunte **qual**: "tempo real é na hora ou antes da reunião das nove?". Diante da vaga, perguntar "o que você quer dizer com crítica?" costuma render outra palavra vaga. O que funciona é oferecer um ponto e deixar a pessoa empurrar: "uma falha em cada mil seria grave?".

::: definicao Tradução de uma pista
Traduzir uma palavra vaga é dizer quatro coisas: a **régua**, isto é, o que se mede; a **faixa** de valores que a palavra admite naquele contexto; a **dobra**, o valor em que o desenho muda; e a **pergunta** que diz de que lado da dobra a realidade está.
:::

A definição é desta aula. A terceira parte é a que mais se esquece, e é ela que diz quando parar. Nádia traduziu "milhões" por 4 milhões ao dia. Otto falou em 8, e nada mudou. O valor em que ela começaria de novo estava em 400 milhões. A faixa inteira da palavra, naquela cidade, ficava de um lado só da dobra.

```svg alt="Régua com o pico em validações por segundo, em escala logarítmica, de 10 a 100 mil. A faixa da palavra milhões vai de 70 a 690. A dobra do desenho está perto de 10 mil. Como a faixa não toca a dobra, a palavra não precisa de mais precisão." legenda="A barra azul é tudo o que 'milhões' pode significar na Linha Sol, de 1 a 10 milhões por dia, com pico de 6 vezes. A linha amarela é onde o desenho mudaria, um valor suposto por Nádia. Barra e linha não se tocam: pode seguir."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="12" y="26" font-size="15" fill="#a9b7c6">pico, em validações por segundo</text><path d="M30 130H380" stroke="#94a3b8" stroke-width="2"/><path d="M30 124V136M117 124V136M204 124V136M291 124V136M378 124V136" stroke="#94a3b8" stroke-width="2"/><text x="30" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="117" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><text x="204" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">mil</text><text x="291" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">10 mil</text><text x="364" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">100 mil</text><rect x="103" y="92" width="87" height="22" rx="6" fill="#6aaeff"/><text x="146" y="82" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">"milhões"</text><path d="M291 50V130" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="291" y="44" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">a dobra</text><text x="200" y="192" font-size="15" text-anchor="middle" fill="#e6edf3">a faixa não toca a dobra: siga</text></svg>
```

## Quase nenhuma palavra vaga faz estrago
Os guias de escrita de requisitos mandam caçar palavras fracas: "rápido", "adequado", "amigável". Duas pessoas que trabalhavam com carros foram conferir se a caça compensa. Jennifer Krisch e Frank Houdek analisaram requisitos do desenvolvimento de automóveis da Mercedes-Benz e concluíram que as palavras fracas eram problemáticas em cerca de **12% das vezes** em que apareciam. Nas outras, o contexto resolvia [@krisch2015].

É uma empresa só, com gente que conhece o produto há anos e trabalha lado a lado. Um enunciado lido por quem nunca viu a empresa tem menos contexto, e o percentual ali deve ser maior; essa parte é inferência nossa. Ainda assim, o número corrige o reflexo de traduzir tudo. **O trabalho não é eliminar palavras vagas. É achar a uma em oito que decide.**

Do outro lado está a pesquisa que a primeira passada citou. Em 11 especificações industriais, dos requisitos de qualidade que descreviam comportamento, só 18,2% falavam de tempo ou de probabilidade [@eckhardt2016, p. 7 da versão aberta]. Quando a palavra que decide é "rápido" ou "quase sempre", o costume é deixá-la sem número.

## Um desenho que serve em todas as leituras dispensa a pergunta
Há uma teoria da vagueza com um nome assustador, supervaloração, e uma ideia útil. Uma frase com palavra vaga pode ser verdadeira mesmo sem se saber o limite da palavra: ela é verdadeira quando sai verdadeira em **todas** as maneiras aceitáveis de tornar a palavra exata [@sorensen2022, seção 5].

Traga isso para o desenho. Liste as leituras aceitáveis de "crítica" para a Linha Sol: 99,5%, 99,9%, 99,95%. Se o seu desenho serve nas três, a palavra pode continuar vaga, e você pode dizer: "em qualquer leitura razoável de crítica, isto atende". Se serve em duas, achou a pergunta que importa.

O cuidado está em "aceitável". Se alguém puser 100% na lista, nenhum desenho serve, como a primeira passada mostrou. Tirar uma leitura da lista é uma decisão, e se toma em voz alta: "estou deixando 100% de fora, porque com ele nem a troca que vocês pedem poderia começar. De acordo?".

## A mesma palavra muda de tamanho com quem fala
"Alto" para uma pessoa de seis anos e "alto" para um prédio usam réguas diferentes. Parte da filosofia acha que toda palavra vaga é assim: a regra de uso é uma, e aquilo a que ela se aplica muda com o contexto [@sorensen2022, seção 7].

No quadro da primeira passada, Raul e Zeni usam "crítica" e não falam da mesma coisa. Para ele, a régua é o tempo sem parar. Para ela, é a fila na porta às sete. Nenhum dos dois está sendo impreciso. Eles têm réguas diferentes, e o desenho precisa saber de qual delas virá a cobrança.

Por isso, antes do número, vem a frase **"crítica para quem, e quando?"**. Ela escolhe a régua. Um número exato na régua errada é o jeito mais caro de errar, porque parece rigor.

## A lei brasileira lida com palavras vagas de quatro maneiras
Quem escreve norma tem o mesmo problema que você, com consequências maiores. Quatro textos mostram quatro respostas.

**Fixar o número.** A lei das pequenas empresas define microempresa pela receita bruta: até 360 mil reais por ano. Empresa de pequeno porte vai daí até 4,8 milhões [@lc123, art. 3º]. Ganha-se certeza e perde-se bom senso na borda: um real a mais muda a categoria.

**Dizer a régua e deixar o valor em aberto.** A regra da autoridade de proteção de dados para pequenos agentes diz que há tratamento em **larga escala** quando ele abrange um número significativo de pessoas, considerando também o volume de dados, a duração, a frequência e a extensão geográfica [@anpd2, art. 4º, § 1º]. São cinco réguas e nenhum número. Quem aplica precisa argumentar.

**Mandar quem usa definir.** A norma do Conselho Monetário Nacional sobre segurança cibernética exige que cada instituição estabeleça o prazo para retomar os serviços relevantes interrompidos [@cmn4893, art. 20, II]. O regulador cobra que exista um número, escrito por quem responde por ele.

Há ainda um quarto caminho, o da **lista**. A lei que regula a greve não define "essencial" por grau; enumera. Transporte coletivo está nela, e também o processamento de dados ligado a serviços essenciais. Durante uma paralisação, precisa continuar o que, se faltar, põe em perigo iminente a sobrevivência, a saúde ou a segurança das pessoas [@lei7783, art. 10 e 11]. Para o ônibus da Linha Sol, isso muda a conversa: "essencial" já tem um sentido escrito, e ele fala de gente, e não de máquina.

As quatro servem em uma entrevista. Fixe o número quando ele for barato de corrigir. Diga as réguas quando você não tiver como escolher sozinho. Devolva a quem responde quando o número for uma decisão de negócio: "quem aí assina quanto tempo a catraca pode ficar fora?". E faça a lista quando a régua não ajudar: "o que não pode parar são estas três telas; o resto espera até de manhã".

## O que fica com as aulas vizinhas
- Dizer de que tipo é cada **frase**, e achar o objetivo que falta, é de [aula:decodificar]. Aqui a unidade é a palavra.
- Estimar com faixas e combinar erros é de [aula:ordemgrandeza]. Tirar o pico de "que parte do dia acontece em que horas" está em [aula:abrircaso].
- Escrever o requisito completo, com fonte, condição e medida, é de [aula:atributos].
- A conta de erros permitidos ao longo do mês e o que ela autoriza está em [aula:sla].
- As técnicas de troca em passos estão em [aula:strangler] e [aula:ondas].

# imagine
## A mala acerta na troca e esconde o peso
"Serra, três dias, deve chover" vira casaco, três trocas e capa. A imagem acerta em duas coisas: cada palavra puxa um item, e se a palavra muda, o item muda.

Ela esconde que a mala tem limite. Quem leva capa, guarda-chuva, bota e uma segunda capa por precaução chega cansada. Em um desenho, cada palavra traduzida em requisito ocupa lugar: mais uma peça, mais uma equipe de plantão, mais um mês. Traduzir tudo com rigor e somar sem escolher produz uma mala que ninguém carrega.

E ela engana em um ponto. Na serra, o tempo decide sem você. No enunciado, a pessoa que disse "crítica" está ali. Antes de pôr a segunda capa, pergunte se vai mesmo chover.

# preveja
## Caçar a palavra-chave é um erro conhecido
Esta aula ensina a olhar para as palavras do enunciado. Há um modo ruim de fazer isso, estudado há décadas nas salas de matemática. A criança vê "mais" e soma, vê "menos" e subtrai. "Ana tem 5 figurinhas, 3 **a menos** que Beto. Quantas tem Beto?" A palavra manda subtrair, e a resposta certa é 8.

Mary Hegarty, Richard Mayer e Christopher Monk acompanharam o movimento dos olhos de pessoas que acertavam muito e de pessoas que erravam muito. Quem errava montava o plano com números e palavras-chave tirados do texto. Quem acertava construía antes um modelo da **situação** e tirava o plano dele [@hegarty1995].

Quanto a estratégia da palavra-chave rende? Sarah Powell e colegas foram contar, em provas de larga escala dos Estados Unidos. Nos problemas de uma etapa, a palavra levava à operação certa em menos da metade das vezes. Nos de várias etapas, em menos de 10% [@powell2022, p. 2].

Um enunciado de arquitetura tem muitas etapas. "Milhões, logo microsserviços" e "crítica, logo duas regiões" são a versão adulta de "mais, logo soma". O antídoto cabe em uma regra de ordem: **primeiro a cena, depois a palavra, depois o número**. Nádia só soube o que "crítica" pedia quando perguntou o que acontece com a pessoa na catraca. A cena respondeu, e a palavra, sozinha, teria mandado comprar redundância.

## Esperamos que a palavra tenha o mesmo número na cabeça de todos
A contabilidade brasileira tem uma regra em que uma palavra vale dinheiro. Conforme a perda em um processo seja "provável", "possível" ou "remota", a empresa separa o valor, apenas informa ou não diz nada. Fabiana Poeta pediu a 174 estudantes de ciências contábeis de uma universidade federal que marcassem, de 0 a 100%, onde termina uma palavra e começa a outra.

Na média, "possível" virava "provável" em 66%. A média esconde o que interessa: o desvio-padrão foi de 13,5 pontos, e houve quem pusesse o limite em 10% [@poeta2012, p. 84]. Para 86% do grupo, acrescentar números à norma facilitaria a interpretação [@poeta2012, p. 89]. Eram estudantes, e não profissionais com anos de prática.

Outras pesquisas acharam o mesmo desenho. Thomas Wallsten e colegas mediram o significado de termos de probabilidade e encontraram diferenças grandes entre pessoas, e **estáveis** em cada uma [@wallsten1986]. Cada cabeça tem o seu dicionário, e ele é coerente. Um estudo em muitos países sobre os relatórios do clima mostrou que os leitores puxam as palavras para o meio da escala, mais perto de 50% do que se pretendia [@budescu2014].

Isso explica por que uma sala inteira pode concordar que "o sistema é crítico" e brigar três meses depois. Ninguém mudou de ideia. Havia dicionários diferentes desde o começo, e o acordo foi sobre a palavra.

## "24 meses" soa mais exato do que "dois anos"
As duas expressões dizem a mesma quantidade. Charles Zhang e Norbert Schwarz testaram o que as pessoas concluem de cada uma. Uma estimativa dita em unidade menor, "365 dias" no lugar de "um ano", foi vista como mais precisa e mais confiável. O efeito sumia quando havia motivo para duvidar de que quem falava estava cooperando [@zhang2011].

Leia o enunciado da Linha Sol com isso na cabeça. "24 meses" convida a pensar que alguém contou. Talvez tenha contado: o contrato antigo acaba em uma data. Talvez alguém tenha dito "uns dois anos" em uma reunião, e outra pessoa, ao escrever, tenha convertido. A unidade é uma pista sobre a **origem**, e uma pista fraca. A pergunta de cinco segundos: "24 meses contados de quando, e por causa de quê?".

Vale também para você. Se disser "278 validações por segundo", vai parecer que mediu. "Umas trezentas" é a frase honesta para uma suposição multiplicada por outra.

# rodar
## Um enunciado em que a palavra que decide é "crise"
O caso da Linha Sol gira em torno de volume e prazo. Neste, eles quase não importam. Tudo é inventado: a companhia, as pessoas e os números. Lívia é a candidata. Tomé conduz.

**Enunciado:** "A Água Clara abastece uma região de **médio porte**. Depois da **crise** do verão passado, precisa de um monitoramento **moderno**, pronto **a tempo do próximo verão** e de **baixo custo**."

### "Médio porte"
**Lívia:** "Porte de quê? De gente atendida, de rede, de equipe ou de dinheiro?"

**Tomé:** "São 180 mil ligações de água. A equipe de tecnologia tem seis pessoas."

**Lívia:** "As duas respostas puxam para lados diferentes, e a segunda aperta mais. Suponho 900 pontos de medição, um dado a cada cinco minutos: três por segundo. Volume não é assunto. Seis pessoas é assunto: não posso deixar nada que exija plantão de madrugada com escala própria."

### "Crise"
**Lívia:** "O que aconteceu no verão?"

**Tomé:** "Onze bairros ficaram cinco dias sem água."

**Lívia:** "E o que doeu mais, a falta ou não saber?"

**Tomé:** "A companhia sabia desde o primeiro dia. Só avisou no terceiro. Teve gente comprando caminhão-pipa no escuro, posto de saúde fechando. O regulador multou por isso."

**Lívia:** "Então o enunciado diz *monitoramento*, e a crise foi de **aviso**. Vou traduzir assim: quando a pressão cair em um bairro, quem mora ali recebe mensagem em até uma hora, com a previsão que houver, e fica registro de quem soube o quê e quando."

### "A tempo do próximo verão"
**Lívia:** "Hoje é abril. O verão começa em dezembro, e o calor às vezes chega antes. Conto sete meses, e quero dois deles com o aviso funcionando, para descobrir telefone errado. Sobram cinco para construir. O que não ficar pronto em cinco meses fica para depois do verão, e digo agora o que é: o painel bonito."

### "Moderno" e "baixo custo"
**Lívia:** "*Moderno* não muda nada do que eu disse. Vou perguntar uma vez: alguém vai rejeitar uma proposta por usar mensagem de texto?"

**Tomé:** "Não. Moderno é jeito de falar. Queriam dizer *diferente daquilo*."

**Lívia:** "E *baixo custo*: baixo comparado com quê? A multa foi de quanto?"

**Tomé:** "Dois milhões."

**Lívia:** "Então tenho uma régua. Uma proposta de 400 mil por ano é cara para quem compara com o sistema atual e barata para quem compara com o verão passado. Eu mostraria as duas comparações."

Cinco palavras, e só duas mexeram no desenho: "crise", que trocou o produto, e "porte", que veio da equipe e não da população. Se Lívia tivesse começado pela palavra que mais parece técnica, "monitoramento", teria desenhado sensores.

## Quando a pista muda no meio da conversa
Quem conduz costuma trocar uma pista para ver o que acontece. O que se avalia ali é a ligação entre a palavra e o desenho. Tomé fez isso duas vezes.

**Tomé:** "Mudei de ideia sobre o porte. Não são 180 mil ligações; são 3 milhões."

**Lívia:** "Então são uns 15 mil pontos de medição, 50 por segundo. Ainda não é volume. O que muda é o **aviso**: se um rompimento grande atingir 400 mil casas, preciso mandar 400 mil mensagens em uma hora, 111 por segundo, e a operadora de telefonia tem limite por contrato. Eu pediria esse limite antes de prometer *uma hora*. A equipe continua com seis?"

**Tomé:** "Continua."

**Lívia:** "Então mantenho o desenho e troco a promessa: hospital, posto de saúde e quem depende de aparelho em casa em quinze minutos; o resto em até três horas."

**Tomé:** "Agora o prazo. Não é o próximo verão. É daqui a seis semanas, porque a imprensa marcou uma reportagem."

**Lívia:** "Seis semanas não dão para ligar sensores ao aviso. Dão para a parte que mais doeu: uma lista de telefones por bairro e uma pessoa com autoridade para mandar a mensagem, a partir do que a equipe de campo já sabe. Fica feio e funciona. O automático vem depois. E eu diria à imprensa exatamente isso, porque prometer o completo recria a crise."

Compare as duas mudanças. A primeira multiplicou o número por quase dezessete e deixou o desenho de pé; mexeu em uma promessa. A segunda não mexeu em número nenhum do sistema e trocou a solução inteira. **O tamanho da mudança na palavra não diz nada sobre o tamanho da mudança no desenho.** O que diz é a distância até a dobra.

Repare também no que Lívia não fez: ela não defendeu a resposta anterior. A suposição antiga caiu, e ela disse o que caía junto e o que continuava. Se nada tivesse mudado em nenhuma das duas vezes, Tomé teria descoberto que as pistas eram decoração na fala dela.

## As mesmas palavras, quando a vaga é de principal
Para uma vaga acima, espera-se que você leia também o que as palavras contam sobre a organização. Lívia teria mais dois minutos.

**Lívia:** "O texto diz *a crise*, sem explicar qual. Quem escreveu supõe que todo mundo sabe. A empresa já escreveu, em algum lugar, o que aconteceu e o que mudou?"

**Tomé:** "Há um relatório. Diz que o problema foi uma bomba."

**Lívia:** "E você me disse que a companhia sabia e demorou dois dias para avisar. O relatório fala disso?"

**Tomé:** "Não."

**Lívia:** "Então a minha proposta precisa resolver o que o relatório não diz, sem acusar quem o escreveu. Eu poria o aviso como primeira entrega, com a justificativa que está na multa do regulador, que é pública. E perguntaria quem, hoje, pode mandar a mensagem sem pedir licença. Se a resposta for *ninguém*, o sistema mais rápido do mundo vai esperar dois dias por uma assinatura."

A palavra "crise" levou a um requisito que não é de software: **alguém com autoridade para avisar**. Uma pista bem traduzida às vezes aponta para fora do desenho, e dizer isso faz parte da resposta.

## Qual palavra merece a próxima pergunta
Dá para pôr o raciocínio de Lívia em um programa pequeno. Cada palavra recebe uma faixa de leituras aceitáveis e a dobra, o valor em que o desenho mudaria. O programa diz quais podem continuar vagas. Os valores são os da Linha Sol, e as dobras são suposições de Nádia.

```python rodar
# palavra: (menor leitura, maior leitura, dobra, unidade)
pistas = {
    "milhões": (70, 690, 10_000, "por segundo no pico"),
    "crítica": (400, 20_000, 4_000, "falhas por dia"),
    "24 meses": (18, 24, 20, "meses até o fim"),
    "várias cidades": (5, 40, 3, "cidades"),
}

for palavra, (menor, maior, dobra, unidade) in pistas.items():
    if menor < dobra < maior:
        veredito = "PERGUNTE"
    else:
        veredito = "pode seguir vaga"
    print(f"{palavra}: {menor} a {maior} {unidade}")
    print(f"  dobra em {dobra}: {veredito}")
```

"Milhões" impressiona e pode seguir vaga. "Várias cidades" também: qualquer leitura fica acima de três, e com mais de três cidades já vale trocar uma por vez. As duas perguntas de Nádia deveriam ir para "crítica" e para o prazo. Foi onde Otto apertou.

O programa não descobre as dobras por você. Ele obriga a escrevê-las, e é nesse ponto que se percebe que faltava pensar.

## O mesmo 99,9% permite 4000 tropeços ou sete minutos
Nádia traduziu "crítica" por 99,9% de validações certas. O número tem duas leituras, e elas não se equivalem.

A tabela de disponibilidade do Google converte 99,9% em 43,2 minutos fora do ar por mês, para um serviço que ou está de pé ou está caído. Logo abaixo, avisa que contar a **fração de operações que falharam** é mais útil quando a carga varia ao longo do dia [@google2017]. Na Linha Sol, ela varia muito.

Faça a conta. São 4 milhões por dia, 120 milhões em um mês de 30 dias. Uma em mil são **120 mil falhas permitidas por mês**. Agora suponha que o sistema caia às sete da manhã, com 278 validações por segundo. As 120 mil acabam em 432 segundos: **sete minutos e doze segundos**.

Se a equipe usasse a leitura por tempo, acharia que tem 43 minutos. Uma parada dessas, no pico, derrubaria 720 mil validações, seis vezes o permitido. O fator seis não é coincidência: é o próprio pico, seis vezes a média.

```svg alt="Duas barras horizontais. A de cima, falhas permitidas no mês, 120 mil. A de baixo, seis vezes maior, falhas de uma parada de 43,2 minutos no pico, 720 mil. Um marcador mostra que 120 mil se esgotam em 7 minutos e 12 segundos." legenda="A mesma meta de 99,9%, lida de dois jeitos. Quem conta minutos acha que uma parada de 43 minutos cabe. Quem conta pessoas vê que ela gasta seis meses de falhas."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="12" y="28" font-size="15" fill="#e6edf3" font-weight="700">falhas que cabem no mês</text><rect x="12" y="38" width="62" height="34" rx="4" fill="#34d399"/><text x="84" y="61" font-size="17" fill="#34d399" font-weight="700">120 mil</text><text x="388" y="61" font-size="15" text-anchor="end" fill="#a9b7c6">acabam em 7 min 12 s</text><text x="12" y="106" font-size="15" fill="#e6edf3" font-weight="700">uma parada de 43 min às sete</text><rect x="12" y="116" width="372" height="34" rx="4" fill="#fb8b8b"/><text x="198" y="139" font-size="17" text-anchor="middle" fill="#0f1419" font-weight="700">720 mil</text><path d="M74 116V180" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="82" y="180" font-size="15" fill="#facc15">daqui em diante, passou da meta</text></svg>
```

A frase para a sala: "99,9% das validações, contadas por mês. Isso me dá sete minutos de parada total no pico, ou umas sete horas de madrugada". A segunda parte supõe que a madrugada tenha um décimo do movimento médio, 4,6 validações por segundo. Sete minutos ou sete horas, com a mesma meta: quem ouve entende que o **horário** da troca vale mais do que outro noventa e nove depois da vírgula.

# linhas
## Um catálogo de pistas, por família
A folha de Nádia traduziu três palavras. A tabela abaixo reúne as famílias que mais aparecem em enunciados. A terceira coluna é a que importa. Se nenhum valor da faixa mexe no seu desenho, pule.

| Família | Palavras | O que costuma dobrar o desenho | Pergunta que oferece um ponto |
|---|---|---|---|
| Porte | milhões, nacional, médio, líder | uma máquina ou muitas; quem opera | "são mais perto de 1 ou de 10 milhões por dia?" |
| Gravidade | crítica, essencial, não pode parar | redundância, volta, plantão | "uma falha em mil machuca alguém?" |
| Crise | depois do incidente, retomar a confiança | aviso, registro, prova | "o que doeu mais, a falha ou o silêncio?" |
| Prazo | 24 meses, até o verão, urgente | escopo da primeira entrega | "o que acontece no dia seguinte à data?" |
| Ritmo | gradual, sem impacto, transição | coexistência e caminho de volta | "o que precisa funcionar nos dois ao mesmo tempo?" |
| Público | todos, idosos, parceiros | canal, linguagem, atendimento | "quem não tem celular faz como?" |
| Dinheiro | baixo custo, eficiente, enxuto | peças e gente de plantão | "barato comparado com quê?" |
| Moda | moderno, inteligente, em nuvem | quase nada | "alguém recusaria uma solução sem isso?" |

A lista foi montada para esta aula, com experiência de ensino. Não é um questionário validado. Mark Richards e Neal Ford têm uma tabela aparentada, que liga preocupações de negócio a características de arquitetura, e dão um aviso que serve aqui: traduzir "chegar logo ao mercado" só por agilidade é uma armadilha, porque sem facilidade de testar e de implantar a pressa não vira entrega [@richardsford2020, p. 67].

## Quando a palavra pode continuar vaga, com prova
A regra "se a faixa não toca a dobra, siga" merece ser escrita com cuidado, porque ela tem uma hipótese.

::: teorema A pior leitura decide
Suponha que cada leitura aceitável de uma palavra seja um número $a$ em um conjunto $A$, e que leituras maiores exijam mais: todo desenho que serve para $a$ serve também para qualquer $a' \le a$. Se $A$ tem uma maior leitura $a^*$, então um desenho serve em todas as leituras se, e somente se, serve em $a^*$.
:::
::: demonstracao
Se serve em todas, serve em $a^*$, que é uma delas. Reciprocamente, se serve em $a^*$, tome qualquer $a \in A$. Como $a \le a^*$, a hipótese diz que ele serve em $a$. $\blacksquare$
:::

O resultado autoriza um atalho: para "milhões", teste o desenho com 10 milhões por dia e esqueça as outras leituras. Repare nas duas condições, porque a vida quebra ambas.

**A exigência nem sempre cresce em uma direção.** "Muitas cidades" pede automação e, ao mesmo tempo, torna uma sala de controle própria mais barata por cidade. Um prazo mais longo dá folga e aumenta o tempo com dois sistemas no ar. Nesses casos, testar só a ponta engana, e é preciso olhar as duas.

**Servir na pior leitura pode custar caro demais.** O teorema fala de servir, e não de valer a pena. O desenho que aguenta 10 milhões serve para 1 milhão, e pode custar o dobro do necessário. Se a diferença de preço for grande, a palavra voltou a merecer a pergunta. O critério completo está em [aula:abrircaso]: pergunte quando a resposta muda a escolha, custos incluídos.

## A faixa tem bordas moles
Até aqui, uma leitura era aceitável ou não era. O estudo de Wallsten e colegas sugere algo mais fino: para cada pessoa, um valor pertence à palavra **em algum grau**, de zero a um, e esse grau sobe e desce aos poucos [@wallsten1986]. "Provável" cabe muito bem em 75%, mais ou menos em 60% e quase nada em 40%.

Isso ajuda quando a faixa toca a dobra. Tome "crítica", com quatro leituras possíveis e o quanto Nádia acha que cada uma combina com o que ouviu de Otto.

| Leitura | Falhas por dia | Combina | O desenho atual serve? |
|---|---|---|---|
| 99,5% | 20 mil | pouco (0,2) | sim |
| 99,9% | 4000 | muito (1,0) | sim |
| 99,95% | 2000 | razoável (0,6) | não |
| 99,99% | 400 | pouco (0,2) | não |

Os graus são inventados. Eles somam 2,0, e as leituras em que o desenho falha somam 0,8: quarenta por cento do peso está do lado ruim da dobra. Isso não é uma probabilidade, porque graus de encaixe não precisam somar um nem medir frequência. É um jeito de ordenar as dúvidas. Uma palavra com quarenta por cento do peso do lado ruim merece a pergunta antes de outra com cinco.

Na sala, ninguém soma graus. A versão que cabe na fala é: "eu apostaria em 99,9; se for um pouco mais apertado que isso, o meu desenho muda. Está mais para qual?".

## Porte: quatro medidas que discordam
"Grande porte" pode ser gente atendida, dinheiro movimentado, equipe disponível ou extensão no mapa. As quatro raramente andam juntas, e cada uma dobra o desenho em um lugar.

- **Gente atendida** dimensiona o volume, e quase sempre decepciona. Dez milhões de validações por dia, com pico de seis vezes, são menos de 700 por segundo.
- **Dinheiro** dimensiona o dano de cada erro. Um sistema com mil operações por dia pode valer mais cuidado que um com milhões.
- **Equipe** dimensiona o que se consegue manter. É a medida que os enunciados omitem e a que mais elimina desenhos.
- **Extensão** dimensiona a variedade: leis municipais, tarifas, redes ruins.

Diante de "grande porte", pergunte pela terceira. As outras costumam vir de graça na conversa.

O regulador de energia dá um exemplo de porte com número. Para comparar distribuidoras, a agência chama de grande porte a que tem mais de 400 mil unidades consumidoras [@aneel2025]. A linha não diz que 399 mil é pouco. Diz que, para **aquela** comparação, foi preciso cortar em algum lugar. Ao ouvir "grande porte" em um setor regulado, pergunte se o regulador já cortou.

## Crise: a palavra que traz dois pedidos opostos
Uma organização que passou por uma crise pede, ao mesmo tempo, mudança e garantia. Barry Staw, Lance Sandelands e Jane Dutton reuniram, em 1981, indícios de que, sob ameaça, pessoas, grupos e organizações tendem a restringir a informação que consideram e a concentrar o controle [@staw1981]. O efeito tem nome, rigidez diante da ameaça, e o artigo discute quando ajuda e quando atrapalha. Lemos o resumo, que apresenta o argumento, e não o tamanho dos efeitos.

Se isso vale para quem escreveu o enunciado, dá para prever o que vem depois da palavra "crise", e as três traduções abaixo são da aula:

1. **Mais aprovações.** O desenho precisa de passos pequenos, que alguém com medo consiga aprovar.
2. **Prova, e não promessa.** Registro do que aconteceu, ensaio mostrado, relatório que uma pessoa de fora entenda.
3. **Algo visível cedo.** Em poucas semanas, uma melhora que quem sofreu perceba.

E há a pergunta de Lívia, que separa dois projetos inteiros: **o que doeu mais, a falha ou o silêncio?** Se foi a falha, o dinheiro vai para evitar. Se foi o silêncio, vai para avisar. O enunciado quase sempre pede o primeiro.

## Prazo: a data é a parte menos informativa
"Em 24 meses" traz três perguntas dentro. Quem fixou? Uma lei, um contrato que vence, uma promessa em público e um desejo têm forças diferentes. O que acontece no dia seguinte? Se a resposta for "nada", é uma meta. E o prazo é do **fim** ou do **começo do benefício**? A Linha Sol pode precisar de todas as cidades em 24 meses, ou da primeira em seis.

Um prazo apertado também muda a qualidade do que se entrega. Miikka Kuutila e colegas revisaram 102 trabalhos sobre pressão de tempo em software. O efeito mais comum foi aumentar a eficiência **e reduzir a qualidade**. Pressão leve a moderada ajudou; a muito alta não trouxe ganho adicional. Eles citam erros de estimativa entre as causas frequentes da pressão, e avisam que estudos sem efeito podem ter tido menos chance de ser publicados [@kuutila2020, p. 48-50 da versão aberta]. Quando o enunciado juntar "crítica" e "urgente", você está diante de duas palavras que puxam uma contra a outra. Diga isso: "com esse prazo, eu entrego menos funções, e não funções piores".

Nádia respondeu com quatro ondas de cinco meses e quatro de folga. Quanta segurança isso dá? O programa supõe que cada onda leve quatro, cinco, seis ou oito meses, com chances inventadas, e faz a conta exata.

```python rodar
from itertools import product

# meses de uma onda e a chance de cada duração
onda = {4: 0.20, 5: 0.40, 6: 0.25, 8: 0.15}


def chance(ondas, limite, gastos=0):
    total = 0
    for caso in product(onda, repeat=ondas):
        if gastos + sum(caso) <= limite:
            p = 1
            for meses in caso:
                p *= onda[meses]
            total += p
    return f"{total:.0%}"


media = sum(m * p for m, p in onda.items())
print("uma onda leva em média", f"{media:.1f}".replace(".", ","), "meses")
print("acabar em 20 meses, como no plano:", chance(4, 20))
print("acabar em 24, usando a folga:", chance(4, 24))
print("se a primeira levou 4:", chance(3, 24, gastos=4))
print("se a primeira levou 8:", chance(3, 24, gastos=8))
```

O plano de 20 meses se cumpre em três de cada dez vezes. A folga leva a chance a 84%. **A folga não é gordura; é ela que sustenta a promessa.** E a primeira onda informa muito: se levar quatro meses, a chance sobe para 95%; se levar oito, cai para 54%, e a conversa sobre escopo precisa acontecer ali, com três ondas pela frente.

O programa supõe que as ondas não se influenciam. Na prática, o que atrasou a primeira costuma atrasar a segunda, e a chance real é pior. Como tratar isso está em [aula:pert].

## Ritmo: gradual por onde?
A primeira passada mostrou que gradual fala de voltar atrás. Falta dizer **em que eixo** se dá o passo. Há pelo menos quatro, e cada um protege de um risco diferente.

| Eixo | Exemplo na Linha Sol | Protege de | O que exige |
|---|---|---|---|
| Lugar | uma cidade por vez | falha que atinge todo mundo | dois sistemas, em cidades diferentes |
| Público | primeiro os estudantes | erro em regra de tarifa | saber quem é quem na catraca |
| Função | primeiro a recarga, depois a validação | integração mal entendida | os dois sistemas conversando |
| Volume | 5% das validações, depois 20% | desempenho | decidir na hora quem vai para onde |

O preço comum é a **coexistência**: enquanto a troca dura, os dois sistemas precisam concordar sobre o saldo de cada pessoa. Quem compra no antigo e passa no novo cruza a fronteira. É aí que mora a maior parte do trabalho, e é o que a palavra "gradual" não conta.

```svg alt="Quatro linhas, uma por eixo. Lugar: quadrados acesos um a um, cidade A, B, C, D. Público: estudantes, depois idosos, depois todos. Função: recarga, depois validação. Volume: 5, 20, 50 e 100 por cento." legenda="O mesmo 'gradual' em quatro eixos. O amarelo é o primeiro passo, aquele que ainda se desfaz com pouco dano. Escolher o eixo é escolher quem dá esse primeiro passo."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="10" y="28" font-size="16" fill="#6aaeff" font-weight="700">lugar</text><rect x="92" y="8" width="66" height="34" rx="6" fill="#facc15"/><rect x="166" y="8" width="66" height="34" rx="6" fill="#1b2f4a" stroke="#6aaeff"/><rect x="240" y="8" width="66" height="34" rx="6" fill="#1b2f4a" stroke="#6aaeff"/><rect x="314" y="8" width="76" height="34" rx="6" fill="#1b2f4a" stroke="#6aaeff"/><g font-size="15" text-anchor="middle"><text x="125" y="31" fill="#0f1419">A</text><text x="199" y="31" fill="#e6edf3">B</text><text x="273" y="31" fill="#e6edf3">C</text><text x="352" y="31" fill="#e6edf3">D</text></g><text x="10" y="92" font-size="16" fill="#34d399" font-weight="700">público</text><rect x="92" y="72" width="100" height="34" rx="6" fill="#facc15"/><rect x="200" y="72" width="90" height="34" rx="6" fill="#173a30" stroke="#34d399"/><rect x="298" y="72" width="92" height="34" rx="6" fill="#173a30" stroke="#34d399"/><g font-size="15" text-anchor="middle"><text x="142" y="95" fill="#0f1419">estudantes</text><text x="245" y="95" fill="#e6edf3">idosos</text><text x="344" y="95" fill="#e6edf3">todos</text></g><text x="10" y="156" font-size="16" fill="#c084fc" font-weight="700">função</text><rect x="92" y="136" width="145" height="34" rx="6" fill="#facc15"/><rect x="245" y="136" width="145" height="34" rx="6" fill="#241a33" stroke="#c084fc"/><g font-size="15" text-anchor="middle"><text x="164" y="159" fill="#0f1419">recarga</text><text x="317" y="159" fill="#e6edf3">validação</text></g><text x="10" y="220" font-size="16" fill="#f472b6" font-weight="700">volume</text><rect x="92" y="200" width="66" height="34" rx="6" fill="#facc15"/><rect x="166" y="200" width="66" height="34" rx="6" fill="#3a1f30" stroke="#f472b6"/><rect x="240" y="200" width="66" height="34" rx="6" fill="#3a1f30" stroke="#f472b6"/><rect x="314" y="200" width="76" height="34" rx="6" fill="#3a1f30" stroke="#f472b6"/><g font-size="15" text-anchor="middle"><text x="125" y="223" fill="#0f1419">5%</text><text x="199" y="223" fill="#e6edf3">20%</text><text x="273" y="223" fill="#e6edf3">50%</text><text x="352" y="223" fill="#e6edf3">100%</text></g></svg>
```

A ideia tem história no Brasil. Uma dissertação da Universidade Federal de São Carlos, de 2005, feita com uma empresa de software, já propunha modernizar aplicações antigas aos poucos, porque trocar tudo é caro e a empresa precisa aproveitar o que já investiu [@fontanette2005]. O argumento ali é dinheiro. Na bilhetagem, é gente na calçada. A palavra é a mesma, e o motivo escolhe o eixo.

## Público e dinheiro: as palavras curtas que mais excluem
"**Todos**" é a palavra mais vaga de um enunciado, porque parece não ter faixa. "Um aplicativo para todos os passageiros" deixa de fora quem não tem celular, quem não tem dados no fim do mês, quem não lê bem, quem emprestou o cartão da filha. A pergunta que oferece um ponto: "se dez em cada cem não conseguirem usar, o que essas dez fazem?". A resposta costuma criar uma peça que não estava no desenho: um guichê, um cartão sem nome, um telefone.

"**Parceiros**" e "**usuários**" escondem quantidade de tipos, e não de gente. Três empresas parceiras com sistemas próprios custam mais desenho do que trinta mil passageiros iguais.

"**Baixo custo**" pede três perguntas em uma. Custo de quê: de construir ou de manter? Comparado com o quê: com hoje, com o concorrente, com a multa? E pago por quem? Uma solução barata para a empresa pode transferir o gasto para a passageira, que passa a precisar de um celular melhor. Quando ouvir "enxuto", olhe para quem ficou com o trabalho que sumiu.

"**Eficiente**" é a mais escorregadia, porque todo mundo concorda com ela. Troque por uma razão com duas unidades: reais por validação, minutos por atendimento, pessoas de plantão por cidade. Se ninguém souber dizer a unidade de baixo, a palavra é decoração.

## Gravidade: pergunte pela consequência, e não pelo grau
"É crítico?" só tem uma resposta possível para quem depende do sistema. O padrão do governo dos Estados Unidos para classificar sistemas contorna isso. Ele não pergunta o quanto o sistema importa. Pergunta o que acontece se a informação vazar, for alterada ou ficar indisponível, em três níveis. O nível alto descreve dano severo ou catastrófico, como deixar de cumprir uma função principal, grande perda de dinheiro ou risco à vida [@fips199, p. 3].

Dois ganhos vêm desse jeito de perguntar. **A consequência se divide.** Na Linha Sol, ficar fora do ar custa receita. Cobrar duas vezes custa confiança. Vazar os trajetos de uma pessoa pode custar a segurança dela. Três consequências, três exigências, e a palavra "crítica" escondia as três. **E a consequência tem dono.** Quem responde "a catraca abre e a gente cobra depois" é alguém da operação, e não da diretoria.

Quando vier "crítica", troque por três perguntas curtas: *e se parar? e se errar? e se vazar?* A que tiver a pior resposta escolhe a régua.

## Quando duas pistas puxam uma contra a outra
"Crítica", "de baixo custo" e "em seis meses" cabem na mesma frase, e o desenho não atende às três com a mesma força. Quem escreveu talvez não tenha notado. O seu trabalho é mostrar o choque com um número de cada lado, e não com um adjetivo.

Um exemplo inventado, com a Linha Sol. Para a meta de 99,9%, uma instalação com volta ensaiada custa 60 mil reais por mês. Para 99,99%, são duas instalações em cidades diferentes e gente de plantão: 210 mil. A diferença, 150 mil por mês, evita 108 mil falhas. Sai a **1,39 real por falha evitada**.

Agora a palavra "crítica" tem com o que ser comparada. Se a falha faz a catraca abrir e a passagem, de 5 reais, é cobrada depois em nove de cada dez casos, cada falha custa uns 50 centavos. Pagar 1,39 para evitar 50 centavos não se sustenta. Se a falha deixa alguém na calçada às cinco da manhã, a conta em dinheiro não é a que decide, e 1,39 parece pouco.

Três frases resolvem na sala: "estas duas palavras brigam"; "este é o preço de ficar com a primeira"; "quem escolhe?". Escolher sozinho, em silêncio, é a única saída ruim.

## Quem já traduziu "não pode faltar" em número
O setor elétrico brasileiro convive há décadas com a pergunta de Nádia. Que quantidade de falta de luz é aceitável? A resposta da agência reguladora usa **duas réguas ao mesmo tempo**. Uma conta quantas horas, em média, cada unidade consumidora ficou sem energia. A outra conta quantas vezes ela ficou [@aneel2026]. As siglas são DEC e FEC, e em 2024 a média do país foi de 10,24 horas e 4,89 interrupções por consumidor [@aneel2025].

Por que duas? Porque dez horas de uma vez e dez horas em cem quedas de seis minutos são problemas diferentes. Uma estraga a comida da geladeira; a outra queima o motor da geladeira e a paciência. Uma régua só deixaria a empresa escolher qual das duas dores esconder.

Há um segundo cuidado. Média do país não paga o prejuízo de um bairro. Por isso existem também limites **individuais** de duração e de frequência: quem passa deles recebe desconto automático na conta, sem precisar pedir. Em 2024, foram 27,3 milhões de compensações, com valor total de 1,122 bilhão de reais [@aneel2025].

Traga as três ideias para a catraca:

1. **Duração e frequência, as duas.** Sete minutos parados uma vez, ou uma recusa a cada mil o mês inteiro?
2. **Coletivo e individual.** A meta de 99,9% pode ser cumprida com todas as falhas caindo na mesma linha, no mesmo bairro. Pergunte pelo pior ponto.
3. **Consequência automática.** Se a meta furar, o que acontece sem ninguém reclamar? Uma tradução de "crítica" que não prevê isso é um desejo.

## A frase completa, em voz alta
Junte as quatro partes da definição e a origem, e a tradução cabe em dez segundos:

"*Milhões*: suponho 4 por dia, uns 300 por segundo no pico. **Entre 1 e 10 milhões, faço igual.** Acima de cem, me interrompa."

"*Crítica*: entendo como o ônibus não parar por nossa causa. Uma falha em mil, contada no mês. **Se uma falha deixar alguém na calçada, aperto dez vezes.**"

"*24 meses*: suponho contrato vencendo. Quatro ondas e quatro meses de folga. **Se a data for desejo, eu uso a primeira onda para negociar o resto.**"

A parte em negrito é a dobra. É ela que convida a outra pessoa a corrigir o que importa, e a deixar passar o que não importa. Sem a dobra, toda suposição parece pedir discussão, e a conversa se perde nos quatro milhões.

# quebre
## Gradual, no Rio de Janeiro, foram dois sábados
A cidade do Rio trocou o seu bilhete de transporte. O relatório anual da secretaria de transportes conta o que o enunciado de uma troca dessas não contaria.

São cerca de 2,7 milhões de viagens por dia útil [@smtr2026, p. 66]. A palavra é "milhões", e a conta dá 31 por segundo em média. Com o pico de seis vezes de Nádia, que é suposição nossa, seriam menos de 200. O volume, mais uma vez, não é o monstro.

A troca foi gradual no eixo do **público**. A partir de 5 de julho de 2025, só o bilhete novo passou a valer para quem tem gratuidade. Em 2 de agosto, para todo mundo [@smtr2026, p. 65]. O mesmo relatório diz, em outra parte, que o sistema estava plenamente ativo desde meados de 2024 [@smtr2026, p. 45]. As duas frases convivem se lermos assim: durante cerca de um ano, o novo funcionava e o antigo ainda era aceito. Essa leitura é nossa, porque o relatório não explica.

Há três lições de tradução aí.

**O último passo quase nunca é gradual.** Coexistir por um ano é gradual. Deixar de aceitar o cartão antigo tem data. Quem ouve "gradual" e desenha só a convivência esquece o dia do corte.

**O eixo escolhe quem vai primeiro.** Começar pelas gratuidades é começar por um grupo menor, de cerca de 700 mil cadastros entre mais de quatro milhões [@smtr2026, p. 66]. É também começar por pessoas idosas, estudantes e outras que podem ter menos alternativas se algo falhar. O relatório registra apoio presencial nos pontos de embarque e em comunidades, em agosto [@smtr2026, p. 48]. Ele foi escrito por quem fez a troca, e traz pouco sobre fila e reclamação. Não dá para concluir dali se foi bem ou mal feito.

**Conviver também cansa.** Em Porto Alegre, um estudo com entrevistas sobre a implantação da bilhetagem eletrônica relata que os passageiros resistiram enquanto fichas e cartão funcionavam juntos, e se adaptaram quando as fichas acabaram [@lubeck2012, p. 42]. As pessoas ouvidas eram das empresas e do consórcio, e não passageiros. Ainda assim, é uma boa pulga atrás da orelha para quem acha que mais tempo de convivência é sempre mais gentil.

## Traduzir tudo é outro jeito de não escolher
Bruno leu esta aula até a metade e se empolgou. Do enunciado da Linha Sol, tirou onze requisitos: escalável, resiliente, seguro, auditável, extensível, observável, portátil, acessível, testável, configurável e econômico. Para cada um, um número.

Richards e Ford descrevem esse erro como tentar uma arquitetura genérica, que atende a todas as características. Cada uma complica o conjunto, e a sugestão deles é manter a lista curta, pedindo a quem conhece o negócio as três mais importantes, sem ordem [@richardsford2020, p. 65-66].

O teste cabe em uma linha: **para cada requisito que você tirou de uma palavra, o que ficaria diferente no desenho sem ele?** Se a resposta for "nada", ele já estava lá, como cuidado comum. Diga isso, "segurança eu trato como higiene, sem peça especial", e siga. Onze números deram a Bruno onze coisas para defender e nenhuma prioridade.

## Três traduções fracas e o conserto de cada uma
O erro raramente é de conta. É de forma. Compare o que se ouve em entrevistas com uma versão que convida à correção.

| O que foi dito | O que falta | Uma versão melhor |
|---|---|---|
| "Milhões, então precisa escalar." | régua e faixa | "Suponho uns 300 por segundo. Até dez vezes isso, faço igual." |
| "Como é crítico, ponho em duas regiões." | consequência | "Se cair, a catraca abre? Então uma região com volta rápida serve para começar." |
| "24 meses dá, com folga." | origem da data e conta da folga | "Quatro ondas de cinco meses. Se a primeira levar oito, eu volto aqui para cortar escopo." |

As três versões fracas têm algo em comum: **ninguém consegue discordar delas com um fato**. Otto só pode concordar ou torcer o nariz. As da direita trazem um ponto que ele pode empurrar, e a conversa anda. É também o que uma banca consegue avaliar. Uma frase que não pode estar errada não mostra o que você sabe.

## Pedir o número pode quebrar um acordo
Você pergunta, na frente de todos, "crítica quer dizer quantas falhas?". Raul fica calado, Zeni olha para o chão. O que houve?

Eric Eisenberg defendeu, em 1984, uma ideia que incomoda quem projeta: nas organizações, a clareza nem sempre é o que as pessoas buscam, nem o que mais funciona. A ambiguidade pode ser **estratégica**. Permite que gente com objetivos diferentes caminhe junta, e facilita mudanças. O mesmo resumo lembra que ela também preserva posições de privilégio [@eisenberg1984].

"Crítica" talvez tenha entrado no enunciado porque foi a única palavra que a diretoria e a operação assinaram juntas. Exigir o número em público obriga alguém a perder. Três cuidados, sugeridos por esta aula:

- **Ofereça o número como seu.** "Vou trabalhar com uma em mil, e troco quando quiserem" não obriga ninguém a se comprometer na hora.
- **Pergunte a consequência, e não o grau.** "O que acontece na catraca?" é um fato, e fato não tem lado.
- **Leve a divergência para quem decide**, com as duas leituras e o custo de cada uma. Uma folha, sem plateia.

O limite é ético. Quando a palavra vaga esconde risco para quem não está na sala, como um passageiro que pode ser cobrado duas vezes, a paz da reunião não vale mais do que ele. Aí o número precisa aparecer, ainda que doa.

## O número que você inventou começa a viver sozinho
Nádia disse "suponho 4 milhões". Duas semanas depois, o número está em uma apresentação, sem o "suponho". Em um mês, alguém assina um contrato com ele. A palavra vaga tinha uma vantagem que o número perde: ninguém a confundia com medição.

O caminho pelo qual uma suposição vira fato está em [aula:tresmarcas]. Para as pistas, a prevenção é escrever a dobra junto com o número, sempre: "4 milhões, serve de 1 a 10". Uma faixa resiste à cópia melhor do que um valor, porque quem a copia precisa escolher o que cortar.

## O programa também tem o seu dicionário
Duas ferramentas prometem fazer esta aula por você, e as duas têm limites medidos.

A primeira marca palavras suspeitas em um texto. Henning Femmer e colegas construíram uma e a testaram em três empresas e em uma universidade. Em média, 59% do que ela apontava era de fato um problema, e ela encontrava 82% dos que existiam, com muita variação entre casos [@femmer2017, p. 1 da versão aberta]. Serve para não esquecer. Não serve para decidir: ela enxerga a palavra e não a cena.

A segunda é pedir a um modelo de linguagem que converta a palavra em número. Um trabalho de 2026 apresentou onze expressões de incerteza a dezenove modelos. Eles respeitaram a ordem das palavras e chegaram perto das médias humanas, com um puxão para cima em expressões negativas, como a inglesa para "improvável". A que mais variou entre modelos foi "possível", a mesma que divide as pessoas [@petridis2026, p. 1].

Leia o resultado com cuidado. O modelo devolve a leitura **média** de muita gente, e você precisa da leitura de Otto. Peça a ele leituras diferentes e plausíveis de "crítica" para uma bilhetagem, com o que cada uma mudaria. Isso amplia a sua lista. O número quem dá é a pessoa que vai cobrar o resultado.

## A pista que falta também fala
Um enunciado de serviço público que não menciona quem não tem celular. Um de troca de sistema que não cita a equipe atual. Um de saúde que não fala de privacidade. O silêncio pode ser esquecimento, pode ser um assunto delicado, ou pode ser que quem escreveu julgou óbvio.

Não dá para saber qual, e por isso o silêncio vale como pergunta, e nunca como prova. "Reparei que o texto não fala da equipe que cuida do sistema antigo. É porque ela continua?" é uma boa frase. "Vocês esqueceram a equipe" é uma má frase, e pode estar errada.

Use com medida: escolha **um** silêncio. Uma lista de dez ausências soa como correção de prova.

## Os noves têm preço, e alguém paga
Traduzir "crítica" para cima é tentador, porque parece zelo. Veja o que cada nove permite, em 30 dias, se a falha for uma parada total.

| Meta | Fora do ar por mês | Falhas em 120 milhões de validações |
|---|---|---|
| 99% | 7,2 horas | 1,2 milhão |
| 99,9% | 43,2 minutos | 120 mil |
| 99,99% | 4,32 minutos | 12 mil |
| 99,999% | 25,9 segundos | 1200 |

Os tempos são da tabela do Google [@google2017]; as falhas, da conta da Linha Sol. Na terceira linha, ninguém conserta nada à mão: quatro minutos não dão para uma pessoa acordar, entender e agir. Daí em diante, tudo precisa ser automático, ensaiado e vigiado. É outra equipe e outro orçamento.

Pergunte também de onde vem o resto da experiência. Se o ônibus atrasa em uma viagem de cada dez, a pessoa não nota a diferença entre uma falha de catraca em mil e uma em dez mil. O dinheiro do nono nove talvez servisse melhor em outro lugar. A comparação é da aula, e o número do atraso é inventado.

## Quando deixar a palavra em paz
- **Ela não muda nada.** "Moderno" e "robusto" quase sempre. Anote e siga.
- **O contexto já respondeu.** Quem trabalha ali sabe o que é "o pico do dia 5".
- **É cedo.** Na primeira conversa de um projeto longo, uma palavra vaga guarda espaço para o que ainda vai se descobrir. Marque a data em que ela precisa virar número.
- **O número pertence a outra pessoa.** Quanto risco a cidade aceita é decisão de quem responde por ela. Traga as opções e o custo, e não a resposta.

# agora
::: exercicio Aquecimento: vaga, ambígua ou as duas
Classifique e escreva a pergunta certa para cada uma: (a) "relatório **rápido**"; (b) "avisar o **cliente**", em uma empresa que vende para lojas; (c) "**poucos** usuários"; (d) "guardar o **histórico**".
:::
::: solucao
(a) As duas. Ambígua entre ficar pronto depressa e ser curto de ler; pergunte qual. Depois, vaga: "dez segundos seria rápido?".

(b) Ambígua: a loja ou quem compra na loja? Oferecer um número aqui não ajuda.

(c) Vaga. Ofereça um ponto: "mais perto de 20 ou de 2000?".

(d) Ambígua antes de vaga: o histórico do que mudou, de quem mudou ou das versões inteiras? Depois vem "por quanto tempo?", que é vaga e costuma ter uma regra por trás.
:::

::: exercicio A palavra-chave que engana
Para cada frase, diga o que a caça à palavra-chave concluiria e o que a cena pede: (a) "O site recebe **milhões** de visitas no dia do resultado do vestibular." (b) "É um sistema **simples**, só três telas, que libera remédio controlado." (c) "Precisamos de dados em **tempo real** para o conselho, que se reúne às segundas."
:::
::: solucao
(a) Conclusão apressada: muitas máquinas o ano inteiro. A cena: um dia, uma página que é igual para quase todo mundo. Uma cópia pronta da página, servida de perto de quem lê, resolve quase tudo. O que aperta é a hora do anúncio.

(b) Conclusão apressada: projeto pequeno, pouco cuidado. A cena: errar machuca alguém. Três telas e a exigência de registro, dupla conferência e acesso restrito.

(c) Conclusão apressada: fluxo contínuo. A cena: dado fechado no domingo à noite, conferido, igual para todos na sala. "Tempo real" ali quer dizer "que não esteja velho".
:::

::: exercicio Sete minutos
Um serviço de matrícula recebe 600 mil pedidos por mês. A meta é 99,5% de pedidos certos no mês. No primeiro dia, às oito, chegam 50 por segundo. (a) Quantas falhas cabem no mês? (b) Quanto dura uma parada total às oito do primeiro dia até acabar com elas? (c) A leitura por tempo diria quanto? (d) O que você diria à escola?
:::
::: solucao
(a) $600.000 \times \text{0,005} = 3000$.

(b) $3000 / 50 = 60$ segundos.

(c) 0,5% de 30 dias são 3,6 horas. A diferença é de 216 vezes, porque o movimento do primeiro dia é 216 vezes a média: 600 mil em 2.592.000 segundos dão 0,23 por segundo.

(d) "A meta de 99,5% parece folgada, e na abertura dura um minuto. Ou espalhamos a abertura por turma, ou tratamos a primeira hora como um evento, com gente olhando, ou combinamos que pedido que falhar entra numa fila e ninguém perde a vaga por isso." A terceira saída muda o que "falha" significa, e costuma ser a mais barata.
:::

::: exercicio Onde está a dobra
Duas maneiras de guardar comprovantes: (A) no banco que já existe, por 2 mil reais ao mês mais 50 centavos por gigabyte; (B) em um lugar próprio para arquivos, por 5 mil ao mês mais 10 centavos por gigabyte. O enunciado diz "grande volume". (a) Ache a dobra. (b) Alguém diz "são alguns terabytes, acho". Precisa perguntar mais? (c) E se dissesse "alguns gigabytes por dia, guardados por anos"? Os preços são inventados.
:::
::: solucao
(a) $2000 + \text{0,5}\,x = 5000 + \text{0,1}\,x$, então $x = 3000 / \text{0,4} = 7500$ gigabytes.

(b) Precisa. "Alguns terabytes" vai, digamos, de 2 a 9, e 7,5 está dentro.

(c) De 3 a 8 gigabytes por dia, por cinco anos, são de 5,5 a 14,6 terabytes. A faixa ainda contém a dobra, mas agora se vê o que perguntar: por quantos anos. Com dois anos, no máximo 5,8, e A ganha. Com dez, no mínimo 11, e B ganha. A palavra que decide não era "grande"; era "anos".
:::

::: exercicio Quando a pior leitura engana
Dê um exemplo em que um desenho serve na maior e na menor leitura de uma palavra, e falha em uma leitura do meio. Que hipótese do teorema ele quebra?
:::
::: solucao
Um serviço de entrega de refeições para "grupos". O desenho: até 5 pessoas, uma moto; acima de 40, uma van. Serve para 3 e para 60. Para 18, a moto não leva e a van sai vazia e cara demais para o contrato.

Quebra-se a hipótese de que servir para uma leitura maior implica servir para as menores. Ela falha sempre que a solução tem degraus, com um tamanho mínimo para valer a pena. Em software, acontece com peças que só compensam acima de certo volume. Em casos assim, teste as pontas e pelo menos um valor em cada degrau.
:::

::: exercicio Duas réguas para a mesma palavra
Na Linha Sol, a diretoria quer medir "crítica" por minutos fora do ar; a operação, por pessoas paradas na porta. Escreva um acontecimento em que a primeira régua dá nota ótima e a segunda, péssima, e outro ao contrário. Qual você proporia?
:::
::: solucao
**Diretoria feliz, operação furiosa:** o sistema está no ar o mês inteiro, e às sete da manhã cada validação leva quatro segundos em vez de meio. Zero minuto fora, fila na calçada.

**O contrário:** o sistema cai por três horas de madrugada. Muitos minutos, quase ninguém na porta.

Eu proporia uma medida que as duas reconheçam: a fração de validações que terminam certas em até um segundo, contada no mês, com um olhar separado para a janela das seis às nove. Ela pega a lentidão, que a primeira régua não vê, e pesa cada hora pelo número de pessoas. E manteria os minutos fora do ar em um canto do painel, porque a diretoria responde por eles a alguém.
:::

::: exercicio Nível de qualificação: o enunciado de cinco palavras fortes
A fictícia Rota Azul opera barcas entre três ilhas e o continente. Enunciado: "Após a **crise** de confiança, queremos uma plataforma **robusta** e **inclusiva** de reservas para **milhares** de passageiros, implantada de forma **ágil**."

Você pergunta e recebe:

- 5200 passageiros por dia na média do ano; 14 mil nos doze dias de festa;
- cada barca leva 300 pessoas, e uma ilha fica sem outra ligação com o continente;
- a crise: em janeiro, a empresa vendeu 1100 lugares a mais do que tinha, em dois dias. Moradores perderam consulta médica;
- 38% dos moradores da ilha isolada compram no guichê, em dinheiro;
- a diretora diz "ágil é estar no ar antes de dezembro"; o chefe da operação diz "ágil é poder voltar ao papel se der errado";
- hoje é julho.

Em uma página: (a) traduza as cinco palavras, com régua, faixa, dobra e pergunta quando houver; (b) diga qual delas decide o desenho; (c) proponha a primeira entrega e o que fica de fora; (d) diga como trataria as duas leituras de "ágil".
:::
::: solucao
**Uma solução defensável, com os critérios no fim.**

*(a)* **Milhares:** 14 mil por dia no pico do ano. Mesmo que metade reserve em uma hora, são uns dois pedidos por segundo. A dobra, no volume, está muito longe; a palavra pode seguir vaga. **Crise:** a régua é lugar vendido e inexistente. Foram 1100 em dois dias. A tradução é "nunca vender um lugar duas vezes", com zero como meta de **regra**, e não de disponibilidade. **Robusta:** separo em três. Se parar, o guichê precisa continuar vendendo sem duplicar. Se errar, alguém fica na ilha. Se vazar, são nomes e viagens. A pior resposta é a segunda. **Inclusiva:** 38% no guichê, em dinheiro. A régua é a fração de moradores que consegue lugar sem celular, e a dobra aparece logo: uma plataforma só por aplicativo exclui mais de um terço da ilha que não tem alternativa. **Ágil:** duas leituras, tratadas em *(d)*.

*(b)* "Crise". Ela exige uma única contagem de lugares, usada pelo guichê, pelo telefone e pela internet. O resto se organiza em volta disso. "Inclusiva" vem logo atrás, porque impede de resolver a contagem fechando o guichê.

*(c)* Primeira entrega, até o fim de setembro: a contagem única, com o **guichê** usando o sistema novo, na ilha isolada, mais uma cota de lugares reservada a moradores. Se a ligação cair, o guichê vende uma parte fixa dos lugares, já separada, o que impede vender em dobro mesmo sem comunicação. A venda pela internet entra em outubro. Ficam de fora até depois das festas: programa de fidelidade, escolha de assento e preço variável.

*(d)* As leituras não brigam: a diretora fala de **data**, e a operação, de **volta**. Eu escreveria as duas no mesmo compromisso, "no ar antes de dezembro, e com volta ao papel ensaiada em outubro". A cota separada do guichê já é a volta ao papel. Se só uma coubesse, eu ficaria com a volta, porque a crise foi gente presa na ilha, e levaria essa escolha à diretora por escrito.

O que me faria mudar: se os 1100 lugares tiverem vindo de um acordo com agências, e não de falha de contagem, o sistema novo repete a crise com mais elegância. Eu pediria os dois dias de janeiro, venda por venda, antes de começar.

**Critérios de correção.** Vale mais quem (1) descarta o volume com uma conta; (2) traduz crise pelo que aconteceu, e não por "transparência"; (3) usa os 38% como limite do desenho; (4) separa meta de regra, zero duplicidade, de meta de disponibilidade; (5) concilia as duas leituras de ágil ou escolhe uma e diz por quê; (6) duvida da causa da crise. Começar por outra ilha é defensável, se a resposta pesar risco e aprendizado. Perde quem traduz as cinco palavras com o mesmo cuidado e não diz qual manda.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Em enunciados de entrevista, que fração das palavras vagas muda o desenho?

**Base.** Em requisitos de automóveis, cerca de 12% das palavras fracas eram problemáticas [@krisch2015]. Não achamos a mesma conta para enunciados curtos, lidos por quem não conhece a empresa. Isso não prova que ela não exista.

**Método.** Reúna trinta enunciados públicos ou de exercício, com licença para uso. Duas pessoas marcam as palavras vagas, em separado, com uma definição escrita. Três arquitetas recebem, para cada palavra, uma leitura baixa e uma alta, sorteadas de uma faixa combinada antes, e dizem se o desenho mudaria e em quê.

**Medida.** A fração de palavras em que pelo menos duas das três mudariam o desenho. Relate também a concordância entre as três, porque ela pode ser baixa, e isso já seria um resultado.

**Análise.** Proporção com intervalo de confiança, por família de palavra. Cada enunciado traz várias palavras, que não são independentes; agrupe por enunciado.

**Ameaças.** Enunciados de exercício são escritos para ter pistas, e a fração deve sair maior que na vida real. A faixa combinada antes carrega a opinião de quem combinou. E "o desenho mudaria" depende do repertório de quem responde.

# lembrar
## O que está firme e o que é prática
**Provado, com as hipóteses ditas:** quando exigir mais só torna o desenho mais apto, servir na maior leitura aceitável equivale a servir em todas. A mesma meta de 99,9% permite paradas de durações diferentes conforme o movimento da hora, e a razão entre elas é o próprio pico.

**Medido, com limites:** seguir palavras-chave leva ao erro em problemas de várias etapas [@powell2022, p. 2], e quem acerta constrói antes a situação [@hegarty1995]. Pessoas dão números diferentes, e estáveis, à mesma palavra [@wallsten1986; @poeta2012, p. 84]. A maioria das palavras fracas em requisitos não causa problema, em uma empresa de automóveis [@krisch2015].

**Prática de ensino:** as quatro partes da tradução, o catálogo por família, as três perguntas da gravidade, os quatro eixos do gradual.

::: debate Tornar tudo exato ou conviver com a palavra?
**Tornar exato.** Requisito sem medida é difícil de testar, e nas especificações estudadas a medida quase sempre faltava [@eckhardt2016, p. 7 da versão aberta]. Estudantes de contabilidade, diante de palavras que valem dinheiro, pediram números [@poeta2012, p. 89].

**Conviver.** Só uma palavra fraca em cada oito deu problema onde se contou [@krisch2015], e a ambiguidade pode ser o que mantém um acordo de pé [@eisenberg1984].

Os dois lados medem coisas diferentes. O primeiro olha para quem vai testar, no fim. O segundo, para quem precisa caminhar junto, no começo. Nossa posição: a palavra pode entrar vaga na conversa e não pode sair vaga do contrato. No meio, a dobra diz quais converter primeiro.
:::

::: debate A faixa ou o número?
Dar uma faixa é mais honesto. Dar um número é mais claro, e as pessoas confiam mais em expressões que parecem exatas [@zhang2011]. Em uma entrevista, quem diz "entre 1 e 10 milhões" pode soar inseguro perto de quem diz "4,2".

A saída que propomos é dizer o número e a dobra: "4 milhões; de 1 a 10, faço igual". O número dá algo para discordar. A dobra mostra que você sabe o que aconteceria se discordassem. Não conhecemos teste que compare as duas formas diante de uma banca.
:::

## Problemas em aberto
::: aberto Quem põe a dobra
O programa desta aula recebe as dobras prontas, e na vida elas são a parte difícil. *Pergunta:* arquitetas experientes concordam sobre o valor em que um desenho deixa de servir? *Como investigar:* dar o mesmo desenho a vinte pessoas e pedir, para volume, falha e prazo, o valor em que trocariam de solução. Medir a dispersão. *Ameaça à validade:* cada uma imagina um contexto diferente; é preciso fixá-lo por escrito. *O que mudaria a conclusão:* se as dobras variarem por fatores de dez, pedir precisão para a palavra é zelo no lugar errado.
:::

::: aberto Quanto tempo conviver
O caso de Porto Alegre sugere que a convivência entre o velho e o novo pode alimentar a resistência [@lubeck2012, p. 42], e a cautela técnica pede mais convivência. *Pergunta:* há uma duração que equilibre as duas coisas? *Como investigar:* comparar cidades que trocaram o bilhete com períodos diferentes de convivência, usando reclamações por mil viagens e falhas por semana. *Ameaça:* quem escolhe conviver mais tempo costuma ser quem teve mais problemas, e a comparação confunde causa e efeito. *O que mudaria a conclusão:* se as reclamações crescem com o tempo de convivência mesmo onde nada falhou, o motivo seria a própria espera.
:::

## Para a segunda-feira
1. Escolha uma palavra forte do seu último projeto, "crítico", "urgente" ou "estratégico", e pergunte a três pessoas o número que ela tem para cada uma. Leve as três respostas à mesma mesa.
2. Pegue uma meta de disponibilidade que você já usa e calcule quantos minutos ela dá no pior horário.
3. Ao dizer uma suposição, acrescente a dobra: "serve de tanto a tanto".
4. Na próxima vez que ouvir "gradual", pergunte por qual eixo e quem vai primeiro.
5. Conte as palavras vagas de um documento e marque as que mudariam algo. Veja se chega perto de uma em oito.

## O que levar para uma banca
Olhe primeiro para a cena, depois para a palavra, depois para o número. Traduza as duas ou três palavras que mexem no desenho e diga por que deixou as outras. Dê o número, a faixa em que nada muda e o ponto em que você recomeçaria. Troque "é crítico?" por "e se parar, se errar, se vazar?". Conte falhas por pessoa, e não só por minuto. E quando a pessoa que conduz mudar uma pista, mude o desenho na frente dela: é para isso que ela mudou.
