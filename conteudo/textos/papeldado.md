# ideia
## O nome do papel não diz a decisão
Pegue a palavra custodiante e atravesse a Austrália com ela. Richard Varhol e colegas, da Universidade Curtin, juntaram em uma tabela o que cada governo estadual ou territorial escreve sobre dois papéis de dados na saúde. No Território da Capital, quem autoriza o uso é o **custodiante**, e a curadora (*steward*) cuida da operação. No Território do Norte é o contrário: o custodiante mantém a coleção, e quem autoriza é a **curadora**. Em Nova Gales do Sul e na Tasmânia, a autorização volta para o custodiante [@varhol2025, apêndice 1].

Os documentos são oficiais, estão no mesmo país e tratam do mesmo tipo de dado. Quem se mudar de Darwin para Hobart levando o título de custodiante chega com o mesmo cartão e outra autoridade.

A primeira passada já mostrou a saída: escrever a decisão, e não só o título. Falta explicar por que essas três decisões, de onde vem cada uma e o que se perde quando duas ficam na mesma mão.

::: definicao Papel de dado, nesta aula
Um papel é a autorização para dar a última palavra sobre **um tipo de pergunta** a respeito de um conjunto de dados, junto com o dever de responder por essa palavra. A **dona** decide o **fim**: para que o dado serve, o que ele quer dizer e quando deixa de servir. O **custodiante** decide o **meio**: como guardar, copiar, proteger e recuperar. Quem responde pelo **produto** decide a **promessa**: o que se entrega, a quem, quando e com que aviso de mudança.
:::

Fim, meio e promessa são palavras da aula. Elas servem como teste: diante de um pedido, pergunte qual das três muda. Se mudar mais de uma, o pedido tem mais de uma resposta para receber.

A aula [aula:donosdados3] estuda a dona ao lado de quem cuida do produto e da ordem do trabalho. Aqui a novidade é o custodiante, o papel de que menos se fala e o que mais aparece quando algo se perde.

## O custodiante é mais velho que o computador
O papel veio de pelo menos três lugares, e cada um deixou uma marca.

**Do arquivo.** A pesquisadora Margareth da Silva dedicou o doutorado, na Universidade de São Paulo, à custódia arquivística. O dicionário brasileiro de terminologia da área define custódia como a responsabilidade jurídica de guardar e proteger arquivos, *independentemente de vínculo de propriedade* [@silva2015, p. 38]. Um século atrás, o arquivista britânico Hilary Jenkinson dividia essa responsabilidade em duas. A **defesa física** protege contra fogo, umidade e roubo. A **defesa moral** protege contra a adulteração, e o perigo principal, dizia ele, é o próprio arquivista, que pode errar sem querer [@silva2015, p. 148].

**Do contrato.** O Código Civil brasileiro tem um capítulo sobre o depósito: alguém recebe uma coisa para guardar até que o dono a peça. O depositário deve ter com ela o cuidado que tem com o que é seu, artigo 629. E o artigo 640 diz o que ele **não** pode: usar a coisa ou passá-la a outra pessoa sem licença expressa de quem a depositou [@codigocivil, arts. 627, 629 e 640].

**Da segurança da informação.** A norma do governo federal que trata do inventário de ativos manda registrar, para cada um, os responsáveis, *proprietários e custodiantes* [@gsi2021, art. 6º]. O DNIT, ao aplicar essa regra, escreveu a definição mais clara que encontramos. O custodiante zela por ativos que não lhe pertencem, por delegação do proprietário, e aplica os controles que o proprietário comunicou. O proprietário pode delegar as tarefas de rotina, e a responsabilidade continua com ele [@dnit2021, arts. 4º e 17].

Os três dizem a mesma coisa com séculos de distância. Quem guarda responde pela guarda. Quem guarda não ganha, por isso, o direito de usar.

```svg alt="Três origens do custodiante, arquivo, contrato de depósito e segurança da informação, apontam para a mesma regra: guardar sem usar" legenda="Leia de cima para baixo. Três tradições que nasceram separadas chegaram à mesma regra."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="14" width="290" height="54" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="28" y="37" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">arquivo</text><text x="28" y="58" font-size="15" text-anchor="start" fill="#e6edf3">proteger e não adulterar</text><path d="M304 41H346" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="80" width="290" height="54" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="28" y="103" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">contrato de depósito</text><text x="28" y="124" font-size="15" text-anchor="start" fill="#e6edf3">não usar sem licença</text><path d="M304 107H346" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="146" width="290" height="54" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="28" y="169" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">segurança</text><text x="28" y="190" font-size="15" text-anchor="start" fill="#e6edf3">aplicar o que a dona pediu</text><path d="M304 173H346" stroke="#94a3b8" stroke-width="2.5"/><path d="M346 41V214" stroke="#94a3b8" stroke-width="2.5"/><path d="M346 200L346 226" stroke="#94a3b8" stroke-width="2.5"/><path d="M346 226L351.3 216.3L340.7 216.3z" fill="#94a3b8"/><rect x="14" y="228" width="372" height="48" rx="10" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="200" y="258" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">guardar não dá direito de usar</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M304 41H346V222"/></circle></svg>
```

::: limite O que a comparação com o depósito não autoriza
O Código fala de coisa móvel que se devolve. Um dado copiado continua no lugar de onde saiu, e "devolver" não apaga a cópia. A comparação é da aula, serve para pensar e não diz que Caio seja um depositário perante a lei. Para dado pessoal, a lei que vale é a LGPD.
:::

## A LGPD repete a divisão quando o custodiante é outra empresa
Se a rede de clínicas contrata um serviço de nuvem para guardar a agenda, o custodiante passa a ser uma empresa. A LGPD chama essa figura de **operador**. O artigo 39 manda que ele trate os dados segundo as instruções do **controlador**, a organização que decide. E o artigo 42 diz o que acontece quando ele sai da linha: se não seguir as instruções lícitas, responde junto pelos danos, como se fosse controlador [@lgpd, arts. 39 e 42].

A frase tem uma consequência prática. Um custodiante que decide a finalidade não fica protegido pela explicação "só fiz a parte técnica". Naquele ato, ele mudou de papel. Os papéis da lei têm aula própria, [aula:lgpdpapeis].

Um cuidado: Caio é funcionário da rede, e não operador. Dentro da organização, quem responde perante a paciente é a rede inteira. O cartão da parede divide o trabalho de decidir, e não a responsabilidade da empresa.

## Nas finanças, o custodiante existe também para conferir quem decide
Até aqui o custodiante obedece à dona. O mercado de valores mobiliários acrescenta uma função que quase nenhum manual de dados menciona: ele é uma **segunda fonte**.

Quem administra o dinheiro de um cliente decide comprar e vender. As ações ficam guardadas com outra empresa, a custodiante, e é ela que informa ao cliente o que existe na conta. Se administradora e custodiante forem a mesma casa, o cliente só tem a palavra de quem decide. Em 2009, a comissão de valores dos Estados Unidos reformou essa regra depois de uma série de casos de desvio, vários com administradoras que guardavam elas mesmas os bens dos clientes. A reforma incentiva o custodiante independente, manda que o extrato vá **direto** de quem guarda ao cliente e pede uma verificação anual de surpresa, para haver *mais um par de olhos* [@sec2010, p. 1456-1462].

No Brasil, a Resolução CVM nº 32 manda o custodiante agir com lealdade aos investidores, separar os bens deles dos seus e **conciliar todos os dias** o que tem com o que consta no depositário central [@cvm2021, arts. 12 e 13].

Traga para a clínica. Suponha que a diretoria pergunte quantas consultas foram marcadas em março. Se o número vier de Íris, que é avaliada por ele, vale pedir a mesma contagem a Caio, tirada direto da base. Não por desconfiança: é a conciliação. Caio não decide o que conta como falta. Ele pode dizer, sem pedir licença, quantas linhas existem.

A própria comissão avisa do limite. Houve desvios também em contas guardadas por custodiante independente [@sec2010, nota 35], porque quem decide pode dar uma ordem falsa a um guarda honesto. A segunda fonte pega o número inventado. Não pega a ordem errada que foi cumprida direito.

## Três explicações para pôr a decisão em um lugar, e elas não coincidem
**A decisão vai para onde está o saber.** Michael Jensen e William Meckling separam dois tipos de conhecimento. O **geral** custa pouco para transmitir. O **específico** custa muito. Para juntar saber e decisão existem dois caminhos: levar o saber a quem decide ou levar a decisão a quem sabe. Quando transferir o saber custa mais, a decisão deve viajar [@jensen1995, p. 4-6]. A decisão delegada cria um segundo problema, o de garantir que a pessoa a use em favor do objetivo comum, e não do próprio [@jensen1995, p. 1-2].

Aplique à clínica. O que quer dizer faltar, para quem trata pacientes, é saber de Íris. O que acontece com a cópia quando o disco falha é saber de Caio. O que a equipe da escala faz às sete da manhã com o número é saber de Lúcia. São três saberes caros de transferir, em três pessoas.

**A decisão vai para quem deve lealdade.** A jurista Sara Rosenbaum estudou a curadoria de dados de saúde e a descreve como relação de **confiança**: quem administra o dado deve lealdade às pessoas cujos dados estão ali [@rosenbaum2010]. Nessa leitura, a pergunta principal deixa de ser "quem sabe mais?" e passa a ser "quem está obrigada a pensar na paciente?". A ideia tem crítica séria. Lina Khan e David Pozen examinam a proposta de tratar plataformas como *fiduciárias da informação* e avisam que ela pode criar acomodação: a palavra lealdade tranquiliza, enquanto o modelo de negócio continua o mesmo [@khan2019].

