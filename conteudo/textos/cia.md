# ideia
## A mesma palavra, três definições, e a diferença aparece no pior dia
A folha da Ponto Firme usou três perguntas de gente comum. As normas usam frases mais curtas, e elas não dizem a mesma coisa.

| Propriedade | Norma internacional | Governo dos Estados Unidos | Autoridade brasileira |
|---|---|---|---|
| Confidencialidade | não ser revelada a quem não tem autorização | preservar as restrições de acesso e divulgação, inclusive para proteger a privacidade | dado pessoal não disponível nem revelado a quem não tem autorização |
| Integridade | ser **exata e completa** | proteger contra mudança ou destruição **imprópria**; inclui autenticidade e prova de autoria | não ser modificada ou destruída sem autorização **ou por acidente** |
| Disponibilidade | acessível e utilizável quando pedida | acesso **em tempo** e **confiável** | acessível e utilizável, sob demanda, por quem tem autorização |

A primeira coluna é a redação da ISO, como a citam Björn Lundgren e Niklas Möller [@lundgren2017]. A segunda vem da lei que a FIPS 199 repete [@fips199, p. 2]. A terceira é do regulamento de incidentes da ANPD, de 2024 [@anpd2024, art. 3º].

Leia a linha do meio. A cota de Rui passou de 10 para 100. Suponha que Duda, autorizada, tenha digitado errado. Pela ISO, a integridade se perdeu: o número não é exato. Pela definição americana de perda, que fala em modificação **não autorizada** [@fips199, p. 2], a resposta é discutível. Pela brasileira, o acidente está dentro. Três equipes sérias, três respostas. **Antes de classificar um incidente, escreva qual definição a sua folha usa.** Esta aula usa a da ANPD, por ser a que obriga quem trata dado pessoal no Brasil.

::: definicao Incidente, no sentido desta aula
Um evento adverso **confirmado** que tira de um dado ao menos uma das propriedades. O regulamento brasileiro lista quatro: confidencialidade, integridade, disponibilidade e **autenticidade** [@anpd2024, art. 3º, XII]. A quarta diz respeito à origem: o dado veio de quem parece ter vindo. O governo americano a guarda dentro da integridade.
:::

## De onde veio o trio
Ninguém o inventou em um dia, e os textos mostram a construção.

**1972 e 1975: três violações.** Jerome Saltzer e Michael Schroeder, em um artigo que ainda se lê com proveito, contam que especialistas acharam útil separar três danos: alguém **lê** o que não devia, alguém **modifica** o que não devia, alguém **impede o uso** de quem podia. Eles citam o relatório de James Anderson, de 1972, como exemplo dessa separação [@saltzer1975]. As três palavras de hoje não estão lá como trio. A ideia está inteira, e pelo avesso: eles nomeiam o que dá errado.

**1977: os três nomes juntos.** Um encontro de auditores organizado pelo órgão americano de padrões definiu segurança de computadores como a proteção de dados e recursos do sistema contra ameaças acidentais e deliberadas à **confidencialidade, integridade e disponibilidade** [@nbs1977, p. 11-4]. É o texto mais antigo com o trio que encontramos nesta busca. Repare em dois detalhes que se perderam no caminho. A definição nasceu entre **auditores**, e não entre quem combatia invasores. E ela falava de acidente.

**1987: o comércio protesta.** David Clark e David Wilson observam que a discussão da época girava em torno de esconder. O governo americano tinha um livro inteiro de critérios para guardar segredo. Para bancos e empresas, escrevem, a preocupação principal é outra: impedir fraude e erro. E os mecanismos para isso são **diferentes** [@clark1987, p. 184-185].

**2004: a tabela.** A FIPS 199 transformou o trio em formulário. Cada tipo de informação ganha um impacto baixo, médio ou alto em cada propriedade [@fips199, p. 2-3]. É dela a tabela que a Ponto Firme adotou.

```svg alt="Linha do tempo vertical: 1975, três violações; 1977, os três nomes juntos em um encontro de auditores; 1987, integridade primeiro no comércio; 2004, três notas por informação; 2024, quatro propriedades na regra brasileira" legenda="Leia de cima para baixo. A lista não foi inventada de uma vez: cada passo respondeu a quem usava, primeiro quem guardava segredo, depois quem fechava contas."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><path d="M84 30V286" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="84" cy="40" r="8" fill="#6aaeff"/><text x="66" y="45" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">1975</text><text x="104" y="42" font-size="15" text-anchor="start" fill="#e6edf3">três violações: ler, mudar, impedir</text><text x="104" y="62" font-size="15" text-anchor="start" fill="#a9b7c6">Saltzer e Schroeder</text><circle cx="84" cy="98" r="8" fill="#34d399"/><text x="66" y="103" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">1977</text><text x="104" y="100" font-size="15" text-anchor="start" fill="#e6edf3">os três nomes juntos</text><text x="104" y="120" font-size="15" text-anchor="start" fill="#a9b7c6">encontro de auditores, NBS</text><circle cx="84" cy="156" r="8" fill="#facc15"/><text x="66" y="161" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">1987</text><text x="104" y="158" font-size="15" text-anchor="start" fill="#e6edf3">no comércio, integridade primeiro</text><text x="104" y="178" font-size="15" text-anchor="start" fill="#a9b7c6">Clark e Wilson</text><circle cx="84" cy="214" r="8" fill="#c084fc"/><text x="66" y="219" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">2004</text><text x="104" y="216" font-size="15" text-anchor="start" fill="#e6edf3">três notas para cada informação</text><text x="104" y="236" font-size="15" text-anchor="start" fill="#a9b7c6">FIPS 199</text><circle cx="84" cy="272" r="8" fill="#fb8b8b"/><text x="66" y="277" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">2024</text><text x="104" y="274" font-size="15" text-anchor="start" fill="#e6edf3">quatro propriedades na regra do Brasil</text><text x="104" y="294" font-size="15" text-anchor="start" fill="#a9b7c6">ANPD</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M84 30V286"/></circle></svg>
```

A ordem das letras em inglês, C, I, A, sobrevive como se fosse ordem de importância. Ela não é. O guia do NIST para sistemas industriais diz que programas de segurança da informação costumam pensar nessa ordem, e que uma fábrica pensa em outra: **segurança das pessoas** primeiro, depois disponibilidade, integridade e confidencialidade [@nist80082, p. 37].

## Integridade são duas coisas, e só uma o computador confere
Clark e Wilson fazem uma distinção que vale o artigo inteiro. Há a **consistência interna**: os números do sistema fecham entre si. E há a **consistência externa**: o que o sistema diz corresponde ao mundo. Um computador confere a primeira. A segunda ele não enxerga, porque não tem olhos na prateleira [@clark1987, p. 186-187].

Para a primeira, a contabilidade criou a **transação bem formada**: ninguém altera um saldo à mão; só por operações que mantêm a conta fechada e deixam registro. Antes do computador, quem escriturava era instruído a escrever a tinta e a corrigir com lançamento novo, em vez de apagar. Para a segunda, criou a **separação de funções**: quem compra, quem recebe e quem paga são pessoas diferentes. O erro passa a exigir combinação entre elas [@clark1987, p. 186-187].

Volte à cota de Rui. Quem achou o erro foi ele, porque a conta não fechava com a **dele**. O sistema estava coerente consigo mesmo. A segunda pessoa era o controle, sem ninguém ter planejado.

## Quem acha que o trio está errado
**Falta e sobra.** Lundgren e Möller, filósofos, tratam o trio como definição e a testam com contraexemplos. Um cofre com trava de tempo é seguro **porque** nega acesso, e a disponibilidade falha. Logo, ela não é necessária. Um funcionário com acesso autorizado decide entregar documentos a terceiros e é parado a caminho. Nenhuma das três propriedades se perdeu, e houve uma quebra. Logo, o trio não é suficiente. A proposta deles é medir pelo **acesso apropriado**: cada pessoa tem o acesso certo, nem mais nem menos, para uma parte interessada determinada [@lundgren2017].

**É uma peça de algo maior.** Algirdas Avižienis e colegas, da área de sistemas confiáveis, descrevem a segurança como a combinação de confidencialidade, integridade e disponibilidade, esta última **só para ações autorizadas**. Duas das três também pertencem à confiabilidade, ao lado de ausência de dano e facilidade de manutenção [@avizienis2004, p. 5 da versão preliminar]. Quem cuida de falhas e quem cuida de ataques trabalha sobre os mesmos atributos, com equipes separadas.

**Serve, se for lido com largueza.** Spyridon Samonas e David Coss reveem a história e concluem que o trio continuará no centro da prática, porque os acréscimos propostos desde os anos 2000 cabem em uma leitura mais ampla dele [@samonas2014].

Os três têm razão sobre coisas diferentes. Como **definição**, o trio falha. Como **lista de perguntas para depois de um incidente**, ele funciona, e é assim que esta aula o usa. A pergunta que ele não faz é a de Lundgren e Möller: seguro **para quem**?

## Vizinhos com que se confunde
- **Ameaça.** O trio diz o que se perdeu. As seis letras de [aula:ameaca] ajudam a imaginar como poderia se perder.
- **Privacidade.** Um dado pode estar bem guardado e ser usado para o que a pessoa nunca aceitou. Veja [aula:lgpd].
- **Consistência e disponibilidade em bancos distribuídos.** O teorema usa palavras parecidas para outra escolha. Está em [aula:cap].
- **Cifra e chaves.** Um dos meios, com aula própria: [aula:cripto].

O que fica aqui: **achar a propriedade perdida, escolher o reparo por ela e perceber quando proteger uma estraga outra.**

# imagine
## O armário tem uma dona, e ela não está na sala
**Onde acerta.** O mesmo armário perde de três jeitos, e cada um pede um conserto diferente. A fechadura melhor ajuda o primeiro e pode atrapalhar o terceiro. O conflito já está ali.

**Onde engana.** Quando o papel some, dá para notar. O dado copiado continua no lugar. A confidencialidade é a única das três cuja perda **não deixa falta**. E o papel trocado tem outra letra, outra tinta. O número trocado tem a mesma fonte dos vizinhos.

