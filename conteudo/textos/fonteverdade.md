# ideia
## "Quem manda" são quatro poderes, e eles mudam de mãos em dias diferentes
A primeira passada deu uma regra boa: um cliente, um dono, uma tabela de rotas. A palavra "dono" ainda esconde uma mistura. Quando alguém pergunta quem manda no endereço da Bia, pode estar perguntando quatro coisas.

1. **Quem pode gravar?** Que sistema aceita a mudança quando ela chega?
2. **Quem é acreditado?** Se dois sistemas mostram valores diferentes, qual deles vale, sem discussão?
3. **Quem pode corrigir?** Quem conserta um valor errado, a pedido de quem e com que prova?
4. **Quem guarda a história?** Onde está a prova de que o valor de março era aquele?

Em um sistema só, as quatro respostas coincidem e ninguém percebe que são quatro. A migração as separa. No Banco Alameda, o sistema novo pode receber a escrita da Bia no dia 61, ser acreditado pelo relatório do regulador só no fechamento do mês, aceitar correções do atendimento na semana seguinte e nunca receber os extratos de dez anos atrás, que continuam no antigo.

::: definicao Mando sobre um dado, nesta aula
Para um dado $d$, um grupo de registros $g$ e um instante $t$, o **mando** é a resposta a quatro perguntas: qual sistema grava $d$ em $g$, qual é acreditado quando há diferença, quem corrige e onde fica a história. Um sistema é a **fonte da verdade** de $d$ em $g$, no instante $t$, quando é nele que as duas primeiras respostas coincidem.
:::

A definição é da aula. Ela tem uma consequência que evita brigas: a pergunta "qual sistema é a fonte da verdade?" está incompleta. Falta dizer de que dado, para quem e quando. O mesmo sistema pode mandar no saldo, copiar o endereço e ter perdido o limite de crédito na semana passada.

Kleppmann dá a definição mais usada. O sistema de registro guarda a versão com autoridade e, se outro discordar, o certo é, por definição, o que está nele. Os demais são derivados e podem ser refeitos a partir da origem. O papel vem do uso, e não do produto: nenhum banco nasce fonte [@kleppmann2017, p. 386]. A definição junta gravar e ser acreditado, o que funciona em um sistema estável. A migração separa os dois, e por isso esta aula os conta à parte.

```svg alt="Quatro faixas horizontais, uma por poder. Gravar passa do antigo para o novo no dia 61; ser acreditado, no dia 75; corrigir, no dia 82; a história antiga fica no antigo até o fim" legenda="Leia cada faixa da esquerda para a direita. Cinza é o antigo, verde é o novo. Os dias são inventados. Entre a primeira troca e a última há semanas em que a pergunta 'quem manda?' tem mais de uma resposta certa."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Gravar</text><rect x="14" y="34" width="99.2" height="20" rx="4" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="113.2" y="34" width="272.8" height="20" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="113.2" y="26" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">dia 61</text><text x="22" y="49" font-size="15" text-anchor="start" fill="#94a3b8">antigo</text><text x="378" y="49" font-size="15" text-anchor="end" fill="#34d399">novo</text><text x="14" y="84" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Ser acreditado</text><rect x="14" y="92" width="186.0" height="20" rx="4" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="200.0" y="92" width="186.0" height="20" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200.0" y="84" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">dia 75</text><text x="22" y="107" font-size="15" text-anchor="start" fill="#94a3b8">antigo</text><text x="378" y="107" font-size="15" text-anchor="end" fill="#34d399">novo</text><text x="14" y="142" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Corrigir</text><rect x="14" y="150" width="229.4" height="20" rx="4" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="243.4" y="150" width="142.6" height="20" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="243.4" y="142" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">dia 82</text><text x="22" y="165" font-size="15" text-anchor="start" fill="#94a3b8">antigo</text><text x="378" y="165" font-size="15" text-anchor="end" fill="#34d399">novo</text><text x="14" y="200" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Guardar a história</text><rect x="14" y="208" width="372" height="20" rx="4" fill="#334155" stroke="#94a3b8" stroke-width="2"/><text x="22" y="223" font-size="15" text-anchor="start" fill="#94a3b8">antigo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M14 44H386"/></circle><text x="200" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">cada poder troca de lado no seu dia</text></svg>
```

O intervalo entre as faixas é o lugar onde as migrações se confundem. O novo já grava, e o relatório ainda soma o antigo. O atendimento conserta o endereço no sistema que sempre usou, e a correção some na noite seguinte, coberta pela cópia. Nada quebrou. Cada pessoa obedeceu a uma resposta diferente para uma pergunta que ninguém separou.

## Antes de trocar o dono, descubra se o antigo era mesmo o dono
O sistema que está há trinta anos no centro da empresa parece ser a origem de tudo. Muitas vezes ele é um intermediário antigo. Ian Cartwright, Rob Horn e James Lewis descrevem como isso acontece. Um dia alguém integra um sistema ao mainframe. Depois disso, fica mais cômodo buscar o dado no mainframe do que repetir a integração, e o sistema de origem é esquecido [@cartwright2022]. A recomendação deles é procurar a origem **além** do legado antes de copiar o que o legado oferece.

Os mesmos autores fazem uma observação que vale um dia de trabalho: o fluxo que sai do legado de volta para os sistemas de origem costuma ser o menos compreendido e o menos documentado de toda a integração [@cartwright2022]. Quem desenha a migração olha para o que entra. O que sai, ninguém lembra até parar.

Três perguntas ajudam a separar origem de passagem:

- **Onde a pessoa digitou?** O dado nasce em um gesto: alguém preenche, assina, mede. O sistema desse gesto é o candidato a origem.
- **Se os dois discordarem amanhã, para quem a equipe liga?** A resposta diz quem é acreditado, seja qual for o desenho.
- **Se este sistema fosse apagado e recarregado hoje à noite, o que se perderia?** O que voltar pela carga é cópia. O que não voltar nasceu ali.

A terceira pergunta é a mais reveladora, porque troca uma opinião por um teste. O antigo do Banco Alameda recebe o endereço do cadastro geral, e só a observação "ligar depois das 18h" nasce nele. Migrar o endereço a partir do antigo seria copiar uma cópia. Migrar a observação é outra história: se ninguém a mover, ela morre com ele.

## Dois números iguais podem ser um número só
O Banco Alameda dá a cada cliente uma **nota de relacionamento**. O sistema novo precisa dela, e a primeira ideia foi lê-la no cadastro geral: "lá está a oficial". Alguém conferiu. As 3.200 notas do cadastro batiam com as da planilha do Crédito, sem uma diferença. A equipe comemorou a qualidade do dado.

Lia, do projeto, fez uma pergunta que atrasou a comemoração: **quem escreveu esse número aí?** A resposta levou dois dias. Toda segunda-feira, uma tarefa lê a planilha e grava a nota no cadastro. Os dois lados batiam porque um era a cópia do outro. A conferência tinha comparado a planilha com ela mesma.

A pergunta de costume é "qual sistema tem o dado?". Ela mostra lugares. A que vem antes mostra a origem: **quem o escreveu, e a partir de quê?** Se a resposta for "um processo nosso", o campo não é fonte, é saída. Três testes ajudam quando ninguém lembra.

1. **O usuário da gravação.** O registro do banco diz que conta alterou o campo. Uma pessoa ou um programa?
2. **O erro repetido.** Dois sistemas que acertam o mesmo valor podem ter acertado cada um por si. Dois que trazem o mesmo erro raro dificilmente. É a ideia central do método que Xin Luna Dong, Laure Berti-Equille e Divesh Srivastava criaram para descobrir quais fontes copiam de outras: valor falso compartilhado indica cópia muito mais do que valor verdadeiro compartilhado [@dong2009, p. 1 do PDF].
3. **O empurrão.** Em ambiente de ensaio, mude o valor em um lado e espere um ciclo. Se o outro seguir, você achou o sentido da seta.

As pessoas não fazem essas perguntas por instinto. Em quatro experimentos, Sami Yousif, Rosie Aboody e Frank Keil viram gente confiar do mesmo modo em uma conclusão apoiada por várias fontes independentes e em outra repetida a partir de uma fonte só, até logo depois de dizer que a primeira merecia mais crédito [@yousif2019]. Lemos o resumo. O estudo é sobre opiniões e notícias, e a passagem para bancos de dados é nossa.

Restavam três caminhos. Ler do cadastro, que era rápido e só trocava o nome da dependência. Ler da planilha, que era honesto e prendia o sistema novo a um arquivo prestes a acabar. Ou **achar os dados que formam a nota e refazer a conta**. Lia recomendou o terceiro, que custava cinco semanas.

A conta refeita bateu em 3.061 clientes. Nos outros 139 apareceu o que a igualdade perfeita escondia: em 120, a planilha usava a renda do mês anterior; em 19, ninguém soube explicar. Os números são inventados, e a proporção não é regra.

Agora repare em quem recebe essa lista. Celso mantém a planilha há nove anos. A primeira frase que ele ouviria, se ninguém cuidasse disso, seria "achamos 139 erros seus". O que ele defende é razoável: a planilha existe porque, em 2019, o sistema prometido não saiu, e a área de Crédito não podia parar. O diretor também tem um motivo: já anunciou a data. E Lia tem o dela, que convém admitir: a recomendação dela fica mais forte se a planilha parecer ruim.

Ela levou a lista a Celso antes de levá-la a qualquer outra pessoa. "Estas 139 não batem com a minha conta. Pode ser a minha conta. Você olha comigo?" Dos 19 casos sem explicação, ele resolveu 11 em uma tarde: eram clientes que tinham renegociado dívida, e a regra vivia na cabeça dele. A conta nova é que estava errada nesses.

O custo dessa escolha é real. O diretor soube da lista três dias depois do que gostaria e reclamou. Lia tinha avisado que ela existia e quando chegaria, sem o conteúdo. Avisar que há um problema é um dever com quem decide. Entregar uma acusação antes de ouvir o outro lado não é.

::: exercicio Quatro linhas para o diretor
O diretor escreve: "Se o cadastro e a planilha batem em 100% dos casos, por que gastar cinco semanas?". Responda em até quatro linhas, sem citar Celso como causa.
:::

::: solucao
"Eles batem porque um é cópia do outro: toda segunda, uma tarefa grava a planilha no cadastro. Ler qualquer um dos dois deixa o sistema novo dependente de um arquivo que vamos desligar. Refazer a conta custa cinco semanas agora e evita uma segunda migração. Em até três dias digo quantos casos diferem e por quê."

