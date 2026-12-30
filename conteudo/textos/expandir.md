# ideia
## Três relógios que não batem juntos
Uma mudança de tabela parece um instante: o comando roda e a tabela é outra. Na prática há três relógios, e cada um anda no seu ritmo.

1. **O esquema** muda quando o comando termina. É um salto.
2. **O programa** muda aos poucos, uma máquina por vez, e às vezes volta.
3. **Os dados** mudam linha a linha, conforme alguém grava ou um processo preenche.

Quem escreve "adicionar a coluna e publicar a versão nova" descreve um mundo em que os três batem juntos. Expandir, migrar e contrair é o método para trabalhar no mundo em que não batem.

::: definicao Compatível
Um esquema $S$ é **compatível** com uma versão $v$ do programa quando todo comando que $v$ envia funciona em $S$ e significa o que $v$ espera. Duas versões $u$ e $v$ **convivem** em $S$ quando $S$ é compatível com as duas e tudo o que uma grava a outra lê certo.
:::

A definição tem duas metades, e a segunda é a esquecida. "Funciona" é sobre erro: a coluna existe, o tipo aceita, o comando roda. "Lê certo" é sobre silêncio: nada falha, e a versão velha mostra um valor que já não vale. A primeira metade aparece no alarme. A segunda aparece na conta de luz de alguém.

**Expandir** é passar para um esquema compatível com a versão velha e a próxima. **Migrar** é trocar versões e preencher dados sem sair dessa compatibilidade. **Contrair** é passar para um esquema que só a versão nova entende, quando já não existe mais ninguém velho.

## O que muda quando há dados
A aula [aula:paralela] estudou as três fases para funções e interfaces, com a prova de que o período de convivência é inevitável. Tudo aquilo continua valendo. Uma tabela acrescenta três problemas que uma função não tem.

**Há passado.** Uma função nova começa vazia. Uma coluna nova começa vazia ao lado de dez anos de linhas. Alguém precisa preencher, com o serviço no ar, sem atropelar quem grava ao mesmo tempo.

**Há uma cópia só.** Duas versões de uma função podem morar em máquinas separadas. As duas versões do programa usam o mesmo banco. O que uma estraga, a outra lê.

**O próprio comando ocupa a tabela.** Trocar uma função não faz ninguém esperar. Mudar uma tabela pede uma trava, e uma trava pedida na hora errada para o sistema inteiro. Uma empresa ficou 24 minutos fora do ar por causa de uma tabela que recebia menos de 0,2% do movimento da mais usada [@pulumi2023]. A parte "Veja rodar" mostra como isso acontece, em um banco que cabe em um arquivo na sua máquina.

## De onde veio
**2000, telefonia.** Mikael Ronström precisava mudar o esquema de um banco de telecomunicações que não podia parar nem para leitura nem para escrita. Propôs usar gatilhos para que o esquema velho e o novo funcionassem ao mesmo tempo, sem bloquear nenhuma transação, e notou que quase não havia nada parecido em produtos nem em artigos [@ronstrom2000]. É o avô do código que você rodou na primeira passada.

**2003 e 2006, métodos ágeis.** Pramod Sadalage e Martin Fowler descreveram a **fase de transição**: um período em que o banco aceita o jeito velho e o novo de acessar, para que sistemas antigos mudem no próprio ritmo [@sadalage2016, seção sobre fase de transição]. O livro de Scott Ambler e Sadalage fez disso um catálogo. A ideia de lá que mais serve aqui é a distinção entre mudança comum e mudança **destrutiva**. Acrescentar uma coluna costuma não incomodar ninguém. Proibir valor vazio já é destrutivo, porque algum programa velho pode estar gravando vazio [@sadalage2016, seção sobre mudanças destrutivas].

**2013, bancos espalhados pelo mundo.** Ian Rae e colegas, no Google, mudavam o esquema de um banco usado por centenas de servidores que não sabiam uns dos outros. Eles deram ao problema um modelo formal e provaram que a sequência de passos estava certa. Ao construir o modelo, acharam dois defeitos sutis no sistema que já estava em produção [@rae2013, p. 1048]. A parte "Linha a linha" refaz a análise deles em 40 linhas de Python.

**No Brasil**, Helves Domingues, na USP, partiu da fase de transição de Ambler e atacou o gatilho: a cópia síncrona interfere no funcionamento normal das aplicações. Propôs manter os dois esquemas em dia de forma **assíncrona** e comparou as duas soluções em laboratório [@domingues2011]. Na mesma universidade, Márcia Domingues desenhou um processo em que cada refatoração do banco é executada de forma controlada, sabendo o efeito dela no desempenho [@domingues2014].

A história tem uma linha: em cada etapa, a parada ficou mais cara e a convivência, mais longa.

## Quando não usar
Três fases custam semanas, e há casos em que não valem.

- **A tabela é pequena e a parada é aceita.** Uma padaria que fecha às 20h pode trocar a coluna às 21h. Ensaie, faça a cópia de segurança e troque.
- **Só um programa usa a tabela e ele roda em uma máquina só.** Não há duas versões no ar. Há uma parada de segundos.
- **A mudança só acrescenta e ninguém depende.** Uma coluna opcional, que nenhuma versão velha percebe, já é a expansão inteira.

A pergunta que decide é: *existe algum instante em que duas versões do programa, ou dois programas, usam esta tabela?* Se a resposta for "não sei", ela é sim.

## Vizinhas que dividem o assunto
**Quando a volta existe**, como função e inversa, está provado em [aula:reversivel]. Aqui usamos o resultado. **Versionar os comandos** em arquivos numerados é de [aula:migracao]. **Mudar de um banco para outro** é de [aula:migrarbanco]. **Dois sistemas que gravam um no outro** é de [aula:bidirecional]; nesta aula as duas colunas moram no mesmo banco e na mesma transação, e isso muda tudo. **De quem é a tabela** está em [aula:modular], e o que acontece quando muitos sistemas dividem uma, em [aula:bancocomum] e [aula:soa].

# imagine
As duas placas acertam no essencial: por um tempo, os dois nomes valem, e a placa velha só sai quando as cartas velhas param.

A imagem esconde três coisas.

**A placa não recebe resposta.** O carteiro só lê. O programa velho lê *e grava*. É como se, durante a troca, algumas pessoas ainda escrevessem o endereço velho em documentos novos. Enquanto isso acontecer, alguém precisa traduzir cada documento que chega.

**A parede não fica interditada.** Pendurar uma placa não fecha a rua. Um comando no banco pode fechar, por um segundo ou por três horas, e quem planeja raramente sabe qual dos dois até medir.

**Quem mora na rua sabe quando as cartas pararam.** No banco, quem lê a coluna velha pode ser um relatório que roda uma vez por ano. A ausência de cartas em outubro não diz nada sobre a declaração de março.

# preveja
## Cinco palpites que costumam falhar
**"Acrescentar uma coluna nunca quebra ninguém."** Quase nunca. Rode isto.

```python rodar falha
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE conta (id INT, valor TEXT)")
db.execute("INSERT INTO conta VALUES (1, '10.50')")
print("antes:", db.execute("SELECT * FROM conta").fetchall())
db.execute("ALTER TABLE conta ADD COLUMN centavos INTEGER")
print("depois:", db.execute("SELECT * FROM conta").fetchall())
db.execute("INSERT INTO conta VALUES (2, '7.25')")
```

O programa velho gravava sem dizer os nomes das colunas. Com três colunas na tabela, dois valores não servem mais. O outro sintoma é mais discreto: a segunda linha da saída tem um campo a mais, e um programa que lê "a última coluna" passa a ler outra coisa. **Expandir só é inofensivo para quem dá nome ao que usa.** Antes da primeira fase, procure `SELECT *` e `INSERT` sem lista de colunas.

**"Testei na cópia e levou menos de um segundo."** Willie Silva conta, em dissertação na UFRN, um exemplo baseado no sistema brasileiro que estudou. A equipe acrescentou uma coluna com valor padrão. No ambiente de desenvolvimento, menos de um segundo. Na produção, a aplicação parou de responder, e o comando seguia rodando quase três horas depois, quando desistiram. A tabela real era muito maior, e o banco a travou inteira enquanto preenchia cada linha [@silva2023esquema, p. 11-12]. O tempo de um comando que reescreve a tabela cresce com a tabela. O teste mediu a tabela errada.

**"Já fizemos essa mudança antes e foi rápida."** Na Honeycomb, uma alteração em uma lista de valores permitidos obrigou o banco a reescrever a tabela inteira, travou um banco compartilhado e esgotou as conexões. Duas mudanças anteriores **no mesmo campo** não tinham causado nada, e a própria mudança tinha passado sem problema em bancos menores [@honeycomb2024]. Acrescentar um item no fim da lista e mexer no meio dela são o mesmo comando, com custos diferentes.

**"A tabela é pouco usada, o risco é baixo."** Foi a classificação da Pulumi antes dos 24 minutos fora do ar. A tabela recebia menos de 0,2% do movimento da mais usada. As gravações bloqueadas nela ocuparam, uma a uma, todas as conexões do banco, e o resto ficou sem nenhuma [@pulumi2023]. **O risco de uma trava não é proporcional ao uso da tabela.** É proporcional ao que fica esperando atrás dela.

**"O banco diz que essa operação não bloqueia."** Diz para aquela versão. Michael de Jong, Arie van Deursen e Anthony Cleve testaram 19 mudanças em três versões do PostgreSQL e três do MySQL, com 50 milhões de linhas e seis processos consultando sem parar. No PostgreSQL, 14 não bloqueavam na versão 9.3, 13 na 9.4 e 14 na 9.5. **Uma versão mais nova foi pior**: renomear um índice deixou de ser livre na 9.4 e voltou a ser na 9.5 [@dejong2017, p. 3-4]. A resposta certa tem número de versão.

## Um conselho que envelheceu, dentro de uma boa pesquisa
O último palpite tem um exemplo que vale guardar. Silva mediu, no PostgreSQL 9.6, o pior tempo de resposta enquanto a mudança rodava em uma tabela de 1 milhão de linhas. Acrescentar uma coluna com valor padrão fez uma leitura esperar 14,6 segundos. Dividindo em passos (coluna vazia, depois o padrão, depois o preenchimento em lotes), a espera caiu para 0,9 segundo [@silva2023esquema, p. 32 e 58].

A medida está certa. O conselho, para quem usa uma versão atual, mudou. A documentação do PostgreSQL 19 diz que uma coluna nova com valor padrão **que não muda de linha para linha** é resolvida nos metadados, sem reescrever a tabela, e por isso é muito rápida mesmo em tabelas grandes. Se o padrão muda a cada linha, como a hora do relógio, a tabela inteira é reescrita [@pgalter19, notas]. Para o caso comum, os três passos ficaram desnecessários. Para o caso da hora, continuam valendo.

A mesma pesquisa deixa uma lição que não envelhece: ela mostra *como medir*. Um processo repete leituras e gravações enquanto a mudança roda, e anota o pior tempo. Faça isso no seu banco, na sua versão, com o seu volume.

# rodar
## Quem convive com quem: o banco responde
A primeira passada usou um gatilho para manter as duas colunas em dia. Existe o outro caminho: cada versão do programa grava o que precisa. Quantas versões são necessárias para ir da coluna `valor` à coluna `centavos` sem gatilho nenhum?

