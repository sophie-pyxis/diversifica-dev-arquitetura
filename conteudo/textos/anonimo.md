# ideia
## Há três voltas possíveis, e um teste costuma seguir uma só
Raul testou, na primeira passada, se alguém conseguia dizer **quem** era u71. É a volta mais conhecida. Existem outras duas, e uma base pode resistir à primeira e cair nas demais.

::: definicao As três voltas, nesta aula
Alguém tem uma base publicada e sabe alguma coisa do mundo. A volta acontece quando essa pessoa descobre, com acerto melhor do que teria sem a base:
- **Identidade:** qual registro é de Ana.
- **Atributo:** algo sobre Ana que ela não contou, mesmo sem achar o registro dela.
- **Presença:** que Ana está na base, quando isso já revela algo.
:::

```svg alt="Da base publicada saem três setas: quem é, a volta à identidade; o que fez, a volta ao atributo; estava lá, a volta à presença" legenda="Um teste que só segue a seta de cima pode aprovar uma base que falha nas outras duas. Escreva qual das três você testou."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="14" y="100" width="112" height="74" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="70" y="132" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">a base</text><text x="70" y="155" font-size="16" fill="#6aaeff" text-anchor="middle">publicada</text><rect x="212" y="30" width="174" height="60" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="299" y="56" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">quem é?</text><text x="299" y="78" font-size="15" fill="#a9b7c6" text-anchor="middle">identidade</text><path d="M126 137C168 137 168 60 198 60" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M208 60l-11 -7v14z" fill="#fb8b8b"/><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="2.8s" repeatCount="indefinite" path="M126 137C168 137 168 60 198 60"/></circle><rect x="212" y="114" width="174" height="60" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="299" y="140" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">o que fez?</text><text x="299" y="162" font-size="15" fill="#a9b7c6" text-anchor="middle">atributo</text><path d="M126 137C168 137 168 144 198 144" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M208 144l-11 -7v14z" fill="#facc15"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3.2s" repeatCount="indefinite" path="M126 137C168 137 168 144 198 144"/></circle><rect x="212" y="198" width="174" height="60" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="299" y="224" font-size="16" fill="#c084fc" text-anchor="middle" font-weight="700">estava lá?</text><text x="299" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">presença</text><path d="M126 137C168 137 168 228 198 228" fill="none" stroke="#c084fc" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M208 228l-11 -7v14z" fill="#c084fc"/><circle class="pulso" r="6" fill="#c084fc"><animateMotion dur="3.6s" repeatCount="indefinite" path="M126 137C168 137 168 228 198 228"/></circle></svg>
```

Repare na condição "melhor do que teria sem a base". Ela parece detalhe e é o centro da aula. Se quase todo mundo de um bairro vai à Feira no sábado, dizer que Ana vai à Feira no sábado não é uma descoberta sobre Ana. É um palpite que daria certo com ou sem publicação. A seção "Quebre de propósito" mostra pesquisadores brigando, com dados do censo dos Estados Unidos, exatamente por causa dessa comparação.

As três voltas correspondem, com outros nomes, aos riscos que a autoridade brasileira descreve em seu estudo preliminar, em que "atacante" é a figura de quem tenta [@anpdestudo2024, p. 14]. Os três critérios europeus de 2026 são parentes próximos, e a aplicação deles a cada técnica está em [aula:protecao]. Aqui a pergunta é outra: **como se organiza o teste, e o que o resultado permite dizer?**

## "Anônimo" é uma hipótese sobre quem tenta
A lei considera anonimizado o dado de quem não possa ser identificado com meios técnicos razoáveis e disponíveis na ocasião. Se a volta for possível com esforços razoáveis, o dado segue pessoal, e o razoável se mede por fatores objetivos como custo e tempo [@lgpd, art. 5º, III, e 12, § 1º]. A frase tem quatro espaços em branco: **quem** tenta, o que **já sabe**, quanto **tempo** gasta, e o que conta como **ter conseguido**.

Sem preencher os quatro, "é anônimo" não pode ser verdadeiro nem falso. Preenchidos, vira uma hipótese que se testa:

*Uma pessoa da cidade, sem formação especial, que conhece três deslocamentos de um colega, com a internet e meio dia de trabalho, não consegue ligar um registro a esse colega com mais acerto do que um palpite.*

A frase é longa e pode ser desmentida até sexta-feira. É o contrário do carimbo.

Há uma conta que ajuda a organizar a conversa. A chance de uma volta é a chance de alguém **tentar** vezes a chance de **conseguir**, se tentar [@dentremont2026, p. 6]. Técnica reduz a segunda. Contrato, senha e registro de acesso reduzem a primeira. Em uma publicação aberta, a primeira parcela não está nas suas mãos: qualquer pessoa, em qualquer ano, pode tentar. Sobra a segunda. É por isso que uma base na internet pede um teste mais duro que a mesma base em uma sala fechada.

## Achar sem saber o nome também é achar
Uma dúvida honesta: se Beto nunca descobre que u71 se chama Ana, houve identificação? Depende do que ele consegue **fazer**.

Um código que se repete já permite tratar alguém de modo particular. Um anúncio pode seguir u71. Um guarda pode esperar por u71 na Praça às 7h de segunda, sem saber quem virá. A pessoa que ele encontra é Ana, e o nome só serviria para o relatório. O comitê europeu trabalha nessa linha: reconhecer alguém de uma interação para outra pode ser identificação, mesmo sem nome, e, no sentido contrário, uma linha única pode não identificar ninguém [@dentremont2026, p. 6]. A lei brasileira chama de pessoal a informação sobre pessoa identificada **ou identificável** [@lgpd, art. 5º, I].

Para o teste, a consequência é prática. A linha "o que conta como acerto" precisa dizer se um registro **isolado e seguido no tempo** já conta, ou se é preciso chegar ao nome. As duas escolhas são defensáveis. Deixar em branco não é, porque a discussão virá depois do resultado, e cada lado escolherá a definição que lhe convém.

## A ideia nasceu em quem conta gente
O teste de volta não veio da segurança de computadores. Veio das repartições de estatística, que precisam publicar tabelas da população sem expor ninguém.

Em 1988, um pesquisador simulou invasores contra dados do microcenso alemão, com personagens como o fiscal de impostos e o jornalista, cada um sabendo coisas diferentes. Quem conta isso é o artigo de Caroline Tudor, George Cornish e Keith Spicer, do instituto britânico de estatística, que procurou testes com gente de verdade e quase não achou [@tudor2014, p. 112]. Em 1990, Jelke Bethlehem e colegas já usavam a **unicidade**, ou seja, quantas pessoas são únicas em uma combinação de características, para estimar o risco. Concluíram que dados úteis só podem ser liberados se parte do risco for tratada por contrato, e não só por corte de detalhe [@bethlehem1990]. Lemos o resumo.

O empurrão para testar com pessoas veio de um tribunal. No Reino Unido, um órgão de saúde se recusou a divulgar números pequenos, com medo de exposição. Em 2011 a Justiça considerou a proteção cautelosa demais, e pesou o fato de o órgão não apresentar evidência prática do risco [@tudor2014, p. 113]. No ano seguinte, o regulador britânico passou a recomendar o teste do **intruso motivado**: alguém razoavelmente competente, com internet e disposição, sem ser especialista nem criminoso [@tudor2014, p. 114, 118].

A história tem uma lição que se perde. O teste foi pedido para corrigir **excesso** de cautela, e não falta. Ele serve aos dois lados: impede publicar o que expõe e impede esconder, por medo, o que a cidade precisa saber.

## Contar únicos ou soltar alguém para procurar
Há duas maneiras de medir a volta, e elas têm famílias diferentes.

| | Contar | Tentar |
|---|---|---|
| Pergunta | Quantas pessoas ficam sozinhas com tais pistas? | Alguém consegue achar uma pessoa real? |
| Quem faz | Um programa, sobre a base inteira | Gente, com relógio e internet |
| Ponto forte | Cobre todo mundo; repete-se de graça | Mostra pistas que ninguém tinha previsto |
| Ponto cego | Depende das colunas escolhidas | Cobre poucos alvos; depende de quem tentou |
| Erro típico | Chamar de achada uma pessoa que só é única | Chamar de segura uma base em que ninguém procurou bem |

::: debate Qual das duas decide?
Quem conta diz que tentar é anedota: seis pessoas em uma tarde não representam o mundo. Quem tenta diz que contar é teoria: ser único na planilha não dá nome a ninguém. O comitê europeu reconhece o segundo argumento. Um registro pode ser único e, ainda assim, não levar a ninguém, se nada do que há nele puder ser ligado a outra fonte [@edpb2026, p. 31].

O instituto britânico não escolhe. A orientação dele trata o teste com pessoas como ferramenta **secundária**, um retrato do risco com aqueles intrusos e aqueles dados, sempre ao lado da análise de únicos [@onsteste, seção 4]. A ordem prática que sai daí: conte primeiro, conserte o que a conta mostrar, e só então gaste o tempo de gente.
:::

## O que fica com as aulas vizinhas
Mascarar, tokenizar, o k-anonimato, a privacidade diferencial e o resumo criptográfico estão em [aula:protecao], com as provas. Contar pessoas diferentes sem saber quem são tem um caso em [aula:metricaspessoas]. O relatório de impacto em que esta avaliação entra é de [aula:lgpdregistro]. Apagar o que foi publicado por engano, quando dá, é assunto de [aula:titular]. Aqui ficam o desenho do teste, a leitura do resultado e a conversa com quem quer publicar na sexta.

# imagine
## A festa acerta nas pistas e engana sobre quem está olhando
A festa à fantasia mostra o essencial: a máscara cobre o rosto e deixa a risada, a bicicleta e a hora de ir embora. Três pistas banais resolvem. E ninguém fez nada de errado para juntá-las.

Ela engana em quatro pontos.