**O que esconde.** Um armário é um lugar. Um dado mora em vários: no sistema, na cópia de segurança, na planilha de Celeste, no telefone de quem fotografou a tela. Consertar o armário não conserta as cópias. E a analogia não diz de quem é a ata. A associação guarda; as moradoras são as pessoas de quem ela fala. Se a ata vaza, quem perde o emprego ou a paz não é o armário.

# preveja
## "Segurança é não vazar"
Você contou três propriedades no incidente 4. Quase todo mundo começa por uma. A palavra "vazamento" virou sinônimo de incidente, e o cadeado virou o símbolo de tudo. O costume tem história: os primeiros critérios vieram de quem guardava segredo militar, e a crítica de Clark e Wilson é justamente que o comércio herdou uma régua feita para outra pergunta [@clark1987, p. 184-185].

O preço do costume é medir só o que assusta. Dois dos quatro incidentes da Ponto Firme não expuseram nada. Um relatório que conta vazamentos diria que a cooperativa teve metade dos problemas que teve.

## "Temos cópia de segurança, então a disponibilidade está resolvida"
Faça um palpite antes de ler. Entre as organizações públicas federais do Brasil, quantas testam se a cópia volta?

O Tribunal de Contas da União perguntou a 422 delas, entre 2020 e 2021, e 410 responderam:

- **74,6%** não tinham política de cópia aprovada formalmente [@tcu2021, p. 46].
- **52,7%** não faziam nenhum teste de volta [@tcu2021, p. 17].
- **60,2%** não mantinham ao menos uma cópia fora do alcance da rede. O número inclui 25 que declararam não fazer cópia nenhuma [@tcu2021, p. 22].

São respostas dos próprios órgãos, com documentos anexados. É razoável supor que a realidade não seja melhor que o declarado. A última linha é a mais séria. Um intruso que alcança o sistema pela rede alcança também a cópia que está na mesma rede.

E quando o ataque vem? Hannah Neprash e colegas reuniram 374 ataques de extorsão contra serviços de saúde nos Estados Unidos, de 2016 a 2021. Em **um de cada cinco**, há registro de que os dados voltaram da cópia. A proporção caiu com o tempo: 35% dos ataques em 2016, 14% em 2021 [@neprash2022]. "Há registro" pesa na frase: a ausência de relato não prova que a volta falhou. A direção é que preocupa.

## "Falta de sistema é transtorno, e não dano"
Aqui os estudos discordam, e a discordância ensina.

Saira Ghafur e colegas olharam os hospitais ingleses na semana do ataque WannaCry, em maio de 2017. Os hospitais infectados tiveram cerca de 6% menos internações por dia. Mortes no pronto-socorro **não aumentaram**. Os próprios autores chamam a mortalidade de medida grosseira do dano [@ghafur2019].

Hannah Neprash, Claire McGlave e Sayeh Nikpay cruzaram ataques a hospitais americanos com os registros de atendimento do seguro público de idosos. O movimento caiu de 17% a 24% na primeira semana. Entre pacientes que **já estavam internados** quando o ataque começou, a morte no hospital aumentou de **34% a 38%** [@neprash2026].

As duas coisas podem ser verdade. O primeiro estudo mede todo mundo que chegou ao pronto-socorro, em um ataque que durou poucos dias. O segundo mede quem não podia ir para outro lugar, em muitos ataques. A lição para qualquer sistema: **pergunte por quem não tem alternativa**. A média do serviço não fala por essa pessoa. Do segundo estudo lemos só o resumo, e a porcentagem é relativa: ela diz quanto o risco cresceu, e não qual era.

## "Mais segurança nunca faz mal"
Sung Choi, Eric Johnson e Christoph Lehmann acompanharam 3.025 hospitais americanos entre 2012 e 2016. Compararam os que tiveram violação de dados com os outros, antes e depois. Nos três anos seguintes à violação, o tempo entre a chegada e um exame de urgência subiu até 2,7 minutos, e a morte em 30 dias, em um grupo de pacientes graves, subiu até 0,36 ponto percentual [@choi2019].

A explicação dos autores é o **conserto**: medidas novas de segurança que atrasam quem atende. Eles não observaram as medidas. Observaram o tempo e a violação. Pode haver outra causa ligada às duas coisas, e a técnica usada reduz essa dúvida sem eliminá-la. Lemos o resumo. Fica o aviso, forte o bastante para mudar uma reunião: a reação a uma perda de confidencialidade pode cobrar em disponibilidade, e a conta chega em outro setor.

## "Se quem mudou tinha permissão, a integridade está preservada"
É a previsão mais confortável para quem administra acesso. O caso do correio britânico, na próxima parte, a desmonta. Um sistema pode mudar números com permissão, por defeito, durante anos, e convencer um tribunal de que quem está errado é a pessoa.

# rodar
## Quatro casos com relatório oficial, uma folha só
A Ponto Firme juntou quatro incidentes em uma folha. Vamos fazer o mesmo com quatro casos reais, contados por documentos públicos. Leia a tabela antes das histórias e tente preencher a última coluna de cabeça.

| Caso | Alguém viu? | Alguém mudou? | Alguém ficou sem? |
|---|---|---|---|
| Serviço de saúde da Irlanda, 2021 | sim | sim, os arquivos foram cifrados | sim |
| Correio britânico, a partir de 2000 | não é a questão | **sim, o próprio sistema** | não |
| Atualização de segurança com defeito, 2024 | não | não há sinal nas fontes lidas | **sim** |
| Diário oficial de Feira de Santana, 2025 | **sim** | não | não, o acesso sobrou |

Só o primeiro teve um atacante. Nos outros três, o dano veio de dentro: um defeito, uma proteção, uma publicação.

## Irlanda: as três propriedades voltam em prazos diferentes
Em 14 de maio de 2021, o serviço público de saúde da Irlanda descobriu que um grupo tinha cifrado parte de seus computadores e copiado dados. O pedido foi de quase 20 milhões de dólares, e não foi pago. O auditor-geral do país contou o que aconteceu depois [@irlanda2022, p. 157].

**A disponibilidade caiu mais do que o ataque derrubou.** Para conter o avanço, o serviço **desligou a rede inteira**, em cerca de quatro mil locais. O desligamento atingiu todos os sistemas, com arquivos cifrados ou não [@irlanda2022, p. 157]. A decisão era defensável, e foi uma troca consciente: menos uso agora, para perder menos do resto. Cinco centros pararam a radioterapia. Imagens antigas ficaram inacessíveis [@irlanda2022, p. 161].

**A volta não esperou a cópia de segurança.** Os sistemas teriam de voltar de discos e fitas, um a um, e isso levaria muito mais tempo do que usar a ferramenta de decifrar, que os próprios atacantes publicaram uma semana depois [@irlanda2022, p. 157, 163]. A recuperação completa levou **130 dias** [@irlanda2022, p. 159]. Uma auditoria interna de 2019 já tinha apontado a falta de um padrão para cópia e volta [@irlanda2022, p. 163].

**A integridade ficou para o fim, e doeu calada.** Durante semanas, equipes anotaram em papel. Sem os avisos automáticos, parte das informações pode não ter sido registrada. Depois, alguém precisou digitar tudo e conferir se estava completo. O serviço relatou que **alguns dados são irrecuperáveis** [@irlanda2022, p. 161].

**A confidencialidade não voltou.** O serviço obteve uma ordem judicial que proíbe compartilhar os dados. Em agosto de 2022, quinze meses depois, as pessoas cujos dados foram levados **ainda não tinham sido avisadas** [@irlanda2022, p. 165].

É o incidente 4 da Ponto Firme, em escala de país. A linha do tempo mostra o que a folha não mostrava: cada propriedade tem o seu relógio.

```svg alt="Três barras de recuperação na Irlanda: o uso voltou em 130 dias; a verdade voltou em parte, com dados irrecuperáveis; o segredo não volta" legenda="Cada propriedade tem o seu relógio. A primeira barra acaba. A segunda acaba em pedaços. A terceira segue para a direita, sem fim. Só a de cima tem comprimento medido."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">dias desde 14 de maio de 2021</text><path d="M120 40V214" stroke="#a9b7c6" stroke-width="2"/><text x="110" y="75" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">Uso</text><text x="110" y="131" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">Verdade</text><text x="110" y="187" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">Segredo</text><rect x="120" y="56" width="67.6" height="28" rx="4" fill="#facc15"/><text x="196" y="76" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">130 dias</text><rect x="120" y="112" width="67.6" height="28" rx="4" fill="#6aaeff"/><rect x="187.6" y="112" width="90" height="28" rx="4" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 5"/><text x="286" y="132" font-size="15" text-anchor="start" fill="#6aaeff">parte não volta</text><rect x="120" y="168" width="244" height="28" rx="4" fill="#fb8b8b"/><path d="M364 168l18 14l-18 14z" fill="#fb8b8b"/><text x="242" y="188" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">não volta</text><text x="200" y="238" font-size="15" text-anchor="middle" fill="#e6edf3">aviso às pessoas: ainda não dado</text><text x="200" y="260" font-size="15" text-anchor="middle" fill="#e6edf3">quinze meses depois</text></svg>
```

## O correio britânico: o sistema que mentia sem invasor
Desde 2000, as agências do correio do Reino Unido registram o caixa em um sistema chamado Horizon. Quando ele dizia que faltava dinheiro, a pessoa responsável pela agência tinha de repor. Muitas foram processadas.

Elas reclamaram quase desde o começo. A empresa respondia que o sistema era robusto e que nem ela nem a fornecedora podia mudar um registro sem a agência saber. Em 2019, um juiz examinou as duas afirmações. Concluiu que a primeira versão do sistema **não era nem remotamente robusta**, pelo número e pelo tipo de defeitos encontrados [@bates2019, § 975]. E que a edição de transações sem conhecimento da agência **era possível**: as declarações em contrário eram, nas palavras dele, factualmente erradas [@bates2019, § 522-523].

O inquérito público, em 2025, mediu a consequência. Muitas centenas de pessoas foram condenadas por crimes que não cometeram, e muitos milhares foram responsabilizadas por perdas que **não existiam** [@horizon2025, § 1.9].