**A decisão aparece no trabalho.** Elena Parmiggiani e Nana Kwame Amagyei estudaram uma rede ecológica com dados espalhados por muitos lugares. Em vez de papéis nomeados de cima, viram **vários centros de decisão** com alguma autonomia, formados na própria prática de preparar e manter os dados [@parmiggiani2025]. Quem segue essa leitura desconfia do cartão na parede: a governança já existe, e o cartão descreve ou atrapalha.

As três explicações mandam olhar para lugares diferentes. A primeira olha o saber, a segunda olha o interesse e a terceira olha o que já se faz. Nesta aula, a primeira decide o desenho inicial. A segunda serve de veto: se quem sabe mais também ganha com o uso, outra pessoa confere. A terceira corrige o cartão depois de alguns meses de pedidos reais.

## Cinco assuntos não cabem direito em três papéis
O quadro acadêmico mais citado sobre o tema é de Vijay Khatri e Carol Brown. Eles separam **governar** de **administrar**. Governar é dizer que decisões existem e quem as toma. Administrar é tomar e cumprir. O exemplo deles: a governança define quem tem o direito de fixar o padrão de qualidade; a administração escolhe as medidas [@khatri2010].

O quadro tem cinco assuntos: princípios, qualidade, metadados, acesso e ciclo de vida. A dissertação de Foivos Anastasopoulos, da Universidade de Leiden, reproduz a tabela com as perguntas de cada um e os papéis candidatos [@anastasopoulos2016, p. 35]. Dois detalhes chamam a atenção de quem procura o custodiante. O programa de cópia e recuperação está dentro do assunto **acesso**. E nenhum dos papéis candidatos se chama custodiante.

| Assunto | O que é fim | O que é meio | O que é promessa |
|---|---|---|---|
| Princípios | Para que a agenda serve | | A quem ela se destina |
| Qualidade | Que erro é grave para a paciente | Como medir e corrigir | O nível que quem usa pode esperar |
| Metadados | O significado de "falta" | Onde a definição fica gravada | O aviso de que ela mudou |
| Acesso | Quem pode ver, e para quê | Como o sistema aplica isso | Como se pede e quando sai |
| Ciclo de vida | Até quando faz sentido guardar | Como copiar e apagar | Até quando a versão antiga continua |

A tabela é da aula. Ela mostra por que discutir "quem é o dono da qualidade" costuma travar uma reunião: qualidade tem um pedaço em cada coluna. Dividir por assunto obriga alguém a mandar no que não conhece. Dividir por **tipo de pergunta** corta cada assunto no lugar em que o saber muda de mãos.

Existe um aviso da própria literatura sobre o que se escreve nesse campo. Ibrahim Alhassan, David Sammon e Mary Daly examinaram 31 trabalhos e contaram 110 atividades de governança de dados. A maioria era do tipo *definir*. Faltavam relatos sobre *implantar* e *acompanhar* [@alhassan2016]. Um cartão de papéis é, inteiro, uma atividade de definir. As partes seguintes desta aula cuidam do resto.

## O papel do produto existe porque alguém fica do outro lado
O terceiro papel é o mais novo. Zhamak Dehghani o descreveu em 2020, dentro da proposta de *data mesh*: uma pessoa do domínio, com conhecimento profundo de quem usa o dado, que responde por medidas como qualidade, tempo até o uso e satisfação [@dehghani2020]. M. Redwan Hasan e Christine Legner estudaram empresas de setores tradicionais e contam essa figura entre cinco mecanismos que aproximam quem fornece de quem consome, ao lado do contrato de dados, do catálogo e do ciclo de vida [@hasan2024].

Uma pesquisa maior, fora do mundo dos dados, ajuda a prever o que acontece com Lúcia. Julian Bass e Andy Haxby ouviram 93 profissionais de 21 organizações sobre o *product owner* em projetos grandes. O papel não coube em uma pessoa. Virou uma equipe, com quem patrocina, quem negocia, quem cuida das datas de entrega, quem avalia risco [@bass2019, p. 2-5]. A conclusão da aula: escreva a **decisão** do papel de produto em uma linha, porque a lista de tarefas vai crescer, e outras pessoas vão entrar nela.

O que um produto de dados precisa ter está em [aula:dataproduct], e a ordem do trabalho está em [aula:podados].

# imagine
## O coral mostra a divisão e esconde quem canta
**Onde acerta.** As três pessoas cuidam da mesma música e fazem perguntas diferentes. Quem guarda as partituras pode dizer "esta folha está rasgada, não aguenta mais uma cópia", e a regente precisa ouvir. Isso é aviso, e não veto ao repertório. O coral também mostra o atalho mais comum: quem precisa cantar hoje procura quem tem a chave, porque a pessoa da chave está ali.

**Onde engana.** Na partitura, a cópia guardada é igual à cantada. No dado, guardar já exige escolher: que campos copiar, quantas versões manter, o que jogar fora quando falta espaço. Caio toma pequenas decisões sobre o significado do dado toda semana, muitas vezes sem saber. O estudo do King's College London, mais adiante, mostra uma delas custando caro.

**O que esconde.** As partituras não falam de ninguém. A agenda fala de pessoas que marcaram consulta, e nenhuma delas está na história. Se a rede acrescentasse uma quarta figura ao coral, seria alguém na plateia que descobre, no meio do concerto, que a letra da música é a carta que ela escreveu ao médico.

# preveja
## Prevemos que uma mudança pequena no código é pequena no sentido
Bruno apostou nisso: "é só trocar um filtro". O tamanho da mudança no código e o tamanho da mudança no significado não andam juntos. Um filtro de uma linha pode reescrever a história de um ano inteiro.

A própria literatura sobre faltas mostra o tamanho da confusão. Leila Dantas e colegas, da PUC-Rio, reuniram 105 estudos de várias especialidades e acharam uma taxa média de 23%, indo de 13,2% na Oceania a 43,0% na África [@dantas2018]. Um estudo com ambulatórios do Estado de São Paulo define a falta como o não comparecimento *sem nenhuma notificação* [@bittar2016, p. 19]. Pela definição paulista, o paciente que avisa uma hora antes não faltou. Pela definição da equipe de escala da nossa rede, faltou.

Comparar duas taxas de falta sem ler as duas definições é comparar duas decisões, e não dois lugares.

## Prevemos que quem guarda sabe o valor do que guarda
Quem usa o dado todo dia imagina que a equipe técnica conhece a importância de cada pasta. A equipe técnica imagina que, se algo fosse vital, alguém teria avisado. No King's College London, as duas suposições conviveram durante anos. A consultoria que investigou a pane de 2016 escreveu que os usuários não sabiam que guardavam dado crítico em lugar inadequado, e que a equipe de TI não sabia da importância dele [@pa2017, p. 6 e 11].

A previsão correta é a do silêncio: se ninguém disse, ninguém sabe. O papel da dona inclui **dizer**.

## Prevemos que o custodiante só executa
O cartão sugere que Caio cumpre ordens. Na prática, quem guarda também decide, e decide sob pressão. Varhol e colegas entrevistaram 11 custodiantes de nove organizações de saúde australianas. Encontraram um papel que às vezes é um acréscimo ao trabalho de outra pessoa, e a maioria relatou não ter tido treino formal para ele. Pedidos complexos podiam levar até 12 meses. A cautela vinha de leis que variam de um lugar para outro, do medo de perder a confiança do público e de chefias que não conheciam os dados [@varhol2025].

Repare no mecanismo. Quem não tem clareza sobre o que pode decidir, e sabe que será cobrado se algo vazar, aprende a dizer "ainda não". Demora, ali, é uma decisão tomada por quem não devia estar decidindo. O estudo é pequeno, usa relatos dos próprios custodiantes e cobre um setor de um país. Serve para reconhecer o mecanismo, e não para medir a frequência.

## Prevemos que o silêncio quer dizer que está tudo em ordem
Se a cópia não estivesse funcionando, alguém teria reclamado. A frase parece sensata e inverte o caminho da informação. Quem usa o dado só descobre a falha da cópia no dia em que precisa dela. Até lá, cópia boa e cópia morta produzem exatamente o mesmo sinal: nenhum.

O mesmo vale para o uso indevido. A paciente que recebeu um anúncio não sabe que a agenda foi a origem. Para as duas perguntas mais graves do cartão, **ausência de reclamação não é informação**. Só um ato deliberado produz o sinal: restaurar de propósito, sortear acessos e perguntar para que foram. Uma tarefa que existe para gerar um sinal que ninguém pede é a primeira a ser cortada em semana cheia. Por isso ela precisa de nome e de data no cartão.

## Prevemos que o nome certo resolve
A organização troca "responsável pelos dados" por "Data Steward", manda fazer um crachá e espera que as pessoas ajam diferente. Stefaan Verhulst, que estuda o tema há anos, separa quatro sentidos correntes da palavra *steward*: um conjunto de habilidades, uma função na empresa, uma organização intermediária e uma lista de princípios [@verhulst2025, p. 2]. Um termo com quatro sentidos não orienta ninguém às oito da manhã de uma segunda-feira.

O teste é barato. Mostre um pedido real a três colegas e pergunte quem responde. Se as três respostas forem diferentes, o problema está no cartão. A aula [aula:quemdecide] mostra que nem a tabela mais completa, sozinha, garante um resultado melhor.

# rodar
## O filtro de Bruno muda a taxa de 12% para 20%
Bruno, Caio, Lúcia e Íris olham para a mesma agenda. Aqui está ela em miniatura, com números inventados: 200 consultas marcadas em um mês. Em 150 a pessoa veio. Em 24 ela não veio e não avisou. Em 16 ela avisou no próprio dia. Em 10 ela avisou com mais de um dia, e a vaga pôde ser usada.