Descreva cada versão por duas listas: o que ela **grava** e o que ela **lê**.

| Versão | Grava | Lê |
|---|---|---|
| v1 | `valor` | `valor` |
| v2 | as duas | `valor` |
| v3 | as duas | `centavos` |
| v4 | `centavos` | `centavos` |

O programa a seguir põe duas versões sobre a mesma linha. Uma grava, a outra grava, a primeira grava de novo, e depois de cada gravação as duas leem. Se alguma lê um valor vencido, elas não convivem.

```python rodar
import sqlite3
from itertools import combinations

VERSOES = {
    "v1": ("valor", "valor"),
    "v2": ("valor centavos", "valor"),
    "v3": ("valor centavos", "centavos"),
    "v4": ("centavos", "centavos"),
}


def grava(db, versao, centavos):
    for campo in VERSOES[versao][0].split():
        reais = f"{centavos // 100}.{centavos % 100:02}"
        novo = reais if campo == "valor" else centavos
        db.execute(f"UPDATE conta SET {campo} = ?", (novo,))


def le(db, versao):
    campo = VERSOES[versao][1]
    dado = db.execute(f"SELECT {campo} FROM conta").fetchone()[0]
    return round(float(dado) * 100) if campo == "valor" else dado


def convivem(a, b):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE conta (valor TEXT, centavos INT)")
    db.execute("INSERT INTO conta VALUES ('1.00', 100)")
    for quanto, quem in ((725, a), (990, b), (310, a)):
        grava(db, quem, quanto)
        if le(db, a) != quanto or le(db, b) != quanto:
            return False
    return True


for a, b in combinations(VERSOES, 2):
    print(a, "com", b, "->", "sim" if convivem(a, b) else "NÃO")
```

Só convivem as vizinhas. Logo, o caminho tem de passar por todas: v1, v2, v3, v4. **São três publicações do programa, e entre a segunda e a terceira tem de caber o preenchimento**, porque v3 lê `centavos` também nas linhas antigas. Pular uma etapa não dá erro. Dá valor velho na tela.

```svg alt="Quatro degraus subindo da esquerda para a direita, de v1 a v4, com o que cada versão grava e lê; uma linha tracejada entre v2 e v3 marca o preenchimento" legenda="Suba um degrau por vez. Só versões vizinhas podem estar no ar juntas. O passado precisa estar preenchido antes de atravessar a linha tracejada."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="8" y="168" width="93" height="38" rx="4" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="54" y="189" font-size="15" text-anchor="middle" fill="#94a3b8" font-weight="700">v1</text><rect x="105" y="134" width="93" height="72" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="151" y="155" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">v2</text><rect x="202" y="100" width="93" height="106" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="248" y="121" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">v3</text><rect x="299" y="66" width="93" height="140" rx="4" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="345" y="87" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">v4</text><text x="54" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">grava: velha</text><text x="54" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">lê: velha</text><text x="151" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">grava: as 2</text><text x="151" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">lê: velha</text><text x="248" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">grava: as 2</text><text x="248" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">lê: nova</text><text x="345" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">grava: nova</text><text x="345" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">lê: nova</text><path d="M202 206V24" stroke="#f472b6" stroke-width="2" stroke-dasharray="6 5"/><text x="196" y="40" font-size="15" text-anchor="end" fill="#f472b6">preencher aqui</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M54 158L151 124L248 90L345 56"/></circle></svg>
```

A escada tem uma propriedade boa. Como cada par de vizinhas convive, voltar um degrau também é seguro. Se v3 falhar, publique v2 de novo: ela lê `valor`, que v3 continuou gravando. Essa volta some em v4, que deixa de gravar `valor`. **O último degrau seguro é a v3**, e é nela que se espera. A espera custa uma gravação a mais por conta. Ela compra a única volta barata que existe.

## Dá para economizar uma versão?
Muita gente tenta juntar v2 e v3 em uma só, "esperta": grava as duas colunas e, na leitura, usa a que estiver preenchida. Com inserções, funciona. Com alterações, não, e isso se prova.

::: teorema A mesma versão não serve aos dois lados
Suponha que v1 só conhece `valor`, que v4 só conhece `centavos`, que linhas podem ser alteradas e que não há gatilho, data de gravação nem outra informação na linha. Então nenhuma versão X, com um comportamento fixo, convive com v1 e também com v4.
:::

::: demonstracao
Para v1 e v4 lerem o que X grava, X precisa gravar as duas colunas. Tome uma linha em que X gravou 100 centavos: ela guarda $(100, 100)$, com o texto já traduzido em centavos.

Primeira história: v1 altera a conta para 200. A linha fica $(200, 100)$, e o valor certo é 200.

Segunda história: X grava 200, e a linha fica $(200, 200)$. Depois v4 altera para 100. A linha fica $(200, 100)$, e o valor certo é 100.

As duas histórias terminam na mesma linha. X lê a mesma coisa e, com comportamento fixo, responde o mesmo número. Em uma das duas, erra.
:::

O teorema diz o que falta: **informação sobre quem gravou por último**. Há três jeitos de fornecê-la. Um gatilho que acerta a outra coluna na hora, e a linha $(200, 100)$ nunca chega a existir. Uma coluna com a data de cada alteração, que v1 não vai preencher. Ou duas versões, em que a posição na escada responde à pergunta: enquanto v1 está no ar, vale `valor`; depois, vale `centavos`. Uma configuração que se liga sem publicar serve como duas versões, e tem de ser ligada em todas as máquinas antes de v4 aparecer.

## O gatilho completo, com a parte que faltava
A primeira passada deixou um aviso: falta cobrir as alterações, com cuidado para um gatilho não disparar o outro sem fim. Aqui está a versão completa, com quatro gatilhos.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE conta (id INTEGER PRIMARY KEY, valor TEXT);
INSERT INTO conta VALUES (1, '10.50'), (2, '7.25');
ALTER TABLE conta ADD COLUMN centavos INTEGER;

CREATE TRIGGER ida_i AFTER INSERT ON conta
WHEN NEW.centavos IS NULL BEGIN
  UPDATE conta SET centavos = CAST(ROUND(NEW.valor * 100) AS INT)
  WHERE id = NEW.id; END;
CREATE TRIGGER volta_i AFTER INSERT ON conta
WHEN NEW.valor IS NULL BEGIN
  UPDATE conta SET valor = printf('%.2f', NEW.centavos / 100.0)
  WHERE id = NEW.id; END;
CREATE TRIGGER ida_u AFTER UPDATE OF valor ON conta
WHEN NEW.centavos IS NOT CAST(ROUND(NEW.valor * 100) AS INT)
BEGIN
  UPDATE conta SET centavos = CAST(ROUND(NEW.valor * 100) AS INT)
  WHERE id = NEW.id; END;
CREATE TRIGGER volta_u AFTER UPDATE OF centavos ON conta
WHEN NEW.centavos IS NOT CAST(ROUND(NEW.valor * 100) AS INT)
BEGIN
  UPDATE conta SET valor = printf('%.2f', NEW.centavos / 100.0)
  WHERE id = NEW.id; END;
