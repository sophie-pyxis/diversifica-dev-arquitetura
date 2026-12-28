# ideia
## O papel responde a uma pergunta só: quem atende por isto?
Na primeira passada, cada papel ganhou uma frase. Falta dizer para que eles existem. Quando uma mensagem errada chega ao telefone de um aluno, várias mãos passaram por ela: a da direção que quis avisar, a da secretaria que digitou, a da empresa que enviou, a da nuvem que guardou. A lei precisa de alguém que atenda à porta, explique e, se for o caso, pague. Os papéis fazem essa ligação entre um fato espalhado e uma pessoa que responde.

O texto abaixo foi lido na redação vigente em 28 de dezembro de 2026. Ele explica conceitos e **não é orientação jurídica**: um caso real precisa de quem exerce o direito e conhece os documentos.

::: definicao Os papéis, na letra da lei
**Controlador:** a pessoa ou organização *a quem competem as decisões* sobre o tratamento (art. 5º, VI). **Operador:** quem realiza o tratamento *em nome* do controlador (art. 5º, VII). **Agentes de tratamento:** esses dois, e mais ninguém (art. 5º, IX). **Encarregado:** a pessoa indicada para ser canal entre o controlador, os titulares e a Agência Nacional de Proteção de Dados, a ANPD (art. 5º, VIII) [@lgpd].
:::

**Tratamento** é qualquer operação com dado pessoal, e **titular** é a pessoa a quem o dado se refere. Para que o dado pode servir, quais campos cabem e com que base legal são perguntas de [aula:lgpd]. Aqui a pergunta vem depois delas: decidido o uso, quem responde por ele?

Dois detalhes da definição costumam passar batido. O encarregado não está entre os agentes de tratamento. E a redação do inciso VIII mudou: vem da Medida Provisória 1.317, de 2025, convertida na Lei 15.352, de fevereiro de 2026, que transformou a autoridade em agência [@lgpd]. Quem cita a lei de memória cita um órgão que mudou de nome.

## O papel pertence ao par, e não à empresa
O guia da ANPD diz que o agente é definido **para cada operação de tratamento**, de modo que a mesma organização pode ser controladora em uma e operadora em outra [@guiaagentes, p. 7]. Dá para escrever isso de um jeito que evita metade das discussões. Chame de $O$ o conjunto das organizações e de $T$ o dos tratamentos. O papel é uma função de duas entradas:

$$ \text{papel}: O \times T \to \{\text{controla}, \text{controla junto}, \text{opera}, \text{nenhum}\} $$

A frase "a Envia Já é operadora" tem uma entrada só. Está incompleta como "a distância é 40 quilômetros": de onde a onde? A notação é da aula; a ideia é do guia. Mais adiante, uma conta mostra quantos erros a frase incompleta produz em um registro.

O guia também fecha uma saída frequente. Empregados, administradores, sócios e servidores que atuam pela organização não são controladores nem operadores. A definição legal **não é uma norma de distribuição interna de competências** [@guiaagentes, p. 9]. A lei olha a casa de fora e pergunta de quem é a porta. Quem, lá dentro, decide sobre a tabela de alunos é assunto de [aula:donos] e de [aula:papeldado].

## Decidir tem um núcleo e uma casca
Se controlar é decidir, um fornecedor que escolhe o servidor virou controlador? Não. O guia separa as decisões **essenciais**, que ficam com o controlador, das **não essenciais**, que podem ficar com o operador. A finalidade é sempre do primeiro grupo. A natureza dos dados e a duração do tratamento também. A escolha de programas e equipamentos e o detalhe das medidas de segurança ficam no segundo [@guiaagentes, p. 11-12].

O comitê europeu de autoridades, o EDPB, usa a mesma divisão e lista mais dois itens essenciais: **quem são as pessoas** cujos dados entram e **quem pode recebê-los** [@edpb2021, p. 15]. O guia brasileiro avisa que outros elementos podem ser essenciais conforme o caso [@guiaagentes, p. 12], de modo que as listas não brigam.

| Decisão no aviso de aula | Núcleo ou casca? | Quem decidiu na escola Girassol |
|---|---|---|
| Para que avisar | núcleo | a escola |
| Quais dados: nome, telefone, turma | núcleo | a escola |
| De quem: alunos matriculados | núcleo | a escola |
| Por quanto tempo guardar | núcleo | a escola, no contrato |
| Quem mais recebe | núcleo | a escola precisa autorizar |
| Qual servidor usar | casca | a Envia Já |
| Como cifrar a fila de envio | casca | a Envia Já, dentro do nível exigido |

A casca não é terra de ninguém. Deixar o detalhe da segurança com o fornecedor não dispensa a escola de pedir um nível e de conferir. E há uma zona cinza que a tabela esconde: se o fornecedor escolhe sozinho guardar tudo por cinco anos porque "o sistema é assim", ele tomou uma decisão do núcleo com cara de detalhe técnico. Quem desenha sistemas encontra isso no valor padrão de uma configuração.

```svg alt="Uma caixa externa azul, a casca, com programa, servidor e cifra. Dentro dela, uma caixa amarela, o núcleo, com cinco itens: finalidade, tipos de dados, pessoas, duração e destinatários" legenda="Leia de dentro para fora. Quem decide os itens amarelos controla o tratamento. Decidir só os itens de fora não muda o papel de quem executa."
<svg viewBox="0 0 400 318" font-family="system-ui"><rect width="400" height="318" fill="#0f1419"/><rect x="8" y="8" width="384" height="300" rx="22" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="34" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">casca: pode ficar com quem executa</text><text x="76" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">programa</text><text x="200" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">servidor</text><text x="324" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">cifra</text><rect x="44" y="80" width="312" height="212" rx="18" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="200" y="106" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">núcleo: fica com quem controla</text><rect x="60" y="122" width="280" height="27" rx="7" fill="#2a2410" stroke="none" stroke-width="2"/><text x="72" y="141" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">para quê</text><text x="328" y="141" font-size="15" fill="#e6edf3" text-anchor="end">finalidade</text><rect x="60" y="154" width="280" height="27" rx="7" fill="#2a2410" stroke="none" stroke-width="2"/><text x="72" y="173" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">o quê</text><text x="328" y="173" font-size="15" fill="#e6edf3" text-anchor="end">tipos de dados</text><rect x="60" y="186" width="280" height="27" rx="7" fill="#2a2410" stroke="none" stroke-width="2"/><text x="72" y="205" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">de quem</text><text x="328" y="205" font-size="15" fill="#e6edf3" text-anchor="end">pessoas</text><rect x="60" y="218" width="280" height="27" rx="7" fill="#2a2410" stroke="none" stroke-width="2"/><text x="72" y="237" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">até quando</text><text x="328" y="237" font-size="15" fill="#e6edf3" text-anchor="end">duração</text><rect x="60" y="250" width="280" height="27" rx="7" fill="#2a2410" stroke="none" stroke-width="2"/><text x="72" y="269" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">para quem</text><text x="328" y="269" font-size="15" fill="#e6edf3" text-anchor="end">destinatários</text></svg>
```

## A lei brasileira copiou o desenho europeu e trocou peças
O guia da ANPD declara a inspiração na regra europeia, o GDPR, e recorre a ela para explicar o que a LGPD cala, como a controladoria conjunta [@guiaagentes, p. 13]. Quem aplica a lição europeia aqui sem conferir erra em pontos concretos.

| Ponto | LGPD e normas da ANPD | GDPR |
|---|---|---|
| Quem é o controlador | quem tem *as decisões* sobre o tratamento (art. 5º, VI) | quem determina *finalidades e meios* (art. 4º, 7) |
| Contrato com o operador | a lei não exige expressamente; o guia chama de boa prática | obrigatório, por escrito, com conteúdo mínimo (art. 28, 3 e 9) |
| Subcontratação | sem conceito na lei; o guia recomenda autorização formal | autorização prévia e por escrito (art. 28, 2) |
| Operador que decide sozinho | *equipara-se* ao controlador para responder pelo dano (art. 42, § 1º, I) | é *considerado controlador* daquele tratamento (art. 28, 10) |
| Quem precisa de encarregado | todo controlador, com dispensas da ANPD (art. 41) | órgãos públicos e certos tratamentos (art. 37) |
| Proteção do encarregado | autonomia técnica e acesso à direção (Resolução 18, art. 10) | também não recebe instruções nem pode ser punido ou dispensado por fazer o trabalho (art. 38, 3) |

As fontes são a lei [@lgpd], o guia [@guiaagentes, p. 17, 19-20], a resolução sobre o encarregado [@res18] e o regulamento europeu [@gdpr]. A comparação é desta aula. Duas linhas merecem atenção. Na de contrato, a falta de exigência expressa no Brasil não torna o contrato dispensável: sem instrução registrada, como a escola provaria que o operador a descumpriu? Na última, a diferença muda a vida de uma pessoa. A resolução brasileira de 2024 garante autonomia e não traz regra sobre dispensa do encarregado.

## A ideia nasceu antes da rede, e isso explica os seus rangidos
O ancestral do encarregado apareceu na lei alemã de proteção de dados de 1977. A função se espalhou por outros países europeus, a diretiva de 1995 deixou um mosaico de regras nacionais, e o regulamento de 2016 a tornou geral em três situações [@ciclosi2023, p. 4 do PDF].

O par controlador e operador tem história parecida. René Mahieu, Joris van Hoboken e Hadi Asghari situam sua origem nos anos 1970 e comparam o modelo a uma construtora que contrata subempreiteiras: uma responde pela casa inteira, mesmo que outras façam a parede [@mahieu2019, p. 4-5 do PDF]. O modelo supõe três coisas: uma encomenda clara, uma ordem que desce e um resultado que volta. O aviso de aula da Girassol cabe nele com folga.

Agora pense na página da escola em uma rede social. A escola não contratou a rede para tratar dados. Clicou em termos prontos, ganhou estatísticas dos visitantes, e a rede coletou dados deles para fins próprios. Quem encomendou o quê? É nessa cena que os tribunais precisaram decidir.

## Em outra língua, o "processor" pode ser quem decide
Quem trabalha com fornecedor de fora lê contratos em inglês, e a palavra muda de lado conforme o país.

