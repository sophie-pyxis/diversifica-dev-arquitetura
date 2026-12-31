# ideia
## Noventa dias com um sistema que já estava lá
Há duas maneiras de contar noventa dias em um cargo novo. A primeira pergunta como **você** está: conhece as pessoas, sabe o que se espera, foi aceita. É a de [aula:noventastaff], que explica também de onde veio o número noventa e por que ele não tem nada de mágico. A segunda pergunta como **o sistema** está, e é a desta aula.

Noemi trabalha no Vigia há quatro anos. As pessoas a conhecem. O que ela não sabe é se o sistema sobrevive a uma noite ruim. Por isso o critério dela para o dia 90 cabe em uma frase: que risco deste sistema ficou menor, e como alguém de fora perceberia?

::: definicao Rede de segurança, nesta aula
O conjunto mínimo que permite errar sem dano permanente: uma cópia que alguém já viu voltar, um jeito de desfazer a última mudança, uma medida que avisa quando algo piora e mais de uma pessoa que sabe usar os três.
:::

A ordem dos noventa dias sai daí. Primeiro descobrir se a rede existe. Depois remendá-la. Só então subir no trapézio.

## A pergunta que uma empresa famosa respondeu tarde
Em 31 de janeiro de 2017, o GitLab ficou fora do ar por cerca de 18 horas. Uma pessoa, tentando consertar a réplica do banco, apagou a pasta do servidor errado. O time foi buscar as cópias. A cópia diária não existia: o programa que a fazia era de uma versão incompatível com o banco e falhava sem que ninguém soubesse. Os avisos de falha saíam por e-mail, e o servidor de e-mail os recusava. A volta usou uma cópia de seis horas antes, feita à mão por outro motivo. Perderam-se seis horas de dados, com algo como 5 mil projetos e 700 contas novas [@gitlab2017].

A empresa publicou a investigação inteira. Na lista de perguntas encadeadas, a última é por que ninguém testava a cópia. A resposta é a mais curta do documento: ninguém respondia por ela [@gitlab2017].

É essa a cadeira em que Noemi acaba de se sentar. O relato não fala de falta de competência. Fala de um campo em branco. Outras aulas usam o mesmo caso para falar de réplica ([aula:replica]) e de como escrever um relato ([aula:aposincidente]). Aqui ele serve para uma coisa: mostrar que "temos cópia" é uma frase sobre o passado, e "a cópia volta" é uma frase sobre o futuro.

## Troca de gente é um risco do sistema, e os dados sugerem isso
Audris Mockus estudou um projeto grande de software e viu que a proximidade de uma mudança na organização se ligava a perda de qualidade. Saídas recentes de pessoas se ligavam a mais defeitos relatados por clientes [@mockus2010]. Peter Rigby e colegas mediram o conhecimento que vai embora com quem sai, em dois projetos. As perdas podiam ser mais de cinco vezes maiores do que a esperada. Ter uma pessoa sucessora indicada reduzia a perda esperada em até 15% [@rigby2016].

São associações, em poucos projetos, e em ambas as pesquisas a mudança é maior do que uma promoção. O uso prático cabe na cena do passo 4. Uma pessoa saiu e levou uma chave. Ninguém decidiu isso. O conhecimento escorre sem barulho, e os primeiros noventa dias de alguém são uma ótima ocasião para achar por onde.

## O que fica com as aulas vizinhas
Os quatro níveis de recuperação e o que cada um custa estão em [aula:dr]. O teste da cópia, por dentro, em [aula:backuprestaura]. Metas e folga de erro, em [aula:slo]. O que muda no papel, em [aula:chegarsenior]. Aqui fica o plano: o que vem primeiro, com quem falar, o que não mexer e como saber que vai mal.

# imagine
## O registro emperrado ensina a ordem, e a tinta tem razão em parte
**Onde acerta.** Um registro que ninguém gira há dez anos emperra. O defeito não aparece em nenhuma visita à casa. Só aparece quando alguém tenta. Cópias, chaves e telefones de emergência se comportam assim.

**Onde engana.** Girar um registro leva um minuto e não atrapalha ninguém. Restaurar um banco pede máquina, horas, autorização e cuidado com dado de cliente. Quem diz "é só testar" nunca marcou um ensaio.

**O que esconde.** A tinta não é bobagem. Quem mora na casa vê a parede todo dia. Um time que passa três meses só mexendo em registro desanima, e a chefia deixa de entender para que serve aquela pessoa. O plano precisa de alguma cor.

# preveja
## "Se tem cópia, dá para voltar"
A previsão é tão natural que quase ninguém a diz em voz alta. O capítulo do Google sobre integridade de dados a vira do avesso: o que importa é a volta, e a cópia é só um meio. Se você descobre que a volta está quebrada **antes** de precisar dela, ainda pode agir; por isso o conselho é testar de modo contínuo e automático, porque um teste que depende de um grande evento vira uma tarefa malfeita [@blum2016].

