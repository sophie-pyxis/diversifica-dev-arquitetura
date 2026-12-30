# ideia
## Padrão é o que acontece quando ninguém decide
A frase da aula tem duas metades, e a que manda é a segunda: **até alguém autorizar**. Ninguém está dizendo que produção não muda. Está dizendo o que vale nos minutos em que ninguém pensou no assunto, que são quase todos.

::: definicao Leitura por padrão
Um ambiente é de **leitura por padrão** quando toda identidade que as pessoas usam no dia a dia consegue consultar e não consegue alterar, e quando alterar exige um ato separado, que nomeia quem, o quê, por quê e até quando.
:::

Cada pedaço da definição exclui um arranjo comum. "Toda identidade do dia a dia" exclui a equipe em que três pessoas antigas têm escrita permanente. "Não consegue" exclui o combinado de não mexer. "Ato separado" exclui o botão "modo de edição" que fica sempre ligado. "Até quando" exclui a autorização de março que ainda vale em dezembro.

A aula [aula:menorpriv] trata de encolher permissões que já existem. Esta trata de uma única fronteira, a mais importante de todas para quem opera: a que separa **olhar** de **mexer**.

## Por que justamente entre ler e escrever
Há muitas fronteiras possíveis. Por que esta? Em 1987, David Clark e David Wilson escreveram o artigo que explica. A segurança de computadores da época vinha dos militares, e a pergunta dos militares era quem pode **ler**. Os dois sustentaram que, nas empresas, a pergunta principal é outra: como impedir que o dado seja alterado de forma errada, por engano ou por fraude, inclusive por quem tem autorização [@clark1987, p. A-1-6].

Eles tiraram a resposta da contabilidade, que é bem mais velha que o computador. São dois mecanismos [@clark1987, p. A-1-7].

- **A transação bem formada.** Ninguém altera o dado livremente. Altera por operações que preservam a coerência, e tudo fica escrito. O livro-caixa era preenchido a tinta, e o erro se corrigia com outra linha, nunca com borracha.
- **A separação de funções.** A operação é dividida, e cada parte cabe a uma pessoa. Quem autoriza a compra não é quem registra a chegada, nem quem paga.

Os autores formulam uma regra que muita equipe de tecnologia conhece sem saber de onde veio: quem cria uma operação que altera dados não pode ser quem a executa, ao menos **contra os dados de produção** [@clark1987, p. A-1-8]. É a frase desta aula, quase quarenta anos antes.

Repare na consequência. No modelo militar, quem pode escrever em um dado escreve o que quiser nele. No modelo comercial, a pessoa não recebe direito sobre o dado. Recebe direito de rodar certos programas sobre ele [@clark1987, p. A-1-8]. Um acesso de escrita ao banco, com linha de comando aberta, é o primeiro modelo. Um botão "mudar obra de sala", que pede a sala antiga e a nova, é o segundo. Guarde a diferença, porque metade da aula mora nela.

## Duas chaves, e a razão que quase ninguém cita
A segunda pessoa vem de outro princípio. Saltzer e Schroeder, em 1975, recomendaram mecanismos que precisem de duas chaves, e creditaram a observação a Roger Needham. A razão deles é precisa: separadas as chaves, **nenhum acidente, engano ou quebra de confiança sozinho** compromete o que está guardado [@saltzer1975].

A palavra "sozinho" carrega a condição. Duas chaves no mesmo bolso são uma chave. Duas pessoas que olham a mesma tela, com a mesma pressa e a mesma explicação dada pela primeira, chegam perto disso. A parte "Quebre de propósito" mostra o que a medicina mediu sobre esse ponto, e o resultado incomoda.

A norma do NIST separa as duas ideias, e convém fazer o mesmo. AC-6(2) pede que quem tem poder use **outra conta** para as tarefas comuns: uma pessoa, duas identidades. AC-5 pede que funções fiquem com **pessoas diferentes** [@nist80053, p. 36-37]. O primeiro protege do engano e da credencial roubada. O segundo protege também de quem age sozinho com má intenção. Dá para ter um sem o outro, e as equipes pequenas começam pelo primeiro.

## Três coisas com o mesmo nome
"Só leitura" aparece em telas, manuais e contratos com sentidos bem diferentes. A pergunta que os separa é: **quem consegue desligar?**

| tipo | exemplo | quem desliga | contra o que serve |
|---|---|---|---|
| **aviso** | faixa vermelha, "cuidado: produção" | qualquer um, sem perceber | quase nada depois da segunda semana |
| **modo** | sessão aberta em modo de leitura | a própria pessoa, com um comando | engano |
| **identidade** | usuário que só recebeu direito de consulta | outra pessoa, com outra credencial | engano e credencial roubada |

A diferença entre a segunda e a terceira linha tem uma forma exata, que vale para qualquer trava.

::: teorema A trava que a própria pessoa abre não é barreira para ela
Seja $A$ o conjunto de ações que uma identidade pode executar, e suponha que uma delas, $d$, desligue a trava. Então toda ação que seria possível sem a trava é possível com ela, em um passo a mais.
:::

::: demonstracao
Seja $x$ uma ação que só a trava impede. A identidade executa $d$, que está em $A$ por hipótese. A trava deixa de existir. Agora $x$ é permitida, e a identidade a executa. A sequência "$d$, depois $x$" chega ao mesmo estado que $x$ sozinha chegaria.
:::

O teorema não diz que o modo é inútil. Ninguém digita $d$ sem querer. Contra um deslize, um passo a mais é uma proteção ótima. Contra uma credencial roubada ou um programa com defeito que insiste, não é nada. A equipe do PostgreSQL já respondeu a uma pergunta assim, em 2007, sem rodeios: definir a sessão como leitura por padrão é "completamente inseguro" como controle, porque a pessoa troca o valor com um comando [@lane2007].

## O que a identidade separada garante, e sob que condição
Agora o lado bom. Se a identidade de consulta só recebeu operações que não alteram nada, dá para provar que ela não altera nada, por mais comandos que rode.

::: teorema Leitura somada a leitura continua leitura
Seja $R$ um conjunto de operações tal que nenhuma delas muda o estado do sistema. Então nenhuma sequência finita de operações de $R$ muda o estado.
:::

::: demonstracao
Por indução no tamanho da sequência. Uma sequência vazia não muda nada. Se uma sequência de $n$ operações deixou o estado $s$ intacto, a operação seguinte parte de $s$ e, por hipótese, termina em $s$. Logo a sequência de $n+1$ também não muda nada.
:::

É o mesmo raciocínio que Clark e Wilson usam para as transações bem formadas, trocando "não muda" por "preserva a validade" [@clark1987, p. A-1-11]. A prova cabe em quatro linhas, e o trabalho está todo na hipótese: **nenhuma delas muda o estado**. Em um banco de verdade, essa frase esconde armadilhas. Uma consulta pode chamar uma função que grava. Uma tabela criada amanhã pode nascer aberta. A parte "Linha a linha" percorre a lista.

A hipótese também define a fronteira. O teorema fala do estado do sistema. Não fala do que a pessoa **leva embora** na memória, nem do peso que a consulta põe no servidor. Voltaremos aos dois.

## O que fica com as vizinhas
Como o Kubernetes, a nuvem e a esteira escrevem essas identidades está em [aula:rbac8s], [aula:awsiam] e [aula:oidc]. A trilha que prova quem mudou o quê é assunto de [aula:iacbanco]. Mascarar o que se lê fica em [aula:protecao]. O acesso de emergência foi tratado em [aula:menorpriv], e aqui só se liga a ele.

# imagine
## No museu, a corda não segura ninguém
**Onde acerta.** A restauradora é a mesma pessoa nos dois dias. O museu não mudou de opinião sobre ela. O que mudou foi o que ela veio fazer, e cada propósito tem o seu procedimento. É exatamente isso que duas identidades dizem: o acesso de escrita não é um elogio, e o de leitura não é uma desconfiança.

**Onde engana.** A corda do museu é um **aviso**. Quem quiser passa por baixo. Funciona porque há gente olhando, e porque quase ninguém quer passar. A identidade de leitura parece uma corda e é uma vitrine de vidro. A troca de uma por outra é o erro mais comum desta aula, e na conversa as duas se chamam "só leitura".

**O que esconde.** No museu, olhar não custa nada ao quadro. Em um banco, olhar pesa: uma consulta enorme atrasa todo mundo. E olhar também leva. Quem fotografa uma tela não a danifica, mas quem copia o cadastro de visitantes causou um incidente sem tocar em uma linha.

# preveja
## "A gente toma cuidado" tem prazo de validade
Toda equipe com escrita permanente conta a mesma história: nunca deu problema. Suponha que cada comando rodado em produção tenha uma chance pequena de sair errado de um jeito grave. Quanto tempo o cuidado dura?

```python rodar
def algum_engano(chance, comandos):
    return 1 - (1 - chance) ** comandos


print("comandos  1 em 1.000  1 em 10.000")
for comandos in [100, 1000, 5000]:
    a = algum_engano(1 / 1000, comandos)
    b = algum_engano(1 / 10000, comandos)
    print(f"{comandos:8} {a:11.0%} {b:12.0%}")
```

As chances são inventadas, e a conta supõe que os comandos sejam independentes. O formato não depende disso. Uma pessoa que erra uma vez em dez mil é extraordinária. Dez pessoas assim, com dois comandos por dia útil cada uma, passam de cinco mil comandos no ano. A chance de pelo menos um desastre fica perto de quatro em dez.

"Nunca deu problema" é compatível com isso. É a mesma armadilha do silêncio que a aula [aula:menorpriv] mediu com a regra do três. A identidade de leitura muda a conta por outro caminho: em vez de reduzir a chance de errar, reduz o **número de comandos que podem dar errado**. Se nove em cada dez comandos são consultas, e as consultas rodam sem poder gravar, a exposição cai dez vezes sem pedir a ninguém que preste mais atenção.

## Quem erra é quem sabe
A previsão seguinte é que o perigo está em quem está começando. A pesquisa sobre erro diz outra coisa.

Donald Norman estudou uma classe de falha que chamou de **deslize**: a intenção era certa, e o resultado saiu diferente dela. Em um artigo de 1983, tirou dessa análise regras de projeto para reduzir tanto a ocorrência do erro quanto os seus efeitos, e observou que muitos sistemas convidam ao deslize [@norman1983]. Dois tipos da lista dele interessam aqui: fazer a ação correta no objeto incorreto, e o **erro de modo**, em que a ação seria correta em uma situação e é feita em outra [@nascimento2009, p. 7]. Digitar um comando de limpeza no terminal de produção, pensando que era o de teste, é os dois ao mesmo tempo.

