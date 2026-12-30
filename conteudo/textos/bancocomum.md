# ideia
## "Compartilhado" tem quatro andares, e só dois deles doem
A primeira passada contou quem usa cada tabela. Antes de contar mais, vale separar o que se está contando. Duas equipes podem dividir quatro coisas diferentes, e a conversa costuma chamar todas de "o banco compartilhado".

1. **A máquina.** Os sistemas usam o mesmo servidor, cada um com o seu espaço. Dividem disco, memória, janela de manutenção e destino quando o servidor cai.
2. **O catálogo.** As tabelas de todos ficam no mesmo lugar, e a permissão deixa um enxergar as do outro, mesmo que ninguém use.
3. **A tabela.** Um sistema lê ou grava linhas que pertencem ao trabalho de outro. Mudar uma coluna passa a exigir combinação.
4. **O significado.** Dois sistemas gravam na mesma coluna, e cada um entende uma coisa pelo valor.

Os andares de baixo se resolvem com dinheiro e configuração. Os de cima exigem conversa entre pessoas. A pousada do quadro branco está no quarto andar: o defeito do quarto 12 aconteceria igual em um servidor caro, em um barato e em dois servidores com cópia automática entre eles.

```svg alt="Quatro andares de compartilhamento, de baixo para cima: máquina, catálogo, tabela e significado. Os dois de baixo se resolvem com configuração; os dois de cima, com conversa entre equipes" legenda="Suba de baixo para cima. Cada andar contém o risco dos que estão abaixo dele. A linha tracejada separa o que uma pessoa resolve sozinha do que depende de acordo."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><rect x="60" y="14" width="280" height="54" rx="7" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="37" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">significado</text><text x="200" y="58" font-size="15" text-anchor="middle" fill="#e6edf3">dois sentidos em uma coluna</text><rect x="60" y="76" width="280" height="54" rx="7" fill="#3a3414" stroke="#facc15" stroke-width="2.5"/><text x="200" y="99" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">tabela</text><text x="200" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">um lê a linha do outro</text><rect x="60" y="164" width="280" height="54" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="187" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">catálogo</text><text x="200" y="208" font-size="15" text-anchor="middle" fill="#e6edf3">um enxerga o outro</text><rect x="60" y="226" width="280" height="54" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="200" y="249" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">máquina</text><text x="200" y="270" font-size="15" text-anchor="middle" fill="#e6edf3">mesmo disco, mesma queda</text><path d="M14 145H386" stroke="#e6edf3" stroke-width="2" stroke-dasharray="6 5"/><text x="34" y="74" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 34 74)">conversa</text><text x="34" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 34 222)">ajuste</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M366 276V20"/></circle><path d="M366 284V24" stroke="#94a3b8" stroke-width="2"/><path d="M366 12L360 24H372Z" fill="#94a3b8"/></svg>
```

::: definicao Tabela privada, consumida e disputada
Seja $R(t)$ o conjunto de sistemas que leem a tabela $t$ e $W(t)$ o conjunto dos que gravam nela, observados em um período declarado. A tabela é **privada** se $|R(t) \cup W(t)| = 1$; **consumida** se $|W(t)| = 1$ e algum outro sistema lê; **disputada** se $|W(t)| \ge 2$. Um banco é **compartilhado por tabela** quando ao menos uma tabela não é privada.
:::

A definição é da aula. Ela traz duas escolhas que mudam o resultado. A primeira é a palavra *observados*: a classificação descreve o que foi visto em um período, e não o que a documentação promete. A segunda é que a mesma conta pode ser feita por coluna. Uma tabela disputada muitas vezes tem uma coluna disputada e quinze privadas, e isso muda o tamanho do trabalho.

## Durante décadas, dividir o banco foi o objetivo
Hoje a expressão "banco compartilhado" aparece em listas de más práticas. O artigo que fundou o modelo relacional, em 1970, trazia "grandes bancos de dados compartilhados" no título, e o compartilhamento era a meta. Edgar Codd queria proteger as pessoas e os programas de uma coisa: ter de saber como o dado está organizado na máquina [@codd1970, p. 377]. Os sistemas da época quebravam quando alguém mudava a ordem de gravação, criava ou removia um índice, ou trocava o caminho de acesso [@codd1970, p. 377 e 378].

Essa promessa foi cumprida em boa parte. Você cria um índice e nenhum programa deixa de funcionar. O que quase ninguém cita é a outra metade do trabalho de Codd. Ele notou que um conjunto de tabelas pode guardar de propósito uma relação já meio obsoleta, para que programas antigos que a chamam pelo nome continuem funcionando [@codd1970, p. 386]. É a visão de compatibilidade desta aula, cinquenta e tantos anos antes.

Repare no que ficou de fora. O modelo relacional protege o programa de mudanças na **representação**. Ele não protege de mudanças no **significado**, porque o banco não sabe o que "livre" quer dizer. Boa parte da dor do banco compartilhado mora nesse espaço.

## A mesma coisa, vista por gente diferente, mostra problemas diferentes
Em 2003, o livro de Gregor Hohpe e Bobby Woolf registrou o banco compartilhado como um dos quatro estilos de integrar aplicações, ao lado de troca de arquivos, chamada remota e mensagens. O texto desse padrão é assinado por um convidado, Martin Fowler [@hohpewoolf2003, p. 47]. Ele tem um argumento a favor que continua de pé: se todos usam o mesmo banco, os dados estão sempre de acordo entre si, e o intervalo entre uma mudança e outra é tão curto que o erro fica mais visível. O preço que ele aponta é o do desenho. Um esquema que sirva a todos é difícil de criar, e a dificuldade não é só técnica: há a política entre departamentos e a pressão de um sistema crítico para se separar [@hohpewoolf2003, p. 48]. E há um limite sem negociação: programa comprado pronto costuma aceitar só o próprio esquema, e o fornecedor o muda quando quer [@hohpewoolf2003, p. 49].

O livro discorda de si mesmo em um ponto que importa aqui. Para Fowler, dividir o banco tem a virtude de **forçar** cedo a conversa sobre o que cada palavra quer dizer, antes de o sistema entrar no ar [@hohpewoolf2003, p. 48]. O capítulo sobre mensagens responde que esse acordo geral é complicado demais para funcionar na prática, e que as diferenças de sentido voltarão com o próximo pacote comprado ou a próxima fusão; melhor traduzir [@hohpewoolf2003, p. 55]. O banco da pousada dá razão aos dois. Dividir a tabela só força a conversa se alguém a convocar.

O mesmo Fowler, em 2004, deu nome aos dois polos e foi mais duro. No **banco de integração**, várias aplicações usam o mesmo armazenamento, e o esquema fica mais geral, mais complexo, ou as duas coisas. Ele conclui que o caminho deve ser evitado [@fowlerintegration]. No **banco de aplicação**, uma aplicação só controla e acessa o dado, e mudar fica mais barato porque todo o uso está dentro dela [@fowlerapplication]. O centro do argumento dele é a **mudança**.

Pat Helland, em 2005, mudou a pergunta. Para ele, o dado que mora dentro de um serviço e o dado que viaja para fora são de naturezas diferentes. O de dentro é privado e só se alcança pela lógica do serviço. O de fora precisa ser imutável ou ter versão, porque quem o lê está em outro tempo [@helland2005, p. 1 a 5]. O centro do argumento é a **confiança**: compartilhar uma transação é deixar alguém segurar uma trava no seu banco enquanto decide a vida.

Chris Richardson descreve os dois lados para microsserviços. A favor, transações conhecidas e um banco só para operar. Contra, o acoplamento no desenvolvimento, quando mudar a tabela exige combinar com outros, e o acoplamento na execução, quando a transação longa de um bloqueia o outro [@richardsonshared].

| Autor | O que está em jogo | Quando o conselho dele pesa menos |
|---|---|---|
| Codd | O programa não deve depender da representação | Quando o que muda é o sentido |
| Fowler, no livro de 2003 | Dados de acordo o tempo todo | Quando os dados podem divergir por minutos |
| Fowler, em 2004 | Liberdade de mudar | Quando o esquema quase não muda |
| Helland | Não confiar a sua trava a outro | Quando há uma equipe só |
| Richardson | Ritmo de entrega e interferência | Quando os serviços são publicados juntos |

Nenhum deles está errado. Eles pesam coisas diferentes, e a terceira coluna, que é leitura da aula, diz em que caso o peso de cada um cai. A sua resposta depende de qual linha descreve a sua semana.

## O que não é a mesma coisa
**Um sistema em módulos com um banco só** não é este problema, enquanto uma equipe publica tudo junto. Pode vir a ser, se os módulos passarem a ler as tabelas uns dos outros. As aulas [aula:monolito] e [aula:modular] tratam disso.

**Um banco por serviço no mesmo servidor** também não é. Em 2021, um estudo sobre dados em microsserviços encontrou três arranjos em uso: tabelas privadas no mesmo esquema, um esquema por serviço no mesmo servidor e um servidor por serviço. O terceiro era o preferido, com 43% das respostas, o que deixa a maioria nos outros [@laigner2021, p. 4 da versão do arXiv]. O assunto é de [aula:bancoserv].

**Um depósito de dados para análise** reúne cópias feitas para leitura, com atraso combinado. Ele vira banco compartilhado no pior sentido quando alguém começa a gravar nele, ou quando o relatório lê direto da tabela de operação.

**Um modelo comum para troca de mensagens** é parente próximo: um esquema que muita gente precisa aceitar. Os limites dele estão em [aula:canonico].

## O nome do problema é falta de regra, e não uso em comum
Existe uma área inteira que estuda recursos usados por muita gente: pastos, pesqueiros, água de irrigação. Durante anos a resposta parecia pronta. O que é de todos acaba destruído, e a saída seria dividir em pedaços com dono ou entregar ao governo. Elinor Ostrom passou décadas em campo e mostrou que muitos grupos cuidam bem do que é comum, por gerações. Ela procurou o que os casos duradouros tinham e os fracassados não. Fronteiras claras de quem usa e do que é usado. Custo proporcional ao benefício. Quem é afetado participa de fazer a regra. Alguém mede o uso. A sanção começa pequena. Há um lugar rápido e barato para resolver conflito [@ostrom2009, p. 422].

Uma revisão de mais de 100 estudos, citada por ela, encontrou apoio aos princípios em dois terços [@ostrom2009, p. 422 e 423]. Também há casos em que não servem.

Leve a lista para o banco da pousada. A comparação é da aula, não de Ostrom, e uma tabela não é um pasto: ler não gasta a linha. O que se gasta é a **liberdade de mudar**. Cada leitor novo consome um pouco dela, sem pagar e sem avisar.

| Princípio observado por Ostrom | No banco |
|---|---|
| Fronteira de quem usa | Uma conta por sistema, nenhuma senha comum |
| Fronteira do recurso | Lista das tabelas e do dono de cada uma |
| Custo ligado ao benefício | Quem lê a visão testa a versão nova dela |
| Quem é afetado decide junto | Prazo de aviso combinado com os leitores |
| Medir o uso | O registro de acessos, lido toda semana |
| Sanção que começa pequena | Aviso, depois prazo, depois permissão retirada |
| Lugar para resolver conflito | Uma conversa curta com nome e dia |

Essa tabela explica por que a decisão da Maré Mansa começa por dono e visão. O banco compartilhado que funciona é um acordo com regras. O que dói é o acesso livre, em que ninguém sabe quem entrou.

# imagine
## O que o quadro branco mostra e o que ele esconde
O quadro acerta no principal. A tinta é a mesma para todos, a última escrita vence e nada no quadro guarda quem escreveu nem por quê. Um banco sem controle de contas é assim: a linha diz `livre` e não diz segundo quem.

A comparação engana em três pontos.

**No quadro, você vê as pessoas.** Quem trabalha no corredor sabe que a limpeza passa de manhã. No banco, o leitor é invisível. O relatório que roda no dia 30 não deixa marca no quadro, e é ele que quebra quando a coluna muda de nome.