**Na festa, quem adivinha conhece a pessoa.** Parece uma fraqueza da comparação, e é a parte mais realista dela. Em um teste recente do instituto britânico de estatística, a maioria das alegações dizia respeito a família e amigos, e não a estranhos [@dentremont2026, p. 23]. O observador mais perigoso raramente é um gênio do outro lado do mundo. É alguém que sabe a que horas você sai.

**A festa acaba; a base fica.** Quem errou o palpite na festa vai para casa. Quem tem a cópia da base pode errar durante três anos e acertar no quarto, quando outra publicação trouxer a pista que faltava.

**Na festa, a pessoa responde.** "Você é a Ana?" Ela ri, e a dúvida acaba. Na base, ninguém confirma. Isso protege, porque deixa incerteza, e também fere: alguém pode ter certeza, estar errado, e agir. A pessoa apontada por engano sofre a mesma coisa que sofreria a certa.

**A festa tem trinta convidados.** Se três pessoas de bicicleta saíram às dez, a dúvida cresce com o número de convidados que você **não** viu. Em uma base que é só uma amostra da cidade, a pergunta deixa de ser "quantas aqui dentro?" e passa a ser "quantas lá fora?". A próxima seção faz essa conta, e ela costuma surpreender.

# preveja
## "Ninguém conseguiu, então está seguro"
Uma equipe soltou dez pessoas contra a base, e nenhuma achou ninguém. Quanto isso garante?

| Tentativas, todas sem sucesso | A chance de sucesso ainda pode ser de até |
|---|---|
| 5 | 45% |
| 10 | 26% |
| 30 | 9,5% |
| 100 | 3% |
| 300 | 1% |

A coluna da direita é o limite de 95% de confiança, $1 - 0{,}05^{1/n}$, e a prova está em [aula:verificarprov]. Com dez tentativas, um risco de uma em quatro ainda passaria despercebido.

E a tabela é otimista, porque supõe tentativas **independentes**. Dez pessoas da mesma equipe, com o mesmo treinamento e a mesma ideia de busca, valem quase uma. Se todas foram pelo nome da rua, ninguém testou o horário do ônibus. Para o resultado crescer com o número de pessoas, elas precisam ter **conhecimentos diferentes**: alguém do bairro, alguém que pedala, alguém que faz planilhas, alguém que nunca viu a base.

## "Tenho certeza de que é ela"
Peça a quem achou alguém que diga quanta certeza tem. O teste do censo britânico de 2011 fez isso com 18 voluntários, e a tabela merece ficar na parede [@tudor2014, p. 124].

| Certeza declarada | Alegações certas |
|---|---|
| 0 a 19% | 0% |
| 20 a 39% | 11% |
| 40 a 59% | 38% |
| 60 a 79% | 67% |
| **80 a 100%** | **47%** |

A certeza acompanha o acerto até certo ponto, e então despenca. Quem estava **absolutamente seguro** errou mais da metade das vezes. Parte do motivo é que os dados tinham sido embaralhados de propósito, e outra parte é humana: gente que esqueceu o que a própria família tinha respondido, ou que leu errado a tabela [@tudor2014, p. 122].

A pesquisa tem limites claros: 18 pessoas, quase todas do próprio instituto, poucas dezenas de alegações, e os autores omitiram contagens para não expor ninguém. Ainda assim, ela separa duas perguntas que se misturam sempre. "Alguém vai achar que achou?" e "alguém vai achar?" têm respostas diferentes, e as duas causam dano.

## "Precisaria de um diário de viagens"
É mais ou menos o que um órgão de transporte australiano escreveu antes de publicar 1,8 bilhão de registros de cartões: só alguém com conhecimento detalhado de quando e onde a pessoa viajou conseguiria, e seria muito difícil distinguir de outros cartões parecidos [@ovic2019, p. 33].

Três pesquisadores começaram pelos próprios cartões. Com **uma** hora de embarque, em horário de pico, um deles encontrou 48 cartões possíveis. Com **duas**, sobrou o seu [@culnane2019, p. 3]. O "diário" tinha duas linhas. O caso inteiro está na seção "Quebre de propósito".

O engano tem uma forma geral. Quem publica imagina que o observador precisa saber **muito**. O que conta é ele saber **algo raro**, e a combinação de duas coisas comuns já é rara.

## "Contagem não tem volta"
A parte curta terminou com uma tabela de contagens, e ela protege bem mais que as viagens. Aposte: se a tabela mostra 14 pessoas no Centro de manhã, 11 na Feira de manhã, esconde o grupo pequeno e informa "28 pessoas no total", o que dá para descobrir?

Quase tudo. A resposta está adiante, com um programa de vinte linhas que não usa nada além de soma.

## "O perigo é um especialista"
Um teste de 2026 com dados de busca na internet mediu o esforço. Uma equipe de seis pessoas, com programas de busca automática, gastou em média três horas por acerto confirmado [@dentremont2026, p. 24, 35]. O instituto britânico trabalha com uma régua parecida para "esforço razoável": algumas horas de alguém em início de carreira, com um computador comum de escritório [@onsteste, seção 3].

Três horas é uma noite de curiosidade. Quando alguém disser "quem teria esse trabalho?", como Raul disse, traduza o trabalho em horas e pergunte de novo.

# rodar
## Cada pista multiplica, e por isso duas quase bastam
Volte a Beto e às lembranças dele. Suponha uma base com $N$ pessoas. Para uma pista qualquer sobre Ana, cada outra pessoa tem chance $q$ de também combinar com ela.

::: teorema Quantos sobram depois de m pistas
Se as pistas são independentes e cada outra pessoa combina com cada uma com chance $q$, o número esperado de **outras** pessoas que combinam com as $m$ pistas é $(N-1)\,q^m$, e a chance de Ana ficar sozinha é $(1 - q^m)^{N-1}$.
:::

::: demonstracao
Uma pessoa fixa combina com as $m$ pistas com chance $q^m$, pela independência entre pistas. Somando sobre as $N-1$ outras, a esperança é $(N-1)q^m$. Ana fica sozinha quando nenhuma combina. Cada uma deixa de combinar com chance $1 - q^m$, e, como as pessoas são independentes, a chance de todas deixarem é $(1-q^m)^{N-1}$.
:::

Ponha os números de uma base inventada: 300 pessoas, 8 viagens cada uma, 6 lugares, 7 dias e 14 horas possíveis. São 588 combinações de dia, hora e lugar. A chance de outra pessoa ter uma dada combinação é cerca de 1,35%. Com uma pista sobram, em média, quatro outras pessoas. Com duas, 0,05. O salto é brutal porque a chance foi **multiplicada** por ela mesma.

Só que a hipótese de independência é falsa de um jeito importante. Gente tem rotina. Quem está na Praça às 7h de segunda costuma estar lá às 7h de terça. A parte curta avisou que a base sorteia ao acaso e que gente de verdade se repete. O programa compara as duas cidades.

```python rodar
import random

LUGARES, DIAS, HORAS = 6, 7, 14


def solta(sorte):
    return {
        (sorte.randrange(DIAS), sorte.randrange(HORAS), sorte.randrange(LUGARES)) for _ in range(8)
    }


def rotina(sorte):
    hora = sorte.choice([1, 1, 2, 2, 3, 11, 12, 12])
    lugar = sorte.choice([0, 0, 0, 1, 1, 2])
    fixas = {(dia, hora, lugar) for dia in range(5)}
    livres = {
        (sorte.randrange(DIAS), sorte.randrange(HORAS), sorte.randrange(LUGARES)) for _ in range(3)
    }
    return fixas | livres


def sozinhas(modo, pistas, pessoas=300):
    sorte = random.Random(5)
    base = [modo(sorte) for _ in range(pessoas)]
    total = 0
    for viagens in base:
        vistas = set(sorte.sample(sorted(viagens), pistas))
        total += sum(vistas <= outra for outra in base) == 1
    return total / pessoas


for nome, modo in (("ao acaso", solta), ("com rotina", rotina)):
    partes = [f"{sozinhas(modo, k):.0%}" for k in (1, 2, 3, 4)]
    print(f"{nome:11}", *partes)
```

```svg alt="Linhas com a porcentagem de pessoas que ficam sozinhas para 1, 2, 3 e 4 viagens conhecidas: ao acaso 2, 96, 100 e 100; com rotina 9, 60, 73 e 86" legenda="As duas linhas usam 300 pessoas inventadas. A azul sobe mais devagar porque colegas de horário se escondem uns aos outros, e começa mais alta porque quem tem horário raro já aparece com uma pista."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><path d="M50 230H384" fill="none" stroke="#475569" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M50 230V40" fill="none" stroke="#475569" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><text x="44" y="236" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="44" y="56" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><path d="M80 226L170 57L260 50L350 50" fill="none" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="80" cy="226" r="6" fill="#fb8b8b"/><circle cx="170" cy="57" r="6" fill="#fb8b8b"/><circle cx="260" cy="50" r="6" fill="#fb8b8b"/><circle cx="350" cy="50" r="6" fill="#fb8b8b"/><path d="M80 214L170 122L260 99L350 75" fill="none" stroke="#6aaeff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="80" cy="214" r="6" fill="#6aaeff"/><circle cx="170" cy="122" r="6" fill="#6aaeff"/><circle cx="260" cy="99" r="6" fill="#6aaeff"/><circle cx="350" cy="75" r="6" fill="#6aaeff"/><text x="196" y="144.0" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">60%</text><text x="260" y="126.6" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">73%</text><text x="350" y="103.19999999999999" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">86%</text><text x="162" y="47.19999999999999" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">96%</text><text x="110" y="222.8" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">9%</text><text x="80" y="254" font-size="16" fill="#e6edf3" text-anchor="middle">1</text><text x="170" y="254" font-size="16" fill="#e6edf3" text-anchor="middle">2</text><text x="260" y="254" font-size="16" fill="#e6edf3" text-anchor="middle">3</text><text x="350" y="254" font-size="16" fill="#e6edf3" text-anchor="middle">4</text><text x="215" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">viagens conhecidas</text><text x="50" y="22" font-size="15" fill="#fb8b8b" text-anchor="start">vermelho: ao acaso</text><text x="388" y="22" font-size="15" fill="#6aaeff" text-anchor="end">azul: com rotina</text></svg>
```