Deslize é coisa de quem tem prática. A mão faz sozinha o que já fez mil vezes.

Uma tese brasileira mostra isso em um lugar sem relação com computadores de escritório. José Alves do Nascimento Neto, na Universidade Federal de Campina Grande, estudou dez anos de relatórios de falhas em subestações de uma empresa de energia elétrica. Separou 35 paradas que envolveram erro na operação. Em **15 delas**, a pessoa executou o procedimento **certo no objeto errado**: a chave ao lado, o painel vizinho [@nascimento2009, p. 2, 66]. Foi o tipo de falha de execução mais frequente.

```svg alt="Trinta e cinco círculos, um por parada. Quinze estão em amarelo: ação certa no objeto errado. Vinte estão em cinza: outras falhas" legenda="Cada círculo é uma parada em subestações, em dez anos de relatórios. Dados de Nascimento Neto, 2009."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">35 paradas com erro na operação</text><circle cx="38" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="67.4" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="96.8" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126.2" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="155.6" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="185" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="214.4" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="243.8" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="273.2" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="302.6" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="332" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="361.4" cy="54" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="38" cy="84" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="67.4" cy="84" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="96.8" cy="84" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126.2" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="155.6" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="185" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="214.4" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="243.8" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="273.2" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="302.6" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="332" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="361.4" cy="84" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="38" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="67.4" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="96.8" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="126.2" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="155.6" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="185" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="214.4" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="243.8" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="273.2" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="302.6" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="332" cy="114" r="10" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><circle cx="36" cy="154" r="8" fill="#facc15"/><text x="52" y="159" font-size="15" text-anchor="start" fill="#facc15">15: ação certa no objeto errado</text><circle cx="36" cy="182" r="8" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="52" y="187" font-size="15" text-anchor="start" fill="#a9b7c6">20: outras falhas ou outra fase</text></svg>
```

A mesma tese deixa um aviso para quem pensa em resolver com sinalização. A instalação já usava faixas, cartões e barreiras. O autor observa que sinalizar também é uma tarefa, e que se pode sinalizar o painel errado. Observa ainda que o destaque perde força com o tempo e passa a ser ignorado [@nascimento2009, p. 67]. Serve para a faixa vermelha no topo do terminal.

O mesmo autor testou o remédio, e o resultado merece mais atenção do que o próprio remédio. Em um simulador, operadores da subestação fizeram manobras com e sem ajuda: painéis em destaque, chaves iluminadas e um roteiro que avançava passo a passo. Somando o quadro de erros da tese, dá **sete com ajuda e sete sem**. O autor separa por tipo de tarefa e aponta ganho em duas: as complexas que se fazem sempre e as simples que se fazem pouco. Nas tarefas complexas **e** raras, não houve ganho [@nascimento2009, p. 105-106].

Com sete erros de cada lado, ninguém prova nada, nem a favor nem contra. A soma é nossa. O que incomoda é onde o ganho faltou. Tarefa complexa e rara é a descrição de uma madrugada de incidente. Se a sua proteção depende de a pessoa ver um destaque, conte com ela menos justamente nesse dia.

## Quem tem experiência faz o que é mais difícil
Há também um experimento com computadores. Kiran Nagaraja e colegas montaram um serviço de leilão, chamaram 21 pessoas de níveis variados e deram tarefas de manutenção e de conserto. Em 43 sessões, observaram **42 erros** [@nagaraja2004]. As pessoas mais experientes erraram em uma parte considerável das sessões, e os autores explicam: as tarefas mais difíceis ficaram quase todas com elas.

É o que acontece no trabalho real. O comando perigoso, às duas da manhã, vai para a mão de quem sabe. Confiar a produção "só aos seniores" concentra o risco em vez de eliminá-lo.

O estudo tem limites. O serviço era de laboratório, as tarefas foram escolhidas e o grupo era pequeno. Ele não mede com que frequência se erra. Mostra **quem** erra e **em quê**, e nisso contraria a intuição.

# rodar
## Quatro portas para o mesmo arquivo
O programa da aula mostrou uma recusa. Este mostra quatro tentativas no mesmo arquivo, em ordem de força. Antes de rodar, aposte em quais delas o dado muda.

```python rodar
import sqlite3


def tenta(nome, banco, comando):
    try:
        with banco:
            banco.execute(comando)
        print(f"{nome}: gravou")
    except sqlite3.Error as erro:
        print(f"{nome}: {erro}")


dona = sqlite3.connect("acervo.db")
with dona:
    dona.execute("create table obras (id integer, sala text)")
    dona.execute("insert into obras values (1, 'A')")
MUDA = "update obras set sala = 'B' where id = 1"

aviso = sqlite3.connect("acervo.db")
aviso.execute("pragma query_only = on")
tenta("1. modo de consulta", aviso, MUDA)
aviso.execute("pragma query_only = off")
tenta("2. modo desligado por quem usa", aviso, MUDA)

porta = sqlite3.connect("file:acervo.db?mode=ro", uri=True)
porta.execute("pragma query_only = off")
tenta("3. conexão só de leitura", porta, MUDA)
porta.execute("attach 'acervo.db' as volta")
tenta(
    "4. o mesmo arquivo, por outra entrada", porta, "update volta.obras set sala = 'C' where id = 1"
)
print("sala da obra 1:", dona.execute("select sala from obras").fetchone()[0])
```

**A primeira recusa, e a segunda grava.** O modo de consulta do SQLite impede as alterações e pode ser desligado por quem está na sessão. A documentação avisa que, com ele ligado, o banco "não é de verdade" só leitura [@sqlitepragma]. É o teorema da trava, em duas linhas.

**A terceira recusa, mesmo com o modo desligado.** A conexão nasceu sem poder gravar naquele arquivo.

**A quarta grava.** O mesmo arquivo, anexado por outra entrada na mesma sessão, foi aberto com escrita. A documentação diz que a escolha de "só leitura" não passa para os bancos anexados depois [@sqliteuri]. Quem controla a conexão controla como ela é aberta.

A conclusão não é que o SQLite tenha um defeito. Ele não tem usuários: é uma biblioteca dentro do seu programa, e um programa não se protege de si mesmo. A parte curta da aula usa `mode=ro` para mostrar a recusa sem instalar nada, e ele protege muito bem contra o `DELETE` na janela errada. Para uma barreira de verdade, a decisão precisa morar **do outro lado**: na permissão do arquivo, que é do sistema operacional, ou em um servidor de banco, que confere quem está pedindo.

```svg alt="Em cima, comando e trava estão na mesma caixa, e os dados fora dela: quem usa também abre a trava. Embaixo, a trava está na caixa dos dados, separada do comando: quem usa só pode pedir" legenda="Procure em que caixa a trava está. Se é a mesma do comando, ela é um modo. Se é a dos dados, é uma barreira."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">a trava mora no seu programa</text><rect x="14" y="36" width="250" height="76" rx="9" fill="#2b1a1f" stroke="#fb8b8b" stroke-width="2"/><rect x="28" y="52" width="92" height="44" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="74" y="79" font-size="15" text-anchor="middle" fill="#e6edf3">comando</text><rect x="160" y="52" width="90" height="44" rx="9" fill="#3b1d22" stroke="#fb8b8b" stroke-width="2"/><text x="205" y="79" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">trava</text><path d="M122 74L149.0 74.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M158 74L149.0 68.5L149.0 79.5z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M122 74L158 74"/></circle><path d="M266 74L297.0 74.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M306 74L297.0 68.5L297.0 79.5z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M266 74L306 74"/></circle><rect x="308" y="48" width="80" height="52" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="348" y="79" font-size="15" text-anchor="middle" fill="#e6edf3">dados</text><text x="139" y="130" font-size="15" text-anchor="middle" fill="#a9b7c6">quem usa também abre</text><path d="M10 146H390" stroke="#334155" stroke-width="2"/><text x="14" y="172" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">a trava mora do outro lado</text><rect x="14" y="186" width="120" height="70" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="74" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">comando</text><path d="M136 221L167.0 221.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M176 221L167.0 215.5L167.0 226.5z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M136 221L176 221"/></circle><rect x="178" y="184" width="212" height="74" rx="9" fill="#142a24" stroke="#34d399" stroke-width="2"/><rect x="192" y="199" width="86" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="235" y="226" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">trava</text><path d="M280 221L295.0 221.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M304 221L295.0 215.5L295.0 226.5z" fill="#34d399"/><rect x="306" y="199" width="72" height="44" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="342" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">dados</text><text x="200" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">quem usa só pode pedir</text></svg>
```

## O pedido que só serve para uma coisa
Suponha que a barreira esteja montada. Chega um pedido legítimo, e alguém recebe escrita por uma hora. Durante essa hora, a pessoa pode fazer qualquer coisa. A aprovação disse "pode mudar a obra 3 de sala", e a credencial diz "pode mudar o museu".

O conserto da aula contou as linhas. Dá para ir mais longe e prender a aprovação ao **conteúdo**. O pedido é um documento fechado. Quem aprova recebe o documento e devolve um selo, calculado a partir de cada letra dele. A execução confere o selo.

```python rodar
import hashlib, json, sqlite3

banco = sqlite3.connect(":memory:")
with banco:
    banco.execute("create table obras (id integer, sala text)")
    banco.executemany("insert into obras values (?, ?)", [(1, "A"), (2, "A"), (3, "B")])


def resumo(pedido):
    texto = json.dumps(pedido, sort_keys=True)
    return hashlib.sha256(texto.encode()).hexdigest()[:12]


def executar(pedido, aprovado, minuto, vence):
    if resumo(pedido) != aprovado:
        return "recusado: não é o que foi aprovado"
    if minuto >= vence:
        return "recusado: a aprovação venceu"
    try:
        with banco:
            for numero, antes, depois in pedido["mudancas"]:
                mudou = banco.execute(
                    "update obras set sala = ? where id = ? and sala = ?", (depois, numero, antes)
                ).rowcount
                if mudou != 1:
                    raise ValueError(f"obra {numero} não está em {antes}")
    except ValueError as erro:
        return f"desfeito: {erro}"
    return "feito"


certo = {"motivo": "reforma", "mudancas": [[3, "B", "C"]]}
selo = resumo(certo)
trocado = {"motivo": "reforma", "mudancas": [[1, "A", "C"]]}
print(executar(trocado, selo, 10, 60))
print(executar(certo, selo, 75, 60))
print(executar(certo, selo, 10, 60))
print(executar(certo, selo, 11, 60))
print(banco.execute("select * from obras").fetchall())
```