Ponha isso nas três perguntas. Ninguém roubou dado. O sistema quase nunca caiu. A propriedade perdida foi a integridade, dos dois modos que Clark e Wilson separaram. A conta interna falhava por defeito. E a correspondência com o mundo, o dinheiro na gaveta, **não tinha um segundo olho aceito**: quando a pessoa dizia "aqui não falta nada", o sistema valia mais que ela.

A cota de Rui, na Ponto Firme, é a versão pequena. A diferença é que alguém acreditou nele.

## Uma proteção que tirou o uso
Em 19 de julho de 2024, a empresa CrowdStrike distribuiu uma atualização de conteúdo para o programa de segurança que ela instala em computadores Windows. O arquivo esperava 21 campos, e o programa fornecia 20. A leitura do campo que não existia derrubou o sistema operacional [@crowdstrike2024, p. 2]. Dez dias depois, cerca de 99% dos sensores estavam de novo em contato [@crowdstrike2024, p. 1].

Nenhum segredo se perdeu, pelo que o relatório descreve. O que parou os computadores foi um **controle**, com privilégio alto, atualizado depressa porque as ameaças mudam depressa. A mesma pressa que protege as duas primeiras propriedades expôs a terceira. O caminho técnico do defeito e as mudanças prometidas estão em [aula:aposincidente].

Guarde a pergunta que falta em muitas compras: **se este produto de segurança falhar, o que para junto?**

## Feira de Santana: quando todo mundo consegue ler
Em 20 de setembro de 2025, o diário oficial de um município da Bahia publicou uma lista ligada à suspensão de um benefício de transporte. Ela trazia o nome completo de mais de 600 pessoas junto com um dado de saúde. A edição ficou poucas horas no ar [@anpd2026, item 5.2, 7.98].

O relatório de instrução da ANPD, de outubro de 2026, trata o fato como incidente por perda de confidencialidade [@anpd2026, item 5.5]. Ele propõe advertências com medidas de correção, entre elas uma **etapa de avaliação antes de publicar** no diário e a elaboração de relatórios de impacto [@anpd2026, item 8.21, 8.23]. É a proposta de quem instruiu o processo. Não lemos a decisão final.

O caso interessa por um motivo a mais. Um diário oficial existe para que todos leiam. A publicidade é a missão dele, e disponibilidade é virtude. O defeito foi usar o canal mais disponível de todos para um dado que pedia o contrário. Tirar do ar em poucas horas restaurou a página, e não o segredo.

## Quanto mais cópias, mais lugares para vazar
Os casos sugerem que as propriedades brigam. Dá para medir uma das brigas. Suponha que, no dia em que você precisa, cada lugar que guarda o dado tenha 5% de chance de estar fora. E que, em um ano, cada lugar tenha 2% de chance de ser exposto. Os lugares falham sem relação entre si. Os números são inventados.

Há dois jeitos de espalhar. **Copiar**: qualquer lugar sozinho devolve o dado inteiro, e qualquer lugar sozinho o entrega. **Partir**: o dado vira pedaços, e são precisos alguns juntos para reconstruir. Adi Shamir mostrou em 1979 como partir um dado de modo que menos pedaços que o combinado **não digam nada** sobre ele. Ele já via o ganho duplo: o esquema continua útil depois de acidentes que destroem metade das partes e de falhas que expõem quase todas as outras [@shamir1979].

```python rodar
from math import comb

FORA = 0.05
VAZA = 0.02


def ao_menos(k, n, chance):
    return sum(comb(n, i) * chance**i * (1 - chance) ** (n - i) for i in range(k, n + 1))


print("arranjo            sem uso    exposto")
for nome, k, n in (
    ("1 lugar", 1, 1),
    ("2 cópias", 1, 2),
    ("3 cópias", 1, 3),
    ("5 cópias", 1, 5),
    ("2 de 3 partes", 2, 3),
    ("3 de 5 partes", 3, 5),
    ("5 de 5 partes", 5, 5),
):
    sem_uso = 1 - ao_menos(k, n, 1 - FORA)
    exposto = ao_menos(k, n, VAZA)
    print(f"{nome:14} {sem_uso:10.3%} {exposto:10.3%}")
```

Leia as três primeiras linhas. Cada cópia nova derruba a falta e aumenta a exposição, quase na mesma medida em que se somam os lugares. É a briga em estado puro. Agora leia "2 de 3 partes". A falta caiu de 5% para 0,7%, **e** a exposição caiu de 2% para 0,1%. O arranjo ganhou dos dois lados.

A última linha mostra o exagero: exigir as cinco partes quase elimina a exposição e deixa o dado inacessível em mais de um dia a cada cinco.

A lição não é que todo mundo deva partir segredos. É que o conflito entre propriedades é, muitas vezes, conflito **entre dois arranjos**, e não uma lei. O preço apareceu em outro lugar: complexidade, mais peças para operar, e gente que saiba juntar as partes às três da manhã. E a premissa de lugares independentes é forte. Três servidores com a mesma senha são um lugar só.

## A cópia que ajuda a disponibilidade pode não ajudar a integridade
Rui não sabe desde quando a cota está errada. A pergunta muda o papel da cópia. Para uma queda, serve a de ontem. Para um erro calado, a de ontem **traz o erro junto**. É preciso uma cópia anterior a ele.

```python rodar
PLANOS = {
    "7 diárias": set(range(1, 8)),
    "30 diárias": set(range(1, 31)),
    "7 diárias, 4 semanais, 12 mensais": (
        set(range(1, 8)) | {7 * s for s in range(1, 5)} | {30 * m for m in range(1, 13)}
    ),
}

for nome, idades in PLANOS.items():
    print(nome, "-", len(idades), "cópias")
    for descoberta in (2, 10, 45, 200):
        limpas = [i for i in idades if i >= descoberta]
        if limpas:
            volta = min(limpas)
            fim = f"volta {volta} dias"
        else:
            fim = "nenhuma cópia limpa"
        print(f"  erro visto após {descoberta:3} dias: {fim}")
```

O terceiro plano guarda 22 cópias, menos que o segundo, e é o único que sobrevive a um erro descoberto depois de um mês. O preço está no número da direita: voltar 60 dias quer dizer refazer dois meses de lançamentos corretos. Na prática, ninguém volta tudo. A cópia antiga serve de **testemunha**, para descobrir o valor certo e corrigir só o que mudou.

Daí sai uma regra para a Ponto Firme: **o tempo de guarda se escolhe pelo tempo que um erro demora a ser visto**, e não pelo tamanho do disco. Celeste confere as cotas toda sexta. Com essa conferência, sete dias quase bastariam. Sem ela, doze meses são pouco.

Guardar por mais tempo também cobra em segredo: a cópia de um ano atrás tem as sócias que saíram. A lei pede motivo e prazo para isso. O assunto está em [aula:lgpd].

## A folha da Ponto Firme, um ano depois
A cooperativa tinha 6 mil reais e três controles que somavam 9. Escolheu limitar a leitura e registrar as mudanças de cota, por 5 mil, e usou os mil que sobraram para **um** ensaio de volta da cópia, em vez de doze. Os números e o desfecho são inventados.

O ensaio aconteceu em março. A cópia voltou em seis horas, e Duda descobriu que a lista de senhas necessária para abri-la estava dentro da própria cópia. Sem o ensaio, a descoberta ficaria para o dia da próxima extorsão. A correção custou uma folha de papel em um envelope, na casa de duas pessoas.

O registro de mudanças pagou-se em maio. Celeste viu uma cota subir de 12 para 21, às dez da noite, pela conta de Marli. Não era fraude. Era uma inversão de algarismos. Com autora e hora, a conversa durou um minuto.

A leitura limitada criou o problema do ano. No dia da entrega de tecidos, ninguém do corte conseguia ver o telefone das sócias. Rui ligou para Duda, que passou a lista **por mensagem**, e a confidencialidade se perdeu do modo mais comum: alguém ajudando. A equipe não culpou ninguém. Criou uma tela só com nome e telefone, para quem está de plantão.

| Propriedade | Evita | Percebe | Traz de volta |
|---|---|---|---|
| Confidencialidade | tela com o mínimo por função | quem leu, por amostra, todo mês | não traz: avisar e apoiar |
| Integridade | limites e segunda pessoa em mudança grande | conferência de sexta | valor anterior, pelo registro |
| Disponibilidade | folha impressa na véspera da assembleia | alguém testa o acesso à tarde | cópia ensaiada, chave fora dela |

A equipe também refez as notas de impacto, **duas vezes**. Na primeira, pensando na cooperativa. Na segunda, na sócia de quem o dado fala. O telefone na lista de sócias tinha nota 2 em confidencialidade para a cooperativa: seria embaraçoso. Para uma sócia que se mudou para fugir de alguém, a nota é 3, e com folga. Ficou a maior das duas. Nenhuma fórmula teria achado essa diferença. Foi preciso que alguém na sala conhecesse o caso, sem dizer de quem era.

São nove casas, e nenhuma cooperativa pequena preenche todas no primeiro ano. A tabela serve para **ver o buraco**. A tentação é gastar tudo na primeira coluna. Nos quatro casos do começo desta parte, o tamanho do dano foi decidido em boa medida pelas outras duas. A casa vazia mais instrutiva é a da direita, em cima: para a confidencialidade não existe volta, e o dinheiro precisa entrar antes.

# linhas
## A linha 1 pergunta por pessoas, e cada resposta tem um tipo de prova
"Alguém viu? Alguém mudou? Quem precisava ficou sem?" As três parecem iguais na forma. São muito diferentes no que se pode **provar**.

- **Ficou sem** se prova com um relógio e uma reclamação.
- **Mudou** se prova comparando com alguma coisa: outra cópia, outra pessoa, uma conta que devia fechar.
- **Viu** não se prova olhando o dado. Ele está igual.

Essa diferença tem uma teoria, e ela explica por que a frase "não há indício de vazamento" diz tão pouco.

## Nenhuma execução, sozinha, mostra que o segredo está guardado
Imagine um sistema como o conjunto de tudo o que ele pode fazer. Cada coisa que ele faz, do começo ao fim, é uma **execução**. Muitas regras se conferem em uma execução de cada vez. "O saldo nunca fica negativo" é assim: ache uma execução com saldo negativo, e a regra caiu.