**Critérios.** Explica a igualdade em uma frase que alguém de fora da tecnologia entende? Diz o que se perde ao escolher o caminho curto? Dá uma data? Fala do arquivo, e não de quem o mantém? Uma resposta que diz "a planilha não é confiável" está errada nos fatos: em 11 casos, era ela que sabia.
:::

Um degrau acima, quem é principal desconfia da palavra "oficial" em qualquer reunião e pede uma coluna no mapa de dados: "escrito por". Quem dirige percebe outra coisa. Durante nove anos, uma decisão de crédito dependeu de uma pessoa e de um arquivo, e ninguém acima dela sabia.

## A ideia tem meio século, e a primeira versão não tinha dono
A pergunta sobre quem grava em cópias do mesmo dado é tão velha quanto as redes. Em janeiro de 1975, Paul Johnson e Robert Thomas publicaram uma nota técnica sobre a base que identificava quem podia entrar na ARPANET. Havia uma cópia em cada lugar que atendia os acessos. No desenho deles, cada processo tem controle completo sobre a própria cópia [@johnson1975, p. 2]. Ninguém manda. Para decidir entre duas mudanças, cada entrada carrega a hora e a identificação de quem a mudou, e vence a mais recente [@johnson1975, p. 5 e 6].

A nota é honesta sobre o alcance. O método serve para **atribuir** um valor, como trocar uma senha. Os autores separam esse caso de um banco geral, em que uma mudança depende do valor anterior, e avisam que ali voltam todos os problemas de coordenação [@johnson1975, p. 3]. Depositar 20 é uma mudança que depende do valor anterior. A nota de 1975 já dizia que o seu desenho não era para contas.

A outra família aparece na mesma década e escolhe um dono. Em 1979, Michael Stonebraker publicou os algoritmos da versão distribuída do INGRES, com mecanismos para atualizar várias cópias e para continuar funcionando quando parte das máquinas cai [@stonebraker1979]. O artigo só foi lido no resumo, e por isso esta aula não descreve os detalhes.

Em 1996, Jim Gray, Pat Helland, Patrick O'Neil e Dennis Shasha deram nome às duas famílias e puseram uma ao lado da outra. No esquema de **grupo**, qualquer cópia pode ser alterada. No esquema de **mestre**, cada objeto tem um dono, só ele altera a cópia principal, e quem quiser mudar pede ao dono [@gray1996, p. 174]. Eles usam uma conta conjunta para explicar: três registros do mesmo saldo, dois talões de cheque e o livro do banco. O sistema funciona porque o livro do banco é o que vale, e o banco recusa o que estoura a conta [@gray1996, p. 173].

Repare em um detalhe do texto: objetos diferentes podem ter donos diferentes [@gray1996, p. 178]. É a mesma ideia da tabela de rotas da primeira passada, um dono por cliente. A migração acrescenta uma dificuldade. O dono de cada objeto **muda uma vez**, e a mudança é o momento perigoso.

## O cartório resolveu isto antes do computador
Há uma instituição que vive de responder quem manda. No Brasil, a propriedade de um imóvel passa de uma pessoa a outra com o registro no Registro de Imóveis. Enquanto o título não é registrado, quem vendeu continua a ser havido como dono [@codigocivil, art. 1.245]. Contrato assinado, chave entregue e dinheiro pago não mudam isso.

O cartório é uma fonte da verdade no sentido mais forte: o registro não descreve a propriedade, ele a **transfere**. E a lei cuidou de quatro coisas que os projetos de migração costumam esquecer.

| A regra do cartório | O que ela resolve | Na migração |
|---|---|---|
| Cada imóvel tem matrícula própria [@lei6015, art. 176] | Um dado, um lugar | Uma linha do mapa de mando por dado e grupo |
| O registro vale desde a hora em que o título foi anotado no protocolo [@codigocivil, art. 1.246] | Ordem de chegada | Um número de ordem no pedido, e não a hora de cada máquina |
| Se o registro não exprime a verdade, o interessado pode pedir que se retifique ou anule [@codigocivil, art. 1.247] | Erro na fonte | Um caminho de correção com prova |
| O juiz pode bloquear a matrícula quando novos registros puderem causar dano difícil de reparar [@lei6015, art. 214, § 3º] | Dúvida sobre quem manda | Parar de gravar enquanto se decide |

A última linha é a mais instrutiva. Bloqueada a matrícula, o oficial não pratica mais nenhum ato nela sem autorização judicial. Quem chega com um título pode anotá-lo no protocolo, e a prioridade fica guardada até a solução [@lei6015, art. 214, § 4º]. Em termos de sistema: **feche a gravação, continue recebendo os pedidos em fila e decida com calma**. É a passagem de mando que a parte "Linha a linha" vai provar, escrita em lei para imóveis.

Existe um segundo tipo de fonte, mais fraco e mais comum. O Cadastro Nacional de Informações Sociais guarda os vínculos de trabalho e as remunerações que o INSS usa para calcular a aposentadoria. O cadastro **relata** o trabalho; não o cria. Quem trabalhou e não aparece ali trabalhou do mesmo jeito. Por isso a lei dá à pessoa o direito de pedir, a qualquer momento, inclusão, exclusão ou retificação, com documentos [@lei8213, art. 29-A].

Chame a primeira de **fonte que constitui** e a segunda de **fonte que relata**. A diferença, que é da aula, decide como tratar uma divergência:

- Na fonte que constitui, o que está escrito vale até ser desfeito. O saldo do Banco Alameda é assim: o lançamento confirmado é o dinheiro da pessoa.
- Na fonte que relata, o mundo tem a última palavra. O endereço da Bia é onde ela mora, e nenhum banco de dados muda isso.

Um projeto que trata endereço como saldo recusa a correção de quem sabe a resposta. Um que trata saldo como endereço aceita "conserto" onde deveria exigir um lançamento.

## Seis nomes vizinhos
| Nome | O que responde | Onde se confunde com fonte da verdade |
|---|---|---|
| Fonte da verdade | Quem grava e é acreditado, agora | É o assunto desta aula |
| Dado mestre, ou registro de ouro | Qual é a melhor versão, montada de várias | Pode ser montado de cópias e não mandar em nenhuma |
| Registro de referência | Que fonte o governo é obrigado a usar | Define quem é acreditado, e pode reunir várias fontes |
| Réplica | Onde ler mais perto ou mais rápido | Tem o valor, e nunca o mando |
| Registro de mudanças | O que mudou, em que ordem | Prova a história; não decide quem podia mudar |
| Cópia de segurança | Como era ontem | Restaurar traz o valor e não devolve o mando |

A terceira linha é lei brasileira recente. A Lei do Governo Digital define os registros de referência como informação íntegra e precisa, vinda de uma ou mais fontes, centralizadas ou não [@lei14129, art. 4º]. O Decreto 13.201, de 9 de dezembro de 2026, tornou o uso deles obrigatório para os órgãos federais, manda acessá-los por interoperabilidade e exige que o responsável ofereça um canal para a pessoa pedir correção [@decreto13201, art. 33 e 39]. O mesmo decreto revogou o anterior, de 2019 [@decreto13201, art. 54]. A escolha do legislador combina com esta aula: diz quem é acreditado, manda ler de lá em vez de copiar e deixa uma porta para o erro.

O número da segunda linha também tem pesquisa. Panagiotis Lepeniotis ouviu, em entrevistas dentro de empresas, a definição de dado mestre de cada cargo. Para as diretorias de tecnologia, era a ferramenta que mantém o registro de ouro. Para as de finanças, uma versão limpa dos clientes. Para a de dados mestres, uma versão única da verdade, e a pessoa pensava em produtos [@lepeniotis2020, p. 159]. A mesma expressão, três assuntos. Não é um bom ponto de partida para decidir quem grava.

# imagine
## Onde a ficha da biblioteca acerta, onde engana e o que ela esconde
**Onde acerta.** A ficha é um objeto só. Ela não pode estar nos dois prédios, e por isso o direito de emprestar também não. Quando o mundo físico impede a cópia, ele impede dois donos de graça. O computador copia tudo sem esforço, e a exclusividade precisa ser construída.

**Onde engana.** A história parece instantânea: a ficha sai do A e chega ao B. No meio há um carrinho na rua. Enquanto a ficha está nele, **nenhum** prédio pode emprestar o livro. Quem chega ao balcão nessa meia hora ouve "volte daqui a pouco". Toda passagem de mando tem esse carrinho. O que se escolhe é o tamanho da meia hora, e não a existência dela.

**O que esconde.** A lista na porta parece ser a autoridade. Não é. Se a lista disser que a ficha da Ana está no A e a gaveta do A estiver vazia, ninguém empresta nada, por mais errada que a lista esteja. A lista ajuda a pessoa a ir ao prédio certo. Quem impede o erro é a gaveta. Essa distinção, entre a **dica** e a **trava**, vai resolver mais adiante um problema que a primeira passada deixou em aberto: o que acontece quando a tabela de rotas cai.

# preveja
## Dois donos parecem funcionar, até as duas mãos se moverem no mesmo intervalo
A previsão mais comum é que, se os dois sistemas se copiam depressa, tanto faz quem grava. Vale testar a ideia na sua máquina, com o menor exemplo possível. O saldo é 100. No mesmo intervalo entre duas cópias, o antigo recebe um depósito de 20 e o novo, um de 30. Depois, a sincronização faz o que quase toda ferramenta faz por padrão: a gravação mais recente cobre a outra.

```python rodar
base = 100
antigo = base + 20
novo = base + 30
ultimo_a_gravar = novo
print("No antigo:", antigo, "| no novo:", novo)
print("Depois da sincronização:", ultimo_a_gravar)
print("O certo seria:", base + 20 + 30)

for a, b, historia in [
    (120, 120, "dois depósitos de 20"),
    (120, 120, "nenhum depósito, saldo já era 120"),
]:
    print("As cópias mostram", a, "e", b, "|", historia)
```

Vinte reais sumiram, sem mensagem de erro, e as duas cópias agora concordam. A segunda parte do programa mostra por que nenhuma ferramenta esperta conserta isso olhando para os saldos. As duas histórias, "houve dois depósitos de 20" e "não houve depósito nenhum", chegam à sincronização com os mesmos números, 120 e 120. A resposta certa é 140 em uma e 120 na outra. **Um programa que recebe a mesma entrada não pode devolver duas respostas.** A informação que faltava, quem fez o quê, foi jogada fora quando cada lado guardou só o resultado.

Enviar as operações em vez dos saldos resolve este caso e abre outros: a conta que não pode ficar negativa, o eco de uma mudança que volta para quem a fez, o mesmo número dado a dois clientes. A prova completa, os tipos de conflito e a frequência deles são o assunto de [aula:bidirecional]. Aqui fica a conclusão que esta aula usa: enquanto der para ter um dono, tenha um.