```svg alt="O pedido vai para um ensaio que mostra uma obra, depois recebe o selo de quem aprova. Na execução, o selo é conferido: se bate, executa uma vez; se não, recusa" legenda="Siga da esquerda para a direita e desça. O que foi mostrado, o que foi aprovado e o que roda são o mesmo texto."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="12" y="28" width="112" height="62" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="68" y="54" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">pedido</text><text x="68" y="77" font-size="15" text-anchor="middle" fill="#e6edf3">de B para C</text><rect x="144" y="28" width="112" height="62" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="200" y="54" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">ensaio</text><text x="200" y="77" font-size="15" text-anchor="middle" fill="#e6edf3">mostra 1 obra</text><rect x="276" y="28" width="112" height="62" rx="9" fill="#2c1f40" stroke="#c084fc" stroke-width="2"/><text x="332" y="54" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">selo</text><text x="332" y="77" font-size="15" text-anchor="middle" fill="#e6edf3">Davi aprova</text><path d="M126 59L133.0 59.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M142 59L133.0 53.5L133.0 64.5z" fill="#6aaeff"/><path d="M258 59L265.0 59.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M274 59L265.0 53.5L265.0 64.5z" fill="#facc15"/><path d="M332 92V122H206" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M200 136l-6 -11h12z" fill="#c084fc"/><path d="M206 122H200V127" stroke="#c084fc" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M332 92V122H200V134"/></circle><rect x="96" y="138" width="208" height="50" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="169" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">o selo confere?</text><path d="M140 190L103.3 216.7" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M96 222L106.5 221.2L100.0 212.3z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M140 190L96 222"/></circle><text x="94" y="212" font-size="15" text-anchor="end" fill="#34d399">sim</text><rect x="20" y="224" width="150" height="40" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="95" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">executa uma vez</text><path d="M260 190L296.7 216.7" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M304 222L300.0 212.3L293.5 221.2z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M260 190L304 222"/></circle><text x="306" y="212" font-size="15" text-anchor="start" fill="#fb8b8b">não</text><rect x="230" y="224" width="150" height="40" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="305" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">recusa</text></svg>
```

Leia as quatro respostas.

1. Um pedido diferente do aprovado é recusado, mesmo que a pessoa, a hora e o motivo sejam os mesmos.
2. O pedido certo, depois do prazo, é recusado.
3. O pedido certo, na hora certa, é feito.
4. O **mesmo** pedido, repetido um minuto depois, é desfeito: a obra 3 já não está em B.

O quarto caso não custou uma linha a mais. Ele vem de o pedido dizer o valor **de antes**, e não só o de depois. Se outra pessoa mudou a obra no meio do caminho, a correção também para, e está certa em parar, porque quem aprovou olhava para um estado que não existe mais.

::: teorema O que se executa é o que se aprovou
Se a execução só roda o pedido $q$ quando $h(q) = a$, em que $a$ é o selo devolvido por quem aprovou $p$, e se $h$ não dá o mesmo selo para dois pedidos diferentes, então $q = p$.
:::

::: demonstracao
O selo aprovado é $a = h(p)$. A execução exige $h(q) = a$, logo $h(q) = h(p)$. Como $h$ não repete selo entre pedidos diferentes, $q = p$.
:::

Duas ressalvas. O exemplo corta o selo em 12 letras para caber na tela. Um sistema de verdade usa o selo inteiro, porque a hipótese "não repete" depende do tamanho. E o selo não diz **quem** aprovou: isso precisa vir da plataforma, e nunca de um campo que a própria pessoa preenche, como a aula já avisou.

Este é o espírito da transação bem formada de Clark e Wilson. A pessoa não recebeu direito de escrever na tabela. Recebeu direito de executar **esta** mudança.

## Contar não é conferir
A regra de declarar o tamanho da mudança pega o `UPDATE` sem `WHERE`. O que ela não pega?

```python rodar
coisas = {101: "aplicativo", 102: "aplicativo", 901: "cliente", 902: "cliente"}


def apagar(lista, esperadas, especie=None):
    achadas = [n for n in lista if n in coisas]
    if len(achadas) != esperadas:
        return "parou: quantidade diferente"
    for n in achadas:
        if especie and coisas[n] != especie:
            return f"parou: {n} é {coisas[n]}"
    return f"apagaria {len(achadas)}: " + ", ".join(sorted({coisas[n] for n in achadas}))


certa, trocada = [101, 102], [901, 902]
print("lista certa, só contar:  ", apagar(certa, 2))
print("lista trocada, só contar:", apagar(trocada, 2))
print("lista trocada, com espécie:", apagar(trocada, 2, "aplicativo"))
```

A lista trocada tem o mesmo tamanho da certa, e cada número existe. A contagem aprova. O que mudou foi a **espécie** das coisas: os números eram de clientes inteiros, e não de um aplicativo instalado neles.

O exemplo parece bobo até se saber que aconteceu, em abril de 2022, com 883 itens. A história está em "Quebre de propósito". Por ora, fique com a regra: um pedido bem escrito diz **quantos**, **de que tipo** e **como estavam antes**.

::: exemplo O que cada conferência pega
Contagem: filtro esquecido, filtro largo demais. Espécie: lista errada, coluna errada. Valor de antes: linha errada, pedido repetido, mudança que chegou atrasada. Nenhuma das três: o motivo errado. Se a obra 3 não devia mudar de sala, as três aprovam, e só uma pessoa que conhece o museu percebe.
:::

## Quantas pessoas na escala
O padrão de leitura cria uma dependência: alguém precisa autorizar. Se ninguém atende, a proteção vira parada. A conta para montar a escala é curta.

```python rodar
def alguem_atende(chance, pessoas):
    return 1 - (1 - chance) ** pessoas


for chance in [0.5, 0.7, 0.9]:
    linha = [f"{alguem_atende(chance, k):6.1%}" for k in [1, 2, 3, 4]]
    print(f"cada uma atende {chance:.0%}:", *linha)
```

Se cada pessoa atende sete vezes em dez, uma só deixa três em cada dez pedidos sem resposta. Com três na lista, sobram menos de três em cem. A conta supõe que as ausências sejam independentes, e elas não são: feriado, festa da firma e queda de telefonia derrubam todo mundo junto. Por isso convém que a lista atravesse times, e por isso existe o acesso de emergência.

O custo aparece do outro lado. Cada pessoa da escala é acordada por pedidos que não são dela. Se há muitos pedidos de madrugada, aumentar a escala espalha o cansaço. O número a olhar primeiro é outro: **quantos pedidos precisavam existir?**

## Quando a segunda pessoa se paga
Aprovar custa. A segunda pessoa para o que faz, entende, responde e demora a voltar. Quando isso vale a pena?

Seja $p$ a chance de um pedido ter um erro, $q$ a chance de a segunda pessoa o pegar, $L$ o estrago de um erro em produção e $w$ o custo de uma aprovação, contando a espera.

::: teorema A conta da segunda chave
Exigir aprovação reduz o custo esperado se, e somente se, $p\,q\,L > w$.
:::

::: demonstracao
Sem aprovação, o custo esperado por pedido é $pL$. Com ela, é $w + p(1-q)L$. A diferença, $pL - w - p(1-q)L$, é igual a $p\,q\,L - w$. Ela é positiva exatamente na condição do enunciado.
:::

A fórmula é curta e muda a conversa, porque põe a qualidade da conferência, $q$, multiplicando tudo. Com $p = 2\%$, um estrago de 5.000 e uma aprovação que custa 20, a segunda pessoa que pega nove em cada dez erros economiza $0{,}02 \times 0{,}9 \times 5.000 = 90$, e se paga com folga. A que pega um em cada dez economiza 10, e custa o dobro disso. O mesmo processo, no mesmo papel, vale ou não vale conforme o que a pessoa **vê** quando aprova.

Ela mostra também que tratar todos os pedidos igual é errado. Mudar a sala de uma obra e apagar uma coleção têm $L$ muito diferentes. Aprovação para o segundo, registro para o primeiro. Os números são inventados, e $L$ é difícil de estimar. A ordem de grandeza costuma decidir.

## Um intervalo entre mandar e acontecer
Nem toda proteção precisa de outra pessoa. Muito deslize é percebido por quem o cometeu, em segundos. O engenheiro do caso GitLab parou o comando um ou dois segundos depois. Tarde, porque o comando já corria.

Suponha que a percepção chegue ao acaso, em média $\tau$ segundos depois do comando. Se a execução espera $D$ segundos, a chance de a pessoa perceber a tempo é $1 - e^{-D/\tau}$. Com $\tau$ de 10 segundos, esperar 30 pega 95% dos deslizes **que a pessoa perceberia**. A espera não pega o engano de quem está convencida, nem o erro que ninguém percebe.

O modelo é da aula e serve só para o formato: os primeiros segundos valem muito, e os seguintes, cada vez menos. Meio minuto antes de uma alteração manual custa quase nada. Para apagar, a espera pode ser de dias: o dado some da tela, continua guardado e só depois é destruído. Um intervalo longo transforma um desastre em um pedido de desculpas.

# linhas
## A mesma ideia em um banco de verdade
O exemplo da aula roda em um arquivo. Em um servidor, a separação se escreve com usuários e direitos. O trecho abaixo é PostgreSQL. Ele aparece para leitura e **não é executado** nesta página. Os nomes são da aula, e nenhuma senha aparece, porque senha não se escreve em arquivo.

```sql
create role consulta nologin;
grant connect on database acervo to consulta;
grant usage on schema museu to consulta;
grant select on all tables in schema museu to consulta;
alter default privileges for role dona in schema museu
  grant select on tables to consulta;
revoke execute on all functions in schema museu from public;
grant consulta to rute;
alter role rute set statement_timeout = '30s';
alter role rute set default_transaction_read_only = on;
```

**Linha 1.** Um papel que não entra sozinho. As pessoas entram com a própria identidade e recebem este papel. Assim o registro diz "Rute", e não "consulta".

**Linhas 2 a 4.** Entrar no banco, enxergar o esquema, ler as tabelas. São três direitos diferentes, e o que não foi dado fica negado.

**Linhas 5 e 6.** A armadilha mais comum. A linha 4 vale para as tabelas que existem **hoje**. As de amanhã nascem fora dela. Esta instrução diz o que vale para objetos futuros, e não mexe nos que já existem [@pgdefault]. Vale também uma pegadinha: ela se aplica ao que **aquela** dona criar. Se outra pessoa cria as tabelas, a regra é dela que precisa.