O mesmo capítulo lista o que o teste deve confirmar. A cópia está completa ou vazia? Há máquina suficiente? O tempo total é aceitável? Dá para acompanhar o andamento? A volta depende de alguma coisa que você não controla [@blum2016]? O passo 4 de Noemi é a última pergunta. A chave estava com alguém que já não trabalhava lá.

## "O roteiro está escrito, então está certo"
O roteiro do Vigia tinha nove passos, e dois não funcionavam. Isso é muito ou pouco? A próxima parte traz a conta. O resultado contraria a intuição: mesmo um roteiro com poucos defeitos quase nunca sai limpo na primeira vez.

## "Já tivemos um incidente assim, aprendemos"
Jonathan Sillito e Matt Pope leram 13 relatos públicos de incidente e conversaram com sete pessoas que trabalham com isso. Dos 50 aprendizados listados nos relatos, 29 tinham ao menos uma ação associada [@sillito2024, p. 4]. Quem foi entrevistado contava que as ações planejadas disputam espaço com o que já estava combinado e perdem força com o tempo. Escrever o aprendizado não quer dizer que a organização aprendeu [@sillito2024, p. 5]. São resultados preliminares, ditos assim pelos autores.

Para quem chega, isso é um mapa do tesouro. Pegue os três últimos relatos do seu sistema e pergunte de cada ação: foi feita? As que não foram, e que ainda fazem sentido, são candidatas à primeira entrega. Elas já foram discutidas, têm dono antigo e um motivo que ninguém contesta.

## "Primeiro vou entender tudo"
O contrário também é um erro. Noemi podia passar noventa dias lendo código e escrevendo documentos. O capítulo do Google sobre preparar gente para o plantão critica os dois extremos. De um lado, jogar a pessoa nos chamados e esperar que aprenda. Do outro, treinar só com roteiro e lista. A recomendação mistura leitura de relatos antigos, exercício de falha simulada, acompanhamento do plantão e um projeto pequeno e de verdade [@widdowson2016]. É conselho de uma empresa, e o próprio capítulo diz que nenhum formato serve a todos.

O ensaio da volta junta quase tudo isso em um dia.

# rodar
## Dias 1 a 17: três perguntas para cinco pessoas
Noemi fez a lista de quem ouvir pensando em quem sofre, e não no organograma.

| Pessoa | Por que ela | O que contou |
|---|---|---|
| Elói, plantão | Está sozinho com o sistema à noite | "Se o banco se perder, eu não sei voltar" |
| Celeste, Central | Atende quem liga | Não sabe se os avisos já encerrados sobrevivem a uma queda |
| Adão, equipe de rua | Vive com o resultado | Um dia, o tablet voltou vazio, e ele foi para casa sem saber |
| Mirtes, segurança | Vê o que o time não vê | Chaves antigas que ninguém reclama |
| Rufino, financeiro | Paga | "Vocês guardam muita coisa. Por quê?" |

As perguntas foram três, iguais para todos: o que mais assusta neste sistema, o que já tentaram e o que não pode mudar. A terceira trouxe a resposta mais inesperada. Adão pediu que nunca tirassem o som do tablet, que o time de Noemi achava irritante. De capacete, na chuva, é o som que avisa.

Repare que ninguém falou da parte de escolher equipes, que Tobias quer reescrever. Isso não prova que ela esteja boa. Mostra que o incômodo mora em quem programa, e não em quem opera. É uma informação para o dia 90.

## Três noites ao lado de Elói
Noemi atendeu o plantão com ele em três noites do primeiro mês. A regra era que ele agisse e ela anotasse. O capítulo do Google sugere algo parecido para quem vai entrar na escala: receber cópia dos chamados e comparar notas com quem está atendendo [@widdowson2016].

O que ela viu não estava em documento nenhum. Elói não olha o painel primeiro: liga para a Central, porque a voz de quem atende diz mais depressa se é grave. Ele tem uma folha colada no armário com quatro telefones, dois deles vencidos. Reinicia um serviço toda sexta à noite, por garantia, desde uma falha de 2023 que já foi corrigida.

Cada item desses pede uma resposta diferente. O primeiro é uma sabedoria, e foi para o roteiro da noite. O segundo é um conserto de cinco minutos. O terceiro é um hábito órfão, e Noemi perguntou antes de sugerir que parasse: "o que você teme que aconteça se não reiniciar?". Pararam por três sextas, olhando. Nada aconteceu.

## Dia 18: um ensaio tem regras
Antes de começar, Noemi escreveu quatro linhas e pediu a Mirtes que as aprovasse.