## Quando dois lados gravando é aceitável
A regra tem exceções honestas. As condições abaixo são da aula, e a vizinha as discute com o cuidado que merecem.

| Situação | Por que dá certo | O que ainda pede atenção |
|---|---|---|
| Cada lado grava campos ou clientes diferentes | São dois sentidos únicos, e não um sentido duplo | O mapa que diz quem grava o quê precisa ser conferido |
| As operações dão o mesmo resultado em qualquer ordem | Juntar não perde nada; veja [aula:crdt] | Limites, como "nunca abaixo de zero", continuam sem garantia |
| Uma pessoa só usa os dois lados, um de cada vez | O intervalo entre as escritas é maior que a cópia | Celular sem rede quebra a suposição |
| O conflito é raro, visível e barato, e alguém o resolve | A pessoa sabe o que quis dizer | Só vale se houver alguém com tempo e nome |

A primeira linha explica muitos casos em que alguém diz "sincronizamos nos dois sentidos há anos e nunca deu problema". Quase sempre há um dono por campo que ninguém escreveu. O arranjo funciona por um acordo invisível, e quebra no dia em que uma tela nova grava o campo do outro.

Ford, Richards, Sadalage e Dehghani partem de uma regra curta: é dono da tabela o serviço que grava nela. Eles mesmos avisam que ela emperra quando vários gravam [@ford2022, p. 250]. Uma das saídas que descrevem serve bem aqui: um lado vira delegado, o único que grava, e o outro pede a ele. A escolha pode seguir o assunto, quem mais cuida daquele dado, ou a operação, quem precisa de mais desempenho e disponibilidade [@ford2022, p. 258]. Na convivência entre antigo e novo, e isto é da aula, os dois critérios podem apontar para lados opostos: o novo entende melhor o assunto, e o antigo ainda aguenta a carga. Escreva qual venceu, e até quando.

A documentação do PostgreSQL 19 mostra o que o produto faz quando não há dono. Se uma linha foi alterada dos dois lados, a mudança que chega é aplicada assim mesmo, e o conflito só aparece no registro quando a gravação da hora das transações está ligada [@pgconflitos, seção 29.8]. A perda do exemplo é o comportamento documentado.

## Três previsões que costumam falhar
**"Nosso sistema já tem um dono por tabela."** Vinicius Nogueira e colegas perguntaram a 53 profissionais que usam microsserviços, 41 deles no Brasil. Em 18 casos, ou 34%, mais de um serviço administrava as mesmas tabelas [@nogueira2024, p. 4 e 8]. A amostra veio de convites entre conhecidos, e não representa o país. Ela mostra que o mando dividido existe em equipes que escolheram um estilo criado para evitá-lo.

**"O dono do dado é uma questão técnica."** Riikka Vilminko-Heikkinen e Samuli Pekkola acompanharam dois projetos de dados mestres em um município durante 32 meses. O resumo relata que a posse do dado se destacou, tinha características próprias diante de papéis e responsabilidades, e afetou o andamento do projeto [@vilminko2019]. Quem responde pelo endereço é uma pergunta sobre pessoas antes de ser sobre bancos.

**"Definir o dono atrasa o projeto."** Atrasa. Stefan Strobl conta o caso de uma universidade cujo sistema novo acabou dividido em duas tecnologias, com uma equipe em cada uma, por motivo mais político do que técnico. O cadastro mestre ficou isolado de um lado, com fronteiras bem definidas, e pela primeira vez na história da casa a posse do dado foi imposta pela técnica [@strobl2019, p. 76]. O ganho veio de uma parede que ninguém tinha planejado. O seu projeto pode planejá-la.

::: exemplo Uma previsão para fazer antes de continuar
Escolha um dado que aparece em mais de uma tela da sua empresa: um telefone, um preço, um limite. Escreva em um papel qual sistema manda nele. Pergunte a três pessoas de áreas diferentes, em separado. Se vierem duas respostas, você achou uma das linhas que esta aula ensina a preencher. A divergência não é erro delas: até hoje, ninguém precisou responder.
:::

# rodar
## O calendário do mando, fase por fase
A figura das quatro fases, na parte seguinte da aula, diz quem grava. Para conduzir uma migração, falta o resto da linha: quem é acreditado, para onde corre a cópia, o que acontece com quem se engana e o que precisa estar provado para sair dali. A tabela é da aula e serve para um dado e um grupo de clientes. Outro dado pode estar em outra linha no mesmo dia.

| Fase | Quem grava | Quem é acreditado | Sentido da cópia | Para sair da fase |
|---|---|---|---|---|
| 1. Sombra | Antigo | Antigo, sempre | Antigo para novo | Diferenças explicadas, e não só contadas |
| 2. Leitura no novo | Antigo | Antigo, quando há diferença | Antigo para novo | Atraso da cópia medido e aceito por quem usa a tela |
| 3. Passagem | Ninguém, por instantes | Antigo, até o último registro | O que faltava, até zerar | Fila vazia e conferida |
| 4. Escrita no novo | Novo | Novo | Novo para antigo | Cópia de volta conferida, também por quem lê no antigo |
| 5. Sem volta | Novo | Novo | Nenhum | História antiga guardada ou descartada de propósito |

Três observações sobre as linhas.

**A fase 2 é a mais mal compreendida.** O novo já responde às telas, e muita gente conclui que ele já manda. Não manda. Se a tela mostrar 100 e o antigo tiver 130, o certo é 130. A diferença entre responder e ser acreditado precisa estar escrita, porque o atendimento vai olhar a tela.

Ela também é a fase confortável. Kleppmann elogia a troca gradual entre duas visões derivadas da mesma origem, porque cada etapa se desfaz sem dano [@kleppmann2017, p. 497]. A folga vem de a origem ficar parada. Na fase 3, é a origem que muda de lugar, e o elogio deixa de valer.

**A fase 3 existe mesmo quando ninguém a planeja.** Se o plano não a menciona, ela acontece do pior jeito: alguns segundos em que os dois gravam. A parte "Linha a linha" prova por que ninguém gravar é melhor.

**A seta da fase 4 aponta para trás.** O antigo vira cópia. Ele ainda alimenta relatórios, telas esquecidas e outros sistemas que ninguém migrou. A primeira passada parou aqui, no "o antigo copia". O caso real da parte "Quebre de propósito" mostra o que acontece quando essa seta de volta é testada pela metade.

Como passar o tráfego por essas fases é assunto de [aula:sombra], de [aula:strangler] e de [aula:corte]. Quando a seta da fase 4 deixa de existir, acaba a volta, e a decisão de cortá-la também mora em [aula:corte].

## Um mapa de mando que o computador confere
Uma tabela em um documento envelhece em silêncio. A mesma tabela em um banco pode ser interrogada. O programa abaixo guarda, para cada dado, qual sistema manda em que dias, e procura os dois erros possíveis: o dia com **dois** donos e o dia com **nenhum**.

```sql rodar
with mando(dado, sistema, de, ate) as (
  values
    ('saldo',    'antigo', 1, 60),
    ('saldo',    'novo',  61, 999),
    ('endereço', 'antigo', 1, 60),
    ('endereço', 'novo',  46, 999),
    ('limite',   'antigo', 1, 60),
    ('limite',   'novo',  64, 999)
), dias as (
  select dado, dia, count(sistema) as donos
  from (select distinct dado from mando)
  cross join range(1, 91) as t(dia)
  left join mando using (dado)
  where dia between de and ate
  group by all
), falta as (
  select d.dado, t.dia, coalesce(donos, 0) as donos
  from (select distinct dado from mando) d
  cross join range(1, 91) as t(dia)
  left join dias on dias.dado = d.dado and dias.dia = t.dia
)
select dado, donos, min(dia) as do_dia, max(dia) as ao_dia
from falta
where donos <> 1
group by dado, donos
order by dado;
```

O saldo não aparece, porque em todos os noventa dias ele tem exatamente um dono. O endereço tem dois donos por quinze dias: o time do cadastro ligou o novo no dia 46, e ninguém desligou o antigo até o 60. O limite passa três dias sem dono, do 61 ao 63. Neste caso alguém vai descobrir pelo telefone, quando um pedido de aumento for recusado pelos dois lados.

Os dois erros têm gravidade diferente. O dia sem dono para o serviço e chama atenção. O dia com dois donos não chama atenção nenhuma e estraga o dado. **Se for errar, erre para o lado de ninguém.** Uma equipe que põe essa consulta para rodar toda manhã, com o mapa real, troca uma surpresa por um aviso. O mesmo princípio de transformar uma regra em teste está em [aula:fitness].

## Qual é o menor pedaço que pode trocar de dono
A primeira passada separou os clientes um a um. Funciona enquanto cada operação toca um cliente só. A conta conjunta da Ana com a Bia já quebra isso: se a Ana migra e a Bia fica, um saque nessa conta tem dois donos.

Dá para descobrir os pedaços possíveis sem adivinhar. Faça um desenho com um ponto por cliente e una com uma linha os clientes que alguma operação muda juntos. Uma **componente** é um conjunto de pontos ligados entre si, direta ou indiretamente, e sem ligação com os outros.

::: teorema Os pedaços que podem migrar sozinhos
Suponha que cada operação de escrita precise de um só dono. Os clientes podem ser divididos em ondas, migradas em **qualquer ordem**, sem que nenhuma operação toque dois donos, se e somente se cada onda é uma união de componentes inteiras.
:::

::: demonstracao
Se cada onda é uma união de componentes, tome uma operação qualquer. Os clientes que ela muda estão ligados entre si, logo na mesma componente, logo na mesma onda. Eles trocam de dono juntos, e a operação nunca encontra dois.

No outro sentido, suponha que alguma onda contenha parte de uma componente e deixe outra parte de fora. Como a componente é ligada, existe uma linha entre um cliente $x$ de dentro e um cliente $y$ de fora. Essa linha veio de uma operação que muda os dois. Migre essa onda primeiro. Depois dela, $x$ é do novo e $y$ é do antigo, e a operação encontra dois donos. Logo, a condição é necessária.
:::

```python rodar
def pedacos(clientes, juntos):
    grupo = {c: {c} for c in clientes}
    for operacao in juntos:
        uniao = set().union(*(grupo[c] for c in operacao))
        for c in uniao:
            grupo[c] = uniao
    return sorted({tuple(sorted(g)) for g in grupo.values()})


clientes = ["ana", "bia", "caio", "davi", "eva", "fabio"]
contas_conjuntas = [("ana", "bia"), ("bia", "caio")]
limite_familiar = [("davi", "eva")]
total_da_agencia = [tuple(clientes)]

casos = {
    "só contas conjuntas": contas_conjuntas,
    "mais o limite familiar": contas_conjuntas + limite_familiar,
    "mais o total da agência": contas_conjuntas + limite_familiar + total_da_agencia,
}
for nome, operacoes in casos.items():
    print(nome)
    for p in pedacos(clientes, operacoes):
        print("   ", " + ".join(p))
```