```sql rodar
create table agenda (situacao text, consultas integer);
insert into agenda values
  ('veio', 150),
  ('sumiu', 24),
  ('avisou no dia', 16),
  ('avisou antes', 10);

with t as (
  select
    sum(consultas) filter (situacao = 'sumiu') as sumiu,
    sum(consultas) filter (situacao = 'avisou no dia') as dia,
    sum(consultas) filter (situacao = 'avisou antes') as antes,
    sum(consultas) as todas
  from agenda
)
select 'Bruno: so quem sumiu' as regra,
       round(100.0 * sumiu / todas, 1) as taxa from t
union all
select 'escala: quem deixou a vaga vazia',
       round(100.0 * (sumiu + dia) / todas, 1) from t
union all
select 'escala, sem as vagas devolvidas',
       round(100.0 * (sumiu + dia) / (todas - antes), 1) from t
union all
select 'todo mundo que nao veio',
       round(100.0 * (sumiu + dia + antes) / todas, 1) from t
order by taxa;
```

Quatro regras, quatro taxas, de 12% a 25%. Nenhum paciente se comportou de outro jeito, e nenhuma conta está errada. Quem escolhe a regra escolhe o tamanho do problema que a diretoria vai ver.

O exemplo separa duas decisões que costumam ir juntas. A do **numerador**: o aviso no próprio dia conta? A do **denominador**: a vaga devolvida a tempo entra no total? Bruno só pediu a primeira. Se Caio aplicasse o pedido sem perguntar, a segunda ficaria decidida pelo que já estava no código, sem que ninguém soubesse que havia o que decidir.

## Por que Íris propôs duas contagens em vez de escolher uma
Íris não ficou no meio-termo. Ela escolheu a única opção que não destrói informação, e isso se demonstra.

::: teorema Separar permite juntar depois; juntar não permite separar
Se a agenda guarda as contagens de "sumiu" e de "avisou no dia" em campos distintos, toda regra que some qualquer combinação delas pode ser calculada depois. Se a agenda guarda só a soma, nenhuma conta recupera as parcelas.
:::
::: demonstracao
Sejam $a$ e $b$ as contagens. Guardando o par $(a,b)$, as regras $a$, $b$ e $a+b$ são funções do que foi guardado. Guardando só $s = a+b$, os meses $(24,16)$ e $(10,30)$ deixam o mesmo registro, $s = 40$, e têm valores diferentes de $a$. Uma função dá um só resultado para cada entrada. Logo não existe função de $s$ que devolva $a$ nos dois casos.
:::

A consequência ajuda a ordenar os papéis. Em dúvida sobre o **significado**, guarde a forma mais fina que tiver custo aceitável. Isso compra tempo para a dona decidir. Guardar mais também tem preço, e ele não é só disco: cada campo sobre uma pessoa é um campo a mais para proteger e para apagar. A LGPD pede o mínimo necessário para a finalidade [@lgpd, art. 6º, III]. Entre "guardar fino" e "guardar pouco" existe tensão real, e quem a resolve é a dona, ouvindo quem cuida da privacidade.

## Cada assinatura a mais no formulário abre uma porta
O formulário quebrado da primeira passada aceitava a assinatura de *qualquer pessoa com acesso*. Parece uma regra exigente. Ela enfraquece a cada pessoa nova que ganha acesso.

::: teorema Aprovação por qualquer chave
Suponha $k$ pessoas com poder de aprovar. Cada uma, diante de um pedido que deveria ser recusado, aprova por engano com probabilidade $e$, de forma independente. Quem pede pode tentar outra pessoa depois de uma recusa. A chance de o pedido indevido passar é $1-(1-e)^k$, e ela nunca diminui quando $k$ cresce.
:::
::: demonstracao
O pedido só fica barrado se as $k$ pessoas recusarem. Cada uma recusa com probabilidade $1-e$, e as decisões são independentes, então todas recusam com probabilidade $(1-e)^k$. O complemento é $1-(1-e)^k$. Como $0 \le 1-e \le 1$, a potência não cresce com $k$, e o complemento não diminui.
:::

Com $e = 5\%$, uma pessoa deixa passar 1 pedido indevido em 20. Com 2 pessoas, a chance é de 9,8%. Com 10, 40,1%. Com 20, 64,2%. Ninguém ficou menos cuidadoso. O que mudou foi o número de portas.

::: limite O que esta conta supõe
Supõe que a pessoa insista até acabar a lista e que as recusas não sejam compartilhadas. Um registro visível de recusas quebra a segunda hipótese: quem recebe o pedido vê que Íris já disse não. É um conserto barato, e funciona melhor quando o registro guarda o motivo.
:::

## Uma cópia que ninguém testou é uma aposta
A decisão de Caio também tem uma conta por trás. Uma cópia de segurança pode parar de funcionar em silêncio: o disco enche, a versão do programa muda, a senha vence. Suponha que isso aconteça ao acaso, em média $\lambda$ vezes por semana, e que só um teste de restauração descubra. Caio testa a cada $T$ semanas e conserta o que achar. Um acidente cai em uma semana qualquer. Qual a chance de a cópia estar morta naquele dia?

::: demonstracao A chance de precisar da cópia e ela não servir
Se passaram $u$ semanas desde o último teste, a cópia já falhou com probabilidade $1-e^{-\lambda u}$. O acidente cai em qualquer ponto do intervalo com a mesma chance, então a média é
$$ \frac{1}{T}\int_0^T \left(1-e^{-\lambda u}\right)du = 1-\frac{1-e^{-\lambda T}}{\lambda T}. $$
Para $\lambda T$ pequeno, isso fica perto de $\lambda T/2$.
:::

Tome uma falha silenciosa por ano, em média, número inventado para a conta.

| Teste a cada | Chance de a cópia não servir no dia do acidente |
|---|---|
| 4 semanas | 3,8% |
| 13 semanas | 11,5% |
| 26 semanas | 21,3% |
| 52 semanas | 36,8% |

Leia a tabela com os papéis na mão. **Que linha é aceitável** é pergunta de Íris: ela sabe o que custa perder um mês de agenda. **Como chegar a essa linha** é pergunta de Caio: testar mais, ter outra cópia em outro lugar, vigiar o tamanho do arquivo. Caio não pode escolher a linha sozinho, e Íris não pode exigir a de cima e recusar a hora de parada que o teste pede. O cálculo de perda e de tempo de volta está em [aula:backuprestaura].

```svg alt="Gráfico de barras com a chance de a cópia não servir: 3,8% com teste a cada 4 semanas, 11,5% a cada 13, 21,3% a cada 26 e 36,8% a cada 52" legenda="Barras mais altas são piores. Íris escolhe a altura que aceita. Caio escolhe como chegar lá."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M24 204H384" stroke="#64748b" stroke-width="2"/><rect x="40" y="187.3" width="60" height="16.7" rx="4" fill="#34d399"/><text x="70" y="179.28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">3,8%</text><text x="70" y="224" font-size="16" text-anchor="middle" fill="#a9b7c6">4</text><rect x="128" y="153.4" width="60" height="50.6" rx="4" fill="#facc15"/><text x="158" y="145.4" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">11,5%</text><text x="158" y="224" font-size="16" text-anchor="middle" fill="#a9b7c6">13</text><rect x="216" y="110.3" width="60" height="93.7" rx="4" fill="#fb923c"/><text x="246" y="102.28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">21,3%</text><text x="246" y="224" font-size="16" text-anchor="middle" fill="#a9b7c6">26</text><rect x="304" y="42.1" width="60" height="161.9" rx="4" fill="#fb8b8b"/><text x="334" y="34.08" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">36,8%</text><text x="334" y="224" font-size="16" text-anchor="middle" fill="#a9b7c6">52</text><text x="204" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">semanas entre testes de volta</text></svg>
```

## Três cópias podem valer pouco mais do que uma
A reação comum à tabela é "então vamos ter três cópias". O King's College e o GitLab tinham várias, como a próxima parte conta. A conta mostra por que isso não os salvou.

Suponha $n$ cópias. Com probabilidade $c$, uma causa comum derruba todas de uma vez: moram no mesmo equipamento, usam a mesma senha, dependem do mesmo aviso que ninguém lê. Fora desse caso, cada uma falha sozinha com probabilidade $q$.

$$ \Pr[\text{nenhuma serve}] = c + (1-c)\,q^n $$

::: teorema O piso da causa comum
Por mais cópias que se façam, a chance de nenhuma servir nunca fica abaixo de $c$.
:::
::: demonstracao
O segundo termo é um produto de números entre 0 e 1, logo não é negativo. A soma é, então, pelo menos $c$. Quando $n$ cresce e $q<1$, $q^n$ tende a zero, e a chance tende a $c$, sem cruzá-lo.
:::

Com $q = 11{,}5\%$ e $c = 2\%$, uma cópia falha em 13,3% dos acidentes, duas em 3,3%, três em 2,1% e dez em 2,0%. A terceira cópia quase não acrescenta, e a décima não acrescenta nada. Separar as causas vale mais do que somar cópias: outro lugar, outra senha, outra pessoa conferindo.

A conta divide a conversa entre os papéis. Íris não precisa saber quantas cópias existem. Ela precisa ouvir de Caio **o que derrubaria todas ao mesmo tempo**. Os valores de $c$ e $q$ são inventados. Na vida real, $c$ é o número que ninguém tem, e a pergunta continua boa.

## Levar o saber ou levar a decisão: uma conta em horas
A ideia de Jensen e Meckling pode ser posta em uma planilha de meia página. Para cada tipo de pedido, estime dois custos de deixar a decisão com cada pessoa: as horas para **ensinar** a ela o que falta saber e as horas de **conserto** que a posição dela tende a causar. Os números abaixo são inventados, em horas por pedido.

| Pedido | Com Íris | Com Caio | Com Lúcia | Menor |
|---|---|---|---|---|
| Mudar o que conta como falta | 1 + 1 = 2 | 6 + 2 = 8 | 3 + 2 = 5 | Íris |
| Trocar a forma de copiar | 9 + 1 = 10 | 0 + 1 = 1 | 7 + 1 = 8 | Caio |
| Mudar o horário da entrega | 3 + 1 = 4 | 4 + 1 = 5 | 1 + 1 = 2 | Lúcia |
| Liberar um uso novo | 1 + 2 = 3 | 5 + 6 = 11 | 2 + 7 = 9 | Íris |