**O quadro só tem o presente.** O banco pode guardar quem gravou, quando e com que intenção. Muitos não guardam porque ninguém pediu, e essa é uma das mudanças mais baratas desta aula.

**Comprar um segundo quadro parece resolver.** Com dois quadros, um da recepção e um da limpeza, a disputa pela mesma linha acaba. E nasce outra pergunta: antes de entregar a chave, quem olha os dois? Separar o banco não elimina a combinação. Ela muda de lugar, do quadro para a pessoa que precisa dos dois.

Há ainda um detalhe que a analogia ajuda a enxergar. Se a recepção dissesse "ninguém escreve aqui sem me avisar", o quadro continuaria um só, no mesmo prego. O que mudaria é que ele teria dono. É a primeira etapa da saída, e não custa nenhum servidor.

# preveja
## "Só acrescentei uma coluna" também é uma mudança
A previsão mais comum sobre uma mudança de tabela é dividir em dois grupos: apagar e renomear quebram, acrescentar não. A segunda metade engana.

Andy Maule estudou exatamente isto na tese de doutorado dele, no University College London, com um exemplo de dois sistemas sobre um banco só. Ele separa o impacto em dois tipos. O **de erro** faz a consulta falhar. O **de aviso** não falha: o programa passa a se comportar de outro jeito, ou deveria passar e não passa [@maule2009, p. 10 e 11]. Se alguém acrescenta a coluna `titulo` como opcional, o cadastro antigo continua funcionando e grava pessoas sem título, dia após dia. Nenhuma tela fica vermelha.

O segundo tipo é o que um banco compartilhado esconde melhor. O erro aparece na equipe que mudou ou na vizinha, no mesmo dia. O aviso aparece no relatório do mês seguinte, na equipe que não foi consultada.

Um livro recente de arquitetura ainda segue a regra de bolso: põe tabela e coluna novas fora das mudanças que quebram, porque em geral não afetam consultas e gravações existentes [@fordhardparts2021, p. 134]. A frase está certa sobre a consulta, que continua rodando. Maule olha para o que ela passa a significar.

Ele também anota de onde vem, na prática, a resposta para "quem vai quebrar". Vem da memória de quem administra o banco, das conversas dela com as equipes e, quando falta certeza, da intuição [@maule2009, p. 12 e 13]. O primeiro comentário da parte "Linha a linha" desta aula fala da mesma coisa.

## Esquema muda muito ou quase não muda? Os dois estudos existem
Aqui a sua intuição provavelmente depende de onde você trabalhou. A pesquisa também se dividiu.

::: debate Duas medidas, dois retratos
Qiu, Li e Su acompanharam **dez** aplicações abertas e populares. Encontraram mudança frequente: em média, 65 alterações elementares por versão publicada e 90 por ano. Cada alteração elementar veio junto com a mudança de 10 a 100 linhas de código, em média [@qiu2013, p. 129 e 132].

Vassiliadis olhou **327** repositórios abertos em 2019. Em 40% deles o arquivo do esquema tinha uma versão só. Somando os que mudaram quase nada, chega-se a 70% [@vassiliadis2021, p. 6]. Ele contesta diretamente a ideia de que o esquema evolui muito.
:::

As duas contas podem estar certas. A primeira escolheu projetos grandes e vivos. A segunda pegou o que havia e encontrou muita coisa parada. A frase que interessa a esta aula está na conclusão de Vassiliadis, e ele a apresenta como conjectura: talvez o esquema não mude por ser **difícil** mudar, e não por falta de necessidade [@vassiliadis2021, p. 11]. Ele se apoia em uma sondagem anterior, com 20 administradores de banco de três empresas da região de Boston, que diziam evitar mexer no esquema mesmo quando o negócio mudava [@vassiliadis2021, p. 6].

Isso muda a leitura de um número que a sua equipe talvez use a favor do banco comum: "essa tabela não muda há três anos". Pode ser estabilidade. Pode ser medo. Para separar os dois, pergunte quantas vezes alguém **quis** mudar e desistiu.

::: limite O que esses estudos não alcançam
Os dois tratam de programas abertos, em que o banco costuma servir a uma aplicação. Nenhum mede banco dividido entre equipes de uma empresa, e Vassiliadis diz que históricos de esquema da indústria quase não ficam disponíveis [@vassiliadis2021, p. 4 e 11]. Há também a pergunta sobre a própria medida. Quando um grupo tentou repetir um estudo de evolução de esquema em quatro aplicações, obteve números iguais em uma e próximos em outras duas [@braininger2020, resumo].
:::

## Quando o acesso ao banco falha, onde está o defeito?
Outra intuição para testar. Ao imaginar um defeito causado pelo banco, muita gente pensa em servidor lento ou fora do ar.

Liu, Mondal e Chen leram à mão 423 defeitos de acesso ao banco em sete aplicações Java abertas. Consulta errada, esquema e uso errado da biblioteca somaram 84,2% [@liu2024, resumo]. O esquema sozinho respondeu por 95 dos 423. Quase metade desses 95 era violação de uma regra guardada no banco, como chave estrangeira ou campo obrigatório, que quem escreveu o programa podia nem saber que existia [@liu2024, p. 12].

Há um recorte útil para esta aula. Nos programas que escrevem o SQL à mão, pouco mais de um terço dos defeitos de esquema era tabela ou coluna que não existia mais, em geral porque o banco mudou e o código ficou. Nos que usam um mapeamento central entre objeto e tabela, eram 2 em 44 [@liu2024, p. 17]. Um ponto só para trocar o nome já ajuda dentro de **um** sistema. A visão faz esse papel entre vários.

## Três previsões para fazer antes de medir
Escreva as respostas antes de rodar a próxima parte. Elas valem mais quando dá para comparar.

1. Quantos sistemas usam a tabela mais importante do seu trabalho? Escreva um número.
2. Algum deles grava nela sem que a equipe dona saiba?
3. Existe alguma coluna que todo mundo lê e ninguém sabe dizer quem preenche?

Na carga de exemplo da Maré Mansa, a lista declarada tinha cinco acessos. O experimento a seguir encontra mais, com os mesmos quatro sistemas.

# rodar
## Meça primeiro: quem lê e quem grava, pelo próprio banco
Perguntar às equipes é útil e insuficiente. O banco sabe mais do que elas, porque toda consulta passa por ele. O programa abaixo monta o banco da Maré Mansa na sua máquina e põe um fiscal na porta.

O SQLite oferece esse fiscal pronto. Antes de executar um comando, ele o compila, e a cada tabela ou coluna tocada chama uma função sua, com a ação, a tabela, a coluna e, quando for o caso, o nome da visão ou do gatilho por onde o acesso passou [@sqliteauth]. O módulo do Python expõe a mesma função [@pythonsqlite]. O uso previsto é barrar comando perigoso. Aqui ele só anota.

```python rodar
import sqlite3

ESQUEMA = """
create table quartos (numero integer primary key,
  situacao text, diaria integer, hospede_id integer);
create table contas (id integer primary key,
  quarto integer, valor integer);
create table hospedes (id integer primary key,
  nome text, documento text);
create table historico (quarto integer, situacao text);
create view ocupacao as
  select numero, situacao from quartos;
create trigger guarda after update of situacao on quartos
begin
  insert into historico values (new.numero, new.situacao);
end;
create table acessos (sistema text, tabela text,
  coluna text, acao text, por text);
"""
CARGA = [
    ("reservas", "update quartos set situacao = 'ocupado', hospede_id = 7 where numero = 12"),
    ("reservas", "insert into hospedes (nome) values ('Ana')"),
    ("limpeza", "update quartos set situacao = 'livre' where numero = 12"),
    ("limpeza", "select nome from hospedes where id = 7"),
    ("cobrança", "insert into contas (quarto, valor) select numero, diaria from quartos"),
    ("relatórios", "select sum(valor) from contas"),
    ("relatórios", "select count(*) from ocupacao where situacao = 'livre'"),
]
LE = sqlite3.SQLITE_READ
GRAVA = {sqlite3.SQLITE_INSERT, sqlite3.SQLITE_UPDATE, sqlite3.SQLITE_DELETE}


def medir():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.executescript(ESQUEMA)
    visto = []
    for sistema, comando in CARGA:

        def fiscal(acao, tabela, coluna, banco, por):
            if acao == LE or acao in GRAVA:
                tipo = "lê" if acao == LE else "grava"
                visto.append((sistema, tabela, coluna or "*", tipo, por or "direto"))
            return sqlite3.SQLITE_OK

        db.set_authorizer(fiscal)
        db.execute(comando)
    db.set_authorizer(None)
    db.executemany("insert into acessos values (?, ?, ?, ?, ?)", visto)
    return db


db = medir()
print("QUEM USA CADA TABELA")
for linha in db.execute("""
    select distinct tabela, acao, sistema from acessos
    where tabela <> 'ocupacao' order by tabela, acao, sistema
    """):
    print("{:10} {:6} {}".format(*linha))
print("ACESSOS QUE NINGUÉM ESCREVEU")
for linha in db.execute("""
    select distinct sistema, acao, tabela, por from acessos
    where por <> 'direto' and (acao = 'grava'
      or por = 'ocupacao') order by sistema
    """):
    print("{} {} {}, por dentro de {}".format(*linha))
```

Leia a primeira lista devagar. A tabela `quartos` é tocada pelos quatro sistemas. A versão feita de memória, no começo da aula, dizia três.

Agora a segunda lista, que é a razão de medir pelo banco. **Relatórios** consultou uma visão chamada `ocupacao`, e o código dele não menciona `quartos` em lugar nenhum. Quem procurasse a palavra `quartos` nos programas não o encontraria. **Reservas** e **limpeza** gravam em `historico` sem saber, porque um gatilho faz isso por elas. Se alguém separar `quartos` em outro banco, o gatilho fica para trás e o histórico para de crescer, em silêncio.

Há ainda um achado que não é técnico. A limpeza lê `hospedes`. Talvez só queira o nome para um bilhete de boas-vindas. A mesma tabela tem o documento da pessoa. A parte "Quebre de propósito" volta a isso.

::: experimento Faça com o seu banco de teste
Copie o programa, troque o `ESQUEMA` pelo seu e ponha na `CARGA` um comando de cada sistema. Cinco comandos por sistema já costumam trazer surpresa. Use um banco de teste e dados inventados. O fiscal vê a estrutura do acesso, e não os valores; mesmo assim, comando copiado de produção pode trazer nome e documento de gente dentro do texto.
:::

## Desça até a coluna: a disputa costuma ser pequena
A tabela inteira está em disputa, ou só uma parte? O mesmo registro responde. Aqui ele está resumido, com as colunas que importam para o caso.

```sql rodar
create table acessos (
  sistema text, tabela text, coluna text, acao text);
insert into acessos values
  ('reservas',   'quartos',  'situacao',   'grava'),
  ('limpeza',    'quartos',  'situacao',   'grava'),
  ('relatórios', 'quartos',  'situacao',   'lê'),
  ('reservas',   'quartos',  'hospede_id', 'grava'),
  ('cobrança',   'quartos',  'diaria',     'lê'),
  ('cobrança',   'contas',   'valor',      'grava'),
  ('relatórios', 'contas',   'valor',      'lê'),
  ('reservas',   'hospedes', 'nome',       'grava'),
  ('limpeza',    'hospedes', 'nome',       'lê');
with usos as (
  select tabela, coluna,
    count(distinct sistema) filter (acao = 'grava') as gravam,
    count(distinct sistema) filter (acao = 'lê') as leem
  from acessos group by tabela, coluna
)
select *, case
    when gravam > 1 then 'disputada'
    when gravam = 0 then 'sem quem grave'
    when leem > 0 then 'com leitor'
    else 'privada' end as tipo
from usos order by gravam desc, leem desc, tabela, coluna;
```

Só `situacao` é disputada. É uma coluna, não uma tabela, e o conserto da primeira passada tratou exatamente dela. `hospede_id` já é privada de reservas. Isso muda o plano: em vez de "separar `quartos`", a primeira tarefa vira "separar um significado".