Leia os três blocos. Só com contas conjuntas, Ana, Bia e Caio formam um bloco, embora a Ana e o Caio não tenham conta juntos: a Bia os liga. O limite familiar junta Davi e Eva. A última regra parece a mais inocente. "Manter o total da agência sempre certo" é uma operação que muda um número comum a todos, e **um único número compartilhado transforma a agência inteira em um pedaço só**.

```svg alt="Seis clientes como pontos. Ana, Bia e Caio ligados em um bloco; Davi e Eva em outro; Fabio sozinho. Uma linha tracejada, total da agência, envolve todos" legenda="As linhas cheias são operações que mudam dois clientes juntos. Sem a linha tracejada há três blocos, que podem migrar em qualquer ordem. Com ela, há um bloco só."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="14" y="44" width="372" height="196" rx="16" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 6"/><text x="200" y="32" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">total da agência: junta todos</text><path d="M70 90L150 140" stroke="#6aaeff" stroke-width="4"/><path d="M150 140L70 190" stroke="#6aaeff" stroke-width="4"/><path d="M245 90L245 190" stroke="#34d399" stroke-width="4"/><circle cx="70" cy="90" r="27" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="70" y="95" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Ana</text><circle cx="150" cy="140" r="27" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="150" y="145" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Bia</text><circle cx="70" cy="190" r="27" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="70" y="195" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Caio</text><circle cx="245" cy="90" r="27" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="245" y="95" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Davi</text><circle cx="245" cy="190" r="27" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="245" y="195" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Eva</text><circle cx="340" cy="140" r="27" fill="#17202c" stroke="#c084fc" stroke-width="3"/><text x="340" y="145" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Fabio</text><text x="110" y="266" font-size="15" text-anchor="middle" fill="#6aaeff">bloco 1</text><text x="245" y="266" font-size="15" text-anchor="middle" fill="#34d399">bloco 2</text><text x="340" y="266" font-size="15" text-anchor="middle" fill="#c084fc">bloco 3</text></svg>
```

É por isso que tantos planos de migração "por cliente" descobrem, tarde, que só dá para migrar tudo. O defeito não está nos clientes. Está em um contador, um limite de grupo, uma numeração sequencial. Há três saídas, e cada uma troca uma coisa por outra:

1. **Migrar o bloco inteiro junto.** Honesto e simples de explicar. Fica maior a onda e maior o estrago se der errado.
2. **Cortar a linha.** O total da agência passa a ser calculado de tempos em tempos, em vez de mantido a cada depósito. Troca exatidão imediata por liberdade. Pergunte a quem usa o total se ele precisa estar certo a cada segundo; quase sempre precisa estar certo às 18h.
3. **Coordenar os dois donos.** Uma operação que atravessa, com compensação se a segunda metade falhar. É o desenho de [aula:saga], e pede código, teste e um estado intermediário visível.

O teorema supõe que você conhece todas as operações. Um relatório que atualiza uma tabela à meia-noite também é uma operação. Procure as linhas do desenho no registro de mudanças do banco, e não na memória da equipe: agrupe o que cada transação alterou em um mês e deixe o programa dizer quem está ligado a quem. O que só acontece no fim do ano não aparece em um mês de registro; para isso, a memória das pessoas ainda é a melhor fonte.

::: limite O que "na mesma onda" não resolve
O teorema trata de quem **grava**. Uma consulta que soma um cliente do novo com um do antigo continua possível, com dois relógios e duas respostas parciais. Ela é assunto de [aula:comporapi], e a visão analítica com duas origens, de [aula:doislagos].
:::

## De onde ler, em cada fase
O desafio da primeira passada comparou o último evento do cliente com o último evento da cópia. Vale generalizar em uma frase: **leia da cópia quando ela já contém tudo o que a pessoa sabe que fez**. A frase tem um limite conhecido. Ela protege cada pessoa contra o próprio passado, e não contra o que outra pessoa acabou de fazer na mesma conta. Se a decisão depende do valor mais novo de todos, como autorizar um saque, leia do dono. Os atrasos de cópia, suas causas e medidas estão em [aula:replica].

Uma regra prática separa as telas em duas listas. Na primeira, as que **mostram**: extrato, histórico, cadastro. Podem ler da cópia, com o horário dos dados visível. Na segunda, as que **decidem**: saque, limite, bloqueio. Leem do dono, mesmo que demore um pouco mais. Quem mistura as duas listas costuma acertar no teste, quando a cópia está em dia, e errar na sexta-feira de pagamento.

# linhas
## A passagem de mando, passo a passo
A figura das fases mostra a troca como uma linha que divide duas cores. Ampliada, ela tem cinco passos, e a ordem deles é o que protege o dinheiro.

1. **Aquecer.** O novo já tem uma cópia e acompanha o antigo com pouco atraso.
2. **Fechar.** O antigo deixa de aceitar escrita para aquele grupo. A partir daqui, ninguém grava.
3. **Escoar.** O que o antigo aceitou até o fechamento termina de chegar ao novo.
4. **Conferir.** Alguém, ou algum programa, compara o último número de ordem e o total dos dois lados.
5. **Abrir.** O novo passa a aceitar escrita, com uma versão maior. O endereço da rota muda.

```svg alt="Linha do tempo com duas faixas. O antigo grava até o ponto fechar. Segue um trecho em que ninguém grava, com escoar e conferir. No ponto abrir, o novo começa a gravar" legenda="O trecho amarelo é o carrinho com a ficha da biblioteca. Ele não pode ser zero. As faixas nunca se sobrepõem, e é isso que o teorema garante."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><rect x="150" y="40" width="110" height="132" rx="4" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="14" y="74" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">antigo</text><rect x="76" y="58" width="74" height="26" rx="4" fill="#475569" stroke="#94a3b8" stroke-width="2"/><text x="113" y="76" font-size="15" text-anchor="middle" fill="#e6edf3">grava</text><text x="14" y="144" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">novo</text><rect x="260" y="128" width="126" height="26" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="323" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">grava</text><text x="205" y="76" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">ninguém</text><text x="205" y="95" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">grava</text><text x="205" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">escoar</text><text x="205" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">conferir</text><text x="150" y="30" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">fechar</text><text x="260" y="30" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">abrir</text><path d="M14 194H386" stroke="#64748b" stroke-width="2"/><path d="M378 188L388 194L378 200" fill="none" stroke="#64748b" stroke-width="2"/><text x="14" y="216" font-size="15" text-anchor="start" fill="#a9b7c6">tempo</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M76 194H386"/></circle><text x="386" y="216" font-size="15" text-anchor="end" fill="#a9b7c6">as faixas nunca se sobrepõem</text></svg>
```

O erro clássico é abrir antes de fechar, "para ninguém esperar". O outro é fechar sem escoar. Os dois nascem de uma vontade boa, a de não incomodar o cliente.

## Por que fechar primeiro é seguro
::: teorema Passagem segura
Suponha que:

- **(H1)** cada lado confere, **no mesmo passo indivisível em que grava**, se tem permissão para aquele grupo;
- **(H2)** o fechamento retira a permissão do antigo, também em um passo indivisível;
- **(H3)** o novo só recebe permissão depois de conter tudo o que o antigo aceitou.

Então, em qualquer instante, no máximo um lado aceita escrita, e toda escrita aceita está no novo quando ele abre.
:::

::: demonstracao
Seja $f$ o instante do fechamento e $a$ o da abertura. Por H3, $f < a$: antes do fechamento o antigo ainda pode aceitar algo que o novo não tem, e a condição não estaria cumprida.

*No máximo um.* O antigo só aceita em instantes em que tem permissão, por H1, e não tem mais nenhuma depois de $f$, por H2. O novo só aceita depois de $a$. Como $f < a$, os dois períodos não se tocam.

*Nada se perde.* Seja $e$ uma escrita aceita pelo antigo. Por H1, conferir e gravar aconteceram no mesmo passo, e esse passo veio antes de $f$. Logo $e$ faz parte do conjunto "tudo o que o antigo aceitou", que já está fixo no instante $f$. Por H3, esse conjunto está no novo em $a$.
:::

A prova é curta porque a hipótese difícil está em uma palavra de H1, **indivisível**. Se o antigo confere a permissão, faz uma pausa e grava depois, o fechamento pode cair na pausa. O pedido passou pela porta quando ela estava aberta e grava com a sala já trancada e fotografada.

A escrita recusada também precisa de cuidado. Quem foi recusado busca a rota de novo e repete o pedido, agora ao dono certo. Para a repetição não depositar duas vezes, o pedido leva um identificador, e o novo guarda os que já atendeu. É o assunto de [aula:idem].

## Teste todas as ordens possíveis, em vez de confiar na prova
O programa abaixo é um verificador de brinquedo. De um lado, um canal que deposita 20. Do outro, a mudança de dono. Cada um avança um passo por vez, e o programa experimenta **todas** as ordens com até doze passos. Ele compara quatro desenhos e conta em quantas ordens o depósito some.

```python rodar
def canal(s, confere, separado):
    destino, versao = s["dono"], s["versao"]
    yield
    while True:
        while destino is None:
            destino, versao = s["dono"], s["versao"]
            yield
        aceita = not confere or versao == s["versao"]
        if separado:
            yield
        if aceita:
            s[destino] += 20
            return
        destino = None
        yield


def mudanca(s, fecha):
    if fecha:
        s["dono"], s["versao"] = None, s["versao"] + 1
        yield
    s["novo"] = s["antigo"]
    yield
    s["dono"], s["versao"] = "novo", s["versao"] + 1


def repetir(ordem, fecha, confere, separado):
    s = {"dono": "antigo", "versao": 1, "antigo": 100, "novo": 0}
    fila = {
        "c": canal(s, confere, separado),
        "m": mudanca(s, fecha),
    }
    for quem in ordem:
        try:
            next(fila[quem])
        except StopIteration:
            del fila[quem]
    return s, sorted(fila)


def explorar(*desenho):
    certos = perdidos = 0
    abertas = [""]
    while abertas:
        ordem = abertas.pop()
        s, vivos = repetir(ordem, *desenho)
        if len(ordem) > 12:
            continue
        if not vivos:
            certos += s["novo"] == 120
            perdidos += s["novo"] != 120
        abertas += [ordem + v for v in vivos]
    return certos, perdidos


desenhos = {
    "copia e troca, sem fechar": (False, False, False),
    "fecha, copia e troca": (True, False, False),
    "fecha, e confere antes": (True, True, True),
    "fecha, e confere ao gravar": (True, True, False),
}
for nome, d in desenhos.items():
    certos, perdidos = explorar(*d)
    print(f"{nome}: {perdidos} de {certos + perdidos} perdem")
```