A primeira parcela é o custo de transferir saber. A segunda é o custo de controle. Na última linha, Lúcia aprende rápido, 2 horas, e mesmo assim não deve decidir: quem ganha quando o dado circula tende a aprovar demais, e o conserto sai caro.

O exercício vale mais pela discussão do que pelo resultado. Onde duas pessoas estimam a mesma casa com números muito diferentes, existe um saber que uma delas não sabia que a outra tinha. E a tabela envelhece. Uma boa documentação baixa a primeira parcela, e uma decisão que precisava ficar perto de Lúcia pode mudar de mãos.

## Um papel com uma pessoa só para com ela
Na primeira passada, Íris saiu de férias e o pedido parou. Some férias, licenças, cursos e dias cheios, e suponha que cada titular esteja disponível em 85% dos dias. Um pedido que mexe nos três papéis encontra os três no mesmo dia com chance de $0{,}85^3 \approx 61\%$. Em dois de cada cinco dias, alguém falta.

Dê a cada papel um substituto igualmente disponível. O papel só fica vazio se os dois faltarem: $0{,}15^2 = 2{,}25\%$. A chance de os três papéis responderem no mesmo dia sobe para $0{,}9775^3 \approx 93\%$. A conta supõe ausências independentes, e em dezembro elas não são.

O ganho vem inteiro de três nomes a mais no cartão, com a condição que a primeira passada já pôs: um **limite escrito**. Substituto sem limite é uma segunda dona, e a seção anterior mostrou o que acontece quando as portas se multiplicam.

::: experimento Faça com os seus últimos dez pedidos
Separe dez pedidos sobre dados que chegaram à sua equipe. Para cada um, escreva se ele mudava o fim, o meio, a promessa ou mais de um. Ao lado, escreva quem respondeu de fato. Conte duas coisas: quantos foram respondidos por quem tinha só a chave, e quantos mexiam no fim e ninguém percebeu. Dez casos não medem uma taxa. Um só do segundo tipo já justifica a conversa.
:::

# linhas
## O tipo da pergunta sai em três testes
O formulário consertado da primeira passada começa por "tipo de decisão". Alguém precisa preencher esse campo, e as pessoas erram ali. Estes três testes foram escritos para quem recebe o pedido sem conhecer o dado.

1. **Teste do fim.** Se eu contasse à pessoa cujo dado está ali o que vai ser feito, ela estranharia? Alguma conta que a diretoria já viu mudaria de valor? Um sim leva o pedido à dona.
2. **Teste do meio.** O pedido poderia ser atendido sem que nenhum número e nenhum leitor mudassem? Então é do custodiante.
3. **Teste da promessa.** Depois de atendido, alguém passa a contar com isso toda semana? Então o produto precisa aceitar.

```svg alt="Um pedido passa por três perguntas em sequência; cada sim sai para um papel: dona, custodiante ou produto; três nãos significam que a regra já existe" legenda="Desça pelas perguntas. Cada sim sai pela direita, para um papel. Um pedido pode sair em mais de uma."
<svg viewBox="0 0 400 334" font-family="system-ui"><rect width="400" height="334" fill="#0f1419"/><rect x="14" y="14" width="190" height="58" rx="10" fill="#17202c" stroke="#64748b" stroke-width="2.5"/><text x="109" y="39" font-size="16" text-anchor="middle" fill="#e6edf3">A pessoa do dado</text><text x="109" y="60" font-size="16" text-anchor="middle" fill="#e6edf3">estranharia?</text><path d="M204 43L262 43" stroke="#c084fc" stroke-width="2.5"/><path d="M262 43L252.3 37.7L252.3 48.3z" fill="#c084fc"/><text x="232" y="34" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">sim</text><rect x="264" y="19" width="122" height="48" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="325" y="49" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">dona</text><path d="M109 72L109 100" stroke="#94a3b8" stroke-width="2.5"/><path d="M109 100L114.3 90.3L103.7 90.3z" fill="#94a3b8"/><rect x="14" y="102" width="190" height="58" rx="10" fill="#17202c" stroke="#64748b" stroke-width="2.5"/><text x="109" y="127" font-size="16" text-anchor="middle" fill="#e6edf3">Mesmos números,</text><text x="109" y="148" font-size="16" text-anchor="middle" fill="#e6edf3">mesmos leitores?</text><path d="M204 131L262 131" stroke="#facc15" stroke-width="2.5"/><path d="M262 131L252.3 125.7L252.3 136.3z" fill="#facc15"/><text x="232" y="122" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">sim</text><rect x="264" y="107" width="122" height="48" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="325" y="137" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">custodiante</text><path d="M109 160L109 188" stroke="#94a3b8" stroke-width="2.5"/><path d="M109 188L114.3 178.3L103.7 178.3z" fill="#94a3b8"/><rect x="14" y="190" width="190" height="58" rx="10" fill="#17202c" stroke="#64748b" stroke-width="2.5"/><text x="109" y="215" font-size="16" text-anchor="middle" fill="#e6edf3">Alguém vai contar</text><text x="109" y="236" font-size="16" text-anchor="middle" fill="#e6edf3">com isso?</text><path d="M204 219L262 219" stroke="#34d399" stroke-width="2.5"/><path d="M262 219L252.3 213.7L252.3 224.3z" fill="#34d399"/><text x="232" y="210" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">sim</text><rect x="264" y="195" width="122" height="48" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="325" y="225" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">produto</text><path d="M109 248L109 276" stroke="#94a3b8" stroke-width="2.5"/><path d="M109 276L114.3 266.3L103.7 266.3z" fill="#94a3b8"/><rect x="14" y="278" width="372" height="42" rx="10" fill="#17202c" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="304" font-size="16" text-anchor="middle" fill="#a9b7c6">nenhuma: a regra já existe, siga-a</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M109 14V278"/></circle></svg>
```

Faça os três, sempre, e nessa ordem. O primeiro vem antes porque um "sim" ali suspende os outros: não adianta discutir formato de uma entrega cujo uso ainda não foi aprovado.

| Pedido na rede de clínicas | Fim | Meio | Promessa | Quem responde |
|---|---|---|---|---|
| Mandar a agenda à empresa que faz a limpeza | sim | não | não | Íris |
| Trocar o disco por um mais rápido | não | sim | não | Caio |
| Entregar às 6h em vez de às 7h | não | não | sim | Lúcia |
| Acrescentar o motivo da consulta ao painel | sim | não | sim | Íris, depois Lúcia |
| Mudar a cópia para outro país | sim | sim | não | Íris, com Caio |
| Parar de publicar o arquivo antigo | não | não | sim | Lúcia, com aviso |
| Cifrar o telefone do paciente | não | sim | talvez | Caio; Lúcia, se quem usa perder a leitura |
| Juntar a agenda com a lista de aniversários | sim | não | não | Íris |
| Guardar por mais cinco anos "por garantia" | sim | não | não | Íris, com o jurídico |
| Corrigir um horário digitado errado | não | não | não | quem registrou, pela regra que já existe |

A quinta linha surpreende. Mudar de país parece puro meio, porque o arquivo é o mesmo. A lei sobre quem pode exigir acesso muda, e as regras da LGPD para transferência internacional entram na conversa. A última linha também importa. Muita coisa não é decisão de papel nenhum: já foi decidida, e só falta fazer. Levar isso à dona é o que transforma governança em fila.

## O cartão completo tem seis campos por papel
O cartão da parede tem uma linha por papel. Ele resolve os pedidos comuns. Este é o cartão de trabalho, preenchido para a agenda. Tudo é fictício.

| Campo | Íris, dona | Caio, custodiante | Lúcia, produto |
|---|---|---|---|
| Decide | Uso, significado, prazo de guarda, descarte | Onde e como guardar, copiar, proteger e recuperar | O que se entrega, a quem, quando, com que aviso |
| Precisa ouvir | Encarregada de dados; jurídico; Lúcia sobre os efeitos | Íris sobre quanto se pode perder | Quem consome; Caio sobre o que é viável |
| Não decide sozinha | Um uso novo que beneficie a área dela | Deixar algo sem cópia; mandar o dado a terceiro | Mudar o significado de um campo |
| Deve avisar | Quando a importância do dado mudar | Quando não conseguir cumprir a tolerância | Trinta dias antes de mudar ou encerrar |
| Substituto e limite | Noel: usos de rotina; uso novo espera | Rui: restaurar e bloquear; apagar espera | Dora: adiar entrega; prometer espera |
| Prova que guarda | Pedido, resposta e razão | Data e resultado do último teste de volta | Versão, data e lista de quem foi avisado |

O campo que mais falta nos modelos prontos é o terceiro. Ele traduz para o escritório a regra do artigo 640: cada papel tem um limite que não se atravessa sem licença. O quarto campo corrige o silêncio que derrubou o King's College. O último serve para quem chegar depois.

O governo britânico escreveu a divisão do mesmo jeito, com outras palavras: a dona responde pelo dado e decide as grandes mudanças, e o custodiante cuida de capturar, guardar e descartar conforme o que ela exigiu [@gds2026, seção 6]. Nos Estados Unidos, o guia do NIST para planos de segurança dá ao *information owner* a regra de uso e a decisão de quem acessa, e avisa em nota que essa responsabilidade **continua com ele quando a informação é compartilhada** com outra organização [@nist2006, p. 5-6]. Mandar o arquivo não manda junto o dever.

## A dona deve ao custodiante uma ordem de guarda
Muitos cartões dizem o que o custodiante deve à dona e calam sobre o contrário. A norma do DNIT é uma exceção: cabe ao proprietário **comunicar** as exigências de segurança a todos os custodiantes [@dnit2021, art. 17]. Sem a comunicação, o custodiante adivinha.