A última linha merece atenção. A cobrança lê `diaria`, e **ninguém foi visto gravando nela**. Alguém define o preço. Pode ser uma tela usada uma vez por ano, uma planilha importada à mão ou uma pessoa com acesso direto. Coluna lida e nunca gravada é o sinal mais barato de que falta alguém na sua lista.

## Quanto tempo olhar antes de acreditar na lista
Uma medição de uma semana encontra o que acontece toda semana. O fechamento do mês, a declaração anual e o conserto que alguém roda quando a rede cai ficam de fora.

Dá para calcular. Se um acesso ocorre em intervalo fixo de $P$ dias e a sua janela de $d$ dias começa em um dia qualquer, a chance de ele aparecer é $\min(1, d/P)$. Se ele ocorre ao acaso, com média de uma vez a cada $P$ dias e sem memória, a chance é $1 - e^{-d/P}$.

A pergunta contrária também tem resposta. Você olhou $d$ dias e não viu nada. Com que frequência um acesso ao acaso ainda pode existir? A chance de não ver nada em $d$ dias, com taxa $r$ por dia, é $e^{-rd}$. Ela cai abaixo de 5% quando $r > -\ln(0{,}05)/d \approx 3/d$. Então, com 95% de confiança, a taxa é de no máximo três ocorrências por janela.

```python rodar
from math import exp, log

ritmos = {"diário": 1, "semanal": 7, "mensal": 30, "anual": 365}
print("janela", *(f"{nome:>8}" for nome in ritmos), "  teto")
for dias in [7, 30, 90, 395]:
    vistos = [min(1, dias / p) for p in ritmos.values()]
    maximo = -log(0.05) / dias
    print(f"{dias:4} d", *(f"{v:8.0%}" for v in vistos), f"  1 a cada {1 / maximo:.0f} dias")
print("mensal sorteado, 90 dias:", f"{1 - exp(-90 / 30):.0%}")
```

Trinta dias pegam o que é mensal e fixo, e perdem nove em cada dez acessos anuais. Noventa dias sem ver ninguém só permitem dizer que o acesso, se existir, é mais raro do que um por mês. **O silêncio de um mês não autoriza apagar uma tabela.** Autoriza um passo menor e reversível: tirar a permissão por alguns dias e esperar alguém reclamar, com o caminho de volta pronto. É mais honesto do que apagar e mais rápido do que esperar 13 meses.

O modelo tem um defeito que você precisa conhecer. Ele supõe que o mundo é igual durante a janela. Um processo que só roda quando há incêndio não tem ritmo nenhum. Para esse, pergunte às pessoas da operação o que elas fazem em um dia ruim.

## A mesma medida em um banco de produção
O SQLite é ótimo para aprender e fraco como espelho: é um arquivo, sem contas de usuário. Em um servidor, a peça que falta é a **conta por sistema**. Se todos entram com a mesma senha, o banco vê um usuário só, e nenhuma ferramenta desfaz isso depois.

No PostgreSQL, a extensão `pg_stat_statements` guarda uma linha por combinação de banco, usuário e formato de comando, com as constantes trocadas por símbolos [@pgstat]. O trecho a seguir é para leitura. Ele não roda aqui, porque precisa de um servidor com a extensão ligada.

```sql
select r.rolname as sistema, s.calls, s.query
from pg_stat_statements s
join pg_roles r on r.oid = s.userid
where s.query ilike '%quartos%'
order by s.calls desc;

select grantee, table_name, privilege_type
from information_schema.role_table_grants
where table_schema = 'public'
order by table_name, grantee;
```

A primeira consulta mostra quem **usou**. A segunda, quem **pode** usar. A diferença entre as duas é uma lista pronta de permissões para revisar. Três cuidados:

- a extensão guarda um número máximo de comandos distintos, 5.000 por padrão, e descarta os menos executados quando passa disso [@pgstat]. Quem roda uma vez por mês é o primeiro candidato a sumir;
- a busca por `%quartos%` lê o texto do comando, e não o que ele toca. Ela repete o erro de procurar no código: quem usa a visão `ocupacao` escapa;
- os contadores por tabela, em `pg_stat_all_tables`, dizem quantas leituras e gravações houve [@pgmon], e não dizem de quem.

Quando a pergunta é de auditoria, com nome e data, existe a extensão pgAudit, feita para registrar acesso por sessão ou por objeto [@pgaudit]. Ela gera volume, e o registro passa a conter dado sensível. Ligue para poucas tabelas, por prazo definido.

## O vizinho que quase não aparece e ocupa quase tudo
Contar acessos mede quem depende de quem. Falta medir quem atrapalha quem. A mesma extensão guarda o tempo total de execução de cada comando, em milissegundos [@pgstat], e a conta por sistema é um agrupamento. Os números são inventados.

```sql rodar
create table consumo (
  sistema text, comando text, vezes integer, total_ms integer);
insert into consumo values
  ('reservas',   'ver quarto',          52000, 104000),
  ('reservas',   'ocupar quarto',         900,   5400),
  ('limpeza',    'terminar faxina',      1100,   4400),
  ('cobrança',   'somar diárias',         850,  17000),
  ('relatórios', 'ocupação do ano',        12, 540000);
select sistema, sum(vezes) as vezes,
  round(100.0 * sum(vezes) / sum(sum(vezes)) over (), 1)
    as pct_vezes,
  round(100.0 * sum(total_ms) / sum(sum(total_ms)) over (), 1)
    as pct_tempo,
  max(total_ms / vezes)::integer as pior_media_ms
from consumo group by sistema order by pct_tempo desc;
```

Relatórios fez doze consultas. Em número de vezes, arredonda para zero. Em tempo, ocupou mais de três quartos do banco. Reservas é o contrário: quase todas as chamadas, menos de um quinto do tempo.

Quem olha só a primeira coluna conclui que relatórios é um leitor sem importância. Quem olha as duas descobre que a saída mais barata pode ser tirar **um leitor**, e não uma tabela: uma cópia do dia anterior para o relatório do ano, e o banco de operação respira. Nenhum contrato muda.

Tempo de execução não é o mesmo que espera causada. Um comando pode demorar por estar esperando a trava de outro. Use a coluna para escolher por onde investigar, e confirme com as travas antes de acusar.

## Quem precisa conversar com quem
Com a lista de usos, o acoplamento entre equipes sai de uma junção da tabela com ela mesma.

```sql rodar
with usos(sistema, tabela) as (values
  ('reservas', 'quartos'), ('limpeza', 'quartos'),
  ('cobrança', 'quartos'), ('relatórios', 'quartos'),
  ('cobrança', 'contas'), ('relatórios', 'contas'),
  ('reservas', 'hospedes'), ('limpeza', 'hospedes'))
select a.sistema as um, b.sistema as outro,
  string_agg(a.tabela, ', ' order by a.tabela) as por_causa_de
from usos a join usos b
  on a.tabela = b.tabela and a.sistema < b.sistema
group by all order by um, outro;
```

São seis pares. Com quatro sistemas, seis é o máximo possível. **Todo mundo precisa combinar com todo mundo**, e `quartos` está em todos os seis pares, quatro vezes sozinha. Nenhum desenho de arquitetura da pousada mostraria essa figura, porque no desenho há um cilindro no meio e quatro setas arrumadas.

Marcelo Cataldo e colegas mediram algo próximo em um projeto real. Quando as pessoas se coordenavam de acordo com as dependências de verdade do trabalho, os pedidos de mudança eram resolvidos em menos tempo. E as dependências que contavam eram as **lógicas**, tiradas do que muda junto, muito mais do que as visíveis em chamadas e dados [@cataldo2008, resumo]. A tabela de pares acima é uma boa primeira lista. A de arquivos que mudam juntos, tirada do histórico do código, é a segunda.

```svg alt="À esquerda, quatro sistemas ligados todos entre si por seis linhas. À direita, os mesmos quatro sistemas, com três linhas que chegam ao dono da tabela" legenda="À esquerda, sem dono: seis conversas. À direita, com dono e visão publicada: três. A tabela é a mesma e o servidor também."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M48 70L152 70" stroke="#fb8b8b" stroke-width="2.5"/><path d="M48 70L152 176" stroke="#fb8b8b" stroke-width="2.5"/><path d="M48 70L48 176" stroke="#fb8b8b" stroke-width="2.5"/><path d="M152 70L152 176" stroke="#fb8b8b" stroke-width="2.5"/><path d="M152 70L48 176" stroke="#fb8b8b" stroke-width="2.5"/><path d="M152 176L48 176" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="48" cy="70" r="13" fill="#6aaeff" stroke="#0f1419" stroke-width="3"/><text x="48" y="48" font-size="15" text-anchor="middle" fill="#6aaeff">reservas</text><circle cx="152" cy="70" r="13" fill="#34d399" stroke="#0f1419" stroke-width="3"/><text x="152" y="48" font-size="15" text-anchor="middle" fill="#34d399">limpeza</text><circle cx="152" cy="176" r="13" fill="#f472b6" stroke="#0f1419" stroke-width="3"/><text x="152" y="210" font-size="15" text-anchor="middle" fill="#f472b6">cobrança</text><circle cx="48" cy="176" r="13" fill="#c084fc" stroke="#0f1419" stroke-width="3"/><text x="48" y="210" font-size="15" text-anchor="middle" fill="#c084fc">relatórios</text><text x="100" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">sem dono: 6</text><text x="300" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">com dono: 3</text><path d="M200 12V232" stroke="#33404f" stroke-width="2"/><path d="M232 176L300 70" stroke="#34d399" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M300 70L232 176"/></circle><path d="M300 176L300 70" stroke="#34d399" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M300 70L300 176"/></circle><path d="M368 176L300 70" stroke="#34d399" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="3.2s" repeatCount="indefinite" path="M300 70L368 176"/></circle><circle cx="300" cy="70" r="16" fill="#6aaeff" stroke="#0f1419" stroke-width="3"/><text x="300" y="48" font-size="15" text-anchor="middle" fill="#6aaeff">reservas</text><circle cx="232" cy="176" r="13" fill="#34d399" stroke="#0f1419" stroke-width="3"/><text x="232" y="210" font-size="15" text-anchor="middle" fill="#34d399">limpeza</text><circle cx="300" cy="176" r="13" fill="#f472b6" stroke="#0f1419" stroke-width="3"/><text x="300" y="230" font-size="15" text-anchor="middle" fill="#f472b6">cobrança</text><circle cx="368" cy="176" r="13" fill="#c084fc" stroke="#0f1419" stroke-width="3"/><text x="368" y="210" font-size="15" text-anchor="middle" fill="#c084fc">relatórios</text></svg>
```

::: teorema O dono troca uma conta que cresce ao quadrado por uma que cresce em linha
Se $k$ sistemas usam uma tabela e qualquer um pode mudar o que os outros dependem, há $k(k-1)/2$ pares que precisam se entender. Se só um muda, e publica um contrato, há $k-1$.
:::

::: demonstracao
Sem dono, uma mudança pode partir de qualquer sistema e atingir qualquer outro. Cada par não ordenado de sistemas distintos é uma dependência possível, e há $\binom{k}{2} = k(k-1)/2$ deles. Com um dono, a mudança só parte dele, e cada um dos outros $k-1$ depende dele e de mais ninguém. Os leitores não dependem uns dos outros, porque nenhum altera o que o outro lê.
:::

Com 4 sistemas, a troca é de 6 por 3. Com 10, é de 45 por 9. A conta vale enquanto o dono publicar um contrato que ele respeita. Se ele muda o contrato toda semana, as $k-1$ conversas viram $k-1$ incêndios.

# linhas
## A visão sobrevive quando a mudança não apaga a resposta
A decisão da aula manda os outros sistemas lerem por uma visão publicada pelo dono. Por que uma visão protege, e até onde? Comece vendo funcionar. O dono separou `situacao` em duas colunas, como no conserto da primeira passada. Os leitores antigos ainda pedem `situacao`.