- Na Europa, ***controller*** decide e ***processor*** executa [@gdpr, art. 4º].
- Na tradução inglesa da lei chinesa de 2021, publicada pela Procuradoria Suprema, quem decide é o ***personal information processor***. Quem executa é a ***entrusted party***, a parte a quem se confiou a tarefa. A lei manda que o acordo entre os dois fixe finalidade, prazo, meios e tipos de dados, que quem confia supervisione, e que não haja subcontratação sem consentimento [@pipl, art. 20-21].
- Na lei indiana de 2023, quem decide se chama ***Data Fiduciary***, palavra de quem administra com lealdade o que é de outra pessoa. Ele responde pelo que o executor faz em seu nome, **mesmo que um acordo diga o contrário**, e só pode contratá-lo com contrato válido [@dpdp, p. 7].

Há mais do que vocabulário nisso. A lei indiana põe o encarregado das empresas mais relevantes como responsável **perante o conselho** de administração [@dpdp, p. 9]. A brasileira pede acesso à direção, por resolução. A chinesa escreve no texto legal a supervisão que o nosso art. 39 resume no verbo "verificará".

A consequência prática cabe em uma linha do contrato: ao assinar com fornecedor de outro país, escreva o papel com a definição ao lado, e não só com o rótulo.

## Duas leituras do controlador disputam o mesmo caso
A primeira leitura é **funcional e estreita**: controla quem determina, de fato, o porquê e o como. A segunda é **protetora e larga**: na dúvida, a definição deve garantir proteção eficaz e completa a quem tem os dados tratados.

O Tribunal de Justiça da União Europeia empurrou a segunda em uma série de casos:

- **Página em rede social, 2018.** Uma empresa de ensino administrava uma página no Facebook. O tribunal a considerou corresponsável pelos dados dos visitantes, porque ela definia parâmetros do público e recebia estatísticas. Aceitar as condições da plataforma, que não eram negociáveis, não a livrou [@wirt2018].
- **Botão "curtir", 2019.** Uma loja de roupas pôs o botão no site. Respondia junto pela **coleta e pelo envio** dos dados à rede, e não pelo que a rede fazia depois sozinha [@fashion2019].
- **Aplicativo de saúde na Lituânia, 2023.** Não é preciso acordo formal para haver controle conjunto: decisões convergentes bastam. E o controlador pode ser multado pelo que o operador fez em seu nome [@nvsc2023].
- **Associação de publicidade, 2024.** A entidade que criou o padrão técnico de registro de preferências foi vista como controladora conjunta desse registro, e não, em princípio, dos usos posteriores [@iab2024].
- **Site de anúncios, 2025.** A operadora de uma página de classificados responde como controladora pelos dados pessoais dos anúncios de seus usuários, e precisa identificar, antes de publicar, os que trazem dado sensível [@russmedia2025].

Repare no freio que acompanha o acelerador. Em 2019 e 2024, o tribunal alargou o círculo de quem controla e **cortou o tratamento em etapas**, para não cobrar de alguém o que ele não influencia. É a mesma ideia do par, com o tratamento fatiado fino.

Há quem veja custo nesse alargamento. Jiahong Chen, Lilian Edwards, Lachlan Urquhart e Derek McAuley estudaram a casa conectada e concluíram que a noção cada vez mais larga pode evitar fugas de responsabilidade em casos específicos e, ao mesmo tempo, impor carga desproporcional a quem desenvolve, contribui e usa tecnologia de segurança doméstica [@chen2020]. Mahieu e colegas defendem a direção do tribunal e apontam o buraco que ela deixou: falta critério para repartir as tarefas entre os que controlam juntos [@mahieu2019, p. 16 do PDF].

Nenhuma dessas decisões obriga um juiz brasileiro. Elas importam porque o guia da ANPD usa a orientação europeia ao definir a controladoria conjunta e pede três coisas ao mesmo tempo: mais de um controlador com poder de decisão, interesse mútuo a partir de finalidades próprias, e decisões comuns ou convergentes sobre finalidade e elementos essenciais [@guiaagentes, p. 14-15]. Se a página da Girassol em uma rede social cabe nesses três itens é uma pergunta aberta para o jurídico, e não uma resposta que a arquitetura traz pronta.

## Muitas mãos: por que a lei escolhe alguém
Dennis Thompson deu nome ao problema em 1980, estudando governos. Quando muitas pessoas contribuem de formas diferentes para uma decisão, fica difícil atribuir responsabilidade moral a qualquer uma. As duas saídas habituais distorcem a ideia: culpar quem está no topo, ou culpar o coletivo, que é quase ninguém [@thompson1980].

Os papéis da LGPD são uma terceira saída, jurídica. Em vez de descobrir a contribuição de cada mão antes de atender o aluno, a lei marca previamente uma porta. O acerto entre as mãos vem depois, pelo direito de regresso (art. 42, § 4º) [@lgpd].

Mark Bovens ajuda a ver o que falta para essa porta funcionar. Ele define prestação de contas como uma relação: um ator deve explicar e justificar sua conduta a um fórum, o fórum pode perguntar e julgar, e o ator pode sofrer consequências [@bovens2007]. Aplique ao caso. O ator é o controlador. Os fóruns são o titular, a ANPD e a Justiça. O encarregado é a linha telefônica entre eles. Uma linha muda não elimina o dever, e um atendente simpático não o cumpre.

::: limite O modelo supõe que quem decide consegue ver
Jennifer Cobbe, Michael Veale e Jatinder Singh chamam de **horizonte de prestação de contas** o ponto da cadeia além do qual um ator não enxerga. Em geral ele conhece quem contratou, talvez quem este contratou, e daí em diante perde de vista [@cobbe2023, p. 8 do PDF]. Os autores tratam de serviços de inteligência artificial. A observação serve a qualquer cadeia de fornecedores: a lei põe a responsabilidade no começo do fio, e a informação costuma estar no fim.
:::

## Os vizinhos com que os papéis são confundidos
| Quem | O que é | Onde a confusão custa caro |
|---|---|---|
| **Titular** | a pessoa do dado | não é "dona" que autoriza tudo: há tratamentos sem consentimento |
| **Dono de dado** na empresa | papel interno de governança | pode mudar com um organograma; o controlador, não |
| **Suboperador** | contratado pelo operador | a lei não o define; para a ANPD, pode responder como operador [@guiaagentes, p. 19-21] |
| **Terceiro** | quem não é nada disso naquele tratamento | a equipe de limpeza que não deve ver dados não é operadora [@edpb2021, p. 29] |
| **Representante** | quem fala pela empresa em um processo na ANPD | pode ser outra pessoa que não o encarregado [@res18, art. 15] |

# imagine
## A festa acerta em quem decide e engana sobre quem é o dono da lista
A analogia da primeira passada acerta no principal. Quem escolheu dar a festa responde por ela, o bufê cozinha conforme o combinado, e copiar a lista para vender jantares muda o papel do bufê **naquele uso**. O jantar da noite continua sendo da anfitriã.

Ela engana em três pontos.

- **Os convidados sumiram da história.** Na festa, a lista parece pertencer à anfitriã. Na lei, os dados dizem respeito a pessoas que mantêm direitos sobre eles, e podem cobrá-los dela. Se o bufê vender a lista, quem foi ferido são os convidados, e não só a dona da casa.
- **O bufê pequeno e a anfitriã poderosa são exceção.** Uma escola de bairro que contrata uma nuvem mundial recebe um contrato pronto. É ela quem "dá as ordens" no papel, e é ela quem aceita as condições na prática.
- **Uma festa acaba.** Dados copiados não vão embora com os convidados. O fim do serviço precisa de um ato: devolver, eliminar e provar.

A amiga na porta também pede um reparo. Ela leva recados, e o encarregado faz mais do que isso: orienta quem trabalha na casa e assiste a organização em registros, contratos e incidentes [@res18, art. 15 e 16]. Há uma pergunta que a festa não faz: a amiga consegue dizer à anfitriã, em voz alta, que a lista tem gente demais? E continua amiga depois?

# preveja
## Cinco palpites comuns, e o que há contra cada um
Joana achou que era operadora porque opera o cadastro. O engano dela é o mais simpático de uma família. Os palpites abaixo aparecem em reuniões de projeto, e cada um tem uma resposta em documento oficial ou em pesquisa.

**"Quem põe a mão no dado é o operador."** A palavra ajuda a errar. O guia separa as coisas: a pessoa subordinada age pela organização, e o operador é sempre alguém **distinto** do controlador [@guiaagentes, p. 7]. O avesso surpreende mais. Dá para ser controlador sem nunca ter tido acesso aos dados, porque o que conta é decidir [@edpb2021, p. 3].

**"O contrato já diz."** O contrato é um bom indício e uma prova fraca. Segundo o guia, a atividade efetiva pode se afastar do que dizem os documentos formais, e por isso é preciso avaliar quem de fato toma as principais decisões [@guiaagentes, p. 8].

**"Todo fornecedor é operador."** Uma empresa de táxi que recebe o nome de quem vai buscar no aeroporto decide sozinha quais dados colhe e por quanto tempo os guarda. O exemplo europeu a trata como controladora [@edpb2021, p. 27]. Já quem conserta um defeito de programa, com contato raro e acidental com os dados, pode não ser nem uma coisa nem outra [@edpb2021, p. 28].

**"O provedor grande cuida disso."** O comitê europeu tratou o caso da nuvem padronizada, com contrato de pegar ou largar. A cliente continua sendo a controladora, porque foi dela a decisão de usar aquele provedor para os seus fins [@edpb2021, p. 13]. Falta de poder de barganha não transfere o papel.

**"O encarregado responde por tudo."** O regulamento brasileiro diz o contrário com todas as letras: as atividades dele não lhe dão responsabilidade, perante a ANPD, pela conformidade do tratamento feito pelo controlador [@res18, art. 17].

## O palpite sobre o encarregado erra também dentro das empresas
Se fosse engano de iniciante, sumiria entre profissionais. Não some. Em 2023, 25 autoridades europeias fizeram uma ação coordenada sobre encarregados e receberam 17.490 respostas, 15.108 de organizações e 2.382 de encarregados [@cef2024, p. 9]. Na mediana dos países, **17%** dos respondentes disseram que o encarregado participa da decisão sobre o tratamento [@cef2024, p. 24]. É a mistura que Rui recusou.

Francesco Ciclosi e Fabio Massacci acharam a mesma mistura em anúncios de vaga que entregam ao encarregado a manutenção do registro de tratamentos, um dever que é do controlador [@ciclosi2023, p. 4 do PDF]. Os autores mostram também o outro lado: quando o encarregado aconselha errado e a empresa segue sem pensar, quem responde é a empresa.

Leia a pesquisa europeia com cuidado. Cada autoridade escolheu a quem perguntar e processou entre 10 e 10.257 respostas, e o questionário não quis saber o tamanho das organizações [@cef2024, p. 10-11]. O número indica que o problema existe. Não mede quanto ele pesa no Brasil.

