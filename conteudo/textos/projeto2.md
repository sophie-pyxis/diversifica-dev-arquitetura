# ideia
## A agenda vive em dois lugares, e eles discordam por um tempo
Enquanto o programa roda, existem duas agendas. Uma está na memória e muda a cada comando. A outra está no arquivo e só muda quando você grava. Entre um momento e outro, elas dizem coisas diferentes.

::: definicao Ler, mudar e gravar
**Ler, mudar e gravar** é trazer o dado do disco para a memória, alterar a cópia e escrever de volta. O arquivo guarda o que dura. A memória guarda o que está em andamento. Quem lê o arquivo no meio do caminho vê a versão antiga.
:::

Quase todo sistema com que você vai trabalhar faz isso, do aplicativo de banco ao cadastro do posto de saúde. E os defeitos mais caros moram no intervalo: o programa para antes de gravar, para **enquanto** grava, ou duas pessoas gravam uma por cima da outra. As três coisas acontecem nesta aula.

## Uma lista de telefones tem mais gente do que parece
A agenda parece um projeto só seu. Ela não é.

```svg alt="Uma ficha com o telefone de Iara ligada a quatro caixas: a pessoa de quem o dado fala, Marta que decide o uso, Rui que cuida e corrige, e Téo que usa" legenda="Uma ficha, quatro relações. Quando alguém disser que é dono do dado, pergunte de qual das quatro está falando."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><rect x="14" y="84" width="124" height="112" rx="10" fill="#f3ead2" stroke="#8a6d3b" stroke-width="2.5"/><text x="76" y="118" fill="#1d2630" font-size="20" text-anchor="middle" font-weight="700">Iara</text><text x="76" y="146" fill="#15803d" font-size="19" text-anchor="middle" font-weight="700">5550-55</text><text x="76" y="176" fill="#5b4a22" font-size="16" text-anchor="middle" font-weight="400">uma ficha</text><path d="M138 140L186 40" stroke="#facc15" stroke-width="2.5"/><rect x="186" y="12" width="202" height="56" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="36" fill="#facc15" font-size="18" text-anchor="start" font-weight="700">Pessoa</text><text x="200" y="58" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="400">de quem o dado fala</text><path d="M138 140L186 106" stroke="#6aaeff" stroke-width="2.5"/><rect x="186" y="78" width="202" height="56" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="102" fill="#6aaeff" font-size="18" text-anchor="start" font-weight="700">Marta</text><text x="200" y="124" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="400">decide o uso</text><path d="M138 140L186 172" stroke="#34d399" stroke-width="2.5"/><rect x="186" y="144" width="202" height="56" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="168" fill="#34d399" font-size="18" text-anchor="start" font-weight="700">Rui</text><text x="200" y="190" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="400">cuida e corrige</text><path d="M138 140L186 238" stroke="#f472b6" stroke-width="2.5"/><rect x="186" y="210" width="202" height="56" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="200" y="234" fill="#f472b6" font-size="18" text-anchor="start" font-weight="700">Téo</text><text x="200" y="256" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="400">usa</text></svg>
```

| Quem | O que pede | O que está protegendo |
|---|---|---|
| Marta, coordenadora, **quem pediu** | "Preciso avisar todo mundo na sexta, se chover forte." | as pessoas chegarem bem em casa |
| Rui, da secretaria, **quem cuida das fichas** | "Ninguém mexe sem falar comigo." | dez anos de fichas corretas; é ele quem ouve quando um número está errado |
| Téo, representante da turma, **quem vai usar** | "Me passa a lista para eu montar o grupo." | que ninguém fique de fora |
| Lúcia, professora de informática, **quem revisa** | "E se faltar luz no meio da gravação?" | que o programa aguente um dia ruim |
| As pessoas da turma, **de quem são os números** | quase nunca são perguntadas | o próprio telefone, e o direito de dizer quem o tem |

Repare na última linha. Ela não tem nome. Em muitos projetos é assim: as pessoas do dado aparecem como "os registros".

## "Dono do dado" quer dizer quatro coisas
Rui diz "essas fichas são minhas". Marta diz "são da escola". Uma aluna diz "o telefone é meu". Os três têm razão, porque usam a mesma palavra para coisas diferentes.

| Sentido | Quem | A pergunta que essa pessoa responde |
|---|---|---|
| de quem o dado fala | a pessoa do telefone | "posso usar o seu número para isto?" |
| quem decide o uso | a escola, representada por Marta | "para que guardamos isto?" |
| quem cuida | Rui | "este número está certo?" |
| quem usa | Téo | "do que você precisa, e até quando?" |

A lei brasileira dá nome aos dois primeiros. **Titular** é a pessoa a quem os dados se referem. **Controlador** é quem toma as decisões sobre o tratamento [@lgpd, art. 5º, V e VI]. E toda pessoa tem assegurada a titularidade dos seus dados pessoais [@lgpd, art. 17]. A lei não vale quando alguém trata dados para fins particulares e sem interesse econômico [@lgpd, art. 4º, I]. A agenda do seu celular fica de fora. A da escola, não.

Rui não aparece nessa lista com o nome que ele usaria. Quem cuida do dado raramente aparece. Mas é ele quem sabe que o telefone de Davi mudou em março. **Reconhecer o trabalho dele não exige dizer que ele é o dono.** Exige perguntar a ele. Os papéis de uma empresa inteira ficam em [aula:donos] e [aula:papeldado].

# imagine
## A caixa de fichas acerta no gesto e esconde três coisas
A caixa mostra bem o principal: achar a ficha e corrigir, em vez de criar outra. Ela esconde o resto.