Compare as linhas duas a duas.

- **Copiar e trocar, sem fechar.** Perde em 4 das 6 ordens. O depósito cai no antigo depois da cópia, ou o canal grava no endereço que já deixou de valer.
- **Fechar, copiar e trocar.** Perde em 2 de 40. Melhorou muito e não resolveu: o canal leu a rota antes do fechamento e gravou depois da cópia. É o defeito da "rota lembrada" da primeira passada.
- **Conferir antes de gravar, em dois passos.** Perde em 2 de 53. A conferência existe, e a pausa entre conferir e gravar deixa passar o mesmo erro. Este é o desenho que recebe "aprovado" em revisão, porque a linha de conferência está lá.
- **Conferir ao gravar, em um passo só.** Nenhuma das 65 ordens perde.

Os números contam ordens, e não chances. Duas em 53 não quer dizer 4% dos depósitos. Em um dia comum, a pausa dura milésimos de segundo e quase nada cai nela. O dia da passagem é o dia em que a carga está alta, a equipe repete comandos e a coleta de memória resolve parar o programa por alguns segundos. Martin Kleppmann descreve essa mesma falha em travas com prazo: o programa recebe a permissão, para por mais tempo do que ela dura e grava quando já não podia. O conserto dele é o destino recusar pedidos com número menor que o último visto [@kleppmann2016]. O estudo completo dessa trava, com as suas armadilhas, está em [aula:lockdist].

O verificador tem limites claros. Um canal, um depósito, nenhuma máquina caindo, e memória comum para os dois lados. Ele refuta desenhos, e não aprova sistemas.

## A rota é uma dica; a permissão é a trava
A decisão de arquitetura da primeira passada tinha um preço: a tabela de rotas precisa estar sempre disponível, e vira um ponto único de falha. O teorema permite baixar esse preço, porque nenhuma das hipóteses menciona a tabela de rotas. H1 e H2 falam de cada **lado**.

Guarde a permissão junto do dado, no próprio banco de cada sistema: uma linha por grupo, com "aceito escrita" e a versão. A gravação confere essa linha na mesma transação. O fechamento é uma mudança nessa linha, na mesma base. A tabela central de rotas passa a servir para uma coisa só, levar o pedido ao lugar provável.

| Se a tabela de rotas... | Com a permissão só nela | Com a permissão junto do dado |
|---|---|---|
| está fora do ar | Ninguém sabe se pode gravar; tudo para | Os canais usam a última rota que conhecem, e o lado errado recusa |
| está atrasada em um canal | O depósito cai no lado errado | O lado errado recusa, e o canal busca a nova |
| foi alterada por engano | Os dois lados obedecem ao engano | Os pedidos são recusados até alguém corrigir |

A terceira linha merece atenção. No desenho da direita, uma rota errada produz recusa, que é barulhenta e se conserta. No da esquerda, produz gravação no lugar errado, que é silenciosa. É a ficha e a lista na porta: a gaveta decide.

O desenho pede que os **dois** lados saibam recusar. No antigo, isso às vezes é a parte mais cara. Um programa de trinta anos com dezenas de pontos de gravação não tem onde pendurar a conferência. As alternativas, da mais forte para a mais fraca: um gatilho no banco que recusa escrita em grupo fechado; tirar do usuário do sistema antigo a permissão de alterar aquela tabela; desligar os canais e as tarefas noturnas que gravam ali. A última depende de alguém lembrar de todas. Na prática, combine duas e deixe um alarme para qualquer escrita no antigo depois do fechamento. O valor esperado desse alarme é zero, e um só toque dele paga o trabalho.

## Quanto tempo ninguém grava
O trecho amarelo da figura tem um tamanho que se calcula. Sejam $D$ o volume a copiar, em registros, $\mu$ a velocidade da cópia e $\lambda$ a velocidade com que chegam mudanças novas, ambas em registros por segundo.

O jeito ingênuo é fechar, copiar tudo e abrir. A pausa é $D/\mu$. O jeito cuidadoso é copiar com o antigo aberto, depois copiar o que mudou enquanto se copiava, depois o que mudou nessa segunda cópia, e só então fechar.

::: teorema A pausa encolhe por um fator constante
Se $\rho = \lambda/\mu < 1$, depois de $k$ rodadas de cópia com o antigo aberto, fechar custa uma pausa de $\rho^k D/\mu$, e as rodadas levaram ao todo $\dfrac{D}{\mu}\cdot\dfrac{1-\rho^k}{1-\rho}$. Se $\rho \ge 1$, nenhuma quantidade de rodadas encurta a pausa.
:::

::: demonstracao
A primeira rodada copia $D$ e demora $D/\mu$. Nesse tempo chegam $\lambda D/\mu = \rho D$ mudanças. A segunda rodada copia $\rho D$, demora $\rho D/\mu$ e deixa $\rho^2 D$. Por indução, depois de $k$ rodadas restam $\rho^k D$. Fechado o antigo, nada mais chega, e copiar o resto leva $\rho^k D/\mu$. O tempo total das rodadas é a soma $\frac{D}{\mu}(1 + \rho + \dots + \rho^{k-1})$, uma soma geométrica. Se $\rho \ge 1$, o resto não diminui de uma rodada para a outra.
:::

Um exemplo com números inventados: 36 milhões de registros, cópia de 2.000 por segundo, 200 mudanças por segundo. Aqui $\rho = 0{,}1$. Fechar e copiar tudo daria uma pausa de 18.000 segundos, **cinco horas**. Cinco rodadas antes de fechar deixam 360 registros, e a pausa cai para **0,18 segundo**. As rodadas levam pouco mais de cinco horas e meia, com o serviço no ar.

Uma equipe da Universidade da Califórnia em Santa Bárbara mediu essa troca ao mover um banco de uma máquina para outra. A cópia repetida reduziu o tempo indisponível em três a cinco vezes e as operações com falha em até dez vezes, em comparação com parar e copiar [@das2010, p. 11]. É um protótipo dos próprios autores, em que o disco era comum às duas máquinas: só o que estava na memória viajava. Uma migração de legado leva tudo e ainda traduz formatos no caminho. O seu $\mu$ é o da tradução, que costuma ser bem menor que o da rede.

A conta ensina o que medir antes: $\lambda$ e $\mu$ **no horário da passagem**. Se a cópia mal acompanha as mudanças às 15h, o teorema avisa que nenhuma paciência resolve às 15h. Mude o horário, acelere a cópia ou diminua o grupo.

Falta somar à pausa o tempo de conferir e o de abrir. Com 0,18 segundo de escoamento, a conferência passa a ser a maior parte. Conferir um número de ordem e um total por grupo cabe em segundos; conferir linha por linha não cabe, e deve acontecer antes, com o antigo aberto. As técnicas de comparação são de [aula:reconciliar] e de [aula:migrarbanco].

## Se tudo cair no meio, quem manda?
A mesma equipe definiu o que é uma passagem segura com falhas: a cada instante, no máximo um lado é dono, e o dado nunca fica órfão para sempre. O instante decisivo é a gravação da decisão no registro do lado de origem. Se a origem gravou "entreguei", o destino é o dono, mesmo que as duas máquinas caiam em seguida. Se não gravou, a origem continua dona. E se a origem cair antes de avisar, o destino precisa **esperar** por ela [@das2010, p. 6].

Essa espera incomoda, e a tentação é pôr um atalho: "se o antigo não responder em cinco minutos, o novo assume". O atalho troca indisponibilidade por risco de dois donos, porque o destino não sabe distinguir uma origem que morreu de uma que está lenta. Em uma migração planejada, com gente acordada, há uma saída melhor. Alguém confere no registro do antigo se o fechamento foi gravado e se a fila zerou, e abre o novo à mão. A decisão que a máquina não pode tomar sozinha com segurança, uma pessoa toma com um telefonema.

| Caiu depois de... | Quem manda | O que fazer |
|---|---|---|
| aquecer | Antigo | Nada mudou; recomece a cópia de onde parou |
| fechar | Ninguém | Reabrir o antigo é seguro, porque o novo não aceitou nada |
| escoar e conferir | Ninguém | Pode abrir o novo ou reabrir o antigo; escolha e escreva |
| abrir | Novo | Reabrir o antigo agora exige trazer de volta o que o novo gravou |

A segunda e a terceira linhas são boas notícias. Até a abertura, desistir custa minutos. A quarta é onde começa o assunto de [aula:corte].

## O Pix faz uma passagem de mando a cada chave que muda de banco
Esse desenho roda no Brasil, em escala de país. Quando uma pessoa leva a chave Pix de um banco para outro, o diretório do Banco Central conduz uma passagem de mando. O manual chama de **doador** o banco que tem a chave e de **reivindicador** o que vai recebê-la. Compare os passos com os da figura [@dictmanual, p. 25 e 30].

| No diretório do Pix | Na passagem desta aula |
|---|---|
| O pedido é aberto, e o doador avisa a pessoa | Aquecer: tudo pronto, nada mudou |
| A chave fica bloqueada para alteração e continua ativa para consulta | Fechar: ninguém grava, todos leem |
| O doador confirma e retira a chave da própria base | O antigo entrega a permissão |
| O diretório bloqueia a chave até o reivindicador confirmar | O carrinho na rua |
| O reivindicador conclui, e o diretório troca os dados | Abrir: o novo manda |

Duas escolhas do manual merecem ser copiadas.

**A leitura continua durante o fechamento.** Bloquear a escrita não obriga a apagar a luz. Quem consulta recebe o valor antigo, que ainda está certo, porque nada mudou.

**O silêncio tem um resultado escrito.** A pessoa tem até sete dias para responder. Na portabilidade, se ela não responder, o doador **deve cancelar**: a chave fica onde estava [@dictmanual, p. 30]. Em outro procedimento, a reivindicação de posse, em que alguém diz que a chave é sua e está registrada em nome de outra pessoa, a regra é a contrária. O silêncio de quem tem a chave leva o doador a **confirmar** a entrega, com mais sete dias em que ainda dá para contestar [@dictmanual, p. 33]. São dois padrões para dois riscos. Quem pede para mudar o que já é seu perde pouco se nada acontecer. Quem herdou um número de celular ficaria para sempre sem a chave se o dono anterior nunca respondesse.