O resultado contraria uma intuição de cada lado.

**A rotina esconde, e esconde pouco.** Na cidade com hábitos, duas viagens isolam 60% das pessoas, e não 96%. Colegas que pegam a bicicleta na mesma hora e no mesmo lugar cobrem uns aos outros. A segunda pista diz pouco quando a primeira já a anunciava.

**A rotina expõe mais cedo quem é diferente.** Com uma pista só, a cidade com hábitos isola 9%, contra 2%. São as pessoas de horário raro, ou as viagens fora do costume. Quem trabalha à noite não tem colegas de horário atrás dos quais se esconder.

Isso muda o desenho do teste. Sortear alvos ao acaso mede a pessoa **comum**, que é a mais protegida. Inclua de propósito os horários raros, as estações pequenas e os cartões especiais, e relate os dois números separados. Um resultado médio bom pode esconder um grupo inteiro exposto.

Bases reais confirmam a ordem de grandeza, com escalas diferentes. Yves-Alexandre de Montjoye e colegas, com 15 meses de dados de telefonia de 1,5 milhão de pessoas, acharam 95% únicas com quatro pontos de lugar e hora [@demontjoye2013]. Apostolos Pyrgelis e colegas viram a mesma pista de cima, com dados de um país inteiro: quem se movia por mais lugares era mais fácil de achar. Os trajetos identificados passavam em média por 16,7 locais, contra 5,5 dos difíceis [@pyrgelis2018, p. 10].

## Achar um par não é achar a pessoa
Beto achou um registro que combina. Quanto vale isso, se a base tem **parte** da cidade?

```svg alt="Na base há uma pessoa com aquelas pistas; na cidade há cinco; a chance de o par estar certo é de uma em cinco" legenda="Ser única na amostra não é ser única na cidade. A pergunta que falta é quantas pessoas de fora da base têm as mesmas pistas."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="14" y="40" width="120" height="150" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="74" y="28" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">na base</text><circle cx="74" cy="90" r="10" fill="#facc15" opacity="1"/><path d="M58 124q16 -34 32 0z" fill="#facc15" opacity="1"/><text x="74" y="160" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">uma só</text><rect x="200" y="40" width="186" height="150" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="293" y="28" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">na cidade</text><circle cx="236" cy="72" r="10" fill="#facc15" opacity="1"/><path d="M220 106q16 -34 32 0z" fill="#facc15" opacity="1"/><circle cx="293" cy="72" r="10" fill="#facc15" opacity="1"/><path d="M277 106q16 -34 32 0z" fill="#facc15" opacity="1"/><circle cx="350" cy="72" r="10" fill="#facc15" opacity="1"/><path d="M334 106q16 -34 32 0z" fill="#facc15" opacity="1"/><circle cx="264" cy="132" r="10" fill="#facc15" opacity="1"/><path d="M248 166q16 -34 32 0z" fill="#facc15" opacity="1"/><circle cx="322" cy="132" r="10" fill="#facc15" opacity="1"/><path d="M306 166q16 -34 32 0z" fill="#facc15" opacity="1"/><path d="M136 112H188" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M198 112l-11 -7v14z" fill="#facc15"/><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="2s" repeatCount="indefinite" path="M136 112H190"/></circle><text x="200" y="222" font-size="16" fill="#e6edf3" text-anchor="middle">cinco com as mesmas pistas</text><text x="200" y="246" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">1 chance em 5 de acertar</text></svg>
```

Se a base traz 10% das pessoas, as pistas de Ana podem combinar com outra que está na amostra, enquanto Ana ficou de fora. Chris Skinner e Mark Elliot propuseram medir o risco assim: dado que o registro é único na amostra e combina com alguém da população, qual a **chance de o par estar certo**? E mostraram que ela pode ser estimada só com a amostra, sem conhecer a cidade [@skinner2002]. Lemos o resumo; a prova abaixo é da aula, para o caso mais simples.

::: teorema A chance de um par único estar certo
Cada pessoa entra na base com chance $\pi$, de modo independente. Seja $n_1$ o número de combinações que aparecem uma vez na base, e $n_2$ o das que aparecem duas. Então
$$ \theta = \frac{\pi\,n_1}{\pi\,n_1 + 2(1-\pi)\,n_2} $$
estima a razão entre os pares únicos certos e todos os pares possíveis com uma combinação única na base.
:::

::: demonstracao
Chame de $F$ quantas pessoas da cidade têm certa combinação, e de $f$ quantas delas estão na base. Se $f = 1$, uma das $F$ pessoas é a do registro e as outras $F-1$ são sósias. Os pares possíveis somam $F$, e só um está certo. O número de pares certos é $n_1$. O de errados é a soma de $F-1$ sobre as combinações com $f = 1$.

Falta estimar essa soma, porque ninguém vê $F$. Com $F$ fixo, $\Pr[f=1] = F\pi(1-\pi)^{F-1}$ e $\Pr[f=2] = \frac{F(F-1)}{2}\pi^2(1-\pi)^{F-2}$. Multiplicando a primeira por $F-1$ e comparando com a segunda,
$$ (F-1)\Pr[f=1] = \frac{2(1-\pi)}{\pi}\Pr[f=2] $$
Somando sobre todas as combinações, a esperança da soma procurada é $\frac{2(1-\pi)}{\pi}$ vezes a esperança de $n_2$. Trocando esperanças pelos valores observados, a fração de certos é $n_1 / \left(n_1 + \frac{2(1-\pi)}{\pi}n_2\right)$. Multiplicar por $\pi$ em cima e embaixo dá a fórmula.
:::

O programa cria uma cidade de 6 mil pessoas, esconde a resposta e confere a conta.

```python rodar
import random
from collections import Counter


def cidade(sorte, pessoas, combinacoes):
    pesos = [1 / (i + 1) for i in range(combinacoes)]
    return sorte.choices(range(combinacoes), pesos, k=pessoas)


def mede(fatia, pessoas=6000, combinacoes=3000):
    sorte = random.Random(3)
    todos = cidade(sorte, pessoas, combinacoes)
    amostra = [c for c in todos if sorte.random() < fatia]
    na_cidade, na_base = Counter(todos), Counter(amostra)
    um = [c for c, n in na_base.items() if n == 1]
    dois = sum(n == 2 for n in na_base.values())
    real = len(um) / sum(na_cidade[c] for c in um)
    conta = fatia * len(um) / (fatia * len(um) + 2 * (1 - fatia) * dois)
    return len(um), dois, real, conta


for fatia in (0.1, 0.5, 0.9):
    um, dois, real, conta = mede(fatia)
    print(
        f"base com {fatia:.0%}: {um} únicas, {dois} pares; certo {real:.0%}, pela conta {conta:.0%}"
    )
```

Com 10% da cidade na base, só **um em cada quatro** pares únicos está certo, embora cada um deles pareça uma descoberta. Com 90%, nove em dez. A fórmula chegou perto sem ver a cidade.

Três leituras saem daí. A amostra **protege**, e dá para dizer quanto. A proteção é da média: quem tem uma característica conhecida como única na cidade inteira não ganha nada com a amostra. E a proteção desaparece se alguém souber que Ana **está** na base, porque então as sósias de fora não contam mais. É por isso que a volta à presença, a terceira da lista, vale tanto para quem ataca.

::: limite O que a conta não vê
Ela supõe sorteio independente e pistas sem erro. Um anúncio do tipo "só usamos 10% dos clientes" costuma falhar na primeira hipótese: a amostra é de quem usa o aplicativo, e isso já é uma pista. No censo e em pesquisas, erros de preenchimento atrapalham quem ataca. Walter Müller e colegas mediram esse efeito com dados alemães e concluíram que o risco real era menor do que se supunha, por causa da imprecisão natural das respostas [@muller1995]. Lemos o resumo. É pesquisa de 1995, antes da internet como a conhecemos.
:::

## Quantos alvos, e quantas pessoas tentando
Duas contas curtas ajudam a decidir o tamanho do teste.

**Os alvos.** Suponha que 5% das pessoas estejam expostas, e que quem ataca sempre consegue quando o alvo é uma delas. Sorteando 20 alvos, a chance de cair ao menos um exposto é $1 - 0{,}95^{20}$, ou 64%. Se os expostos são 1%, desce para 18%. Um teste com 20 alvos ao acaso passa, quatro vezes em cinco, por cima de um problema que atinge uma pessoa em cem. Em uma base de 40 mil, são 400 pessoas. Por isso a escolha de alvos raros não é trapaça contra a base. É o único jeito barato de olhar onde o problema costuma estar.

**Quem tenta, depois.** O seu teste tem três atacantes por uma tarde. A internet tem muitos, por anos. Se cada tentativa séria tem chance $s$ de dar certo, a chance de alguma dar certo em $n$ tentativas independentes é $1 - (1-s)^n$. Com $s$ de 2%, 50 tentativas já passam de 63%, e 200, de 98%. O estudo de 2026 fez conta parecida com o seu próprio resultado: no cenário principal, seriam precisas mais de 25 equipes independentes para o risco passar da régua; nos cenários que os autores consideram mais realistas, 6 a 8 [@dentremont2026, p. 37-38].

A segunda conta é a melhor razão para separar publicação aberta de acesso controlado. Em uma sala com vinte pesquisadoras cadastradas, você sabe quem é $n$. Na internet, ele só cresce.