**Linha 7.** Por padrão, qualquer usuário pode chamar as funções do banco [@pgpriv]. E uma função pode rodar com o poder de quem a **criou**, e não de quem a chamou [@pgfuncao]. Junte as duas frases: um usuário que só lê, chamando uma função assim, grava. Foi por isso que o teorema da identidade pediu que **nenhuma** operação mudasse o estado.

**Linha 8.** Rute recebe o papel. No dia em que mudar de equipe, sai com uma linha.

**Linha 9.** Uma consulta esquecida não derruba o serviço. O número é da aula. Repare que o ajuste foi posto em **Rute**, e não no papel. Ajustes desse tipo só valem para a identidade que entrou, no momento da entrada [@pgpapel]. Colocados no papel `consulta`, que não entra sozinho, eles não fariam nada, e ninguém seria avisado. Direitos se herdam do papel. Ajustes, não.

**Linha 10.** O modo, por cima da identidade. Sozinho não é barreira, como a aula explicou. Junto, pega o deslize antes e devolve uma mensagem clara.

A ordem das camadas importa. Primeiro a identidade, que não depende de ninguém lembrar. Depois o modo, que melhora a mensagem. Por último a cor do terminal.

## Quem guarda a chave que faz as chaves
Alguém criou o papel, deu a permissão e pode desfazer tudo. Essa identidade não obedece à aula: ela é dona dos objetos. No PostgreSQL, o direito de mudar ou destruir um objeto é próprio de quem é dono dele, e não se concede nem se retira em separado [@pgpriv].

Por isso, a leitura por padrão tem um andar de cima. Três medidas o cobrem.

- **A dona não é uma pessoa.** É uma identidade da esteira, que só aplica mudanças revisadas. Ninguém entra com ela.
- **Quem administra usa duas contas.** A de todo dia, de consulta, e a de administração, que se abre com pedido. É o AC-6(2) aplicado a quem mais precisa dele.
- **O registro mora em outro lugar.** Se quem administra o banco também apaga o registro do banco, a trilha prova pouco. AC-5 pede exatamente esta separação: quem administra o acesso não administra a auditoria [@nist80053, p. 36].

Uma identidade **compartilhada** desmonta os três de uma vez. Se cinco pessoas entram como `suporte`, o registro diz que `suporte` alterou a obra 3. A investigação começa com uma reunião.

## Ler também escreve
Quem monta uma identidade de consulta descobre que "não altera nada" é menos nítido do que parece. O próprio manual do PostgreSQL chama o modo de leitura de uma noção de alto nível, que não impede toda escrita em disco [@pgtrans]. Alguns casos, do inofensivo ao grave:

- **Tabela temporária.** A sessão cria um rascunho só dela. Permitido, e em geral inofensivo.
- **Registro de acesso.** O sistema anota que você leu. É uma escrita, e é desejada.
- **Função com efeito.** Uma consulta que chama uma função que grava. Fechado pela linha 7.
- **Página que muda ao ser aberta.** Um endereço de internet que apaga algo quando alguém o visita. O leitor de prévia do bate-papo visita também.

O último caso vem de fora dos bancos, e a norma da internet o trata com uma precisão que ajuda aqui. Um pedido é **seguro** quando quem pede não pede nem espera mudança. Efeitos colaterais, como a anotação no registro de acesso, não o tornam inseguro, porque não foram o que a pessoa pediu [@rfc9110, seção 9.2.1]. A definição olha para a intenção do pedido, e não para o disco. Um endereço que apaga ao ser visitado mente sobre isso. A pergunta de teste é: **se um robô fizer isto mil vezes, alguma coisa muda?** Se muda, não é leitura, seja qual for o nome no botão.

Há o problema simétrico. Para ler com conforto, às vezes o sistema precisa gravar. O SQLite, em um dos seus modos de funcionamento, exige condições extras para abrir um banco sem permissão de escrita: ou os arquivos auxiliares já existem, ou é possível criá-los, ou o arquivo é declarado imutável [@sqlitewal]. Uma equipe que tira a escrita da pasta e vê a consulta parar costuma devolver tudo. A saída é entender qual arquivo precisa ser gravado, e não reabrir o acervo.

## O teste mora em outra casa
A leitura por padrão em produção perde o sentido se o ambiente de teste guarda a mesma credencial, ou os mesmos dados.

**Credenciais diferentes, sempre.** O programa de teste que aponta para produção por engano precisa ser **recusado** ao entrar. Se a mesma senha serve nos dois lugares, a única coisa entre um teste e um desastre é um endereço em um arquivo de configuração. Vale também para a máquina de quem desenvolve: a credencial de produção não mora nela.

**Dados diferentes.** Copiar o banco de produção para o teste dá um ambiente realista e leva junto o telefone de cada visitante, para um lugar onde todos escrevem e ninguém registra. Gere dados inventados, ou mascare **antes** de copiar.

**Nomes que não se confundem.** Barrett e colegas descrevem os degraus que grandes centros de dados mantinham em 2004: um espaço livre sem dados, um de teste com amostras, um de ensaio que replica a produção, e a produção, de acesso muito restrito [@barrett2004, p. 390]. Dê a cada um um nome que não difira por uma letra. `acervo-prd` e `acervo-prv` são um deslize marcado para acontecer.

Os degraus servem à leitura por padrão de outro modo. Quem tem onde experimentar à vontade pede menos escrita em produção. Muito acesso permanente nasceu da falta de um lugar para testar.

## A consulta que derruba
Falta o segundo estrago que a leitura pode fazer. Uma pergunta como "todas as movimentações de todas as obras, com todas as fotos" ocupa disco, memória e processador, e quem está na bilheteria espera. Não houve alteração, e o museu parou.

Três limites resolvem quase tudo, e nenhum depende de cuidado.

- **Tempo.** A consulta que passa do prazo é cancelada. É a linha 9 do exemplo.
- **Quantidade.** Um teto de conexões para a identidade de consulta. Se ela lota, atrapalha a si mesma, e não a bilheteria.
- **Lugar.** O que é pesado vai para a cópia.

Defina os três no dia em que criar a identidade. Colocá-los depois exige descobrir quem dependia de não haver limite.

## Consultar a cópia, e não o original
A barreira mais forte é não estar no lugar. Uma réplica de leitura é uma cópia que acompanha a original. No PostgreSQL, enquanto o servidor está nesse papel, as conexões são estritamente de leitura, e o parâmetro que controla isso **não pode ser mudado** [@pgstandby]. Nem temporária se cria. O desligamento está fora do alcance de quem consulta, que é o critério da tabela do começo.

Ela traz três custos.

- **O dado chega atrasado.** A mesma pergunta nas duas pode dar respostas diferentes. Quem acabou de corrigir uma obra e consulta a cópia vê o valor antigo. A aula [aula:lerescrita] é inteira sobre isso.
- **A consulta longa pode ser cancelada.** Quando ela impede a cópia de se atualizar, o servidor espera um tempo e derruba a consulta [@pgstandby].
- **A cópia tem os mesmos dados pessoais.** Dois lugares para vazar, com a mesma sensibilidade. A cópia "só de leitura" costuma ter regras mais frouxas, e é aí que o cadastro some.

Para investigar um incidente, a cópia às vezes não serve: o que se quer ver é o estado do original **agora**. Mantenha a identidade de consulta nos dois lugares, e mande para a cópia o que é pesado.

## Sair de "todo mundo escreve" sem parar ninguém
O desenho está claro. Falta o caminho, e ele tem uma ordem que evita a revolta. É proposta da aula.

**Semana 1: contar.** Ligue o registro de quem altera o quê em produção, à mão. Não mude nada. A maioria das equipes descobre que as alterações manuais são poucas e muito repetidas.

**Semana 2: dar a leitura.** Crie a identidade de consulta e entregue a todos, **inclusive a quem não tinha acesso nenhum**. O projeto começa dando algo.

**Semana 3: trocar o padrão.** A conexão que abre sozinha, com o atalho de sempre, passa a ser a de consulta. A de escrita continua existindo, com outro nome, e exige um passo a mais. Ninguém perdeu nada ainda.

**Semanas 4 a 6: transformar o repetido em botão.** Pegue as três alterações mais comuns do registro e faça um programa para cada uma. É nesta etapa que a maior parte das pessoas para de precisar de escrita.

**Semana 7: fechar.** Tire a escrita permanente. Quem precisar, pede. A porta de emergência já foi ensaiada.

**Depois: ler o registro toda semana.** Cada pedido repetido volta para a etapa dos botões.

Fechar na primeira semana parece corajoso e costuma durar até o primeiro incidente. A ordem acima troca poder por comodidade, uma coisa de cada vez.

## Tirar a pessoa do caminho
O passo seguinte é a pessoa não falar com o banco. Ela fala com um programa pequeno, que confere quem pede, exige a segunda aprovação, limita o ritmo, registra e só então executa. A equipe do Google descreve um assim. Quem opera não abre mais sessão nos servidores: escreve o comando de sempre com um prefixo, e ele passa pelo intermediário [@warmuz2020].

O relato traz um número: cerca de 13% das paradas que a empresa avaliou poderiam ter sido evitadas ou reduzidas se toda mudança em produção fosse feita por automação, conferida por programa ou acionada por uma porta de emergência vigiada [@warmuz2020]. Trate com cuidado. É uma estimativa da própria empresa, sem método publicado, e se refere ao conjunto das medidas. O intermediário é uma delas.

A lista de defeitos que os autores dão é mais útil que o número. O intermediário custa para manter. Vira ponto único de falha. A política dele também pode estar errada. É um alvo atraente. E as pessoas resistem, porque querem a conexão direta. Para os dois primeiros, várias instâncias. Para o quarto, ele age em nome de quem pediu e não tem poder próprio. Para o último, trabalho com quem usa e uma porta de emergência.

Uma versão pequena cabe em qualquer equipe: uma página interna com cinco botões, um para cada correção que se repete. É a transação bem formada, com cara de formulário.

## Quando a mudança vem da esteira
A melhor escrita manual é a que não existe mais. Se a correção vira código, passa pela revisão que o time já faz, roda sozinha e deixa rastro, a identidade humana de escrita perde a maior parte dos motivos. É o que [aula:iacbanco] desenvolve.