""")
ver = "SELECT id, valor, centavos FROM conta ORDER BY id"
db.execute("INSERT INTO conta (id, valor) VALUES (3, '4.00')")
db.execute("INSERT INTO conta (id, centavos) VALUES (4, 1990)")
db.execute("UPDATE conta SET valor = '8.00' WHERE id = 3")
db.execute("UPDATE conta SET centavos = 2500 WHERE id = 4")
print("antes de preencher:", db.execute(ver).fetchall()[:2])
db.execute("UPDATE conta SET valor = valor WHERE centavos IS NULL")
for linha in db.execute(ver):
    print(linha)
```

A chave está no `WHEN` dos dois últimos: o gatilho só age se as colunas **discordam**. Quando `ida_u` acerta `centavos`, essa alteração acorda `volta_u`, que vê as colunas de acordo e não faz nada. O ciclo morre no primeiro passo. O SQLite, por padrão, já impede um gatilho de disparar a si mesmo; não dependa disso, porque outros bancos fazem diferente.

O preenchimento virou uma linha curiosa: `SET valor = valor`. Ela não muda nada e acorda o gatilho, que calcula `centavos` com **a mesma regra** usada nas gravações novas. Há uma regra só, em um lugar só.

Com os quatro gatilhos, v1 e v4 convivem direto. A escada some, e uma publicação chega. O preço mudou de lugar: a regra de negócio mora dentro do banco, onde poucas pessoas da equipe olham, e cada gravação paga por ela.

::: limite O que estes gatilhos não resolvem
Um comando que grava as duas colunas com valores diferentes, na inserção, passa sem correção. Um que altera as duas ao mesmo tempo, com valores que discordam, deixa valer `valor`. A conversão supõe duas casas decimais; `'10.505'` seria arredondado, e a ida perderia informação. Por isso a conferência, mais adiante, não é opcional.
:::

## A fila que para o sistema, em um arquivo na sua máquina
Agora a trava. O experimento usa três conexões ao mesmo arquivo: um relatório demorado, a mudança e o caixa, que só quer ler. O tempo de espera está em zero, para que cada bloqueio apareça como erro em vez de demora.

```python rodar
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory


def tentar(quem, conexao, comando):
    try:
        conexao.execute(comando).fetchall()
        print(f"{quem}: passou")
    except sqlite3.OperationalError as erro:
        print(f"{quem}: {erro}")


with TemporaryDirectory() as pasta:
    arquivo = Path(pasta) / "luz.db"
    abre = lambda: sqlite3.connect(arquivo, timeout=0, isolation_level=None)
    relatorio, mudanca, caixa = abre(), abre(), abre()
    mudanca.execute("CREATE TABLE conta (valor TEXT)")
    mudanca.execute("INSERT INTO conta VALUES ('10.50'), ('7.25')")

    relatorio.execute("BEGIN")
    relatorio.execute("SELECT * FROM conta").fetchone()
    tentar("1 caixa lê", caixa, "SELECT * FROM conta")
    mudanca.execute("BEGIN")
    tentar("2 mudança prepara", mudanca, "ALTER TABLE conta ADD COLUMN centavos INTEGER")
    tentar("3 mudança confirma", mudanca, "COMMIT")
    tentar("4 caixa lê", caixa, "SELECT * FROM conta")
    tentar("5 mudança desiste", mudanca, "ROLLBACK")
    tentar("6 caixa lê", caixa, "SELECT * FROM conta")
    relatorio.execute("COMMIT")
    tentar("7 mudança outra vez", mudanca, "ALTER TABLE conta ADD COLUMN centavos INTEGER")
    for conexao in (relatorio, mudanca, caixa):
        conexao.close()
```

Leia os passos 1 e 4. É o mesmo comando, do mesmo caixa. No passo 1 ele passou, com o relatório aberto. No passo 4, com o mesmo relatório aberto, foi barrado. **Quem o barrou foi uma mudança que nem começou.**

O que aconteceu está na documentação do SQLite. Quem quer gravar pede primeiro uma trava de aviso, chamada `PENDING`. Os leitores que já estavam continuam; nenhum leitor **novo** entra [@sqlitelock]. A regra existe para que a gravação não espere para sempre. Enquanto o relatório não termina, a mudança não passa, e ninguém passa por ela.

O PostgreSQL tem o mesmo comportamento com outros nomes. A maior parte das formas de `ALTER TABLE` pede a trava mais forte, que conflita com todas as outras, até com a de quem só lê [@pgalter19; @pglock19]. Se um relatório está lendo, a mudança vai para a fila. Quem chega depois e conflita com ela entra atrás. A GoCardless, empresa de pagamentos, descobriu isso com cerca de 15 segundos fora do ar: o comando que levava milissegundos ficou preso atrás de uma leitura longa, e todas as consultas à tabela se empilharam atrás dele [@gocardless2024].

```svg alt="Linha do tempo com o relatório lendo, a mudança esperando atrás dele e o caixa barrado atrás da mudança; antes do pedido da trava, o caixa passava" legenda="O relatório azul não atrapalhava o caixa: antes da linha amarela, a leitura verde passou. Depois que a mudança entrou na fila, quem chega para atrás dela. O bloco amarelo cheio é o comando em si, muito curto."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="12" y="60" font-size="15" text-anchor="start" fill="#e6edf3">relatório</text><rect x="112" y="40" width="218" height="30" rx="5" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="221.0" y="60" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">lendo há muito tempo</text><text x="12" y="104" font-size="15" text-anchor="start" fill="#e6edf3">mudança</text><rect x="170" y="84" width="160" height="30" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="250.0" y="104" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">esperando a trava</text><rect x="334" y="84" width="16" height="30" rx="3" fill="#facc15"/><text x="12" y="148" font-size="15" text-anchor="start" fill="#e6edf3">caixa</text><rect x="206" y="128" width="144" height="30" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="278.0" y="148" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">barrado</text><text x="12" y="192" font-size="15" text-anchor="start" fill="#e6edf3">caixa</text><rect x="118" y="172" width="40" height="30" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="138.0" y="192" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">ok</text><path d="M112 218H384" stroke="#94a3b8" stroke-width="2"/><path d="M384 218l-8 -5v10z" fill="#94a3b8"/><text x="248" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">tempo</text><path d="M170 72V212" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#facc15">linha amarela: a mudança pede a trava</text></svg>
```

O conserto está no passo 5: **desistir**. Se a mudança não consegue a trava em um tempo curto, ela solta o lugar, e o caixa volta a passar. No PostgreSQL isso é uma linha antes do comando.

```sql
SET lock_timeout = '2s';
ALTER TABLE conta ADD COLUMN centavos bigint;
```

Este bloco é para leitura e não roda aqui. O parâmetro derruba qualquer comando que espere mais que isso por uma trava, e o manual recomenda não fixá-lo para o servidor inteiro, porque atingiria todas as sessões [@pgconf19]. Se falhar, espere e tente de novo.

## Quanto custa não ter limite
Uma conta pequena mostra a diferença. Chegam 40 consultas por segundo à tabela, há 100 conexões no total e um relatório ainda vai levar 90 segundos.

```python rodar
def fila(relatorio, por_segundo, conexoes, limite=None):
    espera = min(relatorio, limite or relatorio)
    parados = round(por_segundo * espera)
    esgota = conexoes / por_segundo
    todos = esgota < espera
    return espera, parados, esgota if todos else None


print("limite  mudança espera  pedidos na fila  conexões acabam")
for limite in (None, 10, 2, 0.5):
    espera, parados, fim = fila(90, 40, 100, limite)
    fim = f"em {fim:.1f} s" if fim else "não"
    print(f"{limite or 'sem':>6} {espera:>12} s {parados:>16} {fim:>16}")
```

Sem limite, 3.600 pedidos entram na fila. Bem antes disso, em 2,5 segundos, acabam as conexões, e param também as telas que nem usam essa tabela. Um limite de 10 segundos, que parece prudente, dá no mesmo. **O limite tem de ser menor que o tempo que as conexões aguentam**: conexões divididas por chegadas por segundo.

::: teorema O custo de tentar várias vezes
Suponha que, em cada tentativa, a chance de haver uma leitura longa na frente é $u < 1$, independente das anteriores. Chegam $\lambda$ pedidos por segundo e o limite é $\tau$. Então o número esperado de tentativas é $1/(1-u)$, e o número esperado de pedidos que esperam por causa das tentativas que falham é $\lambda\tau\,u/(1-u)$.
:::

::: demonstracao
O número de falhas antes do primeiro sucesso tem distribuição geométrica, com média $u/(1-u)$; somando o sucesso, são $1/(1-u)$ tentativas. Cada falha segura a fila por $\tau$ segundos e atinge $\lambda\tau$ pedidos. O produto das médias dá o resultado, porque $\lambda\tau$ é fixo.
:::

Com a tabela ocupada metade do tempo, limite de 2 segundos e 40 pedidos por segundo, são 2 tentativas em média e 80 pedidos que esperam até 2 segundos. Contra 3.600 parados e o sistema fora do ar, é uma troca que se faz sem pensar. Se $u$ está perto de 1, porque sempre há um relatório rodando, o limite sozinho não resolve: mude a hora, ou tire o relatório dali.

## Três fases ou uma parada: a conta
O método custa. Vale compará-lo com a alternativa honesta, que é avisar, parar por alguns minutos e trocar tudo.

Chame de $H$ as horas de trabalho a mais que as três fases exigem: publicações extras, gatilhos, conferências, a tarefa de contrair. Chame de $m$ os minutos de parada prevista e de $k$ o prejuízo por minuto parado. Há ainda a chance $q$ de a troca única dar errado, e, nesse caso, $M$ minutos até restaurar a cópia de segurança. Com o custo da hora em $c$, as três fases compensam quando

$$ cH < k\,(m + qM). $$

A parcela que decide quase sempre é $qM$, e é a que falta nas reuniões. A parada **prevista** é curta. A parada **possível** tem o tamanho de uma restauração.

Dois casos com números inventados. Uma biblioteca de bairro: a parada custa quase nada, 20 minutos às 21h, e restaurar leva uma hora. As três fases pediriam 40 horas de alguém que atende sozinho. Pare e troque. Uma cooperativa com 300 mil contas: a troca reescreve a tabela em 50 minutos, há 5% de chance de dar errado, restaurar leva 9 horas. O lado direito é $k(50 + 0{,}05 \times 540) = 77k$. Se cada minuto parado custa 400 reais em atendimento e multas, são 30.800 reais; 40 horas a 200 reais são 8 mil. Use as fases.

A fórmula ignora duas coisas que pesam para o mesmo lado. Quem usa o serviço à noite não aparece em $k$. E o aprendizado: a equipe que faz as três fases em uma mudança pequena sabe fazê-las quando a grande chegar.

# linhas
## Quatro estados, e por que nenhum pode ser pulado
A linha 5 do programa acrescenta a coluna de uma vez: ela não existia e passa a existir para todos. Rae e colegas mostraram que, com servidores em versões diferentes do esquema, esse salto pode estragar o banco. O exemplo deles usa um índice, a estrutura que acelera buscas e que precisa ter uma entrada para cada linha.

Dois servidores usam a mesma tabela. O servidor novo já sabe do índice. O velho, não. O novo insere uma linha e a entrada no índice. O velho apaga a linha e, sem saber do índice, deixa a entrada lá. O índice agora aponta para uma linha que não existe [@rae2013, p. 1046].

A saída são dois estados intermediários.

- **Só apaga:** o servidor remove entradas antigas e não cria novas.
- **Só grava:** o servidor cria e remove entradas, mas ninguém consulta o índice ainda.

O programa testa todos os pares de estados. Em cada par, dois servidores fazem três operações em todas as ordens possíveis. Ele procura entrada sobrando ou, quando alguém já consulta o índice, entrada faltando.

```python rodar
from itertools import product

ESTADOS = ("ausente", "só apaga", "só grava", "público")


def aplica(estado, acao, tabela, indice):
    if acao == "insere":
        tabela.add(1)
        if estado in ("só grava", "público"):
            indice.add(1)
    else:
        tabela.discard(1)
        if estado != "ausente":
            indice.discard(1)


def problemas(a, b):
    achados = set()
    passos = list(product((a, b), ("insere", "apaga")))
    for comeca_com in (False, True):
        for plano in product(passos, repeat=3):
            tabela = {1} if comeca_com else set()
            cheio = comeca_com and a in ("só grava", "público")
            indice = {1} if cheio else set()
            for estado, acao in plano:
                aplica(estado, acao, tabela, indice)
                if indice - tabela:
                    achados.add("sobra no índice")
                if "público" in (a, b) and tabela - indice:
                    achados.add("falta no índice")
    return sorted(achados)


for a, b in product(range(4), repeat=2):
    if a < b:
        achou = problemas(ESTADOS[a], ESTADOS[b])
        print(f"{ESTADOS[a]} -> {ESTADOS[b]}:", ", ".join(achou) or "seguro")
```

```svg alt="Quatro caixas em sequência ligadas por traços verdes; arcos vermelhos tracejados mostram os três saltos que falham" legenda="Os traços verdes são as passagens que passaram no teste. Os arcos vermelhos são os três saltos, e todos falharam."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="5" y="92" width="93" height="52" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="51" y="123" font-size="15" text-anchor="middle" fill="#94a3b8" font-weight="700">ausente</text><path d="M98 118h6" stroke="#34d399" stroke-width="3"/><rect x="104" y="92" width="93" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="150" y="123" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">só apaga</text><path d="M197 118h6" stroke="#34d399" stroke-width="3"/><rect x="203" y="92" width="93" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="249" y="123" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">só grava</text><path d="M296 118h6" stroke="#34d399" stroke-width="3"/><rect x="302" y="92" width="93" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="348" y="123" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">público</text><path d="M49 90C49 50 247 50 247 90" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><path d="M148 146C148 190 346 190 346 146" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><path d="M49 90C49 14 346 14 346 90" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="20" font-size="15" text-anchor="middle" fill="#fb8b8b">pular etapas estraga</text><text x="247" y="200" font-size="15" text-anchor="middle" fill="#fb8b8b">falta no índice</text><text x="200" y="228" font-size="15" text-anchor="middle" fill="#34d399">verde: passagens seguras</text></svg>
```

Só três passagens são seguras, e são exatamente as da corrente: ausente, só apaga, só grava, público. Os pares que pulam uma etapa falham todos. O teste supõe que o índice já foi preenchido antes da última passagem, e o artigo prova o caso geral, com qualquer número de operações [@rae2013, p. 1051].

::: teorema A corrente protege enquanto ninguém fica duas etapas atrás
Suponha que cada passagem entre etapas vizinhas é segura quando todos os servidores estão em uma das duas. Se um novo passo só começa quando **ninguém mais** está na etapa anterior à atual, a sequência inteira é segura.
:::

::: demonstracao
Numere as etapas. No começo, todos estão na 0, e o banco está correto. Suponha que ele está correto quando todos estão na etapa $i$. O passo $i+1$ começa, e enquanto ele se espalha os servidores estão em $i$ ou $i+1$. Esse par é seguro, logo o banco continua correto. O próximo passo só começa quando ninguém está em $i$; nesse momento todos estão em $i+1$. Por indução, vale até o fim.

A hipótese é necessária. Se um servidor ficou em $i$ e outro já passou a $i+2$, o par é um dos que falham na tabela acima.
:::

Como garantir que ninguém ficou para trás, se não há lista de servidores? No sistema do Google, cada servidor tem uma licença de alguns minutos para usar o esquema que conhece. Se não consegue renová-la, ele se desliga. Uma mudança sem reorganização de dados leva de 10 a 20 minutos, quase tudo espera [@rae2013, p. 1054-1055]. **O tempo do método é o tempo de ter certeza.**

Traduza para a sua equipe. A coluna `centavos` percorre a mesma corrente: não existe; existe e ninguém preenche; é gravada e ninguém lê; é lida. E a "licença" é a resposta para uma pergunta que quase nenhum roteiro faz: *como sabemos que a última máquina com a v1 foi desligada?* Inclua na lista o processo da madrugada, a máquina de reserva e o computador de quem faz o fechamento.

## Preencher sem atropelar
O preenchimento é o passo mais longo e o que mais causa surpresa. Ele precisa de quatro propriedades. Rae e colegas listam as três primeiras para o reorganizador deles [@rae2013, p. 1055].

1. **Retomar.** Se cair no meio, continua de onde parou.
2. **Repetir sem estrago.** Rodar duas vezes dá no mesmo que rodar uma.
3. **Respeitar quem gravou depois.** Se alguém alterou a linha, o preenchimento não passa por cima.
4. **Soltar a trava entre os pedaços.** Um único `UPDATE` em 200 milhões de linhas segura todas até o fim.

```python rodar
import sqlite3


def preparar(linhas):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE conta (id INTEGER PRIMARY KEY, valor TEXT, centavos INTEGER)")
    db.executemany(
        "INSERT INTO conta (valor) VALUES (?)", [(f"{n % 90}.50",) for n in range(linhas)]
    )
    db.commit()
    return db


LOTE = """
UPDATE conta SET centavos = CAST(ROUND(valor * 100) AS INT)
WHERE id > ? AND id <= ? AND centavos IS NULL
"""


def preencher(db, tamanho, ultimo=0, parar_em=None):
    maior = db.execute("SELECT max(id) FROM conta").fetchone()[0]
    lotes = 0
    while ultimo < maior and lotes != parar_em:
        db.execute(LOTE, (ultimo, ultimo + tamanho))
        db.commit()
        ultimo += tamanho
        lotes += 1
    return ultimo, lotes


db = preparar(20000)
faltam = "SELECT count(*) FROM conta WHERE centavos IS NULL"
marca, feitos = preencher(db, 1000, parar_em=7)
print("caiu no lote", feitos, "| faltam", db.execute(faltam).fetchone()[0])
marca, feitos = preencher(db, 1000, ultimo=marca)
print("retomou, mais", feitos, "lotes | faltam", db.execute(faltam).fetchone()[0])
antes = db.total_changes
preencher(db, 1000)
print("repetiu tudo, linhas mexidas:", db.total_changes - antes)
```

A marca `ultimo` dá a primeira propriedade. O `AND centavos IS NULL` dá a segunda, e a última linha confirma: repetir tudo não mexeu em nada. O `commit` a cada lote dá a quarta.

A terceira merece um experimento só dela, porque o erro é comum. Muita gente preenche com um programa que lê o valor, calcula fora do banco e grava de volta. Entre a leitura e a gravação cabe um cliente.

```python rodar
import sqlite3


def corrida(protegido):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE conta (id INTEGER PRIMARY KEY, valor TEXT, centavos INTEGER)")
    db.execute("INSERT INTO conta VALUES (1, '10.50', NULL)")

    lido = db.execute("SELECT valor FROM conta").fetchone()[0]
    calculado = round(float(lido) * 100)

    db.execute("UPDATE conta SET valor = '99.00', centavos = 9900")

    guarda = " AND centavos IS NULL" if protegido else ""
    db.execute("UPDATE conta SET centavos = ? WHERE id = 1" + guarda, (calculado,))
    fim = "SELECT valor, centavos FROM conta"
    return db.execute(fim).fetchone()


print("sem guarda:", corrida(False))
print("com guarda:", corrida(True))
```

Sem guarda, a conta de 99 reais ficou com 1.050 centavos. O preenchimento gravou o resultado de um valor que já não existia. Nenhum erro apareceu. O reorganizador do Google segue a mesma regra que salvou a segunda linha: se a linha mudou desde o início da reorganização, não toque nela [@rae2013, p. 1055]. A guarda por vazio só funciona se toda gravação nova já preenche `centavos`. **Por isso o gatilho, ou a v2, vem antes do preenchimento, e nunca depois.**

Quanto tempo leva? Se há $N$ linhas, lotes de $L$, cada lote custa $t$ segundos e você espera $p$ entre um e outro, a duração é $(N/L)(t+p)$. Com 200 milhões de linhas, lotes de 5 mil, 0,2 segundo por lote e 0,3 de pausa, são 20 mil segundos, cerca de cinco horas e meia. A pausa é o que deixa espaço para os clientes. Aumente-a quando as cópias de leitura atrasarem ou o tempo de resposta subir.

## Três lugares para pôr a cópia
Alguém precisa manter as duas formas em dia durante a convivência. Há três candidatos, e a escolha entre eles divide quem constrói ferramentas há vinte anos.

| | No programa | No gatilho | No registro de alterações |
|---|---|---|---|
| Como funciona | A versão intermediária grava as duas | O banco copia na mesma transação | Um processo lê o que o banco já anotou e aplica depois |
| Garante para quem grava por fora? | Não | Sim | Sim |
| As duas ficam iguais | Na mesma transação | Na mesma transação | Com atraso |
| Dá para pausar | Com nova publicação | Não, sem perder gravações | Sim |
| Custo para cada gravação | Um pouco | Um pouco mais, e travas nas duas tabelas | Quase nada |

Ronström defendeu o gatilho [@ronstrom2000]. Domingues encontrou nele interferência no funcionamento normal e propôs a via assíncrona [@domingues2011]. A equipe da GitHub chegou à mesma conclusão por outro caminho. A ferramenta deles, a `gh-ost`, copia a tabela inteira para uma tabela fantasma e lê o registro binário do banco em vez de usar gatilhos. O argumento central é a **pausa**: com gatilho, cada gravação do cliente obriga outra, e não há como parar a migração sem perder dados; lendo o registro, a ferramenta suspende o trabalho quando o banco está pesado e retoma depois [@ghost, seção sobre desacoplamento].

O preço aparece no fim. Como a cópia está sempre um pouco atrasada, a troca das tabelas precisa segurar as gravações, aplicar o que falta e só então trocar os nomes [@ghostcut]. O gatilho paga um pouco em cada gravação. O registro paga tudo em um instante.

Para *uma coluna* na mesma tabela, com volume moderado, o gatilho ou a escada de versões resolve. Para reescrever uma tabela enorme, a tabela fantasma compensa. A escolha não é de gosto: é entre o lugar da garantia e o lugar do custo.

## A ordem dos comandos, no PostgreSQL 19
Esta é uma ordem possível para o caso da cooperativa. O bloco é para leitura, não roda aqui, e foi escrito a partir do manual [@pgalter19; @pgindex19]. Confira na sua versão.

```sql
-- 1. expandir: rápido, sem reescrever a tabela
SET lock_timeout = '2s';
ALTER TABLE conta ADD COLUMN centavos bigint;

-- 2. gatilhos (ou publicar a v2); depois preencher em lotes

-- 3. exigir o preenchimento, em dois tempos
ALTER TABLE conta ADD CONSTRAINT centavos_cheio
  CHECK (centavos IS NOT NULL) NOT VALID;
ALTER TABLE conta VALIDATE CONSTRAINT centavos_cheio;

-- 4. índice sem barrar gravações; fora de transação
CREATE INDEX CONCURRENTLY conta_centavos ON conta (centavos);
```

O passo 3 usa uma separação elegante. `NOT VALID` faz a regra valer para o que entra **a partir de agora**, sem conferir o passado, e por isso não precisa percorrer a tabela com a trava forte na mão. `VALIDATE` percorre depois, com uma trava mais fraca, que deixa ler e gravar [@pgalter19]. É a mesma ideia do estado "só grava": primeiro garanta o futuro, depois acerte o passado.

O passo 4 tem uma armadilha. Se a criação do índice falhar no meio, sobra um índice inválido, que não serve às consultas e continua custando a cada gravação. O manual manda apagá-lo e tentar de novo [@pgindex19, seção sobre construção concorrente].

Os dois passos têm história. Em 1992, C. Mohan e Inderpal Narang reclamavam que os bancos da época não deixavam alterar uma tabela enquanto um índice dela era construído, e que tabelas cada vez maiores tornavam isso insuportável. Propuseram dois algoritmos que constroem o índice com as alterações acontecendo, e que retomam do meio depois de uma queda [@mohan1992]. Trinta e tantos anos depois, retomar do meio e conviver com quem grava continuam sendo os requisitos de todo preenchimento.

## Uma tabela que parece vazia
Há um efeito que quase ninguém espera, porque não é trava nem erro. O manual do PostgreSQL avisa que as formas de `ALTER TABLE` que **reescrevem** a tabela não respeitam o isolamento por versões. Uma transação que tirou a sua fotografia do banco antes da mudança, e que ainda não tinha tocado naquela tabela, vai encontrá-la **vazia** [@pgmvcc19].

Imagine o fechamento da cooperativa. Ele começa às 22h em uma transação única, soma clientes, soma medidores e, às 22h40, chega à tabela de contas. Às 22h30 alguém trocou o tipo de uma coluna. O fechamento lê zero contas, não reclama e imprime um relatório de faturamento zerado. Se ele já tivesse lido a tabela antes, a mudança teria esperado por ele; como não leu, não havia o que segurar.

A defesa é a do método inteiro: não reescrever tabela viva. Coluna nova ao lado, preenchida em lotes, é alteração comum de dados, e transações antigas a enxergam direito. Quando a reescrita for inevitável, confira que não há transação longa aberta, **mesmo que ela não use aquela tabela**.

## Conferir antes de confiar
Antes de ler da coluna nova, conte. Esta consulta roda no DuckDB, com cinco linhas plantadas.

```sql rodar
with conta(id, valor, centavos) as (
  values (1, '10.50', 1050), (2, '7.25', null),
         (3, '4.00', 400), (4, '19.90', 1909),
         (5, null, 300)
), lida as (
  select *, round(valor::decimal(12, 2) * 100)::int as deveria
  from conta
)
select count(*) as linhas,
       count(*) filter (where centavos is null) as sem_nova,
       count(*) filter (where valor is null) as sem_velha,
       count(*) filter (where centavos <> deveria) as diferentes,
       sum(centavos) - sum(deveria) as diferenca_no_total
from lida;
```

Cada número tem uma causa. `sem_nova` é linha que o preenchimento não alcançou. `sem_velha` é linha que a versão nova gravou sem volta. `diferentes` é a grave: alguém gravou uma coluna e não a outra. A última coluna mostra por que somar não substitui comparar. A diferença no total mistura uma troca de algarismos com duas ausências, e poderia ser zero com erros que se cancelam.

**Rode a conferência durante dias, e não uma vez.** Um zero hoje prova que o preenchimento terminou. Zero por duas semanas prova que as gravações novas continuam certas, e é isso que autoriza trocar a leitura. Conferir dados entre dois *sistemas* é assunto maior, de [aula:reconciliar].

## Descobrir quem ainda lê
A condição para contrair é que ninguém leia a coluna velha. Dá para perguntar ao banco. O SQLite permite registrar uma função que é chamada para cada coluna que um comando pretende ler. O programa a usa para vigiar quatro clientes.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE conta (id INTEGER PRIMARY KEY, valor TEXT,
                    centavos INTEGER);
INSERT INTO conta VALUES (1, '10.50', 1050);
CREATE VIEW fechamento AS SELECT count(valor) AS n FROM conta;
""")
vistos = {}