## A célula escondida volta por subtração
A tabela da parte curta esconde o Centro à noite. Agora Íris acrescenta, na apresentação, uma linha inocente: "28 pessoas pedalaram no dia". O programa lista todas as tabelas compatíveis com o que foi publicado.

```python rodar
from itertools import product

PUBLICADO = {"Centro manhã": 14, "Feira manhã": 11}


def possiveis(total):
    achadas = []
    for noite_c, noite_f in product(range(10), repeat=2):
        soma = sum(PUBLICADO.values()) + noite_c + noite_f
        if total is None or soma == total:
            achadas.append((noite_c, noite_f))
    return achadas


for nome, total in (("sem total", None), ("total 28", 28)):
    valores = possiveis(total)
    centro = sorted({c for c, _ in valores})
    print(nome, "|", len(valores), "tabelas | Centro à noite:", centro[0], "a", centro[-1])
feira_vazia = [v for v in possiveis(28) if v[1] == 0]
print("Feira fecha à noite | Centro à noite:", feira_vazia[0][0])
```

```svg alt="Tabela com Centro de manhã 14, Centro à noite escondido, Feira de manhã 11, Feira à noite zero e total 28; a subtração devolve 3" legenda="A célula escondida volta por subtração. Ou o total sai, ou uma segunda célula também precisa ser escondida."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="76" y="34" font-size="16" fill="#a9b7c6" text-anchor="middle"></text><text x="186" y="34" font-size="16" fill="#a9b7c6" text-anchor="middle">manhã</text><text x="296" y="34" font-size="16" fill="#a9b7c6" text-anchor="middle">noite</text><text x="76" y="81" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Centro</text><rect x="134" y="48" width="104" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="186" y="80" font-size="19" fill="#6aaeff" text-anchor="middle" font-weight="700">14</text><rect x="244" y="48" width="104" height="50" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="296" y="80" font-size="19" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="76" y="143" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Feira</text><rect x="134" y="110" width="104" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="186" y="142" font-size="19" fill="#6aaeff" text-anchor="middle" font-weight="700">11</text><rect x="244" y="110" width="104" height="50" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="296" y="142" font-size="19" fill="#a9b7c6" text-anchor="middle" font-weight="700">0</text><rect x="134" y="180" width="214" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="241" y="209" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">total publicado: 28</text><text x="200" y="254" font-size="19" fill="#fb8b8b" text-anchor="middle" font-weight="700">28 − 14 − 11 − 0 = 3</text><path d="M348 203C392 203 392 73 362 73" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M352 73l11 -7v14z" fill="#fb8b8b"/><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="2.4s" repeatCount="indefinite" path="M348 203C392 203 392 73 362 73"/></circle></svg>
```

Sem o total, há cem possibilidades, e o Centro à noite pode ser qualquer coisa de zero a nove. Com o total, sobram quatro. E quem mora na cidade sabe que a Feira fecha às 18h. Essa pessoa não precisa de programa: são **três**.

::: teorema Uma lacuna só não esconde nada
Se uma tabela publica o total de uma linha e todas as suas células menos uma, a célula escondida é determinada. Para que reste dúvida, cada linha e cada coluna com total publicado precisa ter zero ou pelo menos duas células escondidas.
:::

::: demonstracao
A célula que falta é o total menos a soma das publicadas, e há um só número com essa propriedade. Se uma linha com total publicado tem exatamente uma célula escondida, ela é revelada por essa conta, o que prova que a condição é necessária.
:::

A condição é necessária, e não suficiente. Três células escondidas em posições infelizes ainda podem ser resolvidas juntando linhas e colunas, como um passatempo de números. E o que está publicado **em outro lugar** também conta como total. Oliver Duke-Williams e Philip Rees estudaram o caso de duas divisões do mesmo território: quem publica por dois recortes parecidos permite subtrair um do outro e obter números de áreas minúsculas. Com áreas grandes, a prática se mostrou segura nos experimentos deles [@dukewilliams1998]. Lemos o resumo.

Para o teste de volta, isso vira uma tarefa com nome: **a pessoa que ataca recebe tudo o que já foi publicado antes**, e não só o arquivo novo. A apresentação da sexta, a notícia no site e a tabela do ano passado entram no pacote.

# linhas
## O protocolo cabe em uma folha, escrita antes do ataque
Um teste de volta vale pelo que foi combinado **antes** de alguém abrir a base. Estas nove linhas são da aula, montadas a partir da orientação britânica [@onsteste], do estudo da ANPD [@anpdestudo2024] e do teste de 2026 [@dentremont2026].

| Linha | O que escrever | Exemplo de Vila Aurora |
|---|---|---|
| 1. O arquivo | Qual versão exata, com selo e data | A tabela final, depois da última limpeza |
| 2. Para quem | Quem vai receber | Qualquer pessoa, pela internet |
| 3. Quem tenta | Perfis, e o que cada um já sabe | Colega; vizinha; analista sem laço com ninguém |
| 4. A volta | Identidade, atributo ou presença | As três, relatadas separadas |
| 5. Os alvos | Sorteados **e** escolhidos entre os raros | 20 ao acaso, 10 de horário noturno |
| 6. O tempo | Horas por pessoa, e o que pode usar | 4 horas, internet, publicações anteriores |
| 7. O acerto | O que conta, e quem confere | Raul confere; quem atacou não fica sabendo |
| 8. A régua | O número que reprova, com o motivo | Um acerto confirmado entre os raros reprova |
| 9. A validade | O que obriga a repetir | Nova base, novo recorte, ou 12 meses |

```svg alt="Ciclo de quatro caixas: régua escrita antes de olhar, ataque com relógio, conferência por outra pessoa e decisão assinada; a volta à régua acontece quando sai uma base nova" legenda="A ordem importa mais que a técnica. A régua escrita depois do ataque se ajusta ao resultado. A seta tracejada é a parte que quase ninguém agenda."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="20" y="30" width="160" height="70" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="100" y="60" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">1. régua</text><text x="100" y="84" font-size="15" fill="#a9b7c6" text-anchor="middle">antes de olhar</text><rect x="220" y="30" width="160" height="70" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="300" y="60" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">2. ataque</text><text x="300" y="84" font-size="15" fill="#a9b7c6" text-anchor="middle">com relógio</text><rect x="220" y="160" width="160" height="70" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="300" y="190" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">3. conferência</text><text x="300" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">outra pessoa</text><rect x="20" y="160" width="160" height="70" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100" y="190" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">4. decisão</text><text x="100" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">assinada</text><path d="M180 65H208" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M218 65l-11 -7v14z" fill="#a9b7c6"/><path d="M300 100V148" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M300 158l-7 -11h14z" fill="#a9b7c6"/><path d="M220 195H192" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M182 195l11 -7v14z" fill="#a9b7c6"/><path d="M100 160V112" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 7"/><path d="M100 102l-7 11h14z" fill="#a9b7c6"/><text x="200" y="256" font-size="16" fill="#e6edf3" text-anchor="middle">saiu outra base? volte ao 1</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M182 65H214"/></circle><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="2s" repeatCount="indefinite" path="M300 102V152"/></circle><circle class="pulso" r="6" fill="#6aaeff"><animateMotion dur="2s" repeatCount="indefinite" path="M218 195H186"/></circle></svg>
```

A linha 1 parece burocracia e já derrubou base de gente competente: o arquivo testado na terça não era o que saiu na quinta. A história está em [aula:protecao]. A linha 8 é a que mais se deixa para depois, e escolher a régua com o resultado na mão é escolher o resultado.

## A régua não vem pronta
No Brasil, a autoridade não fixou número. O estudo preliminar deixa a quem trata o dado a tarefa de definir o risco aceitável, lembra que dado sensível ou financeiro pede limite mais baixo e propõe medir e comparar [@anpdestudo2024, p. 19]. Traz um exemplo com risco aceitável de 0,35 e risco medido de 0,31 [@anpdestudo2024, p. 48]. É ilustração de método. Usar 0,35 como limite "da ANPD" seria um erro. A ação sobre o tema seguia em andamento na agenda de 28 de dezembro de 2026 [@agenda2026].

O teste europeu de 2026 chegou a uma régua de 0,47% partindo de precedentes e de suposições sobre os controles de quem recebe os dados [@dentremont2026, p. 31]. Mudando uma suposição, ela descia para 0,32%, e em outro cenário, para perto de 0,1%, praticamente empatada com o resultado [@dentremont2026, p. 31, 38]. O número tem casas decimais e depende de escolhas. Isso não o torna inútil. Obriga a publicar as escolhas junto.

Para uma cidade ou uma empresa média, a aula sugere uma régua em palavras, com três perguntas:

1. **Quantas pessoas** aceitamos expor? Se são pessoas de verdade, "0,1%" de 40 mil são 40 vizinhos.
2. **Qual é o pior caso** para uma delas? Para quem foge de alguém, uma já é demais.
3. **Quem assina** embaixo da resposta às duas primeiras?

## Quem tenta, e o que recebe
A orientação do instituto britânico descreve dois formatos. No **interno**, poucas pessoas voluntárias, que conhecem dados desse tipo, passam cerca de meio dia tentando. No **externo**, uma organização experiente recebe uma lista de pessoas que estão na base e tenta achar os registros. Nos dois, cada alegação leva um grau de certeza [@onsteste, seção 3].

O segundo formato simula o que os especialistas chamam de **conhecimento de resposta**: quem ataca já sabe que a pessoa está lá. É mais duro e mais realista para colegas e parentes. A conta da seção anterior mostra por quê: some a proteção da amostra.

Quatro cuidados separam um teste de um vazamento [@onsteste, seção 6].

- **Quem ataca não fica sabendo o que acertou.** Se soubesse, o teste ensinaria identidades.
- **Quem confere não é quem ataca.** E ninguém procura pela pessoa que vai conferir.
- **A base não sai da sala.** Computador com os dados sem internet; a busca, em outra máquina.
- **Há um termo assinado, e as anotações são destruídas** quando deixam de servir.