```sql rodar
create table quartos_base (
  numero integer, ocupado boolean, limpo boolean, diaria integer);
insert into quartos_base values
  (11, false, true, 90), (12, true, true, 90),
  (13, false, false, 120), (14, true, false, 90);
create view quartos as
select numero,
  case when limpo and not ocupado then 'livre'
       else 'ocupado' end as situacao,
  diaria
from quartos_base;
select numero, situacao, diaria from quartos order by numero;
```

A tabela mudou de nome e de forma. Quem pede `quartos` recebe as mesmas três colunas de antes. O nome antigo virou uma porta, e atrás dela há outra sala.

Agora a regra geral. Em [aula:reversivel], uma mudança de banco é uma função $f$, que leva cada conteúdo antigo a um conteúdo novo, e a volta existe se, e só se, $f$ não confunde dois conteúdos. Para um leitor, essa exigência é grande demais. Ele não precisa do banco antigo inteiro. Precisa da **pergunta dele**.

::: teorema Quando um leitor sobrevive à mudança
Seja $f: A \to B$ a mudança e $q: A \to C$ a pergunta de um leitor sobre o conteúdo antigo. Existe uma visão $v$, definida sobre os conteúdos novos que vieram de antigos, com $v(f(a)) = q(a)$ para todo $a$, se, e somente se,
$$ f(a) = f(a') \implies q(a) = q(a') $$
para todo par de conteúdos antigos $a$ e $a'$.
:::

::: demonstracao
Suponha que $v$ existe e que $f(a) = f(a')$. Então $q(a) = v(f(a)) = v(f(a')) = q(a')$.

Suponha agora a condição. Para cada $b$ em $f(A)$, escolha qualquer $a$ com $f(a) = b$ e defina $v(b) = q(a)$. A definição não depende da escolha: se $a'$ também leva a $b$, a condição dá $q(a') = q(a)$. Por construção, $v(f(a)) = q(a)$.
:::

Dois casos extremos ajudam a sentir o teorema. Se o leitor pede tudo, $q$ é a identidade, e a condição vira "$f$ não confunde nada": é o teorema da volta, da outra aula. Se o leitor só quer saber quantos quartos a pousada tem, quase qualquer mudança serve.

**A mudança que perde informação pode ser segura para um leitor e fatal para outro.** Então "essa mudança é compatível?" é uma pergunta incompleta. Falta dizer para quem.

## Um teste de compatibilidade que cabe em uma consulta
A condição do teorema se verifica agrupando. Junte os conteúdos antigos que caem no mesmo conteúdo novo e conte quantas respostas diferentes o leitor tinha. Se aparecer mais de uma, a visão dele não existe.

No exemplo, alguém propõe trocar as quatro situações do quarto por um campo só, `vendavel`, verdadeiro ou falso.

```sql rodar
with antes(estado) as (
  values ('livre'), ('sujo'), ('ocupado'), ('em obra')
), novo as (
  select estado, estado = 'livre' as vendavel from antes
), perguntas as (
  select vendavel, 'reservas: posso vender?' as leitor,
    (estado = 'livre')::text as resposta from novo
  union all
  select vendavel, 'limpeza: preciso limpar?',
    (estado = 'sujo')::text from novo
), confusao as (
  select leitor, vendavel, count(distinct resposta) as respostas
  from perguntas group by leitor, vendavel
)
select leitor, max(respostas) as respostas_por_conteudo_novo,
  max(respostas) = 1 as visao_possivel
from confusao group by leitor order by leitor desc;
```

Reservas passa: com `vendavel`, a resposta dela é única. Limpeza não passa. "Sujo" e "em obra" viraram a mesma coisa, e uma pede faxina e a outra não. Ninguém precisou de reunião para descobrir isso. Precisou da lista de perguntas de cada leitor, que é o que o registro de acessos entrega.

```svg alt="Quatro situações antigas à esquerda levam a dois valores novos à direita. Livre leva a sim; sujo, ocupado e em obra levam a não. A pergunta de reservas continua com resposta única; a da limpeza se perde, porque sujo se misturou com os outros" legenda="Siga as setas. As três de baixo chegam ao mesmo lugar. Quem só pergunta se pode vender não nota. Quem pergunta se precisa limpar perdeu a resposta."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="74" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">antes</text><text x="312" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">vendavel</text><rect x="14" y="38" width="120" height="38" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="74" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">livre</text><path d="M136 57L240 60" stroke="#34d399" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M136 57L240 60"/></circle><rect x="14" y="88" width="120" height="38" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="74" y="113" font-size="15" text-anchor="middle" fill="#e6edf3">sujo</text><path d="M136 107L240 160" stroke="#fb8b8b" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6999999999999997s" repeatCount="indefinite" path="M136 107L240 160"/></circle><rect x="14" y="138" width="120" height="38" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="74" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">ocupado</text><path d="M136 157L240 160" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="3.0s" repeatCount="indefinite" path="M136 157L240 160"/></circle><rect x="14" y="188" width="120" height="38" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="74" y="213" font-size="15" text-anchor="middle" fill="#e6edf3">em obra</text><path d="M136 207L240 160" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="3.3s" repeatCount="indefinite" path="M136 207L240 160"/></circle><rect x="246" y="38" width="132" height="44" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="312" y="66" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">sim</text><rect x="246" y="138" width="132" height="44" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="312" y="166" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">não</text><text x="312" y="206" font-size="15" text-anchor="middle" fill="#fb8b8b">qual era sujo?</text></svg>
```

O teste acima usa uma lista completa de situações. Com dados de verdade, ele só enxerga o que existe na tabela hoje. **Ele prova que uma visão não existe; não prova que existe para sempre.** Uma combinação que ninguém gravou ainda pode quebrar a regra amanhã.

E dá para escrever um programa que decida isso no geral, para qualquer conjunto de visões e qualquer pergunta? Não. Tomasz Gogacz e Jerzy Marcinkowski provaram que é indecidível, já para as consultas mais simples, as que só juntam e filtram por igualdade: dado um conjunto de visões e uma pergunta, nenhum algoritmo responde sempre se as visões determinam a resposta em todo banco finito [@gogacz2016, p. 1]. O problema tinha sido posto trinta anos antes.

O resultado não atrapalha a sua terça-feira. Casos particulares são decidíveis, e o seu costuma ser um deles. Ele serve para desconfiar de uma ferramenta que prometa dizer "compatível" para qualquer mudança e para defender o hábito de guardar as perguntas de cada leitor como testes que rodam a cada versão.

## Gravar pela visão é outro assunto
A visão resolveu a leitura. A tentação seguinte é deixar todo mundo gravar por ela também. Veja o que a visão `quartos` sabe sobre a tabela que está atrás.

```sql rodar
with base as (
  select ocupado, limpo,
    case when limpo and not ocupado then 'livre'
         else 'ocupado' end as situacao
  from (values (true), (false)) a(ocupado)
  cross join (values (true), (false)) b(limpo)
)
select situacao, count(*) as estados_possiveis,
  string_agg(
    (case when ocupado then 'com hóspede' else 'vago' end)
    || ' e ' || (case when limpo then 'limpo' else 'sujo' end),
    '; ' order by ocupado, limpo) as quais
from base group by situacao order by situacao;
```

Alguém manda gravar `ocupado` no quarto 11 pela visão antiga. Qual dos três estados o banco deve guardar? O comando não diz. E `livre`, que tem um estado só, é pior: se o quarto 14 tem hóspede e está sujo, gravar `livre` só fica verdadeiro se o banco registrar que o hóspede saiu. A limpeza queria dizer "terminei a faxina" e acabaria despejando alguém no sistema.

É o defeito da parte "Quebre de propósito", de volta por outra porta. A leitura vai do detalhado para o resumido, e isso é uma função. A gravação teria de ir do resumido para o detalhado, e há mais de um caminho.

O PostgreSQL é prudente: só aceita gravação automática em visão simples, sobre uma tabela, sem junção, agrupamento nem conta, e uma coluna calculada fica só para leitura [@pgview]. Para as outras, alguém precisa escrever à mão o que cada gravação significa. A linguagem do grupo de Dresden, que a aula [aula:reversivel] apresenta, vai mais longe e gera os dois sentidos. No exemplo dos autores, evoluir o esquema à mão pediu 359 linhas de SQL, contra 3 na linguagem deles [@herrmann2017, p. 9 e 10]. O preço é aceitar as operações que ela conhece, e estamos falando de um protótipo de pesquisa.

**A regra que sobra é assimétrica.** Leia por visão. Grave por um comando do dono, com o nome do que aconteceu: `faxina_terminou(12)`, e não `situacao = 'livre'`. O verbo carrega a intenção que a coluna perdeu.

## Dono, na prática, é permissão
"A tabela é de reservas" escrito em um documento é uma opinião. A versão que funciona sozinha está no banco. O trecho é para leitura, em PostgreSQL.

```sql
create schema reservas authorization dono_reservas;
alter table public.quartos set schema reservas;

create view reservas.quartos_v1 as
  select numero, situacao, diaria from reservas.quartos;

grant usage on schema reservas to cobranca, relatorios;
grant select on reservas.quartos_v1 to cobranca, relatorios;
revoke all on reservas.quartos from cobranca, relatorios;
```

Por padrão, quem lê a visão não precisa de permissão na tabela: vale a do dono da visão [@pgview]. É isso que permite fechar a tabela e manter o leitor atendido. Um esquema funciona como uma pasta, e quem não é dono só entra se receber permissão de uso [@pgschemas].

O `_v1` no nome não é enfeite. `create or replace view` aceita acrescentar colunas no fim e recusa mudar nome, ordem ou tipo das que existem [@pgview]. O próprio banco já trata a visão como um contrato que só cresce. Para mudar de verdade, publique `quartos_v2` ao lado, avise, espere o uso da primeira chegar a zero e então remova. O passo a passo dessa troca, com duas versões no ar, é a aula [aula:expandir].

Um cuidado: mover a tabela de esquema quebra quem a chama por `public.quartos`. Faça a mudança do lugar **depois** que a medição mostrar todos os leitores na visão. Ou deixe no lugar antigo uma visão com o nome antigo, como no primeiro exemplo desta parte.

## Quem vira dono de uma coluna que duas áreas gravam
O `alter table` acima leva um segundo. Antes dele, alguém precisa decidir **quem** é `dono_reservas`. Quando há dois candidatos, a permissão vira uma decisão sobre pessoas. O caso é composto e fictício, com números inventados.

Uma fábrica de móveis sob medida guarda os pedidos em uma tabela. Este é o histórico de uma linha, a do armário do pedido 1.187:

| Quem gravou em `entrega` | Valor | O que queria dizer |
|---|---|---|
| Dia 3, Comercial | dia 30 | "foi o que prometi à cliente" |
| Dia 9, Produção | dia 41 | "é o que a fila permite" |
| Dia 10, Comercial | dia 30 | "a cliente ligou, e o combinado é 30" |
| Dia 16, Produção | dia 41 | "a madeira só chega no dia 35" |

A coluna guardava duas informações verdadeiras, uma apagando a outra. Em trinta dias foram 312 gravações, 118 do Comercial e 194 da Produção. Kenji, que cuida do banco, propôs o que esta aula ensina: um dono. E os dois quiseram ser.

Evandro, do Comercial, argumenta que a data é uma promessa, e quem promete é ele. Marli, da Produção, argumenta que a data é um cálculo, e quem conhece a fila é ela. Cada um já teve de explicar a uma cliente uma data que o outro tinha escrito. Nenhum dos dois inventou o problema.

### A separação mostra o que a coluna escondia
Kenji troca a disputa por duas colunas: `prometida`, gravada só pelo Comercial, e `prevista`, gravada só pela Produção. Na véspera de publicar, ele compara as duas. Dos 240 pedidos abertos, 38 têm promessa anterior à previsão, 16% do total. O atraso sempre existiu. Enquanto havia uma coluna, ele aparecia por alguns dias e sumia na gravação seguinte.

A tela nova iria para o painel de Ivete, dona da fábrica. Evandro pede a Kenji que espere. "Isso vai parecer que eu minto para cliente." Marli quer publicar já. "Faz dois anos que eu aviso."