def vigiar(quem):
    def porteiro(acao, tabela, coluna, banco, origem):
        if acao == sqlite3.SQLITE_READ and coluna == "valor":
            por = f" pela visão {origem}" if origem else ""
            vistos[quem + por] = vistos.get(quem + por, 0) + 1
        return sqlite3.SQLITE_OK

    db.set_authorizer(porteiro)


for quem, comando in (
    ("tela", "SELECT centavos FROM conta"),
    ("boleto", "SELECT id, valor FROM conta"),
    ("relatório", "SELECT n FROM fechamento"),
    ("planilha", "SELECT * FROM conta"),
):
    vigiar(quem)
    db.execute(comando).fetchall()
for quem in vistos:
    print("ainda lê valor:", quem)
```

A tela saiu da lista: ela já lê a coluna nova. Os outros três ensinam algo. O boleto está escrito no código, e uma busca o acharia. O relatório **nunca cita `valor`**: ele lê uma visão, que lê a coluna. A busca por texto no código dele devolveria zero. A planilha pediu tudo, e "tudo" inclui a coluna velha, embora talvez ninguém a use.

Em um servidor, os meios são outros, e a lógica é a mesma. Quatro fontes, da mais fraca à mais forte:

1. **Busca no código.** Acha o que está nos seus repositórios. Não acha planilha, ferramenta de relatório nem nome de coluna montado em pedaços.
2. **Registro de consultas.** Mostra o que rodou no período guardado. Não mostra o que roda em março.
3. **Dependências do próprio banco.** Visões, gatilhos, funções e índices que citam a coluna. É a que mais se esquece.
4. **Tirar a permissão.** Negue a leitura daquela coluna a todos e espere. Quem precisar vai aparecer, com nome. É parente de mudar o nome da coluna, com uma vantagem: dá para fazer por usuário, começando pelos que você acredita que já migraram.

Nenhuma prova que não há leitor. As quatro juntas, por um ciclo inteiro do negócio, deixam uma dúvida pequena o bastante para um passo que se desfaz. É por isso que o passo seguinte precisa ser um que se desfaz.

## O que cada passo deixa desfazer
| Passo | Como desfazer | O que se perde |
|---|---|---|
| Coluna nova, vazia | Apagar a coluna | Nada |
| Gatilhos ligados | Apagar os gatilhos | As duas colunas começam a se afastar |
| Preenchimento | Parar; não precisa desfazer | O tempo gasto |
| Leitura na nova (v3) | Publicar v2 | Nada, se as duas estavam iguais |
| Gravação só na nova (v4) | Religar a cópia para a velha e preencher ao contrário | Tempo; e tudo o que a forma velha não sabe dizer |
| Aposentar a velha | Devolver o nome | Nada; quem ainda usava recebe erro |
| Apagar a velha | Restaurar uma cópia de segurança | O que foi gravado depois da cópia |

A quinta linha é a fronteira. Até ela, desfazer é publicar. A partir dela, desfazer é trabalhar. A condição exata em que a tradução de volta existe é o teorema da aula [aula:reversivel]: nada pode ter se confundido, e nada novo pode ter sido dito.

A sexta linha é um passo que quase ninguém usa, e o próximo experimento o defende.

## Aposente antes de apagar
Contrair é o único passo que destrói. Um degrau barato antes dele muda a natureza do risco.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE conta (id INTEGER PRIMARY KEY, valor TEXT,
                    centavos INTEGER);
INSERT INTO conta VALUES (1, '10.50', 1050);
CREATE TRIGGER ida AFTER INSERT ON conta
WHEN NEW.centavos IS NULL BEGIN
  UPDATE conta SET centavos = CAST(ROUND(NEW.valor * 100) AS INT)
  WHERE id = NEW.id; END;
""")


def tentar(comando):
    try:
        db.execute(comando)
        print("ok:", comando)
    except sqlite3.OperationalError as erro:
        print("erro:", str(erro)[:58])


tentar("ALTER TABLE conta DROP COLUMN valor")
tentar("DROP TRIGGER ida")
tentar("ALTER TABLE conta RENAME COLUMN valor TO valor_fora")
tentar("SELECT valor FROM conta")
tentar("ALTER TABLE conta RENAME COLUMN valor_fora TO valor")
tentar("SELECT valor FROM conta")
```