Um comitê de ética foi além, no teste de 2026: proibiu tentar achar amigos e parentes, e a equipe só recebeu números agregados sobre os próprios acertos [@dentremont2026, p. 23-24]. A proibição protege as pessoas e **enfraquece o teste**, porque retira o observador mais provável. Os autores dizem isso. Faça o mesmo: escreva o que o seu cuidado deixou de medir.

## Três números, e não um
O resultado de um teste costuma ser contado com uma palavra: "acharam" ou "não acharam". Peça três números.

| Medida | Pergunta | Quem se interessa |
|---|---|---|
| **Alcance** | De cada 100 alvos, quantos foram achados de verdade? | Quem decide publicar |
| **Precisão** | De cada 100 alegações, quantas estavam certas? | Quem pode ser apontado por engano |
| **Esforço** | Quantas horas por acerto? | Quem avalia o "razoável" da lei |

O teste de 2026 mostra por que os três são necessários. A equipe mirou 98.501 pessoas em seis países. Enviou 1.972 suspeitas para conferência, e 93 estavam certas. O alcance foi de 0,094%. A precisão, de 4,7%. O esforço, de três horas por acerto [@dentremont2026, p. 34-35].

O primeiro número tranquiliza. O segundo tem duas leituras, e as duas valem. Para quem ataca, 95 erros em 100 tornam a base pouco útil. Para quem está na base, são vinte pessoas apontadas errado para cada pessoa achada, e quem aponta não sabe distinguir. O terceiro acaba com a conversa de que "ninguém teria esse trabalho".

Compare sempre com um **palpite sem a base**. A diferença entre os dois acertos é o que a publicação entregou.

::: exemplo O ganho sobre o palpite
Noemi, voluntária, afirma o bairro onde moram 40 pessoas, usando a base. Acerta 30, ou 75%. Raul pergunta quantas ela acertaria **sem** a base, dizendo sempre o bairro mais populoso. Faz a conta: 28, ou 70%. O ganho é de 5 pontos, e não de 75. Se, entre as 10 pessoas que vivem nos bairros pequenos, ela acertou 7 com a base e nenhuma sem ela, o ganho ali é de 70 pontos. A média escondia o grupo que mais importa. Números inventados.
:::

## Traduza o "razoável" em horas e em dinheiro
A lei pede fatores objetivos, como custo e tempo [@lgpd, art. 12, § 1º]. O teste os produz de graça, se alguém ligar o relógio.

Pegue o esforço por acerto e ponha preço. No estudo de 2026, três horas a um custo médio europeu de trabalho dão cerca de 106 euros por acerto, sem contar o gasto com as ferramentas de inteligência artificial [@dentremont2026, p. 35]. Em seguida, pergunte **a quem isso pareceria caro**.

| Quem | Quanto vale achar uma pessoa | Três horas são muito? |
|---|---|---|
| Alguém que cobra dívidas em massa | Pouco por pessoa | Sim, a menos que automatize |
| Um jornal com um nome em mente | Bastante | Não |
| Quem quer localizar uma ex-companheira | Tudo | Nem um pouco |

A terceira linha não aparece em nenhuma planilha de custo, e é a que mais fere. O órgão de informação australiano listou esse caso entre os riscos dos cartões de transporte: cônjuges, disputas de guarda, perseguição [@ovic2019, p. 24]. O esforço razoável não é o de uma pessoa média. É o de alguém com aquele motivo.

Há um cuidado de honestidade na direção oposta. O relógio do teste começa quando a pessoa senta. O de quem ataca de verdade inclui descobrir que a base existe, baixar e entender. Anote o que você deu pronto.

## Antes de testar, corte a pergunta
A decisão mais eficaz da parte curta não foi técnica. Foi Íris voltando à pergunta: "quantas pessoas, em que bairro e em que turno". Vale uma pequena disciplina antes do ataque, que evita testar o que nem deveria existir.

1. Escreva a pergunta que a publicação responde, em uma linha.
2. Para cada coluna, diga que parte da pergunta ela responde. Coluna sem resposta sai.
3. Para cada nível de detalhe, pergunte se a decisão mudaria com um nível a menos. Turno em vez de hora; bairro em vez de rua; mês em vez de dia.
4. Só o que sobrou vai para o teste.

O passo 3 tem uma medida curiosa, que os pesquisadores australianos tiraram dos cartões de transporte. Com hora exata e lugar, um único embarque deixava quase 80% dos cartões sozinhos, na semana analisada. Cortando para o minuto, dois embarques com lugar ainda isolavam muita gente [@culnane2019, p. 7]. Tirar os segundos parecia um corte grande e quase não mexeu no resultado. **Meça o corte; não confie no tamanho dele.**

A tese de Ekler Paulino de Mattos, na UFMG, trata do problema inverso, o de saber se o dado ainda serve depois do corte. Ele estudou dados abertos de mobilidade em cidades e observou que muitos mecanismos de proteção são fixos ou mal calibrados, e não acompanham como a cidade se move. Propõe escolher a proteção conforme o uso pretendido, e avaliar a qualidade do resultado [@mattos2024, p. 8]. Lemos o resumo e trechos. É a versão técnica da frase de Íris: primeiro a pergunta, depois a proteção.

## A folha de Vila Aurora, preenchida
::: exemplo Resultado do teste de volta, 9 de dezembro de 2026
**Arquivo:** tabela de contagens por bairro e turno, versão 3, com o total do dia. **Para quem:** internet. **Quem tentou:** três pessoas, quatro horas cada: uma que pedala, uma da biblioteca, uma analista. **Receberam também:** a apresentação da semana e a tabela de 2025.
**Conta prévia:** 1 célula escondida em linha com total. Já reprovada na conta; seguimos para aprender.
**Alegações:** 4. **Certas:** 1, por subtração, com 90% de certeza declarada. **Erradas:** 3, com 60%, 80% e 85%. **Tempo até o acerto:** 40 minutos.
**Régua escrita em 2 de dezembro:** um acerto confirmado entre os grupos pequenos reprova. **Resultado:** reprovada.
**Mudança:** sai o total do dia; entra a nota "o Centro à noite teve menos de 10 pessoas". **Novo teste:** com duas pessoas que não participaram deste.
**O que não medimos:** cruzamento com o aplicativo de treino, em que muita gente publica o trajeto. **Validade:** até sair nova tabela, ou dezembro de 2027. **Assinam:** Raul e Íris. Tudo inventado.
:::

A linha mais valiosa é a penúltima. Um teste que lista o que não mediu pode ser melhorado por outra pessoa. Um que diz "aprovado" só pode ser repetido ou desmentido.

# quebre
## O apelido de Raul tem quinze milhões de parentes
A parte curta mostrou um resumo criptográfico que se desfazia testando dez mil matrículas. O erro por baixo era tratar o **código** como o lugar do risco. No caso a seguir, ninguém precisou quebrar código nenhum.

Em julho de 2018, o órgão de transporte público de um estado australiano entregou, para uma competição de programação, três anos de embarques e desembarques: 1,8 bilhão de registros de 15,1 milhões de cartões [@ovic2019, p. 7]. O número do cartão tinha sido trocado por outro. O aviso aos participantes dizia que não havia termo de sigilo e que podiam fazer o que quisessem com os dados [@ovic2019, p. 13].

Três pesquisadores da Universidade de Melbourne fizeram o teste que o órgão não tinha feito. Foi em três passos, e cada um serve de roteiro [@culnane2019, p. 3-5].

1. **Acharam a si mesmos.** Tinham cartões registrados, com o histórico na internet. Dois horários isolaram cada um.
2. **Acharam um colega.** Partiram do próprio registro, olharam quem embarcou no mesmo lugar e no mesmo instante, e usaram o que sabiam do trabalho e da casa dele. Uma única viagem juntos foi suficiente.
3. **Acharam alguém pelo que publicava.** Um parlamentar comentava viagens em rede social. O tipo de cartão, reservado a parlamentares, deixava dois candidatos em uma estação. As mensagens confirmaram qual. Ele autorizou o uso do caso no relatório.

O segundo passo é o que mais ensina. **Quem se acha na base ganha uma alavanca para achar os outros.** A pergunta "alguém consegue se encontrar aqui?" é o teste mais barato que existe, leva uma tarde e quase nunca é feito.

Um instituto de pesquisa contratado pelo órgão de informação chegou por outro caminho ao mesmo lugar. Sabendo dois eventos de um mesmo dia, com a estação e a hora arredondada para dez minutos, 61% das combinações eram únicas. Nas cinco estações mais cheias do centro, 9,8% [@ovic2019, p. 22]. Repare na diferença entre os dois números: é a cidade com rotina do nosso programa. A multidão protege quem está na multidão.

### Por que o órgão não viu
Não faltou papel. Houve avaliação de impacto, aprovada por quem respondia pelos dados e por quem dirigia a tecnologia [@ovic2019, p. 12]. Ela partia da conclusão de que nada ali era pessoal, e a parte sobre reidentificação foi dispensada em poucas linhas [@ovic2019, p. 33-34]. Não houve ajuda externa, nem procedimento escrito para esse tipo de tratamento [@ovic2019, p. 36].

O órgão discordou, e a posição dele merece ser contada: sem a ligação entre cartão e titular, que ficou guardada, não haveria como identificar ninguém, e por isso nenhuma informação pessoal teria saído [@ovic2019, p. 21]. É um argumento coerente para uma definição de "identificar" que só aceita o caminho do cadastro. O teste mostrou outros três caminhos. A lei daqui fala em associação **direta ou indireta** [@lgpd, art. 5º, XI], e aponta para o mesmo lado.

::: limite O que o caso não prova
Os pesquisadores acharam poucas pessoas, e tinham vantagens: histórico próprio, um colega de viagem, um cartão raro. O estudo não diz quantos passageiros seriam achados por um estranho qualquer. A unicidade que mediram é de uma semana. Diz que o caminho existe, é curto e não pede invasão.
:::