::: exemplo A ordem de guarda da agenda, em meia página
**O que é.** Agenda de consultas de todas as clínicas, desde 2015.

**Se sumir.** As clínicas voltam ao papel no mesmo dia. Depois de dois dias, pacientes viajam à toa.

**Quanto se pode perder.** No máximo as últimas quatro horas.

**Em quanto tempo precisa voltar.** Até as 7h do dia seguinte.

**Quem não pode ver.** Ninguém fora da operação e das duas equipes que usam a taxa. O nome da especialidade já revela saúde.

**O que é cópia aceitável.** Uma fora do prédio, com teste de volta a cada quatro semanas. A dona aceita uma parada de uma hora aos domingos para o teste.

**Quando apagar.** Prazo em conferência com o jurídico. Até a resposta, nada se apaga.

**Assinado por** Íris, em 4 de janeiro de 2027. Vale até a próxima revisão, em julho.
:::

A sexta linha mostra o preço da exigência. Íris pediu teste e **cedeu a hora** que ele custa. No King's College, a área de TI pediu essa janela, e a instituição recusou sem entender o que recusava [@pa2017, p. 13].

## O caminho de volta: o que o custodiante precisa dizer
A ordem desce. Alguma coisa precisa subir. Caio sabe coisas que Íris não tem como saber, e o cartão deve obrigá-lo a contar. Comece por quatro avisos.

- **"Não estou conseguindo."** A tolerância de quatro horas não está sendo cumprida, desde tal dia, por tal motivo.
- **"Deixei algo de fora."** Este campo ou esta pasta está sem cópia. Preciso que você aceite ou me dê o recurso.
- **"Isto parece errado."** Há 300 consultas marcadas para 1900.
- **"Isto está sendo usado de um jeito novo."** Alguém baixa a tabela inteira toda noite.

O segundo aviso é uma aceitação de risco, com dona e prazo, assunto de [aula:alcada]. O terceiro e o quarto não são decisões de Caio. São observações que só ele pode fazer.

## Quando os papéis discordam, a decisão muda de pergunta
O cartão reparte as perguntas e não impede o choque entre as respostas. Os três choques possíveis têm saídas diferentes.

**Fim contra meio.** Íris aprova que uma pesquisadora use a agenda. Caio responde que não consegue proteger a saída com o que tem. Caio não vetou o uso. Ele informou o preço. Íris escolhe entre pagar, reduzir o pedido ou aceitar o risco por escrito, se ele couber na alçada dela. O que não pode acontecer é Caio atender calado, nem Íris chamar de má vontade o que é limite.

**Fim contra promessa.** Íris manda parar um uso no mesmo dia. Lúcia prometeu trinta dias de aviso. Se há dano a uma pessoa em curso, o fim ganha, e Lúcia explica a quebra da promessa. Se não há, o aviso é cumprido. A frase "há dano em curso?" precisa estar no cartão, porque no dia ninguém lembra de formular.

**Meio contra promessa.** Caio quer parar o sistema no sábado para testar a volta. Lúcia prometeu o arquivo de sábado. Nenhum dos dois manda no outro, e a pergunta sobe a Íris com outra forma: quanto vale um sábado de atraso contra saber que a cópia funciona?

Nos três casos, a discussão melhora quando deixa de ser "quem manda" e vira uma pergunta que tem dona. Se nem isso resolver, o caminho está em [aula:escalar2].

## Mudar um significado é uma pequena obra, com ordem de passos
A troca de cinco minutos de Bruno, feita direito, tem sete passos e três papéis.

1. **Íris** escreve as duas definições, com um exemplo de cada e um caso de fronteira: "avisou às 8h para a consulta das 8h30".
2. **Lúcia** lista quem usa o número hoje, inclusive as planilhas que ela conhece de ouvido.
3. **Caio** calcula os últimos doze meses nas duas regras, a velha e a nova.
4. **Íris** olha a diferença antes de autorizar. Se a taxa cair de 20% para 12% e alguém puder tomar isso por melhora, o aviso precisa dizer que nada melhorou.
5. **Lúcia** marca a data, publica as duas versões lado a lado por um mês e avisa quem usa.
6. **Caio** troca a regra e guarda a anterior, com data de início e de fim.
7. **Lúcia** encerra a versão antiga e pergunta às duas equipes o que quebrou.

O passo 4 é o que mais se pula. Um número que muda por definição e é lido como resultado gera elogio ou castigo para quem não fez nada. A disputa entre duas definições que já convivem tem aula própria, [aula:conflitonumero].

## O descarte tem quatro mãos
A linha que faltava no cartão merece o texto inteiro, porque junta todos os papéis.

**Quem decide.** A dona, porque só ela pode dizer se o dado ainda serve. A LGPD manda eliminar os dados pessoais depois do término do tratamento e autoriza guardar em alguns casos, entre eles o cumprimento de obrigação legal [@lgpd, art. 16].

**Quem confere.** O jurídico. Para o prontuário, a Lei nº 13.787, de 2018, fixa o mínimo de 20 anos depois do último registro [@lei13787, art. 6º]. A agenda é prontuário? O Conselho Federal de Medicina lista o que o prontuário deve ter: identificação, história clínica, exames, evolução, procedimentos [@cfm2002, art. 5º]. O horário marcado não está escrito na lista, e a agenda pode ser prova de atendimento. É uma pergunta para uma pessoa habilitada, e não para esta aula.

**Quem executa.** O custodiante, inclusive nas cópias.

**Quem prova.** Alguém que não executou. O próximo capítulo conta o que acontece quando ninguém ocupa essa quarta cadeira.

O Conselho Federal de Medicina dá uma pista sobre o quanto essas mãos se misturam no mundo real. Pela resolução, a guarda e o manuseio do prontuário cabem ao médico assistente, à chefia da equipe, à chefia da clínica e à direção técnica [@cfm2002, art. 5º]. São quatro cadeiras com o mesmo verbo. Cada organização precisa dizer o que cada uma decide.

## Totais também contam gente
A terceira saída do caso das férias, liberar números sem nomes, deixou um risco no ar: "em um bairro com um paciente só, o total é uma pessoa". Os papéis dividem esse risco assim.

- **Íris** decide o menor grupo que pode aparecer. É uma escolha sobre dano, e não sobre técnica. Um limite de 10 em uma cidade grande pode ser frouxo para uma clínica de saúde mental em uma cidade pequena.
- **Caio** aplica o limite e procura a brecha da **subtração**. Se um relatório diz "23 pacientes no bairro" e outro, com o mesmo filtro, diz "22 com menos de 70 anos", a diferença é uma pessoa com 70 ou mais, com bairro conhecido.
- **Lúcia** controla **quantos recortes** saem. Cada tabela nova é mais uma subtração possível.

Repare que o risco não mora em nenhuma tabela. Mora na soma delas. Por isso a decisão não pode ser tomada pedido a pedido, por pessoas que não se falam.

## Quando o custodiante é uma empresa, o cartão vira contrato
Hoje quase todo dado mora na máquina de outra organização. O parágrafo único do artigo 640 do Código Civil dá uma imagem útil: o depositário autorizado que entrega a coisa a um terceiro responde se escolheu mal [@codigocivil, art. 640]. A imagem é da aula, e o contrato é que manda. Quatro perguntas transformam o cartão em cláusula.

- Quem na sua empresa pode abrir o nosso dado, e como eu fico sabendo?
- Para que mais você usa o que guardamos? Melhorar o seu produto é um **fim**, e fim é nosso.
- Quem você contrata para fazer a sua parte? Quero saber antes de mudar.
- Quando sairmos, que prova recebo de que apagou?

A terceira pergunta parece exagero até ser lida ao lado do caso da corretora, na próxima parte. As cláusulas têm aula própria, [aula:clausulas].

## O cartão precisa de quatro medidas, senão vira quadro na parede
A revisão citada no começo notou que se escreve muito sobre definir e pouco sobre acompanhar. Quatro medidas pequenas cobrem o que falta, e nenhuma serve para avaliar pessoas.

1. **Endereço certo de primeira.** De cada dez pedidos, quantos chegaram a quem responde sem passar por mais ninguém? Mede a clareza do cartão, e não o esforço de Íris.
2. **Idade do último teste de volta.** Em dias, por dado crítico. Um campo vazio conta como o pior valor.
3. **Avisos do custodiante no trimestre.** Zero avisos em três meses é suspeito. Ou não há problema nenhum, ou há, e ninguém contou.
4. **Pedidos sem papel.** Quantos caíram fora das três perguntas. Cada um é uma linha que falta.

Cuidado com a primeira. Se ela virar meta, as pessoas param de registrar os pedidos que erraram o caminho, e o número melhora sozinho. O mecanismo está em [aula:goodhart]. Use as quatro como pauta de uma conversa de meia hora a cada três meses, com a lista de casos ao lado.

## Uma pessoa com dois papéis escreve duas respostas
Na clínica pequena, Íris também é a dona do produto, e às vezes quem cuida do computador vem uma vez por semana. A primeira passada aceitou o acúmulo com uma condição: saber em que papel se está falando. Um jeito de cumprir é responder em duas linhas, cada uma com o seu verbo. "Como dona, **autorizo** o uso pela escala. Como produto, **prometo** às 7h em dias úteis."

Escrever separado revela conflitos que a voz esconde. Se a segunda linha empurra a primeira, "autorizo porque já prometi", a ordem se inverteu. O acúmulo que faz mal, e o que cada norma proíbe, está em [aula:donosdados3].

# quebre
## Uma analista recém-formada decidia o que mostrar ao Facebook
O pedido 1 da rede de clínicas, usar a agenda em propaganda, parece inventado para dar aula. Uma empresa americana de terapia pela internet, a BetterHelp, foi acusada pela Federal Trade Commission de fazer algo muito maior.