- **Onde.** Em uma máquina separada, sem ligação com os tablets. O pior ensaio possível é o que manda equipes de verdade para endereços de ontem.
- **Com que dado.** A cópia tem endereço e telefone de cliente. Fica nessa máquina, só três pessoas acessam, e ela é apagada no fim do dia.
- **Quem olha o relógio.** Tobias anota a hora de cada passo e não ajuda.
- **Quando parar.** Às 17h, terminado ou não. Um ensaio que vira a noite deixa de ser ensaio.

A cada tropeço, a mesma pergunta: de madrugada, quem resolveria isto? No passo 4, a resposta foi "ninguém". Esse "ninguém" foi o achado do dia, e valeu mais do que as quatro horas e dez.

## Quantos ensaios até um sair limpo?
O roteiro tem nove passos. Suponha que cada um esconda um defeito com chance de um em cinco, por causa de uma senha, um nome antigo, uma versão. É um chute da aula. Suponha também que cada ensaio pare no primeiro defeito, que é consertado antes do seguinte. Quantos ensaios até um chegar ao fim sem tropeço?

Se há $k$ passos com defeito, são $k$ ensaios interrompidos e mais um limpo. O número de defeitos segue a conta das moedas viciadas, a binomial.

```python rodar
from math import comb

passos, chance = 9, 0.2


def com_defeitos(k):
    return comb(passos, k) * chance**k * (1 - chance) ** (passos - k)


print(f"limpo de primeira: {com_defeitos(0):.0%}")
soma = 0
for k in range(4):
    soma += com_defeitos(k)
    print(f"limpo até o ensaio {k + 1}: {soma:.0%}")
print(f"em média: {1 + passos * chance:.1f} ensaios")
```

De primeira, 13%. Com três ensaios, 74%. Em média, quase três. Um roteiro que ninguém experimentou tem, nesse modelo, sete chances em oito de falhar na hora em que for usado.

```svg alt="Barras: 13 por cento terminam no primeiro ensaio, 30 no segundo, 30 no terceiro, 18 no quarto, 7 no quinto e 2 no sexto ou depois" legenda="Cada barra é a chance de o primeiro ensaio sem tropeço ser o de número indicado, com nove passos e um defeito escondido em cada cinco deles, em média. Verde: deu certo de primeira. Repare no tamanho dela."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">quantos ensaios até um sair limpo</text><rect x="26" y="137.04" width="46" height="58.96000000000001" rx="4" fill="#34d399"/><text x="49" y="131.04" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">13%</text><text x="49" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="600">1</text><rect x="86" y="63.120000000000005" width="46" height="132.88" rx="4" fill="#facc15"/><text x="109" y="57.120000000000005" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">30%</text><text x="109" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="600">2</text><rect x="146" y="63.120000000000005" width="46" height="132.88" rx="4" fill="#facc15"/><text x="169" y="57.120000000000005" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">30%</text><text x="169" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="600">3</text><rect x="206" y="118.55999999999999" width="46" height="77.44000000000001" rx="4" fill="#fb8b8b"/><text x="229" y="112.55999999999999" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">18%</text><text x="229" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="600">4</text><rect x="266" y="166.96" width="46" height="29.04" rx="4" fill="#fb8b8b"/><text x="289" y="160.96" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">7%</text><text x="289" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="600">5</text><rect x="326" y="187.2" width="46" height="8.8" rx="4" fill="#fb8b8b"/><text x="349" y="181.2" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">2%</text><text x="349" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="600">6+</text><path d="M16 196H384" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><text x="200" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">número de ensaios</text></svg>
```

Dois avisos sobre o modelo. No dia 18, Noemi não parou no primeiro defeito: consertou e seguiu, porque a ideia era achar todos. Quem faz assim gasta mais horas no primeiro dia e precisa de menos ensaios. E os defeitos voltam. O roteiro está certo hoje; daqui a seis meses, alguém terá mudado um nome. Por isso o ensaio entra no calendário, em vez de ser dado como resolvido.

## Quanto se perde depende do relógio da cópia
O segundo resultado do dia 18 foi a idade do dado. Se a cópia é feita a cada $h$ horas e a queda pode acontecer a qualquer momento, a perda vai de zero a $h$, e a média é $h/2$. Com 40 avisos por dia, a conta fica assim:

| Intervalo da cópia | Pior caso | Avisos perdidos no pior caso | Na média |
|---|---|---|---|
| 24 horas | 24 h | 40 | 20 |
| 6 horas | 6 h | 10 | 5 |
| 30 minutos | 30 min | menos de 1 | menos de meio |

Perder um aviso de cheiro de gás é diferente de perder um agendamento. Quem decide quanto a companhia pode perder é Celeste, com a tabela na mão, e ela assinou a terceira linha. Noemi levou também o preço: a cópia frequente custa 900 por mês a mais. A frase de Celeste foi "por que ninguém me perguntou isso antes?".