- Uma ficha está em um lugar só. Se Rui a tirou da caixa, ninguém mais a corrige ao mesmo tempo. Um arquivo pode ser copiado por dez pessoas, e cada uma muda a sua cópia.
- Para levar a caixa embora, alguém teria de sair com ela debaixo do braço. Copiar o arquivo não faz barulho nem deixa espaço vazio. **É por isso que pedir importa mais no computador do que no papel.**
- Rui lembra. A ficha diz "Iara", e ele sabe que há duas Iaras na turma e que uma delas prefere ser chamada de Lia. O programa só sabe o que tem campo.

# preveja
## Procurar pelo nome exato erra mais do que se imagina
O programa acha a pessoa com `p["nome"] == nome`. Preveja: quais destes cinco jeitos de digitar encontram alguém?

```python rodar
agenda = ["iara", "josé luiz"]
for digitado in ["Iara", "iara ", "Jose Luiz", "José Luís", "Lia"]:
    limpo = digitado.strip().lower()
    print(digitado, "|", digitado in agenda, "|", limpo in agenda)
```

A segunda coluna é a busca exata. A terceira vem depois da limpeza. Limpar resolve maiúsculas e espaços. Não resolve o acento, o `s` no lugar do `z`, nem o nome pelo qual a pessoa é chamada.

Isso tem medida. Peter Christen, da Universidade Nacional da Austrália, cita um estudo em três bases de hospitais: de 23% a 36% dos nomes não batiam quando se exigia igualdade [@christen2006, p. 3]. E ele faz um alerta que muda a conversa. Uma palavra comum tem uma grafia certa. **Um nome costuma ter várias, e nenhuma está errada** [@christen2006, p. 3, 5]. O programa que "corrige" `Thaís` para `Tais` não limpou o dado. Trocou o nome de alguém.

Por isso, quando a busca não acha, o melhor aviso não é "não existe". É "não achei com esta grafia".

## Você acha que o dado virá quando pedir?
Agora uma previsão sobre pessoas. Pesquisadores publicam artigos com uma frase que promete: "os dados estão disponíveis mediante pedido". De cada 100 que prometem, quantos entregam?

Mirko Gabelica e colegas pediram. Entre 1.792 artigos em que os autores diziam aceitar compartilhar, 1.669 pedidos ficaram sem resposta ou receberam um não. Os dados chegaram em 123 casos, 6,8% [@gabelica2022]. Caroline Savage e Andrew Vickers tinham tentado antes, em menor escala. Dez pedidos renderam um conjunto de dados [@savage2009].

É cedo para concluir que as pessoas mentem. Leia os motivos do segundo estudo: troca de emprego, falta de tempo, o trabalho de arrumar os dados, vontade de terminar a própria análise. O único pedido atendido também ensina algo. A pessoa quis saber para que serviria. Depois de uma conversa sobre o plano e os campos necessários, mandou tudo arrumado em poucas horas [@savage2009].

Compare com o que Jillian Wallis e colegas viram ao acompanhar por dez anos um centro de pesquisa, com 43 entrevistas. Cerca de metade das pessoas já tinha recebido um pedido direto de dados, e elas disseram que atenderam. Quem pedia quase sempre era alguém conhecido e de confiança. As condições mais citadas foram publicar primeiro e receber o crédito [@wallis2013].

::: debate Os estudos se contradizem?
Um encontrou 7% de entrega. O outro, gente que diz entregar. As situações são diferentes. No primeiro, desconhecidos escreveram a quem publicou uma promessa genérica. No segundo, colegas pediram a colegas, e o relato é de quem recebeu o pedido, que tende a lembrar melhor do que fez de bom.

A leitura da aula é modesta: a política escrita sozinha não faz o dado andar. Ajudam a confiança, uma finalidade clara e pouco trabalho para quem entrega. Os três dependem de como você pede.
:::

# rodar
## A luz acaba no meio da gravação
Lúcia perguntou o que acontece se faltar luz. Não precisa esperar um temporal. Dá para imitar: grave só um pedaço do texto e veja o que sobra.

```python rodar
import json
from pathlib import Path

caminho = Path("agenda.json")
agenda = [{"nome": "Iara"}, {"nome": "Davi"}, {"nome": "Noa"}]
caminho.write_text(json.dumps(agenda), encoding="utf-8")

agenda.append({"nome": "Caio"})
texto = json.dumps(agenda)
caminho.write_text(texto[:30], encoding="utf-8")
print(caminho.read_text(encoding="utf-8"))
```

A turma inteira virou uma ficha e meia. Gravar apaga o antigo **antes** de terminar o novo. Se algo interrompe, não há nem um nem outro.

O conserto é não tocar no arquivo bom até o novo estar pronto. Escreva em outro arquivo e, no fim, troque o nome.

```python rodar
import json
from pathlib import Path

caminho = Path("agenda.json")
novo = Path("agenda.novo")
agenda = [{"nome": "Iara"}, {"nome": "Davi"}, {"nome": "Noa"}]
caminho.write_text(json.dumps(agenda), encoding="utf-8")

agenda.append({"nome": "Caio"})
texto = json.dumps(agenda)
novo.write_text(texto[:30], encoding="utf-8")
print("caiu no meio:", len(json.loads(caminho.read_text())))

novo.write_text(texto, encoding="utf-8")
novo.replace(caminho)
print("foi até o fim:", len(json.loads(caminho.read_text())))
```