Leve a pergunta para o seu plano: **se ninguém confirmar a passagem até as 5h, quem manda às 5h01?** Em uma migração, a resposta sensata costuma ser "o antigo". Escreva-a, e escreva quem a executa.

O diretório também diz o que fazer depois. Cada banco guarda uma base própria e a compara com a central em intervalos de no máximo 36 horas [@dictmanual, p. 129]. Se houver diferença, corrige-se a do banco. O modo de comparar milhões de chaves com um número só está em [aula:eventos].

## Quem dá nome ao que nasce durante a migração
O teorema da passagem fala de registros que já existem. Durante a migração, nascem outros. Um cliente abre conta em uma terça-feira da onda 2. Ele ainda não está no mapa. Quem manda nele, e quem lhe dá um número?

A pergunta parece menor e produz um dos defeitos mais caros de desfazer. Se os dois sistemas criam clientes, os dois podem dar o número 48.201 a pessoas diferentes. A partir daí, toda cópia mistura as duas. Aqui a última gravação não vence: ela funde.

Há três arranjos, do mais simples ao mais livre.

1. **Um só batiza.** Todo cliente novo nasce no novo, desde o primeiro dia, e é copiado para o antigo. É a escolha que faz o antigo parar de crescer. O preço é o novo precisar saber abrir conta antes de saber qualquer outra coisa.
2. **Faixas separadas.** O antigo usa números até 49.999.999, e o novo, a partir de 50.000.000. Duas faixas sem número em comum não colidem, sem nenhuma conversa entre os lados. Confira se algum programa supõe oito dígitos, ou lê o primeiro dígito como código da agência.
3. **Identificador sem central.** Cada lado sorteia um número tão longo que a colisão é improvável. O antigo raramente tem onde guardá-lo, e acaba precisando de uma tabela de correspondência.

O contador também pode voltar no tempo. Em um incidente do GitHub, uma cópia atrasada assumiu o comando e deu de novo chaves já usadas [@kleppmann2017, p. 157-158]; [aula:outbox] conta o caso. Na passagem, leve o contador junto e abra o novo acima do último número que o antigo entregou.

A tabela de correspondência é ela mesma um dado, com dono, e costuma viver mais que o projeto. Relatórios de cinco anos atrás usam o número antigo, e cartas já impressas também. Decida quem a guarda antes de precisar dela.

Uma regra resume a seção: **nascer e mudar são duas permissões**. O mapa de mando precisa de uma linha para cada uma.

## O dado que volta para o antigo precisa ser entendido por quem está lá
Na fase 4 a cópia corre do novo para o antigo. Cartwright, Horn e Lewis chamam de **mímico do legado** a peça que faz o novo se comportar, para o sistema velho, como ele espera [@cartwright2022b]. Ela tem duas tarefas pouco lembradas.

**Não devolver o eco.** Se a cópia de ida continua ligada, a mudança que o novo manda para o antigo é vista ali como mudança nova e volta. A documentação do PostgreSQL oferece um filtro por origem, em que a assinatura pede só mudanças que não vieram de outra cópia. O mesmo texto avisa que a carga inicial não distingue a origem do que já estava na tabela, e que conferir isso é tarefa de quem opera [@pgsub, parâmetro origin e notas]. O jeito mais seguro é mais simples: desligue a ida antes de ligar a volta. Um sentido por vez não faz eco.

**Preservar o sentido, e não só o valor.** O antigo tem código 3 para "bloqueado por suspeita", e o novo só tem "bloqueado". Copiado de volta, o bloqueio chega sem o motivo, e a tela antiga oferece ao atendente o botão de desbloquear. Nenhum teste de contagem encontra isso, porque o número de linhas bate. Quem encontra é uma pessoa que usa a tela antiga, olhando um caso que nasceu no novo. Quando uma tradução perde informação, e o que guardar para não perder, é o teorema da volta em [aula:reversivel].

# quebre
## A cópia de volta que ninguém leu até o fim: hospitais de veteranos dos Estados Unidos
O erro da primeira passada, a rota lembrada, tem um parente maior e mais perigoso. O departamento de veteranos dos Estados Unidos está trocando o prontuário eletrônico dos seus hospitais, um grupo de cada vez. Os primeiros já usam o sistema novo. A maioria continua no antigo. Os pacientes circulam entre uns e outros. É a fase 4 do calendário: para quem foi atendido no novo, o novo manda, e o antigo recebe uma cópia.

A cópia passa por um repositório nacional. Cada remédio tem um código único. Quando um hospital do sistema novo receita, o código vai ao repositório. Quando um médico de um hospital antigo receita para a mesma pessoa, o programa busca os códigos ali e confere alergias e misturas perigosas [@vaoig2024, p. iv].

Um erro de programação do sistema novo trocava o código dos remédios enviados pela farmácia central de correio. O repositório recebia um código, bem formado e errado. A conferência do outro lado continuava funcionando, com o dado errado. O defeito foi percebido por gente de um hospital **antigo**, em 31 de março de 2023, e a correção do programa entrou em 7 de abril [@vaoig2024, p. v e vi]. Os códigos errados vinham desde outubro de 2020. O relatório anota que o ambiente permitiu que os problemas ficassem sem ser vistos por mais de dois anos [@vaoig2024, p. vii].

```svg alt="Três caixas em sequência: hospital no sistema novo, repositório nacional, hospital no sistema antigo. O teste cobriu a primeira seta. O código errado passa pelas duas e chega à conferência do antigo" legenda="A chave azul mostra o trecho que o plano de testes cobriu. O erro nasceu nele e só podia ser visto na última caixa. Desenho da aula, a partir do relatório de 2024."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><rect x="14" y="14" width="262" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="26" y="38" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Hospital no sistema novo</text><text x="26" y="60" font-size="15" text-anchor="start" fill="#e6edf3">receita um remédio</text><rect x="14" y="122" width="262" height="58" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="26" y="146" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Repositório nacional</text><text x="26" y="168" font-size="15" text-anchor="start" fill="#e6edf3">guarda o código do remédio</text><rect x="14" y="230" width="262" height="58" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="26" y="254" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">Hospital no sistema antigo</text><text x="26" y="276" font-size="15" text-anchor="start" fill="#e6edf3">confere alergias e misturas</text><path d="M145 72V116M138 108L145 118L152 108" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="160" y="102" font-size="15" text-anchor="start" fill="#fb8b8b">código errado</text><path d="M145 180V224M138 216L145 226L152 216" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="160" y="210" font-size="15" text-anchor="start" fill="#fb8b8b">código errado</text><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="4s" repeatCount="indefinite" path="M145 72V230"/></circle><path d="M286 20H298V174H286" fill="none" stroke="#6aaeff" stroke-width="3"/><text x="306" y="90" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">o teste</text><text x="306" y="110" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">cobriu</text><text x="306" y="130" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">até aqui</text><path d="M286 186H298V282H286" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><text x="306" y="232" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">ninguém</text><text x="306" y="252" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">testou</text></svg>
```

Três partes do relatório valem mais do que o defeito.

**O teste parou no meio do caminho.** O plano conferia a transmissão do sistema novo até o repositório. Não conferia se o dado estava certo **quando lido por quem usa o sistema antigo** [@vaoig2024, p. vii]. O teste olhou a seta e não olhou a leitura. É a diferença entre "a cópia chegou" e "a cópia serve".

**Consertar o programa não consertou o passado.** A correção valeu dali em diante. Os dados errados de cerca de 120 mil pacientes ficaram no repositório. Em novembro de 2023, a instância responsável retirou o pedido de reenvio e aceitou esperar que as receitas vencessem, em abril de 2024 [@vaoig2024, p. vi]. Foi uma decisão de mando, tomada por omissão: durante um ano, a fonte acreditada pelo antigo estaria errada, e todos os que decidiam sabiam.

**Quem sabia a verdade era a paciente.** O relatório descreve uma pessoa internada em um hospital do sistema antigo. A receita mais recente de um remédio de uso contínuo, feita um mês antes no sistema novo, não aparecia no prontuário dali, e o remédio ficou de fora. No quinto dia, ela disse à enfermagem que precisava dele, ouviu que não constava na lista e foi procurar a própria receita no celular [@vaoig2024, p. 38 e 39]. O registro tinha virado a autoridade, e a pessoa, uma alegação.

A solução provisória foi pedir às equipes conferências manuais em várias etapas. A inspetoria considerou que essa vigilância extra não se sustenta [@vaoig2024, p. viii]. É uma conta conhecida: quando a cópia falha, o custo aparece no trabalho de quem não escolheu a migração.

::: limite O que este caso permite concluir
O documento é de uma inspetoria, que procura falhas. Cerca de 250 mil pacientes foram considerados em risco porque ninguém conseguia dizer quais tinham sido afetados; o número **não** conta pessoas prejudicadas [@vaoig2024, p. vi e vii]. O caso mostra que uma cópia de volta pode errar calada por anos. Não mede com que frequência isso acontece em outras migrações.
:::

A lição cabe em uma pergunta para o seu plano: **qual teste começa em uma escrita no novo e termina na tela que uma pessoa usa no antigo?**

## Dois livros para o mesmo imóvel
O cartório é cuidadoso com o mando e mesmo assim falha. Lucas Koelln e Marcia Mocelin estudaram decisões judiciais sobre imóveis com **duas** matrículas. Entre as decisões que reuniram está uma que aplica o critério da lei: vale o registro mais antigo, porque a ordem do protocolo dá a preferência [@koelln2019, p. 9].

O caso ensina duas coisas. A primeira é que a regra de desempate existia **antes** da briga, escrita em lei. Em uma migração, a regra equivalente costuma ser inventada na madrugada em que as diferenças aparecem, por quem está de plantão. A segunda é que o critério automático não encerra a injustiça. Quem comprou por último, pagou e registrou também acreditou no livro. "Vence a primeira" resolve o registro e deixa uma pessoa sem casa. Toda regra de desempate tem alguém do lado de lá. O trabalho é escrito por dois autores, em um anuário universitário, com decisões escolhidas por eles: serve de exemplo, e não de estatística.

## Quando a fonte da verdade vira argumento de autoridade
Chamar um sistema de fonte da **verdade** tem um efeito colateral. O nome sugere que o que está nele é verdadeiro. O que a expressão garante é mais modesto: entre dois sistemas que discordam, este decide. Ele pode decidir errado.

A diferença pesa sobre quem tem menos poder. O correio britânico processou agentes com base em um sistema de contas cujos defeitos foram reconhecidos anos depois, e a história está contada em [aula:conflitonumero]. O padrão se repete em escala menor todos os dias: a pessoa diz que mudou de endereço, que pagou, que não fez aquela compra, e ouve "no sistema não consta".