Os dois pedidos são razoáveis. Publicar na hora protege as 38 clientes e põe uma pessoa no banco dos réus por um defeito que era da tabela. Esperar dá a Evandro a chance de arrumar o que é dele e faz de Kenji alguém que sabe de um atraso e não conta. Ele escolhe um meio, e o diz aos três na mesma mensagem: Ivete fica sabendo hoje que há 38 casos e que a lista completa sai em quatro semanas; até lá, Evandro e Marli passam pedido por pedido, juntos, às terças.

No fim do prazo, 11 pedidos couberam na data com uma troca na fila. Treze clientes foram avisadas e aceitaram outra. E **14 atrasaram sem aviso**, porque a vez deles na conversa chegou tarde. Esse foi o preço da espera, e quem pagou não estava na mensagem.

### O que a pesquisa diz sobre defender o que se sente seu
Graham Brown, Craig Crossley e Sandra Robinson perguntaram a pessoas sobre algo do trabalho que sentiam como seu e, em separado, ouviram um colega de cada uma. Onde o ambiente era de confiança, sentir-se dono vinha com **menos** defesa de território. E, nesse mesmo ambiente, quem defendia assim mesmo era visto como alguém que contribui menos para o time [@brown2013]. Lemos o resumo. É um questionário, com pessoas e objetos de trabalho variados, e não tabelas.

O achado corta para os dois lados. Ele sugere cuidar da confiança antes de distribuir donos. E avisa que o rótulo de "territorial" pesa sobre a pessoa, às vezes injustamente. Evandro defendia a coluna. Defendia também uma cliente que tinha recebido uma data.

**Um degrau acima.** Uma principal não pergunta "de quem é a tabela?". Pergunta quantos sentidos a coluna carrega e o que ficará visível no dia em que eles se separarem, e conversa com quem vai aparecer. Ivete tem uma conta mais incômoda. Ela paga o Comercial por pedido fechado e cobra da Produção o prazo cumprido. Ninguém na fábrica respondia pela distância entre os dois números, e a coluna em disputa era o único lugar em que eles se encontravam.

::: exercicio Escreva o aviso antes da tela
Você separou uma coluna em duas, e a diferença entre elas expõe uma área. A tela sai em uma semana. Escreva a mensagem para as duas áreas e para quem as dirige, em até oito frases.
:::
::: solucao
Uma versão: "A coluna `entrega` guardava duas coisas: a data prometida e a prevista. Separadas, elas mostram 38 pedidos, de 240, com promessa antes da previsão. A diferença já existia, e a tabela a apagava a cada gravação. Peço que Evandro e Marli comecem amanhã pelos pedidos que vencem nesta semana. As clientes desses pedidos serão avisadas pelo Comercial até sexta. A lista inteira entra no painel no dia 20, com o que foi resolvido ao lado. Não sei ainda por que as promessas saem curtas. Se alguém souber, quero ouvir antes do dia 20."

**Correção, de 0 a 5.** Conta a todos a mesma coisa, no mesmo dia (1). Atribui o defeito ao que a tabela permitia, sem esconder o efeito (1). Põe primeiro quem está de fora e pode ser prejudicado agora (2). Dá data para a publicação completa e diz o que não sabe (1). Mensagem que só chega a uma das áreas perde o primeiro ponto.
:::

## O contrato tem mais do que colunas
Publicar a visão responde "quais campos". Os leitores dependem de outras coisas, e nenhuma aparece no `create view`. Escreva-as em uma página, ao lado da visão. Esta é a da Maré Mansa.

| Cláusula | O que está escrito para `quartos_v1` |
|---|---|
| Dono | Equipe de reservas; quem responde e em quanto tempo |
| Uma linha é | Um quarto existente. Quarto em obra **aparece**, como `ocupado` |
| Sentido | `livre` quer dizer "pode ser vendido agora", e não "está limpo" |
| Vazio | `diaria` nunca vem vazia |
| Frescor | Leitura do momento. Na versão 2, até 5 minutos de atraso |
| Ordem | Nenhuma prometida |
| Carga | Até 50 leituras por segundo por sistema |
| Mudança | Coluna nova pode surgir sem aviso. O resto, com 60 dias |
| Fim | 30/9, ou quando o uso ficar em zero por 35 dias |

A segunda linha evita o defeito mais comum. Se um dia o dono passar a esconder os quartos em obra, nenhuma coluna muda, nenhum teste de estrutura acusa, e o relatório de ocupação sobe sozinho. A linha "coluna nova pode surgir" tem uma consequência para quem lê: `select *` deixa de ser aceitável.

O teorema cobre essa página também. A "pergunta" $q$ do leitor inclui quantas linhas vêm e o que cada valor quer dizer. Quando o contrato não diz, cada leitor supõe, e o conjunto de suposições vira o contrato de verdade.

## Visão, cópia ou serviço: três portas para o mesmo dado
A visão é a primeira porta porque é a mais barata. Ela não serve para todo leitor. A diferença entre as três está em **quando** é o dado que chega.

Helland resume a mudança com uma imagem da física. Dentro da transação existe um "agora". Fora dela, o que chega é passado, porque ninguém está segurando a linha enquanto você lê a mensagem [@helland2005, p. 3]. Um extrato do mês é estável, e quer dizer a mesma coisa hoje e daqui a um ano. Qualquer coisa chamada "atual" não é [@helland2005, p. 5].

| Porta | O leitor recebe | Continua preso a | Boa para |
|---|---|---|---|
| Visão | O agora, na transação dele | Mesmo servidor, mesma hora de manutenção | Junção com dados próprios, etapa de saída |
| Cópia | O passado, com hora marcada | O formato publicado | Relatório, busca, trabalho com o dono fora do ar |
| Serviço | Uma resposta a uma pergunta | O dono estar no ar | Decisão que precisa valer agora |

A cobrança quer a diária para calcular a conta. A diária de **quando**? A de hoje, se o preço mudou no meio da estadia, dá a conta errada. Ela precisa do valor combinado na reserva, que é um fato com data. Aqui a visão do momento era a porta errada desde o começo, e ninguém percebeu porque o preço muda duas vezes por ano.

Faça essa pergunta a cada leitor da lista: "de quando é o dado que você precisa?". A resposta escolhe a porta. A cópia por evento está em [aula:eventos], e a gravação do aviso junto com a mudança, em [aula:outbox].

## Muitos vetos e nenhum responsável
Volte aos pares da parte anterior. Além de ser mais conversa, há um efeito de prazo. Suponha que cada equipe vizinha consiga aceitar a mudança dentro do mês com chance $p$, uma sem depender da outra. A mudança só sai no mês se **todas** aceitarem, e a chance é $p^{k-1}$. Com $p = 0{,}8$, que parece gente disposta, uma vizinha dá 80%; três dão 51%; sete dão 21%.

A economia tem nome para isso. Em um recurso comum, muitos podem **usar** e ninguém pode impedir; o risco é usar demais. No caso simétrico, muitos podem **impedir**, e o recurso fica parado. James Buchanan e Yong Yoon mostraram que as duas situações são simétricas em vários aspectos e apontaram a segunda como fonte de desperdício em burocracias [@buchanan2000, resumo].

O banco sem dono consegue as duas coisas ao mesmo tempo, e esta leitura é da aula. Para **ler**, a porta está aberta e o uso cresce sem limite. Para **mudar**, cada leitor tem um veto que não sabe que tem. Por isso o esquema parece estável.

Dar um dono não elimina o veto dos leitores. Ele o transforma em prazo: 60 dias para a versão nova, com a antiga ainda no ar. A mudança passa a depender do calendário, e não da equipe mais ocupada.

## O acoplamento que só aparece com o programa rodando
Até aqui, falamos de mudar. Existe a outra metade: um sistema atrapalha o outro sem que ninguém mude nada. Aqui, a cobrança grava em `contas` e demora a terminar. Reservas quer gravar em `quartos`, que é **outra tabela**.

```python rodar
import sqlite3
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as pasta:
    arquivo = Path(pasta) / "pousada.db"

    def abrir():
        return sqlite3.connect(arquivo, timeout=0, isolation_level=None)

    cobranca, reservas = abrir(), abrir()
    reservas.execute("create table quartos (numero, situacao)")
    reservas.execute("create table contas (id, valor)")

    cobranca.execute("begin immediate")
    cobranca.execute("insert into contas values (1, 90)")
    lidos = reservas.execute("select count(*) from quartos")
    print("reservas lê quartos:", lidos.fetchone()[0], "linhas")
    try:
        reservas.execute("insert into quartos values (12, 'x')")
    except sqlite3.OperationalError as erro:
        print("reservas grava em quartos:", erro)

    cobranca.execute("commit")
    reservas.execute("insert into quartos values (12, 'x')")
    print("depois que a cobrança termina: gravou")
    cobranca.close()
    reservas.close()
```

A leitura passou, e a gravação não. O SQLite tranca o arquivo inteiro para quem grava, então duas tabelas sem nenhuma relação ficam presas uma à outra. É um caso extremo, e por isso didático: o recurso dividido não aparece em nenhum dos dois comandos.

Servidores trancam linhas e tabelas, com muito mais fineza, e o efeito volta em outros pontos. No PostgreSQL, uma leitura comum pega a trava mais leve, que só conflita com a mais pesada. A mais pesada é a que muitas formas de `alter table` pedem [@pglock; @pgalter]. Enquanto um relatório de quarenta minutos lê `quartos`, a mudança de coluna espera. Sem limite configurado, espera por tempo indefinido [@pglock].

Daí sai uma prática que vale para qualquer banco dividido: a mudança de estrutura leva prazo curto para conseguir a trava, com `lock_timeout`, e desiste se não conseguir [@pgclient]. Tentar de novo de madrugada é melhor do que parar os quatro sistemas às dez da manhã.

Willie Silva mediu o tamanho desse problema em um sistema de contabilidade brasileiro. Em 72 meses, houve mudança de esquema em 64, e em 63 deles havia ao menos uma operação capaz de bloquear o acesso aos dados [@silva2023esquema, p. 35 e 36]. A pesquisa recente procura tirar esse custo do caminho. Um grupo da Universidade Simon Fraser e da Tencent tratou a mudança de esquema como uma gravação comum que atinge a tabela inteira. Em um protótipo em memória, o serviço ficou no ar, com perda que muitas vezes não passou de 10% nas outras operações, mesmo em mudanças que copiam os dados [@hu2022, p. 1 e 2]. Mesmo que isso chegue aos bancos comuns, resolve a **espera**. A conversa entre as equipes continua necessária.

## Separar o banco não faz o sistema falhar menos
O argumento mais repetido a favor da separação é a falha isolada. Faça a conta antes de usá-lo.

Suponha que um servidor de banco fique no ar 99,9% do tempo, e que falhas de servidores diferentes sejam independentes. Com um servidor para os quatro sistemas, a rede para inteira cerca de 8,8 horas por ano. Com quatro servidores, cada sistema para as mesmas 8,8 horas, em dias diferentes.

Some por sistema: 35 horas nos dois casos. **A quantidade de falha é a mesma. Muda a forma**: quatro sistemas parados uma vez, ou um de cada vez, com quatro vezes mais chamados de madrugada.

Agora a parte que costuma ser esquecida. Se vender um quarto exige que os quatro respondam na hora, a venda só funciona quando todos estão no ar, e $0{,}999^4 \approx 99{,}6\%$. São 35 horas por ano sem vender, contra 8,8 antes. A separação **piorou** a jornada.

O ganho existe com uma condição: cada sistema precisa conseguir trabalhar sem os outros por algum tempo, com uma cópia, uma fila ou um resultado parcial. Quem separa o banco e mantém a chamada direta pagou o preço inteiro e levou a parte ruim. A hipótese de independência também é otimista, porque os quatro servidores costumam dividir rede, fornecedor e a pessoa que aplica a atualização.

Neal Ford e colegas listam a tolerância a falhas entre os motivos para separar, e a definem como parte do sistema seguir de pé enquanto outra cai [@fordhardparts2021, p. 143-144]. A conta acima não os desmente. Ela mostra o que a definição deixa para você: descobrir se a parte que ficou de pé ainda consegue vender um quarto.