```svg alt="No passo um, o arquivo bom com 3 pessoas fica intacto enquanto o novo é escrito ao lado. No passo dois, o novo assume o nome e a agenda tem 4 pessoas" legenda="O arquivo bom só sai de cena quando o outro está completo. Se a escrita parar no passo 1, a versão de 3 pessoas continua valendo."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="20" y="30" fill="#e6edf3" font-size="18" text-anchor="start" font-weight="700">1. Escrever ao lado</text><rect x="16" y="44" width="172" height="66" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="102" y="72" fill="#34d399" font-size="17" font-weight="700" text-anchor="middle" font-family="monospace">agenda.json</text><text x="102" y="96" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">3 pessoas</text><rect x="212" y="44" width="172" height="66" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="298" y="72" fill="#facc15" font-size="17" font-weight="700" text-anchor="middle" font-family="monospace">agenda.novo</text><text x="298" y="96" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">em obras</text><path d="M298 112C298 150 210 142 202 178" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M195 174l6 11 8-9z" fill="#facc15"/><text x="20" y="166" fill="#e6edf3" font-size="18" text-anchor="start" font-weight="700">2. Trocar o nome</text><rect x="114" y="190" width="172" height="66" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="218" fill="#34d399" font-size="17" font-weight="700" text-anchor="middle" font-family="monospace">agenda.json</text><text x="200" y="242" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">4 pessoas</text><text x="200" y="282" fill="#a9b7c6" font-size="16" text-anchor="middle" font-weight="400">parou antes? vale a de 3</text></svg>
```

Com a troca de nome, quem abre `agenda.json` encontra a turma antiga ou a nova, e nunca um pedaço. A troca é **atômica**: acontece inteira ou não acontece. O padrão POSIX, seguido por Linux e macOS, exige isso, e a documentação do Python registra a exigência ao descrever `os.replace` [@pyos]. Os dois arquivos precisam estar no mesmo disco.

::: limite Atômica não quer dizer gravada para sempre
A troca protege contra o programa que para. A queda de energia é mais dura, porque o sistema operacional pode adiar e reordenar o que manda ao disco. Thanumalayan Pillai e colegas examinaram onze programas muito usados, entre eles o Git e o SQLite. Acharam 60 pontos em que uma queda no momento errado podia causar problema [@pillai2014, p. 433]. Os riscos mudavam conforme o sistema de arquivos.

Se gente experiente tropeça ali, a sua agenda pode começar com duas defesas: a troca de nome e uma cópia de segurança em outro lugar. Quem precisa de garantia maior usa um banco de dados ([aula:transacao]).
:::

## Duas pessoas gravam, e uma some
Agora o problema que não precisa de queda de luz. Na segunda de manhã, Rui abre a agenda para corrigir o telefone de Iara. Téo abre a mesma agenda para incluir Caio. Cada um tem a sua cópia na memória.

```python rodar
import json
from pathlib import Path

caminho = Path("agenda.json")
inicio = [{"nome": "Iara", "fone": "5550-21"}]
caminho.write_text(json.dumps(inicio), encoding="utf-8")

rui = json.loads(caminho.read_text())
teo = json.loads(caminho.read_text())
rui[0]["fone"] = "5550-55"
teo.append({"nome": "Caio", "fone": "5550-90"})
caminho.write_text(json.dumps(rui), encoding="utf-8")
caminho.write_text(json.dumps(teo), encoding="utf-8")

for pessoa in json.loads(caminho.read_text()):
    print(pessoa["nome"], pessoa["fone"])
```

Caio entrou. A correção de Rui desapareceu, sem erro e sem aviso. O nome disso é **atualização perdida**. Hal Berenson e colegas a descreveram com precisão para bancos de dados: um lê, o outro grava, e o primeiro grava por cima com base no que tinha lido [@berenson1995, p. 7].

Pense na conversa da terça. Rui diz: "eu corrigi isso ontem". Marta olha a agenda, e o número é o antigo. Rui parece descuidado, ou mentiroso. Téo nem sabe que apagou algo. **O programa criou um conflito entre duas pessoas que fizeram tudo certo.** Antes de procurar quem errou, pergunte se o sistema deixou o trabalho de alguém sumir.

# linhas
## Nome não identifica ninguém
O projeto usa o nome para achar a ficha. Funciona até entrar a segunda Iara. Aí o programa troca o telefone da primeira, e ninguém percebe.

O caso fica pior se alguém guardar a agenda como um dicionário, com o nome como chave. Veja o que acontece ao ler um texto JSON com a chave repetida:

```python rodar
import json

texto = '{"Iara": "5550-21", "Iara": "5550-88"}'
print(json.loads(texto))
```

A primeira Iara sumiu. O módulo do Python fica com o último valor e não avisa [@pyjson]. O padrão do JSON recomenda que as chaves sejam únicas. Diz também que, com repetição, o comportamento é imprevisível: alguns programas ficam com o último valor, outros dão erro [@rfc8259, seção 4].

::: definicao Identificador
**Identificador** é um valor que aponta para um registro só e não muda quando a pessoa muda. Telefone muda. Nome muda. Um número sem significado, como `17`, não tem motivo para mudar.
:::

Quem escolhe o número é o programa: o maior que já existe, mais um.

```python rodar
agenda = [
    {"id": 1, "nome": "Iara", "fone": "5550-21"},
    {"id": 2, "nome": "Iara", "fone": "5550-88"},
]
proximo = max([p["id"] for p in agenda], default=0) + 1
agenda.append({"id": proximo, "nome": "Caio", "fone": "5550-90"})
for p in agenda:
    if p["nome"] == "Iara":
        print(p["id"], p["nome"], p["fone"])
```