Aqui há um debate com dado. A pesquisa DORA, um programa do Google Cloud, estudou formas de aprovar mudanças. A aprovação por um comitê de fora do time apareceu ligada a entrega **pior**, e não encontraram apoio para a ideia de que ela reduz falhas. A recomendação é que a segunda pessoa seja do próprio time, durante o desenvolvimento, com testes automáticos. Isso atende à exigência de separação de funções [@dora2025].

O dado é de questionário, com associação e não causa, e quem publica vende nuvem. A direção, porém, conversa com o resto da aula: a segunda pessoa vale pelo que ela **sabe** da mudança, e não pela distância dela no organograma.

## O que a norma brasileira observa
A resolução do Conselho Monetário Nacional sobre segurança cibernética, na redação de dezembro de 2025, não usa a expressão "leitura por padrão". Ela pede duas coisas que esse padrão facilita. Trilhas de auditoria do processamento, que permitam identificar comportamento atípico. E ferramentas para tratar eventos atípicos em produção, com um exemplo específico: tentativas de acesso privilegiado, sobretudo à noite e em dias não úteis [@cmn4893, art. 3º].

Pense no que é "atípico" em cada desenho. Se oito pessoas têm escrita permanente, um acesso de escrita às 23h é rotina, e o alarme não sabe o que fazer com ele. Se a escrita só existe com pedido, um acesso às 23h **sem pedido** é, sozinho, um alarme. O padrão de leitura não serve só para impedir. Ele limpa o sinal. A leitura da norma é nossa, e quem responde pela conformidade precisa fazer a dela.

# quebre
## Trezentos gigabytes em um segundo ou dois
Perto da meia-noite de 31 de janeiro de 2017, uma pessoa da equipe do GitLab.com tentava consertar uma cópia do banco que tinha parado de acompanhar a original. O procedimento mandava apagar a pasta de dados da cópia e começar de novo. Ela apagou. Percebeu, um ou dois segundos depois, que estava no servidor **principal**. Cerca de 300 gigabytes já tinham ido [@gitlab2017].

As aulas [aula:replica] e [aula:reversivel] contam o que veio depois, inclusive as cópias de segurança que não existiam. Aqui interessa o segundo do erro. É o caso de livro do que a tese da subestação mediu: a ação correta, no objeto errado, tarde da noite, no meio de outro problema.

Que porta fechada teria ajudado? A resposta honesta é incômoda: a identidade de leitura, sozinha, **não** ajudaria. A tarefa exigia escrita. A pessoa precisava apagar uma pasta. O que faltou foi a escrita ser **de um lugar só**. Uma credencial que apaga na cópia e não entra no principal transforma o mesmo comando em uma mensagem de erro.

Daí uma correção à frase da aula. "Só leitura até autorizar" protege do comando que não era para existir. Para o comando que era para existir em outro lugar, a autorização precisa dizer **onde**.

## Oitocentos e oitenta e três sites, com revisão e tudo
Em abril de 2022, a Atlassian precisava remover um aplicativo antigo da conta de vários clientes. Havia um programa para isso, já usado. Havia um processo de revisão entre colegas, e ele foi seguido. Havia um teste em outro ambiente, e ele foi feito. Houve até uma primeira rodada em produção, com 30 sites, que funcionou [@atlassian2022].

Na segunda rodada, a lista de identificadores estava trocada. A equipe que pediu mandou os números dos **sites** inteiros, em vez dos números do aplicativo instalado neles. O programa aceitava os dois tipos e supunha que a entrada estava certa. Em 23 minutos, apagou 883 sites, de 775 clientes. Alguns ficaram até 14 dias sem serviço [@atlassian2022].

```svg alt="Duas listas do mesmo tamanho. A da esquerda tem aplicativos. A da direita tem sites inteiros. A pergunta quantos aprova as duas; a pergunta de que tipo pararia a segunda" legenda="As duas listas têm 883 linhas. A diferença está no desenho à esquerda de cada linha, e ninguém o mostrou a quem revisou."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="102" y="26" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">lista certa</text><rect x="14" y="38" width="176" height="112" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="30" y="53" width="18" height="18" rx="4" fill="#34d399"/><path d="M64 62h104" stroke="#a9b7c6" stroke-width="7" stroke-linecap="round" opacity=".5"/><rect x="30" y="81" width="18" height="18" rx="4" fill="#34d399"/><path d="M64 90h104" stroke="#a9b7c6" stroke-width="7" stroke-linecap="round" opacity=".5"/><rect x="30" y="109" width="18" height="18" rx="4" fill="#34d399"/><path d="M64 118h104" stroke="#a9b7c6" stroke-width="7" stroke-linecap="round" opacity=".5"/><text x="102" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">aplicativos</text><text x="298" y="26" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">lista enviada</text><rect x="210" y="38" width="176" height="112" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><rect x="227" y="59" width="16" height="12" fill="#fb8b8b"/><path d="M223 59l12 -9l12 9z" fill="#fb8b8b"/><path d="M260 62h104" stroke="#a9b7c6" stroke-width="7" stroke-linecap="round" opacity=".5"/><rect x="227" y="87" width="16" height="12" fill="#fb8b8b"/><path d="M223 87l12 -9l12 9z" fill="#fb8b8b"/><path d="M260 90h104" stroke="#a9b7c6" stroke-width="7" stroke-linecap="round" opacity=".5"/><rect x="227" y="115" width="16" height="12" fill="#fb8b8b"/><path d="M223 115l12 -9l12 9z" fill="#fb8b8b"/><path d="M260 118h104" stroke="#a9b7c6" stroke-width="7" stroke-linecap="round" opacity=".5"/><text x="298" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">sites inteiros</text><rect x="14" y="188" width="372" height="34" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="211" font-size="15" text-anchor="middle" fill="#e6edf3">quantos? 883 e 883: aprovado</text><rect x="14" y="230" width="372" height="34" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="200" y="253" font-size="15" text-anchor="middle" fill="#facc15">de que tipo? diferente: pararia aqui</text></svg>
```

Confira cada proteção da aula contra esse caso, porque ele é uma prova dura.

- **Identidade separada?** Existia, no sentido que importa: era uma tarefa com autorização.
- **Segunda pessoa?** Existia. A revisão olhou **qual operação** era chamada e como. Não conferiu se os números eram de site ou de aplicativo [@atlassian2022].
- **Contar as linhas?** Teria aprovado. A lista tinha 883 itens, e 883 coisas foram apagadas.
- **Testar antes?** O teste não podia pegar: aqueles números não existiam no ambiente de teste.
- **Alarme?** Não tocou, porque a remoção usou um caminho normal. Quem avisou foi um cliente, oito minutos depois do começo.

O que teria pego? A **espécie**. Um pedido que dissesse "apagar 883 aplicativos" e um programa que se recusasse a apagar qualquer outra coisa. A empresa apontou justamente a falta de um aviso que confirmasse o tipo do que seria apagado. E decidiu que apagar de verdade passaria a exigir uma etapa anterior, em que o dado some da vista e ainda pode voltar [@atlassian2022].

As duas lições gerais: uma aprovação vale pelo que **foi mostrado** a quem aprovou, e nenhuma aprovação substitui a possibilidade de voltar atrás.

## A pessoa certa, com o roteiro certo, e um número errado
Na manhã de 28 de fevereiro de 2017, uma pessoa autorizada da equipe do S3, o serviço de armazenamento da AWS, investigava uma lentidão no sistema de cobrança. Seguia um roteiro estabelecido. O roteiro mandava retirar de operação alguns servidores. Um dos valores digitados estava errado, e saíram muito mais servidores do que o pretendido. Dois sistemas centrais precisaram ser reiniciados por inteiro, o que não acontecia havia anos. O serviço só voltou ao normal mais de quatro horas depois [@aws2017].

Olhe para o que **não** estava errado. A identidade era a certa. A autorização existia. O procedimento era conhecido. Todas as perguntas desta aula sobre "quem" teriam resposta satisfatória.

A empresa consertou a ferramenta. Ela passou a retirar capacidade mais devagar e a se recusar quando a retirada deixaria um sistema abaixo do mínimo [@aws2017]. É uma terceira espécie de proteção, ao lado da identidade e da aprovação: o **limite dentro da operação**. Não pergunta quem é você. Pergunta se o resultado ainda é aceitável.

Traduza para o museu. O botão "mudar obra de sala" recusa mais de dez obras por vez, para qualquer pessoa. Quem precisar mudar a coleção inteira usa outro caminho, mais lento, com duas pessoas. O limite não atrapalha o dia comum, porque quase todo pedido legítimo muda uma ou duas. E ele é a única das três proteções que funciona quando a pessoa autorizada, com o pedido aprovado, erra um número.

## O que a medicina mediu sobre a segunda pessoa
A dupla conferência parece óbvia. Hospitais a exigem há décadas para remédios perigosos, e por isso existe pesquisa. Alain Koyama e colegas revisaram 13 estudos e concluíram que falta evidência de que conferir em dupla reduza erros. Só três estudos eram bons, e apenas um deles achou ligação [@koyama2019].

Um ano depois, o mesmo grupo publicou o próprio estudo, com observação direta. Em um hospital infantil, acompanharam 298 profissionais de enfermagem e 5.140 doses. Em 3.563 delas, a dupla conferência era obrigatória. O resultado: nenhuma associação entre conferir em dupla e errar menos, com razão de chances de 0,89 e intervalo de 0,65 a 1,21 [@westbrook2021].

A explicação provável está em outro número. Nas doses com conferência obrigatória, só **36, ou 1%**, tiveram conferência independente. Em 92,5%, uma pessoa contava à outra o que esperava encontrar [@westbrook2021]. A segunda olhava para confirmar. Os autores são cuidadosos: como quase não houve conferência independente, o estudo não consegue dizer se ela funcionaria.

Traduza para o pedido de escrita. "Davi, aprova aí? É só a sala da obra 3." Davi vê o que Rute disse, e não o que o comando faz. Sem querer, a frase dela desligou a segunda chave.

Há um efeito a mais. Em um experimento com 36 pessoas vigiando um processo automático, as que foram avisadas de que um colega vigiava ao mesmo tempo conferiram **menos** do que as que trabalhavam sozinhas [@domeinski2007]. A existência da segunda pessoa relaxa a primeira. Deste estudo lemos o resumo.

A conta mostra o tamanho do estrago. Suponha que 2% dos pedidos tenham um erro.

| a segunda pessoa deixa passar | erros que chegam à produção |
|---|---|
| 1 em cada 10, conferindo por conta própria | 0,2% |
| 5 em cada 10 | 1,0% |
| 9 em cada 10, confirmando o que ouviu | 1,8% |