## Três saídas, uma conta
Quanto custa ficar, arrumar ou separar? O modelo abaixo é pequeno de propósito, e os números são inventados para a aula. São três equipes. Cada mudança na tabela consome 10 horas de conversa por equipe vizinha. Com dono e visão, só uma em cada quatro mudanças atravessa o contrato. Arrumar custa 60 horas e mais 20 por ano. Separar custa 400 horas e mais 150 por ano. O trabalho inicial é diluído em quatro anos.

```python rodar
def ano(mudancas, equipes=3, horas=10, contrato=0.25):
    conversa = mudancas * (equipes - 1) * horas
    return {
        "como está": conversa,
        "dono e visão": 60 / 4 + 20 + contrato * conversa,
        "banco próprio": 400 / 4 + 150 + contrato * conversa,
    }


for mudancas in [1, 2, 6, 12, 24]:
    custos = ano(mudancas)
    melhor = min(custos, key=custos.get)
    print(f"{mudancas:2} mudanças:", *(f"{h:4.0f} h" for h in custos.values()), melhor)
```

Com até duas mudanças por ano, deixar como está ganha. A partir daí, dono e visão. O ponto de virada sai da conta: ficar custa $20m$ e arrumar custa $35 + 5m$, para $m$ mudanças por ano, então a troca compensa quando $m > 35/15 \approx 2{,}3$.

E o banco próprio? Ele **nunca** ganha nesta tabela, e isso não depende dos valores que inventei, desde que custe mais do que a visão. O motivo está na fórmula. Um serviço também tem contrato, e a fração de mudanças que o atravessa é a mesma. Quem compra a separação física para reduzir conversa está pagando pelo que a visão já deu.

O que a separação compra é outra coisa: a trava e a consulta longa do vizinho deixam de incomodar, cada um escala e escolhe tecnologia por conta própria, e a permissão fica impossível de burlar. Se nenhuma dessas três é o seu problema, a sua saída termina antes do servidor novo.

Escalar costuma esbarrar primeiro em um número pouco lembrado, o de conexões. Quatro sistemas, com três cópias cada e dez conexões por cópia, pedem 120. Se o banco aceita 100, alguém espera; dobre as cópias em um feriado e são 240. Ford e colegas tratam isso como motivo próprio para separar e, antes disso, sugerem dar uma cota a cada sistema. Avisam também que a cota calculada por cópia perde o sentido quando as cópias se multiplicam. O sinal a vigiar é o tempo de espera por conexão [@fordhardparts2021, p. 138-143]. Os números deste parágrafo são inventados.

# quebre
## Um tribunal de contas que tirou as visões depois de tê-las criado
O caso brasileiro mais completo que encontramos está em um trabalho de especialização da UFRN, de 2019. Joir Ramalho descreve a reforma dos bancos do Tribunal de Contas do Estado do Rio Grande do Norte.

O ponto de partida era um banco único com todos os sistemas. Qualquer alteração de uma equipe em um módulo podia atingir outros [@ramalho2019, p. 16]. Havia três ambientes para todo o desenvolvimento, e problemas surgiam quando uma equipe alterava objetos ou dados que as outras também usavam [@ramalho2019, p. 45].

A primeira etapa deu um banco a cada projeto novo e juntou o que era de todos em um banco comum. As aplicações liam o comum por visões, com permissão só de leitura, e cada visão devolvia os campos necessários e escondia os reservados [@ramalho2019, p. 25, 26 e 43]. É o desenho desta aula.

E o autor conta o que o desenho custou. As visões criaram um acoplamento entre cada banco de aplicação e o comum, e obrigavam todos a morar na mesma instância, ou a usar uma ligação entre servidores [@ramalho2019, p. 43]. Essa ligação, para consultas grandes, mostrou-se inviável [@ramalho2019, p. 44]. Na quarta etapa, os projetos novos passaram a usar APIs. Os que já funcionavam continuaram nas visões até que alguém os ajustasse [@ramalho2019, p. 46].

Três lições, na leitura da aula:

- **A visão foi uma etapa, e funcionou como etapa.** Ela deu controle de acesso no primeiro dia. Quando virou obstáculo, a equipe já sabia quem lia o quê.
- **A visão amarra o lugar.** O leitor deixa de depender da forma da tabela e continua dependendo de onde ela está. Quem planeja separar servidores precisa de outra porta.
- **O provisório ficou.** O texto não traz prazo para os sistemas que permaneceram nas visões. Pode haver um; o trabalho não o registra.

::: limite O que este caso não mostra
É o relato de quem participou da reforma. Não há medida de antes e depois: número de incidentes, tempo de mudança ou acessos diretos restantes. O sistema antigo continuava no ar quando o texto terminou [@ramalho2019, p. 50].
:::

## Um banco com 198 tabelas e a tabela que não valia a pena tirar
Alessandra Levcovitz, Ricardo Terra e Marco Tulio Valente, da UFMG e da UFLA, analisaram um sistema grande de um banco brasileiro que o artigo não nomeia: 750 mil linhas em C, 198 tabelas e cerca de 2 milhões de transações por dia [@levcovitz2016, p. 5].

O método deles começa pelas tabelas. Cada uma vai para um subsistema, isto é, uma área do negócio. Depois, um grafo liga telas, funções e tabelas. Uma operação que precisa gravar em tabelas de dois subsistemas na mesma transação é descartada como candidata a sair [@levcovitz2016, p. 3 e 4].

Dois resultados interessam aqui. Algumas tabelas apareceram em mais de um subsistema, e os subsistemas donos delas foram deixados de lado, porque o método supõe um só responsável por tabela [@levcovitz2016, p. 5 e 7]. E o subsistema de clientes, com **uma tabela só**, foi reprovado: mais de 50 funções teriam de ser partidas e mais de 50 passagens criadas. O esforço provavelmente passaria do ganho [@levcovitz2016, p. 7].

Guarde a segunda. A tabela mais citada em toda reunião, a de clientes, foi a que a análise mandou deixar. Na pousada, ela se chama `hospedes` e tem 10 pontos na conta da parte "Agora você".

O trabalho recomenda tirar quatro dos cinco subsistemas avaliados. Ele não acompanhou a saída, que ficou como estudo futuro [@levcovitz2016, p. 7 e 8].

## Duas tabelas mudaram e sete em cada dez consultas foram atingidas
Quanto estrago cabe em uma mudança pequena? A evolução do banco da Wikipédia dá uma medida. Em uma das versões do esquema, a mudança tocou **2 das 24 tabelas**. Mais de 70% dos formatos de consulta foram atingidos e precisaram de manutenção [@curino2008, p. 764].

Contar tabelas, portanto, engana. O peso está em quantas perguntas passam por elas. Pela mesma razão, a conta de pontos da primeira passada usa sistemas e não colunas.

O mesmo artigo testou o quanto dá para salvar com reescrita automática e visões. Foram 66 formatos de consulta, feitos para uma versão antiga e levados às versões seguintes. Sem mudança, só 16% funcionariam. Com a ferramenta, 74% no pior caso. Reescritos por uma pessoa, 84% [@curino2008, p. 770]. O resto, que nem a pessoa salvou, lembra o teorema da parte anterior: quando a informação sumiu, não há visão que a traga de volta.

## Achar quem depende: o que a leitura do código pega e perde
Procurar no código é o caminho mais usado. Maule construiu um analisador que lê o programa, descobre as consultas possíveis e diz quais uma mudança atinge. Ele testou em um sistema comercial com 127 mil linhas e até 101 tabelas, comparando com as mudanças que a equipe tinha feito de verdade. Não deixou passar nenhuma delas, e o maior número de alertas em uma mudança foi 25 [@maule2009, p. 109 a 112].

O autor é o primeiro a pôr freio no resultado. A análise não é segura no sentido matemático: pode deixar consultas de fora [@maule2009, p. 107]. O estudo cobre um sistema. E ele analisa **um** programa, com o código à mão. No banco compartilhado, o leitor perigoso é o que está em outro repositório, em uma planilha ou em uma ferramenta de relatório.

| Onde procurar | Pega | Perde |
|---|---|---|
| Código dos sistemas | O que ainda não rodou, como o fechamento anual | Planilha, relatório, script de alguém |
| Registro do banco | Tudo o que rodou na janela, venha de onde vier | O que não rodou na janela |
| Permissões | Quem poderia usar | Se usa, e para quê |
| Perguntar às pessoas | O motivo, e o plano para o mês que vem | O que elas esqueceram ou não sabem |

As quatro linhas erram em lugares diferentes. Um acesso confirmado por duas delas é sólido. Um acesso que só aparece em uma é a sua lista de perguntas da semana.

## O esquema que ninguém tem coragem de limpar
O OSCAR é um prontuário eletrônico aberto, usado em centenas de clínicas no Canadá. Pesquisadores da Bélgica e do Canadá reconstruíram dez anos do banco dele. De 88 tabelas passou a 445. Na versão que analisaram não havia relação declarada entre tabelas nem documentação do esquema [@cleve2015, p. 114 e 116].

Ao tentar exportar dados de vacinação, encontraram duas estruturas que pareciam tratar do mesmo assunto. A história mostrou que uma tinha substituído a outra, mantida por causa de dados antigos [@cleve2015, p. 114]. Tabelas quase nunca eram removidas, porque quem desenvolvia relutava em mexer no que outros poderiam usar [@cleve2015, p. 117].

Esse é o destino do banco sem dono quando ninguém erra. Ele não explode. Ele **engorda**, e cada pessoa nova leva mais tempo para saber qual das duas tabelas de vacina vale. Em saúde, essa dúvida encosta em gente.

## Quando o banco compartilhado é a escolha certa
As últimas páginas mostraram o custo. O outro lado também tem conta, e ela aparece quando se separa cedo demais.

O estudo com aplicações abertas de microsserviços encontrou o que acontece com as regras que o banco garantia. Um produto é removido em um serviço, e o carrinho em outro continua apontando para ele. As ligações entre tabelas existem na cabeça de quem programou, e nada as confere [@laigner2021, p. 7 e 8 da versão do arXiv]. No banco único, uma linha de `foreign key` fazia esse trabalho, sem código na aplicação.

Fique com o banco compartilhado, sem culpa, quando a maior parte destas frases for verdadeira:

1. **Uma equipe cuida de tudo**, ou as equipes publicam juntas de qualquer jeito.
2. **Há uma regra que precisa valer no mesmo instante** em duas tabelas, e desfazer depois custa caro para alguém. As saídas para quando ela atravessa serviços estão em [aula:saga].
3. **O esquema muda pouco**, e você perguntou se é estabilidade ou medo.
4. **A carga de um não atrapalha o outro**, medida, e não suposta.
5. **A organização não tem quem opere mais bancos.** Cópia de segurança que ninguém testou em quatro servidores é pior do que em um.
6. **É uma travessia com data.** O banco comum segura o presente enquanto a fronteira nova se forma.

A Shopify é um exemplo público do meio do caminho. Com mais de mil pessoas tendo trabalhado no mesmo código, a empresa recusou a troca por microsserviços. Preferiu separar por domínio dentro do mesmo programa: cada parte com uma porta pública e **posse exclusiva dos seus dados**. Uma ferramenta interna acompanhava o quanto cada parte ainda furava a fronteira [@shopify2019]. O relato é da própria empresa, de 2019, escrito com o trabalho em andamento, e diz que a equipe não conseguiu terminar sozinha, por depender de especialistas de cada área.

## O que se perde no caminho, medido
Se a decisão for separar, a chave estrangeira entre `contas` e `quartos` deixa de existir no dia da mudança. Alguém remove o quarto 13, que virou depósito. O banco antigo teria recusado. Os dois bancos novos aceitam.