Michael Clarkson e Fred Schneider mostram que o segredo não funciona desse modo. Dizer que uma parte não vaza é dizer que o que o público vê **seria o mesmo se o segredo fosse outro**. A frase compara execuções. Eles deram nome a esse tipo de exigência, que fala do conjunto e não de cada membro: **hiperpropriedade** [@clarkson2010, p. 1157-1158]. O programa abaixo tem dois sistemas com as mesmas respostas possíveis.

```python rodar
from itertools import product


def quieto(segredo, sorte):
    return "ok" if sorte else "tente de novo"


def falante(segredo, sorte):
    return "ok" if segredo else "tente de novo"


for sistema in (quieto, falante):
    respostas = {}
    for segredo, sorte in product((0, 1), repeat=2):
        visto = sistema(segredo, sorte)
        respostas.setdefault(segredo, set()).add(visto)
    todas = set().union(*respostas.values())
    print(sistema.__name__)
    print("  respostas que existem:", sorted(todas))
    print("  com segredo 0:", sorted(respostas[0]))
    print("  com segredo 1:", sorted(respostas[1]))
    print("  guarda o segredo:", respostas[0] == respostas[1])
```

Mostre a alguém uma única resposta, "tente de novo". Ela existe nos dois sistemas. Só quem compara o que acontece com o segredo 0 e com o segredo 1 descobre que o segundo entrega tudo. O exemplo é da aula, na linha do que os autores descrevem.

::: teorema O segredo não se confere execução por execução
Seja um critério que aprova um sistema quando cada uma de suas execuções, vista isoladamente, pertence a um conjunto permitido. Nenhum critério desse tipo aprova exatamente os sistemas que guardam um segredo.
:::

::: demonstracao
Suponha que exista, com conjunto permitido $P$. O sistema que responde por sorteio, sem olhar o segredo, guarda o segredo. Então o critério o aprova, e todas as suas execuções estão em $P$. São quatro: segredo 0 ou 1, com resposta "ok" ou "tente de novo".

Tome agora o sistema que responde "ok" quando o segredo é 1 e "tente de novo" quando é 0. As duas execuções dele estão entre aquelas quatro, logo em $P$. O critério o aprova. Mas quem vê a resposta conhece o segredo. Contradição.
:::

O ponto da prova é que **tirar** execuções de um sistema seguro pode deixá-lo inseguro. Os autores chamam atenção para isso: escolher uma entre as opções que o projeto deixou abertas preserva regras comuns e pode destruir o segredo [@clarkson2010, p. 1158-1159].

Três consequências para a segunda-feira. O **registro de acessos** mostra quem leu, e não o que se podia deduzir. Um **teste** que roda uma vez não verifica segredo; é preciso rodar pares que só diferem no segredo e comparar. E "não encontramos evidência de acesso" só vale alguma coisa acompanhado de "e teríamos encontrado, porque registramos isto e aquilo".

## O único sensor do segredo pode ser uma pessoa com medo
O programa mostrou que olhar o dado não revela se ele foi visto. Na vida real, às vezes existe alguém que sabe. A cena é composta e fictícia, com números inventados.

**Terça, 16h22.** Tainá compra madeira e ferragens para uma fábrica de móveis. Trabalha lá há sete meses. Acabou de digitar a senha em uma página que parecia o portal de um fornecedor. A página piscou e voltou ao começo. Ela entendeu na hora.

Atrás dela há um cartaz: "estamos há 19 dias sem cliques perigosos". No mês passado, o contador voltou a zero, e o nome do colega que clicou foi dito na reunião geral. Em tom de brincadeira. Ele riu.

Tainá troca a senha, fecha o computador e vai para casa.

**Quarta, 11h10.** Ela conta a Renan, na fila do café. Ele diz: "vamos lá agora, eu vou com você".

### O que mudou em 18 horas e 48 minutos

| Propriedade | Se ela tivesse contado às 16h30 | Quando contou |
|---|---|---|
| Confidencialidade | Encerrar as sessões abertas; talvez nada tivesse saído | A conta dela lê a pasta com documentos de 340 funcionários. O registro detalhado guarda 12 horas. Não dá para afirmar que foi aberta, nem que não foi |
| Integridade | Nada tinha mudado | Às 19h05, a conta bancária de um fornecedor foi trocada no cadastro. O pagamento sai na sexta: **dá tempo** de desfazer |
| Disponibilidade | Intacta | Intacta |

Leia a última coluna de cima para baixo. O que era segredo virou uma dúvida que não se resolve mais. O que era verdade ainda se conserta, porque ela falou na quarta, e não na sexta à noite. **Contar tarde ainda valeu muito.** Foi a primeira frase que Edmar, responsável pela segurança, disse a ela.

Trocar a senha foi um bom reflexo e não encerrou as sessões já abertas. Ela não tinha como saber. Quem sabia é quem ela teve medo de chamar.

### O cartaz tinha boa intenção
Edmar pôs o cartaz em março. Queria que o assunto existisse no galpão, e não só na sala dele. Os números o animavam: os cliques conhecidos caíram de 14 para 1 por mês. Ele os levou à direção.

Na quarta à tarde, ele olha a outra coluna. Os **avisos** de mensagem suspeita caíram de 40 para 6. Os cliques caíram, ou as pessoas pararam de contar? Os dois números não permitem separar. O indicador que ele mostrou à direção melhora quando alguém esconde.

O dono da fábrica tem um interesse legítimo e apressado: quer saber quem foi, porque há 340 pessoas com documentos em jogo. Tainá está a dois meses de ser efetivada. Renan, que a acompanhou, agora também tem o nome no caso.

### O que os estudos sustentam
**Avisar depressa funciona.** Daniele Lain e colegas acompanharam 14.733 funcionários de uma empresa por 15 meses, com oito mensagens falsas de teste para cada um. Quase um terço, 32%, clicou em ao menos uma. Dos avisos que chegaram, cerca de 10% vieram nos primeiros cinco minutos e de 30% a 40% em meia hora [@lain2022, p. 7, 11 da versão no arXiv]. A detecção pelas pessoas funcionou. O treino opcional oferecido a quem errava **não** ajudou: esse grupo clicou mais depois [@lain2022, p. 9-10]. É uma empresa só, e os cliques eram de teste.

**A vergonha cala.** Karen Renaud e colegas pediram a pessoas que tinham causado um incidente que contassem o que sentiram. Culpa e vergonha eram comuns, e a reação da empresa as aliviava ou piorava. Entre os efeitos descritos no estudo está a pessoa perder a voz para admitir o que fez [@renaud2021, p. 9-12 da versão do repositório]. São 124 participantes com respostas aproveitáveis, recrutados na internet: relatos, e não uma medida de quanto se esconde.

### A decisão de Edmar
Ele não dá o nome ao dono naquela tarde. Diz o que a empresa precisa para agir: a hora, a conta, o que ela alcança, o cadastro alterado e o que não se sabe. Se o nome for necessário para apurar, irá a quem apura. A pessoa será avisada antes. O dono fica irritado, e Edmar sai da sala com menos crédito do que entrou.

Na quinta, o cartaz desce. No lugar, uma frase: "clicou? Ligue para o ramal 40. Ninguém perde nada por avisar". Isso tem um preço que ele aceita por escrito. Alguém descuidado, pela terceira vez, também estará protegido. O limite que ele traça é outro: errar e avisar não tem punição. Saber e negar, quando perguntam, terá conversa. E a direção perdeu o único número de segurança que entendia de relance.

A comunicação às 340 pessoas e à autoridade tem regra e prazo próprios, que esta aula mostra adiante. O relógio não espera a certeza sobre a pasta.

::: exercicio Os primeiros dois minutos
Alguém chega à sua mesa, com a voz baixa: "acho que fiz uma besteira ontem". Escreva o que você diz e pergunta nos primeiros dois minutos, na ordem. Diga também uma frase que você teve vontade de dizer e engoliu.
:::
::: solucao
Uma ordem defensável: "Obrigada por vir. Ainda dá para fazer muita coisa. A que horas foi, e o que você digitou ou abriu? Você está com sessão aberta em algum lugar? Vou encerrar tudo agora, na sua frente. Alguém mais sabe? Vou precisar contar o que houve a duas pessoas, e digo a você quem são antes de falar." Frases engolidas: "por que você não veio ontem?" e "tinha treinamento sobre isso".

**Correção, de 0 a 5.** Agradece antes de perguntar (1). Pergunta hora e alcance, que servem para agir (1). Age na frente da pessoa (1). Diz a quem vai contar, sem prometer segredo total (1). Reconhece a frase engolida e por que ela custaria o próximo aviso (1).
:::

**Um degrau acima.** Quem é principal desenha para o aviso atrasado: registro detalhado de 12 horas supõe que as pessoas contem no mesmo dia. A direção pode reler o mês passado. O nome foi dito na reunião geral, todos riram, e ninguém da diretoria disse nada. Foi ali que a fábrica perdeu as 18 horas.

## "Um dia volta" não é promessa
A disponibilidade tem uma armadilha oposta. Bowen Alpern e Fred Schneider separaram dois tipos de exigência. Na de **segurança**, no sentido técnico, algo ruim nunca acontece; se acontecer, há um instante que o mostra, e não tem volta. Na de **vivacidade**, algo bom acaba acontecendo; e nunca se pode dizer, olhando até agora, que ela falhou, porque ainda pode acontecer [@alpern1985, p. 181-182].

"O sistema vai responder" é do segundo tipo. No dia da assembleia, com a sala cheia, ninguém pode provar que a promessa foi quebrada: talvez responda à noite. Ponha um prazo, "responde em até dez segundos", e ela muda de tipo. No décimo primeiro segundo, existe um fato.

Clarkson e Schneider fazem a mesma observação sobre disponibilidade: o tempo máximo de resposta é uma exigência que se confere em cada execução, e o tempo **médio** só se confere no conjunto [@clarkson2010, p. 1188]. É por isso que um contrato com média deixa a assembleia sem ter do que reclamar. Prazos e metas de serviço têm aula própria em [aula:sla].

Os mesmos autores deixam um aviso para quem gosta de tabelas limpas: as três propriedades **não são independentes**, e não há formalização que trate as três de uma vez. Negar a leitura de um valor pode ser descrito como confidencialidade ou como indisponibilidade [@clarkson2010, p. 1188-1189].