A busca por nome agora devolve **uma lista de candidatas**, e a pessoa escolhe pelo número. `default=0` responde pela agenda vazia.

::: teorema Nenhum número se repete
Se a agenda começa sem números repetidos e só cresce por essa regra, ela continua sem repetidos.
:::

::: demonstracao
Seja $m$ o maior número presente, ou 0 se a agenda está vazia. O novo é $m + 1$, maior que todos os outros. Logo é diferente de cada um deles. Os antigos não mudaram e já eram diferentes entre si. Remover fichas não cria repetição. $\blacksquare$
:::

A regra tem um furo que a prova não esconde. Se você remover a ficha 3, que era a maior, a próxima também será a 3. Um papel antigo com "ficha 3" passa a apontar para outra pessoa. O conserto é guardar no arquivo o último número usado, e nunca voltar atrás.

## O nome do campo escolhe quem cabe na agenda
Agora o segundo eixo da aula, em uma linha de código: `"nome"`. Que nome? Marta quer o da matrícula, porque precisa bater com os documentos. Téo quer o que a turma usa. Uma aluna é chamada de Dani há anos e pede: "não ponha o outro nome em uma lista que todo mundo vai ver".

| Escolha | O que ganha | O que custa |
|---|---|---|
| um campo, com o nome da matrícula | bate com os papéis | expõe a Dani, e o Téo não reconhece metade dos nomes |
| um campo, com o nome de uso | a turma se reconhece | Rui não consegue conferir com a matrícula |
| dois campos: `nome` para mostrar e `nome_matricula` só na secretaria | cada um vê o que precisa | mais trabalho, e alguém precisa decidir quem vê o segundo |

A terceira é a melhor neste caso, e o custo dela não é pequeno. Rui passa a manter dois nomes certos. Marta precisa dizer por escrito quem pode ver o da matrícula. E a lista da turma nem deve ter o segundo campo. **O dado que não está no arquivo não vaza.**

O W3C, grupo que cuida dos padrões da web, dá um conselho parecido para quem cria formulários. Pergunte se você precisa mesmo separar nome e sobrenome. Aceite espaços, hífens e nomes de uma letra. E, se vai falar com a pessoa, pergunte como ela quer ser chamada [@w3cnomes].

A disputa sobre o campo já virou norma. No Brasil, um decreto de 2016 manda que os cadastros do governo federal tenham o campo "nome social" em destaque. Ele é o nome pelo qual a pessoa travesti ou transexual se identifica e é reconhecida. O nome civil acompanha o registro e serve só para uso administrativo interno [@decreto8727, arts. 1º e 3º]. O decreto vale para órgãos federais. Escolas de estados e municípios seguem as regras da própria rede; pergunte à sua.

Maria Lúcia Lima estudou o que aconteceu no Pará, depois que o governo autorizou o nome social nas escolas públicas em 2008. A tese registra oposições e dificuldades para aplicar a norma, e ouviu a história de vida de oito pessoas. Ela conclui que a inclusão depende de muitos fatores, e que as políticas de inclusão são um deles [@lima2013]. Um campo não resolve o respeito. A falta dele atrapalha todos os dias.

## Linha a linha de um pedido de dado
Pedir bem poupa a pessoa de imaginar o pior. Compare duas mensagens de Téo para Rui.

- "Oi, preciso da planilha da turma. É urgente!"
- "Oi, Rui. A Marta pediu um grupo para avisos de chuva. Preciso do nome e do telefone de quem aceitar entrar, e de mais nada. Eu e ela veremos a lista. Apago em dezembro. Se algum número estiver errado, eu te aviso. Dá para ser até quinta?"

| Parte | O que evita |
|---|---|
| para quê | que o dado sirva depois para outra coisa |
| quais campos | receber endereço e nota sem precisar |
| quem vai ver | surpresa |
| até quando | cópias esquecidas |
| o que você devolve | que só um lado ganhe |
| quando precisa, com a verdade | pressa inventada |

As três primeiras linhas também são princípios da lei: finalidade informada, uso compatível com ela e o mínimo necessário [@lgpd, art. 6º, I a III]. Quem pede assim já fez metade da análise que uma empresa faria.

# quebre
## Quinta, 17 horas: "copia, ninguém vai notar"
Previsão de temporal para sexta. Marta quer o grupo de avisos hoje. Rui saiu às 16h e só volta na segunda. Téo achou a planilha da secretaria aberta em uma pasta compartilhada: nome, telefone, endereço, nome dos pais, observações. Ele diz: "copia só os telefones. É para o bem deles".

Téo não é vilão. Ele está preocupado de verdade. A pasta estava aberta. E a pressa é real.

- **Marta** quer que ninguém fique na rua com a água subindo.
- **Téo** quer cumprir o que prometeu.
- **Rui** não está ali para responder. Se a cópia aparecer com um número velho, é a ele que vão reclamar.
- **As famílias** deram o telefone para a matrícula. Talvez aceitem um grupo. Ninguém perguntou.
- **Você** quer ajudar, e sabe programar a cópia em dez linhas.

| Escolha | Ganho | Custo |
|---|---|---|
| Copiar agora e explicar depois | o grupo existe hoje | o dado serviu a outra coisa sem ninguém saber; a pessoa que cuida descobre por terceiros |
| Esperar o Rui | tudo certo com a secretaria | o temporal não espera |
| Pedir a Marta que ela mesma mande o aviso, pela lista da escola; e abrir o grupo na segunda, com quem quiser entrar | o aviso sai na sexta, e o telefone não muda de mãos | Marta tem mais trabalho hoje; o grupo nasce pequeno; Téo fica frustrado |