## Um teste rápido para o seu palpite
Antes de discutir o papel, troque o verbo. Em vez de "quem trata os dados?", pergunte **"quem poderia mandar parar este uso amanhã, sem pedir licença a ninguém?"**. Na escola, Márcia poderia cancelar os avisos. A Envia Já, não: teria de descumprir o contrato. Joana, também não. No curso que a Envia Já vende por conta própria, a resposta se inverte.

A pergunta é um atalho desta aula, e não um critério legal. Ela falha quando ninguém sozinho pode parar o uso, e essa falha é útil: costuma ser sinal de decisão conjunta, ou de um serviço que a escola aceitou sem conseguir influenciar.

# rodar
## Um tratamento por linha: o registro da Girassol cresce
Márcia mudou o título da folha para "papéis no aviso de aula". Na semana seguinte, Rui pede que ela liste os outros usos. A tabela é fictícia. Os papéis são a leitura de Rui, para o jurídico confirmar.

| Tratamento | Quem definiu o núcleo | Outra parte e seu papel |
|---|---|---|
| 1. Avisar aula por mensagem | escola | Envia Já, operadora |
| 2. Vender o curso da Envia Já | Envia Já | Envia Já, controladora |
| 3. Medir entregas para melhorar o produto da Envia Já | Envia Já | Envia Já, controladora |
| 4. Calcular a folha de pagamento | escola | Contábil Ipê, operadora |
| 5. Auditar as contas com regras da profissão | Contábil Ipê | Contábil Ipê, controladora |
| 6. Guardar arquivos dos alunos | escola | Nuvem Clara, operadora |
| 7. Cobrar a escola e atender os contatos dela | Nuvem Clara | Nuvem Clara, controladora |
| 8. Liquidar o pagamento da mensalidade | banco | banco, em disputa |

As linhas 4 e 5 mostram por que o nome do fornecedor não serve de resposta. A mesma empresa calcula salários sob instrução detalhada e examina contas segundo regras próprias da profissão. O comitê europeu trata a administradora da folha como operadora e o escritório que audita com autonomia como controlador [@edpb2021, p. 15-16].

A linha 8 é a mais interessante, porque **dois guias oficiais apontam para lados diferentes**. O exemplo 8 do guia da ANPD, sobre uma livraria na internet, trata os serviços de pagamento como operadores, inclusive o banco em uma transferência [@guiaagentes, p. 18]. O exemplo europeu sobre o pagamento de salários vê o banco como controlador, porque ele decide sozinho quais dados processa para prestar o serviço bancário e por quanto tempo os guarda [@edpb2021, p. 15].

Os casos não são idênticos, e o guia brasileiro não discute o ponto. Aplicado o critério do próprio guia, o das decisões essenciais, a leitura europeia parece mais coerente: uma loja não manda o banco apagar o registro de uma transferência. Esta é uma leitura da aula. Rui faz o que se deve fazer com uma divergência: escreve "em disputa", anota as duas fontes e leva ao jurídico.

## Copiar o papel do contrato custa um número de erros que se calcula
Os três contratos da escola dizem "operadora". Copiados para as linhas de 1 a 7, eles acertam a 1, a 4 e a 6. Erram quatro de sete. E se Márcia usasse, para cada empresa, o papel **mais frequente**, em vez do contratual? Há um piso que nenhum registro de uma linha por empresa consegue furar.

::: teorema Erro mínimo de um registro por empresa
Seja $n_{e,r}$ o número de tratamentos em que a empresa $e$ tem o papel $r$. Todo registro que dá a cada empresa um único papel erra em pelo menos

$$ E_{\min} = \sum_{e} \Big( \sum_{r} n_{e,r} - \max_{r} n_{e,r} \Big) $$

linhas, e existe um registro que erra exatamente isso.
:::

::: demonstracao
Fixe a empresa $e$. Se o registro lhe dá o papel $r$, acerta as $n_{e,r}$ linhas em que esse é o papel dela e erra as demais, que são $\sum_{s} n_{e,s} - n_{e,r}$. Esse erro é menor quando $n_{e,r}$ é o maior possível. Logo, ninguém erra menos que a parcela de $e$ na fórmula. Os erros de empresas diferentes estão em linhas diferentes e se somam. Dar a cada empresa um papel que atinge o máximo produz igualdade em todas as parcelas.
:::

Nas linhas de 1 a 7, a Envia Já tem um uso como operadora e dois como controladora, e contribui com 1. A Contábil Ipê e a Nuvem Clara contribuem com 1 cada. O piso é 3 em 7. **O erro só chega a zero quando nenhuma empresa tem dois papéis**, situação em que o registro por empresa e o registro por tratamento dizem a mesma coisa. A matemática é modesta. O recado, nem tanto: o problema não é falta de atenção de quem preenche. É a forma da tabela.

A mesma conta avisa que contar linhas esconde a gravidade. Errar a linha 7, sobre os contatos de cobrança, incomoda pouco. Errar a linha 2, em que alguém vende cursos com o telefone de alunos, pode render dano e processo.

## Cinco perguntas, nesta ordem
O roteiro junta os critérios do guia da ANPD e os do comitê europeu. A ordem é desta aula: ela põe na frente as perguntas que encerram o caso mais cedo.

1. **Qual é o tratamento?** Escreva finalidade, dados, pessoas, prazo e quem recebe. Se não couber em uma linha, são dois.
2. **A outra parte é uma organização separada?** Se a pessoa trabalha sob a direção da escola, é a escola.
3. **O contato com os dados é o serviço, ou um acidente dele?** A limpeza da sala e o conserto isolado de um defeito podem ficar fora dos papéis, com cuidado de sigilo e de acesso.
4. **Quem definiu o núcleo?** Só uma parte: ela controla. Duas, em decisões comuns ou que se completam: examine a controladoria conjunta.
5. **Quem executa está seguindo instrução de quem controla?** Se sim, opera. Se foi contratado pelo operador, é o que o guia chama de suboperador. Se saiu da instrução para um fim próprio, volte à pergunta 1: nasceu outro tratamento.

```svg alt="Cinco perguntas em sequência com saídas à direita: outra organização, contato com o dado, decidiu o núcleo sozinha, decidimos juntas, segue instrução minha. As saídas são: é a própria organização, fora dos papéis, controla, examine o conjunto, opera" legenda="Desça uma pergunta por vez, sempre para um único tratamento. A resposta à direita encerra. A ordem é da aula; os critérios vêm dos guias."
<svg viewBox="0 0 400 472" font-family="system-ui"><rect width="400" height="472" fill="#0f1419"/><rect x="10" y="10" width="212" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="116" y="34" font-size="15" fill="#e6edf3" text-anchor="middle">É outra organização,</text><text x="116" y="54" font-size="15" fill="#e6edf3" text-anchor="middle">separada da minha?</text><path d="M222 38L264 38" stroke="#94a3b8" stroke-width="2.5"/><path d="M264 38L255.2 33.2L255.2 42.8z" fill="#94a3b8"/><rect x="264" y="16" width="126" height="44" rx="9" fill="#0f1419" stroke="#94a3b8" stroke-width="2"/><text x="327" y="35" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">é a própria</text><text x="327" y="53" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">organização</text><text x="243" y="30" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">não</text><path d="M116 66L116 92" stroke="#94a3b8" stroke-width="2.5"/><path d="M116 92L120.8 83.2L111.2 83.2z" fill="#94a3b8"/><text x="128" y="85" font-size="15" fill="#a9b7c6" text-anchor="start">sim</text><rect x="10" y="92" width="212" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="116" y="116" font-size="15" fill="#e6edf3" text-anchor="middle">O contato com o dado</text><text x="116" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">faz parte do serviço?</text><path d="M222 120L264 120" stroke="#94a3b8" stroke-width="2.5"/><path d="M264 120L255.2 115.2L255.2 124.8z" fill="#94a3b8"/><rect x="264" y="98" width="126" height="44" rx="9" fill="#0f1419" stroke="#94a3b8" stroke-width="2"/><text x="327" y="117" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">fora dos</text><text x="327" y="135" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">papéis</text><text x="243" y="112" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">não</text><path d="M116 148L116 174" stroke="#94a3b8" stroke-width="2.5"/><path d="M116 174L120.8 165.2L111.2 165.2z" fill="#94a3b8"/><text x="128" y="167" font-size="15" fill="#a9b7c6" text-anchor="start">sim</text><rect x="10" y="174" width="212" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="116" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">Ela decidiu o núcleo</text><text x="116" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">sozinha?</text><path d="M222 202L264 202" stroke="#facc15" stroke-width="2.5"/><path d="M264 202L255.2 197.2L255.2 206.8z" fill="#facc15"/><rect x="264" y="180" width="126" height="44" rx="9" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="327" y="207" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">controla</text><text x="243" y="194" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">sim</text><path d="M116 230L116 256" stroke="#94a3b8" stroke-width="2.5"/><path d="M116 256L120.8 247.2L111.2 247.2z" fill="#94a3b8"/><text x="128" y="249" font-size="15" fill="#a9b7c6" text-anchor="start">não</text><rect x="10" y="256" width="212" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="116" y="280" font-size="15" fill="#e6edf3" text-anchor="middle">Decidimos o núcleo</text><text x="116" y="300" font-size="15" fill="#e6edf3" text-anchor="middle">juntas?</text><path d="M222 284L264 284" stroke="#f472b6" stroke-width="2.5"/><path d="M264 284L255.2 279.2L255.2 288.8z" fill="#f472b6"/><rect x="264" y="262" width="126" height="44" rx="9" fill="#0f1419" stroke="#f472b6" stroke-width="2"/><text x="327" y="281" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">examine o</text><text x="327" y="299" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">conjunto</text><text x="243" y="276" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">sim</text><path d="M116 312L116 338" stroke="#94a3b8" stroke-width="2.5"/><path d="M116 338L120.8 329.2L111.2 329.2z" fill="#94a3b8"/><text x="128" y="331" font-size="15" fill="#a9b7c6" text-anchor="start">não</text><rect x="10" y="338" width="212" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="116" y="362" font-size="15" fill="#e6edf3" text-anchor="middle">Segue instrução</text><text x="116" y="382" font-size="15" fill="#e6edf3" text-anchor="middle">minha?</text><path d="M222 366L264 366" stroke="#6aaeff" stroke-width="2.5"/><path d="M264 366L255.2 361.2L255.2 370.8z" fill="#6aaeff"/><rect x="264" y="344" width="126" height="44" rx="9" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="327" y="371" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">opera</text><text x="243" y="358" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">sim</text><path d="M116 394L116 420" stroke="#94a3b8" stroke-width="2.5"/><path d="M116 420L120.8 411.2L111.2 411.2z" fill="#94a3b8"/><text x="128" y="413" font-size="15" fill="#a9b7c6" text-anchor="start">não</text><rect x="10" y="420" width="380" height="40" rx="9" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="200" y="446" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">nenhuma serviu: releia o tratamento</text></svg>
```