## Dias 31 a 60: a primeira entrega foi escolhida por quatro critérios
Três consertos disputavam a vaga: a cópia frequente, um painel novo para a Central e a troca da ferramenta de alarmes. Noemi usou quatro perguntas.

1. Alguém que opera pediu?
2. Dá para desfazer em um dia?
3. Cabe em quatro semanas, com folga?
4. Se der certo, a próxima mudança fica mais segura?

A cópia passou nas quatro. O painel falhava na última. A ferramenta de alarmes falhava na segunda. Guarde a quarta pergunta: é ela que põe em fila coisas igualmente boas.

A outra metade da entrega foi gente. Lívia, que veio do time de medição, aceitou entrar na escala das noites. Acompanhou Elói por duas semanas, atendeu com ele na retaguarda por mais duas e refez o roteiro da volta com as próprias mãos. Ela fez a pergunta que ninguém tinha feito: "e se o Elói estiver no avião?".

## Dias 61 a 90: medir o que mudou
No dia 60, a terceira restauração levou 50 minutos, com Tobias no teclado. No dia 90, Noemi preenche a mesma tabela do primeiro mês.

| Pergunta | Dia 1 | Dia 90 |
|---|---|---|
| Em quanto tempo o Vigia volta? | Ninguém sabe | 50 minutos, medido no dia 60 |
| Quanto se perde no pior caso? | Ninguém sabe | 30 minutos de avisos |
| Quantas pessoas sabem voltar o sistema? | Nenhuma | Quatro |
| Quantas cobrem a noite? | Uma | Três |
| A meta de 1 minuto é cumprida? | Ninguém mede | Medida há 80 dias, um atraso em cerca de 3.200 avisos |

A última linha merece cuidado. Um atraso em 3.200 está dentro da meta de 1 em 1.000, e ainda é pouca observação para prometer o ano. O tamanho desse "ainda" está em [aula:chegarsenior].

## Dia 90: a reunião em que a reescrita perdeu e a ideia ganhou
Solange, Tobias, Noemi e Rufino, do financeiro, em volta da tabela do dia 90. Tobias apresenta a proposta dele. Agora ela tem onze casos raros, um plano de troca em quatro pedaços e uma frase no topo: "o que ganhamos: escolher a equipe certa em 5 de cada 100 avisos em que hoje escolhemos mal".

Rufino pergunta quanto custa. São sete semanas de duas pessoas. Solange pergunta o que acontece se pararem na metade. Tobias responde: "o pedaço novo fica, os outros continuam no antigo, e dá para viver assim um ano".

A decisão foi fazer o primeiro pedaço e parar para olhar. Tobias queria os quatro. Noemi também, e disse isso na mesa. O que ela não fez foi defender a proposta como se fosse dela. Quem respondeu às perguntas foi quem passou o dia com Adão.

Compare com o dia 31. A ideia era a mesma, e a resposta possível era sim ou não. Dois meses depois, havia um "um quarto, e depois vemos". O que abriu essa opção foi a rede: com a volta em 50 minutos, a companhia podia se dar ao luxo de tentar.

# linhas
## O plano preenchido
Este é o plano que Noemi entregou a Solange no dia 5 e corrigiu duas vezes.

| | Dias 1 a 30 | Dias 31 a 60 | Dias 61 a 90 |
|---|---|---|---|
| **Pergunta do período** | O sistema volta? | Que risco dá para reduzir agora? | O que vem depois, e em que ordem? |
| **Pessoas** | Elói, Celeste, Adão, Mirtes, Rufino | Lívia (escala), Celeste (quanto pode perder) | Solange, Tobias, a área que paga |
| **O que faço** | Três noites de plantão acompanhada; dois ensaios de volta; medida dos avisos ligada | Cópia a cada 30 minutos; terceira pessoa na escala; terceiro ensaio | Fila de reserva, começada um pouco antes; lista do que falta |
| **O que fica pronto** | Roteiro da volta que outra pessoa seguiu | A cópia nova, e Lívia atendendo | Proposta escrita, com preço e ordem |
| **Só sigo se** | Alguém que não escreveu o roteiro conseguiu usá-lo | A cópia nova já foi restaurada uma vez | Solange e eu escrevemos as mesmas três prioridades |
| **Não mexo** | Escolha de equipes, versão do banco, som do tablet | Escolha de equipes, ferramenta de alarmes | O que não estiver na proposta |

A quinta linha é a que faz o plano funcionar. Uma data diz quando parar de tentar. Um critério diz quando seguir. A cópia a cada 30 minutos ficou "pronta" no dia 47 e só contou no dia 60, quando alguém restaurou uma delas.