```svg alt="Três linhas: ficou sem se prova com o relógio; mudou se prova comparando com outra fonte; foi visto não deixa marca no dado e pede comparar execuções" legenda="A mesma folha, três tipos de prova. A última linha explica por que a frase sem indício de vazamento diz pouco."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><rect x="14" y="14" width="128" height="70" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="78" y="55" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">Ficou sem</text><path d="M146 49L197.0 49.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M206 49L197.0 43.5L197.0 54.5z" fill="#facc15"/><rect x="210" y="14" width="176" height="70" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="298" y="45" font-size="15" text-anchor="middle" fill="#e6edf3">olhe o relógio</text><text x="298" y="67" font-size="15" text-anchor="middle" fill="#e6edf3">um fato prova</text><rect x="14" y="98" width="128" height="70" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="78" y="139" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">Mudou</text><path d="M146 133L197.0 133.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M206 133L197.0 127.5L197.0 138.5z" fill="#6aaeff"/><rect x="210" y="98" width="176" height="70" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="298" y="129" font-size="15" text-anchor="middle" fill="#e6edf3">compare com</text><text x="298" y="151" font-size="15" text-anchor="middle" fill="#e6edf3">outra fonte</text><rect x="14" y="182" width="128" height="70" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="78" y="223" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">Foi visto</text><path d="M146 217L197.0 217.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M206 217L197.0 211.5L197.0 222.5z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M146 217L206 217"/></circle><rect x="210" y="182" width="176" height="70" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="298" y="213" font-size="15" text-anchor="middle" fill="#e6edf3">o dado está igual;</text><text x="298" y="235" font-size="15" text-anchor="middle" fill="#e6edf3">compare mundos</text><text x="200" y="284" font-size="15" text-anchor="middle" fill="#a9b7c6">de cima para baixo, provar fica mais difícil</text></svg>
```

## O que confere a integridade, e o que só parece conferir
Um código de verificação responde "este arquivo é igual ao de ontem?". É útil contra alteração no caminho e contra disco com defeito. Ele não responde "este arquivo está **certo**?". Se a cota errada foi gravada pelo programa, o código dela é perfeito. O registro encadeado, em que cada linha protege a anterior, tem a mesma limitação: ele garante que a mentira não foi mexida.

Quatro conferências, da mais fraca à mais forte, na ordem desta aula:

1. **Forma.** A cota é um número positivo. Pega dedo escorregado, e não pega 100 no lugar de 10.
2. **Relação.** A soma das cotas é igual ao total registrado na ata. Pega a cota de Rui, se o total vier de outro lugar.
3. **Mudança.** Uma cota não cresce dez vezes em um dia sem um pedido ligado a ela. Pega o que é possível e estranho.
4. **Mundo.** Rui confirma a cota dele. É a única que olha para fora.

As três primeiras são do computador e custam pouco. A quarta custa tempo de gente, e por isso se usa por amostra, ou se deixa que cada pessoa veja e conteste o próprio dado. Mostrar o dado à dona dele é, ao mesmo tempo, um direito dela e o melhor detector que a cooperativa tem.

Em sistemas maiores, a mesma ideia vira arquitetura. Uma tese da Universidade Federal de Campina Grande propõe acrescentar ao padrão de publicação e assinatura peças próprias para controlar acesso, **verificar a integridade de dados e de programas** e guardar chaves, e a experimenta com medidores de energia de residências [@silva2019]. A lista mostra o preço: para ter duas propriedades, o desenho ganhou três peças que precisam estar de pé.

## A nota do sistema são três notas
A correção do relatório de Duda foi trocar a média pela maior nota. A regra vale por propriedade: o sistema herda, em **cada uma** das três, o maior impacto entre as informações que guarda [@fips199, p. 4]. O resultado é um trio, e não um número.

::: teorema A média pune quem guarda pouco e absolve quem guarda muito
Um sistema guarda uma informação de impacto alto, 3, e $n$ de impacto baixo, 1. A média é $\dfrac{3+n}{1+n}$, que cai para 1 quando $n$ cresce. O máximo é 3 para qualquer $n$.
:::

::: demonstracao
$\dfrac{3+n}{1+n} = 1 + \dfrac{2}{1+n}$. A fração diminui a cada informação acrescentada e fica tão pequena quanto se queira. O máximo de um conjunto não diminui quando se acrescentam elementos.
:::

Pela média, a forma mais barata de baixar a exigência de proteção do saldo seria cadastrar mais cardápios. Um indicador que melhora quando nada melhorou está errado, por mais que a conta esteja certa.

O máximo também tem custo. Ele trata o sistema de cardápios e saldos como todo crítico. E esconde a **soma**: mil endereços de impacto baixo, juntos, podem virar uma lista de impacto alto. O regulamento brasileiro reconhece isso quando põe os dados "em larga escala" entre os critérios de risco relevante [@anpd2024, art. 5º, VI]. A nota por informação, sozinha, não vê o agregado. Pergunte: **o que alguém faria com tudo isto junto?**

No setor financeiro, a exigência é escrita com as três palavras. A resolução do Conselho Monetário Nacional manda que a política de segurança cibernética busque assegurar confidencialidade, integridade e disponibilidade dos dados e dos sistemas, e que a instituição verifique se o fornecedor de nuvem assegura as três **e a recuperação** [@cmn4893, art. 2º, 12]. A quarta palavra é um bom acréscimo. Ela transforma uma qualidade em um ato que se pode pedir para ver.

## Escreva a exigência de modo que alguém possa reprová-la
As notas de 1 a 3 escolhem onde trabalhar. Elas não dizem quando o trabalho acabou. Para isso, cada nota 3 vira uma frase com medida. O jeito de escrever cenários assim está em [aula:atributos]; aqui estão três, para o saldo das cotas.

| Propriedade | Frase vaga | Frase que se pode reprovar |
|---|---|---|
| Confidencialidade | "acesso restrito" | só tesouraria e a própria sócia leem um saldo; na lista de leituras de março, sorteadas 20, nenhuma é de outra pessoa |
| Integridade | "dados confiáveis" | toda mudança tem autora e hora; a soma das cotas bate com a ata toda sexta; um erro plantado de propósito é achado em até 7 dias |
| Disponibilidade | "alta disponibilidade" | na assembleia, 10 segundos por consulta; em outro dia, volta em até 8 horas, com perda de no máximo um dia de lançamentos |

Leia a segunda linha. **Plantar um erro** em ambiente de teste, ou combinado com a tesouraria, é o ensaio que falta à integridade. Quase todo mundo já ouviu falar em testar a volta da cópia. Pouca gente testa se alguém perceberia.

A frase da confidencialidade é a mais fraca das três, e a teoria desta parte explica o motivo. Ela confere **leituras registradas**. Não alcança a foto da tela, nem o que se deduz do que é público. Escreva essa limitação ao lado dela.

## A linha 5, e a ordem do reparo
"Copiou, trancou, pediu dinheiro." O incidente tirou as três. O reparo não acontece nas três ao mesmo tempo, e a ordem natural engana. A pressão é toda pela disponibilidade: a sala está cheia. Mas restaurar sem saber quando o intruso entrou pode trazer de volta o que ele deixou. E restaurar por cima apaga o que contaria a história.

Uma ordem defensável, desta aula: (1) **estancar** o que ainda está saindo ou mudando, mesmo que isso derrube o uso; (2) **atender à mão** quem não pode esperar; (3) **escolher a cópia** por quando o erro ou o intruso entrou, e não pela mais nova; (4) **conferir** uma amostra contra uma fonte de fora; (5) **avisar** as pessoas cujos dados saíram, sem esperar o fim dos outros passos. O passo 5 costuma ficar por último porque nele ninguém reclama ainda.

# quebre
## Proteger uma pode quebrar outra
A média de Duda errava ao juntar propriedades que não se misturam. O erro seguinte é tratá-las como aliadas. Cada controle empurra uma para cima e, com frequência, outra para baixo.

| Controle | Ajuda | Pode ferir | Sinal de que feriu |
|---|---|---|---|
| Entrada com mais passos | confidencialidade | disponibilidade | gente que deixa a tela aberta |
| Cifrar o disco e as cópias | confidencialidade | disponibilidade | ninguém sabe onde está a chave |
| Mais cópias | disponibilidade | confidencialidade | cópia esquecida em um fornecedor |
| Guardar cópias por anos | integridade | confidencialidade | dado de quem já pediu para sair |
| Registrar tudo | integridade | confidencialidade | o registro virou o melhor alvo |
| Conferência por duas pessoas | integridade | disponibilidade | fila na sexta à tarde |
| Travar ao primeiro sinal estranho | integridade | disponibilidade | serviço parado por alarme falso |

A tabela é da aula. A linha da cifra tem apoio em documento oficial. As diretrizes europeias sobre violação de dados dão a perda da chave, em um dado bem cifrado, como exemplo de **perda de disponibilidade**. Se não houver cópia, é perda permanente [@edpb2022, p. 8]. O melhor cadeado do mundo, sem a chave, faz o trabalho do atacante.

```svg alt="Triângulo com segredo, verdade e uso nos vértices; em cada lado, exemplos de controles que ajudam um e ferem o outro" legenda="Escolha um lado e leia o que está escrito nele: são controles bons para uma ponta e perigosos para a outra."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><path d="M200 74L88 206M200 74L312 206M112 226H288" stroke="#a9b7c6" stroke-width="2.5"/><rect x="120" y="30" width="160" height="44" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="58" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">Segredo</text><rect x="14" y="206" width="104" height="44" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="66" y="234" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">Verdade</text><rect x="282" y="206" width="104" height="44" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="334" y="234" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">Uso</text><rect x="26" y="112" width="124" height="50" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="88" y="133" font-size="15" text-anchor="middle" fill="#e6edf3">cópias por anos;</text><text x="88" y="153" font-size="15" text-anchor="middle" fill="#e6edf3">registrar tudo</text><rect x="250" y="112" width="136" height="50" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="318" y="133" font-size="15" text-anchor="middle" fill="#e6edf3">chave perdida;</text><text x="318" y="153" font-size="15" text-anchor="middle" fill="#e6edf3">mais cópias</text><rect x="126" y="176" width="148" height="28" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="195" font-size="15" text-anchor="middle" fill="#e6edf3">travar no alarme</text><text x="200" y="278" font-size="15" text-anchor="middle" fill="#a9b7c6">cada lado é um lugar onde um conserto fere</text></svg>
```