A terceira é a melhor. Ela nasce de uma pergunta: **você precisa do dado ou do resultado?** Téo precisava que o aviso chegasse. A lista era um caminho, e havia outro. Marta representa quem decide sobre o uso, e pode usar a lista da escola para avisar sobre a escola.

O que se perde é real. Se o grupo existisse, as pessoas poderiam responder "estou presa no ponto de ônibus". Um aviso de mão única não permite isso. Diga essa perda em voz alta, para que alguém resolva antes da próxima chuva.

E a pasta aberta? Conte ao Rui e à Marta, sem plateia: "a pasta da secretaria está aberta para a turma. Não copiei nada. Achei melhor vocês saberem hoje". **Porta aberta não é permissão.** E quem avisa sem acusar tem mais chance de ser ouvido. Se for um vazamento de verdade, a escola tem deveres com a lei e deve chamar quem cuida disso.

## Por que Rui segura as fichas
É tentador chamar o Rui de ciumento. Comece pela explicação mais simples: ele responde pelos erros e quase nunca recebe o crédito.

Marshall Van Alstyne, Erik Brynjolfsson e Stuart Madnick estudaram por que tantas empresas falharam ao tentar juntar os seus dados em um lugar só. O motivo não era técnico. Quem entregava o dado perdia autonomia ou não ganhava nada com isso, e deixava de cuidar [@vanalstyne1995]. Se você tirar as fichas do Rui para "modernizar", a agenda nova começa certa e envelhece rápido.

David Constant, Sara Kiesler e Lee Sproull acharam uma distinção curiosa em três experimentos. As pessoas sentiam que o **conhecimento** era mais seu do que um programa que tinham feito. Mesmo assim, aceitavam melhor compartilhar o conhecimento do que o programa [@constant1994]. Eram situações imaginadas, em papel. A inferência da aula: talvez Rui recuse "me passa o arquivo" e aceite com gosto "me explica como você sabe quais números estão velhos". A segunda pergunta trata o que ele sabe como valioso. E costuma ser o que você mais precisa.

Há limite. Segurar informação para ser indispensável existe. Se o Rui recusa sempre, sem motivo e sem prazo, leve o fato a quem decide: "pedi nos dias 3 e 10; preciso disto para aquilo; qual é o caminho?". Sem adjetivo.

## Quando o sistema decide qual nome é de verdade
Em 2014, uma comunidade da região de São Francisco contestou o Facebook, que exigia "nome real". Contas eram suspensas quando o nome parecia falso. Entre as pessoas atingidas estavam artistas drag, pessoas trans, sobreviventes de abuso e indígenas norte-americanos. Em um caso, depois que a pessoa provou a identidade, a empresa reativou a conta com o nome cortado: Lance Brown Eyes virou Lance Brown [@haimson2016].

Oliver Haimson e Anna Lauren Hoffmann analisaram a política e mostram que o problema não estava nos casos raros. A própria regra supunha um tipo de nome: sem palavras comuns, sem partes demais, igual ao documento. A empresa pediu desculpas em público e manteve a política [@haimson2016].

O seu projeto tem a mesma escolha em miniatura. `partes = linha.split()` supõe que nome tem uma palavra só. "Ana Clara" quebra o programa, e a mensagem diz que **ela** digitou errado. Separe por `;`, como no caixa da feira, e o nome cabe inteiro.

## Oito sistemas e o mesmo dado digitado oito vezes
Em um instituto federal brasileiro, as secretarias dos 22 campi mantinham oito sistemas que não conversavam. Juldair Delpupo ouviu quem trabalha ali. Uma das maiores queixas era o retrabalho: digitar os mesmos dados em vários lugares [@delpupo2025]. A dissertação trata a falta de ligação como algo criado por empresas que vendem soluções prontas, e não como uma lei da natureza.

Guarde essa cena para quando ouvir "é só exportar e importar". Cada cópia nova é mais uma ficha para o Rui corrigir. **Quem cria uma agenda paralela cria também o trabalho de mantê-la igual**, e costuma deixar esse trabalho para outra pessoa.

# agora
## Juntar as cópias sem apagar ninguém
Na atualização perdida, o segundo a gravar apagou o primeiro. Há saída: guardar também a versão do começo e comparar as três. O programa abaixo faz isso por número de ficha. `base` é o que os dois leram.

```python rodar
base = {1: "5550-21", 2: "5550-34", 3: "5550-60"}
rui = {1: "5550-55", 2: "5550-34", 3: "5550-61"}
teo = {1: "5550-21", 2: "5550-34", 3: "5550-69", 4: "5550-90"}

junto = {}
conflitos = []
for ficha in sorted(set(base) | set(rui) | set(teo)):
    antes = base.get(ficha)
    um = rui.get(ficha)
    outro = teo.get(ficha)
    if um == outro or outro == antes:
        valor = um
    elif um == antes:
        valor = outro
    else:
        conflitos.append((ficha, um, outro))
        valor = antes
    if valor is not None:
        junto[ficha] = valor
print(junto)
print("perguntar:", conflitos)
```

A correção de Rui na ficha 1 ficou. A ficha 4, de Téo, entrou. Na ficha 3 os dois mudaram, para valores diferentes, e **o programa não escolhe**. Ele guarda o valor antigo e avisa. O mesmo acontece se os dois criarem uma ficha 5 para pessoas diferentes: numerar em cópias separadas também gera conflito.

::: teorema O que esta regra garante
Se só um dos lados mudou uma ficha, a mudança dele entra. Se os dois mudaram para valores diferentes, a ficha aparece em `conflitos`.
:::