## A conversa do dia 5: descobrir o que "ir bem" quer dizer
Noemi levou o plano a Solange com uma pergunta que quase não fez: "no dia 90, o que faria você dizer que deu certo?".

Solange pensou e disse: "que eu não ouvisse falar do Vigia". Era uma resposta sincera e perigosa. Um trimestre de ensaios, medidas e perguntas ia fazer o Vigia aparecer bastante, e em parte com más notícias.

"Então preciso avisar", respondeu Noemi. "No primeiro mês você vai ouvir mais, e vai soar pior do que antes. O sistema não terá piorado. Nós é que vamos começar a olhar." As duas combinaram três coisas. Solange saberia do resultado de cada ensaio no mesmo dia, por Noemi, antes de qualquer outra pessoa. A palavra usada para a diretoria seria "risco conhecido", com prazo ao lado. E, no dia 31, as duas releriam o plano.

O acordo pagou a si mesmo no dia 18. Às 14h, Solange recebeu os dois números ruins. Às 16h, a diretora dela perguntou nos corredores se era verdade que "o Vigia não volta". Solange já tinha a resposta: "voltou em quatro horas hoje. A meta é duas. O próximo ensaio é no dia 26".

## O roteiro da volta, como ficou depois do terceiro ensaio
Os nove passos, para você adaptar. Os que mudaram desde o primeiro dia estão marcados.

1. **Avisar a Central** de que o Vigia está fora e de que os avisos vão por telefone. *Entrou depois do primeiro ensaio; antes, o roteiro começava pelo banco.*
2. Escolher a cópia: a mais recente que seja anterior ao defeito. Anotar a hora dela.
3. Criar o banco vazio, com o nome escrito aqui.
4. Abrir a cópia com a chave do cofre. *Antes: "pedir a chave a Júlio".* Duas pessoas têm acesso.
5. Conferir o total de avisos do dia anterior com o número do painel.
6. Subir o Vigia apontando para o banco novo, ainda sem os tablets.
7. Mandar um aviso de teste ao tablet de reserva. *Antes: um servidor que não existe mais.*
8. Ligar os tablets, um bairro por vez.
9. **Ler para a Central a hora da cópia.** O que entrou depois dela está na folha de papel e precisa ser digitado.

Os passos 1 e 9 falam com gente. Eles não existiam, porque o roteiro foi escrito por quem pensa no banco. Quem os pediu foi Celeste, que assistiu ao segundo ensaio e fez uma pergunta só: "e nós, ficamos sabendo quando?".

## A lista do que não mexer precisa de motivo e de data
"Ainda não" sem explicação soa como "nunca". A lista de Noemi tinha três colunas.

| Não mexo em | Por quê | Volto a isto em |
|---|---|---|
| Escolha de equipes | Tem casos que só Adão conhece, e não sei desfazer uma mudança ali | Dia 90, com a proposta de Tobias |
| Versão do banco | Preciso de dois ensaios de volta antes | Dia 75 |
| Som do tablet | Adão explicou | Não volto, a menos que ele peça |

A terceira linha é diferente das outras. Ela é uma decisão, e não um adiamento. Misturar as duas coisas faz um time esperar para sempre por algo que já foi resolvido.

## A lista de prontidão, para copiar
O Google faz uma revisão antes de um time de confiabilidade aceitar cuidar de um serviço. As pessoas olham o desenho, os incidentes recentes e as ações pendentes, combinam melhorias em ordem de importância e só depois assumem. O treino de quem vai cuidar faz parte do processo [@cruz2016]. Noemi não teve o luxo de aceitar ou recusar. Pode, mesmo assim, fazer a revisão depois de já ter recebido a chave. Dez perguntas, escritas para esta aula:

1. Quem sofre quando ele para, e em quanto tempo?
2. Qual é a meta, e qual foi a última medida?
3. Quando foi a última volta de cópia que alguém viu dar certo? Quem fez?
4. Como se desfaz a última mudança?
5. De que o sistema depende, e o que acontece quando cada dependência some?
6. Quem tem acesso total?
7. Que alarmes tocaram no último mês, e quantos pediram ação?
8. Que ações dos três últimos relatos continuam abertas?
9. Quanto custa por mês, e o que mais pesa?
10. Quem atende se a pessoa da escala não puder?

Marque cada uma com uma de três respostas: sei e mostro onde está, acho que sei, não sei. As "acho que sei" são as perigosas. O item 3 do Vigia era um "acho que sim" havia três anos.

Uma norma americana sobre continuidade usa a mesma escada de rigor. Para sistemas de baixo impacto, uma conversa em volta da mesa serve. Do impacto moderado para cima, ela pede exercício prático que inclua recuperar a partir da cópia [@nist80034, p. 30]. É obrigação para órgãos daquele governo. Para uma companhia de gás em uma cidade inventada, é um bom argumento na reunião de orçamento.