## Quebrar o vidro: a exceção que virou rotina
O choque mais estudado acontece em hospitais. Uma pessoa chega inconsciente. O prontuário está protegido, e quem atende não está na lista. Negar o acesso fere. Liberar para todos também.

Ana Ferreira e colegas, em Portugal, descreveram a saída que muitos adotaram, chamada **quebrar o vidro**. O sistema deixa passar quem não teria direito, avisa que a ação é excepcional, pede o motivo e registra. Eles a implantaram em um hospital universitário com mais de 500 médicos usando o sistema por dia [@ferreira2006]. É uma troca inteligente: a disponibilidade vence na hora, e a confidencialidade é cobrada depois.

O "depois" é onde quebra. Lillian Røstad e Ole Edsberg leram os registros de um hospital com esse mecanismo. As exceções eram **tão frequentes e espalhadas que não podiam ser chamadas de exceções**. O registro ficou enorme, os motivos vinham de uma lista pronta ou não diziam nada, e conferir abusos era inviável [@rostad2006]. O vidro estava quebrado o dia inteiro.

Leia o achado como projeto, e não como culpa. Se muita gente precisa da exceção, a **regra** está errada: falta um papel, um plantão, uma equipe na lista. Os autores tiram essa conclusão, e usam os motivos bem escritos como pista do que mudar na regra.

Ross Koppel e colegas foram ver o que acontece quando não há vidro para quebrar. Observaram e entrevistaram centenas de pessoas que trabalham em saúde. Encontraram dezenas de modos engenhosos de contornar as regras de acesso, usados por profissionais que queriam atender [@koppel2015]. O controle que impede o trabalho não produz segurança. Produz um caminho paralelo, sem registro.

::: exemplo Quatro perguntas antes de instalar uma exceção
1. Quantas vezes por dia ela deve ser usada? Escreva o número **antes**. 2. Quem lê o registro, em que dia, e quantas linhas consegue ler? 3. O que acontece quando o uso passa do dobro do previsto? A resposta certa costuma ser "mudamos a regra". 4. A pessoa cujo dado foi aberto fica sabendo?
:::

## Aberto ou fechado quando quebra
Todo controle falha um dia. A pergunta de projeto é para que lado. Uma porta que **falha aberta** deixa passar. Uma que **falha fechada** tranca. Em um incêndio, a porta do corredor deve abrir. No cofre, deve travar.

Não existe resposta geral, e por isso ela precisa ser escrita. Na Ponto Firme: se o serviço de entrada cair no dia da assembleia, os números da votação devem aparecer para quem já está na sala? Provavelmente sim, em uma folha impressa na véspera. E a tela de mudar cotas? Não. **A mesma queda pede respostas opostas para ler e para mudar.** Quem não decide antes deixa a biblioteca de programação decidir.

O guia do NIST para sistemas industriais raciocina assim. Dá como exemplo o atraso que a cifra acrescenta a cada mensagem, manda verificar se ele prejudica a operação e pede um controle compensatório quando o equipamento não aguenta o recomendado [@nist80082, p. 227].

## A cifra que cegou quem vigiava
Um caso americano mostra uma porta que falhou aberta sem ninguém saber. Em 2017, dados pessoais de ao menos 145,5 milhões de pessoas foram expostos na empresa de crédito Equifax. O órgão de auditoria do Congresso americano ouviu a empresa e refez os passos [@gao2018].

A Equifax tinha um equipamento que inspecionava o tráfego da rede em busca de sinais de invasão. Para olhar dentro das conexões cifradas, ele dependia de um certificado digital. O certificado **venceu cerca de dez meses antes** da invasão e não foi trocado. O equipamento continuou ligado, e o tráfego cifrado passou a circular **sem inspeção**. Os invasores deram comandos e retiraram dados por uma conexão cifrada. Quando alguém trocou o certificado, os sinais apareceram [@gao2018, p. 14].

Três leituras.

- **A cifra protege quem fala, seja quem for.** O mesmo mecanismo que guarda o segredo da cliente guarda o do invasor. Inspecionar resolve um problema e cria outro: um ponto em que tudo é aberto. É uma escolha, e não um defeito de um dos lados.
- **O controle não caiu; ele parou de fazer efeito.** Se tivesse travado o tráfego, alguém teria reclamado no mesmo dia. Falhou aberto, em silêncio. Para esse tipo de falha, a pergunta de projeto é outra: **quem percebe que o controle não está controlando?** Um sinal falso, enviado toda semana de propósito, responde.
- **O registro íntegro contou o que se perdeu.** Os registros das ações não foram apagados nem danificados, e com eles a empresa reconstituiu comandos e dados levados [@gao2018, p. 14-15]. A integridade de uma peça permitiu medir a perda de confidencialidade de outra. Sem ela, o aviso às pessoas seria um palpite.

O auditor aponta também falhas de separação entre bancos de dados e senhas guardadas sem cifra [@gao2018, p. 16]. O certificado não explica o caso inteiro. Ele explica a **demora**.

## Atualizar tira do ar; não atualizar também
O conflito mais comum não aparece em nenhum desenho de segurança. Toda correção instalada interrompe alguma coisa, e quem usa pede para esperar.

Na Inglaterra, a autoridade digital da saúde avisou em março e abril de 2017 que era preciso aplicar uma correção. Em 12 de maio, o WannaCry chegou. O auditor nacional apurou que **todas** as organizações infectadas tinham sistemas sem a correção ou sem suporte, e que todas podiam ter se protegido com providências relativamente simples [@nao2017, p. 6, 10]. Ao menos 80 dos 236 conjuntos de hospitais foram afetados; 34 foram infectados, e 46 tiveram transtornos sem infecção [@nao2017, p. 11]. Alguns destes desligaram sistemas por precaução.

É tentador ler descuido. O relatório mostra outra camada. Parte dos equipamentos, como os de imagem, trazia um sistema antigo embutido que o hospital não podia atualizar sozinho, e o apoio dos fornecedores era muitas vezes ruim [@nao2017, p. 18]. Parar uma máquina de imagem por uma tarde é um dano visível, com nome e sobrenome. O ataque é um talvez.

A troca, posta em uma frase: **disponibilidade pequena e certa agora, contra as três propriedades, incertas, depois**. Quem decide com a sala cheia escolhe sempre o depois. Duas saídas tiram a decisão do calor do momento. Uma é combinar a janela de parada **antes**, no calendário, como se combina a limpeza. A outra é aceitar que certas máquinas não se atualizam e separá-las da rede, o que o relatório também aponta como proteção possível [@nao2017, p. 18].

## Dois modelos corretos que juntos param tudo
A briga entre segredo e verdade tem uma forma pura, conhecida desde os anos 1970. O modelo militar organiza pessoas e papéis em níveis. Para o segredo não descer, ninguém lê acima do seu nível, e ninguém escreve abaixo dele [@clark1987, p. 185-186]. Kenneth Biba virou o modelo de cabeça para baixo para proteger a integridade: o que é menos confiável não pode contaminar o que é mais confiável [@clark1987, p. 191]. Ou seja, ninguém lê abaixo, e ninguém escreve acima.

::: teorema Com os mesmos níveis, sobra um corredor
Se um sistema usa a mesma escala de níveis para segredo e para integridade, e aplica as duas regras a todos, cada pessoa só lê e só escreve no próprio nível.
:::

::: demonstracao
Seja $s$ o nível da pessoa e $o$ o do papel. Para ler, o segredo exige $o \le s$, e a integridade exige $o \ge s$. Logo $o = s$. Para escrever, o segredo exige $o \ge s$, e a integridade, $o \le s$. De novo, $o = s$.
:::

Nada circula. A disponibilidade, que nenhum dos dois modelos menciona, é quem paga. A saída não é escolher um deles. É perceber que segredo e confiança são **escalas diferentes**: um boato pode ser secretíssimo e nada confiável; a tabela de preços é pública e precisa estar certa. A Ponto Firme faz isso sem teoria quando dá notas separadas para cada coluna.

Clark e Wilson foram além. Notaram que, no modelo de Biba, transformar um dado bruto em dado confiável dependeria de alguém de fora do sistema, e isso não funciona onde a entrada de dados é a tarefa principal [@clark1987, p. 191]. Uma empresa vive de receber dado pouco confiável e **conferi-lo**. A conferência é o centro, e não a exceção.

## O segredo que protegeu o erro
Até aqui, o conflito foi entre pessoas bem-intencionadas. Há um uso pior. A palavra "confidencial" também serve para esconder que a integridade se perdeu.

A fornecedora do sistema Horizon mantinha registros de erros conhecidos. Em 2016, as pessoas acusadas pediram esses registros, pelo nome certo. A resposta dos advogados do correio foi que elas não tinham apontado fatos sobre defeitos e que, por isso, mostrar tais documentos, **"se existirem"**, não era relevante nem proporcional [@bates2019, § 575-576]. O juiz escreveu que a alegação de irrelevância estava errada e não tinha base racional, e que o "se existirem" era perturbador: os registros existiam [@bates2019, § 577].

Repare no círculo. Para ver a prova do defeito, era preciso antes provar o defeito. Quem tinha acesso à informação era quem ganhava com a dúvida.

Uma regra de desenho sai daí. **O registro de erros de um dado deve poder ser lido por quem responde por aquele dado.** Na Ponto Firme, Rui vê todas as mudanças da própria cota, com hora e autora, sem pedir a ninguém. Se um dia houver motivo para esconder uma parte, a folha diz qual, quem decidiu e a quem recorrer. A pergunta de Lundgren e Möller volta com força: seguro para quem?

## O adiamento que custou a biblioteca
[aula:ameaca] conta como a Biblioteca Britânica deixou o segundo fator fora do domínio interno, por praticidade e custo. Aqui interessa o que se perdeu, e em que ritmo.