::: demonstracao
Suponha que só um lado mudou. Então o outro é igual a `antes`. Se quem não mudou foi Téo, a primeira condição vale, e fica o valor de Rui. Se quem não mudou foi Rui, então os dois diferem e Téo difere de `antes`. A primeira condição falha, a segunda vale, e fica o valor de Téo. Agora suponha que os dois mudaram para valores diferentes. Nenhum é igual a `antes`, e eles diferem entre si. As duas condições falham, e a ficha vai para `conflitos`. Ficha ausente conta como `None`, e o argumento é o mesmo. $\blacksquare$
:::

```svg alt="Tabela de três fichas. Na 1 só Rui mudou e vale o dele. Na 3 os dois mudaram e o resultado é um ponto de interrogação. Na 4 só Téo tem e ela entra" legenda="Leia cada linha da esquerda para a direita. A interrogação não é falha do programa: é o lugar em que uma pessoa precisa decidir."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="40" y="30" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">ficha</text><text x="130" y="30" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">Rui</text><text x="230" y="30" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">Téo</text><text x="340" y="30" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">fica</text><rect x="10" y="46" width="380" height="62" rx="8" fill="#17202c"/><text x="40" y="84" fill="#e6edf3" font-size="20" text-anchor="middle" font-weight="700">1</text><text x="130" y="72" fill="#facc15" font-size="18" text-anchor="middle" font-weight="700">…55</text><text x="130" y="96" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">mudou</text><text x="230" y="72" fill="#a9b7c6" font-size="18" text-anchor="middle" font-weight="700">…21</text><text x="230" y="96" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">igual</text><rect x="304" y="56" width="72" height="42" rx="8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="340" y="84" fill="#34d399" font-size="19" text-anchor="middle" font-weight="700">…55</text><rect x="10" y="118" width="380" height="62" rx="8" fill="#17202c"/><text x="40" y="156" fill="#e6edf3" font-size="20" text-anchor="middle" font-weight="700">3</text><text x="130" y="144" fill="#facc15" font-size="18" text-anchor="middle" font-weight="700">…61</text><text x="130" y="168" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">mudou</text><text x="230" y="144" fill="#facc15" font-size="18" text-anchor="middle" font-weight="700">…69</text><text x="230" y="168" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">mudou</text><rect x="304" y="128" width="72" height="42" rx="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="340" y="156" fill="#fb8b8b" font-size="19" text-anchor="middle" font-weight="700">?</text><rect x="10" y="190" width="380" height="62" rx="8" fill="#17202c"/><text x="40" y="228" fill="#e6edf3" font-size="20" text-anchor="middle" font-weight="700">4</text><text x="130" y="228" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">não tem</text><text x="230" y="216" fill="#facc15" font-size="18" text-anchor="middle" font-weight="700">…90</text><text x="230" y="240" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">nova</text><rect x="304" y="200" width="72" height="42" rx="8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="340" y="228" fill="#34d399" font-size="19" text-anchor="middle" font-weight="700">…90</text></svg>
```

Este método se chama **junção de três vias**, e você vai reencontrá-lo quando duas pessoas mudarem o mesmo arquivo no Git ([aula:conflito]).

Quem resolve o conflito? O programa poderia ter uma regra: "vale o último" ou "vale sempre o Rui". São decisões sobre pessoas disfarçadas de código. "Vale o último" premia quem demora. "Vale o Rui" reconhece quem cuida, e ignora que Téo talvez tenha falado com a pessoa ontem. Para um telefone, a melhor fonte é a própria pessoa. Pergunte a ela.

## A agenda que aguenta um dia ruim
Esta versão junta as peças: número de ficha, nomes com espaço, busca que devolve candidatas e gravação com troca de nome depois de **cada** mudança.

```python rodar
import json
from pathlib import Path

caminho = Path("agenda.json")
novo = Path("agenda.novo")
dados = {"ultimo": 0, "pessoas": []}
if caminho.exists():
    dados = json.loads(caminho.read_text(encoding="utf-8"))

comandos = [
    "adicionar;Iara;5550-21",
    "adicionar;Ana Clara;5550-34",
    "adicionar;Iara;5550-88",
    "buscar;iara",
    "mudar;3;5550-99",
    "remover;3",
    "adicionar;Caio;5550-90",
    "mudar;7;5550-00",
]
for linha in comandos:
    acao, *resto = [x.strip() for x in linha.split(";")]
    pessoas = dados["pessoas"]
    if acao == "buscar":
        procurado = resto[0].lower()
        for p in pessoas:
            if p["nome"].lower() == procurado:
                print("achei:", p["id"], p["nome"], p["fone"])
        continue
    if acao == "adicionar":
        dados["ultimo"] += 1
        ficha = {"id": dados["ultimo"], "nome": resto[0]}
        ficha["fone"] = resto[1]
        pessoas.append(ficha)
    else:
        achadas = [p for p in pessoas if str(p["id"]) == resto[0]]
        if not achadas:
            print("não achei a ficha", resto[0])
            continue
        if acao == "mudar":
            achadas[0]["fone"] = resto[1]
        elif acao == "remover":
            pessoas.remove(achadas[0])
    texto = json.dumps(dados, ensure_ascii=False)
    novo.write_text(texto, encoding="utf-8")
    novo.replace(caminho)

final = json.loads(caminho.read_text(encoding="utf-8"))
for p in final["pessoas"]:
    print(p["id"], p["nome"], p["fone"])
```