Os números são inventados. A última linha é quase o mesmo que não ter ninguém, com o custo de ter.

**Como fazer a segunda chave ser uma chave.** O sistema mostra a Davi o **efeito**: quais linhas, valores de antes e de depois, quantidade e tipo. O texto da Rute aparece depois. Para mudanças raras e graves, Davi escreve o que espera que aconteça antes de ver o resultado do ensaio. E o "não" precisa ser barato: se recusar o pedido da chefe tem consequência, a segunda pessoa é decorativa. O livro do Google faz a mesma advertência, e recomenda não montar o mecanismo antes de garantir que as pessoas consigam recusar [@barrett2020].

## Cinco casos contra seis proteções
Junte os casos desta aula em um quadro. "Sim" quer dizer que a proteção teria parado o erro, pelo que os relatos contam. "Talvez" quer dizer que depende de como ela é feita. O julgamento é da aula, e não dos autores dos relatos.

| caso | identidade de leitura | segunda pessoa | contar | conferir o tipo | limite na operação | intervalo |
|---|---|---|---|---|---|---|
| `DELETE` na janela errada | sim | não chegou a ser pedida | não | não | sim | talvez |
| pasta apagada no servidor errado (GitLab) | não | talvez | não | sim, se disser onde | não | talvez |
| 883 sites no lugar do aplicativo (Atlassian) | não | não, e existia | não | sim | sim | não |
| servidores a mais (S3) | não | talvez | sim | não | sim | talvez |
| linha vizinha na cópia agendada | não | talvez | não | sim | não | sim, e aconteceu |

Três leituras do quadro.

**Nenhuma coluna tem "sim" em todas as linhas.** Quem compra uma proteção só escolhe quais desastres aceita. A identidade de leitura, que dá nome à aula, resolve por completo um dos cinco. É um erro muito comum, e ela é barata, por isso vem primeiro. Não vem sozinha.

**A coluna do tipo é a mais subestimada.** Ela pega três casos, custa pouco e quase nunca está no formulário.

**A coluna da segunda pessoa só tem "talvez" e "não".** O valor dela depende do que lhe mostram. É a única da tabela que piora quando se aumenta a quantidade de pedidos.

Faça o mesmo quadro com os últimos cinco incidentes da sua equipe. A coluna com mais "sim" é o próximo investimento, e costuma não ser a que estava no plano.

## Fechar a leitura junto também quebra
O erro oposto é menos falado. A equipe assustada fecha tudo, e ninguém mais enxerga produção.

Um estudo de campo mostra o preço. Rob Barrett e colegas da IBM acompanharam administradores de sistemas em grandes centros de dados. Em um dos casos, um administrador, que o artigo chama de George, passa horas procurando um defeito com a ajuda de **sete pessoas**. Só ele tem acesso ao sistema com problema. Os outros perguntam, ele responde, eles sugerem comandos. George tinha entendido errado uma configuração. E o engano dele **passou para todos**, porque todos viam pelos olhos dele. Quem achou a causa foi a única outra pessoa com acesso próprio às máquinas [@barrett2004, p. 390-391].

Leia outra vez pensando em identidades. Se as sete pessoas pudessem **olhar** sozinhas, haveria sete leituras independentes do mesmo problema. É a conferência independente da seção anterior, agora do lado do diagnóstico. A leitura ampla é o que torna a escrita restrita suportável.

O mesmo estudo traz um deslize clássico. Uma administradora agenda uma cópia do banco com o serviço no ar. Ao salvar, percebe que ativou a linha vizinha, que faria a cópia com o banco **desligado**. As duas linhas diferiam em um caractere. Ela tinha um minuto até o comando rodar, porque sempre deixava uma folga para esse tipo de engano, e conseguiu desfazer [@barrett2004, p. 391]. Um intervalo entre mandar e acontecer é uma proteção barata, e cabe em qualquer pedido de escrita.

## E a leitura, faz mal a quem?
Dar leitura ampla tem um limite, e ele é o dado das pessoas. O livro do Google avisa que, do ponto de vista da segurança, ler dado sensível pode ser tão danoso quanto alterar, e que leitura ampla demais leva a vazamento em massa [@barrett2020].

O museu tem obras e tem **visitantes**. As duas tabelas não merecem a mesma regra.

- **Dado do acervo.** Leitura para toda a equipe, o dia inteiro.
- **Dado de pessoas.** Leitura mascarada por padrão. O valor completo pede motivo e prazo, como a escrita. A técnica está em [aula:protecao].
- **Segredos.** Ninguém lê. Um programa usa. Se uma pessoa consegue consultar uma chave na tabela de configuração, a identidade de leitura virou identidade de tudo.

O terceiro item merece uma busca hoje. A credencial de escrita guardada em uma tabela que todos leem é o caminho mais curto por dentro da aula inteira.

## O pedido que ninguém recusa
Depois de seis meses, uma equipe fictícia tem 340 pedidos de escrita, todos aprovados, em 40 segundos na média. No papel, o controle é perfeito.

Três perguntas mostram o que ele é. **Quantos foram recusados ou corrigidos?** Zero, em 340, quer dizer que ou os pedidos eram perfeitos, ou ninguém leu. **Quantos se repetem?** Se 210 são a mesma correção, ela devia ser um botão, ou um conserto na origem. **O que aconteceria se a aprovação não existisse?** Se a resposta é "nada", ela custa 340 interrupções e compra uma assinatura.

O sinal de saúde não é o tempo curto. É o número de pedidos **cair**, porque o que se repetia foi resolvido, e os que sobram serem lidos.

## Quem ganha e quem perde poder
Um desenho de acesso distribui poder, e vale olhar para quem.

**Quem autoriza vira gargalo, e às vezes gosta.** A pessoa sem a qual nada anda é consultada, lembrada e temida. Se a lista de quem aprova não muda há dois anos, há alguém sobrecarregado, ou alguém defendendo território. Faça rodízio.

**Quem está começando deixa de aprender.** Escrever em produção assusta e ensina. Se só três pessoas veteranas fazem isso, em dois anos serão as mesmas três, mais cansadas. O pedido em dupla resolve parte do problema: quem começa escreve o pedido, quem sabe confere, e o conhecimento passa.

**A desconfiança encontra alvo.** "Fulano pediu acesso três vezes este mês" pode virar fofoca, e pode ser que Fulano esteja de plantão. Compare com a escala antes de comparar pessoas. O registro existe para reconstruir o que houve com o dado. Usado como placar, ensina todos a pedir por meio de um colega.

**Quem não é da área espera sem saber.** O atendimento que aguarda uma correção não vê a fila. Mostre a ele o andamento. Custa pouco e muda o que ele diz ao público.

Nada disso é motivo para voltar à escrita aberta. São custos do desenho, e quem os esconde perde a confiança de que o desenho precisa.

## "Seu privilégio foi revogado"
Falta a pessoa que tinha a escrita e deixou de ter. Os casos anteriores falam de quem pede. Este fala de quem perde. É composto e fictício, com números inventados.

O e-mail automático saiu em uma sexta, às 18h02:

::: exemplo O aviso que Osvaldo recebeu
"Prezado usuário, seu privilégio de escrita no banco PESAGEM foi revogado por não conformidade. Em caso de dúvida, abra um chamado."
:::

Osvaldo trabalha em uma usina de açúcar. Tinha aquele acesso havia dez anos, desde a noite em que consertou a balança dos caminhões no meio da safra e o diretor mandou "deixar com ele". Na segunda, às 5h10, um caminhão entra com a placa digitada errada, e a pesagem trava. Ele abre a tela, vê a recusa, e só então entende o e-mail. Ficam 38 caminhões parados por 2 horas e 20 minutos. São quase 89 horas de caminhão, com a cana perdendo qualidade no sol.

"Dez anos sem errar um registro", ele diz a Noêmia, que cuida da plataforma. "E eu sou o não conforme."

### Os dois tinham razão antes de sexta
Noêmia tem 14 pessoas com escrita em produção e um apontamento da auditoria com data. No ano passado, um comando sem filtro alterou 212 pesagens de uma vez. Não foi Osvaldo. Ela não lembra a ele, porque sabe como soaria.

Osvaldo não pensa em norma. Para ele, o acesso era a única coisa que a empresa lhe deu por mérito, sem cerimônia e sem aumento. Perdê-lo por mensagem automática foi ouvir que o mérito acabou.

Ela puxa o registro dos últimos 90 dias, coisa que devia ter feito antes. Das 14 pessoas, nove nunca usaram a escrita. Houve 117 alterações, 96 feitas por Osvaldo. Dessas, 71 eram a mesma: placa trocada na entrada. O dado dizia duas coisas ao mesmo tempo. Tirar a escrita de nove pessoas não custaria nada. E Osvaldo era, havia dez anos, **o botão que faltava**.

### Devolver, segurar ou outra coisa
Devolver o acesso naquela manhã acalmaria a balança. Antes do almoço, dois colegas pediriam o deles, com o mesmo argumento, e a auditoria acharia tudo igual. Segurar, e pôr alguém de plantão às 5h, cumpriria a regra. A pessoa do plantão não sabe o que é uma pesagem.

Noêmia faz um terceiro caminho, e ele tem defeitos. Osvaldo volta a escrever por 30 dias, só na tabela de entrada, com o valor de antes e o de depois, e com a balança como segunda pessoa. Nesse mês, os dois constroem o programa "corrigir placa", que serve a qualquer turno. O apontamento da auditoria fica aberto mais um mês, com o nome dela e o motivo.

O que o caminho não resolve: no dia 31, Osvaldo perde o acesso do mesmo jeito. Ganha o próprio nome na tela do programa e a tarefa de ensinar três turnos. Ele diz que está bem. Noêmia não tem certeza, e não finge que tem.

### Explicar muda alguma coisa?
Jerald Greenberg estudou uma perda parecida na forma: a proibição de fumar em uma empresa, anunciada a 732 funcionários de escritório. Os anúncios variavam na quantidade de informação sobre o motivo e no cuidado com o incômodo de cada um. Informação ajudou a aceitar. Cuidado ajudou. Os dois juntos ajudaram ainda mais. Quem fumava muito foi quem **menos** aceitou, e também quem mais ganhou com o anúncio bem feito. Para quem não fumava, a forma do anúncio não fez diferença [@greenberg1994].

Lemos o resumo. Os questionários foram respondidos logo depois do anúncio, e nada diz sobre a segunda-feira seguinte. Mesmo assim, o desenho cabe aqui. As nove pessoas que nunca usaram a escrita podiam receber qualquer e-mail. Osvaldo, não. E uma boa explicação aumenta a aceitação de quem perde **sem transformar a perda em ganho**.