## Sete acertos em quarenta e três
O mesmo grupo de Melbourne tinha testado, dois anos antes, uma base pública de contas de saúde com 10% da população. A identificação das pessoas estava cifrada, e as datas tinham sido mexidas em até duas semanas. A equipe montou 43 perguntas a partir do que a imprensa publicava sobre a vida de gente conhecida, como datas de nascimento de filhos ou de cirurgias. Sete devolveram um registro único [@culnane2017, p. 10].

Leia o que os autores fizeram com esse número. Sete em 43 dão uns 17%. Se a base tem 10% das pessoas, era de esperar achar perto de quatro **que realmente estivessem lá**. O excesso pode ser sorte, ou pode ser sósia. Eles escrevem as duas possibilidades e só então discutem em quais acertos confiar [@culnane2017, p. 10]. É o teorema do par único, feito de cabeça, por quem tinha todo o interesse em dizer "achamos sete".

O caso também mede a proteção que parecia forte. Dobrar o tamanho do embaralhamento das datas ainda deixava 30 mil mulheres únicas pelas datas de parto. Com três meses de embaralhamento, que já estragaria muita pesquisa, sobravam mais de 9 mil [@culnane2017, p. 9]. Mexer nas datas foi caro para quem estuda e barato para quem ataca.

No Brasil, a medida mais completa que encontramos seguiu o caminho da conta, e não o da tentativa: uma equipe da UFMG calculou, a convite do próprio instituto, quantos estudantes ficavam únicos no censo da educação. Os números estão em [aula:protecao], e o que aconteceu com as bases depois, em [aula:podados].

## O dado agregado também tem volta
A saída da parte curta foi publicar contagens. É a decisão certa para Vila Aurora, e convém saber até onde ela vai.

Em 2017, Fengli Xu e colegas anunciaram que, só com contagens de pessoas por antena e por hora, sem nenhum registro individual, recuperavam trajetos com precisão de 73% a 91% [@xu2017, p. 1]. O raciocínio é elegante. À noite quase ninguém se move, então as contagens seguidas se encaixam. De dia, as pessoas repetem o caminho de ontem. Juntando os encaixes, saem linhas individuais.

O resultado assustou e foi muito citado. Sete anos depois, Nicholas D'Silva e colegas foram repetir. O artigo original não dava detalhes suficientes, e as bases eram comerciais e fechadas. Eles reconstruíram o ataque do zero, em duas bases abertas, e chegaram a no máximo 54% em uma e 32% na outra, **já com melhorias** próprias [@dsilva2024, p. 8]. Concluíram que o vazamento existe e que os números originais eram exagerados e dependiam de suposições fortes sobre os dados.

Guarde as duas metades. Contagem não é escudo perfeito, e a manchete de 91% não se sustentou onde foi possível conferir. Repare também no que faltava ao ataque: ele devolve trajetos **sem nome**. Falta o passo seguinte, que é o de Beto.

Há uma volta mais modesta e mais firme, a da presença. Apostolos Pyrgelis e colegas mostraram que dá para decidir se uma pessoa **está** em um conjunto de contagens, com acerto que depende do que o atacante sabe, do tamanho do grupo e do período. A regularidade das pessoas ajuda o ataque [@pyrgelis2017, p. 1-2]. Vincent Guan e colegas dispensaram boa parte do conhecimento prévio e, com grupos de mil pessoas e contagens sem proteção, chegaram a separar quase perfeitamente quem estava de quem não estava [@guan2024, p. 2].

Isso importa em Vila Aurora? Se a tabela é "todas as bicicletas da cidade", saber que Ana está nela não diz nada. Se é "bicicletas do programa para quem perdeu o emprego", diz tudo. **O nome do conjunto também é um dado.**

## O teste sem grupo de comparação
O instituto do censo dos Estados Unidos fez contra si mesmo o teste de volta mais discutido que encontramos. Com as tabelas do censo de 2010, reconstruiu registros individuais, cruzou com bases comerciais e conferiu com as respostas verdadeiras. Concluiu que a proteção antiga tinha falhado e adotou a privacidade diferencial em 2020 [@abowd2025, p. 2].

Então começou a briga.

**Paul Francis** repetiu o tipo de inferência contra a versão **nova**, protegida, com um método quase ridículo: supor que cada pessoa tem a mesma raça e etnia da maioria do seu quarteirão. Acertou com 75% de precisão para 98% das pessoas, melhor que o ataque original, sabendo menos [@francis2022, p. 1]. Para ele, o ponto não é que a nova proteção seja ruim. É que o critério do instituto chamava de violação algo que a estatística existe para permitir.

**Krishnamurty Muralidhar** atacou por outro lado: há uma infinidade de reconstruções compatíveis com as tabelas, e cada uma daria identidades diferentes. Sem mostrar que a escolhida é a única, a alegação cai [@muralidhar2022, p. 1].

**O instituto respondeu** com a comparação que faltava. O que interessa são as pessoas **diferentes da maioria** do quarteirão, para quem o palpite erra sempre. Entre elas, em quarteirões reconstruídos com exatidão, o ataque inferiu a resposta certa de 3,4 milhões de pessoas com 95% de acerto [@abowd2025, p. 1]. E tratou o risco como a distância entre a precisão do ataque e a de um palpite bem especificado [@abowd2025, p. 17].

::: debate Quem ganhou?
Os críticos ganharam o método: depois deles, um teste que não diz quanto acertaria um palpite não convence. O instituto ganhou a pergunta: olhar a média era olhar para quem não corria risco. Nenhum dos dois lados precisou estar errado para o outro ter razão. A leitura é da aula, e a discussão sobre os custos da nova proteção para pesquisa e política continua fora destas linhas.
:::

Para a sua folha, a briga vira duas linhas obrigatórias: o acerto do **palpite** e o acerto **entre os diferentes**.

## "Foi aprovado" com quem pagou na sala
O teste de 2026 com dados de busca é o mais bem descrito que encontramos. Leia também o parágrafo que quase ninguém lê. A empresa dona dos dados **pagou o estudo**, forneceu o ambiente e conferiu os acertos; segundo os autores, não participou do desenho nem dos ataques [@dentremont2026, p. 24]. Outros testes citados ali, feitos pela própria empresa, com 10 a 15 especialistas e dois meses, identificaram pessoas em menos de duas horas [@dentremont2026, p. 10]. A Comissão Europeia contestou a representatividade desses últimos.

A empresa tinha interesse nos dois resultados? Ela é obrigada a **entregar** aqueles dados a concorrentes. Um teste que mostrasse risco alto serviria a ela. O estudo pago por ela mostrou risco baixo. Isso conta a favor da independência da equipe, e não encerra o assunto. O ponto para a sua folha é o hábito: quem pagou, quem conferiu e a quem cada resultado ajudaria.

O mesmo estudo traz a limitação que mais importa. Tentar com amigos e parentes foi proibido. O risco medido é o de **estranhos**.

## "Uma só não conta"
A cena é fictícia, como toda a Vila Aurora.

Quarta-feira, 9 de dezembro, 16h20. Noemi, que trabalha na biblioteca e aceitou ser uma das atacantes, volta em quarenta minutos com um papel dobrado. Não escreveu o nome. Escreveu: "Centro, à noite: 3. Sei quem é uma delas, e agora sei que ela saiu na terça".

A apresentação é na sexta. O auditório está reservado, e a imprensa, avisada.

*Raul:* "Você conhece a pessoa. Isso não é teste, é coincidência. Um estranho nunca acharia."

*Amauri, secretário:* "São três em vinte e oito. Uma só não conta. Preciso que alguém assine que é anônimo, para eu poder mostrar. Raul, foi você que fez. Assina?"

O que está em jogo para cada um?

**Raul** montou a tabela depois de já ter errado uma vez, com a base de códigos. Aprendeu, mudou, trabalhou no fim de semana. O papel de Noemi diz a ele que errou de novo, na frente do chefe. A objeção dele tem um pedaço técnico verdadeiro, já que conhecer a pessoa ajuda, e um pedaço que é cansaço.

**Amauri** prometeu ciclovias em dois bairros e precisa do mapa para defender a verba na semana seguinte. Se a apresentação cair, quem perde são pessoas que pedalam no escuro. Ele não está sendo cínico. Está comparando um risco que não enxerga com uma obra que enxerga.

**Íris** sabe que a obra depende justamente do número da noite. **Noemi** é a mais nova na casa, não é da área, e está pensando se devia ter ficado calada. A **mulher do Centro**, que saiu na terça à noite, não está na sala e ninguém vai mencioná-la, a menos que alguém decida fazê-lo.

Raul olha para o papel por um tempo comprido. O que ele diz decide o que a próxima voluntária fará.

*"Noemi, obrigado. Era isso que a gente te pediu."* Para Amauri: *"Eu não posso assinar 'anônimo'. Eu escrevi na semana passada que um acerto em grupo pequeno reprovava. Se eu mudar a régua hoje, ela não era régua. O que eu posso é trazer amanhã às 10h uma versão que o senhor consegue mostrar. E assino o que ela é."*

Havia outras saídas. **Assinar** salvava a sexta e punha o nome de Raul embaixo de uma frase que ele sabia falsa. **Cancelar** protegia a mulher do Centro e atrasava a verba, com um custo que cairia em outras pessoas da noite. A saída escolhida tira o total do dia, junta os dois turnos nos bairros pequenos e troca o número da noite por uma frase: "houve uso noturno no Centro, com menos de 10 pessoas". Amauri perde o número de que mais gostava. Íris perde a precisão. O argumento das ciclovias passa a depender de uma contagem nova, em janeiro, por mais noites, para que o grupo cresça.