Segundo a acusação, a empresa pedia aos visitantes um questionário sobre tristeza, remédios e pensamentos de morte, e prometia que aquilo ficaria entre a pessoa e a terapeuta. Entre 2017 e 2018, enviou ao Facebook listas com mais de 7 milhões de endereços de e-mail, e mais de 4 milhões foram ligados a contas da rede social [@ftc2023, §§ 21-27 e 52].

O trecho que interessa a esta aula está no parágrafo 16. Em 2017, a empresa entregou a maior parte das decisões sobre a publicidade no Facebook a uma pessoa em cargo **júnior** de análise de marketing, recém-formada, sem experiência na área e com pouco treino em proteção de dados de saúde. Ela tinha carta branca para escolher quais informações enviar [@ftc2023, § 16].

Olhe o caso pelas três perguntas. O **fim** mudou, de tratar para anunciar, e não aparece no relato ninguém com a função de dizer sim ou não a isso. O **meio** existia e foi bem usado do ponto de vista técnico: os e-mails iam embaralhados por uma função de *hash*, e a acusação explica que isso não protegia ninguém do destinatário, que sabia refazer a ligação [@ftc2023, § 49]. A **promessa** aos visitantes dizia o contrário do que se fazia.

A tentação é culpar a pessoa júnior. O documento aponta para outro lado: ela ocupou uma cadeira que a empresa deixou vazia. Em 2023, a comissão aprovou um acordo com pagamento de 7,8 milhões de dólares e proibição de compartilhar dados de saúde para publicidade [@ftcordem2023].

::: limite Como ler uma acusação
O texto é da autoridade que acusou, e a empresa fechou o acordo sem admitir nem negar as alegações [@ftcordem2023]. Ele mostra o que a comissão afirma ter apurado. Não traz a versão da pessoa que fazia o trabalho, e é ela quem mais teria a contar sobre como o papel funcionava por dentro.
:::

## King's College: guardar pela metade foi uma decisão, e a dona não soube
Em 17 de outubro de 2016, uma peça do sistema principal de armazenamento do King's College London falhou. A troca da peça derrubou o sistema inteiro, e parte dos dados se perdeu. A universidade contratou a PA Consulting, que fez cerca de 30 entrevistas e leu os documentos [@pa2017, p. 2 e 4].

O relatório tem uma linha que cabe na abertura de qualquer curso de governança. Por falta de espaço na fita, algumas pastas compartilhadas **nunca** foram copiadas para fora do equipamento principal. Foi uma decisão consciente, sem justificativa escrita, e **não foi comunicada às donas dos dados** [@pa2017, p. 10].

Refaça o percurso com os papéis.

| O que aconteceu | De quem era a decisão | O que faltou |
|---|---|---|
| Deixar pastas sem cópia independente | Da dona: é aceitar uma perda | O aviso "deixei algo de fora" |
| Usuários guardavam pesquisa e orçamento em pasta comum | Do produto: dizer onde cada coisa vai | Orientação sobre onde guardar |
| Cópias em fita falhavam e o relatório diário dizia que tinham *terminado* | Do custodiante | Diferença entre "terminou" e "deu certo" |
| Teste completo de recuperação pedido e recusado | Da dona: ceder a hora de parada | Explicar o que a recusa significava |

As fontes de cada linha estão nas páginas 6, 10, 11, 13 e 14 do relatório [@pa2017]. A segunda coluna é leitura da aula.

O caso atrapalha duas histórias confortáveis. A primeira põe a culpa na equipe técnica. Ela errou, e o relatório diz isso sem rodeio. Ela também pediu a janela de teste e ouviu não. A segunda história diz que "governança" teria evitado tudo. A universidade **tinha** estratégia e políticas de governança de dados. O relatório nota que elas não estavam ligadas aos serviços de TI que deveriam cumpri-las [@pa2017, p. 11]. Papel escrito em um lugar e disco comprado em outro não se encontram sozinhos.

## GitLab: vários jeitos de copiar e ninguém encarregado de testar
Em 31 de janeiro de 2017, uma remoção acidental apagou o banco principal do GitLab.com. Quando a equipe foi procurar as cópias, o depósito onde elas deveriam estar **estava vazio**. O programa de cópia usava uma versão antiga e falhava. Os avisos de falha iam por e-mail e eram recusados pelo servidor que os recebia. Perderam-se cerca de seis horas de alterações, com efeito estimado em 5 mil projetos, 5 mil comentários e 700 contas novas [@gitlab2017].

A empresa publicou a análise com uma série de porquês. Por que o procedimento de cópia não era testado com regularidade? Porque não tinha dono, e por isso ninguém era responsável por testá-lo [@gitlab2017].

A diferença para o King's College ensina. Lá, o papel existia e decidiu calado. Aqui, o papel **não existia** para aquela pergunta: havia especialistas, ferramentas e vários métodos de cópia, e faltava uma pessoa com a frase "eu provo que volta". O caso também aparece em [aula:replica], pelo lado da técnica.

## Morgan Stanley: a empresa de mudança recebeu a decisão de apagar
Em 2016, a corretora Morgan Stanley Smith Barney fechou dois centros de dados. Contratou uma empresa de **mudanças** para retirar cerca de 4.900 equipamentos e dar fim aos dados. A empresa de mudanças não tinha experiência nisso, contava com uma parceira especializada, parou de trabalhar com ela e passou a vender os discos a outra firma, sem apagar [@sec2022, p. 2-4].

A comissão de valores mobiliários dos Estados Unidos descreveu o resto. Chegaram documentos com o nome de "certificado", e eram recibos de outra coisa. Ninguém os leu. A descoberta veio quase um ano depois, por um consultor de Oklahoma que comprou discos em um leilão pela internet, encontrou dados de clientes e escreveu para avisar. A corretora comunicou o caso a cerca de 15 milhões de clientes e pagou uma multa de 35 milhões de dólares, sem admitir nem negar as conclusões [@sec2022, p. 4-5 e 10].

```svg alt="Quatro cadeiras do descarte em fila: decide, confere, executa e prova; a quarta está vazia, com contorno tracejado" legenda="Leia da esquerda para a direita. No caso da corretora, as três primeiras cadeiras tinham alguém. A quarta estava vazia."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><circle cx="52" cy="52" r="16" fill="#c084fc"/><path d="M30 108v-14a22 22 0 0 1 44 0v14z" fill="#c084fc"/><path d="M22 74V160M82 118V160M22 116H82" stroke="#c084fc" stroke-width="5" fill="none" stroke-linecap="round"/><text x="52" y="190" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">decide</text><text x="52" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">dona</text><path d="M90 138L113 138" stroke="#94a3b8" stroke-width="2.5"/><path d="M113 138L103.3 132.7L103.3 143.3z" fill="#94a3b8"/><circle cx="151" cy="52" r="16" fill="#6aaeff"/><path d="M129 108v-14a22 22 0 0 1 44 0v14z" fill="#6aaeff"/><path d="M121 74V160M181 118V160M121 116H181" stroke="#6aaeff" stroke-width="5" fill="none" stroke-linecap="round"/><text x="151" y="190" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">confere</text><text x="151" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">jurídico</text><path d="M189 138L212 138" stroke="#94a3b8" stroke-width="2.5"/><path d="M212 138L202.3 132.7L202.3 143.3z" fill="#94a3b8"/><circle cx="250" cy="52" r="16" fill="#facc15"/><path d="M228 108v-14a22 22 0 0 1 44 0v14z" fill="#facc15"/><path d="M220 74V160M280 118V160M220 116H280" stroke="#facc15" stroke-width="5" fill="none" stroke-linecap="round"/><text x="250" y="190" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">executa</text><text x="250" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">custodiante</text><path d="M288 138L311 138" stroke="#94a3b8" stroke-width="2.5"/><path d="M311 138L301.3 132.7L301.3 143.3z" fill="#94a3b8"/><path d="M319 74V160M379 118V160M319 116H379" stroke="#fb8b8b" stroke-width="5" fill="none" stroke-linecap="round" stroke-dasharray="4 9"/><text x="349" y="190" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">prova</text><text x="349" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">ninguém</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M90 138H320"/></circle></svg>
```

Aqui a falha está na **quarta mão** do descarte. Havia quem decidisse, um contrato e quem executasse. Faltou quem provasse. O papel de conferir foi preenchido pelo próprio interessado, que mandou a sua palavra por e-mail.

## No Brasil, o Supremo tratou de um pedido feito a quem guardava
O Serpro é a empresa pública de processamento de dados do governo federal. Em 2022, o Supremo Tribunal Federal julgou duas ações juntas. Uma delas tratava do compartilhamento de dados da **Carteira Nacional de Habilitação** entre o Serpro e a Abin, a agência de inteligência [@stf2022, ementa, item 1].

Leia o desenho com as palavras desta aula. Quem tirou a carteira entregou os dados para poder dirigir. O pedido chega a quem tem a máquina, e a máquina consegue atender. A pergunta que falta é a do fim: dirigir e ser alvo de análise de inteligência são finalidades compatíveis?

O tribunal não proibiu o compartilhamento entre órgãos. Fixou condições. É preciso escolher propósitos legítimos, específicos e explícitos, conferir se são compatíveis com a finalidade informada à pessoa e limitar o que se passa ao mínimo necessário. Para atividades de inteligência, exigiu procedimento formal, com motivação **prévia**, e registro eletrônico de acesso, para que se possa cobrar quem abusar [@stf2022, itens 1 e 4].

Compare com o formulário consertado da primeira passada. O campo "tipo de decisão" vem antes, a aprovação é de quem responde pelo fim, e a razão fica escrita. O registro de acesso é a prova que o custodiante guarda.