O primeiro comando falhou: o SQLite não deixa apagar uma coluna que um gatilho cita. É uma boa recusa. **A ordem de contrair é a inversa da de expandir:** primeiro os gatilhos, depois a coluna.

Depois, em vez de apagar, o programa **mudou o nome** da coluna. Para quem ainda lia `valor`, o efeito é idêntico ao de apagar: um erro imediato, com nome e endereço. Para a equipe, a diferença é enorme: devolver o nome leva um instante, e os dados estão lá. Deixe assim por um ciclo completo do negócio, um fechamento, uma declaração anual. Só então apague.

O defeito do método é proposital: ele transforma um leitor esquecido em um erro. Faça em horário de gente acordada, com alguém pronto para devolver o nome. E avise antes. Achar leitores por meio de falha é o último recurso, depois de procurar no código, no registro de consultas e com as pessoas.

## Cada tipo de mudança tem a sua armadilha
As três fases são as mesmas. O que muda é o que se põe no meio e onde se tropeça.

| Mudança | Expandir | O que mantém as duas em dia | Onde se tropeça |
|---|---|---|---|
| Mudar o nome da coluna | Coluna nova | Cópia igual, nos dois sentidos | Índices, regras e permissões não vão junto |
| Mudar o tipo | Coluna nova com o tipo novo | Conversão com regra única | Valores que não convertem; arredondamento |
| Tornar obrigatória | Regra que vale só para o novo | Preencher o passado | Um programa velho ainda grava vazio |
| Separar um campo em dois | Duas colunas | Juntar é certo, separar é palpite | Nomes, endereços e códigos fora do formato |
| Um valor vira vários | Tabela filha | O antigo vê o primeiro | O velho grava um e apaga os outros |
| Dividir uma tabela | Tabela nova com a mesma chave | Gravar nas duas na mesma transação | Consultas que juntavam tudo de graça |
| Juntar duas tabelas | Colunas novas na que fica | Decidir quem vence no conflito | A mesma pessoa com dois cadastros |
| Proibir repetição | Índice construído sem barrar gravações | Limpar os repetidos antes | Alguém grava um repetido durante a limpeza |
| Trocar a chave primária | Coluna nova com índice único | As tabelas filhas ganham a chave nova também | Cada tabela que aponta repete o processo |

A quinta linha merece um aviso. O programa velho vê um telefone, salva a ficha e destrói os outros dois que o novo tinha cadastrado. A aula [aula:paralela] mostra o problema com código e dá a regra: a forma antiga nunca grava o registro inteiro a partir do que ela enxerga.

A última linha explica por que a troca de chave é temida. Cada tabela filha é uma migração completa, e elas precisam terminar antes que a chave velha saia. Conte as filhas antes de prometer data.

## Uma visão no lugar da coluna
Quando muda **só o nome**, há um atalho. Troque o nome da tabela e ponha uma visão com o nome antigo, tudo em uma transação. A primeira passada citou essa opção. Veja até onde ela vai.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE conta (id INTEGER PRIMARY KEY, valor TEXT);
INSERT INTO conta VALUES (1, '10.50');

BEGIN;
ALTER TABLE conta RENAME TO fatura;
CREATE VIEW conta AS SELECT id, valor FROM fatura;
CREATE TRIGGER conta_i INSTEAD OF INSERT ON conta BEGIN
  INSERT INTO fatura (id, valor) VALUES (NEW.id, NEW.valor);