Uma sexta pergunta protege as cinco: **o que mudou desde a última vez?** Papel é retrato de um uso, e usos mudam sem avisar. O gatilho mais barato que conheço para uma equipe de tecnologia é este: campo novo, destino novo ou finalidade nova em uma integração abre a linha do registro para releitura.

## Quando duas organizações decidem: a bolsa com a prefeitura
A prefeitura fictícia de Serra Azul propõe à Girassol um programa de bolsas. A prefeitura escolhe os bairros e quer acompanhar a presença. A escola quer encher as turmas da tarde e definir o nível de cada aluno. As duas combinam a ficha de inscrição. Rui abre a reunião com uma pergunta.

- **Rui:** "Se a prefeitura sair, a inscrição ainda faz sentido?"
- **Márcia:** "Não. Sem a lista de bairros não há bolsa."
- **Paulo, da prefeitura:** "E sem o teste de nível de vocês também não."
- **Rui:** "Então a ficha é das duas. E o teste, depois da matrícula?"
- **Márcia:** "Aí é nosso. A prefeitura só recebe a presença."

A conversa separou três tratamentos que chegaram na mesa como um. Rui confere os três itens do guia [@guiaagentes, p. 14]:

| Etapa | Dois decidem? Interesse mútuo? Decisões comuns? | Leitura provisória |
|---|---|---|
| Inscrição na bolsa | sim, sim e sim: a ficha é conjunta | controle conjunto |
| Teste e aulas | não: só a escola decide | escola controla |
| Relatório de presença | a prefeitura define o uso; há interesse mútuo; decisão comum só em parte | a examinar; é compartilhamento com o poder público |

A última linha tem regras próprias para órgãos públicos, e o jurídico das duas partes precisa entrar. O que a arquitetura já pode decidir é a forma: **três fluxos, três registros, três prazos**, em vez de um banco comum com acesso para todos. Desenhar um depósito único antes da conversa teria criado, por conveniência técnica, uma controladoria conjunta maior do que alguém quis.

O acordo entre as duas precisa responder a quatro perguntas que o aluno vai fazer sem saber que as faz: a quem peço meus dados? quem me avisa de um vazamento? quem apaga quando eu sair? quem corrige meu nome? O regulamento europeu exige que o essencial desse acordo seja mostrado às pessoas (art. 26, 2) [@gdpr]. A lei brasileira não tem regra igual, e a frase continua boa: "a inscrição é das duas; peça à escola, que ela resolve com a prefeitura".

## O teto do contrato decide quanto cuidado o fornecedor compra
A lei permite que quem reparou o dano cobre dos demais, na medida da participação de cada um (art. 42, § 4º) [@lgpd]. Contratos costumam limitar essa cobrança. Heitor Miranda examinou justamente isso em seu mestrado na FGV: os contratos padronizados de nuvem trazem cláusulas que excluem ou limitam a responsabilidade, e clientes e provedores divergem sobre a validade delas diante da LGPD [@miranda2021]. O debate jurídico está em [aula:clausulas]. Aqui interessa a economia.

Suponha, com números inventados, que manter o sistema corrigido custe à Envia Já 6 mil reais por ano. Sem isso, a chance de um vazamento no ano é de 10%; com isso, de 2%. O dano somado das pessoas e da escola seria de 200 mil. Vale a pena corrigir? A redução esperada é de $0{,}08 \times 200 = 16$ mil, bem mais do que 6 mil. Só que a Envia Já não olha para os 200. Olha para o que ela pagaria, que é o teto $L$ do contrato:

$$ 0{,}08 \cdot \min(200, L) \ge 6 \iff L \ge 75 \text{ mil} $$

Com teto de 40 mil, corrigir economiza 3,2 mil e custa 6. A decisão ruim é a decisão lógica **para ela**. O programa testa os tetos e acrescenta uma segunda alavanca: uma verificação feita com 20% de chance no ano, com multa contratual de 14 mil se a correção não estiver em dia.

```python rodar
def cuida(teto, multa=0, auditoria=0):
    evitado = (0.10 - 0.02) * min(200, teto)
    return evitado + auditoria * multa >= 6


for teto in (20, 40, 75, 200):
    print(f"teto {teto:>3} mil: corrige? {cuida(teto)}")
print("teto 40, multa 14, auditoria 20%:", cuida(40, 14, 0.20))
```

A verificação conserta a conta sem mexer no teto, porque $0{,}20 \times 14 + 3{,}2 = 6$. Há também a saída negociada. Sem a correção, a escola espera ficar com 16 mil de prejuízo que não recupera; com ela, com 3,2 mil. Pagar os 2,8 mil que faltam seria bom para as duas.

Três advertências. O modelo supõe que a Envia Já conhece as chances e só pensa em dinheiro, o que é forte. Supõe que o dano às pessoas se converte em reais, e nem todo dano se converte. E limita o que a escola cobra **da fornecedora**, não o que o aluno pode cobrar das duas.

A teoria por trás é antiga. Bengt Holmstrom mostrou em 1982 por que, em trabalho de equipe, repartir o resultado inteiro entre os membros convida cada um a pegar carona no esforço alheio [@holmstrom1982]. Lewis Kornhauser e Richard Revesz estudaram as regras que dividem um dano entre vários causadores e concluíram que várias regras usadas em tribunais de tradição inglesa e americana não são eficientes [@kornhauser1989]. A regra de divisão muda o cuidado tomado **antes** do dano, e não só a conta de depois.

## O relógio da lei começa quando a escola sabe, e não quando o dado sai
O controlador deve comunicar à ANPD e às pessoas um incidente que possa causar risco ou dano relevante. O prazo geral é de **três dias úteis**, contados do conhecimento, **pelo controlador**, de que o incidente afetou dados pessoais [@res15, art. 6º e 9º]. Para agentes de pequeno porte que cumpram as condições, o prazo dobra [@res2, art. 14].

Repare em quem não aparece na frase: o operador. Se o defeito está na nuvem contratada pela Envia Já, a notícia percorre um caminho antes de o relógio andar. Chame de $d_i$ os dias úteis que cada elo leva para avisar o seguinte. A pessoa afetada espera

$$ T = \sum_{i} d_i + d_{\text{escola}} $$

| Elo | Contrato mudo | Contrato com prazo |
|---|---|---|
| Nuvem descobre e avisa a Envia Já | 4 | 1 |
| Envia Já apura e avisa a escola | 5 | 1 |
| Escola comunica à ANPD e às pessoas | 3 | 3 |
| **Espera da pessoa afetada** | **12** | **5** |

Nos dois casos a escola cumpriu os três dias. Os prazos dos elos são inventados, e o resultado é geral: **uma escola pode estar em dia com a regra e as pessoas saberem tarde demais para trocar a senha**. A LGPD não fixa no artigo sobre incidentes um prazo para o operador avisar o controlador. Quem escreve o contrato preenche essa lacuna. Peça também o aviso de suspeita, sem esperar a apuração completa.

```svg alt="Duas barras em dias úteis. Contrato mudo: 4, 5 e 3, total 12. Contrato com prazo: 1, 1 e 3, total 5" legenda="Compare o comprimento das barras. O trecho amarelo é o prazo da norma e é igual nos dois casos. A diferença está nos trechos que só o contrato governa."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="22" y="30" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Contrato mudo</text><rect x="22" y="42" width="97" height="34" rx="5" fill="#94a3b8" stroke="none" stroke-width="2"/><text x="70.5" y="65" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">4</text><rect x="122" y="42" width="122" height="34" rx="5" fill="#f472b6" stroke="none" stroke-width="2"/><text x="183.0" y="65" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">5</text><rect x="247" y="42" width="72" height="34" rx="5" fill="#facc15" stroke="none" stroke-width="2"/><text x="283.0" y="65" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">3</text><text x="326" y="65" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">12 dias</text><text x="22" y="136" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Contrato com prazo</text><rect x="22" y="148" width="22" height="34" rx="5" fill="#94a3b8" stroke="none" stroke-width="2"/><text x="33.0" y="171" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="47" y="148" width="22" height="34" rx="5" fill="#f472b6" stroke="none" stroke-width="2"/><text x="58.0" y="171" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="72" y="148" width="72" height="34" rx="5" fill="#facc15" stroke="none" stroke-width="2"/><text x="108.0" y="171" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">3</text><text x="151" y="171" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">5 dias</text><rect x="26" y="216" width="16" height="16" rx="4" fill="#94a3b8" stroke="none" stroke-width="2"/><text x="50" y="229" font-size="15" fill="#a9b7c6" text-anchor="start">a nuvem avisa a Envia Já</text><rect x="26" y="240" width="16" height="16" rx="4" fill="#f472b6" stroke="none" stroke-width="2"/><text x="50" y="253" font-size="15" fill="#a9b7c6" text-anchor="start">a Envia Já avisa a escola</text><rect x="26" y="264" width="16" height="16" rx="4" fill="#facc15" stroke="none" stroke-width="2"/><text x="50" y="277" font-size="15" fill="#a9b7c6" text-anchor="start">a escola avisa a ANPD e as pessoas</text></svg>
```

# linhas
## O art. 39 tem dois verbos, e o segundo é quase sempre esquecido
O operador *deverá realizar* o tratamento segundo as instruções. O controlador *verificará* se elas e as normas estão sendo cumpridas (art. 39) [@lgpd]. As equipes leem o primeiro verbo e contratam. O segundo exige trabalho depois da assinatura.

O que é uma instrução, na prática? O comitê europeu pede que seja **documentada**, e admite um anexo ao contrato ou qualquer forma escrita, como uma mensagem guardada junto com ele [@edpb2021, p. 36]. A lei brasileira não detalha a forma. O guia da ANPD sugere o que combinar em contrato: objeto, duração, natureza e finalidade, tipos de dados, direitos, obrigações e responsabilidades [@guiaagentes, p. 17].

Compare duas instruções para o mesmo serviço, ambas inventadas:

| Instrução vaga | Instrução que se verifica |
|---|---|
| "Enviar mensagens aos alunos conforme necessário" | "Enviar o texto aprovado aos telefones do arquivo do dia, uma vez, até 2 horas antes da aula" |
| "Manter os dados seguros" | "Acesso só pela conta do serviço, com registro de quem leu; relatório mensal" |
| "Apagar quando não precisar mais" | "Apagar cada arquivo 30 dias depois do envio e mandar o comprovante" |

A da esquerda deixa a fornecedora decidir uso, prazo e destinatários. Parte do núcleo mudou de mãos sem que ninguém percebesse. **Uma instrução vaga é um jeito de transferir decisões e continuar com a responsabilidade.**

```svg alt="Ciclo de quatro caixas: a controladora instrui por escrito, a operadora executa e mostra registro e prova, a controladora verifica e decide, e a correção volta à instrução" legenda="Siga as setas a partir de instruir. O art. 39 pede as quatro caixas. Quem contrata e não volta à caixa verificar fez metade do caminho."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><rect x="20" y="20" width="150" height="64" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="95" y="46" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">instruir</text><text x="95" y="68" font-size="15" fill="#e6edf3" text-anchor="middle">por escrito</text><rect x="230" y="20" width="150" height="64" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="305" y="46" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">executar</text><text x="305" y="68" font-size="15" fill="#e6edf3" text-anchor="middle">dentro disso</text><rect x="230" y="152" width="150" height="64" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="305" y="178" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">mostrar</text><text x="305" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">registro e prova</text><rect x="20" y="152" width="150" height="64" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="95" y="178" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">verificar</text><text x="95" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">e decidir</text><path d="M170 52L228 52" stroke="#94a3b8" stroke-width="2.5"/><path d="M228 52L219.2 47.2L219.2 56.8z" fill="#94a3b8"/><path d="M305 84L305 150" stroke="#94a3b8" stroke-width="2.5"/><path d="M305 150L309.8 141.2L300.2 141.2z" fill="#94a3b8"/><path d="M230 184L172 184" stroke="#94a3b8" stroke-width="2.5"/><path d="M172 184L180.8 188.8L180.8 179.2z" fill="#94a3b8"/><path d="M95 152L95 86" stroke="#34d399" stroke-width="2.5"/><path d="M95 86L90.2 94.8L99.8 94.8z" fill="#34d399"/><text x="105" y="124" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">corrigir</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M170 52L305 52L305 184L95 184L95 52L170 52"/></circle><rect x="20" y="232" width="16" height="16" rx="4" fill="none" stroke="#facc15" stroke-width="2"/><text x="44" y="245" font-size="15" fill="#a9b7c6" text-anchor="start">controladora</text><rect x="200" y="232" width="16" height="16" rx="4" fill="none" stroke="#6aaeff" stroke-width="2"/><text x="224" y="245" font-size="15" fill="#a9b7c6" text-anchor="start">operadora</text></svg>
```

## A verificação já tem preço conhecido, e os dois lados pagam
Dois casos europeus recentes mostram o segundo verbo funcionando. Na Itália, um centro de radiologia usava uma plataforma de terceiro para entregar laudos. Quem trocasse os últimos algarismos do endereço via o exame de outra pessoa, e laudos de 2020 continuavam no ar porque a eliminação automática tinha parado. A autoridade multou o centro em 16 mil euros, por não fiscalizar bem a segurança confiada ao fornecedor, e o fornecedor em 12 mil, por demorar a instalar uma correção disponível [@italia2026].

Na Grécia, uma loja franqueada ativou 15 linhas de telefone em nome de uma cliente que não sabia de nada. Ela descobriu ao ser chamada a depor. A loja, operadora, descumpriu o procedimento da Vodafone e foi multada em 40 mil euros. A Vodafone, controladora, recebeu 350 mil por falhas nas medidas, na escolha e na supervisão de quem trabalhava por ela, mais 200 mil por informar dados errados à promotoria depois de saber do problema, e 150 mil por outra lei [@grecia2025].

O segundo caso responde a uma objeção honesta: "mas foi a loja que errou". Errou, e pagou. A escolha e a supervisão da loja eram deveres da outra. São decisões do GDPR, em outro sistema. O raciocínio do art. 39 é parente próximo, e o resultado no Brasil dependeria da ANPD e dos tribunais daqui.

## O art. 42 responde a perguntas diferentes conforme quem pergunta
A seção sobre danos parece um bloco. São várias regras, cada uma para um leitor (arts. 42 a 45) [@lgpd]:

| Quem pergunta | O que a lei diz | Onde |
|---|---|---|
| A pessoa: "quem me repara?" | o controlador ou o operador que causar dano em violação à lei | art. 42, *caput* |
| "Posso cobrar tudo do operador?" | responde junto se descumpriu a lei de proteção de dados ou as instruções lícitas | art. 42, § 1º, I |
| "E se há dois controladores?" | respondem juntos os diretamente envolvidos no tratamento | art. 42, § 1º, II |
| "E se eu não consigo provar?" | o juiz pode inverter o ônus da prova, em certas condições | art. 42, § 2º |
| Quem pagou: "e os outros?" | direito de regresso, na medida da participação | art. 42, § 4º |
| O agente: "como me livro?" | provando que não tratou, que não violou a lei ou que a culpa foi só do titular ou de terceiro | art. 43 |
| O consumidor: "vale o meu código?" | continuam as regras da legislação de consumo | art. 45 |

*Responder junto*, ou responsabilidade solidária, quer dizer que a pessoa pode cobrar o valor inteiro de qualquer um dos responsáveis. O acerto entre eles é problema deles. O guia da ANPD vê a solidariedade do operador como exceção: em regra, a responsabilidade é do controlador [@guiaagentes, p. 18].

A palavra **lícitas** no inciso I trabalha muito. O operador que cumpre uma ordem ilegal não ganha abrigo nela. O regulamento europeu acrescenta um dever que a lei brasileira não escreve: o operador deve avisar o controlador se achar que uma instrução viola a norma (art. 28, 3) [@gdpr]. Boa cláusula para se copiar.

::: debate É preciso provar culpa?
**De um lado**, quem lê os arts. 42 e 43 como responsabilidade por culpa: responde quem descumpriu um dever da lei. **Do outro**, quem vê responsabilidade objetiva, que dispensa a culpa. Ana Luisa Tarter Nunes defendeu na UnB, em 2023, uma construção com **dois regimes** a partir do art. 44: um para o tratamento que viola a legislação, outro para o que frustra a segurança que a pessoa podia esperar [@nunes2023, p. 152-157]. Para ela, o tratamento feito pelo poder público tem responsabilidade objetiva por força da Constituição [@nunes2023, p. 141-144].

**Para o desenho**, a divergência importa menos do que parece. Nas duas leituras, quem consegue mostrar a instrução dada, a medida adotada e a verificação feita está em situação melhor do que quem só tem o contrato. O resto é com o jurídico e com os tribunais.
:::

## "Foi culpa de terceiro": uma saída mais estreita do que parece
O art. 43 livra o agente que provar culpa **exclusiva** do titular ou de terceiro [@lgpd]. Duas perguntas aparecem em toda conversa depois de um vazamento.

**O invasor é o terceiro que me livra?** Em dezembro de 2024, a Terceira Turma do STJ julgou o caso de uma concessionária de energia atacada. Decidiu, por unanimidade, que a culpa exclusiva de terceiro não estava comprovada. O tratamento foi considerado irregular porque não oferecia a segurança que a pessoa podia esperar [@araujo2025, p. 229-230]. Li a ementa transcrita nesse artigo, e não o acórdão inteiro. A palavra que pesa é "exclusiva": se faltou medida de segurança, a culpa do invasor tem companhia.

**O fornecedor é o terceiro que me livra?** Não encontramos, nesta busca, uma decisão do STJ que resolva a divisão entre controlador e operador contratado. Dois sinais apontam para a cautela. O art. 39 manda o controlador verificar o operador, e quem devia verificar dificilmente é estranho ao resultado. E o tribunal europeu admite multar o controlador por operações feitas pelo operador, na medida em que possa ser responsável por elas [@nvsc2023]. É argumento da aula para levar ao jurídico, e não previsão de sentença.

Para quem projeta, a consequência independe do desfecho. Guarde com data o que foi exigido, o que foi conferido e o que o fornecedor respondeu. Esse arquivo é a diferença entre "confiamos neles" e "pedimos, verificamos em maio, e aqui está".

## O encarregado de 2024 é mais detalhado que o de 2018
A lei dedica ao encarregado um artigo curto. Em julho de 2024, a Resolução CD/ANPD nº 18 encheu os espaços [@res18]. O que mudou para quem monta a função:

| Pergunta | Resposta da resolução | Artigo |
|---|---|---|
| Como se nomeia? | por ato formal: documento escrito, datado e assinado, com as atividades | 3º |
| E nas férias? | substituto formalmente designado | 4º |
| O operador precisa ter um? | não; é opcional e conta como boa prática | 6º |
| O que se publica? | nome completo e contato, em lugar de destaque; se for empresa, também o nome da pessoa responsável | 9º |
| O que a organização deve a ele? | meios, autonomia técnica, consulta nas decisões estratégicas e acesso a quem está no topo | 10 |
| Precisa de diploma ou certificado? | não | 14 |
| Pode acumular funções? | sim, se der conta e não houver conflito de interesse | 19 |

Uma caixa postal do tipo "encarregado arroba escola" não cumpre a regra sozinha: é contato, e não identidade. O próprio guia dá esse exemplo [@guiaenc, p. 20]. Também não vale nomear um departamento. O encarregado é uma pessoa natural ou jurídica [@guiaenc, p. 16].

O **conflito de interesse** é o ponto fino. Ele pode surgir quando a mesma pessoa toma decisões estratégicas sobre o tratamento [@res18, art. 19], e o guia cita chefias de recursos humanos, tecnologia, finanças e saúde como posições que costumam gerar o problema [@guiaenc, p. 35]. A avaliação é caso a caso. O tribunal europeu usa um critério próximo: o conflito existe quando a outra função leva a pessoa a **determinar os objetivos e os métodos** do tratamento que ela deveria examinar [@xfab2023, § 46]. É a pergunta "quem decide?" aplicada pela segunda vez, agora a uma pessoa.

O caso de Berlim mostra a figura completa. O encarregado de uma empresa de comércio eletrônico dirigia duas prestadoras do mesmo grupo que tratavam dados **em nome daquela empresa**. Tinha de fiscalizar o que ele próprio comandava. Houve advertência em 2021, nada mudou, e em 2022 veio multa de 525 mil euros, ainda sujeita a recurso na data da nota [@berlim2022].