A decisão foi por maioria, com votos vencidos em parte, e o julgamento cobre o poder público. Nossa rede de clínicas é fictícia e privada. O que se aproveita é a ordem das perguntas. Quem deve decidir pelo governo inteiro, e com que independência, é outra metade do mesmo julgamento, e está em [aula:federar].

## O papel claro também produz demora
Estes casos poderiam sugerir que mais papéis trazem mais segurança. A pesquisa com custodiantes australianos mostra o preço. Uma pessoa contou que dados de um departamento estadual às vezes levavam mais de dois anos para chegar [@varhol2025]. No levantamento de Rachel Canaway e colegas sobre dados da atenção primária, também na Austrália, construir confiança entre cidadãos, clínicas, custodiantes e quem pesquisa aparece como condição para o uso, ao lado de barreiras de acesso [@canaway2022].

Dado que não circula também machuca, e a vítima não reclama, porque não sabe que existiu uma pergunta sobre ela sem resposta. Um cartão honesto mede os dois lados: usos indevidos que passaram e usos bons que esperaram.

Existe ainda um defeito que a nitidez cria. Quando cada um sabe exatamente onde termina o seu papel, cresce a frase "isso não é comigo". O custodiante vê o erro, conclui que o significado é da dona e segue. Por isso os quatro avisos da parte anterior são **deveres**, e não gentilezas.

## Quem limpa o dado sabe mais do que o papel deixa dizer
Jean-Christophe Plantin trabalhou seis meses, em 2014, na equipe que prepara dados em um grande arquivo de ciências sociais dos Estados Unidos, e fez 15 entrevistas. As pessoas dali conhecem cada conjunto por dentro e, com o tempo, percebem falhas no próprio estudo. O manual manda que não se empolguem: o trabalho é tornar o dado disponível, e não criticar quem o produziu [@plantin2018, p. 2 e 9-10]. O arquivo mantém um registro longo do que foi consertado. Para fora vai uma nota de poucas frases. A direção pensou em publicar o registro inteiro e desistiu, com receio das perguntas que viriam [@plantin2018, p. 12-14].

É a fronteira de papel funcionando bem demais. O custodiante não opina sobre o conteúdo, a divisão fica limpa, e quem usa o dado perde o aviso que só o custodiante poderia dar. O trabalho some do produto final, e a pessoa some com ele.

Para a rede de clínicas, a lição cabe em um campo do cartão: **o que Caio notou**. Ele não decide o significado. Ele assina a observação, com o nome dele, e quem usa o dado lê.

## A paciente que falta não está em nenhum papel
Volte à decisão de Íris. "Faltou" e "avisou em cima da hora" são rótulos sobre pessoas. No ambulatório de cardiologia estudado no trabalho paulista, os motivos mais relatados por quem faltou foram falta de transporte, 29,0%, esquecimento, 23,5%, e falta de dinheiro, 16,3% [@bittar2016, p. 23]. No de oncologia de Ribeirão Preto, 370 de 3.137 primeiras consultas não aconteceram, 11,8% [@mazza2019, p. 27].

Uma rede que usa a contagem para negar remarcação a quem "faltou duas vezes" pune quem não tinha o dinheiro do ônibus. Nenhum dos três papéis erra ao deixar isso passar: o uso foi aprovado, a guarda está em ordem, a entrega saiu no prazo. O desenho não tem cadeira para a pergunta. Duas correções são possíveis. Pôr na ficha da dona a obrigação de responder **quem pode sair prejudicado por este uso**. E ouvir, antes de decidir, alguém que represente pacientes, com o conselho de saúde como caminho em um serviço público.

::: debate O dever é de quem?
**Um lado.** A dona deve lealdade à paciente, e o cargo precisa dizer isso com todas as letras. É a tradição da curadoria como relação de confiança [@rosenbaum2010].

**Outro lado.** Íris é avaliada pela diretoria, que quer a agenda cheia. Declarar lealdade à paciente sem mudar quem a avalia produz conforto, e não proteção. É a preocupação de Khan e Pozen com o modelo fiduciário, levada para dentro de uma empresa [@khan2019]. Levar a crítica até aqui é passo da aula.

**O que decide.** Procure o último pedido lucrativo que a dona recusou por causa da paciente. Se nunca houve, o segundo lado descreve melhor a sua casa.
:::

## O que ninguém mostrou sobre os três papéis
Procuramos um estudo que comparasse organizações com e sem esta divisão de três papéis, medindo perda de dado, uso indevido ou tempo de resposta. Não encontramos nesta busca. O que existe é de outro tipo: propostas de quadro, estudos de caso, entrevistas com quem ocupa o papel e investigações de desastre.

As investigações têm um viés próprio. Olham para trás a partir de uma falha e encontram o papel que faltou. Organizações onde também faltava o papel, e nada aconteceu, não ganham relatório. Os casos desta parte provam que a falha **pode** vir daí. Não dizem com que frequência vem.

# agora
## Exercícios, da pergunta ao cartão
::: exercicio 1. Fim, meio ou promessa
Classifique e diga quem responde: (a) guardar a agenda também em papel; (b) mostrar à recepção quantas vezes a pessoa faltou; (c) trocar "clínica 3" por "unidade Centro" no relatório; (d) deixar de copiar as fotos dos documentos para economizar espaço.
:::
::: solucao
(a) Meio, Caio. Se o papel ficar à vista na recepção, muda quem vê, e a pergunta vira fim.

(b) Fim, Íris. O número existe, e o uso é novo: a recepção passa a tratar a pessoa com base nele. Lúcia entra depois.

(c) Promessa, Lúcia. O significado é o mesmo, e quem lê precisa de aviso. Se alguém casar tabelas pelo nome antigo, algo quebra.

(d) Parece meio e é fim. Economizar espaço é técnica. Aceitar que as fotos se percam é da dona. Foi esta a pergunta que ninguém fez no King's College.
:::

::: exercicio 2. A taxa que melhorou sozinha
Março é o mês da agenda em miniatura: pela regra da escala, 40 ausências em 200 consultas. Em abril, já com a regra de Bruno, foram 26 em 200, e outras 18 pessoas avisaram no dia. A diretoria quer premiar as clínicas pela queda. O que você mostra?
:::
::: solucao
Pela regra antiga, abril teve $26 + 18 = 44$ ausências, 22%, contra 20% em março. Pela regra nova, março teve 24, 12%, contra 13% em abril. **Nas duas regras a taxa subiu.** A "queda" de 20% para 13% compara regras diferentes. O erro de processo está no passo 4 da troca: ninguém calculou os meses antigos na regra nova antes de publicar.
:::

::: exercicio 3. Quantas chaves
O formulário aceita a assinatura de qualquer uma das 8 pessoas com acesso, e cada uma aprova por engano 3% dos pedidos indevidos. (a) Qual a chance de um pedido indevido passar, se quem pede insistir? (b) A diretora propõe exigir **duas** assinaturas quaisquer das 8. Resolve?
:::
::: solucao
(a) $1 - 0{,}97^8 \approx 21{,}6\%$.

(b) O pedido passa se pelo menos duas das oito errarem. A chance de nenhuma errar é $0{,}97^8 \approx 78{,}4\%$, e a de errar exatamente uma é $8 \times 0{,}03 \times 0{,}97^7 \approx 19{,}4\%$. Sobra cerca de 2,2%. O erro fica quase dez vezes menor. O desenho continua errado: as oito pessoas têm a chave, e nenhuma delas responde pelo fim. Além disso, a independência é frágil, porque a segunda pessoa vê a assinatura da primeira. Uma assinatura de quem responde pela pergunta vale mais que duas de quem não responde.
:::

::: exercicio 4. De quanto em quanto tempo testar
Íris aceita no máximo 5% de chance de a cópia não servir no dia de um acidente. A cópia falha em silêncio duas vezes por ano, em média. De quantas em quantas semanas Caio precisa testar? Use a aproximação $\lambda T/2$ e confira com a fórmula exata.
:::
::: solucao
$\lambda = 2/52$ por semana. A aproximação pede $\lambda T/2 \le 0{,}05$, ou $T \le 0{,}1 \times 52/2 = 2{,}6$ semanas. Na fórmula exata, com $T = 2{,}6$, $\lambda T = 0{,}1$ e a chance é $1 - (1-e^{-0{,}1})/0{,}1 \approx 4{,}8\%$. Caio propõe testar a cada duas semanas. Se isso não couber, ele volta a Íris com o preço, e **ela** decide entre pagar ou aceitar mais risco. Baixar a exigência por conta própria seria a decisão do King's College outra vez.
:::

::: exercicio 5. Demonstre
Mostre que, se todo tipo de pergunta tem **exatamente um** papel, nenhum pedido fica sem resposta e nenhum recebe duas respostas para a mesma pergunta. Mostre também, com um exemplo, que isso não garante que o pedido seja atendido.
:::
::: solucao
Seja $D$ a regra que leva cada tipo de pergunta a um papel. Como $D$ é uma função, definida para todos os tipos e com um só valor em cada um, cada pergunta aberta por um pedido tem um papel, e um só. Um pedido abre um conjunto de perguntas, e a resposta dele é a coleção das respostas. Não há lacuna nem disputa.

Isso não garante atendimento. A função diz quem responde, e não que a pessoa esteja lá, que saiba ou que diga sim. Com Íris de férias e sem substituto, $D$ continua perfeita e o pedido continua parado. Também não garante **coerência**: Íris pode aprovar um uso que Caio não consegue proteger. A demonstração cobre a lista de papéis. O funcionamento depende do resto do cartão.
:::