## Tobias, a ideia dele e o que fazer com dois meses de espera
No dia 31, Tobias mostrou a proposta de reescrita. Era boa. Noemi disse que não agora, e ele respondeu: "então por que me pediram ideias?".

Há um custo real nesse adiamento, e ele cai sobre a pessoa mais animada do time. Três respostas eram razoáveis.

- **Deixar Tobias começar em paralelo.** Mantém a energia. Divide a atenção do time justamente quando a rede está furada.
- **Dizer não e seguir.** Rápido. Tobias aprende a não trazer ideias, e a lição chega aos outros.
- **Dar à ideia uma data, um teste e um dono.** Mais trabalho para Noemi. A proposta pode acabar recusada no dia 90, com mais expectativa em volta.

Noemi foi pela terceira. Pediu a Tobias duas coisas até o dia 90: passar um dia com Adão, anotando casos estranhos de escolha de equipe, e escrever como desfaria a reescrita na metade. No dia com Adão, ele encontrou onze casos. Quatro quebrariam o desenho novo. Ele voltou calado e, na semana seguinte, com um desenho melhor.

O adiamento fez a ideia melhorar, mas não foi por isso que Noemi adiou, e ela disse isso a ele. Fingir que era tudo um plano de ensino seria trocar uma decepção honesta por uma manipulação simpática.

# quebre
## O ensaio falhou, e alguém ouviu "a culpa é sua"
Quando o passo 4 parou, Elói ficou em silêncio. Depois disse a frase dos três anos. Noemi ouviu um colega aliviado. Só no dia seguinte soube, por Lívia, que ele tinha ido para casa achando que o ensaio era uma auditoria dele.

Um ensaio de volta expõe o que faltou fazer, e tudo o que faltou tem um passado com gente dentro. Por cortesia, o nome não é dito. Todos sabem qual é.

Noemi mudou três coisas para o ensaio seguinte:

- **Antes**, ela disse ao time o que esperava: "vai falhar em algum lugar. Se não falhar, desconfio do ensaio".
- **Durante**, Elói ficou com o papel de quem conhece a noite, e não o de quem é testado. Quem estava no teclado era Tobias.
- **Depois**, a primeira linha da nota foi o que faltou a **ela** e à companhia: "a promessa de voltar em duas horas foi escrita há três anos, e ninguém recebeu tempo para testá-la".

A terceira é verdadeira, e isso é indispensável. Se Elói tivesse recebido a tarefa e a deixado de lado, a conversa seria outra, em particular, sobre o que o impediu. Generosidade não pede que se minta sobre os fatos.

## A reescrita chama porque o sistema antigo já mostrou os defeitos
O sistema em uso exibe cada ruga. O novo, no papel, ainda não teve um dia de chuva. Comparar os dois é comparar um histórico com uma promessa.

Quem escreveu o Vigia sente isso em dobro. Noemi se lembra de cada atalho que tomou há três anos e quer apagá-los. Ela é a pessoa mais capaz de reescrever aquilo e, no primeiro trimestre, a menos indicada para decidir se vale a pena.

Não encontramos nesta busca um estudo que comparasse, em muitos projetos, reescrever com consertar aos poucos. O que esta aula oferece é um conjunto de perguntas para a proposta do dia 90. O que o desenho novo faz que o antigo não consegue? Que casos raros o antigo aprendeu a tratar, e onde estão escritos? Dá para trocar um pedaço por vez, com o antigo ao lado? O que se faz se, na metade, o dinheiro acabar? O caminho de trocar por partes tem aula própria em [aula:strangler].

::: debate Ouvir primeiro ou consertar logo?
**Ouvir primeiro.** Quem conserta na primeira semana conserta o que incomoda a si mesma. O som do tablet teria sumido.

**Consertar logo.** Quem fica um mês só perguntando gasta a boa vontade de quem responde. E há defeitos que ninguém precisa explicar: os dois telefones vencidos no armário de Elói.

A regra que Noemi usou separa por reversão e por dono. Se dá para desfazer em cinco minutos e a pessoa afetada está ao lado, conserte agora. Se muda o jeito de alguém trabalhar, pergunte antes. Se não dá para desfazer, espere o ensaio de volta. A maior parte das brigas sobre "ir com calma" some quando se diz de qual dos três tipos se está falando.
:::

## Um ensaio pode virar teatro
Depois de três voltas bem-sucedidas, aparece uma tentação nova: ensaiar sempre a mesma coisa, no mesmo dia, com a mesma pessoa, na máquina que já está pronta. O relatório fica verde, e a companhia aprende a fazer **aquele** ensaio.

Sinais de que o ensaio virou cerimônia:

| Sinal | Pergunta que devolve a utilidade |
|---|---|
| Ninguém aprende nada há duas vezes | O que ficaria difícil se fosse de madrugada? |
| Sempre a mesma pessoa no teclado | Quem nunca fez? |
| A máquina do ensaio fica ligada, à espera | Quanto tempo levaria do zero? |
| O relato só tem o tempo total | Em que passo hesitaram? |
| A data é conhecida com um mês | E se fosse na terça, sem aviso, em horário de trabalho? |

A última pede acordo com a Central e com quem está na rua. Surpresa sem combinação prévia é uma forma de fazer mal a pessoas em nome da segurança delas.

## Como saber, no meio, que vai mal
Um plano de noventa dias costuma morrer no dia 40, de causa natural: incidentes, pedidos, férias. Alguns sinais aparecem antes.

- **Você ainda não ouviu nada que a contrariasse.** Ou o sistema é ótimo, ou as pessoas estão sendo educadas.
- **O ensaio foi remarcado duas vezes.** Ele nunca será urgente. Se não tiver data firme, não acontece.
- **A lista do que não mexer está crescendo.** Você parou de decidir.
- **Só você consegue explicar o plano.** Peça a Elói que o conte com as palavras dele.
- **Solange pergunta por uma coisa que não está no plano.** Vocês têm dois planos.

Diante do primeiro sinal, procure alguém que perca com o que você propõe. Diante do último, pare e volte à conversa do dia 5. O pior uso dos noventa dias é terminá-los direitinho, na direção errada.

## O que não transferir desta aula
O Vigia é um sistema de emergência, com quarenta avisos por dia, em uma companhia que nunca ensaiou nada. Três mudanças na situação mudam o plano.

Se o sistema for **pequeno e refeito em uma tarde**, o ensaio de volta é a própria instalação, e os noventa dias podem começar pela medida de uso. Se já houver **ensaio automático toda noite**, confira os últimos resultados em uma hora e siga para o custo ou para o acesso. Se você chegou a um time **em que todos estão exaustos**, o primeiro conserto é a escala. Ninguém ouve um plano às três da manhã.

E há empresas em que noventa dias sem novidade visível custam o cargo. Isso pode ser injusto e ainda assim ser verdade. Descubra na primeira semana, perguntando à sua chefia o que ela precisa mostrar, e a quem.

# agora
## Exercícios
::: exercicio Três respostas para dez perguntas
Aplique a lista de prontidão a um sistema que você conhece, no trabalho ou em casa (as fotos da família contam). Marque cada item: sei e mostro onde está, acho que sei, não sei. Escolha **um** "acho que sei" e verifique nesta semana.
:::

::: solucao
A resposta útil é a da verificação. Anote o que esperava, o que achou e quanto tempo levou. No caso das fotos: a cópia existe, em outra casa, e abre em outro aparelho? Muita gente descobre que a cópia era do telefone antigo. Se tudo se confirmou, escolha o item em que você mais hesitou ao marcar e repita. Dez "sei e mostro" em cinco minutos pedem desconfiança.
:::

::: exercicio Um roteiro mais curto ou um passo mais confiável?
Volte ao modelo dos ensaios. O roteiro tem nove passos, cada um com chance de 1 em 5 de esconder um defeito. Compare duas melhorias: (a) juntar passos e ficar com seis, com a mesma chance; (b) manter nove e baixar a chance para 1 em 10. Qual aumenta mais a chance de sair limpo de primeira? O que cada uma pediria na prática?
:::

::: solucao
Hoje: $0{,}8^9 \approx 13\%$. Opção (a): $0{,}8^6 \approx 26\%$. Opção (b): $0{,}9^9 \approx 39\%$. A segunda ajuda mais.

Na prática, (a) pede automatizar: três passos feitos à mão viram um comando. A chance de defeito do passo automático não é a mesma, e pode ser maior no começo; o modelo ignora isso. A opção (b) pede ensaio, porque é ensaiando que os defeitos saem. As duas se completam: ensaie para achar o que automatizar. Se você respondeu (a) porque "menos passos é melhor", a conta mostra em que condição isso deixa de valer.
:::

::: exercicio A nota depois do ensaio
Escreva a nota que Noemi manda ao time e a Solange depois do dia 18, em até oito linhas. Elói vai lê-la. Solange vai encaminhá-la para a diretoria.
:::

::: solucao
De 0 a 5, um ponto por item: (1) traz os dois números e as duas promessas, sem adjetivo; (2) diz o que falhou no roteiro, e não quem; (3) diz o que já foi consertado e o que não foi; (4) dá a data do próximo ensaio e quem estará no teclado; (5) deixa claro para a diretoria que o risco **já existia** e que agora é conhecido.