## Quem está dispensado, e uma contradição no próprio guia
A Resolução nº 2, de 2022, dispensa **agentes de pequeno porte** de indicar encarregado. Eles precisam, mesmo assim, manter um canal de comunicação com os titulares [@res2, art. 11]. A dispensa não vale para quem faz tratamento de alto risco, para quem passa do limite de receita e para quem integra grupo econômico que passa dele [@res2, art. 3º].

Alto risco tem definição própria: um critério geral, como a larga escala, **somado** a um específico, como o uso de dados sensíveis ou de dados de crianças, adolescentes e idosos [@res2, art. 4º]. Uma escola de idiomas com turmas infantis precisa fazer essa conta antes de se declarar dispensada. E é ela quem prova: se a ANPD pedir, tem quinze dias para comprovar o enquadramento [@res2, art. 5º].

Cuidado com um trecho do guia do encarregado. O texto da página 9 diz que continuam obrigadas as empresas com receita anual acima de 360 mil e até 4,8 milhões de reais. A figura da página 10 diz outra coisa: obrigadas são as que passam **de 4,8 milhões** [@guiaenc, p. 9-10]. A resolução remete ao limite superior da lei das pequenas empresas [@res2, art. 3º], o que combina com a figura, e um exemplo do mesmo guia trata uma empresa de 2,5 milhões como de pequeno porte e só a obriga pelo alto risco [@guiaenc, p. 11-12]. Parece erro de redação do texto. Guia orienta e norma obriga: na dúvida, leia a resolução e pergunte.

Uma curiosidade do mesmo tipo está na lei. O art. 23, III, manda o poder público indicar encarregado *nos termos do art. 39*, que trata de instruções ao operador. O artigo do encarregado é o 41 [@lgpd]. Até texto vigente tem remissão torta. É mais uma razão para ler a fonte.

## Pessoa física, matriz e filial: três lugares em que o papel escorrega
**A profissional que atende sozinha.** Uma médica com consultório próprio controla os prontuários que guarda no computador. A mesma médica, empregada de um hospital, não é agente de tratamento, mesmo quando assina o contrato da nuvem em nome dele. São os exemplos 1 e 2 do guia [@guiaagentes, p. 12]. O que mudou foi em nome de quem ela age.

**O grupo econômico.** Matriz e filial com personalidades jurídicas distintas são organizações distintas para estes papéis. No exemplo do guia, a filial brasileira opera na campanha que a matriz definiu, controla a folha dos seus empregados, e as duas controlam juntas um serviço que criam em conjunto [@guiaagentes, p. 16]. Quem centraliza dados de um grupo "porque é tudo a mesma empresa" está, nessa leitura, passando dados entre organizações. O "data lake corporativo" merece uma linha de registro por empresa que manda dados para ele.

**O serviço interno.** O centro de serviços que atende cinco empresas do grupo costuma ser operador das cinco. No dia em que resolve cruzar os cadastros para achar clientes em comum, por iniciativa própria, mudou de papel naquele uso. É a Envia Já de novo, agora com o mesmo logotipo no crachá, e por isso mais difícil de notar.

## No setor público, dois órgãos leram o controlador de modos diferentes
Um ministério não tem personalidade jurídica: quem a tem é a União. O guia da ANPD tira a consequência em dois andares. A controladora é a **União**, e o ministério exerce as funções típicas de controlador, inclusive a de indicar encarregado [@guiaagentes, p. 9-11].

O Tribunal de Contas da União, depois de auditar 382 organizações federais, recomendou em 2022 que a ANPD aperfeiçoasse o guia. Para o tribunal, órgãos da administração direta formam uma estrutura única, com **um só controlador e múltiplos operadores** [@tcu1384, item 9.4.2]. A frase não cabe no guia, para o qual o operador é sempre uma pessoa distinta do controlador, e unidades internas não são operadoras [@guiaagentes, p. 18-19].

Quem projeta um sistema compartilhado entre secretarias sente essa diferença na mesa: precisa de contrato entre elas, ou de ato interno? A decisão da ANPD de outubro de 2026 sobre Feira de Santana dá uma pista. A agência mandou a prefeitura registrar o fluxo entre secretarias, com **ato formal para cada compartilhamento**, dizendo finalidade, hipótese legal, prazo e responsabilidades de cada uma [@feira2026, p. 1-2]. O processo ainda aparecia como em andamento na leitura desta aula.

## Do papel ao sistema: onde cada decisão deixa rastro
Um papel que não se vê em lugar nenhum da arquitetura só existe na gaveta. A tradução abaixo é da aula.

| O que o papel pede | Onde se vê no sistema | Prova que se guarda |
|---|---|---|
| Finalidade por tratamento | uma integração por uso, com nome do uso | linha do registro ligada à integração |
| Instrução documentada | configuração versionada: campos, prazo, destino | quem aprovou e quando |
| Operador não usa para si | conta separada, sem cópia para ambientes dele | registro de acessos |
| Subcontratação autorizada | lista de destinos permitidos | aviso de mudança e resposta |
| Fim do uso | tarefa de eliminação com data | comprovante e contagem restante |
| Direitos do titular | busca por pessoa em cada fornecedor | pedido, prazo e resposta |

Leia a segunda linha com Márcia na cabeça. Se a Envia Já oferece uma tela em que qualquer funcionário liga "guardar por 5 anos", a instrução da escola mora naquela tela. Quem pode mexer nela está decidindo em nome da controladora. O desenho dos acessos está em [aula:politicaacesso].

No dia de um incidente, a mesma lista de papéis vira distribuição de tarefas. Decida antes, com nomes:

| Tarefa | Quem responde | Quem ajuda |
|---|---|---|
| Conter e preservar registros | quem opera o sistema atingido | a escola, com acesso aos fatos |
| Dizer quais pessoas foram afetadas | a escola | a fornecedora, com a lista |
| Avaliar se há risco ou dano relevante | a escola | encarregado e jurídico |
| Comunicar à ANPD e às pessoas | a escola [@res15, art. 6º e 9º] | encarregado, na orientação e no contato |
| Registrar o caso, comunicado ou não | a escola, por pelo menos cinco anos [@res15, art. 10] | quem apurou |

A quarta linha costuma surpreender a fornecedora, que quer escrever ela mesma aos alunos para se explicar. O aviso é ato da controladora. A última surpreende a escola: o caso que ela decidiu **não** comunicar também precisa de registro, com o motivo.

A subcontratação é onde o rastro some primeiro. A ANPD recomenda que o operador obtenha autorização formal, genérica ou específica, antes de contratar outro [@guiaagentes, p. 20]. O comitê europeu foi mais longe em 2024: o controlador deve ter prontos, a qualquer momento, nome, endereço e contato de **todos** os operadores da cadeia, sem depender do risco, e a decisão final sobre cada um continua dele. Não precisa pedir sistematicamente cópia de todos os contratos: avalia caso a caso [@edpb2024, p. 2]. É uma resposta institucional ao horizonte de que falamos em "A ideia": já que ninguém enxerga longe, que a lista venha até você.

# quebre
## A primeira multa brasileira foi sobre papéis que ninguém ocupou
Na primeira passada, o registro repetia "operadora" onde o fato dizia outra coisa. A falha mais básica é anterior: ninguém escreveu papel nenhum.

**Telekall, 2023.** A primeira sanção da ANPD a uma empresa privada começou com a denúncia de que ela oferecia uma lista de contatos de eleitores para campanha, em Ubatuba, nas eleições de 2020. A agência apontou falta de base legal, falta de comprovação do encarregado e descumprimento do dever de atender à fiscalização. Pela falta do encarregado, veio **advertência**. As duas multas, de 7.200 reais cada, foram pelas outras infrações. O valor ficou no limite de 2% do faturamento, por ser microempresa [@telekall2023; @teletime2023].

O detalhe que mais ensina está na defesa que não funcionou. Microempresas podem ser dispensadas de indicar encarregado. A Telekall não comprovou que **não** fazia tratamento de alto risco, condição da dispensa [@telekall2023]. Quem usa a exceção carrega o ônus de mostrar que cabe nela.

**Vinte empresas grandes, 2024 e 2025.** A ANPD escolheu 20 organizações citadas com frequência em reclamações de titulares, porque não indicavam encarregado ou tinham canais que não funcionavam. Na lista estavam rede social, companhia aérea, operadora de telefonia e serviço de crédito. Em abril de 2025, noticiou-se que todas tinham adotado medidas [@sup20]. Li a notícia em um veículo do setor, e não o processo.

**Feira de Santana, 2026.** Em setembro de 2025, a prefeitura publicou no diário oficial uma lista de beneficiários do passe livre com nome, número do cartão e informação ligada à condição de saúde. A decisão da ANPD aponta seis condutas. Entre as correções: nomear o encarregado, publicar a política de privacidade, criar o registro de tratamentos e pôr uma avaliação antes de publicar no diário [@feira2026, p. 1-6].

Repare no que os três casos têm em comum. Nenhum começou com um fiscal lendo contratos. Começaram com **alguém que se sentiu exposto ou não foi atendido**. O papel vazio aparece quando uma pessoa bate à porta.

## "Operador no contrato, controlador no fato" foi achado com um site vazio
Cristiana Santos e colegas testaram o rótulo de um setor inteiro. Os serviços que exibem aqueles avisos de cookies se apresentam como operadores a serviço de cada site, e a associação que padroniza o mercado também os descreve assim. Os pesquisadores instalaram um dos mais populares em uma **página vazia** e observaram o que acontecia.

O aviso de consentimento carregava também uma imagem invisível de um domínio do próprio fornecedor, que gravava um identificador por visitante. A dona do site não tinha como separar as duas coisas. Com base nisso, os autores concluem que, naquele cenário, o fornecedor processa dados para fins próprios e deve ser tratado como controlador. Eles descrevem quatro situações assim, e a conclusão deles é sobre cada tratamento, e não sobre a empresa [@santos2021, p. 8-9, 19].

São limites do estudo: dois fornecedores instalados, tela de 2021, e uma análise jurídica das autoras, que não é decisão de tribunal. O método, porém, é um presente para quem faz arquitetura. **Instale em um ambiente vazio e veja para onde os dados vão.** É uma tarde de trabalho e testa o contrato de um jeito que a leitura não testa.

Com inteligência artificial, a história se repete. Cobbe, Veale e Singh observam que provedores usam dados de clientes para melhorar o serviço, caso em que provavelmente são controladores, e tentam se apresentar como operadores no contrato [@cobbe2023, p. 8 do PDF]. É a pergunta que a Envia Já fez a Márcia. O contrato de IA tem aula própria: [aula:fornia].