::: exercicio 6. A quarta cópia ou o teste
Caio tem verba para uma coisa só: uma quarta cópia, igual às três que existem, ou uma pessoa de outra equipe que teste a volta e reduza a causa comum de 2% para 0,5%. Cada cópia sozinha falha com 10%. O que ele deve levar a Íris?
:::
::: solucao
Hoje: $0{,}02 + 0{,}98 \times 0{,}1^3 \approx 2{,}1\%$. Com a quarta cópia: $0{,}02 + 0{,}98 \times 0{,}1^4 \approx 2{,}0\%$. Com o teste: $0{,}005 + 0{,}995 \times 0{,}1^3 \approx 0{,}6\%$. O teste reduz a chance em mais de três vezes, e a cópia quase nada. Caio pode escolher sozinho, porque é meio. Leva a Íris uma frase: "a chance de perdermos tudo cai de 2 em 100 para 6 em 1.000, e preciso de uma hora de parada por mês". A hora de parada é que precisa do sim dela.
:::

## Um caso de qualificação: o laboratório que pediu "só uma cópia"
Um laboratório parceiro da rede quer estudar atrasos em exames. Pede "só uma cópia da agenda de 2025, sem os nomes". Os fatos chegam assim, e nem todos combinam.

1. A diretoria já anunciou a parceria em uma festa.
2. Caio diz que a cópia sai em uma hora e que tirar os nomes é direto.
3. A tabela sem nomes ainda tem data de nascimento, bairro, clínica e horário.
4. O laboratório diz que não consegue estudar atrasos sem o horário exato.
5. Lúcia lembra que há um arquivo semanal com totais por clínica, já entregue a duas equipes.
6. Íris é a dona da agenda. O orçamento do setor dela recebe 10% do contrato com o laboratório.
7. O contrato diz que o laboratório pode usar os dados "para melhorar os seus serviços".
8. A rede contratou, no ano passado, uma encarregada de dados que trabalha quatro horas por semana.

**Pergunta.** Diga quem decide o quê, em que ordem, e redija a resposta ao laboratório. Defenda a sua posição diante de uma banca que tem uma pesquisadora de saúde e uma advogada.

::: solucao Uma resposta defensável, e onde a banca aperta
**Separar as perguntas.** O pedido muda o fim (pesquisa de outra organização), o meio (cópia fora da casa) e cria uma promessa (haverá pedido em 2026). O fato 7 esconde um **segundo fim**: melhorar os serviços do laboratório não é estudar atrasos.

**O conflito de Íris.** Pelo fato 6, a dona ganha com o sim. O critério da primeira parte vale aqui: quando quem sabe também ganha, outra pessoa confere. Íris escreve o parecer e **não assina sozinha**. Quem assina pode ser a direção clínica, com a encarregada ouvida e o conflito declarado. Se a direção é a mesma que anunciou a parceria na festa, a banca vai notar. Uma saída é pedir parecer a alguém de fora do contrato.

**O dado.** Tirar nomes não resolve. Data de nascimento, bairro e horário apontam para poucas pessoas. Há meio-termo: idade em faixas, dia da semana e duração do atraso no lugar do horário exato, e clínicas pequenas agrupadas. Isso enfrenta o fato 4: o laboratório precisa do **atraso**, e não necessariamente da hora marcada.

**O caminho.** Primeiro, oferecer o arquivo de totais do fato 5, que já existe. Se não servir, permitir que o laboratório rode a análise dentro da rede e leve só o resultado. Só depois disso, uma cópia reduzida, com prazo, proibição de outro uso e prova de descarte.

**A resposta.** "Queremos fazer este estudo. Para começar já, segue o arquivo semanal. Para o atraso por consulta, propomos que a análise rode aqui, com uma pessoa de vocês. O contrato atual permite um uso que não discutimos com os pacientes, e precisamos mudar a cláusula 7 antes de qualquer cópia. Respondemos em dez dias úteis. Quem decide é a direção clínica, com parecer da operação e da encarregada."

**O que derruba uma resposta.** Aprovar porque não há nomes. Recusar tudo sem oferecer caminho. Não ver o fato 6. Entregar a decisão à encarregada, que orienta e tem quatro horas por semana. Deixar Caio como quem "liberou".

**Outra posição defensável.** Recusar qualquer saída de dado nesta rodada, por causa do anúncio e do contrato mal escrito, e recomeçar com um pedido limpo. Custa meses e protege a confiança. A banca vai perguntar quem são os pacientes prejudicados pelos atrasos que ninguém estudou. É preciso ter resposta.

**Critérios de correção.** Encontrou os dois fins (2 pontos). Tratou o conflito de Íris (2). Percebeu que tirar nomes não protege sozinho (2). Ofereceu caminho com ordem (2). Escreveu uma resposta que o laboratório entende (1). Disse o que a própria escolha custa, e a quem (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em uma organização, os pedidos sobre dados que mudam o fim são reconhecidos como tais por quem os recebe?

**Método.** Reúna 120 pedidos reais, sem dado pessoal, de três áreas. Duas pessoas treinadas classificam cada um em fim, meio e promessa, sem conversar. Meça a concordância entre elas antes de seguir. Depois compare com o caminho que o pedido percorreu de fato: quem respondeu, em quantos dias, com que justificativa.

**Medida principal.** Entre os pedidos que mudavam o fim, a fração respondida por alguém sem essa autoridade, com o intervalo de confiança.

**Ameaças.** Pedido feito no corredor não deixa registro, e a fração verdadeira deve ser maior. As três áreas são as que aceitaram participar. Quem sabe que está sendo estudada responde com mais cuidado: use pedidos antigos.

**O que mudaria a aula.** Se a fração for perto de zero sem cartão nenhum, os papéis já existem na prática, como sugerem Parmiggiani e Amagyei [@parmiggiani2025], e escrever o cartão é registro, e não conserto.

# lembrar
## O que está firme e o que é escolha
**Firme.** Que guardar não autoriza usar tem apoio em lei e em norma, em áreas que não se copiaram [@codigocivil, art. 640; @lgpd, art. 39; @dnit2021, art. 17]. Que o mesmo título carrega autoridades opostas está documentado em um único país [@varhol2025, apêndice 1]. As contas desta aula são teoremas, e valem dentro das suas hipóteses.

**Observado em casos.** Que a falta de um papel para uma pergunta precisa leva a perda ou a uso indevido apareceu em quatro investigações. São casos escolhidos porque deram errado.

**Escolha da aula.** Dividir em fim, meio e promessa. Existem outras divisões: por assunto, por sistema, por área. Esta foi escolhida porque dá para aplicar a um pedido sem conhecer o organograma.

## Três debates que continuam
**Quem decide o fim deve ser quem conhece melhor o dado?** Jensen e Meckling respondem que a decisão tende a ir para o saber, com controle sobre o interesse [@jensen1995]. A tradição da curadoria responde que o dever pesa mais que o saber [@rosenbaum2010]. Em dado de saúde, a segunda resposta tem mais força, porque o dano cai em quem não está na sala. Em dado de temperatura de geladeira, a primeira resolve.

**O papel deve vir antes ou depois da prática?** Um cartão feito em uma tarde de janeiro erra a fronteira de algum pedido. Um cartão que só descreve o que se faz repete os vícios de sempre. O meio-termo desta aula é escrever cedo, contar os pedidos que não couberam e corrigir em três meses.

**Custodiante precisa ser gente?** Boa parte do trabalho de guardar já é feita por programas que aplicam regras de acesso, copiam e apagam. O programa aplica o que alguém decidiu e não manda o aviso "isto parece errado" sobre algo que ninguém previu. Verhulst inclui a preparação do dado para a inteligência artificial entre os princípios de quem cuida dele [@verhulst2025, p. 7]. Quem responde quando a regra automática erra é uma pergunta de papel, e não de ferramenta.

## Perguntas em aberto
::: aberto Quanto custa a divisão em organização pequena?
**Pergunta.** A partir de que tamanho os três papéis melhoram a resposta mais do que atrasam? **Método.** Adotar o cartão em momentos diferentes, por sorteio, em clínicas ou escolas de uma mesma rede. **Dado.** Tempo de resposta, pedidos indevidos aprovados, avisos do custodiante. **Ameaça.** As unidades conversam, e o cartão vaza de uma para a outra.
:::
::: aberto O aviso do custodiante sobe?
**Pergunta.** Quantas das falhas de guarda conhecidas pela equipe técnica chegam a quem responde pelo dado? **Método.** Comparar o registro técnico de falhas com as atas e os e-mails da área dona, durante um ano. **Dado.** Pares de falha e aviso, com o atraso entre eles. **Ameaça.** Quem abre o registro para pesquisa já é mais organizada que a média.
:::
::: aberto Implantar e acompanhar
A revisão de Alhassan e colegas notou a falta de relatos sobre implantar e acompanhar a governança [@alhassan2016]. Ela é de 2016. Refazer a mesma contagem com trabalhos posteriores é um projeto de mestrado viável, e o resultado pode ser que a falta continue ou que tenha mudado de lugar.
:::

## Para a segunda-feira
1. Escolha **um** dado que doeria perder. Um só.
2. Escreva três linhas: quem decide o fim, quem decide o meio, quem decide a promessa.
3. Mostre um pedido real a cada uma das três pessoas, separadas, e pergunte: "isto é seu?". Onde duas disserem sim, ou nenhuma, a fronteira está errada.
4. Peça a quem guarda a data do **último teste de volta**, e não da última cópia. Se não houver data, marque uma.
5. Pergunte a quem guarda: "o que está sem cópia e eu não sei?".
6. Dê a cada papel um substituto, com uma frase de limite.
7. Marque três meses para reler o cartão com os pedidos que não couberam.

**Quando não usar.** Uma planilha de uma área só, sem dado pessoal e que se refaz em uma hora, não precisa de três nomes. O cartão custa atenção, e atenção gasta ali falta na agenda dos pacientes.

**O que faria esta aula mudar de ideia.** Um estudo comparado mostrando que uma pessoa só, bem escolhida e com tempo reservado, protege tanto quanto três papéis e responde mais depressa. A divisão existe para corrigir falta de saber e conflito de interesse. Se uma pessoa puder reunir o saber e outra puder conferir o interesse, talvez dois papéis resolvam.