A lei brasileira trata isso como direito, e não como gentileza. A pessoa pode pedir a correção de dados incompletos, inexatos ou desatualizados. Feita a correção, o responsável precisa avisar **de imediato** aqueles com quem compartilhou o dado, para que repitam o procedimento, salvo se for impossível ou exigir esforço desproporcional [@lgpd, art. 18, III e § 6º]. Leia como arquiteta: a lei exige que a correção siga o mapa das cópias. Quem não sabe para onde o dado foi não consegue cumprir. No meio de uma migração, a correção feita no lado que perdeu o mando precisa chegar ao que ganhou, ou ser recusada na hora com o caminho certo.

::: debate Vale a pena ter uma só fonte da verdade na empresa toda?
**A favor.** Uma fonte única acaba com a discussão. Relatórios batem, a correção acontece em um lugar, e a auditoria tem para onde olhar. É a promessa dos projetos de dados mestres.

**Contra.** Marshall Van Alstyne, Erik Brynjolfsson e Stuart Madnick publicaram em 1995 um artigo cujo título pergunta por que não ter um só grande banco de dados, e propuseram princípios de posse do dado [@vanalstyne1995]. O texto não abriu para esta aula, e por isso só o citamos como o lugar em que o tema foi posto assim. O argumento a seguir é nosso: quem cuida do dado precisa ganhar algo com o cuidado. Centralizar tira o dado de quem o usa e entrega a quem não sente o erro.

**Onde cada lado acerta.** Uma fonte **por dado** quase sempre vale a pena. Uma fonte **para todos os dados** troca muitas brigas pequenas por uma fila só. A pergunta útil não é quantas fontes existem, e sim se cada linha do mapa de mando tem um nome.
:::

## Cinco jeitos de ter um dono no papel e dois na prática
Estes defeitos passam em revisão porque o desenho está certo. A lista vem da experiência comum do ofício e do raciocínio da aula; não encontramos, nesta busca, um estudo que conte a frequência de cada um.

1. **A tarefa da madrugada.** Os canais foram desviados, e um programa noturno continua ajustando saldos no antigo. Ele não passa pela fachada, porque nunca passou.
2. **A correção à mão.** Alguém do suporte tem acesso direto ao banco e conserta casos no lado que conhece. É a pessoa que mais ajuda os clientes, e ninguém contou a ela que o dono mudou.
3. **O campo que veio junto.** O novo manda no saldo. A mesma tela grava também o telefone, que ainda é do antigo.
4. **A restauração.** O antigo caiu, foi restaurado da cópia de ontem e voltou com a permissão de escrita de ontem. A permissão faz parte do dado e viaja no tempo com ele. Depois de restaurar, confira a linha de permissão antes de abrir a rede.
5. **A planilha.** Uma área mantém a lista "certa" fora dos dois sistemas e a carrega toda sexta-feira. Ela é a verdadeira fonte da verdade, e o projeto a descobre quando a carga cobre uma semana de trabalho no novo.

O quarto item costuma surpreender. A tabela de permissões volta ao estado anterior, com a versão antiga, e o lado que tinha entregue o mando acorda achando que ainda o tem. O alarme de "escrita no antigo depois do fechamento" pega o caso, se tiver sido ligado de novo.

Ford e coautores apontam um sexto, que costuma ficar fora do desenho: a própria sincronização. Uma rotina que acerta os bancos à noite precisa gravar nas tabelas de todos, divide a posse com cada serviço e repete regras de negócio que moram neles [@ford2022, p. 270-271]. Ponha a ferramenta de cópia no mapa, com o que ela pode alterar em cada fase.

## Quando um mapa de mando é exagero
Nem tudo merece esta aula. Uma agenda interna de salas, com doze usuários, pode ser copiada em um domingo com o sistema fechado. A pausa é de três horas, ninguém precisa entrar, e a passagem inteira é "parar, copiar, abrir". O calendário de fases existe para comprar a chance de não parar. Se parar é barato, pare.

O mapa também atrapalha quando vira catálogo. Uma equipe pode passar seis meses listando o dono de quatro mil campos antes de mover o primeiro. Faça o mapa do pedaço que vai migrar, com os campos que alguém **grava**. Os que só são lidos esperam.

# agora
## A ficha de mando, preenchida
Uma página por dado que migra. O modelo usa o endereço dos clientes do Banco Alameda, e tudo nele é fictício.

| Campo | Preenchimento |
|---|---|
| Dado e grupo | Endereço de correspondência, clientes da onda 3 |
| Constitui ou relata? | Relata: o cliente tem a última palavra |
| Onde a pessoa digita | Aplicativo e balcão; o antigo só recebe |
| Quem grava hoje | Cadastro geral |
| Quem mais grava | Tarefa das 2h, que padroniza o CEP; suporte, por acesso direto |
| Quem passa a gravar, e quando | Novo, em 4 de maio, às 5h |
| Quem recusa | Gatilho no antigo, por grupo; novo confere a versão na gravação |
| Se os dois discordarem | Vale o de número de ordem maior; a diferença vai para a fila da Lia |
| Sentido da cópia | Até 4 de maio, antigo para novo; depois, novo para antigo |
| Teste de ponta a ponta | Mudar no novo e ler na tela do cartão, que ainda usa o antigo |
| Quem corrige, a pedido de quem | Atendimento, com comprovante; o cliente recebe a confirmação |
| Alarme | Qualquer escrita no antigo depois de 4 de maio, 5h |
| Fim da cópia de volta | Quando a tela do cartão migrar; responsável, Davi |

Três campos fazem o trabalho pesado. **"Quem mais grava"** encontra a tarefa da madrugada antes que ela encontre você. **"Teste de ponta a ponta"** é o que faltou no caso dos hospitais. **"Se os dois discordarem"** escreve a regra antes da briga.

## Uma conversa com quem vai deixar de mandar
Tirar o mando de um sistema é tirar trabalho e reconhecimento de alguém. Quem cuidou do cadastro por quinze anos vai ouvir que, a partir de maio, só recebe cópia. Se a conversa for ruim, a pessoa guarda uma planilha, e a planilha é o quinto item da lista de donos escondidos. O diálogo é fictício.

**Lia, do projeto:** A partir de 4 de maio, o endereço passa a ser gravado no sistema novo. Queria combinar isso com você antes de escrever o plano.

**Davi, do cadastro:** Já vi três projetos dizerem isso. Em junho, as cartas voltam, e quem atende o telefone sou eu.

**Lia:** O que fazia as cartas voltarem?

**Davi:** O CEP. O pessoal digita qualquer coisa. Eu tenho uma rotina que arruma de madrugada.

**Lia:** Essa rotina não está em nenhum documento nosso. Se ela rodar depois do dia 4, vai gravar no lado errado. Se não rodar, as cartas voltam.

**Davi:** Então ela precisa ir junto.

**Lia:** Precisa. Você escreve comigo as regras dela? E fica como a pessoa que diz se o endereço está bom no novo, com direito de adiar a onda?

A conversa rendeu uma linha do mapa que ninguém tinha, "quem mais grava", e um critério de avanço. Repare no que a Lia ofereceu: não um consolo, e sim um poder. Das quatro perguntas do começo da aula, a gravação mudou de lugar, e a **correção** ficou com quem sabe corrigir.

Três cuidados para a sua versão:

- Pergunte pelos consertos que a pessoa faz **por fora**. Eles são o conhecimento que o sistema novo não tem.
- Diga a data e o que acontece com o trabalho dela depois. O silêncio sobre isso é lido como resposta.
- Se a função dela vai acabar, essa conversa é outra, com a gestão presente. Não a esconda dentro de um plano técnico.

## Exercícios
::: exercicio 1. Constitui ou relata?
Classifique cada dado e diga o que muda no tratamento de um erro. (a) A nota de uma prova no histórico escolar. (b) O número de pessoas em uma fila de vacinação. (c) A reserva de um assento em um ônibus. (d) O nome pelo qual a pessoa quer ser chamada.
:::

::: solucao
(a) Constitui, para os efeitos da escola: vale até ser corrigida por um procedimento, com registro de quem mudou. (b) Relata: conte de novo. (c) Constitui: a reserva existe porque foi registrada, e duas reservas do mesmo assento são um conflito real, com uma pessoa de pé. (d) Relata, e a própria pessoa é a fonte. Exigir "documento comprobatório" aqui confunde os dois tipos.

A resposta de (a) admite discussão. A prova corrigida é o fato, e o histórico o relata. O que faz dele uma fonte que constitui é a regra da escola, que dá efeito ao que está registrado. Boa resposta é a que nota isso.
:::

::: exercicio 2. Ache o dono que falta
Um mapa diz: o antigo grava o limite até o dia 30, e o novo, a partir do dia 31. A equipe do novo pediu mais dois dias, e a linha dela foi mudada para "a partir do dia 33". Ninguém mexeu na outra. (a) O que acontece nos dias 31 e 32? (b) Que regra impediria o erro? (c) Vale "o antigo grava até o novo assumir"?
:::

::: solucao
(a) Ninguém grava. (b) Uma troca de dono é **uma** linha, com um só dia, e não duas linhas com dois dias. Quem adia, adia as duas pontas de uma vez. (c) A frase é boa como intenção e ruim como mecanismo: ela não diz quem fecha. Se o novo assume antes de o antigo fechar, há dois donos. Escreva "o antigo fecha; depois o novo assume".
:::

::: exercicio 3. A pausa
São 12 milhões de registros. A cópia lê 1.500 por segundo. Chegam 300 mudanças por segundo. (a) Quanto dura a pausa se você fechar e copiar tudo? (b) E depois de quatro rodadas? (c) No dia 5, chegam 1.800 por segundo. O que muda?
:::

::: solucao
(a) $12.000.000/1.500 = 8.000$ s, ou 2 h 13 min. (b) $\rho = 0{,}2$; restam $12.000.000 \times 0{,}2^4 = 19.200$ registros, e a pausa é de $12{,}8$ s. (c) $\rho = 1{,}2$: a fila cresce, e a cópia nunca alcança. Não se passa o mando no dia 5. A saída é outro dia, uma cópia mais rápida ou um grupo menor.
:::

::: exercicio 4. Blocos
Seis lojas usam o mesmo estoque aos pares: 1 e 2, 2 e 3, 4 e 5. A loja 6 é independente. (a) Quais são os blocos? (b) A diretoria quer migrar só a loja 2 como piloto. O que você diz? (c) Um cupom nacional tem limite de 10 mil usos, contados em uma linha do banco. O que ele faz com os blocos?
:::