Não ficou bom para todo mundo. A mulher do Centro nunca saberá que houve uma reunião sobre ela.

### O que a pesquisa diz sobre essa sala
**Quem discorda de verdade ajuda mais do que quem faz o papel.** Charlan Nemeth e colegas compararam grupos com uma pessoa que discordava autenticamente e grupos com alguém no papel de advogado do diabo. A discordância autêntica produziu mais e melhores soluções que as três versões do papel [@nemeth2001]. Lemos o resumo. É experimento de laboratório. Para escolher atacantes, sugere procurar quem **desconfia da publicação**, em vez de sortear alguém da equipe para fingir.

**A chefia muda o tamanho do teste.** No censo britânico, parte dos convidados resistiu por falta de tempo, e o problema se resolveu quando a direção apoiou publicamente a tarefa [@tudor2014, p. 118]. Quem ataca precisa de permissão para trazer má notícia.

**E contra a cautela?** O mesmo teste britânico concluiu que a proteção era **suficiente**, embora houvesse alegações certas. A régua ali não era zero acertos. Era haver incerteza bastante, com a maioria das alegações errada [@tudor2014, p. 115, 127]. Amauri, sem saber, defendia uma posição respeitável. O que não se sustentava era trocar de régua depois do resultado.

::: exercicio A frase que Raul pode assinar
Escreva, em até quatro linhas, uma declaração sobre a versão nova da tabela que Raul possa assinar e Amauri possa ler em voz alta. Ela não pode usar "anônimo", "seguro" nem "impossível". Dê nota de 0 a 5.
:::

::: solucao
Exemplo: "Três pessoas da prefeitura tentaram, por quatro horas cada, achar alguém nesta tabela. Na primeira versão, uma conseguiu, e a tabela mudou. Na versão de hoje, duas pessoas novas tentaram e não conseguiram. Não testamos o cruzamento com aplicativos de treino. Vamos repetir a cada nova publicação." Um ponto para cada item: quem tentou e por quanto tempo; o que foi achado, inclusive o acerto; o que mudou; o que não foi testado; quando se repete. Zera a nota a declaração que omite o acerto da primeira versão: ela seria verdadeira em cada palavra e enganosa no conjunto. Desconta um ponto quem dá pista sobre a pessoa encontrada, como o bairro ou a noite.
:::

**Um degrau acima.** Quem é principal vê que o teste estava marcado para dois dias antes do evento, e que qualquer achado viraria briga. Muda a ordem: régua e teste entram na data em que se **pede** o auditório, e a declaração passa a ser um modelo com cinco linhas, em que "anônimo" não aparece. Uma diretora ouve a própria pergunta na voz de Amauri. Ela costuma pedir "alguém que assine", e o que recebe é a assinatura de quem não consegue dizer não. Na próxima vez, pede "o que tentaram e o que acharam". E pergunta quem, na cidade, pagaria pelo erro, para que essa pessoa tenha uma linha na pauta mesmo sem saber dela.

## Quando testar faz mal
- **O teste vaza.** O papel de Noemi dizia onde e quando. A prova do defeito é também um dado pessoal: guarde o método e a contagem, e destrua o resto.
- **O teste vira licença.** "Passou no teste de volta" pode substituir "é anônimo" com o mesmo abuso. Sem data, régua e lista do que faltou, é o mesmo carimbo com outro nome.
- **O teste ensina quem ataca.** Publicar o caminho completo de uma falha antes de tirar a base do ar põe pessoas em risco. O órgão australiano de informação discutiu isso antes de publicar o relatório, porque cópias ainda podiam existir [@ovic2019, p. 44].
- **O teste desenha com quem está perto.** Se as atacantes são todas do centro da cidade, ninguém reconhecerá a única família de uma vila distante. O risco dela vai aparecer como zero.

# agora
## Na segunda-feira: noventa minutos com um arquivo que vai sair
O roteiro é da aula. Você precisa de uma pessoa que não participou do arquivo e de uma sala.

1. **Dez minutos, sozinha.** Escreva a frase da hipótese: quem tenta, o que sabe, quanto tempo, o que conta como acerto. Escreva a régua.
2. **Dez minutos.** Procure **você mesma** ou alguém da equipe que autorize. Se a pessoa se acha, anote com quantas pistas.
3. **Quinze minutos.** Conte: quantas linhas são únicas nas colunas que um conhecido saberia? Em tabelas, procure linha com total e uma lacuna só.
4. **Quarenta minutos, a outra pessoa.** Ela tenta, com internet em outra máquina e com tudo o que já foi publicado antes. Anota cada alegação, com a certeza de 0 a 100. Não procura quem vai conferir.
5. **Dez minutos.** Você confere e **não conta** quais estavam certas.
6. **Cinco minutos.** Preencha: alcance, precisão, esforço, o que não foi testado, validade.

Leve à reunião a folha, e não a história de quem foi achado.

## Exercícios
::: exercicio 1. Básico: que volta é esta?
Classifique em identidade, atributo ou presença. (a) "O registro 512 é do Beto." (b) "Todas as cinco pessoas de 80 anos da tabela têm a mesma resposta, e meu avô tem 80." (c) "Meu primo está na base do programa de dívidas." (d) "Ela mora no Centro, porque 70% dos ciclistas moram lá."
:::

::: solucao
(a) Identidade. (b) Atributo: ninguém sabe qual linha é a do avô, e não precisa. (c) Presença, e ela já revela a dívida. (d) Nenhuma, até prova em contrário. É um palpite pela maioria, que daria o mesmo resultado sem a base se a proporção fosse conhecida. Vira volta ao atributo se a base permitir acertar mais que esse palpite.
:::

::: exercicio 2. Básico: quantas sobram?
Em uma base de 5.000 pessoas, uma pista combina com cada outra pessoa com chance de 2%. As pistas são independentes. Quantas outras pessoas combinam, em média, com 1, 2 e 3 pistas? Com quantas pistas a chance de ficar sozinha passa de 90%?
:::

::: solucao
$4999 \times 0{,}02 \approx 100$; $4999 \times 0{,}0004 \approx 2{,}0$; $4999 \times 0{,}000008 \approx 0{,}04$. A chance de ficar sozinha é $(1-q^m)^{4999}$: com duas pistas, cerca de $e^{-2} \approx 14\%$; com três, $e^{-0{,}04} \approx 96\%$. Com **três** pistas. Antes de publicar o número, lembre a cidade com rotina: se a terceira pista já era previsível pela segunda, ela vale menos.
:::

::: exercicio 3. Intermediário: o par está certo?
Uma base traz 20% dos clientes, sorteados. Há 400 combinações que aparecem uma vez e 90 que aparecem duas. Alguém achou um registro único que combina com um conhecido, e não sabe se ele está na base. Qual a chance de estar certo? E se o conhecido comentou que está na base?
:::

::: solucao
$\theta = \dfrac{0{,}2 \times 400}{0{,}2 \times 400 + 2 \times 0{,}8 \times 90} = \dfrac{80}{80 + 144} \approx 36\%$. Quase duas em três alegações assim estariam erradas. Se se sabe que a pessoa está na base, e a pista não tem erro, o registro único que combina **é** o dela: 100%. O comentário valeu mais que qualquer técnica. É por isso que o teste com conhecimento de resposta precisa existir.
:::

::: exercicio 4. Intermediário: que células esconder?
Uma tabela tem três bairros e dois turnos, com totais por linha, por coluna e geral. Só uma célula está abaixo de 10. (a) Mostre que esconder só ela não protege. (b) Qual o menor número de células a esconder, mantendo todos os totais? (c) Proponha uma saída que não esconda nada.
:::

::: solucao
(a) O total da linha menos a outra célula devolve o valor. (b) Quatro. A linha dela precisa de uma segunda lacuna, e só há dois turnos: some a outra célula da linha. Agora cada uma das duas colunas tem uma lacuna só, e precisa de outra. Pondo as duas em um mesmo segundo bairro, a linha dele também fica com duas. Com menos de quatro, alguma linha ou coluna teria exatamente uma. Quatro cumprem a condição necessária, e ainda é preciso ver se a faixa de valores possíveis é larga o bastante. (c) Juntar os turnos nos bairros pequenos, somar um mês inteiro ou retirar os totais. Cada saída perde algo diferente, e quem usa a tabela deve escolher.
:::

::: exercicio 5. Avançado: o palpite como adversário
Um conjunto de pessoas tem um atributo com frequências $p_1 \ge p_2 \ge \dots$. (a) Prove que, sem nenhuma informação sobre a pessoa, nenhum palpite acerta com chance maior que $p_1$. (b) Uma publicação revela o grupo de cada pessoa, e dentro do grupo $g$ a maior frequência é $m_g$. Escreva o ganho sobre o palpite e mostre que ele nunca é negativo. (c) Dê um exemplo em que o ganho médio é quase zero e o de um grupo é enorme.
:::

::: solucao
(a) Um palpite, mesmo sorteado, escolhe o valor $i$ com chance $s_i$, independente da pessoa. O acerto é $\sum_i s_i p_i \le p_1 \sum_i s_i = p_1$, com igualdade ao dizer sempre o mais comum.

(b) Seja $w_g$ a fração de pessoas no grupo $g$. Com a publicação, o melhor acerto é $\sum_g w_g m_g$, e o ganho é $\sum_g w_g m_g - p_1$. Chame de $a_g$ a frequência, no grupo $g$, do valor mais comum no todo. Então $p_1 = \sum_g w_g a_g$ e $a_g \le m_g$. Logo $p_1 \le \sum_g w_g m_g$.

(c) Mil pessoas, 990 em um grupo em que 95% têm o valor A e 10 em um grupo em que todas têm B. O valor A tem frequência $0{,}99 \times 0{,}95 \approx 0{,}94$ no todo. O ganho médio é $0{,}9405 + 0{,}01 - 0{,}9405 = 0{,}01$, um ponto. No grupo de 10, o acerto vai de zero a 100%. A média diz "quase nada". Para dez pessoas, foi tudo.
:::