```sql rodar
create table quartos (numero integer);
insert into quartos values (11), (12), (14);
create table contas (id integer, quarto integer, valor integer);
insert into contas values
  (1, 11, 180), (2, 12, 90), (3, 13, 240), (4, 13, 120),
  (5, null, 60);
select case
    when c.quarto is null then 'sem quarto informado'
    when q.numero is null then 'aponta para quarto que sumiu'
    else 'certa' end as situacao,
  count(*) as contas, sum(c.valor) as valor
from contas c left join quartos q on q.numero = c.quarto
group by 1 order by contas desc, situacao;
```

Duas contas apontam para um quarto que sumiu, e uma nunca teve quarto. São casos diferentes. As duas primeiras nasceram da separação. A última já existia, e a chave estrangeira **não** a pegava, porque campo vazio passa por ela.

Rode esta consulta antes de separar, para conhecer o ponto de partida, e todo dia depois. O valor em dinheiro na última coluna decide a urgência melhor do que a contagem. O hábito de conferir os dois lados todo dia é a aula [aula:reconciliar].

Repare também na correção de verdade. O dono de quartos não deveria **apagar** um quarto que já teve hóspede. Deveria marcá-lo como fora de uso. Muitas chaves estrangeiras escondiam uma decisão de negócio que ninguém tinha tomado.

## Cinco saídas que não saem
**A visão eterna.** A `quartos_v1` foi criada para três meses e faz quatro anos. Visão sem data de fim é a tabela antiga com outro nome. Conserto: a data entra no comentário da própria visão, e o uso dela no mesmo gráfico dos acessos diretos.

**O número que cai por engano.** Os acessos diretos foram de 40 para 3. Alguém descobriu que as equipes passaram a usar a conta do sistema dono, que não era contada. Toda medida que vira meta recebe esse tipo de visita. Conserto: conte também **quantas conexões por conta** e desconfie da conta do dono crescendo.

**Dois donos por um tempo.** O sistema novo grava no banco dele, o antigo continua gravando no comum, e um processo copia nos dois sentidos. Em caso de diferença, ninguém sabe quem está certo. As aulas [aula:fonteverdade] e [aula:bidirecional] existem por isso.

**A API que é uma tabela disfarçada.** O serviço novo oferece `GET /quartos?situacao=livre` com todas as colunas. O servidor é outro, e o contrato é o mesmo de antes, com rede no meio. O leitor precisa de "posso vender o quarto 12 hoje?", que é outra pergunta.

**A separação sem o relatório.** Reservas saiu para o banco dela, e o relatório mensal perdeu a junção entre `quartos` e `contas`. A equipe de relatórios, a menor de todas, passou a montar aquilo à mão. O custo não desapareceu. Mudou de mesa.

## Quem paga a conta que ninguém vê
Releia a última saída. Nas reuniões sobre o banco compartilhado, falam as equipes que desenvolvem sistemas. Quem **só lê** costuma ficar de fora: a pessoa do financeiro com uma consulta salva, a de atendimento com uma planilha ligada ao banco. O registro de acessos dá um lugar a elas na lista. Chame-as antes de publicar a data.

O dono de uma tabela ganha poder, e vale dizer isso em voz alta. Ele pode atrasar um pedido, exigir formulário, cobrar pela atenção. Um bom acordo traz a obrigação junto: prazo de resposta, aviso mínimo antes de mudar e o caminho para quem discorda.

Há também quem nunca esteve na reunião nem na planilha: a hóspede. A limpeza lia `hospedes`, a tabela onde está o documento dela. A lei brasileira de proteção de dados manda limitar o tratamento **ao mínimo necessário** para a finalidade [@lgpd, art. 6º, III]. Uma conta que enxerga a tabela inteira porque precisava do primeiro nome tem um problema de projeto. Se ele é também um problema jurídico, quem responde é a pessoa encarregada de dados da empresa, e não esta aula. A visão com duas colunas resolve o de projeto na mesma tarde.

## O que não encontramos
Procuramos um estudo que comparasse empresas antes e depois de sair de um banco compartilhado, com medida de tempo de mudança ou de falhas. Não encontramos nesta busca, feita em português e inglês. O que existe são relatos de quem fez, análises de um sistema e pesquisas de opinião. A força do conselho "separe os bancos" vem de argumento e experiência. Trate-o assim.

# agora
## A ordem de saída tem um segundo critério
A conta de pontos do desafio põe as tabelas da mais tranquila para a mais difícil. Falta uma pergunta que ela não faz: **quais tabelas mudam na mesma transação?** Se a entrada do hóspede grava em `quartos` e em `hospedes` juntas, tirar uma delas parte a operação ao meio.

O registro de gravações mostra os grupos. Duas tabelas ficam ligadas quando uma mesma operação grava nas duas, e a ligação passa adiante. O programa faz a conta duas vezes: com todas as operações e, depois, só com as que acontecem ao menos duas vezes por mês. Os números são inventados.

```sql rodar
create table gravacoes (
  operacao text, tabela text, vezes integer);
insert into gravacoes values
  ('entrada do hóspede', 'quartos', 900),
  ('entrada do hóspede', 'hospedes', 900),
  ('pagamento', 'contas', 850), ('pagamento', 'recibos', 850),
  ('compra', 'produtos', 40), ('compra', 'fornecedores', 40),
  ('fechamento do mês', 'quartos', 1),
  ('fechamento do mês', 'contas', 1),
  ('nova tarifa', 'tarifas', 2);
with recursive cortes(minimo) as (values (1), (2)),
ligadas as (
  select minimo, a.tabela as de, b.tabela as para
  from cortes, gravacoes a join gravacoes b using (operacao)
  where a.vezes >= minimo
), alcance as (
  select minimo, de, para from ligadas
  union
  select a.minimo, a.de, l.para
  from alcance a join ligadas l
    on l.minimo = a.minimo and l.de = a.para
), grupos as (
  select minimo, de as tabela, min(para) as grupo
  from alcance group by minimo, de
)
select minimo as ao_menos_por_mes,
  string_agg(tabela, ' + ' order by tabela) as saem_juntas
from grupos group by minimo, grupo
order by minimo, saem_juntas;
```

Com todas as operações, quatro tabelas formam um bloco. Ao ignorar o que acontece uma vez por mês, o bloco se parte em dois: `hospedes + quartos` e `contas + recibos`. **Uma única operação mensal colava os dois.** O fechamento do mês pode virar um processo que lê os dois lados e acerta a diferença no dia seguinte. A entrada do hóspede, 900 vezes por mês, não pode.

Use os dois critérios juntos. Os pontos dizem por onde aprender. Os grupos dizem o que não separar.

## A ficha da saída, preenchida
Um plano de saída cabe em uma tabela com cinco colunas. Esta é a da Maré Mansa, com números inventados.

| Etapa | O que muda | Prova de que terminou | Volta | Data-limite |
|---|---|---|---|---|
| 1. Contas separadas | Cada sistema entra com a sua | Nenhuma conexão pela conta comum em 35 dias | Reativar a conta comum | 31/1 |
| 2. Dono e significado | `situacao` vira `ocupado` e `limpo`; reservas é dona | Nenhuma coluna disputada no registro | Visão com o nome antigo | 31/3 |
| 3. Leitura por visão | Cobrança e relatórios leem `quartos_v1` | Zero leituras diretas em `quartos` por 35 dias | Devolver a permissão | 30/6 |
| 4. Porta fechada | Permissão direta retirada | 13 meses sem pedido de devolução, ou o anual testado antes | Devolver a permissão | 31/7 |
| 5. Decidir se separa | Medir trava, carga e tecnologia | Uma decisão escrita, mesmo que seja ficar | Não se aplica | 30/9 |

Três detalhes sustentam a ficha. Cada etapa melhora a pousada mesmo que o plano pare nela. Cada prova é um número que o banco responde sozinho. E a quinta etapa é uma **decisão**, com a opção de ficar escrita antes. Plano de saída que só aceita um final costuma chegar a ele sem perguntar se ainda vale.

```svg alt="Acessos diretos à tabela quartos ao longo de seis meses: 40, 40, 31, 12, 3 e 0. A permissão é retirada depois que o número fica em zero" legenda="A altura é a quantidade de comandos diretos por dia, em números inventados. A linha tracejada marca quando a permissão sai. Ela vem depois do zero, e não antes."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M36 200H388" stroke="#94a3b8" stroke-width="2"/><rect x="44" y="56" width="34" height="144" fill="#6aaeff"/><text x="61" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">40</text><text x="61" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">jan</text><rect x="94" y="56" width="34" height="144" fill="#6aaeff"/><text x="111" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">40</text><text x="111" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">fev</text><rect x="144" y="88" width="34" height="112" fill="#6aaeff"/><text x="161" y="80" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">31</text><text x="161" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">mar</text><rect x="194" y="157" width="34" height="43" fill="#6aaeff"/><text x="211" y="149" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">12</text><text x="211" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">abr</text><rect x="244" y="189" width="34" height="11" fill="#6aaeff"/><text x="261" y="181" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><text x="261" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">mai</text><circle cx="311" cy="194" r="5" fill="#34d399"/><text x="311" y="180" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0</text><text x="311" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">jun</text><path d="M352 60V206" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="388" y="34" font-size="15" text-anchor="end" fill="#facc15">permissão</text><text x="388" y="52" font-size="15" text-anchor="end" fill="#facc15">retirada</text></svg>
```

Os 35 dias não são mágicos: cobrem um ciclo mensal com folga. O que é anual não cabe na espera, e por isso precisa ser **provocado**. Rode o relatório anual em um banco de teste, com a permissão já retirada, e veja quem reclama.

## A conversa que abre a saída
O registro mostra os sistemas. A saída depende de pessoas, e a primeira mensagem decide se elas ajudam. Compare duas versões.

*Versão que fecha portas:* "Identificamos acessos indevidos da sua equipe à tabela `quartos`. Favor regularizar até o dia 15."

*Versão que abre:* "Oi, Rita. Vimos que o relatório de ocupação usa a tabela `quartos`, pela visão `ocupacao`. Vamos dividir a coluna `situacao` em março e não queremos quebrar o seu relatório. Você pode nos dizer três coisas? Qual pergunta ele responde. De quando precisa ser o dado. O que acontece se ele atrasar um dia. Com isso, publicamos uma visão para você testar antes. Nada muda sem a sua resposta até 28/2."

A segunda traz o fato, o motivo e a data. Não acusa, porque não há do que: a permissão existia. E pede exatamente o que o teorema precisa, que é a pergunta do leitor.

O encontro com cada leitor cabe em 20 minutos, com quatro itens:

1. Mostre a linha do registro e pergunte se está certa. Às vezes o acesso é de alguém que já saiu.
2. Peça a pergunta em uma frase, e não a consulta. A consulta traz colunas que ninguém usa.
3. Pergunte o que ele **deixou de fazer** por causa do banco. É a informação que não está em registro nenhum.
4. Combine o teste e o nome de quem o roda.

Anote as respostas em texto que o outro lado possa corrigir. Daqui a um ano, essa lista vale mais do que o desenho da arquitetura.

## Exercícios
::: exercicio 1. Privada, consumida ou disputada?
Uma oficina tem três sistemas. A agenda grava em `servicos` e lê `pecas`. O estoque grava em `pecas`. O caixa lê `servicos` e grava em `servicos` a coluna `pago`. Classifique as duas tabelas e a coluna `pago`. Qual é a primeira conversa?
:::

::: solucao
`pecas` é consumida: só o estoque grava, e a agenda lê. `servicos` é disputada, porque agenda e caixa gravam nela. A coluna `pago`, sozinha, é privada do caixa, se a agenda nunca a grava.

A primeira conversa é sobre `pago`, e é curta: ela pode sair de `servicos` para uma tabela do caixa, e a agenda lê se precisar. Depois disso, `servicos` tem um dono só. Se a sua resposta foi "separar `servicos`", você escolheu a tarefa grande antes da pequena.
:::

::: exercicio 2. A janela de 45 dias
Um acesso trimestral, em intervalo fixo de 90 dias, tem que chance de aparecer em uma janela de 45 dias? E se você tiver visto zero acessos nesses 45 dias, qual o maior ritmo ao acaso ainda plausível, com 95% de confiança?
:::

::: solucao
A chance é $\min(1, 45/90) = 50\%$. É jogar uma moeda.