Os atacantes copiaram cerca de 600 gigabytes, quase meio milhão de documentos: **confidencialidade**. Cifraram e **destruíram** servidores, o que os relatores apontam como o dano que mais pesou: **disponibilidade**. A biblioteca tinha cópias seguras das coleções digitais, e não tinha **onde restaurar**. Parte dos programas antigos não podia voltar, por falta de fornecedor ou por não funcionar em ambiente seguro [@britishlibrary2024, p. 2, 7-8]. E cada conjunto de dados precisava ser validado antes de voltar: **integridade** [@britishlibrary2024, p. 7].

Dois controles funcionaram. Uma base especialmente protegida por cifra não foi comprometida, até onde se sabe. E nenhum dado de cartão vazou, porque a regra proibia **guardar** esse dado [@britishlibrary2024, p. 7]. O segundo é o mais barato de todos os controles de confidencialidade: não ter.

A frase que resume o caso para um plano de volta: **uma cópia de dados não é uma cópia do lugar onde eles funcionam**.

## O que a lei brasileira pede, e quando
A lei de proteção de dados não usa as palavras confidencialidade nem disponibilidade. Ela descreve. Quem trata dados deve protegê-los de acesso não autorizado e de situações **acidentais ou ilícitas** de destruição, perda, alteração e comunicação [@lgpd2018, art. 46]. Destruição e perda são disponibilidade. Alteração é integridade. A lei nunca foi só sobre vazamento.

O regulamento da ANPD deu os nomes e o relógio [@anpd2024]:

- **O que é incidente.** Evento adverso confirmado que viole confidencialidade, integridade, disponibilidade **ou** autenticidade de dado pessoal (art. 3º, XII).
- **Quando avisar.** Se puder afetar de modo significativo direitos das pessoas e envolver ao menos um critério: dado sensível; de crianças, adolescentes ou idosos; financeiro; de autenticação; sob sigilo; ou em larga escala (art. 5º). O texto inclui entre os efeitos significativos **impedir o uso de um serviço** (art. 5º, § 1º).
- **A quem e em que prazo.** À ANPD e às pessoas, em três dias úteis desde que se soube que dados pessoais foram afetados (arts. 6º e 9º). Agentes de pequeno porte têm o dobro do prazo nos dois casos (arts. 6º e 9º, § 6º).
- **O que guardar.** O registro de todo incidente, **inclusive o que não foi comunicado**, por ao menos cinco anos (art. 10).

Leia o segundo item com o incidente 3 da cooperativa na cabeça. O sistema caiu na assembleia, ninguém viu nada, nada mudou. É incidente, porque a disponibilidade se perdeu. Precisa avisar? Os números eram das cotas, dado financeiro, e a votação foi adiada. A folha da Ponto Firme nem fez a pergunta. Ela só pensou nisso no incidente 1.

As diretrizes europeias, lidas aqui em versão já substituída, vão na mesma direção: uma indisponibilidade temporária também é uma violação, e se avisa ou não conforme o efeito sobre as pessoas [@edpb2022, p. 8-9]. Esta seção explica a regra, e não substitui orientação jurídica para um caso.

## Onde o trio falha com as pessoas
**Quem conta como afetado.** A matriz de impacto da FIPS mede dano à organização, aos bens e a indivíduos, nesta ordem [@fips199, p. 2]. No correio britânico, a organização recebia dinheiro que não faltava. Pela tabela dela, impacto baixo. Pergunte sempre as três notas **duas vezes**: para a cooperativa e para a pessoa do dado.

**Quem precisa provar.** Quando a integridade falha, alguém carrega a dúvida. Se a regra da casa é "o sistema está certo até prova em contrário", a dúvida cai em quem tem menos acesso às provas. Uma regra justa dá à pessoa o registro das mudanças e um canal que alguém lê.

**Dano sem perda.** Usar um dado íntegro, secreto e disponível para excluir alguém de um serviço não aparece em nenhuma das três colunas. É um problema de finalidade, e outra parte da lei trata dele.

# agora
## Exercícios
A dificuldade sobe. Tente antes de abrir a solução.

::: exercicio 1. Dê nome à perda
Para cada caso, diga que propriedade se perdeu e qual é o primeiro reparo. (a) Uma escola envia o boletim certo à família errada. (b) O relógio de um servidor atrasa uma hora, e as presenças entram no dia anterior. (c) A chave de um arquivo cifrado foi apagada com o computador de quem saiu. (d) Um programa mostra o saldo de ontem, com a data de hoje.
:::

::: solucao
(a) **Confidencialidade.** Pedir a devolução ajuda pouco. O primeiro reparo é avisar a família exposta e conferir o destinatário antes do próximo envio. (b) **Integridade**, por acidente. Corrigir o relógio não corrige o passado: marque o intervalo e refaça. (c) **Disponibilidade**, permanente se não houver outra cópia da chave. O reparo de verdade é anterior: chave guardada em dois lugares, com teste. (d) **Integridade.** O número foi verdadeiro. A afirmação "saldo de hoje" é falsa. Mostrar a hora do dado repara mais do que acelerar o sistema.
:::

::: exercicio 2. O trio de notas
Um sistema guarda três informações, com notas para confidencialidade, integridade e disponibilidade: agenda de máquinas (1, 1, 2); lista de sócias (3, 2, 1); mural de avisos (1, 1, 1). (a) Dê a nota do sistema. (b) A lista vai para outro sistema. Qual é a nota nova? (c) O que a conta não mostra?
:::

::: solucao
(a) A maior de cada coluna: **(3, 2, 2)**. Nenhuma informação sozinha tem esse trio. O sistema precisa de mais do que cada uma. (b) **(1, 1, 2)**. Separar baixou a exigência de duas propriedades sem baixar nota nenhuma. (c) O outro sistema agora vale (3, 2, 1) e precisa de dona. E alguém vai copiar a lista de volta para o mural, "para facilitar". A conta supõe que o dado fica onde foi posto.
:::

::: exercicio 3. Quanto tempo guardar
Uma cota errada leva até 45 dias para ser notada, porque a conferência é mensal e às vezes atrasa. A cooperativa guarda 30 cópias diárias. (a) O que acontece com um erro notado no 45º dia? (b) Dê duas correções diferentes. (c) Qual delas também melhora a confidencialidade?
:::

::: solucao
(a) Todas as 30 cópias já têm o erro. Não há testemunha. (b) Guardar uma cópia por mês, além das diárias; ou conferir toda semana, e o erro passa a ser visto em até 7 ou 8 dias, dentro das 30. (c) A segunda. Ela permite guardar **menos** por menos tempo. Detectar cedo é o raro controle que ajuda as três ao mesmo tempo. O preço é o tempo de Celeste, toda semana.
:::

::: exercicio 4. Quatro partes
Use as chances do programa: cada lugar tem 5% de chance de estar fora no dia e 2% de ser exposto no ano, sem relação entre eles. (a) Calcule a chance de não conseguir usar e a de exposição para "2 de 4 partes". (b) Compare com "2 de 3". (c) Que hipótese você atacaria primeiro?
:::

::: solucao
(a) Sem uso: no máximo um lugar de pé. $0{,}05^4 + 4 \times 0{,}95 \times 0{,}05^3 \approx 0{,}048\%$. Exposição: ao menos dois expostos. $1 - 0{,}98^4 - 4 \times 0{,}02 \times 0{,}98^3 \approx 0{,}234\%$. (b) "2 de 3" dá 0,725% e 0,118%. A quarta parte melhora o uso quinze vezes e dobra a exposição. Nenhum dos dois ganha nos dois lados.

(c) A independência. Se as quatro partes estão no mesmo fornecedor, com a mesma conta de administração, uma senha expõe todas, e uma falta de pagamento derruba todas. A conta vira a do lugar único, com o quádruplo do trabalho.
:::

::: exercicio 5. Prometa de um jeito que se possa cobrar
(a) "O sistema estará disponível durante a assembleia." (b) "O tempo médio de resposta no mês será de até dois segundos." (c) "Todo pedido será respondido." Para cada promessa, diga se é possível apontar o instante em que ela foi quebrada. Reescreva as que não permitem.
:::

::: solucao
(a) Só depois de combinar o que é "disponível". Reescrita: "entre 19h e 22h, toda consulta responde em até dez segundos". A primeira consulta de onze segundos quebra. (b) Não há instante: a média pertence ao mês. Um pedido de uma hora cabe nela. Acrescente um máximo ou um percentual, com o período. (c) É vivacidade pura: nenhum instante a desmente. Ponha prazo.

Nenhuma reescrita está certa sem a pessoa que usa. Dez segundos servem para votar? Pergunte a Marli.
:::

::: exercicio 6. O vidro e quem o confere
Um hospital registra 200 acessos de exceção por dia. Uma pessoa confere 20, sorteados. Suponha dois acessos indevidos por dia. (a) Qual é a chance de pegar ao menos um no dia? (b) Um filtro simples separa 30 acessos suspeitos, como mesma família ou mesmo setor, e reúne ali 80% dos indevidos. A pessoa confere 20 desses 30, sorteados. Qual é a chance agora? (c) O que melhora mais que o filtro?
:::

::: solucao
(a) Cada indevido é sorteado com chance de 10%. A chance de escapar dos dois é $0{,}9^2 = 0{,}81$, tratando os sorteios como independentes. Pega-se ao menos um em **19%** dos dias. (b) Cada indevido é pego com $0{,}8 \times 20/30 \approx 0{,}533$. A chance é $1 - 0{,}467^2 \approx$ **78%**. (c) Reduzir os 200. Se 150 vêm de um setor que devia estar na lista, mude a lista. Sobram 50, e uma pessoa confere quase metade sem filtro nenhum.

O filtro tem um custo que a conta não mostra: ele também aponta pessoas que visitaram o próprio pai com motivo. Quem confere precisa começar perguntando, e não acusando.
:::

## Um roteiro para o próximo incidente
Cabe em uma página e serve enquanto a sala ainda está cheia.