Em `acao, *resto = ...`, o asterisco guarda em uma lista tudo o que sobrou. Caio ficou com o número 4, e não com o 3 que Iara deixou, porque `ultimo` nunca diminui.

Três limites, ditos antes que alguém os descubra. Duas pessoas ao mesmo tempo ainda perdem mudanças; falta a junção de três vias. Um comando incompleto ainda para o programa. E remover tira a ficha do arquivo, mas não das cópias de segurança.

## O bilhete que acompanha o arquivo
Um arquivo sem explicação vira mistério em seis meses. Deixe ao lado um texto de poucas linhas:

::: exemplo LEIA.txt da agenda
Para que serve: avisos de emergência da turma. Campos: número, nome de uso e telefone. Quem decide o uso: Marta. Quem corrige: Rui. Quem vê: Marta, Rui e Téo. De onde veio: cada pessoa informou o seu, em março. Quando apagar: no último dia de aula. Achou um erro? Fale com o Rui.
:::

São poucas linhas, e respondem a quase toda briga futura.

## Exercícios
Os de texto não têm uma resposta única. A correção vai de 0 a 5.

::: exercicio 1. O que sobra?
O programa grava direto em `agenda.json`, sem a troca de nome, e para depois de escrever 30 caracteres. O que `json.loads` fará na próxima vez que alguém abrir a agenda?

::: solucao
Vai dar erro, porque o texto acaba no meio de uma ficha. A mensagem fala de um texto que começou e não terminou.

```python rodar falha
import json

json.loads('[{"nome": "Iara"}, {"nome": "Da')
```

É melhor do que parece: o erro aparece logo. Pior seria um corte que deixasse um texto válido e menor.
:::
:::

::: exercicio 2. Duas ordens
No exemplo da atualização perdida, troque a ordem das duas gravações. Quem perde agora? Existe uma ordem em que ninguém perde?

::: solucao
Se Téo grava primeiro e Rui por último, some o Caio. Nenhuma ordem salva os dois, porque cada cópia foi lida **antes** da mudança do outro. O que salva é ler de novo depois que o outro gravou, ou juntar as três versões.
:::
:::

::: exercicio 3. Um conflito escondido
Rui apagou a ficha 2, porque a pessoa saiu da turma. Téo não mexeu nela. O que a junção faz? E se Téo tivesse mudado o telefone dela?

::: solucao
No primeiro caso, `outro == antes`, então vale o de Rui, que é `None`, e a ficha sai. No segundo, os dois mudaram, e a ficha vai para `conflitos`.

```python rodar
antes, um, outro = "5550-34", None, "5550-35"
print(um == outro or outro == antes, um == antes)
```

As duas condições dão falso. É um bom resultado: "apagar" contra "corrigir" é uma pergunta para gente. O programa ainda guarda o valor antigo até alguém responder, e isso precisa estar no bilhete.
:::
:::

::: exercicio 4. Por escrito: o pedido
Você quer fazer uma lista de aniversários da turma. Rui tem a data de nascimento de todos. Escreva o pedido, em até 90 palavras. Antes, decida se precisa mesmo pedir a ele.

::: solucao
Talvez não precise. A lista serve para dar parabéns. Isso pede dia e mês, e não o ano. E cada pessoa pode informar o seu, ou não. Uma resposta: "Oi, turma. Quem quiser entrar na lista de aniversários me manda o dia e o mês até sexta, com o nome que prefere. A lista fica no mural da sala até dezembro. Não precisa explicar se não quiser."

Se for pedir ao Rui: "Oi, Rui. Quero montar a lista de aniversários. Em vez de eu receber as datas, você pode mandar o meu convite à turma? Quem quiser responde para mim."

**Correção, de 0 a 5.** Diz para que serve (1). Pede só dia e mês, ou explica por que precisa de mais (1). Dá à pessoa do dado a chance de dizer não sem se explicar (2). Diz quem vê e até quando (1).
:::
:::

::: exercicio 5. Em voz alta: contar ao Rui
Imagine que você copiou os telefones na quinta. O grupo já tem 20 pessoas. É segunda, e Rui acabou de chegar. Diga em voz alta o que fala a ele, em até 40 segundos. Diga também o que perde.

::: solucao
"Rui, na quinta eu copiei os telefones da planilha para o grupo da chuva, sem falar com você. Foi errado, e queria que você soubesse por mim. O arquivo está comigo e com o Téo. Eu apago hoje. Vou contar à Marta e perguntar ao grupo quem quer ficar. Tem mais alguma coisa que eu deva fazer?"

**Correção, de 0 a 5.** Conta antes que ele descubra (1). Diz exatamente o que copiou e onde está (1). Não se defende com a pressa nem com o Téo (1). Traz o conserto, com prazo (1). Diz a perda (1): Rui pode fechar a pasta e conferir tudo o que você pedir por um tempo. Ele tem motivo.
:::
:::

::: exercicio 6. Escolha com custo: o campo
Marta manda incluir na agenda o campo "nome da mãe", "porque sempre teve". Há gente criada pelo avô, por dois pais, por uma tia. Proponha um campo, escreva uma frase à Marta e diga o que se perde.

::: solucao
"Marta, para que a escola usa esse campo? Se é para saber quem chamar em uma emergência, `contato_responsavel` serve a todo mundo, e a pessoa informa quem é. Se algum documento oficial exige o nome da mãe, a gente deixa esse campo só na secretaria."

Perde-se a ligação com as fichas antigas. Alguém terá de converter ou perguntar de novo, e provavelmente será o Rui. Se um relatório de fora exigir o campo antigo, a escola manterá os dois.