::: solucao
(a) {1, 2, 3}, {4, 5} e {6}. (b) A loja 2 divide estoque com a 1 e a 3. Migrá-la sozinha cria operações com dois donos. O piloto natural é a loja 6, ou {4, 5} se for preciso testar o estoque dividido. (c) Junta todas, porque todo uso muda a mesma linha. Uma saída é repartir o limite: 5 mil usos em cada sistema, durante a migração. O preço é um lado esgotar antes do outro, e alguém precisa aceitar isso por escrito.
:::

::: exercicio 5. Prova: sem conferir ao gravar, não há garantia
Suponha que o antigo confira a permissão em um passo e grave em outro, e que a pausa entre os dois possa ter qualquer duração. Mostre que, para todo prazo de espera $T$ entre fechar e copiar, existe uma ordem de eventos em que uma escrita aceita se perde.
:::

::: solucao
Fixe $T$. Construa a ordem: no instante 0, o antigo confere a permissão de $e$ e encontra "aceito". Em seguida, vem o fechamento. O antigo faz uma pausa de duração $T + c + 1$, em que $c$ é o tempo da cópia. A mudança espera $T$, copia em $c$ e abre o novo. Depois disso, o antigo sai da pausa e grava $e$, que confirma a quem pediu.

A escrita foi aceita e não está no novo, porque a cópia terminou antes. Como a pausa pode ter qualquer duração, a construção vale para todo $T$. Esperar "tempo suficiente" reduz a chance e não dá garantia. Com conferência e gravação no mesmo passo, a construção falha: ou o passo inteiro vem antes do fechamento, e a cópia o leva, ou vem depois, e é recusado.
:::

## Um caso de qualificação: o prontuário dividido da Rede Ipê
A Rede Ipê, fictícia, tem 31 clínicas populares. Doze já usam o prontuário novo. Uma pessoa pode ser atendida em qualquer uma. Você recebe quatro papéis.

1. **Da tecnologia.** "Os dois prontuários se atualizam a cada 10 minutos, nos dois sentidos. A última gravação vence. Em 60 dias, tivemos zero erro de sincronização no registro."
2. **Da farmácia.** "Em 40 fichas escolhidas ao acaso, de pessoas atendidas nos dois sistemas na mesma semana, 3 tinham a lista de alergias diferente do papel que a enfermagem guarda."
3. **Da direção.** "O convênio paga por clínica migrada. Faltam 19. Cada mês de atraso custa 80 mil reais."
4. **De uma agente de saúde.** "Dona Célia mudou de casa. Corrigi o endereço três vezes. Toda semana volta o antigo."

A direção pergunta se pode migrar as 19 restantes no mês que vem. Escreva a resposta em uma página: quem manda em quê, o que fazer primeiro, o que dizer à direção e o que você não sabe.

::: solucao
**A resposta curta: não com este arranjo, e sim depois de dar um dono a cada dado.** O papel 1 mede a sincronização por si mesma. "Zero erro no registro" quer dizer que toda cópia terminou, e não que o conteúdo está certo. É o teste que para no meio do caminho.

**O papel 2 é o mais importante e o mais fraco como número.** 3 em 40 são 7,5%. Com uma amostra desse tamanho, o intervalo aproximado de 95% vai de cerca de 3% a 20% (método de Wilson). Não se sabe se a taxa é de 3% ou de 20%, e as duas são inaceitáveis para alergia. A resposta forte pede amostra maior **e** age antes dela.

**O papel 4 é o diagnóstico.** O endereço volta toda semana. Dez minutos de atraso não explicam isso. Há um terceiro gravador, provavelmente uma carga semanal. A agente de saúde achou, sem saber, o quinto item da lista de donos escondidos. Vale ligar para ela hoje.

**Um dono por dado.** Alergia: durante a migração, manda a união. Os dois lados podem acrescentar, ninguém apaga sem confirmar com a pessoa, e a tela mostra as duas origens. É um caso em que duas escritas são aceitáveis, porque acrescentar funciona em qualquer ordem e o erro que sobra é avisar demais. Endereço: manda o lado em que a pessoa foi atendida por último, com a pessoa como fonte. Receita ativa: um dono por pessoa, a clínica de referência.

**O dinheiro.** 80 mil por mês é real e precisa ser posto ao lado do dano possível, sem somar um ao outro. Proponha à direção um calendário: três semanas para o mapa e o teste de ponta a ponta com três dados (alergia, receita, endereço), depois ondas de quatro clínicas. O atraso custa de um a dois meses, dito em voz alta.

**O que não se sabe.** Quantas pessoas são atendidas nos dois sistemas; quem faz a carga semanal; se alguma das três divergências chegou a uma receita errada. A última pergunta exige rever prontuários e avisar as pessoas, se for o caso.

**Respostas defensáveis que divergem.** Parar a sincronização dupla no mesmo dia e atender com papel por uma semana. Ou migrar logo, para acabar com a convivência, com conferência manual de alergias. A segunda é defensável só se disser quem confere, em quantas horas por dia, e por quanto tempo aguenta.

**Critérios de correção (10 pontos).** Separa "sincronizou" de "está certo": 2. Trata a amostra com incerteza e age assim mesmo: 2. Identifica o terceiro gravador: 2. Dá donos diferentes a dados diferentes, com motivo: 2. Diz o custo à direção: 1. Lembra de avisar as pessoas afetadas: 1. Perde 3 pontos quem propuser sincronizar mais depressa.
:::

## Uma hora para começar, na segunda-feira
1. Escolha **um** dado da próxima onda. Um só, e que alguém grave todo dia.
2. Procure no registro do banco todos os usuários e programas que alteraram a tabela nos últimos trinta dias.
3. Mostre a lista a quem atende o público. Pergunte quem falta.
4. Preencha a ficha até o campo "Se os dois discordarem". Se travar ali, você achou a reunião da semana.
5. Faça o teste de ponta a ponta uma vez, à mão: escreva em um lado e leia na tela mais antiga do outro.

O passo 2 tende a render mais nomes do que a equipe espera. É uma expectativa da aula: anote o seu número antes de olhar.

## Uma pesquisa pequena e viável
**Pergunta.** As pessoas de uma organização concordam sobre qual sistema manda em um dado, e a discordância anuncia divergência entre os sistemas?

**Método.** Escolha 20 dados que existam em dois sistemas. Peça a cinco pessoas de áreas diferentes, em separado, que digam qual manda em cada um. Meça a concordância. Depois, para cada dado, sorteie 100 registros e conte quantos diferem entre os sistemas.

**Análise.** Ordene os dados pela discordância das pessoas e pela divergência dos registros, e compare as duas ordens com um coeficiente de postos.

**Ameaças.** Vinte dados são poucos, e o resultado é exploratório. Dados muito usados podem ter mais concordância **e** mais divergência, por serem mais alterados: anote também o número de alterações. Quem responde sabendo da pesquisa pode ir conferir antes.

**O que daria para concluir.** Se as ordens forem parecidas, uma entrevista de dez minutos passa a valer como alarme barato. Se não forem, a discordância das pessoas é um problema de comunicação, e o mapa de mando precisa vir do registro do banco, e não de conversa.

# lembrar
## O que está firme e o que é escolha
**Provado, dentro das hipóteses.** Fechar, escoar e abrir, com a conferência no mesmo passo da gravação, garante um dono por vez e não perde escrita. A pausa encolhe por um fator constante enquanto a cópia for mais rápida que as mudanças. Os pedaços que migram sozinhos são as componentes do desenho de operações.

**Medido.** Em um protótipo, a cópia repetida reduziu a indisponibilidade em três a cinco vezes. Em um levantamento com 53 profissionais, um terço tinha mais de um serviço administrando as mesmas tabelas. Nenhum dos dois mede migração de legado.

**Documentado em um caso.** Uma cópia de volta pode errar por mais de dois anos quando o teste para antes de quem lê.

**Escolha da aula.** Separar o mando em quatro poderes, distinguir fonte que constitui de fonte que relata e guardar a permissão junto do dado. São ferramentas de pensar. Use se ajudarem.

## O que ainda se discute
**Dono por sistema ou por área?** Esta aula falou de sistemas, porque a migração troca sistemas. A arquitetura de dados distribuída por domínios fala de áreas de negócio, com um sistema a serviço de cada uma. As duas respostas entram em choque quando uma área usa os dois lados durante a migração. O estudo do município mostra a posse mudando ao longo de 32 meses [@vilminko2019]; não encontramos, nesta busca, um que acompanhe a posse **durante** uma troca de sistema. *Como investigar:* siga três dados por uma migração inteira, com entrevistas mensais e o registro do banco lado a lado. *Ameaça:* três dados de uma casa só não representam outras.

**Um acordo automático pode dispensar o fechamento?** Bancos distribuídos recentes movem pedaços entre máquinas sem interromper transações. O Remus, publicado em 2022, relata migração sem interrupção e com efeito pequeno no desempenho, por uma execução dupla em um só sentido [@kang2022]. O resumo fala de um banco cujas duas pontas são o mesmo produto. Falta saber quanto disso sobrevive quando uma ponta é um mainframe com outro formato. *Como investigar:* meça a pausa mínima em função da complexidade da tradução. *Ameaça:* o tradutor de laboratório é mais simples que o real.

**Quanto tempo a cópia de volta deve viver?** Ela protege a volta e os leitores esquecidos, e custa vigilância. A conta de quanto vale manter uma volta aberta está em [aula:reversivel], e a da convivência inteira, em [aula:dualrun]. Nenhuma das duas inclui o risco de a própria cópia espalhar erro, como no caso dos hospitais. Essa parcela está por medir.

## O que faria esta aula mudar de conselho
- Se um estudo com várias migrações mostrasse que a sincronização dupla, com detecção de conflito, perde menos dados que a troca de dono feita por equipes comuns, a ordem de preferência se inverteria. A prova diz o que é possível, e não o que as pessoas acertam fazer.
- Se o custo de fazer o antigo recusar escrita fosse, na maioria dos casos, maior que o da migração inteira, o conselho "permissão junto do dado" seria bonito e inútil.
- Se a lei passar a exigir correção em prazo fixo em todas as cópias, o mapa de mando deixa de ser boa prática e vira obrigação.

## Se você guardar quatro frases
1. "Quem manda?" só tem resposta com três complementos: em que dado, para quem e até quando.
2. Primeiro o antigo fecha, depois o novo abre; no meio, ninguém grava, e isso é proteção.
3. A rota é uma dica; quem impede o erro é o lado que sabe recusar.
4. A cópia só está certa quando alguém a leu na tela onde ela é usada.