O estudo carrega um risco, e convém dizê-lo. Se o cuidado faz aceitar, ele também serve para passar uma decisão ruim. O teste é a ordem dos fatos: se Noêmia tivesse conversado antes de sexta, teria descoberto as 71 placas, e **a decisão** teria mudado. Conversa que não pode mudar nada é anúncio.

::: exercicio Reescreva o aviso
Você é Noêmia, uma semana antes daquela sexta, já com o registro na mão. Escreva a Osvaldo, em até oito frases, no meio que achar melhor. Diga qual meio escolheu.
:::
::: solucao
Uma versão, dita no posto da balança, às 6h, e confirmada por escrito: "Vou tirar a escrita direta de todo mundo até o fim do mês, inclusive a minha. No ano passado, um comando errado mudou 212 pesagens, e hoje eu não teria como impedir outro. Vi que você fez 96 das 117 correções dos últimos três meses, e 71 foram placa. Isso é um programa que nós devíamos ter feito há anos. Preciso de você para desenhá-lo. Até ele funcionar na sua madrugada, o seu acesso fica. O que mais você conserta que não aparece nesse registro? E o que eu não estou vendo?"

**Correção, de 0 a 5.** Diz o motivo com fato, sem apontar Osvaldo (1). Mostra que olhou o trabalho dele (1). Não retira antes de existir substituto (1). Faz ao menos uma pergunta que pode mudar o plano (1). Diz claramente que a escrita vai acabar, sem esconder no meio do elogio (1).
:::

**Um degrau acima.** Quem é principal lê o registro de uso antes de cortar, e trata a pessoa com mais alterações como a melhor fonte de requisitos da casa. Uma diretora repara em quem criou a situação. "Deixa com ele" foi uma decisão da direção, dita em uma noite de safra, sem prazo e sem reconhecimento no cargo. Durante dez anos, a usina pagou Osvaldo com um acesso. Quando o tirou, ninguém percebeu que estava tirando um pagamento.

## Um programa que age sozinho não tem cuidado
Tudo o que a aula disse sobre pessoas vale com mais força para um assistente que escreve e roda comandos. Ele não cansa e também não hesita. Uma instrução em português, "não altere produção", é um **aviso**, no sentido da nossa tabela: depende de o programa ler, entender e obedecer. A identidade de leitura não depende de nada disso. A aula [aula:menorprivagente] desenvolve o assunto. A regra curta é não dar a um programa que decide uma credencial que você não daria a uma pessoa no primeiro dia.

## Quando não usar
- **Em dia de incidente, com o processo inteiro.** Use a porta de emergência, que faz barulho e não faz perguntas.
- **Quando uma pessoa só cuida do sistema.** Não há segunda chave a exigir. Fique com as duas identidades, o intervalo antes de executar e a cópia que você já testou restaurar. Peça a alguém de fora para ler o registro uma vez por mês.
- **Em ambiente que se joga fora.** Um banco de teste sem dado real, recriado toda noite, pode ser aberto. A leitura por padrão, ali, ensina as pessoas a contornar.
- **No lugar de consertar a causa.** Se a equipe corrige o mesmo dado toda semana, o problema não é quem tem escrita.

# agora
## Uma hora na segunda-feira
**Dez minutos: conte.** Quantas identidades de pessoas conseguem alterar o banco de produção neste momento? Conte as pessoais, as compartilhadas e a que está escrita no programa. Se a resposta demorar mais de dez minutos, essa demora é o primeiro achado.

**Dez minutos: teste a sua.** Abra a conexão que você usa todo dia. Peça para começar uma transação, tente alterar uma linha inofensiva e **desfaça**. Se a alteração foi aceita, a sua leitura por padrão é um aviso. Combine o teste com alguém antes, e faça primeiro fora de produção.

**Vinte minutos: leia o último mês.** Que alterações manuais houve? Agrupe por tipo. Marque as três mais repetidas.

**Dez minutos: escreva um pedido.** Pegue uma alteração do mês passado e preencha a ficha abaixo como se fosse hoje. O campo que você não souber preencher é o que faltava na hora.

**Dez minutos: escolha uma coisa.** Uma identidade de consulta que ainda não existe, um botão para a alteração mais comum, ou uma busca por credenciais guardadas em tabela que todos leem. Só uma.

## O pedido de escrita, preenchido
| campo | exemplo |
|---|---|
| quem pede | Rute |
| por quê | obra 3 foi transferida na reforma; chamado 418 |
| onde | acervo, banco de produção, tabela `obras` |
| o que muda | `sala` da obra 3: de `B` para `C` |
| quantas linhas | 1 |
| de que tipo | obra (não é coleção, não é empréstimo) |
| como desfazer | o mesmo pedido, de `C` para `B` |
| o que confirma | a consulta da obra 3 mostra `C`, e o total por sala fecha |
| quem aprova | Davi, que viu a obra na sala C |
| vale até | hoje, 15h |

Compare com "preciso de acesso de escrita por uma hora, urgente". O segundo pede um poder. O primeiro pede uma mudança. Quem aprova o primeiro consegue discordar de alguma coisa.

O campo do tipo parece excesso de zelo. Ele custa três palavras e é o que faltou em 883 casos.

## Seis perguntas para uma ferramenta de acesso
Há produtos que prometem tudo o que esta aula descreve. Leve as perguntas à demonstração e peça que mostrem na tela.

1. "Entrem com a identidade de consulta e tentem gravar. Quem recusou: a ferramenta ou o banco?" Se foi a ferramenta, pergunte o que acontece com quem se conecta por fora dela.
2. "Aprovem um pedido e troquem uma letra do comando antes de executar." Precisa ser recusado.
3. "O que aparece na tela de quem aprova?" Procure linhas afetadas, tipo e valores de antes. Um campo de texto com o motivo não serve.
4. "A ferramenta está fora do ar e o banco também. Como eu entro?" A resposta tem de existir e ter sido ensaiada.
5. "Quem administra a ferramenta consegue apagar o registro dela?"
6. "Quero ir embora. As identidades e o registro saem em que formato?"

A primeira separa barreira de aviso em um minuto.

## Exercícios
::: exercicio 1. Aviso, modo ou identidade?
Classifique e diga quem consegue desligar. (a) O terminal de produção tem fundo vermelho. (b) A ferramenta de consulta abre em modo de leitura, com um cadeado que se clica. (c) O usuário do painel só recebeu direito de consulta. (d) O contrato diz que o fornecedor "não alterará dados". (e) A equipe consulta uma réplica que recusa qualquer gravação.
:::

::: solucao
(a) Aviso. Qualquer um ignora sem perceber. (b) Modo. A própria pessoa desliga, com um clique. (c) Identidade. Só quem administra o banco. (d) Aviso, com efeito jurídico: não impede, e muda quem responde depois. (e) Identidade, e das mais fortes: quem consulta não tem como mudar o papel do servidor. Falta conferir se a mesma credencial também entra no original.
:::

::: exercicio 2. A tabela nova
Uma equipe criou o papel de consulta e deu leitura em todas as tabelas do esquema. Um mês depois, Rute reclama que não enxerga a tabela `restauros`. Alguém propõe dar a ela o papel de dona, "só para resolver". O que aconteceu, qual é o conserto e o que está errado na proposta?
:::

::: solucao
O comando deu leitura nas tabelas que existiam naquele dia. A tabela nova nasceu fora dele. O conserto tem duas partes: dar leitura em `restauros` agora, e definir o padrão para as tabelas futuras, em nome de **quem cria** as tabelas.

A proposta troca uma leitura que falta por poder total. É assim que a escrita permanente renasce: cada falta pequena é resolvida com uma permissão grande. O defeito, aliás, é bom sinal. O padrão era negar, e a falha apareceu como falta, com alguém reclamando. No desenho contrário, a tabela nova nasceria aberta e ninguém diria nada.
:::

::: exercicio 3. Complete a proteção
O pedido "apagar os empréstimos encerrados antes de 2015" foi aprovado, com a quantidade esperada de 1.200. Rodou, apagou 1.200 linhas, e entre elas havia 40 empréstimos ainda abertos. Como a quantidade bateu? Que conferência teria pego?
:::

::: solucao
A quantidade esperada foi medida com o **mesmo** filtro errado que apagou. Se a pessoa roda a consulta, anota 1.200 e pede para apagar 1.200, as duas concordam por construção. É a segunda pessoa que ouviu a primeira.

Pegaria uma conferência independente: "quantos empréstimos abertos existem antes e depois?". O número não pode mudar. Regra geral: além de dizer o que muda, o pedido diz **o que não pode mudar**, medido de outro jeito. É a verificação de integridade de Clark e Wilson.
:::

::: exercicio 4. Onde a indução quebra
O teorema da leitura diz que nenhuma sequência de operações de $R$ muda o estado. Dê três exemplos reais em que uma identidade "de leitura" muda o estado, e diga que parte da hipótese cada um viola.
:::

::: solucao
(1) Chama uma função que roda com o poder da dona. A operação "consultar" entrou em $R$ sem que se olhasse o que ela executa. (2) A tabela nova nasceu com escrita para todos. $R$ mudou depois da prova: a hipótese valia para o conjunto antigo. (3) A pessoa lê, em uma tabela de configuração, a credencial de escrita, e entra com ela. A sequência saiu de $R$: a leitura deu acesso a outra identidade.

O terceiro é o mais importante. A prova fala do que a identidade faz. Não fala do que ela **aprende**.
:::

::: exercicio 5. A conta da aprovação
Uma equipe recebe 200 pedidos por ano. Um em cada cinquenta tem erro. O erro médio custa 3.000, e uma aprovação custa 15. (a) Que $q$ mínimo justifica a aprovação? (b) Os pedidos se dividem: 180 são trocas de sala, com erro de 200; 20 são exclusões, com erro de 28.200. O que muda?
:::

::: solucao
(a) $p\,q\,L > w$ dá $0{,}02 \times q \times 3.000 > 15$, logo $q > 0{,}25$. Uma conferência que pega um erro em cada quatro já se paga.

(b) A média não mudou: $(180 \times 200 + 20 \times 28.200)/200 = 3.000$. A decisão muda. Para trocas de sala, $0{,}02 \times q \times 200 = 4q$, que nunca chega a 15, nem com $q = 1$. Para exclusões, $564q > 15$ pede $q > 0{,}03$. Tire a aprovação de 180 pedidos, ponha registro e um botão, e use a atenção que sobrou para que Davi leia de verdade os outros 20.
:::