1. **As três perguntas, com hora.** Quem viu, o que mudou, quem ficou sem. Escreva "não sabemos" quando for o caso.
2. **Quem não tem alternativa?** Uma pessoa atende essas primeiro, à mão.
3. **O que ainda está saindo ou mudando?** Decida por escrito se vale derrubar o uso para estancar.
4. **Desde quando?** A resposta escolhe a cópia. Sem resposta, trate a mais nova como suspeita.
5. **Dado pessoal afetado?** Se sim, anote a hora em que se soube. O relógio de três dias úteis começou.
6. **Quem diz às pessoas, e o quê?** O que aconteceu, com que dado, o que fazer agora.
7. **Depois.** Uma linha por propriedade: o que se perdeu, o que voltou, o que não volta.

## Um caso de qualificação: o laboratório Vale Verde
O laboratório Vale Verde, fictício, processa exames de 40 postos de saúde. Na **sexta-feira, às 6h**, as telas mostram um pedido de dinheiro. Há 1.400 resultados na fila; 60 são de pacientes que não podem esperar o fim de semana.

- A cópia da **véspera** volta em 10 horas. Ninguém a conferiu.
- A cópia de **9 dias atrás** foi conferida na semana passada e volta em 6 horas.
- Os registros mostram um acesso estranho há **12 dias**.
- Três médicas ligaram na última semana para reclamar de resultados "que não combinam". A central respondeu que o sistema estava certo.
- Os aparelhos guardam na própria memória os últimos **15 dias** de medições.
- O grupo diz ter copiado tudo e mostra dez nomes verdadeiros.
- A direção quer "tudo no ar até as 18h" e pede que ninguém fale em vazamento "sem confirmação".
- O laboratório não é agente de pequeno porte.

**Pedido.** Diga o que se perdeu e com que certeza. Escolha a cópia. Ordene as primeiras 24 horas. Diga quando vence o prazo de comunicação e o que se pode dizer. Escreva a frase para as três médicas.

::: solucao
**O que se perdeu.** Disponibilidade: certo, visível. Confidencialidade: muito provável. Dez nomes verdadeiros mostram acesso; a extensão é desconhecida. Integridade: **suspeita séria, e é a mais perigosa**. As três ligações vieram depois do acesso estranho e foram descartadas com a frase do correio britânico. Um resultado trocado pode ferir hoje.

**A cópia.** As duas são de **depois** do acesso de 12 dias atrás. A de 9 dias foi "conferida", e é preciso saber como: abrir não é conferir. Nenhuma pode voltar como verdade. A de 9 dias volta primeiro, só para leitura, porque é rápida e serve de comparação. A memória dos aparelhos cobre 15 dias, começa antes do acesso e é a única testemunha de fora. Copie-a **já**, antes que o uso apague as medições antigas.

**As primeiras 24 horas.** (1) Isolar a rede e preservar uma cópia do estado atual. (2) Copiar a memória dos aparelhos. (3) Os 60 urgentes: resultado lido no aparelho, conferido por duas pessoas, informado por telefone, com registro em papel. (4) Ligar para as três médicas e refazer aqueles exames. (5) Restaurar a cópia de 9 dias em ambiente separado. (6) Comparar uma amostra com os aparelhos, começando pelos dias depois do acesso. (7) Avisar os 40 postos que resultados dos últimos 12 dias estão em conferência. "Tudo no ar até as 18h" cabe em horas e não cabe em segurança.

**O prazo.** O laboratório soube na sexta que dados pessoais foram afetados: indisponíveis, com certeza. São dados de saúde, sensíveis, e em larga escala. Três dias úteis contados a partir de segunda vencem na **quarta-feira**, sem feriado no meio. A contagem exata cabe ao jurídico confirmar. Não é preciso esperar a prova da cópia: a perda de disponibilidade já é incidente. O que se pode dizer: "ficamos sem acesso; há sinais de que dados foram copiados; estamos conferindo se resultados foram alterados". A frase da direção, "sem confirmação", vale para o que não se sabe, e não para calar o que se sabe.

**A frase às médicas.** "Vocês avisaram, e nós respondemos que o sistema estava certo sem conferir. Estamos refazendo esses três exames agora. Até lá, tratem os resultados desde o dia 3 como não confirmados e nos liguem neste número."

**Outra resposta defensável.** Restaurar a cópia da véspera em ambiente separado, porque ela tem mais dados para comparar com os aparelhos. Custa quatro horas a mais. Não é defensável colocá-la em uso sem comparação.

**Critérios de correção (10 pontos).** Põe a integridade no centro, a partir das ligações (2). Percebe que as duas cópias são posteriores ao acesso (2). Usa a memória dos aparelhos como fonte de fora e a preserva cedo (1). Atende os 60 por um caminho que não depende do sistema (1). Separa certo, provável e suspeito (1). Conta o prazo e não espera a prova do vazamento (2). Fala com quem avisou (1). Perde 3 quem puser a cópia da véspera no ar às 16h e declarar o incidente encerrado.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em incidentes divulgados por órgãos públicos brasileiros, que propriedade o comunicado diz ter perdido, e qual os fatos descritos mostram?

**Método.** Reunir 60 comunicados públicos de incidentes. Duas pessoas, sem se falar, marcam para cada um: a propriedade **declarada**, a propriedade **descrita** e o reparo anunciado. A concordância entre as duas é medida antes de qualquer conclusão.

**Dado.** A diferença entre as duas colunas. A hipótese é que a integridade seja a mais ausente: descrita e não declarada, ou nem mencionada.

**Ameaças à validade.** Só se vê quem comunicou. O comunicado é escrito por quem tem interesse nele. E um texto curto pode omitir por falta de espaço.

**O que mudaria a conclusão.** Colunas iguais. As organizações estariam nomeando bem o que perdem, e o problema estaria em outro lugar.

# lembrar
## O que está firme, o que é razoável e o que falta
**Firme.** O segredo não se verifica olhando uma execução por vez. Uma promessa sem prazo não pode ser desmentida. A média de notas cai quando se acrescenta informação sem importância. Partir um dado pode melhorar, ao mesmo tempo, o que a cópia obriga a trocar. São deduções, com as hipóteses escritas.

**Razoável, com estudos.** Ataques a hospitais reduzem o atendimento, e quem já estava internado parece pagar mais. Medidas tomadas depois de uma violação aparecem junto com atendimento mais lento. Exceções de acesso viram rotina quando a regra não acompanha o trabalho. São contextos específicos, quase todos de saúde e de países ricos.

**Fraco ou ausente.** Não encontramos nesta busca um estudo que meça quanto erro calado de integridade existe em sistemas comuns, nem quanto tempo ele leva para ser visto. O correio britânico mostra que podem ser décadas. É a propriedade com menos dados, e isso combina com a natureza dela: quem não percebeu não relata.

Há dado sobre outra pergunta, a da repetição. Uma dissertação da Universidade de Brasília usou uma base americana de violações e estimou o tempo até o incidente seguinte, por setor. Os setores críticos têm intervalos menores [@santos2025]. A base conta violações **divulgadas**, quase sempre exposição de dado. Mais uma vez, o que se mede é a primeira coluna.

## O debate que continua
**Trio, quarteto ou outra coisa?** O regulamento brasileiro usa quatro propriedades. O governo americano mantém três e guarda a autenticidade dentro da integridade. Lundgren e Möller trocariam a lista por uma relação: o acesso apropriado, para alguém [@lundgren2017]. Samonas e Coss alargariam as três [@samonas2014]. Para o trabalho de segunda-feira, a diferença é menor do que parece, desde que a folha diga **qual** lista usa e **para quem** a perda foi medida.

**Qual vem primeiro?** A resposta honesta da entrevista é "depende do dado e do dano". A resposta completa acrescenta "e do momento". No minuto da emergência, disponibilidade. Na semana seguinte, integridade. A confidencialidade, uma vez perdida, só pede honestidade com quem foi exposto.

**Uma teoria para as três?** Clarkson e Schneider registram que não havia, em 2010, uma formalização que tratasse as três juntas, e que elas não são independentes [@clarkson2010, p. 1188-1189]. Não verificamos se alguém a fez depois. Se você precisar da resposta, comece por quem os cita.

## Três perguntas abertas e como investigar cada uma
**Quanto tempo vive um erro calado?** *Método:* em um sistema com registro completo, pegar correções manuais de um ano e medir a distância entre o erro e a correção. *Dado:* dias, por tipo de campo. *Ameaça:* só entram erros descobertos. *Mudaria a conclusão:* metade dos erros achada no mesmo dia; as cópias longas perderiam o motivo.

**O conserto de segurança atrasa o serviço?** Choi e colegas viram a associação, sem ver as medidas [@choi2019]. *Método:* registrar data e tipo de cada medida nova e comparar o tempo de atendimento antes e depois, em unidades que a receberam em datas diferentes. *Ameaça:* a medida chega junto com outras mudanças. *Mudaria a conclusão:* nenhum atraso nas unidades que ensaiaram a medida com quem atende.

**Avisar cedo faz bem ou mal?** Avisar no terceiro dia, com pouca certeza, permite que as pessoas se protejam e pode assustar sem motivo. *Método:* comparar o que as pessoas fizeram após avisos cedo e vagos e avisos tarde e precisos. *Ameaça:* os incidentes diferem em gravidade. *Mudaria a conclusão:* ninguém agir com aviso nenhum, o que mudaria a pergunta para "que ajuda oferecer".

## Leve isto para a segunda-feira
1. Pegue os últimos cinco incidentes e responda às três perguntas em cada um. Conte as colunas.
2. Peça para ver uma cópia de segurança **voltar**. Marque a hora de começo e a de fim.
3. Pergunte há quanto tempo um erro poderia estar no dado mais importante sem ninguém notar. Compare com o tempo de guarda.
4. Ache a exceção de acesso mais usada. Quem lê o registro dela?
5. Escolha uma tela de leitura e uma de mudança. Se a entrada cair, o que cada uma faz?
6. Descubra quem conta as horas quando um dado pessoal é afetado. Se ninguém, é você até segunda ordem.

## Quando o trio não ajuda
Para decidir **se** um dado deveria existir, ele não serve: comece pela finalidade. Para risco físico, ponha a segurança das pessoas acima das três. Para comparar organizações, ele engana, porque quem mede melhor relata mais. E para uma lista de compras de um evento, a folha inteira é exagero: uma cópia e uma pessoa que confere resolvem.

Achada a propriedade perdida, o próximo passo costuma ser reduzir quem pode ler e quem pode mudar. É o assunto de [aula:menorpriv].