## O contrato perfeito ainda não prova nada sobre a prática
Orlando Amaral, Sallam Abualhaija e Lionel Briand conferiram contratos reais de tratamento contra as exigências europeias. Em 30 deles, havia **582 violações genuínas**, uma média de 19 por contrato. O programa dos autores achou 483 e deu 93 alarmes falsos [@amaral2023, p. 1].

Dá para refazer as taxas anunciadas: $483/582 \approx 83{,}0\%$ das violações encontradas, e $483/(483+93) \approx 83{,}9\%$ dos alertas corretos. Ou seja, em cada seis violações, uma passa. Serve para priorizar a leitura humana, e não para dispensá-la.

O limite mais fundo é outro. Uma cláusula ausente é visível no papel. Uma cláusula presente e descumprida, não. Vinte contratos impecáveis convivem bem com vinte fornecedores que nunca apagaram um arquivo. Quem mede conformidade por contratos assinados mede a papelada, e [aula:goodhart] conta o que acontece depois.

## Alargar o conceito também tem conta para pagar
Se controlar é influenciar um pouco, quase todo mundo controla. Quando a responsabilidade se espalha demais, voltamos às muitas mãos por outro caminho: cada um aponta para o vizinho, agora com fundamento.

Há ainda efeitos no mercado. Garrett Johnson, Scott Shriver e Samuel Goldberg acompanharam os fornecedores de tecnologia de mais de 27 mil sites grandes na chegada do GDPR. Na semana seguinte, o uso de fornecedores caiu 15% para residentes na União Europeia. Os sites tendiam a manter os maiores, e a **concentração do mercado subiu 17%**. A mudança no agregado se desfez até o fim de 2018, e persistiu na publicidade, a área mais vigiada [@johnson2023]. Li só o resumo.

Leia nos dois sentidos. A regra fez as empresas perguntarem de quais fornecedores precisavam, e isso é bom. A resposta mais segura para cada uma foi ficar com os gigantes, e isso cria a assimetria que enfraquece o "poder de instruir". Uma escola pequena que concentra tudo em um provedor mundial simplifica o registro e perde a última chance de negociar.

## O encarregado de papel
A Resolução 18 manda dar meios, autonomia e acesso. Entre mandar e acontecer há uma distância que foi medida, ao menos na Europa e em parte aqui.

**Tempo.** Na ação europeia de 2023, a mediana foi de cerca de 46% de encarregados em tempo integral, e 34% eram divididos entre várias organizações [@cef2024, p. 24]. Na Bélgica, 61,3% dos respondentes do setor público disseram ter recursos insuficientes, contra 33,3% no privado [@cef2024, p. 16].

**Lugar.** No Brasil, a pesquisa do Cetic.br de 2025 perguntou de que área vinha o encarregado escolhido dentro da empresa. A mais citada foi tecnologia da informação, com **28%**, e a segunda, a administração, com 19% [@cetic2026, p. 83]. Tecnologia é uma das áreas que o guia da ANPD dá como exemplo de posição de chefia que pode gerar conflito [@guiaenc, p. 35]. O dado não diz se a pessoa chefiava a área. Diz onde olhar.

**Presença.** Entre as empresas que guardam dados de pessoas físicas, 14% declararam ter nomeado encarregado em 2025, ante 19% em 2023. E caiu de 17% para 7% a parcela das que têm site e publicam nele nome e contato [@cetic2026, p. 81-84]. Parte disso pode vir da dispensa dos pequenos, como o relatório lembra. São respostas dadas pela própria empresa, com 1.775 respondentes no módulo. No setor público, o movimento foi inverso: nos órgãos estaduais, a nomeação subiu de 46% para 58% [@cetic2026, p. 94].

Renata Queiroz entrevistou encarregados em atividade no Brasil, em empresas e órgãos públicos, para sua tese na USP. Concluiu que era indispensável regulamentar a função e mudar a lei, que se calou sobre a responsabilidade civil dessa pessoa [@queiroz2021]. A resolução de 2024 veio depois da tese e respondeu a uma parte.

Junte as peças e aparece uma figura conhecida: alguém nomeado para o cumprimento da regra, com 10% do tempo, subordinado a quem precisa contrariar, com o nome no site. Se houver um vazamento, é o nome que todos vão encontrar. **Expor uma pessoa sem lhe dar poder é uma forma de terceirizar o constrangimento.**

## Quem perde quando o papel fica bem definido demais
Os papéis foram feitos para a pessoa titular ter onde bater. Eles podem virar um labirinto. O aluno escreve para a Envia Já, que responde "somos operadores, procure a escola". A escola responde "quem tem o registro é o fornecedor". Cada resposta está correta, e o aluno continua sem saber de onde saiu o telefone dele.

O regulamento europeu fecha uma dessas portas giratórias. Entre controladores conjuntos, a pessoa pode exercer seus direitos contra **qualquer um**, seja qual for o acordo entre eles (art. 26, 3) [@gdpr]. Na lei brasileira, o pedido é dirigido ao controlador (art. 18) [@lgpd]. Nada impede a operadora de receber e encaminhar, com aviso e data. Escreva isso no contrato, e teste uma vez por semestre fazendo o pedido como se você fosse aluna.

Também perde quem não aparece no organograma. As atendentes da Envia Já que leem respostas dos alunos, a pessoa terceirizada que limpa cadastros, a equipe de outro país que rotula mensagens: o vocabulário dos agentes diz "a organização" e apaga essa gente. A regra protege a pessoa titular e está certa em cobrar da organização. Só não prova que o trabalho foi dado em condições de ser feito com cuidado.

# agora
## Exercícios, da primeira linha do registro à banca
Os casos e os números são inventados. Onde há papel jurídico, a solução mostra o raciocínio. A conclusão de um caso real é de quem exerce o direito.

::: exercicio 1. Seis cenas, um papel em cada
Diga o papel da parte em destaque, naquele tratamento, e a pergunta que decidiu.

- **A recepcionista** de uma clínica agenda consultas no sistema.
- **A gráfica** imprime carteirinhas a partir de um arquivo enviado pela biblioteca, e o apaga.
- **A mesma gráfica** guarda os endereços para mandar o próprio catálogo.
- **O eletricista** troca uma tomada na sala dos arquivos.
- **Uma nutricionista** autônoma guarda fichas de quem atende em casa.
- **Duas escolas** organizam um concurso, definem juntas a ficha e dividem os inscritos.
:::

::: solucao
1. Parte da clínica. Age sob a direção dela.
2. Operadora. A biblioteca definiu finalidade, dados e fim.
3. Controladora do novo uso, que ainda precisa de base legal e respeito às instruções.
4. Fora dos papéis, se o contato é acidental. A biblioteca cuida do acesso e do sigilo.
5. Controladora. Age em nome próprio.
6. Provável controle conjunto na inscrição. Depois de dividir os inscritos, cada uma controla o que faz com os seus.
:::

::: exercicio 2. O piso de erro
Uma cooperativa registrou 12 tratamentos com quatro fornecedores. A Sol tem 3 usos como operadora e 1 como controladora. A Lua tem 2 e 2. A Mar tem 4 como operadora. Os 12 usos se completam com a Rio.

(a) Quantos usos tem a Rio? (b) Qual é o menor erro possível de um registro com um papel por empresa, se a Rio só controla? (c) O contrato chama as quatro de operadoras. Quantas linhas erram?
:::

::: solucao
(a) $12-(4+4+4)=0$. O enunciado não fecha: ou a Rio não tem uso nenhum, ou algum tratamento ficou de fora. **Desconfiar do enunciado era parte do exercício**, porque um fornecedor com contrato e sem linha no registro é o achado mais comum de uma revisão.

(b) Sem linhas para a Rio, a soma é $1 + 2 + 0 + 0 = 3$. (c) Erram as linhas em que alguém controla: $1 + 2 = 3$. Aqui o contrato já atinge o piso, por coincidência: em cada empresa, "operadora" é o papel mais frequente ou empata.
:::

::: exercicio 3. O teto que compra cuidado
Uma correção custa 9 mil por ano ao fornecedor. Ela reduz a chance de incidente de 8% para 3%. O dano total seria de 400 mil.

(a) Corrigir vale a pena para o conjunto? (b) Qual é o menor teto de responsabilidade que faz o fornecedor corrigir por conta própria? (c) O teto não sai de 100 mil. Que multa, com verificação de 25% de chance por ano, resolve?
:::

::: solucao
(a) Sim: $0{,}05 \times 400 = 20$ mil evitados, contra 9 mil.

(b) $0{,}05 \cdot L \ge 9$, logo $L \ge 180$ mil.

(c) Com teto de 100, o fornecedor evita 5 mil. Faltam 4. A multa $F$ precisa cumprir $0{,}25F \ge 4$, isto é, $F \ge 16$ mil. Some a pergunta que a conta não faz: a multa por atraso na correção entra no mesmo teto? Se entrar, o fornecedor que já teve um incidente grande no ano perde o incentivo.
:::

::: exercicio 4. Prove o que falta na afirmação
Alguém diz: "se cada fornecedor avisar em até $k$ dias úteis, a pessoa afetada saberá em até $k+3$". Mostre quando a frase é verdadeira e quando falha.
:::

::: solucao
Com uma cadeia de $m$ elos antes do controlador, cada um demorando no máximo $k$, a espera é no máximo $mk+3$. A frase vale quando $m \le 1$, e falha no pior caso quando $m \ge 2$ e $k > 0$.

Para garantir um total $S$ com $m$ elos, é preciso que $\sum d_i \le S - 3$. Prazo igual para todos dá $k \le (S-3)/m$. Outra saída muda a rede em vez do prazo: **exija que qualquer elo avise a controladora diretamente**, em paralelo ao seu contratante. Assim $m=1$ para todos. Ela precisa constar do contrato com o operador e ser repassada aos demais. A conta ainda supõe que alguém percebe o incidente no dia em que ele ocorre, e essa espera anterior não está em $S$.
:::

## Questão de qualificação: a cooperativa de saúde e o assistente
::: exercicio 5. Papéis com fatos em conflito
A Cooperativa Vida Boa, fictícia, reúne 60 clínicas. Ela contratou a Fala Clara para transcrever consultas e sugerir o texto do prontuário. O serviço usa um modelo da Grande Modelo, empresa de fora do país. Os documentos dizem:

- **Contrato:** "a Fala Clara é operadora e segue as instruções da Cooperativa".
- **Anexo técnico:** áudios guardados por 180 dias, "padrão do produto", sem opção de mudar no plano contratado.
- **E-mail da área comercial da Fala Clara:** "usamos correções dos médicos para melhorar a sugestão para todos os clientes".
- **Termo da Grande Modelo**, que ninguém na Cooperativa leu: retenção de 30 dias "para segurança".
- **Clínicas:** cada uma decide se usa. Duas dizem que "quem manda nos prontuários somos nós".
- **Encarregado da Cooperativa:** é também o diretor de tecnologia, que escolheu o produto. Ele deu parecer favorável em um dia.
- **Pedido:** uma paciente quer saber quem ouviu a consulta dela. A Cooperativa a mandou para a Fala Clara, que a mandou de volta.

Em até duas páginas: desenhe os tratamentos e os papéis prováveis, diga o que falta provar, o que você faria **nesta semana** e o que levaria a cada parte. Não dê conclusão jurídica.
:::

::: solucao
**O que quase toda boa resposta vê.** São pelo menos quatro tratamentos: transcrever e sugerir; guardar áudio por 180 dias; melhorar o produto com as correções; reter por segurança na Grande Modelo. O rótulo do contrato cobre bem o primeiro. No terceiro, o e-mail indica finalidade própria da Fala Clara, e o papel provável é de controladora, com base legal por examinar em dado de saúde.

**Onde as respostas se dividem, e as duas podem ser boas.** Quem controla o primeiro uso: cada clínica, a Cooperativa ou ambas? As clínicas decidem usar e respondem pelo prontuário; a Cooperativa escolheu o produto, o prazo e o fornecedor. Uma resposta defende controle conjunto por decisões que se completam. Outra defende que a Cooperativa opera uma plataforma em nome das clínicas. O que resolve é fato: quem pode mudar o prazo? quem pode desligar? a clínica consegue tirar seus dados?

**O prazo de 180 dias** é a pegadinha técnica. Duração é decisão do núcleo. Se ninguém na Cooperativa a examinou, ou ela aceitou o prazo conscientemente e responde por ele, ou deixou o fornecedor decidir.

**O encarregado.** Diretor que escolheu o produto e deu o parecer sobre ele: o conflito precisa ser declarado e examinado. O parecer rápido não prova má-fé. Providência proporcional: outra pessoa examina este caso já, e a acumulação vai para a direção.

**Nesta semana.** Responder à paciente com um nome e uma data, sem devolvê-la à fornecedora. Pedir por escrito a suspensão do uso das correções. Pedir a lista de quem recebe áudio. Não apagar nada às pressas: um registro pode ser necessário ao pedido dela.

**O que cada parte leva.** À Fala Clara: quatro perguntas com prazo. Às clínicas: o desenho dos quatro tratamentos. Ao jurídico: papéis em disputa, base legal, dado de saúde, transferência ao exterior. À direção: o conflito do encarregado.

| Critério | Pontos |
|---|---|
| Separa os tratamentos antes de dar papéis | 25 |
| Usa os fatos contra o rótulo, inclusive o prazo padrão | 20 |
| Apresenta a disputa entre clínicas e Cooperativa com o dado que a resolve | 20 |
| Atende a paciente primeiro | 15 |
| Trata o conflito do encarregado sem acusar a pessoa | 10 |
| Marca o que é jurídico e não decide por ele | 10 |

**Erro grave**, que derruba a nota: concluir que "o contrato resolve" ou que a paciente deve aguardar o fim da análise.
:::

## Para usar na segunda-feira: uma ficha e seis perguntas
A ficha cabe em meia página por tratamento. Esta está preenchida com o caso da escola.

| Campo | Preenchido |
|---|---|
| Tratamento | avisar aula por mensagem |
| Finalidade, em uma frase | reduzir faltas lembrando a aula do dia seguinte |
| Dados e pessoas | nome, telefone, turma; alunos matriculados |
| Prazo e fim | 30 dias após o envio; eliminação com comprovante |
| Quem decidiu o núcleo | escola, por Márcia, em 3 de fevereiro |
| Quem executa e com que instrução | Envia Já; anexo 2, versão 3 |
| Quem o executor contratou | Nuvem Clara, autorizada em 10 de março |
| Aviso de incidente | 1 dia útil, inclusive por suspeita |
| Última verificação | 12 de maio: dois acessos sem dono, encerrados |
| O que faria reabrir | campo, destino ou finalidade nova |

Faça a primeira com o tratamento que mais gente usa, e não com o mais arriscado: você precisa aprender a preencher antes de acertar o difícil. Depois, mande estas perguntas a **um** fornecedor:

1. Que usos dos nossos dados vocês decidem sozinhos?
2. Quem mais recebe os dados, com nome, país e função?
3. O que acontece com eles 30 dias depois do fim do contrato, e como provam?
4. Em quanto tempo nos avisam de uma **suspeita** de incidente?
5. Que ajustes de prazo e destino estão nas nossas mãos?
6. Se uma pessoa pedir os dados dela a vocês, o que respondem?

A primeira é a que mais rende. A resposta "nenhum" merece o teste do ambiente vazio.

**Quando não usar.** A ficha não serve para um incidente em andamento: aí o plano de resposta vem primeiro. E não a use como prova de conformidade diante da ANPD sem revisão jurídica. Ela é a sua melhor lista de fatos.

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Em que proporção o papel anotado no registro coincide com o papel sugerido pelos fatos?

**Desenho.** Escolha uma organização que aceite participar e sorteie 40 tratamentos do registro. Prepare, para cada um, uma ficha de fatos sem o papel. Duas pessoas treinadas no guia classificam em separado. Compare as duas entre si e, depois, com o registro.

**Medida.** Acordo entre as avaliadoras, corrigido pelo acaso; percentual de divergência com o registro; tipo de divergência, com atenção aos usos próprios do fornecedor.

**Ameaças.** A ficha de fatos pode já induzir o papel: peça a uma terceira pessoa que a revise. Uma organização não representa as demais. E divergência não é ilegalidade: relate como dúvida a examinar.

**Cuidado ético.** Combine antes o que fazer se aparecer um uso sem base legal. Quem pesquisa não pode guardar esse achado para o artigo.

# lembrar
## O debate de agora: dois papéis ainda dão conta?
O par controlador e operador foi pensado para uma encomenda com começo, meio e fim. As decisões europeias esticaram o primeiro termo até caber a página em rede social, o botão, o padrão técnico e o site de anúncios. A alternativa seria criar mais categorias, ou abandonar as categorias e atribuir deveres a quem consegue cumpri-los.

::: debate Rótulo ou capacidade?
**Pelos rótulos.** Dizem antes do dano quem responde. A pessoa titular não precisa entender a cadeia para reclamar, e um contrato pequeno se escreve em uma tarde.

**Pela capacidade.** Cobbe, Veale e Singh propõem repartir a cobrança conforme quem faz o quê para quem, com atenção a quem é central em muitas cadeias ao mesmo tempo [@cobbe2023, p. 8 do PDF]. O argumento é que os papéis atuais não descrevem o poder real entre um provedor mundial e a cliente dele.

**Quando cada lado tem razão.** O rótulo funciona quando o núcleo da decisão está com uma parte só. A capacidade importa quando a parte que "decide" recebeu a decisão pronta. Os dois cabem no mesmo projeto: use o papel para saber quem atende a pessoa e a capacidade para escrever quem faz cada tarefa.
:::

## Quatro perguntas em aberto, e como começar por cada uma
::: aberto Quantos registros brasileiros têm o papel errado?
Achamos pesquisas que contam encarregados nomeados e canais oferecidos [@cetic2026]. Nesta busca, não encontramos uma que compare o papel registrado com a prática. **Método:** amostra de tratamentos em organizações que aceitem abrir o registro, com duas pessoas classificando cada um sem ver o papel anotado. **Dado:** taxa de acordo e tipos de erro. **Ameaça:** quem aceita abrir o registro costuma ser quem cuida dele.
:::

::: aberto Verificar o operador reduz incidentes?
O art. 39 manda verificar, e as decisões europeias punem quem não verifica [@italia2026; @grecia2025]. Punição não prova eficácia. **Método:** sortear, entre fornecedores parecidos, quais recebem uma verificação técnica no semestre. **Dado:** correções atrasadas e contas sem uso antes e depois. **Ameaça:** o fornecedor avisado arruma a casa para a visita.
:::

::: aberto A autonomia do encarregado muda decisões?
A pesquisa europeia mede tempo, orçamento e posição [@cef2024]. Falta ligar isso a um desfecho. **Método:** acompanhar pareceres do encarregado e anotar quantos mudaram o projeto. **Dado:** versão do projeto antes e depois do parecer. **Ameaça:** projeto muda por outros motivos, e o parecer pode chegar depois da decisão.
:::

::: aberto Como repartir tarefas entre controladores conjuntos?
Mahieu e colegas mostram que o critério falta [@mahieu2019, p. 16 do PDF], e o tribunal europeu tem respondido cortando etapas [@fashion2019; @iab2024]. **Método:** comparar acordos publicados por tipo de serviço e ver quem ficou com atendimento, segurança e aviso de incidente. **Dado:** o texto dos acordos. **Ameaça:** publicado não quer dizer praticado.
:::

## O que esta aula defendeu, e o que a faria mudar de ideia
Cinco ideias para levar.

1. O papel é do par organização e tratamento. Um registro por empresa erra por construção sempre que alguém tem dois papéis.
2. Controla quem decide o núcleo: finalidade, dados, pessoas, prazo, destinatários. A casca técnica pode ficar com quem executa.
3. O art. 39 tem dois verbos. Instruir sem verificar deixa a responsabilidade no lugar e a informação em outro.
4. O encarregado orienta e faz a ponte. Dar a ele a decisão estraga a orientação, e dar a ele o nome sem os meios estraga a ponte.
5. O teto do contrato, a verificação e o prazo de aviso são peças de segurança, tanto quanto a cifra.

A primeira ideia é uma conta dentro de uma definição do guia, e a terceira vem do texto da lei. A quinta depende do modelo que você viu: se uma pesquisa mostrasse que tetos baixos não mudam o cuidado dos fornecedores, eu a reescreveria. A segunda pode mudar por decisão da ANPD, que ainda pode rever o guia de 2022, documento que se declara não vinculante [@guiaagentes, p. 6].

**Data de leitura:** 28 de dezembro de 2026, para a lei, as Resoluções 2, 15 e 18, os dois guias e a lista de decisões da ANPD. Antes de usar, confira se algo mudou. E leve o caso a quem trabalha com a lei: esta aula ajuda a fazer a pergunta certa, e não substitui a resposta de quem pode dá-la.