O maior ritmo plausível é $-\ln(0{,}05)/45 \approx 0{,}067$ por dia, ou um a cada 15 dias. Repare que as duas respostas usam modelos diferentes. A primeira supõe calendário; a segunda, acaso. O silêncio de 45 dias não desmente o acesso trimestral de calendário.
:::

::: exercicio 3. A visão existe?
O cadastro guarda `nome_completo`. A mudança proposta guarda `primeiro_nome` e `ultimo_nome`, e descarta o meio. Para cada leitor, diga se há visão possível: (a) crachá, que usa o primeiro nome; (b) contrato, que usa o nome completo; (c) lista em ordem de sobrenome.
:::

::: solucao
(a) Existe: dois nomes que viram o mesmo par têm o mesmo primeiro nome. (b) Não existe: "Ana Lima Reis" e "Ana Souza Reis" viram o mesmo par, e o contrato os distingue. (c) Depende da pergunta. Se a ordem usa só o último nome, existe. Se desempata pelo nome do meio, não.

O item (c) é o mais parecido com a vida. A pessoa responde "uso o sobrenome", e só o código diz qual é o desempate.
:::

::: exercicio 4. Prova: a mudança em dois passos
Seja $f: A \to B$ o primeiro passo e $g: B \to D$ o segundo. Mostre que, se um leitor $q$ sobrevive à mudança completa $g \circ f$, ele sobrevive a $f$. Mostre com um exemplo que o contrário falha. O que isso diz sobre planos em etapas?
:::

::: solucao
Suponha que $g(f(a)) = g(f(a'))$ implica $q(a) = q(a')$. Se $f(a) = f(a')$, então $g(f(a)) = g(f(a'))$, logo $q(a) = q(a')$. O leitor sobrevive a $f$.

O contrário falha: tome $f$ igual à identidade e $g$ constante. Todo leitor sobrevive a $f$, e só sobrevive a $g \circ f$ o leitor que sempre responde a mesma coisa.

Consequência: se você verificou o leitor contra o **estado final** do plano, os estados intermediários estão cobertos, desde que cada um leve ao seguinte por uma função. Se verificou só o primeiro passo, não sabe nada sobre o último. Teste contra o fim.
:::

::: exercicio 5. Vale separar para falhar menos?
Dois sistemas dividem um servidor que fica no ar 99,95% do tempo. A proposta é dar um servidor a cada um, com a mesma qualidade. A tela principal chama os dois na hora. Calcule as horas paradas por ano da tela, antes e depois. Que mudança no programa faria a separação valer?
:::

::: solucao
Antes: $8760 \times 0{,}0005 = 4{,}38$ horas. Depois: $8760 \times (1 - 0{,}9995^2) \approx 8{,}76$ horas. Dobrou.

Valeria se a tela conseguisse abrir com o segundo sistema fora do ar, mostrando o que tem e dizendo o que falta. Aí ela volta a depender de um servidor, 4,38 horas, e o segundo sistema para de cair junto com o primeiro. Como montar essa resposta parcial é o assunto de [aula:comporapi].
:::

::: exercicio 6. O contrato que mudou sem mudar
A visão `quartos_v1` devolve as mesmas três colunas de sempre. Na terça, o relatório de ocupação caiu de 78% para 71%, sem erro. Reservas publicou na segunda uma versão que passou a mostrar os quartos em obra, antes escondidos, com o valor `em obra`. Nesta versão da história, o contrato não falava disso. Quem errou, e o que muda para não se repetir?
:::

::: solucao
Procurar quem errou leva a pouco. Reservas não violou nada escrito, e relatórios não tinha como saber. O que faltava era a linha "uma linha é...".

Em números, o relatório dividia quartos ocupados por quartos existentes. Com 100 quartos, 78 estavam ocupados. Entraram 10 em obra, que não contam como ocupados na regra do relatório: $78/110 \approx 71\%$. A queda é inteira do denominador.

Três mudanças: escrever a cláusula; pôr no teste do leitor uma conferência de **quantidade de linhas**, com aviso se variar mais de 5% de um dia para outro; e tratar mudança de população como mudança de contrato, com o mesmo prazo de uma coluna removida.
:::

## Um caso de qualificação: a tabela de leitores
A Rede de Bibliotecas Vale do Sereno, fictícia, tem cinco sistemas em um banco. A direção quer pôr `leitores` em um banco próprio até março, antes do aplicativo novo. São 500 horas aprovadas e quatro pessoas. Você recebeu estas fontes:

| Fonte | O que diz |
|---|---|
| Inventário das equipes | Três sistemas usam `leitores` |
| Registro do banco, 21 dias | Cinco contas. `relatorio_estado` apareceu uma vez; `admin`, 14 vezes |
| Busca no código | Quatro sistemas, entre eles `censo`, que não está no registro |
| Registro de gravações | O empréstimo grava em `exemplares` e em `leitores` na mesma transação, 2.000 vezes por dia |
| Histórico de pedidos | 8 mudanças pedidas em `leitores` no ano; 5 desistências |
| Operação | Duas paradas do banco no ano, 3 horas no total, por disco cheio |

Escreva uma página: o que você sabe, o que não sabe, o que recomenda e o que faria mudar de ideia.

::: solucao
**O que as fontes dizem juntas.** O inventário está incompleto, e isso não é culpa de ninguém. `censo` não aparece em 21 dias, o que é esperado se ele for anual: a chance de vê-lo era de 21/365, perto de 6%. `admin` é o achado mais importante. Uma pessoa ou um processo com acesso total usou a tabela 14 vezes, e nenhuma outra fonte fala disso.

**O que ninguém sabe.** O que as cinco desistências custaram. Quem é `admin`. O que o empréstimo grava em `leitores`: se for um contador de livros, ele pode ser calculado; se for um bloqueio, precisa valer na hora.

**Três recomendações defensáveis.**

1. *Dono e visão agora; decidir a separação em junho.* É a mais protegida pelos dados: a transação de 2.000 vezes por dia amarra as duas tabelas, e as paradas foram de disco, que a separação não conserta. Fraqueza: a direção ouve "não" para março.
2. *Separar `leitores` e `exemplares` juntas.* Respeita a transação e entrega um banco próprio. Fraqueza: são as duas tabelas mais usadas, e sobra pouca hora para os leitores desconhecidos.
3. *Separar só `leitores`, trocando o contador por um cálculo.* Cumpre a data, se o que o empréstimo grava for mesmo um contador. Fraqueza: aposta tudo em uma pergunta ainda sem resposta. Começa por respondê-la, em um dia.

**O que muda a decisão.** Se `admin` for uma pessoa corrigindo cadastro, a primeira entrega é uma tela para ela. Se as cinco desistências tiverem travado o aplicativo novo, a recomendação 1 precisa entregar a visão em janeiro, e não em março.

**Como corrigir uma resposta.** Dois pontos por tratar as fontes como medidas com alcance diferente, em vez de escolher uma. Dois por notar a transação. Dois por dizer que o motivo dado, ou as paradas, não é resolvido pela separação. Dois por uma recomendação com preço e gatilho. Um por perguntar quem é `admin` sem acusar. Um por proteger o leitor que só lê. Resposta que recomenda separar sem citar o empréstimo não passa, mesmo bem escrita.
:::

## Para usar na segunda-feira: sete perguntas
1. Cada sistema entra no banco com a própria conta? Se não, comece aqui.
2. Quais colunas têm mais de um sistema gravando?
3. Qual coluna muita gente lê e ninguém foi visto gravando?
4. Quem lê por visão, gatilho, planilha ou relatório?
5. Que mudança já desistimos de fazer por causa desta tabela?
6. Que regra precisa valer no mesmo instante em duas tabelas?
7. Se o plano parar na metade, o que já terá melhorado?

## Uma pesquisa pequena e viável
**Pergunta.** Dar dono e visão a uma tabela reduz o tempo entre pedir e entregar uma mudança nela?

**Método.** Escolha tabelas de um mesmo banco. Metade recebe dono e visão em um mês sorteado; a outra metade, três meses depois. Compare o tempo de entrega antes e depois em cada grupo. O sorteio da data separa o efeito da medida do efeito do calendário.

**Dado.** Data do pedido, data da entrega, quantas equipes foram consultadas, pedidos cancelados. Tudo costuma existir na ferramenta de tarefas.

**Ameaças.** Poucas tabelas, e por isso conclusões modestas. As equipes sabem que estão sendo medidas. Pedidos que ninguém fez não aparecem: conte também as desistências, perguntando. E tabelas são diferentes entre si, então compare cada uma com ela mesma antes de comparar grupos.

**O que publicar.** O protocolo antes, os números depois, inclusive se nada mudar. Um resultado nulo aqui seria novidade.

# lembrar
## O que está firme e o que ainda se discute
**Provado.** Um leitor sobrevive a uma mudança se, e só se, ela não mistura duas respostas dele. O número de pares que precisam combinar cresce ao quadrado sem dono e em linha com dono. Decidir, para quaisquer visões e perguntas, se as visões bastam é impossível em geral [@gogacz2016, p. 1].

**Medido, com alcance limitado.** Uma mudança pequena de tabela pode atingir a maioria das consultas [@curino2008, p. 764]. Uma alteração elementar vem com 10 a 100 linhas de código, em dez projetos abertos [@qiu2013, p. 132]. A maior parte dos esquemas de projetos abertos muda pouco [@vassiliadis2021, p. 6].

**Relatado por quem fez.** Visões funcionam como etapa e amarram o lugar [@ramalho2019, p. 43]. Separar por domínio dentro do mesmo programa é uma saída usada em escala [@shopify2019].

**Opinião de especialista.** O banco de integração deve ser evitado [@fowlerintegration]. É um conselho de gente experiente, sem experimento por trás.

**Inferência da aula.** A comparação com os recursos comuns de Ostrom. A ideia de que a separação física não reduz conversa além do que a visão já reduz. O modelo é explícito, então você pode discordar da hipótese em vez de discordar do tom.

## Três discussões abertas
::: aberto Esquema parado é saúde ou medo?
Vassiliadis levanta a conjectura de que a falta de mudança vem da dificuldade, e não da falta de necessidade [@vassiliadis2021, p. 11]. Para testar, é preciso medir o que **não** aconteceu: pedidos abandonados. O dado está nas ferramentas de tarefas de empresas que quase nunca o publicam. Ameaça à validade: o pedido que ninguém chegou a escrever.
:::

::: aberto O banco deveria cuidar da convivência?
O grupo de Dresden defende que várias versões do esquema vivam no próprio banco, com os dois sentidos gerados por ele [@herrmann2017, p. 1 e 2]. A prática dominante deixa isso para as equipes. Falta saber quanto custa manter muitas versões por anos, e o que acontece com o desempenho em cargas que não são as do artigo.
:::

::: aberto O que os bancos deveriam oferecer a quem separa?
Laigner e colegas argumentam que parte da dificuldade dos microsserviços com dados não se resolve com boa engenharia nas equipes e pede suporte do sistema de banco, como regras entre dados de donos diferentes [@laigner2021, p. 1 e 8 da versão do arXiv]. Se isso vier, a fronteira entre "compartilhado" e "separado" muda de lugar.
:::

## O que faria esta aula mudar de conselho
- Um estudo com grupos comparáveis mostrando que a separação física reduz o tempo de entrega **além** do que dono e visão reduzem.
- Bancos de uso comum em que mudar uma tabela com quatro sistemas no ar deixe de ser risco. O custo de execução cairia, e o de conversa, não.
- Uma medida barata do acesso que nunca aparece na janela. Hoje dependemos de perguntar.

## Se você guardar cinco frases
1. Compartilhar servidor é configuração. Compartilhar significado é conversa.
2. O banco sabe quem o usa melhor do que as equipes. Dê uma conta a cada sistema e pergunte a ele.
3. "É compatível?" só tem resposta quando você diz para qual leitor.
4. Leia por visão e grave por um comando do dono.
5. Separar compra independência na execução. Se o problema é conversa, dono e visão resolvem antes, e por menos.