Uma versão: "Hoje ensaiamos pela primeira vez a volta do Vigia, em máquina separada. A promessa é voltar em 2 horas, perdendo até 1 hora de avisos. Levamos 4h10, e a cópia tinha 7 horas. Dois passos do roteiro estavam velhos; os dois foram consertados hoje. O intervalo da cópia, não: proposta até o dia 30. Esse risco existia desde que a promessa foi escrita, há três anos, sem tempo reservado para testá-la. Elói e Mirtes resolveram os dois tropeços. Próximo ensaio no dia 26, com Tobias no teclado".
:::

::: exercicio Caso de qualificação: dois meses e um concurso
Caio assumiu, como sênior, o sistema de inscrição em concursos de uma fundação fictícia. Um concurso grande abre no dia 45. No dia 10, ele descobre: a cópia nunca foi restaurada; o sistema caiu nas duas últimas aberturas por excesso de gente; a chefia quer uma tela nova "antes do concurso"; e a única pessoa que conhece o pagamento entra em férias no dia 40. Escreva um plano até o dia 45: o que faz, o que não faz e que conversa tem primeiro.
:::

::: solucao
**O que uma boa resposta percebe (até 2 pontos).** O dia 45 manda, e não o dia 90. As quedas por excesso de gente são o risco mais provável, e a volta da cópia é o mais grave. As férias transformam o pagamento em um risco com data marcada.

**A ordem (até 1 ponto).** Uma defensável: conversa com a chefia nesta semana; ensaio de volta até o dia 17; duas semanas para a carga, com teste no dia 30; passagem do pagamento **antes** do dia 35, com outra pessoa fazendo e a que sabe olhando; nada de mudança depois do dia 40.

**A conversa e a recusa (até 1 ponto).** A tela não sai antes do concurso. O argumento é o das duas quedas, com o número de pessoas afetadas, e a oferta é uma data depois. Pedir que alguém adie as férias é a saída fraca: resolve o dia 45 e repete o problema.

**O que mudaria o plano (até 1 ponto).** Descobrir que a fundação aceita prorrogar as inscrições se houver queda. Isso reduz muito o custo de cair e pode liberar tempo para outra coisa. Quase ninguém pergunta.
:::

## Um estudo pequeno, para um time curioso
**Pergunta.** Roteiros ensaiados por quem não os escreveu melhoram mais do que os revisados por leitura? **Método.** Em uma empresa com vários sistemas, sortear metade dos roteiros para ensaio e metade para leitura atenta por uma colega. **Dado.** Defeitos encontrados, e o tempo de uma volta feita três meses depois por uma terceira pessoa. **Ameaças.** Poucos sistemas; ensaio custa mais horas, então compare também o achado por hora; e quem lê pode pedir para experimentar um passo, o que mistura os grupos.

# lembrar
## O que está firme e o que é aposta
**Mais firme.** Cópia que ninguém restaura pode estar quebrada sem que se saiba. Há casos públicos detalhados, e a recomendação de testar aparece em norma e em manual de empresa.

**Razoável.** Que mudança de pessoas aumente o risco do sistema. As pesquisas citadas mostram associação em poucos projetos.

**Aposta da aula.** A ordem ouvir, ensaiar, consertar, propor. Os quatro critérios da primeira entrega. A chance de 1 em 5 por passo, que serve para pensar e não foi medida.

**Até onde lemos.** Das oito obras desta aula, duas foram lidas só no resumo: Mockus e Rigby.

## Um degrau acima
**Uma especialista ou tech lead** olharia para a chave perdida e pensaria nos outros sistemas. Se um deles tinha uma, quantos têm? Em vez de ensaiar todos, ela combinaria com o time um padrão que fizesse a pergunta sozinha todo mês. O resultado dela aparece quando um sistema em que nunca tocou volta sem ninguém ligar para ela. Os noventa dias desse degrau estão em [aula:diasespecialista].

**Quem dirige** assinou, há três anos, uma promessa de duas horas. Não reservou um dia para testá-la nem perguntou depois. A promessa circulou em relatórios como se fosse um fato. A pergunta que a direção pode fazer a todos os sistemas cabe em uma linha, e a resposta não aceita adjetivo: "quando foi a última vez que alguém viu este voltar, e quanto levou?". Vale fazê-la em um tom que permita ouvir "nunca". A primeira pessoa a responder com a verdade vai ser observada por todas as outras.

## O plano em branco, para a segunda-feira
| | Dias 1 a 30 | Dias 31 a 60 | Dias 61 a 90 |
|---|---|---|---|
| Pergunta do período | | | |
| Pessoas a ouvir | | | |
| O que faço | | | |
| O que fica pronto, e quem confere | | | |
| Só sigo se | | | |
| Não mexo em, por quê, até quando | | | |

Comece pela última linha. Depois marque no calendário, hoje, a data do primeiro ensaio de volta. É a única coisa do plano que nunca vai parecer urgente.