## Uma questão de qualificação: a biblioteca de ferramentas
O caso junta situações que aparecem em organizações muito diferentes. A regra do grupo pequeno e a de separar uso de custo vêm da **prática da autora**, e não de um estudo.

::: exercicio 6. Quantas pessoas usam a furadeira?
A Oficina Comum, fictícia, empresta ferramentas em quatro galpões. Quer mostrar aos financiadores **quantas pessoas diferentes** usam cada tipo de ferramenta. Todos os números são inventados.

1. Contar empréstimos engana: uma pessoa pegou a mesma lixadeira 60 vezes.
2. A equipe de dados propõe guardar um código fixo por pessoa, em vez do nome, e mostrar só grupos de 5 ou mais.
3. O painel seria aberto na internet, com filtro por galpão, ferramenta e mês.
4. No galpão da serra há 11 usuários. Dois usam solda.
5. Uma regra antiga da casa diz: "nenhum dado de pessoa em relatório de acompanhamento". A tesoureira quer mantê-la e usar o mesmo código para dividir o custo de manutenção.
6. O painel do ano passado mostrava empréstimos por galpão e mês, sem ocultar nada, e segue no ar.
7. O diretor já escreveu no convite: "dados totalmente anônimos".

Decida o que fazer com o código, o que o painel mostra, como testar antes de abrir e o que escrever no lugar da frase do convite. Aponte o que a sua decisão perde.
:::

::: solucao Uma resposta defensável, comentada
**O código.** Para contar pessoas diferentes, é preciso distinguir uma da outra, e o código serve. Ele continua sendo dado pessoal: a Oficina tem a lista e pode voltar, e a sequência de empréstimos já é uma rotina. Fica dentro de casa, com acesso restrito e prazo. **Não vai ao painel**, nem disfarçado em um campo escondido do navegador.

**Duas perguntas, duas regras.** Uso pede contar pessoas. Custo de manutenção pede horas de ferramenta por galpão, e não quem usou. A regra antiga vale inteira para o custo. A tesoureira tem razão nesse ponto, e a exceção para o uso é escrita, com motivo.

**O painel.** O filtro livre é o maior risco. Cinco ou mais por célula não protege contra **duas consultas**: galpão da serra em maio, 11 pessoas; serra em maio sem solda, 9. A subtração dá 2. Troque o filtro por poucas tabelas fixas, revistas em conjunto, com trimestre em vez de mês e o galpão da serra somado a outro para ferramentas raras.

**O painel antigo.** Entra no pacote de quem ataca. Com 1 empréstimo em um mês no galpão da serra, ele mostra o dia de alguém. Tire do ar ou agregue, e considere que cópias existem.

**O teste.** Primeiro a conta: listar as consultas possíveis e procurar diferenças menores que 5. Depois três atacantes: alguém que usa o galpão da serra, alguém de fora, alguém que faz planilhas. Régua escrita antes: qualquer acerto confirmado no galpão da serra reprova.

**A frase.** "Mostramos quantas pessoas usaram cada tipo de ferramenta por trimestre, em grupos de 5 ou mais. Três pessoas tentaram identificar alguém nestes números antes da abertura. Repetimos o teste a cada mudança." O diretor precisa trocar o convite antes de o painel abrir. Peça isso por escrito e com o texto pronto.

**O que se perde.** A solda da serra desaparece, e pode ser a atividade que mais precisava de verba. Conte ao financiador em conversa, com autorização das duas pessoas, ou some dois anos.

**Correção, de 0 a 10.** Dizer que o código continua pessoal, com o motivo: 2. Separar uso de custo: 1. Ver a subtração por filtros, com um exemplo numérico: 2. Incluir o painel antigo no teste: 1. Régua escrita antes e atacante de perto: 2. Frase verificável, sem "anônimo": 1. Nomear a perda da serra: 1. Outra resposta aceitável é não abrir o painel e mandar um relatório fechado ao financiador. Quem escolhe esse caminho precisa responder à mesma pergunta sobre quem mais lerá o relatório.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Bases municipais abertas de mobilidade passariam em um teste de volta feito por moradores?

**Método.** Escolha três cidades com dados abertos de bicicletas ou ônibus. Conte a unicidade, com e sem rotina, para 1 a 4 pistas. Depois, com aprovação de um comitê de ética, convide participantes a procurar **a si mesmos**, e ninguém mais. Registre quantas pistas usaram, o tempo e a certeza. Antes de publicar qualquer resultado, avise a prefeitura e combine um prazo.

**Dado.** As bases públicas e um formulário curto. Nenhum registro individual sai da máquina da pesquisa.

**Ameaças à validade.** Quem aceita participar usa mais o serviço e é mais achável. Achar a si mesmo superestima o que um estranho faria e se aproxima do que faria um parente. Bases mudam de formato no meio do ano.

**O que mudaria a conclusão.** Se a maioria não se achasse nem com quatro pistas, a tese de que poucas viagens bastam não valeria para o nível de detalhe que as cidades publicam hoje.

# lembrar
## O que está firme e o que é aposta
**Está firme, por prova.** Pistas independentes se multiplicam. Uma lacuna só, em linha com total, não esconde nada. Zero acertos em dez tentativas ainda combinam com um risco de um em quatro.

**Está firme, por medida repetida.** Poucos pontos de lugar e hora isolam a maior parte das pessoas em bases de mobilidade. Quem se move de um jeito diferente é achado primeiro.

**É evidência com tamanho conhecido.** A certeza de quem acha não acompanha o acerto, em um teste com 18 pessoas. Uma equipe de seis achou 93 pessoas entre 98.501, com três horas por acerto, sem tentar conhecidos.

**Caiu, em parte.** A recuperação de trajetos a partir de contagens, com acerto de até 91%, chegou a no máximo 54% quando outra equipe a refez em dados abertos.

**É aposta desta aula.** O protocolo em nove linhas, os três números juntos e a régua em palavras nunca foram comparados com outra forma de decidir.

**Até onde lemos.** Das 25 obras citadas, 5 foram lidas só no resumo, e o texto avisa onde. Das normas e relatórios, lemos as partes indicadas. Não conseguimos abrir a página atual do regulador britânico sobre o intruso motivado, que recusou a leitura automática; a descrição dele vem dos artigos que o citam.

## O que está em disputa
::: debate O teste com gente deveria ser obrigatório?
**A favor.** É a única evidência de que alguém tentou. Um tribunal já cobrou essa evidência de quem alegava risco [@tudor2014, p. 113]. E ele encontra o que ninguém pôs na lista de colunas.

**Contra.** É caro, difícil de repetir e fácil de encenar. Um especialista que trabalhou por dentro de um instituto de estatística, citado pelos próprios autores britânicos, considera impossível aplicá-lo como rotina [@tudor2014, p. 120]. Uma organização pequena acabaria com o carimbo e sem o teste.

**O que decidiria.** Uma comparação entre publicações que passaram só pela conta de únicos e publicações que passaram pelas duas, contando as falhas achadas depois. Não encontramos esse estudo.
:::

::: debate Pistas de quem está perto devem contar?
Raul disse que não. Em 2026, pesquisadores as excluíram por ética, e também por não servirem para um ataque em massa [@dentremont2026, p. 24]. Do outro lado, quem persegue uma pessoa quase sempre a conhece, e a lei fala em esforços razoáveis sem dizer de quem. A posição da aula: conte os dois, em linhas separadas, e deixe quem decide ver a diferença.
:::

## Problemas em aberto, e como investigar cada um
::: aberto Quanto vale um teste ao longo do tempo?
O risco muda quando sai outra base. **Pergunta:** quantos meses dura um resultado? **Método:** repetir o mesmo protocolo na mesma publicação a cada seis meses, com atacantes novos e as fontes da época. **Ameaça:** os atacantes também melhoram, e separar isso das bases novas pede um grupo com fontes congeladas.
:::

::: aberto Uma máquina pode fazer o papel de quem ataca?
No teste de 2026, o fluxo mais automático alcançou mais pessoas e errou mais: 0,122% de alcance com 4,3% de precisão, contra 0,045% e 9,2% com revisão humana [@dentremont2026, p. 35]. **Pergunta:** quando a automação passa a representar o vizinho curioso, e não o especialista? **Cuidado:** ferramentas que procuram pessoas em escala são, elas mesmas, tratamento de dado pessoal.
:::

::: aberto Como testar sem conhecer os raros?
Quem tem mais risco é quem a equipe menos conhece. **Pergunta:** convidar pessoas desses grupos para atacar melhora o teste, ou transfere a elas o peso de provar o próprio risco? **Método:** desenhar com uma associação, pagar pelo trabalho e deixar que ela decida o que se publica.
:::

## O que faria esta aula mudar de conselho
- **A autoridade publicar padrões de anonimização.** A régua em palavras daria lugar ao texto dela. Confira a agenda.
- **Um estudo mostrar que a conta de únicos prevê bem** o que as pessoas acham. O teste com gente poderia ficar para os casos graves.
- **A versão final das orientações europeias**, que em 2026 estavam em consulta, mudar os critérios.
- **O fim das publicações com linha por pessoa.** Se todas as cidades passassem a responder perguntas com ruído medido, o teste mudaria de objeto: o alvo seria o orçamento, assunto de [aula:protecao].

O enquadramento de um caso real é da pessoa encarregada e do jurídico. O que esta aula entrega é a folha que essa conversa costuma não ter.

## Leve isto
- Escreva quem tenta, o que sabe, quanto tempo e o que conta. Depois ataque.
- Comece procurando a si mesma.
- Três números: quantos achou, quantas vezes errou, quantas horas levou.
- Compare com o palpite, e olhe os diferentes em separado.
- Assine o que foi tentado, e não um adjetivo.