**Correção, de 0 a 5.** Pergunta a finalidade antes de propor (1). O campo novo descreve a função, e não a forma da família (1). Admite que pode haver uma exigência legal (1). Diz quem faz o trabalho de converter (1). Escreve à Marta sem acusá-la de nada (1): "sempre teve" costuma ser hábito, e não intenção.
:::
:::

::: exercicio 7. Prova de fôlego: três pedidos no mesmo dia
No mesmo dia chegam três pedidos pela agenda. (a) A enfermeira do posto quer os telefones para avisar sobre vacinação. (b) O curso de inglês do bairro oferece bolsas e quer mandar propaganda. (c) O irmão de uma aluna quer o número novo dela, porque "ela mudou e não me avisou". Responda a cada um em até três frases. Diga quem decide e o que fica incerto.

::: solucao
**(a)** A finalidade é boa e é diferente da original. Quem decide é a Marta, com quem cuida desses assuntos na escola. Uma saída sem entregar a lista: a escola manda o aviso em nome do posto. Incerto: pode haver uma obrigação legal que mude a resposta.

**(b)** Não entregue. A escola pode pôr um cartaz, e quem quiser procura o curso. O prêmio das bolsas não muda de quem é o telefone.

**(c)** Não entregue, e não confirme nem que o número mudou. "Não passo telefone de ninguém. Posso dizer a ela que você perguntou." Ela pode ter um motivo que você não conhece. Se houver sinal de perigo, leve à coordenação no mesmo dia.

**Correção, de 0 a 5.** Separa finalidade boa de permissão (1). Em (a), oferece o resultado sem a lista e diz quem decide (1). Em (b), recusa sem sermão (1). Em (c), protege a aluna sem acusar o irmão (1). Diz o que não sabe (1).
:::
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Um pedido que oferece "faça você mesmo o envio" consegue mais do que um pedido pela lista?

1. **Quem.** Grupos e associações de uma universidade que mantêm listas de contato, com aprovação do comitê de ética.
2. **Como.** Sorteio entre dois textos, com a mesma finalidade. Um pede a lista. O outro pede que o próprio grupo repasse um convite.
3. **Medidas.** Quantos aceitam, quantos dias levam, e quantas pessoas do grupo respondem ao convite.
4. **Ameaças.** Aceitar não é fazer: confira se o convite saiu. E um grupo pode falar com o outro sobre o pedido estranho que recebeu.

# lembrar
## O dado pessoal pode ter dono?
A frase "o dado é meu" parece simples, e divide especialistas. Há três respostas em disputa.

**Tratar como propriedade.** Nadezhda Purtova argumenta que fingir que ninguém é dono não deixa o dado livre. Ele acaba com quem tem mais poder para cercá-lo. Para ela, a pergunta certa não é **se** deve haver propriedade, e sim **de quem** [@purtova2015].

**Tratar como direito da pessoa.** A lei brasileira fala em titularidade e dá à pessoa direitos que ela pode exercer a qualquer momento, como ver, corrigir e, em certos casos, eliminar os seus dados [@lgpd, arts. 17 e 18]. Um direito assim não funciona como a venda de uma bicicleta.

**Tratar como algo coletivo.** Uma rede de povos indígenas e pesquisadores propôs os princípios CARE: benefício coletivo, autoridade para controlar, responsabilidade e ética. Eles lembram que um dado pode falar de um povo inteiro, e que abrir tudo a todos repete uma história em que outros decidiram [@carroll2020].

A terceira resposta aparece até na sua agenda. O telefone é de uma pessoa. A **lista** diz quem estuda junto, e isso é informação sobre o grupo. Uma pessoa pode autorizar o próprio número. Ninguém sozinho autoriza a lista.

## O que está firme e o que está aberto
**Firme.** A numeração que não se repete e a junção de três vias estão provadas, dentro das condições escritas. A atualização perdida é uma sequência de passos, e não um azar [@berenson1995]. O padrão JSON não garante o que acontece com chaves repetidas [@rfc8259, seção 4].

**Provável.** Promessa escrita, sozinha, não faz o dado circular [@gabelica2022; @savage2009]. O contexto era a ciência; em uma escola ou empresa pode ser diferente.

**Aberto.** Quanto custa, para quem cuida, cada cópia que os outros fazem? O estudo do instituto federal mostra o cansaço de quem redigita [@delpupo2025], mas não mede horas. Para investigar, conte por um mês as correções feitas mais de uma vez para a mesma pessoa. A ameaça: quem está sobrecarregado também deixa de anotar.

## Um degrau acima
Quem é **principal** não discute se a cópia da quinta foi bonita ou feia. Pergunta por que o caminho certo levava quatro dias e o errado levava dez minutos, e cria um caminho certo que leve uma hora. Quem é **diretora** nota que o Rui responde pela qualidade e não decide nada, e que a Marta decide e nunca vê os erros. Ela aproxima as duas coisas, e agradece ao Rui pelo nome.

As duas leituras voltam com teoria e dado em [aula:donosdados3]. A briga pelo sentido das palavras continua em [aula:glossario] e [aula:linguagem].

## Para levar na segunda-feira
1. Escreva de quem o dado fala, quem decide, quem cuida e quem usa.
2. Pergunte se você precisa do dado ou do resultado.
3. Peça com finalidade, campos, quem vê e até quando.
4. Porta aberta não é permissão. Avise quem cuida.
5. Dê número às fichas. Nome não identifica.
6. Pergunte como a pessoa quer ser chamada, e mostre esse nome.
7. Grave em outro arquivo e troque no fim.
8. Quando duas mudanças brigarem, mostre as duas a quem sabe.