::: exercicio 6. A segunda chave no mesmo bolso
Dê duas situações em que há duas aprovações no registro e uma só decisão na prática. Para cada uma, proponha uma mudança que custe pouco.
:::

::: solucao
Primeira: a pessoa que pede e a que aprova usam a mesma credencial, ou uma delas pode aprovar em nome da outra. Mudança: a plataforma lê quem é cada uma e recusa a repetida. Segunda: Davi aprova pelo celular, lendo o título, enquanto dirige a reunião. Mudança: a tela de aprovação mostra as linhas afetadas, com antes e depois, e só libera o botão depois delas.

Também vale: a chefe pede, e quem aprova é subordinado dela. Duas pessoas, uma vontade. A mudança é a aprovação vir de fora da linha de comando, ou parte dos pedidos ser relida depois por outra pessoa.
:::

::: exercicio 7. Desenhe para uma equipe de duas pessoas
Uma cooperativa fictícia de costura tem um sistema de encomendas e duas pessoas de tecnologia. Uma tira férias em janeiro. Desenhe a leitura por padrão, a escrita e a emergência. O que você abandona da aula?
:::

::: solucao
Mantém: duas identidades por pessoa; conexão do dia a dia em leitura; pedido escrito com tipo e quantidade; ensaio que mostra o efeito; meio minuto de intervalo; cópia de segurança restaurada de verdade uma vez por mês.

Abandona: segunda pessoa obrigatória. Em janeiro ela não existe, e uma regra impossível ensina a desobedecer. No lugar, a revisão **depois**: na volta, a colega lê o registro de janeiro. Para exclusões, a segunda chave pode ser alguém da coordenação, que não entende de banco e sabe dizer se aquelas encomendas deviam sumir. Muitas vezes é a pergunta certa.
:::

## Um caso de qualificação: o banco que todos podiam mexer
O Banco Alameda, fictício, tem 60 pessoas com escrita no banco de contas. Em maio, uma correção errada alterou o endereço de 4.100 clientes. A área de auditoria exigiu "acesso zero a produção". Você tem estes fatos.

1. No trimestre houve 520 alterações manuais. Delas, 390 são o mesmo ajuste de cadastro, pedido pelo atendimento.
2. A correção de maio foi aprovada por uma segunda pessoa em 25 segundos. A tela mostrava o motivo e o nome de quem pediu.
3. No último incidente grave, o diagnóstico levou 50 minutos. O time estima que teria levado 15 se mais gente enxergasse os dados.
4. A réplica de leitura contém nome, documento e saldo, sem máscara, e 210 pessoas a consultam.
5. O atendimento promete ao cliente corrigir o cadastro em um dia. Hoje leva 40 minutos.

A diretora de operações diz que acesso zero vai parar o banco. O auditor diz que qualquer outra coisa é inaceitável.

**Pedido.** Em até três páginas: o que "acesso zero" resolve e o que piora; o desenho que você propõe, com datas; o que fazer com os fatos 2 e 4; o que responde a cada um dos dois; e três medidas para o próximo trimestre.

::: solucao
**O que "acesso zero" faz.** Resolve a alteração errada feita à mão. Piora o diagnóstico (fato 3), quebra a promessa ao cliente (fato 5) e não toca na maior exposição do conjunto, que é o fato 4. O auditor pediu uma coisa que não cobre o risco que mais o preocuparia.

**O desenho.** Primeiro mês: identidade de consulta para as 60 pessoas, com máscara nos dados pessoais; a conexão padrão passa a ser essa. Segundo mês: um programa para o ajuste de cadastro, usado pelo próprio atendimento, com valor de antes e de depois. Isso elimina 390 das 520, ou 75%. Terceiro mês: escrita permanente retirada; as 130 restantes, por pedido com prazo; emergência ensaiada. Também é defensável fechar antes a escrita de quem não alterou nada no trimestre.

**O fato 2.** A segunda pessoa existia e não conferiu, porque a tela não mostrava o que conferir. Trocar a pessoa não resolve. A tela passa a mostrar quantidade, tipo, valores de antes e o que não pode mudar. A de maio teria aparecido como "4.100 linhas" em um pedido que falava de uma.

**O fato 4.** É o mais urgente, e ninguém tinha pedido. Máscara na réplica, valor completo só com motivo, e uma lista de quem precisa mesmo, entre as 210. A decisão sobre a base legal e a comunicação cabe a quem responde por proteção de dados no banco.

**As respostas.** À diretora: o ajuste de cadastro vai ficar mais rápido do que é, e o diagnóstico também. Ao auditor: ninguém altera sem pedido, prazo, segunda pessoa e trilha, e ele ganha um controle que não pediu. "Acesso zero" para quem **altera** é viável no terceiro mês. Para quem **olha**, seria um risco.

**Três medidas.** Alterações manuais por mês, que devem cair. Parcela dos pedidos recusados ou corrigidos na aprovação, que não pode ser zero. Tempo até o diagnóstico nos incidentes.

**Critérios de correção.** Separar alterar de olhar (25%). Ver que o fato 1 é um programa que falta (20%). Explicar por que a aprovação de maio falhou sem culpar quem aprovou (20%). Achar o fato 4 (20%). Responder aos dois sem ceder ao que está errado em cada pedido (15%).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Mostrar primeiro o efeito da mudança, e só depois a explicação de quem pede, faz a segunda pessoa pegar mais erros?

**Método.** Monte 24 pedidos de alteração em um banco fictício. Plante erros em 6: filtro largo, tipo trocado, valor de antes desatualizado, objeto vizinho. Sorteie os participantes entre duas telas: explicação primeiro, ou efeito primeiro. Meça os erros pegos, os pedidos certos recusados e o tempo.

**Dado.** As decisões e o tempo por pedido. Cerca de 40 pessoas que já trabalhem com bancos de dados.

**Ameaças à validade.** Um quarto dos pedidos com erro é muito mais que na vida real, e deixa as pessoas alertas. Inclua um grupo com um erro em 24. Quem participa sabe que está sendo observado. E pegar um erro inventado não prova que se pegaria um verdadeiro.

**Por que vale.** Os estudos em hospitais quase não observaram conferência independente. Aqui ela pode ser criada de propósito.

# lembrar
## O que está firme e o que é aposta
**Firme.** Uma trava que a própria pessoa desliga protege do deslize, e não da credencial roubada. Uma identidade sem operações que alterem não altera, e a hipótese precisa ser vigiada. Fazer a ação certa no objeto errado é coisa de gente experiente.

**Provável.** Prender a aprovação ao conteúdo, mostrar o efeito e exigir o tipo pegam erros que a contagem não pega. A sustentação vem de casos e de raciocínio, e não de experimento.

**Contestado.** Que uma segunda pessoa reduza erros. Na medicina, onde se mediu, o ganho não apareceu, e a conferência medida quase nunca era independente. Em software, não encontramos nesta busca um estudo equivalente.

## Impedir, conferir ou desfazer
::: debate Onde pôr o próximo esforço?
**Impedir.** Clark e Wilson querem que o dado só mude por operações certificadas, executadas por pessoas separadas [@clark1987]. É a tradição da contabilidade, e a mais antiga.

**Conferir antes de valer.** Nagaraja e colegas propõem rodar a mudança em um pedaço do sistema que recebe tráfego real, sem que o público veja, e só depois incorporá-la. O protótipo deles teria pegado 28 dos 42 erros observados, dois terços. O teste fora do sistema teria pegado 17 [@nagaraja2004].

**Desfazer.** A Atlassian saiu do seu caso prometendo que nada seria destruído sem uma etapa anterior reversível [@atlassian2022]. Quem defende esta linha aceita que o erro vai passar.

**Quando cada um tem razão.** Impedir, quando a alteração é conhecida e se repete. Conferir, quando o erro se manifesta depressa e dá para vê-lo em um pedaço. Desfazer, quando não se sabe de antemão o que pode dar errado, e o dado permite voltar. Dinheiro que saiu e mensagem que foi lida não voltam. A aula começa pelo primeiro e não confia só nele.
:::

## Problemas em aberto
::: aberto A conferência independente funciona?
Westbrook e colegas quase não a observaram e, por isso, não puderam medir o efeito [@westbrook2021]. A pergunta vale para remédio e para banco de dados.

**Como investigar.** Criar a independência de propósito, como no projeto acima. **Ameaça:** ela custa caro, e as pessoas a transformam em cópia assim que ninguém olha.
:::

::: aberto Quanto a leitura ampla acelera o diagnóstico?
O caso de George é forte e é um só [@barrett2004]. Não encontramos, nesta busca, um estudo que compare equipes com muita e com pouca leitura no tempo de resolver um incidente.

**Como investigar.** Simular o mesmo defeito para grupos em que só uma pessoa vê, e em que todas veem. Medir tempo e número de hipóteses diferentes levantadas. **Ameaça:** muita gente olhando pode também atrapalhar.
:::

::: aberto O que é "só leitura" para um programa que decide?
Um assistente com leitura ampla não altera o banco. Pode, porém, mandar o que leu para outro lugar, ou convencer uma pessoa a alterar. A prova da aula fala do estado do sistema, e não do efeito no mundo. [aula:agenteseg] entra nesse terreno.

**Como investigar.** Descrever o que o programa pode **causar**, e não só o que pode gravar, e testar com tarefas em que ler já é suficiente para o dano. **Ameaça:** a lista de danos sai da imaginação de quem testa.
:::

## O que faria esta aula mudar de conselho
Se as alterações manuais de uma equipe caíssem a zero, a escrita humana poderia deixar de existir, e a aula inteira caberia na porta de emergência. Se se mostrasse que a espera por autorização causa mais dano que os erros que evita, em um setor específico, o padrão certo ali seria escrita com intervalo e volta garantida. E se um dia desfazer for tão barato quanto fazer, impedir perde a graça.

## Para levar
- Pergunte de toda proteção: quem consegue desligar?
- Dê leitura a muita gente e escrita a quase ninguém.
- Peça uma mudança, e não um poder.
- Diga quantos, de que tipo, como estavam antes e o que não pode mudar.
- Quem aprova precisa ver o efeito antes da explicação.
- A autorização diz **onde**, e não só por quanto tempo.
- Pedido que se repete é um botão que falta.
- Dado de pessoa não é acervo: ler também pede motivo.
- Espere meio minuto antes de alterar, e alguns dias antes de destruir.