END;
COMMIT;
""")
db.execute("INSERT INTO conta (id, valor) VALUES (2, '7.25')")
db.execute("INSERT INTO fatura (id, valor) VALUES (3, '4.00')")
print("versão velha lê:", db.execute("SELECT * FROM conta").fetchall())
print("versão nova lê: ", db.execute("SELECT * FROM fatura").fetchall())
try:
    db.execute("UPDATE conta SET valor = '8.00' WHERE id = 1")
except sqlite3.OperationalError as erro:
    print("velha altera:", erro)
```

As duas versões leem o mesmo dado, sem cópia, sem preenchimento e sem risco de divergência. A inserção pelo nome velho funcionou porque há um gatilho que a desvia. A alteração, não: ninguém escreveu o gatilho dela, e o SQLite trata visão como leitura. Seriam três gatilhos, um para cada verbo. Outros bancos aceitam gravar em visões simples sem ajuda.

A vantagem é grande: **um dado só**. A visão não resolve o caso dos centavos porque ali a forma muda, e a versão velha grava um texto que precisa ser convertido antes de entrar. E ela tem um custo de longo prazo. A visão é tão invisível que ninguém sente falta de removê-la, e anos depois há visões sobre visões. Use-a com data de saída, como qualquer outra expansão.

A ideia de manter várias versões do esquema por meio de visões e traduções automáticas é uma linha de pesquisa inteira; [aula:reversivel] apresenta o protótipo de Dresden que vai mais longe nela.

## Quando o passado não pode ser reescrito
O preenchimento supõe que dá para voltar às linhas antigas e mudá-las. Há dados em que isso é proibido ou não faz sentido: um registro de eventos que só cresce, arquivos entregues a um órgão, uma trilha de auditoria. A mudança de forma continua necessária. O que muda é **onde** a conversão acontece.

Michiel Overeem e colegas entrevistaram 25 engenheiros sobre 19 sistemas que guardam eventos e acharam cinco táticas em uso [@overeem2021, p. 1]. Lidas com o vocabulário desta aula, elas ocupam lugares diferentes da mesma escada.

- **Forma frouxa:** quem lê ignora o que não conhece e tolera o que falta. É a expansão sem mais nada.
- **Versão no registro:** cada evento diz em que forma foi escrito. É a informação que o teorema da parte "Veja rodar" mostrou faltar.
- **Converter na leitura:** uma função leva a forma antiga à nova no momento de ler. O preenchimento nunca acontece; é refeito a cada leitura.
- **Alterar no lugar:** é o preenchimento desta aula, e quem o usa abre mão de um registro imutável.
- **Copiar convertendo:** tudo vai para um registro novo, na forma nova. É a tabela fantasma.

As duas mais usadas pelas pessoas entrevistadas foram copiar convertendo, citada por 14, e converter na leitura, por 12 [@overeem2021, p. 14]. A conversão na leitura tem um custo que cresce em silêncio: com os anos há uma pilha de funções, e cada leitura do passado atravessa todas.

A comparação ensina algo sobre a tabela comum. **Preencher é uma escolha**, e não uma obrigação. Se 95% das linhas antigas nunca mais serão lidas, converter na leitura pode sair mais barato, com uma condição: a versão velha do código de conversão fica para sempre. Quem escolhe não preencher escolhe nunca contrair por completo. A aula [aula:sourcing] trata do registro de eventos por inteiro.

# quebre
## Cinco paradas, lidas lado a lado
A falha da primeira passada, renomear de uma vez, é a mais visível. As que chegam aos relatórios públicos são outras. Todas estas foram contadas pela própria empresa, o que dá detalhe e pede cautela: ninguém de fora conferiu.

| Quem e quando | O que fizeram | O que travou | O que o teste não viu |
|---|---|---|---|
| GoCardless, texto atualizado em 2024 | Chave estrangeira nova, em tabelas sem uso | A tabela **referenciada**, muito usada, por cerca de 15 s | Uma leitura longa bem na hora |
| Pulumi, 2023 | Mudança de chaves estrangeiras | Todas as conexões, por 24 min; 74,7% dos pedidos falharam | A cópia da tabela com tráfego real |
| Honeycomb, relato de 2024 | Lista de valores permitidos | O banco compartilhado, sem conexões | A tabela inteira reescrita |
| GitHub, 2021 | A troca de nome no fim de uma migração longa | Cópias de leitura em impasse, por 2 h 50 min | O último segundo de semanas de trabalho |
| Basecamp, 2018 | Nada; o número acabou | Só leitura por quase 5 h | O contador chegando ao teto |

As fontes são [@gocardless2024], [@pulumi2023], [@honeycomb2024], [@github2021] e [@basecamp2018].

Olhe a última coluna de cima a baixo. **Em nenhum caso o comando estava errado.** Ele fazia o que devia. O que faltou foi volume, concorrência ou tempo, e nenhum dos três existe no computador de quem escreve a mudança. A Pulumi tinha testado em vários ambientes e passado por revisão. A Honeycomb tinha aplicado em pelo menos quatro ambientes antes. Mais uma revisão do mesmo tipo não acharia nada.

A linha da GoCardless guarda um detalhe que engana gente experiente. As tabelas que mudaram não eram usadas pelo programa. A chave estrangeira, porém, precisa de uma trava também na tabela para a qual aponta. No PostgreSQL 19, a trava pedida nas duas tabelas é mais fraca do que a do relato: barra quem grava, e não quem lê [@pgalter19]. O estrago diminuiu, e a pergunta continua: *que outras tabelas este comando segura?*

A linha da GitHub corrige um otimismo desta aula. A ferramenta deles é feita para não travar, e as migrações grandes levam semanas. O problema veio no instante da troca de nomes, quando parte das cópias de leitura entrou em impasse; ao tentar voltar, algumas caíram de novo com a carga. A equipe preferiu tirar tráfego e proteger os dados a manter o site no ar [@github2021]. **Todo método tem um instante final, e o instante final é o que menos se ensaia.** Uma das correções que eles anunciam é dividir o banco, para rodar cada migração primeiro em um pedaço só. É um canário para mudança de tabela, e a aula [aula:coorte] mostra como escolher esse pedaço.

## A mudança que marcou a própria data
O caso da Basecamp é de outro tipo. Uma tabela de acompanhamento usava um inteiro de 32 bits como número da linha. O maior valor possível é 2.147.483.647. Em uma manhã de novembro de 2018, chegou-se a ele, e nenhuma linha nova entrou. A correção, trocar por um inteiro maior, foi diagnosticada em oito minutos. Rodar a mudança e conferir os bancos levou o resto das quase cinco horas [@basecamp2018].

A própria empresa conta que o assunto era conhecido: a ferramenta que ela criou tinha passado a usar o inteiro maior dois anos antes.

A lição é sobre **quem escolhe o dia**. Trocar um tipo é a mudança desta aula: coluna nova ao lado, cópia, preenchimento, troca. Feita com folga, são semanas tranquilas. Feita com o contador no fim, é uma parada. A conta que avisa cabe em uma linha. Se faltam 247 milhões de números e entram 2 milhões por dia, faltam cerca de 124 dias, e menos se o movimento cresce. Rode essa conta uma vez por mês para todas as tabelas grandes e coloque um alarme em 60%.

Há contadores escondidos em outros lugares: um código de duas letras, um campo de data com ano de dois algarismos, um valor em centavos que cabia em 32 bits quando ninguém transferia mais de 21 milhões. **Toda coluna tem um teto. Quem não o conhece terá a data marcada por ele.**

## Quando a pressa vem do medo de culpar alguém
Fred Hebert, da Honeycomb, escreveu sobre o que veio depois da parada, e o texto dele vale mais que a lista de comandos proibidos. A primeira reação foi procurar quem não sabia: a pessoa que escreveu, as que revisaram, a regra que chamou as revisoras erradas. Ele sustenta que o erro é uma explicação montada depois, e que o jeito de contar a história decide o conserto que se faz [@honeycomb2024].

Se a história é "faltou conhecimento", o conserto é treinamento, e o próximo banco vai surpreender alguém treinado. Se a história é "a ferramenta deixa passar uma mudança perigosa sem avisar", o conserto é um **verificador automático** que lê o comando antes. Foi o caminho deles, e também o da Pulumi, que passou a exigir de toda mudança a declaração de como ela trava, conferida por uma ferramenta [@pulumi2023].

Há um limite. Um verificador conhece os padrões de ontem. O próprio Hebert avisa que redes de proteção dão confiança que pode ser falsa. Por isso as duas defesas desta aula se somam: o verificador reduz a chance, e o tempo limite para obter a trava reduz o estrago quando ele falha.

## Quanto disso é comum
Os casos são chamativos e não dizem a frequência. Dois estudos ajudam.

De Jong e colegas reproduziram onze meses de mudanças de uma empresa holandesa de tecnologia: 95 pacotes, com 532 operações, cerca de dois por semana. Em **35 dos 95**, havia operação que bloquearia uma tabela em uso, na versão que testaram [@dejong2017, p. 7-8]. No sistema brasileiro estudado por Silva, com 1.499 operações em 72 meses, quase todo mês com mudança tinha ao menos uma capaz de bloquear; a aula [aula:reversivel] traz os números.

São duas empresas. A versão do banco mudou, e parte do que bloqueava deixou de bloquear. O que os dois estudos sustentam é modesto e útil: **a operação perigosa não é rara, e não está nas mudanças que a equipe acha importantes**. Está na rotina.

Há também o que acontece com o código. Dongmei Qiu, Bixin Li e Zhendong Su acompanharam dez aplicações abertas e acharam, em média, 65 alterações elementares de esquema por versão publicada [@qiu2013, p. 129]. Expandir e contrair em três fases, para cada uma, seria inviável. O método é para as mudanças destrutivas em tabelas que alguém usa agora. Saber separar as duas é metade da habilidade.

## A contração que nunca vem
O risco mais comum das três fases é ficar em duas. Danilo Sato avisa, no texto que deu nome ao padrão, que sem contrair você pode terminar pior do que começou [@sato2014].

Veja o que sobra quando o projeto acaba na fase 2. Duas colunas com o mesmo significado, e cada pessoa nova pergunta qual é a certa. Quatro gatilhos que ninguém lembra de ter escrito. Uma gravação mais lenta para sempre. E o pior: relatórios novos lendo a coluna **velha**, porque foi a primeira que a pessoa achou. A cada mês, contrair fica mais caro, porque a coluna velha ganha leitores.

Quando a coluna guarda dado pessoal, há mais um motivo, e ele está em lei. A Lei Geral de Proteção de Dados limita o tratamento ao mínimo necessário para a finalidade e manda eliminar os dados quando o tratamento termina, com exceções como o cumprimento de obrigação legal [@lgpd, art. 6º, III, e art. 16]. Uma coluna velha com o endereço completo, que nenhum programa usa, é uma cópia sem finalidade. Se um dia alguém pedir para ver ou apagar os próprios dados, a equipe vai atender pela coluna nova e esquecer a outra. A leitura é da aula; a decisão sobre prazo e exceção é de quem responde pela proteção de dados na sua organização.

Existe também o erro contrário, contrair cedo demais por confiar em uma contagem curta. Zero leituras em 30 dias diz pouco sobre um processo mensal e nada sobre um anual. A pergunta certa não é "há quantos dias ninguém lê?". É "qual é o ciclo mais longo deste negócio, e ele já passou inteiro desde que a contagem começou?". Em uma escola, é o ano letivo. Em uma cooperativa de energia, o reajuste anual. Em um tribunal, pode ser maior que a carreira de quem fez a pergunta, e então a coluna velha vai para um arquivo, com descrição, em vez de ser apagada.

Três hábitos ajudam. Abra a tarefa de contrair **no mesmo dia** da de expandir, com data e nome. Marque a coluna velha no próprio banco, com um comentário que diz a substituta e a data. E feche a torneira: um teste que falha quando um código novo cita a coluna velha. A conta de por que a torneira vem antes do balde está em [aula:paralela].

## A festa foi na fase 2
Falta dizer **por que** a contração não vem. Raramente é esquecimento. Veja uma rede fictícia de bicicletas de aluguel, em que cada pessoa agiu bem.

A tabela `viagem` guardava `minutos`, cortados para baixo. O serviço passou a precisar de `segundos`. Em fevereiro, a equipe de Tarsila expandiu, preencheu, pôs os gatilhos e mudou o aplicativo para a coluna nova. Sem parada nenhuma. A diretora Honória deu à equipe o prêmio do trimestre, e em março todos já estavam no mapa de estacionamentos.

Em outubro, 312 pessoas foram cobradas em R\$ 5 depois de o site dizer que a viagem seria de graça. A gratuidade vai até 30 minutos. Uma viagem de 30 minutos e 40 segundos tem `minutos` igual a 30 e `segundos` igual a 1.840. Eugênio, contratado em agosto, fez a tela do site e usou a coluna de nome mais claro. O programa de cobrança usava a outra. O valor foi de R\$ 1.560. A desconfiança custou mais.

### Três "agora não", todos razoáveis
Entre março e outubro, a tarefa de contrair foi adiada três vezes. Ninguém escondeu.

Quem pediu para esperar foi Amparo. Ela responde pelo relatório mensal à prefeitura, com catorze consultas que leem `minutos`. Em março havia auditoria. Em junho, o fechamento do semestre. Em setembro, a renovação do contrato. Se o relatório atrasa, a multa e o telefonema chegam a **ela**. A coluna velha não lhe dá trabalho nenhum. A nova lhe daria uma semana.

Tarsila aceitou os três pedidos, com alívio. Contrair não aparece em lugar nenhum da avaliação da equipe. O mapa aparece.

Eugênio achou que a culpa era dele. Na revisão, ninguém lhe disse que havia duas colunas, porque todos na sala já sabiam.

### A conta que faltava na conversa
Há três caminhos defensáveis.

**Deixar as duas, e escrever isso.** Custa um comentário no banco e um teste que barra código novo com `minutos`. Protege Amparo e o mapa. Mantém os gatilhos para sempre, e a próxima pessoa nova.

**Marcar a data e avisar.** Em 30 de novembro a coluna sai. Tarsila cumpre o plano, e o relatório de dezembro é problema de Amparo. É a saída que mais parece disciplina, e a que transfere a conta inteira para quem não pediu a mudança.

**Pagar a contração.** As catorze consultas levam cerca de 28 horas, ou três dias e meio. Mais dois dias e meio para gatilhos, nome e testes. São **seis dias** de alguém da equipe de Tarsila, sentado ao lado de Amparo, com os dois relatórios comparados por um mês. Preço: o mapa de estacionamentos sai duas semanas depois.

Tarsila escolheu o terceiro e levou a data nova a Honória antes que ela a descobrisse. Amparo pôs uma condição, "a coluna muda de nome no dia 2, e não no dia 28", porque o relatório fecha no fim do mês. A condição entrou no plano. Era a informação que nenhum dos três adiamentos tinha produzido, porque a pergunta feita a ela era sempre "pode ser agora?".

::: exercicio A tarefa que nasce no primeiro dia
Volte a fevereiro. Escreva a tarefa de contração que Tarsila deveria ter aberto no dia da expansão, em até seis linhas. Ela precisa sobreviver à mudança de equipe.
:::
::: solucao
Uma versão: "Retirar `viagem.minutos`. Dona: Tarsila, mesmo se mudar de projeto; na saída dela, quem herda assina aqui. Quem lê hoje: cobrança, site e as 14 consultas do relatório da prefeitura (Amparo). O que oferecemos a ela: três dias e meio de uma pessoa nossa, em abril, depois da auditoria. Muda de nome na primeira semana do mês, nunca no fechamento; apagada após um semestre fechado. Até lá, código novo com `minutos` falha no teste, e o comentário da coluna diz qual usar. A expansão só conta como entregue quando esta tarefa fechar."

**Correção, de 0 a 5.** Tem dona que sobrevive à troca de projeto (1). Lista quem lê, com nome (1). Oferece trabalho a quem vai perder, em vez de só avisar (1). Escolhe a data pelo ciclo de quem lê (1). Impede leitores novos enquanto espera (1). "Remover coluna antiga quando possível" vale zero.
:::

### Retirar também precisa ser lembrado
Adrien Fillon e colegas pediram ideias de melhoria a 477 adultos na França. Vieram 1.155 ideias de acrescentar e 297 de tirar. Um lembrete, "você também pode retirar coisas", aumentou a fatia de quem propôs alguma retirada [@fillon2025]. É um experimento com ideias, e não com bancos. Ele explica por que ninguém propõe a contração. Não explica por que ela, já proposta, foi adiada três vezes. Isso é questão de quem ganha e quem paga.

A Meta levou a retirada para uma máquina. O sistema dela procura dados sem uso, avisa a equipe dona, bloqueia leituras e gravações por um tempo, como ensaio, e só então apaga. **Não espera a equipe confirmar.** Segundo a empresa, foram 12,8 milhões de tipos de dado em um ano [@meta2023]. O relato é de quem construiu a ferramenta. E ela só age quando não há mais uso. Amparo usava. Nenhum robô teria feito a conversa que faltou.

**Um degrau acima.** Uma principal mede migrações pela data em que o antigo saiu, e pergunta por mês quantas colunas estão "quase prontas". Honória olha para o prêmio de fevereiro. Ela festejou a fase 2, e a organização entendeu que o trabalho terminava ali. Nada no pedido dela dizia que alguém pagaria seis dias por uma coisa que os clientes nunca veriam. As 312 cobranças vieram dessa omissão, e não da tela de Eugênio.

## Quando duas pessoas mudam a mesma tabela
As três fases supõem uma mudança por vez. Com duas equipes, elas se cruzam. Na segunda-feira, a equipe de contas expande `conta` para ter `centavos`. Na quarta, a equipe de cobrança copia a estrutura da tabela para um arquivo histórico e leva junto as duas colunas e **os gatilhos**. Na outra semana, a equipe de contas contrai. O histórico ficou com uma coluna que ninguém explica e um gatilho que falha.

Há um problema mais grave: a escada só garante vizinhas. Se a mudança A está no degrau v3 e a mudança B exige publicar uma versão que saiu do ramo de v1, as duas se encontram duas etapas atrás uma da outra. É a hipótese do teorema da corrente, quebrada por calendário e não por máquina atrasada.

Três combinados evitam a maior parte disso. **Uma mudança destrutiva em andamento por tabela**, com o estado visível em um lugar que as duas equipes leem. **Cada mudança sabe em que degrau está**, e a publicação recusa pular um. E **quem começa termina**: a mudança pertence a uma pessoa até a contração, mesmo que o projeto acabe antes. Quando a tabela é de muitos sistemas, o combinado precisa de alguém com autoridade sobre ela; [aula:bancocomum] e [aula:soa] mostram o que acontece quando esse alguém não existe.

## O teste que quase ninguém roda
O teste comum confere a versão nova sobre o esquema novo. Durante a convivência, essa é a combinação que menos preocupa. A tabela mostra o que falta.

| Programa | Esquema e dados | Quem costuma testar |
|---|---|---|
| Velho | Velho | A equipe, há meses |
| Novo | Novo, criado do zero | O teste automático |
| **Velho** | **Expandido, com dados gravados pelo novo** | Quase ninguém |
| Novo | Expandido, com dados antigos sem preencher | Quase ninguém |
| **Velho** | **Depois de a nova versão ter sido desfeita** | Ninguém |

A terceira linha é a convivência. A quinta é a volta: o programa velho encontra linhas que o novo gravou, e ele nunca viu nada parecido. Yongle Zhang e colegas estudaram 123 falhas reais de atualização em oito sistemas distribuídos muito usados, e construíram um verificador que procura formatos de dados incompatíveis entre versões [@zhang2021]. O tipo de defeito que eles perseguem só aparece quando uma versão lê o que a outra escreveu.

O jeito barato de cobrir as linhas do meio é reaproveitar o que já existe. Pegue os testes da versão **que está em produção**, aplique o esquema expandido, semeie com linhas gravadas pela versão nova e rode os testes velhos. Se passam, a volta é possível. Se falham, você descobriu na terça-feira o que descobriria na madrugada. Ponha esse passo na esteira de publicação: toda mudança de esquema roda os testes de **duas** versões do programa.

## Quem paga a janela noturna
A alternativa à convivência é parar o serviço de madrugada, e ela costuma ser apresentada como a opção barata. Barata para quem?

De um lado, quem trabalha: a troca feita às três da manhã é feita por gente com sono, em um horário em que ninguém mais atende o telefone. Do outro, quem usa: a madrugada de uma cooperativa de energia é a hora do hospital, do porteiro e da enfermeira que paga a conta na volta do plantão. No exemplo de Silva, não havia madrugada nenhuma, porque havia funcionários em outros fusos [@silva2023esquema, p. 11].

O método desta aula permite fazer cada passo em uma terça-feira às dez da manhã, com a equipe inteira acordada e volta em minutos. **Trabalhar no horário comercial não é luxo; é medida de segurança.** Este juízo é da aula, e não de um dos estudos citados.

## O que não encontramos
Não achamos, nesta busca, estudo que compare o número de incidentes de equipes que usam as três fases com o de equipes que param o serviço. Também não achamos medida de quantas contrações ficam por fazer. Os relatos públicos têm um viés claro: escreve quem tem equipe de comunicação e orgulho do conserto. A parada da empresa pequena, resolvida às pressas e nunca contada, não está em lugar nenhum.

# agora
## O roteiro da troca, preenchido
Este é o plano da Cooperativa Luz do Vale, fictícia, para `valor` virar `centavos`. As datas são inventadas. Copie as colunas, e não os números.

| Dia | Passo | Pronto quando | Se der errado |
|---|---|---|---|
| 0 | Procurar quem usa `valor`: código, consultas dos últimos 90 dias, relatórios, planilhas | Lista com nome de cada dono | Não comece |
| 3 | Consertar `SELECT *` e `INSERT` sem colunas | Busca no código devolve zero | |
| 7 | Criar a coluna, com limite de 2 s para a trava | Coluna existe | Tentar de novo em 5 min |
| 8 | Publicar v2, que grava as duas | Nenhuma máquina com v1, incluída a de reserva | Voltar para v1 |
| 10 | Preencher em lotes, com pausa | `sem_nova` = 0 | Parar; retomar pela marca |
| 11 a 24 | Conferir todo dia | 14 dias de zero em tudo | Achar quem grava só uma |
| 25 | Publicar v3, que lê a nova | Conta e boleto iguais aos de ontem | Voltar para v2 |
| 26 a 60 | Esperar um fechamento e uma leitura de medidores | Nenhuma diferença | Voltar para v2 |
| 61 | Publicar v4, que só grava a nova | Último ponto barato já passou, e isso está escrito | Preencher ao contrário |
| 65 | Mudar o nome de `valor` para `valor_fora` | 30 dias sem erro | Devolver o nome |
| 95 | Apagar | Cópia de segurança restaurada em teste | |

Note onde está o tempo. Os comandos somam minutos. A espera soma três meses. Ela não é preguiça: é o intervalo em que os leitores raros aparecem.

## Exercícios
::: exercicio 1. Expansão ou destruição?
Diga se cada mudança, sozinha, pode quebrar uma versão velha do programa: (a) criar uma tabela nova; (b) criar uma coluna opcional; (c) criar uma coluna obrigatória sem valor padrão; (d) alargar um texto de 50 para 100 letras; (e) criar um índice que proíbe repetição; (f) acrescentar um valor à lista de situações permitidas.
:::

::: solucao
(a) Não. (b) Quase não: quebra quem insere sem listar colunas ou lê por posição.

(c) Sim. A versão velha não envia a coluna, e a inserção é recusada.

(d) O banco aceita; o programa velho pode não aceitar. Se ele reserva 50 espaços na tela ou no arquivo, corta ou falha ao **ler**.

(e) Sim. A versão velha pode gravar repetidos que antes passavam.

(f) Sim, na leitura. Ninguém velho sabe o que fazer com a situação nova. O banco expandiu; o significado, não. A saída é ensinar todas as versões a ler o valor antes de alguém gravá-lo.
:::

::: exercicio 2. A escada para separar um campo
A coluna `nome` guarda "Iara Souza" e vai virar `primeiro` e `resto`. Escreva as quatro versões, com o que cada uma grava e lê. Depois diga o que muda em relação ao caso dos centavos.
:::

::: solucao
v1 grava e lê `nome`. v2 grava as três e lê `nome`. v3 grava as três e lê `primeiro` e `resto`. v4 grava e lê só as novas.

O que muda é a tradução. De centavos para texto há uma resposta. De "Maria das Dores Lima" para primeiro e resto, há palpites: não há regra que acerte todos os nomes. O preenchimento automático erra em silêncio. Preencha, marque as linhas como "não confirmado" e peça à própria pessoa que confirme na próxima visita. A volta, juntar os dois, existe se você combinar o espaço entre eles.
:::

::: exercicio 3. O limite certo
Uma tabela recebe 200 consultas por segundo. O programa tem 300 conexões. Relatórios de até 5 minutos ocupam a tabela 30% do tempo. Escolha o limite da trava e estime o efeito.
:::

::: solucao
As conexões acabam em $300/200 = 1{,}5$ segundo. O limite tem de ficar abaixo disso, com folga: 0,5 segundo.

Pela fórmula, com $u = 0{,}3$: tentativas esperadas, $1/0{,}7 \approx 1{,}4$. Pedidos que esperam por falhas: $200 \times 0{,}5 \times 0{,}3/0{,}7 \approx 43$, cada um por até meio segundo. As tentativas só são independentes se houver intervalo longo entre elas. Repetir a cada segundo durante um relatório de 5 minutos é tentar 300 vezes contra a mesma parede. Espere alguns minutos entre uma e outra.
:::

::: exercicio 4. Ache o defeito no roteiro
Uma equipe escreveu: "1. criar a coluna; 2. preencher tudo; 3. publicar a versão que grava as duas; 4. publicar a que lê a nova". O teste passou. O que acontece em produção?
:::

::: solucao
Entre os passos 2 e 3, a versão velha continua gravando só `valor`. As linhas novas nascem vazias em `centavos`, e as alteradas ficam com o valor antigo. No teste ninguém gravava entre um passo e outro.

As vazias são fáceis de achar. As **alteradas** são o perigo: têm um número em `centavos`, com cara de certo. Um segundo preenchimento com `WHERE centavos IS NULL` não as encontra. Troque a ordem dos passos 2 e 3. Se já aconteceu, compare as duas colunas em todas as linhas, com a consulta de conferência.
:::

::: exercicio 5. Prova: a escada mínima
Uma versão é um par: o conjunto de colunas que grava e **uma** coluna que lê. Há alterações e não há gatilho. Prove que todo caminho de v1 = ({a}, a) até v4 = ({b}, b), em que versões consecutivas convivem, tem ao menos duas versões no meio.
:::

::: solucao
Duas versões convivem somente se cada uma grava a coluna que a outra lê; senão, uma alteração feita por uma ficaria invisível para a outra.

v1 e v4 não convivem, porque v1 não grava b, que v4 lê. Logo há ao menos uma no meio. Suponha que seja só uma, X, que lê $c$. Por conviver com v1, a coluna $c$ é gravada por v1: $c = a$. Por conviver com v4, $c$ é gravada por v4: $c = b$. Contradição, porque $a \neq b$. São necessárias duas, e a escada mostra que duas são suficientes quando elas gravam as duas colunas e leem, na ordem, a e b.

Este resultado supõe leitura de uma coluna só. O teorema da parte "Veja rodar" cobre a versão que olha as duas.
:::

## Um caso de qualificação: o prontuário de medidores
A Luz do Vale tem outra tabela, `leitura`, com 900 milhões de linhas. Cada linha guarda `medidor`, um texto de 12 letras que mistura três coisas: região, ano e número. Ela precisa virar três colunas. Dados do caso, todos inventados:

- 600 gravações por segundo no pico, das 8h às 11h; 50 por segundo à noite.
- Três sistemas gravam: o da cooperativa, o do aplicativo dos leituristas, que só atualiza quando a pessoa abre a loja, e um arquivo diário de uma empresa parceira.
- 11% dos textos fogem do formato. Ninguém sabe por quê.
- Um relatório para o regulador lê `medidor` uma vez por ano, em março. Hoje é outubro.
- O disco tem 30% livre. O banco permite pausar um processo externo, e não um gatilho.
- A diretoria quer terminar antes do Natal.

Proponha o plano: onde mora a cópia, como tratar os 11%, em que ponto a volta deixa de ser barata, quando contrair, e a resposta à diretoria.

::: solucao
Há mais de um plano defensável. Estes são os pontos que uma boa resposta enfrenta.

**Quem grava por fora decide o lugar da cópia.** O aplicativo dos leituristas terá versões velhas por meses, e a parceira manda o formato antigo até o contrato mudar. A escada de versões exige controlar todas as versões, e aqui ninguém controla. A tradução precisa morar no banco, por gatilho, ou na porta de entrada, se todos passarem por uma. A resposta "v2 grava as duas" perde pontos aqui.

**Os 11% vêm antes de qualquer comando.** Uma semana de investigação: agrupe os textos por formato e conte. É provável que haja histórias diferentes, como medidores antigos, digitação e outra parceira. Defina para cada grupo uma regra ou a marca "sem tradução", e **guarde `medidor` nas linhas marcadas**. Quem propõe colunas novas obrigatórias desde o início vai barrar 11% das gravações.

**Gatilho com 600 gravações por segundo pede medida.** Rode em uma cópia com tráfego parecido e anote o pior tempo. Se sair da meta, use um processo que lê o registro de alterações, com atraso conhecido.

**Preenchimento à noite.** Lotes de 5 mil são 180 mil lotes. Com meio segundo por lote e pausa, dá cerca de 25 horas; em noites de 8 horas, pouco mais de três noites. O gargalo não é o preenchimento.

**O disco.** Três colunas novas em 900 milhões de linhas ocupam espaço, e em bancos que guardam a versão antiga da linha a tabela pode inchar durante o preenchimento. Meça com 1% das linhas antes. Tabela fantasma, que copia tudo, provavelmente não cabe em 30%.

**Contrair só depois de março**, com o relatório do regulador já lendo as colunas novas e comparado com o do ano anterior. A volta barata acaba quando algum sistema gravar uma região que o texto de 12 letras não representa.

**A resposta à diretoria.** "Antes do Natal, as telas da cooperativa usam as colunas novas. A coluna velha fica até abril, porque o relatório de março é a prova que falta." Entregar valor cedo e contrair tarde são compatíveis.

**Critérios de correção (10 pontos).** Lugar da cópia justificado por quem grava: 2. Plano para os 11%, com guarda do original: 2. Ordem certa entre cópia e preenchimento: 1. Trava com limite e medida de pior tempo: 1. Fronteira da volta nomeada: 1. Leitor anual tratado: 1. Conta do preenchimento e do disco: 1. Resposta à diretoria que separa uso de contração: 1.
:::

## Para usar na segunda-feira: sete perguntas
1. Quem lê e quem grava esta tabela hoje, incluindo o que roda uma vez por ano?
2. Existe `SELECT *` ou `INSERT` sem colunas no caminho?
3. Este comando reescreve a tabela, **nesta versão** do banco? Que outras tabelas ele trava?
4. Qual é o limite de espera pela trava, e ele é menor que o tempo que as conexões aguentam?
5. A cópia das gravações novas começa **antes** do preenchimento?
6. Qual passo é o último com volta barata, e quem autoriza passar dele?
7. Em que data a coluna velha sai, e quem é o dono dessa tarefa?

::: experimento Veja a fila no seu banco
Em um banco de teste, abra três conexões. Na primeira, comece uma transação e leia uma tabela, sem terminar. Na segunda, tente acrescentar uma coluna. Na terceira, leia a mesma tabela e anote quanto espera. Repita com um limite curto na segunda. Leva dez minutos, e a equipe nunca mais discute se o limite é necessário.
:::

## Uma pesquisa pequena e viável
**Pergunta.** Em projetos abertos, quantas expansões são contraídas, e em quanto tempo?

**Método.** Colete projetos com arquivos de migração numerados. Procure pares: uma coluna criada e, na mesma tabela, outra apagada depois, com nome ou uso parecido. Confira à mão uma amostra. Trate as que ainda não foram contraídas como tempo em aberto, e não como zero, com análise de sobrevivência.

**Dado.** O histórico público dos projetos. Vassiliadis e outros já publicaram coleções de históricos de esquema que servem de ponto de partida; veja as obras em [aula:migracao].

**Ameaças.** Nome parecido não garante mesmo sentido. Projeto aberto raramente roda com duas versões no ar, então talvez nem precise de fases. O histórico mostra a decisão no código, e não o dia em que ela chegou à produção.

# lembrar
## O que está firme e o que ainda se discute
**Provado, dentro das hipóteses:** sem gatilho, são precisas duas versões intermediárias; a mesma versão não serve aos dois lados quando há alterações; a corrente de estados protege se ninguém fica duas etapas atrás.

**Observado e repetível na sua máquina:** uma mudança que espera barra quem chega depois; um `INSERT` sem lista de colunas quebra na expansão; o preenchimento sem guarda grava valor vencido.

**Medido em estudos pequenos:** cerca de um terço dos pacotes de mudanças de uma empresa tinha operação bloqueante, na versão testada; os comandos em passos reduzem muito a espera, com exceção de criar chave primária, que passou de 4 segundos nos dois testes de alteração e exclusão [@silva2023esquema, p. 58-59].

**Contado por quem viveu:** as cinco paradas. Ensinam o mecanismo e não a frequência.

**Muda com a versão:** qual comando reescreve a tabela. Nunca responda de memória.

## Três discussões abertas
**A convivência devia ser trabalho do banco?** A posição desta aula é que a equipe administra as fases. Há quem ache isso um atraso. Souvik Bhattacherjee e colegas construíram um banco em que a mudança é lógica e imediata, mesmo quando incompatível: o esquema novo vale já, e cada linha é convertida quando alguém a toca, com garantia de converter cada uma exatamente uma vez [@bhattacherjee2021]. Zhilin Zeng e colegas levaram a ideia a bancos distribuídos, com um argumento contra a corrente do Google: esperar o preenchimento de todas as linhas atrasa a chegada do esquema novo [@zeng2024, p. 1-2]. A dúvida que sobra é a desta aula: se a versão velha do programa ainda está no ar, um esquema que muda de uma vez a derruba.

**Os comandos de mudança deviam ser transações comuns?** Tianxun Hu, Tianzheng Wang e Qingqing Zhou propõem tratar a mudança de esquema como uma alteração de dados que atinge a tabela inteira, usando o controle de versões que o banco já tem. Eles criticam as soluções atuais por acumularem casos especiais que mudam a cada versão do produto [@hu2022, p. 1-2]. É exatamente o que a tabela de de Jong mostrou. O protótipo deles funciona em memória, em laboratório. Enquanto isso não chega ao seu banco, os casos especiais são seus.

**Ferramenta ou disciplina?** QuantumDB, de de Jong e colegas, mantém duas versões do esquema sozinha, e deu conta de 61 dos 95 pacotes sem ajuda [@dejong2017, p. 8]. Boa parte dos outros 34 misturava estrutura com conversão de dados. É a parte que nenhuma ferramenta adivinha: o que "11% fora do formato" quer dizer.

## O que faria esta aula mudar de conselho
Se o seu banco passar a acrescentar, trocar tipo e apagar sem trava longa, com volta garantida pelo fornecedor, metade da parte "Veja rodar" vira história. A outra metade fica: duas versões do programa continuarão no ar ao mesmo tempo. Um estudo mostrando que paradas curtas e avisadas causam menos dano que semanas de convivência, em sistemas pequenos, também mudaria a nossa recomendação para eles. Suspeitamos que seja verdade em muitos casos.

## Se você guardar quatro frases
O esquema muda em um salto, o programa muda aos poucos e os dados mudam linha a linha; o plano existe porque os três não batem juntos.

Primeiro garanta as gravações novas, depois acerte o passado, e só então mude quem lê.

Uma mudança que espera para o sistema tanto quanto uma que demora; dê a ela um limite.

Aposente a coluna antes de apagá-la, e marque a data no dia em que criar a outra.
