# ideia
## Uma política responde a perguntas, e a frase é só o jeito de escrevê-la
Tire o papel da frente e olhe o que ele faz. Alguém chega com um pedido: quem é, o que quer ver, o que quer fazer com aquilo, em que momento. A política devolve uma de duas respostas, sim ou não. A frase de Rute é uma forma curta de guardar centenas dessas respostas.

::: definicao Política de acesso, nesta aula
Uma função que recebe um pedido e devolve sim ou não. O pedido tem quatro partes: o **papel** de quem pede, o **campo** pedido, a **ação** (ver, mudar, apagar, exportar) e o **momento**. O **fim** acompanha a regra como justificativa: ele explica por que a resposta é aquela e serve para julgar se ela continua boa, mas o sistema não consegue observá-lo.
:::

A definição é da aula, e a última frase dela é a mais importante. O sistema da clínica sabe que Caíque está na recepção e que pediu um telefone. Ele não sabe se Caíque vai confirmar uma consulta ou ligar para uma ex-namorada. A distância entre finalidade escrita e finalidade praticada é o assunto de [aula:lgpd]. Aqui, a consequência é prática: papel, campo, ação e data se testam antes; fim se confere depois, lendo o registro e conversando.

Pense também no que a definição exclui. "Os dados dos clientes são confidenciais" é um valor, e não uma política, porque nenhum pedido recebe resposta dela. "Trate os dados com cuidado" também. Um bom exame para qualquer documento de vinte páginas é este: escolha um pedido real de ontem e veja se duas pessoas, lendo o texto separadas, chegam à mesma resposta.

## Três camadas que costumam se chamar "a política"
O NIST, instituto de padrões dos Estados Unidos, separa duas coisas que as reuniões misturam. A **política em linguagem natural** é a exigência escrita para pessoas: diz quem pode ver o quê e em que circunstância. Ela pode ser ambígua e nem sempre dá para aplicá-la diretamente em uma máquina. Alguém precisa traduzi-la em uma política que o mecanismo execute [@nist162, p. 12].

Bauer e colegas ouviram treze pessoas que administravam acesso a arquivos ou a portas em cinco organizações e encontraram a mesma divisão, agora entre gente. Há quem formule a política **pretendida** e há quem a transforme em política **implementada**. Na maior parte dos casos, não é a mesma pessoa. Quem decide sabe como a regra deveria ser e mal consegue ver como ela está. Quem implementa consegue mexer em tudo e muitas vezes não sabe por quê [@bauer2009, p. 901-902].

Junte as duas observações e aparecem três camadas, cada uma com seu modo de falhar:

| Camada | Na clínica | Quem cuida | Como falha |
|---|---|---|---|
| O que se quer | "Ninguém bisbilhota a vida de ninguém" | Rute e a equipe | Ninguém escreve, ou escreve um valor sem resposta |
| O que se escreveu | As três regras na folha | Rute | A frase diz mais, ou menos, do que se queria |
| O que o sistema faz | As permissões marcadas na tela | Quem configura o programa | A tela foi mudada e a folha não, ou o contrário |

O teste da primeira passada compara a segunda camada com a terceira. A leitura em voz alta, com Caíque ouvindo, compara a primeira com a segunda. São dois exames diferentes, e nenhum substitui o outro. Uma política pode passar em todos os testes e estar errada, porque os testes foram escritos a partir de uma frase que não dizia o que se queria.

## De onde veio a frase "papel vê campo"
A ideia de dar a permissão ao papel, e não à pessoa, foi formulada para empresas e órgãos civis no começo dos anos 1990. David Ferraiolo e Richard Kuhn, do NIST, argumentaram que o modelo militar da época respondia à pergunta errada. Ele se preocupava em impedir que informação secreta descesse a quem tinha credencial menor. Um hospital ou um banco se preocupa com outra coisa: quem pode fazer que operação sobre qual informação [@ferraiolo1992].

A proposta deles cabe em três regras. A pessoa só age por meio de um papel. Ela só pode usar um papel para o qual foi autorizada. E o papel só faz o que foi autorizado para ele [@ferraiolo1992]. A conveniência é evidente em qualquer lugar com rotatividade: quando Olívia for embora, Rute tira um nome de um papel, em vez de caçar permissões espalhadas.

Sandhu e colegas deram à ideia a forma que virou referência e registraram o fato que a torna econômica. As permissões de um papel mudam devagar. As pessoas dentro dele mudam depressa [@sandhu1996]. Vale a pena, portanto, pensar bastante na regra e tornar barata a troca de nomes.

Repare no que o papel esconde. Ele supõe que todo mundo na recepção faz a mesma coisa. Quando essa suposição quebra, aparecem dois caminhos, e os dois têm preço. O primeiro é criar mais papéis: recepção da manhã, recepção que cobra, recepção em treinamento. O segundo é acrescentar condições ao papel, como o horário ou o vínculo com o caso. Gustavo Motta seguiu esse segundo caminho em sua tese na USP. O modelo dele combina o papel com informações do momento do acesso, e era usado na rotina do Instituto do Coração, em São Paulo, por cerca de 2.000 pessoas [@motta2004].

## Por que o silêncio quer dizer não
A regra 3 da clínica tem uma linhagem. Jerome Saltzer e Michael Schroeder, do MIT, reuniram em 1975 oito princípios para proteger informação em computadores. Um deles manda decidir pela permissão, e não pela exclusão: o normal é não ter acesso, e o sistema lista as condições em que ele é dado. Eles atribuem a sugestão a E. Glaser, em 1965 [@saltzer1975].

O argumento deles é sobre o que acontece quando alguém **erra**, e por isso resiste ao tempo. Em um sistema que lista permissões, um esquecimento nega algo a quem tinha direito, e a pessoa reclama. Em um sistema que lista proibições, um esquecimento libera algo a quem não devia, e o uso normal não revela nada [@saltzer1975]. O mesmo descuido produz um incômodo visível em um caso e uma exposição invisível no outro.

Dá para transformar essa observação em algo mais forte. Chame de $N$ o conjunto dos acessos de que o trabalho precisa e de $P$ o conjunto dos que a política permite. O que falta é $N \setminus P$, o que está em $N$ e não em $P$. O que sobra é $P \setminus N$.

```svg alt="Dois círculos que se cruzam. À esquerda, o que o trabalho precisa e a regra não dá: há queixa. No meio, trabalho em paz. À direita, o que a regra dá sem necessidade: silêncio" legenda="A falta tem quem reclame. A sobra não tem, e por isso cresce sem ninguém perceber."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><circle cx="150" cy="130" r="92" fill="#6aaeff" fill-opacity=".16" stroke="#6aaeff" stroke-width="2.5"/><circle cx="250" cy="130" r="92" fill="#facc15" fill-opacity=".12" stroke="#facc15" stroke-width="2.5" stroke-dasharray="8 5"/><text x="100" y="26" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">precisa</text><text x="300" y="26" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">a regra dá</text><text x="200" y="126" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">trabalho</text><text x="200" y="146" font-size="15" text-anchor="middle" fill="#34d399">em paz</text><text x="104" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">falta</text><text x="104" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">há queixa</text><text x="297" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">sobra</text><text x="297" y="146" font-size="15" text-anchor="middle" fill="#fb8b8b">silêncio</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">Só o teste do não encontra a sobra.</text></svg>
```

::: teorema Quem corrige só por queixa nunca reduz a sobra
Suponha que a política só é alterada quando alguém recebe um não e reclama, e que a alteração acrescenta o acesso pedido. Se $N$ não muda, a sobra $P \setminus N$ nunca diminui.
:::

::: demonstracao
Cada alteração troca $P$ por $P \cup \{a\}$, em que $a$ é o acesso pedido. Um acesso que estava em $P$ e fora de $N$ continua em $P \cup \{a\}$ e continua fora de $N$. Logo, todo elemento da sobra antiga pertence à sobra nova. Se $a$ não era necessário, a sobra até cresce. Repetindo o passo, a sobra nunca encolhe.
:::

A demonstração tem uma linha, e a conclusão muda uma rotina. Uma organização que resolve acesso por chamado, com ótimo atendimento e gente satisfeita, caminha em uma só direção. Para voltar, ela precisa de algo que não nasça de queixa: um teste de negação, uma data de fim, uma revisão. As três coisas da folha de Rute existem por esse motivo.

Se $N$ encolhe, porque alguém mudou de função, é pior: a sobra cresce sem que ninguém tenha mexido na política.

## Regra ou critério: a velha briga do direito
Rute poderia ter escrito uma frase só: "cada pessoa vê o que precisa para o seu trabalho". Parece mais curta e mais justa. Por que não é melhor?

O direito discute isso há muito tempo, com outros nomes. Uma **regra** fixa o conteúdo antes: 80 quilômetros por hora. Um **critério** deixa o conteúdo para depois: "velocidade compatível com a segurança". Louis Kaplow analisou a escolha como um problema de custo. Regras costumam ser mais caras de escrever. Critérios costumam ser mais caros de usar, porque cada pessoa precisa interpretá-los antes de agir e quem julga precisa interpretá-los de novo. Quando saber a resposta antes de agir é mais barato, o comportamento tende a seguir o que foi escrito [@kaplow1992].

Daí sai um critério de decisão que serve à clínica. O que se repete muitas vezes por dia merece regra: o custo de escrevê-la uma vez se dilui em centenas de pedidos. O que acontece uma vez por ano e nunca do mesmo jeito merece um critério com nome de quem decide: "pedido fora da lista vai para Rute, que responde por escrito". Uma política boa tem as duas partes. A que só tem regras precisa adivinhar o futuro. A que só tem critérios obriga Caíque a ser juiz às oito da manhã.

O computador empurra para a regra, porque só ela pode ser aplicada sem uma pessoa no meio. Esse empurrão é útil e tem um risco: o de transformar em regra dura uma situação que pedia julgamento, só porque a regra é o que cabe na tela.

## Cinco vizinhos que respondem a outra pergunta
- **Identificação** pergunta se quem pede é mesmo Caíque. A política supõe que essa resposta já chegou certa. Senha compartilhada derruba a política sem tocar nela.
- **Autorização na aplicação** é o trecho de programa que faz a pergunta antes de cada operação. O cuidado técnico está em [aula:autorizar].
- **Registro** diz o que aconteceu. Não impede nada, e sem ele não há como conferir o fim.
- **Alçada** diz quem pode aceitar um risco ou aprovar uma exceção. Está em [aula:alcada].
- **Dono do dado** diz quem responde pela regra. Está em [aula:donos], e a separação entre quem aprova, quem executa e quem confere está em [aula:donosdados3].

# imagine
## O crachá acerta no formato e engana sobre três coisas
O crachá do teatro acerta no principal. A informação que decide está escrita nele, quem está na porta não precisa conhecer a pessoa, e a data faz o acesso acabar sozinho. Acerta também na quantidade de texto: ninguém lê vinte páginas na coxia.

Ele engana, primeiro, sobre a **cópia**. Quem entra no palco e sai não leva o palco no bolso. Quem vê uma lista de telefones pode fotografá-la. No dado, dar acesso por um dia e entregar uma cópia para sempre podem ser o mesmo gesto. Por isso a ação faz parte da regra: "ver na tela, um de cada vez" e "exportar a lista" são permissões diferentes, mesmo quando o campo é igual.

Engana, depois, sobre a **porta**. O teatro tem uma. O dado costuma ter várias: a tela do sistema, o relatório mensal, a cópia de segurança, a planilha que alguém baixou, a mensagem com a foto da ficha. Saltzer e Schroeder pedem que todo acesso a todo objeto seja conferido [@saltzer1975]. A política da folha vale onde alguém a colocou em prática. Antes de comemorar os testes, liste as portas e escreva ao lado quais deles passam por elas.

E engana sobre a **soma**. No teatro, o acesso ao corredor não revela o que há no camarim. No dado, duas permissões inocentes podem revelar uma terceira coisa. A recepção vê a agenda, e a agenda diz "retorno da quimioterapia". Ninguém deu à recepção o histórico do animal, e ela o leu no título do compromisso. A regra por campo não enxerga isso. Quem escreve precisa perguntar o que se descobre juntando os campos liberados.

O teatro ainda esconde uma pessoa: a que está sendo vista. No palco, o público paga para ver, e o artista aceita. O tutor do gato não sabe quem abriu a ficha dele. Uma política de acesso é escrita por quem guarda o dado, para quem usa o dado, sobre quem não está na sala.

# preveja
## O engano de Caíque tem parentes ilustres
Caíque leu o não como defeito. Não foi distração: negar costuma parecer falha a quem está tentando trabalhar. O engano reaparece, em outras formas, nos estudos com gente experiente.

**Prevemos que é preciso escrever as proibições.** Philip Inglesant, Angela Sasse e colegas estudaram pessoas que administram recursos de computação científica e precisavam dizer quem podia usar o quê. Estudos anteriores da mesma equipe já mostravam um tropeço comum: quem está acostumado a permitir e proibir explicitamente não sabe o que fazer com um sistema em que tudo o que não foi escrito já está negado. O resultado são políticas com partes desnecessárias ou que deixam de fora um grupo que deveria entrar [@inglesant2008, p. 79]. Na clínica, isso aparece como a vontade de escrever "a recepção não vê o CPF". A frase não muda nenhuma resposta. Ela tem utilidade como teste, e não como regra.

**Prevemos que uma palavra grande diz o mesmo que várias pequenas.** No mesmo estudo, dezessete pessoas sem formação em segurança escreveram políticas em frases controladas, no estilo "Owners can read from Name". Quinze chegaram a uma política correta para o cenário simples em até 45 minutos e dez tentativas. Um dos erros recorrentes foi declarar o banco de dados inteiro como a coisa protegida, quando a política falava dos campos dentro dele. Os autores notam o risco: com uma categoria larga demais, a pessoa pode ceder mais autoridade do que pretende [@inglesant2008, p. 84-85]. É a mesma troca que, na seção "Quebre de propósito", transformou "telefone" em "tudo sobre o tutor".

**Prevemos o efeito de cada regra lida sozinha.** Quando várias regras se cruzam, a lista não mostra o resultado. Robert Reeder e colegas compararam a tela de permissões do Windows XP, organizada como lista de regras, com uma grade que mostrava o efeito final para cada pessoa e arquivo. Com 36 participantes, a grade foi muito superior em uma variedade ampla de tarefas [@reeder2008]. A tabela que você verá em "Veja acontecer" usa essa lição: regras se escrevem em frases e se conferem em grade.

**Prevemos que quem dá acesso sabe o que está dando.** Pooya Jaferian e colegas entrevistaram doze profissionais de segurança de organizações grandes. Um deles contou o que acontece quando um gerente recebe a lista de permissões de alguém que está entrando na equipe: a pessoa não entende os códigos, então chuta o que parece fazer sentido ou responde que precisa de tudo [@jaferian2014, p. 303]. O pedido foi aprovado, e ninguém decidiu nada.

**Prevemos que quem fura a regra tem má intenção.** Ross Koppel e colegas observaram e ouviram centenas de profissionais de saúde e encontraram dezenas de modos de contornar o controle de acesso. A conclusão deles é que não se tratava de invasores, e sim de pessoas tentando fazer o trabalho apesar das barreiras [@koppel2015]. Se você prevê maldade, aperta a regra. Se prevê trabalho, pergunta o que a regra está impedindo.

::: limite O que estes estudos permitem dizer
São grupos pequenos ou situações particulares: 17 e 36 participantes em laboratório, 12 e 13 pessoas entrevistadas, hospitais observados de perto. Eles mostram que os enganos existem e como aparecem. Não medem com que frequência eles ocorreriam em uma clínica brasileira de seis pessoas.
:::

# rodar
## A folha de Rute virou uma tabela de vinte casas
Para saber o que os três testes provam, é preciso ver tudo o que alguém poderia perguntar. Ponha quatro papéis nas colunas (recepção, veterinária, estágio, contabilidade) e cinco campos nas linhas (telefone, CPF, endereço, histórico, cobrança). São $4 \times 5 = 20$ perguntas possíveis, só para a ação de ver e só para hoje. As três regras respondem a todas: sim em duas casas e não em dezoito.

```svg alt="Tabela de cinco campos por quatro papéis. Só recepção com telefone e veterinária com histórico dizem sim. Três casas têm borda amarela: recepção com telefone, recepção com histórico e estágio com telefone" legenda="Cada casa é uma pergunta que alguém pode fazer ao sistema. A borda amarela marca as que têm teste. O sim da veterinária está sem teste."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="137" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">recepção</text><text x="209" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">veterin.</text><text x="281" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">estágio</text><text x="353" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">contab.</text><text x="96" y="60" font-size="15" text-anchor="end" fill="#a9b7c6">telefone</text><rect x="104" y="36" width="66" height="36" rx="5" fill="#0f2a21" stroke="#facc15" stroke-width="3"/><text x="137" y="60" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">sim</text><rect x="176" y="36" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="209" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="248" y="36" width="66" height="36" rx="5" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="281" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="320" y="36" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="353" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><text x="96" y="102" font-size="15" text-anchor="end" fill="#a9b7c6">CPF</text><rect x="104" y="78" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="137" y="102" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="176" y="78" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="209" y="102" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="248" y="78" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="281" y="102" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="320" y="78" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="353" y="102" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><text x="96" y="144" font-size="15" text-anchor="end" fill="#a9b7c6">endereço</text><rect x="104" y="120" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="137" y="144" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="176" y="120" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="209" y="144" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="248" y="120" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="281" y="144" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="320" y="120" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="353" y="144" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><text x="96" y="186" font-size="15" text-anchor="end" fill="#a9b7c6">histórico</text><rect x="104" y="162" width="66" height="36" rx="5" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="137" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="176" y="162" width="66" height="36" rx="5" fill="#0f2a21" stroke="#33415a" stroke-width="1"/><text x="209" y="186" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">sim</text><rect x="248" y="162" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="281" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="320" y="162" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="353" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><text x="96" y="228" font-size="15" text-anchor="end" fill="#a9b7c6">cobrança</text><rect x="104" y="204" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="137" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="176" y="204" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="209" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="248" y="204" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="281" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="320" y="204" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="353" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">não</text><rect x="104" y="254" width="20" height="16" rx="3" fill="none" stroke="#facc15" stroke-width="3"/><text x="133" y="268" font-size="15" text-anchor="start" fill="#facc15">testada na folha de Rute: 3 de 20</text></svg>
```

A tabela tem parentesco ilustre. É a matriz de acesso que a pesquisa em sistemas operacionais usa desde os anos 1970, com pessoas ou programas de um lado e objetos do outro [@hru1976]. E mostra na hora duas coisas que a folha não mostrava. A regra 2, a da veterinária, não tem teste nenhum. E dos dezoito nãos, só dois foram conferidos.

## O que três testes deixam passar
Um jeito de medir a força de um teste é estragar de propósito aquilo que ele examina e ver se ele percebe. Chama-se teste de mutação. O programa abaixo cria todas as políticas que diferem da folha de Rute em uma casa só, vinte ao todo, e conta quantas passam nos testes sem ser notadas.

```python rodar
papeis = ["recepção", "veterinária", "estágio", "contabilidade"]
campos = ["telefone", "CPF", "endereço", "histórico", "cobrança"]
regra = {("recepção", "telefone"), ("veterinária", "histórico")}
celulas = [(p, c) for p in papeis for c in campos]
tres = [("recepção", "telefone"), ("recepção", "histórico"), ("estágio", "telefone")]


def passa(politica, testes):
    return all((t in politica) == (t in regra) for t in testes)


def medir(nome, testes):
    larga = estreita = 0
    for celula in celulas:
        errada = regra ^ {celula}
        if passa(errada, testes):
            larga += celula not in regra
            estreita += celula in regra
    print(f"{nome}: {len(testes)} testes, escapam", f"{larga} largas e {estreita} estreitas")


medir("Folha de Rute", tres)
medir("Com a regra 2", tres + [("veterinária", "histórico")])
medir("Tabela inteira", celulas)
tudo = regra | {("recepção", "CPF"), ("recepção", "endereço")}
print("Tudo sobre o tutor passa na folha?", passa(tudo, tres))
print("Políticas que passam na folha:", 2 ** (len(celulas) - len(tres)))
```

Com os três testes, escapam 17 das 20 políticas erradas: 16 largas, que mostram algo a mais, e 1 estreita, a que tira o histórico da veterinária. Um quarto teste, o do sim da veterinária, fecha a estreita. Nenhum acréscimo de testes do tipo sim fecharia as 16 largas, porque o erro delas está nas casas que ninguém perguntou.

A penúltima linha é a mais séria. A política "tudo sobre o tutor", aquela da seção "Quebre de propósito", passa nos três testes da folha original. Ela só cai com o teste do CPF, que foi acrescentado depois. A primeira passada consertou o erro que já conhecia.

::: teorema Quantas políticas um conjunto de testes não distingue
Seja uma tabela com $n$ casas de sim ou não e um conjunto de $k$ testes, cada um em uma casa diferente. Existem exatamente $2^{\,n-k}$ políticas que dão as respostas esperadas nos $k$ testes.
:::

::: demonstracao
Uma política é uma escolha de sim ou não para cada uma das $n$ casas. Passar nos testes fixa a resposta de $k$ casas. As outras $n-k$ ficam livres, com duas escolhas cada, e as escolhas são independentes. O total é $2^{\,n-k}$. Só resta uma política quando $k = n$.
:::

Para a clínica, $2^{17} = 131.072$ políticas diferentes passariam nos três testes. Uma delas é a que Rute escreveu.

A conclusão prática é menos dramática que o número. A tabela inteira tem vinte casas, e a resposta esperada de cada uma já está decidida pela regra. Em uma clínica, dá para testar tudo em meia hora. O NIST descreve essa ideia para sistemas maiores: testar todas as combinações dos atributos **de que a decisão depende**, e só deles, o que cobre todos os casos positivos e todos os negativos sem percorrer o universo inteiro [@nist192, p. 37]. Se a regra não olha a idade do gato, a idade do gato não entra no teste.

## Acrescentar regra só alarga, e isso é uma boa notícia
Uma propriedade da folha de Rute passa despercebida. Todas as regras dela são permissões, e o resto é negado. Nesse formato, a ordem das regras não importa.

::: teorema Em uma lista só de permissões, a ordem é irrelevante e acrescentar nunca restringe
Se cada regra $r_i$ libera um conjunto de pedidos $S_i$ e tudo o mais é negado, a política libera $S_1 \cup S_2 \cup \dots \cup S_m$. Trocar a ordem das regras não muda o resultado, e acrescentar uma regra nunca transforma um sim em não.
:::

::: demonstracao
Um pedido recebe sim quando pelo menos uma regra o libera, isto é, quando pertence à união. A união não depende da ordem. Como $A \subseteq A \cup B$, juntar o conjunto de uma nova regra mantém todos os pedidos que já estavam liberados.
:::

Disso saem duas consequências para a revisão de uma mudança. Se Helena acrescenta uma regra, é suficiente examinar o que ela libera de novo: nada do que funcionava deixou de funcionar. Se Helena quer **reduzir** um acesso, acrescentar uma frase não adianta. É preciso mexer em uma frase que já existe.

O quadro muda quando a folha mistura permissões e proibições. "A recepção vê os dados do tutor" e "a recepção não vê o CPF" discordam sobre o CPF, e alguém precisa dizer quem ganha. Há sistemas em que ganha a primeira regra da lista, outros em que ganha a última, outros em que a proibição sempre vence. A linguagem Cedar, criada na Amazon, escolheu a terceira saída, e seus autores provaram com um assistente de demonstração que uma proibição satisfeita sempre prevalece e que, sem permissão explícita, o pedido é negado [@cedar2024, p. 12]. Nesse desenho a ordem também não importa. Em um sistema de "ganha a primeira", trocar duas linhas de lugar muda a política, e ninguém que leia as frases percebe.

Para uma folha lida por pessoas, a recomendação da aula é mais modesta: escreva só permissões, com campos pequenos. Guarde as proibições para a lista de testes. Se uma proibição precisar valer acima de tudo ("ninguém exporta a base inteira"), deixe-a em um lugar separado, no topo, e em número que se conte nos dedos.

## O tempo também é uma coluna
A tabela de vinte casas é uma fotografia de hoje. Junho e julho são tabelas diferentes: em 30 de junho, o estágio vê o telefone; em 1º de julho, não. Cada data de fim divide o calendário em dois pedaços, e os erros moram na emenda. "Até 30 de junho" inclui o dia 30? Até que horas? No fuso de quem? Um teste no dia e um teste no dia seguinte custam pouco e resolvem a dúvida, porque obrigam alguém a escolher a resposta.

Falta ainda o que acontece com os acessos que ninguém encerra. Imagine uma rede fictícia com várias clínicas, em que duas pessoas mudam de função ou vão embora a cada mês, e cada uma deixa três acessos para trás. São seis sobras novas por mês. A rede faz uma revisão de tempos em tempos.

```python rodar
def sobras(prazo, acerto, meses=240):
    vivos, soma, conta = 0.0, 0.0, 0
    for mes in range(1, meses + 1):
        vivos += 6
        if mes > 120:
            soma += vivos
            conta += 1
        if mes % prazo == 0:
            vivos *= 1 - acerto
    return soma / conta, vivos


for acerto in (1.0, 0.7):
    print(f"A revisão acerta {acerto:.0%} das sobras")
    for prazo in (12, 3, 1):
        media, resto = sobras(prazo, acerto)
        print(
            f"  intervalo {prazo:2}: média {media:5.1f},", f"restam {resto:4.1f} depois de revisar"
        )
```

```svg alt="Gráfico em dentes de serra por 24 meses. Com revisão anual, as sobras sobem até 72 e caem a zero. Com revisão a cada três meses, sobem até 18" legenda="A altura é o número de acessos esquecidos em cada mês, com seis novos por mês e uma revisão que acerta tudo. Números inventados para a aula."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><path d="M50 24V200H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50 160.4H376" stroke="#33415a" stroke-width="1" stroke-dasharray="4 5"/><text x="42" y="165.4" font-size="15" text-anchor="end" fill="#a9b7c6">18</text><path d="M50 41.6H376" stroke="#33415a" stroke-width="1" stroke-dasharray="4 5"/><text x="42" y="46.599999999999994" font-size="15" text-anchor="end" fill="#a9b7c6">72</text><path d="M50.0 200.0L50.0 186.8L63.5 186.8L63.5 173.6L77.0 173.6L77.0 160.4L90.5 160.4L90.5 147.2L104.0 147.2L104.0 134.0L117.5 134.0L117.5 120.8L131.0 120.8L131.0 107.6L144.5 107.6L144.5 94.4L158.0 94.4L158.0 81.2L171.5 81.2L171.5 68.0L185.0 68.0L185.0 54.8L198.5 54.8L198.5 41.6L212.0 41.6L212.0 200.0L212.0 186.8L225.5 186.8L225.5 173.6L239.0 173.6L239.0 160.4L252.5 160.4L252.5 147.2L266.0 147.2L266.0 134.0L279.5 134.0L279.5 120.8L293.0 120.8L293.0 107.6L306.5 107.6L306.5 94.4L320.0 94.4L320.0 81.2L333.5 81.2L333.5 68.0L347.0 68.0L347.0 54.8L360.5 54.8L360.5 41.6L374.0 41.6L374.0 200.0" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M50.0 200.0L50.0 186.8L63.5 186.8L63.5 173.6L77.0 173.6L77.0 160.4L90.5 160.4L90.5 200.0L90.5 186.8L104.0 186.8L104.0 173.6L117.5 173.6L117.5 160.4L131.0 160.4L131.0 200.0L131.0 186.8L144.5 186.8L144.5 173.6L158.0 173.6L158.0 160.4L171.5 160.4L171.5 200.0L171.5 186.8L185.0 186.8L185.0 173.6L198.5 173.6L198.5 160.4L212.0 160.4L212.0 200.0L212.0 186.8L225.5 186.8L225.5 173.6L239.0 173.6L239.0 160.4L252.5 160.4L252.5 200.0L252.5 186.8L266.0 186.8L266.0 173.6L279.5 173.6L279.5 160.4L293.0 160.4L293.0 200.0L293.0 186.8L306.5 186.8L306.5 173.6L320.0 173.6L320.0 160.4L333.5 160.4L333.5 200.0L333.5 186.8L347.0 186.8L347.0 173.6L360.5 173.6L360.5 160.4L374.0 160.4L374.0 200.0" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="6 3"/><text x="120" y="58" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">revisão anual</text><text x="212" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">mês 12</text><text x="366" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="210" y="250" font-size="15" text-anchor="middle" fill="#34d399">tracejado: revisão a cada 3 meses</text></svg>
```

Com uma revisão anual perfeita, a rede convive em média com 39 acessos esquecidos. Com uma a cada três meses, 12. A conta por trás é curta: se entram $s$ sobras por mês e a revisão vem a cada $T$ meses, a sobra cresce de $s$ até $sT$ e volta a zero, com média $s(T+1)/2$ quando se conta no fim de cada mês. É a mesma lógica do estoque em [aula:little].

A segunda metade da saída troca uma premissa. A revisão deixa de ser perfeita e acerta 70% das sobras. O número foi escolhido por perto do que Jaferian e colegas mediram em uma das telas comerciais que testaram: de 69% a 72% das pessoas revogaram corretamente cada acesso herdado de um cargo anterior [@jaferian2014, p. 310]. Era laboratório, com gente recrutada pela internet no lugar de gerentes. Use como ordem de grandeza. Com essa taxa, a média anual sobe para cerca de 70, e uma parte sobrevive a todas as revisões: 31 acessos continuam abertos **logo depois** da reunião em que todos assinaram que estava tudo certo.

::: demonstracao
Por que sobra um resto fixo? Chame de $R$ o que resta depois da revisão. Até a próxima, entram mais $sT$. A revisão remove a fração $q$ do total e deixa $(1-q)(R + sT)$. Em regime, esse valor é o próprio $R$. Resolvendo $R = (1-q)(R+sT)$, vem $R = sT(1-q)/q$. Com $s=6$, $T=12$ e $q=0{,}7$, $R = 72 \times 0{,}3 / 0{,}7 \approx 30{,}9$. Diminuir $T$ e aumentar $q$ reduzem $R$; só $q=1$ o zera.
:::

Compare com a regra que Rute escreveu para o estágio, com data. Ela não depende de revisão nenhuma: o acesso acaba sozinho. A data de fim troca um trabalho que alguém precisa lembrar de fazer por um incômodo que alguém vai sentir se a data estiver errada. É a mesma troca do silêncio que quer dizer não, agora no tempo.

## Quando deixar entrar e conferir depois
Uma emergência derruba qualquer tabela. É sábado, a veterinária de plantão é substituta, o cão está em convulsão e o histórico pertence a outra unidade. Negar por padrão, aqui, pode matar.

Dean Povey propôs em 1999 olhar o problema ao contrário. Em um esquema que ele chamou de otimista, o acesso é dado e a fiscalização vem depois. As condições que ele impõe são parte da ideia: a pessoa precisa saber que está passando do limite e confirmar; o sistema precisa saber quem ela é; tudo fica registrado com o motivo; e ultrapassar o limite deve ser raro. O próprio autor diz onde isso não serve, como em sistemas financeiros com risco alto de fraude, e onde pode servir, como a informação clínica em uma emergência [@povey1999, p. 40-41].

Uma conta simples organiza a escolha. Chame de $B$ o prejuízo de negar um pedido legítimo, de $L$ o prejuízo de atender um pedido abusivo e de $q$ a chance de o pedido ser abusivo. Atender custa, em média, $qL$. Negar custa $(1-q)B$. Vale atender quando
$$ q L < (1-q) B \quad\Longleftrightarrow\quad q < \frac{B}{B+L}. $$

Em uma tarde comum, negar o histórico a Caíque custa um telefonema. Digamos $B=1$ e $L=20$, em uma escala inventada: só vale atender se a chance de abuso for menor que 1 em 21, e ninguém fez essa estimativa, portanto o não é prudente. Na convulsão de sábado, $B$ salta para 200, e o limite passa a $200/220$, perto de 91%: quase qualquer dúvida se resolve deixando entrar.

O modelo tem um defeito que é preciso dizer em voz alta. Quem escreve a política escolhe $B$ e $L$, e quem sofre $L$ não está na mesa. O registro lido no dia seguinte existe para devolver parte dessa voz. Daniel dos Santos, em dissertação na UFSC, propôs automatizar decisões por risco na nuvem, inclusive para tratar pedidos excepcionais, e registrou a crítica principal a essa família: o número do risco é um julgamento, muito influenciado por quem avalia [@santos2013, p. 45]. A fórmula ajuda a conversar sobre a exceção. Ela não transforma opinião em medida.

# linhas
## A anatomia da frase: sete partes e um dono
A frase da primeira passada tinha papel, campo e fim. O desafio da contabilidade acrescentou a data. Ao pôr a regra em uso, aparecem outras partes, que a frase curta deixava subentendidas.

| Parte | Pergunta | Na clínica | O que acontece se faltar |
|---|---|---|---|
| Papel | Quem? | A recepção | A regra vira lista de nomes e envelhece na primeira saída |
| Ação | Fazer o quê? | Ver, um tutor de cada vez | "Acesso" passa a incluir mudar, apagar e exportar |
| Campo | O quê? | O telefone | Alguém escreve "os dados" e entrega o CPF junto |
| Recorte | De quais registros? | Tutores com consulta marcada | Vê o telefone de todo mundo que já passou por ali |
| Fim | Para quê? | Confirmar consulta | Ninguém consegue julgar se a regra ainda faz sentido |
| Prazo | Até quando? | Enquanto durar a função; ajuda temporária tem data | O acesso sobrevive ao motivo |
| Exceção | E se não couber? | Rute decide e anota | A exceção acontece do mesmo jeito, sem anotação |
| Dona | Quem responde? | Rute | Ninguém pode mudar a regra, e todos a contornam |

Nem toda regra precisa das oito linhas escritas na frase. O recorte pode ser "todos", e isso também é uma decisão. O teste de qualidade é outro: para cada linha, alguém consegue dizer qual foi a escolha.

O **recorte** merece atenção, porque o formato papel e campo não o expressa. Gerson Soares, na dissertação que fez na Universidade Federal de Santa Maria, dá o exemplo do plantão: quem está de plantão na emergência deve ver os pacientes que estão sendo atendidos na emergência, e não os internados em outras unidades, a menos que também seja o médico daquele paciente [@soares2007, p. 42]. Papel e campo são os mesmos nos dois casos. O que muda é o vínculo com o caso, o lugar e a hora. Quando a frase da clínica pedir "os animais atendidos hoje", a folha simples chegou ao limite que a primeira passada anunciou.

## Dos nomes da frase aos testes, sem inventar
Escrever testes parece exigir imaginação. Existe um procedimento que dispensa boa parte dela. Pegue o caso do sim e mude uma parte de cada vez.

```svg alt="Um quadro verde no centro com o caso permitido e quatro quadros vermelhos ao redor, cada um mudando uma parte: outro papel, outro campo, outra ação e outra data, todos com resposta não" legenda="Mude uma parte da frase de cada vez e peça de novo. Cada vizinho deve receber um não."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="125" y="96" width="150" height="66" rx="10" fill="#0f2a21" stroke="#34d399" stroke-width="3"/><text x="200" y="124" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">o caso do sim</text><text x="200" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">recepção, tel.</text><rect x="14" y="14" width="140" height="56" rx="10" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="84" y="37" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">outro papel</text><text x="84" y="58" font-size="15" text-anchor="middle" fill="#e6edf3">o estágio: não</text><rect x="246" y="14" width="140" height="56" rx="10" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="316" y="37" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">outro campo</text><text x="316" y="58" font-size="15" text-anchor="middle" fill="#e6edf3">o CPF: não</text><rect x="14" y="192" width="140" height="56" rx="10" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="84" y="215" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">outra ação</text><text x="84" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">apagar: não</text><rect x="246" y="192" width="140" height="56" rx="10" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="316" y="215" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">outra data</text><text x="316" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">1º de julho: não</text><path d="M150 96L110 72" stroke="#94a3b8" stroke-width="2.5"/><path d="M250 96L290 72" stroke="#94a3b8" stroke-width="2.5"/><path d="M150 162L110 190" stroke="#94a3b8" stroke-width="2.5"/><path d="M250 162L290 190" stroke="#94a3b8" stroke-width="2.5"/></svg>
```

Para a regra da recepção, o procedimento dá cinco perguntas:

1. A recepção pede para **ver** o **telefone**, hoje. Esperado: sim.
2. O **estágio** pede para ver o telefone, hoje. Esperado: não.
3. A recepção pede para ver o **CPF**, hoje. Esperado: não.
4. A recepção pede para **apagar** o telefone, hoje. Esperado: não.
5. A pessoa que deixou a recepção **ontem** pede para ver o telefone. Esperado: não.

::: teorema Os vizinhos pegam todo alargamento que chega até eles
Seja uma regra que libera exatamente uma combinação de papel, campo, ação e período. Suponha que uma versão errada continue a liberar essa combinação e libere também tudo o que se obtém trocando uma das partes, em uma dimensão, pelo valor escolhido no vizinho dessa dimensão. Então pelo menos um dos quatro testes de negação falha.
:::

::: demonstracao
O vizinho da dimensão alargada é, por construção, a combinação original com aquela parte trocada pelo valor escolhido. A versão errada libera essa combinação. O teste esperava um não e recebeu um sim, logo falhou.
:::

A demonstração é quase uma repetição do enunciado, e isso revela o ponto fraco. O teste pega o alargamento **se ele alcança o valor que você escolheu**. Testar o CPF não pega a versão que libera o endereço. Por isso a escolha do vizinho importa mais que a quantidade: escolha o campo mais sensível que mora ao lado, o papel mais parecido, a ação mais irreversível e a data mais próxima do fim. Se a tabela for pequena, esqueça a escolha e teste todas as casas.

## O exemplo ao lado escreve metade da regra
No estudo de Inglesant e colegas, a tela tinha à direita um exemplo pronto, com poucas frases. Uma versão inicial do exemplo mostrava que a ação de imprimir recebia um número de página. Uma das pessoas do estudo copiou a estrutura e escreveu os campos do cadastro como se fossem detalhes da ação de escrever. A política ficou sem sentido para o sistema. A equipe tirou aquela única linha do exemplo, e mais ninguém cometeu o erro [@inglesant2008, p. 84].

Quem distribui um modelo de política está escrevendo as políticas dos outros. Se o seu modelo traz "a equipe acessa os dados do cliente", é isso que vai voltar preenchido, em dez setores. Se traz uma frase com campo pequeno, fim e um teste de não, volta uma coleção de frases assim. Gaste no exemplo o cuidado que gastaria em um treinamento, e revise o exemplo quando o mesmo erro aparecer duas vezes.

## Amarre a lista de nomes a quem já sabe quem saiu
A regra fala do papel. Em algum lugar, porém, existe a lista de quem está em cada papel, e é ela que envelhece. Rute não é a melhor pessoa para saber, no dia, que alguém pediu demissão em outra unidade. Quem faz a folha de pagamento é.

Na universidade estudada por Bauer e colegas, o sistema de crachás recebia os dados do setor de registro acadêmico. Quem entrava ganhava os acessos comuns, e quem saía os perdia, sem pedido de ninguém. O responsável por um dos departamentos deixou de se ocupar da rotina e passou a cuidar só dos acessos particulares dali [@bauer2009, p. 903]. A lição vale sem tecnologia: na clínica, a contabilidade avisa Rute no mesmo dia em que alguém é contratado, muda de função ou sai, e o aviso faz parte da lista de tarefas da contratação e do desligamento.

O ganho aparece na fórmula das sobras. Aumentar o acerto da revisão melhora o que se retira. O aviso no dia reduz $s$, o que entra. E reduzir a entrada melhora ao mesmo tempo a média, o pico e o resto.

## O que a pesquisa mediu sobre testar políticas
Evan Martin e Tao Xie fizeram em escala maior o que o nosso programa fez com a folha de Rute. Pegaram onze políticas escritas em XACML, uma linguagem padronizada de regras de acesso, e plantaram defeitos nelas de forma automática. Depois mediram quantos defeitos três conjuntos de testes encontravam [@martin2007, p. 673-674].

O resultado central incomoda quem gosta de cobertura. Com testes que passavam por quase todas as regras, em média 98,6% delas, a parcela de defeitos encontrada ficou em 59%. Com cinquenta pedidos sorteados, 47%. Com uma seleção menor desses pedidos, que passava pelas mesmas regras, 38% [@martin2007, p. 674]. Passar por uma regra não é o mesmo que verificar o que ela proíbe. Em uma das políticas, os pedidos sorteados não acionaram regra nenhuma e, claro, não acharam nada.

::: limite O tamanho desta evidência
São onze políticas, cinco delas exemplos tirados de outro trabalho, e os defeitos foram criados por programa, e não por pessoas distraídas. Parte dos defeitos plantados pode nem mudar a política, o que puxa as porcentagens para baixo. Os próprios autores listam a representatividade como a principal ameaça. A direção do resultado é o que interessa: cobrir as regras é necessário e insuficiente.
:::

O NIST dá nome aos dois lados do problema. **Vazamento** é quando alguém alcança o que a exigência proíbe. **Bloqueio** é quando um acesso legítimo é negado, ou quando a política não consegue decidir [@nist192, p. 8-9]. O teste do sim procura bloqueio. O teste do não procura vazamento. Quem só tem o primeiro mede se o trabalho anda.

Vale também saber o que a prova formal acrescenta. A equipe que construiu a Cedar escreveu um modelo matemático da linguagem e demonstrou propriedades dele. As demonstrações revelaram quatro defeitos. Em paralelo, um gerador de milhões de casos comparou o modelo com o programa de verdade e, junto com outros testes, encontrou mais 21 [@disselkoen2024, p. 1-2]. Provar e testar acharam coisas diferentes. A clínica não precisa de uma demonstração, e a lição serve a ela: ler a frase com cuidado e testar o sistema são dois exames.

## A mesma folha, escrita para uma máquina
Quando a regra sai do papel, ela costuma ir para uma linguagem de políticas. O trecho abaixo está em Rego, a linguagem do Open Policy Agent. Ele é para leitura e não é executado nesta página.

```rego
package clinica

default permitido := false

permitido if {
    input.papel == "recepcao"
    input.acao == "ver"
    input.campo == "telefone"
}

test_recepcao_ve_telefone if {
    permitido with input as {
        "papel": "recepcao", "acao": "ver", "campo": "telefone"
    }
}

test_recepcao_nao_ve_cpf if {
    not permitido with input as {
        "papel": "recepcao", "acao": "ver", "campo": "cpf"
    }
}
```

Leia a segunda instrução: ela é a regra 3 da clínica, a do silêncio. E repare nos nomes dos testes, um que espera sim e outro que espera não. A documentação do projeto traz os dois tipos no seu primeiro exemplo e avisa sobre uma armadilha: se um erro de digitação fizer com que nenhum teste seja executado, o comando termina com sucesso, a menos que você peça o contrário com uma opção própria [@opa]. "Zero falhas" pode querer dizer "zero testes". Olhe sempre a contagem.

Se quem escreve não programa, a folha em português continua sendo o original, e o trecho acima é a tradução dela. A comparação entre os dois é tarefa para uma pessoa de cada lado da mesa. O caminho técnico para guardar e revisar regras assim está em [aula:politica].

## Quando quem recebe a chave pode copiá-la
A tabela de vinte casas supõe que só Rute muda as casas. Suponha que a clínica permita outra coisa: quem tem acesso pode passá-lo adiante, "para agilizar". A pergunta "o estágio pode ver o CPF?" deixa de ter resposta na tabela. É preciso perguntar também quem poderia dar esse acesso ao estágio, quem poderia dar a essa pessoa o poder de dar, e assim por diante.

Michael Harrison, Walter Ruzzo e Jeffrey Ullman estudaram essa situação em 1976 e chegaram a um resultado que surpreendeu os próprios autores. Em um modelo bastante natural, com comandos que criam pessoas e objetos e transferem direitos, **não existe** um método geral que receba uma política qualquer e responda se certo direito pode acabar nas mãos de quem não o tinha. Eles também mostraram o outro lado: em sistemas restritos, em que cada comando faz uma única operação elementar, o método existe [@hru1976].

Leia o resultado com cuidado. Ele não diz que é impossível conhecer a sua política. Diz que nenhum programa resolverá a questão para todas as políticas imagináveis. A saída está do lado de quem desenha: escolha uma política tão restrita que a pergunta volte a ser respondida com os olhos. Para a clínica, isso é uma frase: "quem vê não concede; só Rute concede". Com ela, a tabela volta a ser a verdade inteira, e os vinte testes voltam a valer.

A mesma razão explica por que grupos dentro de grupos são perigosos. Cada nível de aninhamento é uma forma discreta de repasse: quem administra o grupo de dentro decide quem entra no de fora.

## O que a lei brasileira pede, com as palavras dela
A Lei Geral de Proteção de Dados não traz modelo de política de acesso. O texto atualizado, lido em 28 de dezembro de 2026, traz cinco pontos que a folha ajuda a cumprir [@lgpd]:

- O artigo 6º, inciso III, limita o tratamento ao mínimo necessário para a finalidade. É a base do "um campo de cada vez".
- O artigo 6º, inciso VII, fala em medidas técnicas e administrativas para proteger os dados de acessos não autorizados. O artigo 46 transforma isso em dever de quem trata os dados, e o parágrafo 2º diz que as medidas valem desde a concepção do produto ou do serviço.
- O artigo 6º, inciso X, pede a **demonstração** de medidas eficazes. Aqui os testes ganham valor jurídico: uma folha com data, teste e resultado é uma demonstração; "nós tomamos cuidado" não é.
- O artigo 47 estende o dever a qualquer pessoa que participe do tratamento, mesmo depois que ele termina. Sair da clínica não encerra a obrigação de sigilo.
- O artigo 50 descreve o programa de governança e pede que ele seja adaptado à estrutura, à escala e ao volume das operações e atualizado com avaliações periódicas. A lei espera que a folha mude.

Para organizações pequenas, a autoridade brasileira escreveu uma versão proporcional. A Resolução CD/ANPD nº 2, de 2022, permite que agentes de pequeno porte adotem uma **política simplificada de segurança da informação**, com os requisitos essenciais para proteger dados pessoais de acessos não autorizados, levando em conta custo, estrutura e volume. A existência dessa política conta a favor na prestação de contas [@anpd2022, art. 13]. Saber se a clínica se enquadra como agente de pequeno porte depende de critérios da própria resolução, e há exclusões. Essa conferência é de uma pessoa habilitada.

Uma dúvida própria do nosso caso: o histórico do gato é dado pessoal? O gato não é titular de nada. O histórico, porém, está ligado a uma pessoa identificada e pode falar dela: que viajou, que deixou de pagar, que levou o animal ferido em certa noite. A leitura da aula, que não vem de decisão nenhuma, é tratar a ficha inteira com o cuidado de dado pessoal enquanto o nome do tutor estiver nela.

No setor público, o Supremo Tribunal Federal foi mais concreto. Ao julgar em 2022 as regras de compartilhamento de dados entre órgãos federais, condicionou o acesso ao Cadastro Base do Cidadão a mecanismos rigorosos: só entra quem comprovar real necessidade, para propósitos legítimos, específicos e explícitos, e um sistema eletrônico deve registrar os acessos para responsabilizar abusos [@stf2022]. Papel, campo, fim, o resto negado, e registro. A corte chegou, para um país, à folha de Rute.

# quebre
## O hospital que não sabia dizer quem tinha olhado
Uma enfermeira finlandesa trabalhava, no começo dos anos 1990, no mesmo hospital público em que se tratava. Ela vivia com HIV. Em 1992, começou a suspeitar que colegas sabiam do diagnóstico. Na época, a equipe do hospital tinha acesso livre ao registro de pacientes, com diagnósticos e médicos responsáveis. Depois da queixa, o acesso foi restrito à clínica que tratava cada pessoa [@finlandia2008, p. 2].

Ela pediu para saber quem tinha aberto sua ficha. O hospital respondeu que era impossível: o sistema guardava só as cinco consultas mais recentes, identificava o setor e não a pessoa, e apagava até isso quando a ficha voltava ao arquivo. Nos tribunais do país, ela perdeu. Faltava prova de que alguém tinha consultado a ficha sem autorização, e ela foi condenada a pagar as custas da outra parte.

A Corte Europeia de Direitos Humanos inverteu a pergunta em 2008. Exigir dela a prova era ignorar que a falta de prova vinha das falhas do próprio hospital. Se houvesse restrição de acesso a quem a tratava, **ou** um registro de quem abriu a ficha, ela estaria em posição menos desvantajosa. A existência de um caminho para pedir indenização depois não bastava. Era preciso proteção prática, que evitasse o acesso indevido desde o início. A corte reconheceu, por unanimidade, a violação do direito à vida privada [@finlandia2008].

O caso ensina três coisas a quem escreve uma folha como a de Rute. O dano não precisou de invasor. O padrão aberto foi suficiente. O registro não é um luxo técnico, porque sem ele a pessoa atingida fica sem voz. E o risco maior estava onde a primeira passada quase não olha: a paciente era também **colega**. Em cidade pequena, em hospital, em escola, quem trabalha ali é atendido ali. Pergunte sempre quem, na equipe, conhece as pessoas do cadastro.

## Mais contas do que médicos
Em 2018, a autoridade portuguesa de proteção de dados multou um hospital público. Segundo o relato de um escritório de advocacia, a inspeção encontrou 985 contas com acesso de médico para um quadro de 296 médicos, e concluiu que faltavam regras internas para criar e eliminar contas conforme o nível de acesso. A multa anunciada foi de 400 mil euros. O hospital argumentou que os perfis e as regras vinham de um sistema imposto por outro órgão do governo, e que as ferramentas não permitiam saber quem tinha acessado o quê [@garrigues2018].

O texto é de novembro de 2018 e avisa que a decisão ainda podia ser contestada. Não conseguimos abrir o documento oficial com o desfecho. Por isso, use o caso pelo que ele mostra do mecanismo, e não cite o valor como definitivo.

O mecanismo é o da segunda conta da seção "Veja acontecer". A diferença é de 689 contas. A explicação mais provável, e aqui é a aula que supõe, é que ninguém as criou em um dia. Cada uma teve um motivo quando nasceu: um plantão, uma substituição, um programa que só funcionava com o perfil maior. Faltou o que encerra. E a defesa do hospital merece ser levada a sério, porque é comum: quem responde pela regra nem sempre controla a ferramenta. Quando isso acontecer, escreva a limitação na folha, com data e com o pedido feito a quem controla. Uma limitação conhecida e cobrada é diferente de uma limitação descoberta em inspeção.

## Trinta e oito terabytes em um link
Em junho de 2023, uma equipe de pesquisa da Microsoft publicou modelos de reconhecimento de imagem e incluiu um link para baixá-los. O link dava acesso à conta de armazenamento inteira. Ficaram expostos 38 terabytes, com senhas, chaves, cópias de segurança de dois computadores e mais de 30 mil mensagens internas de centenas de pessoas. Quem tivesse o endereço podia também alterar os arquivos, conforme o resumo do caso feito por Jayasundara e colegas [@sok2023, p. 1].

Refaça a tabela das sete partes para esse link. Papel: qualquer pessoa. Campo: tudo. Ação: tudo. Fim: baixar um modelo. O pedido real tinha uma linha, e a permissão tinha todas. O teste que alguém provavelmente fez, "o download funciona?", passou. O teste ausente era o do vizinho: "o mesmo link abre a pasta ao lado?". Uma empresa com muito dinheiro e muita gente especializada cometeu exatamente o erro da recepção que vê tudo sobre o tutor.

## A exceção que virou o caminho normal
Lillian Røstad e Ole Edsberg examinaram o registro de acessos de um hospital que permitia passar do limite em caso de necessidade, dando um motivo. A ideia era boa, e é a de Povey. O que eles encontraram foi um uso tão frequente e espalhado que já não dava para chamar de exceção. O registro ficou grande demais para ser auditado, e muitos motivos eram genéricos ou vinham prontos de uma lista [@rostad2006].

Repare na sequência. Uma regra estreita demais empurra o trabalho para a exceção. A exceção vira rotina. A rotina enche o registro. O registro cheio não é lido. No fim, o hospital tem o acesso aberto de antes, mais um clique e a sensação de controle.

Os autores deram um passo útil: os motivos informativos, quando existiam, mostravam o que faltava na regra [@rostad2006]. A exceção repetida é um pedido de regra nova. Vale combinar um gatilho: a terceira exceção pelo mesmo motivo obriga a rever a política naquela semana. Na clínica, seria a terceira sexta-feira em que Caíque imprime a folha de telefones.

## A regra que ninguém consegue cumprir às três da manhã
Um hospital australiano adotou um acesso rápido: a pessoa encosta o crachá e entra. No pronto-socorro, o tempo para entrar ainda era longo para o ritmo dali. A equipe inventou contornos, os contornos faziam o sistema desconectar gente no meio da tarefa, e a experiência piorou. Os autores ouviram dezessete profissionais e recomendam observar o trabalho antes de escolher a tecnologia [@baysari2026].

Na China, um estudo publicado em dezembro de 2026 ouviu 32 pessoas de 13 hospitais. Estagiárias e estagiários de enfermagem usavam a conta de quem os orientava, e o registro guardava o nome do usuário, e não o conteúdo do que foi feito [@zhang2026]. O sistema dizia, com toda a segurança, que uma pessoa experiente tinha feito algo que ela não fez. É o caso de Olívia, em escala. Quando a política esquece um papel que existe, o papel aparece com o nome de outra pessoa.

Esses casos têm a mesma forma. A regra foi escrita por quem não estava no turno. Rute acertou em ler a folha para Caíque. Faltou ler para Olívia e para Helena, e a primeira semana mostrou.

## Avisar funciona, e a prova tem um asterisco
Um grande hospital universitário monitorou, de janeiro a julho de 2018, os acessos indevidos a prontuários. Dos 444 funcionários flagrados, 219 receberam na mesma noite um e-mail dizendo que o acesso tinha sido notado e era uma violação. Os outros 225 não receberam nada durante o estudo. Voltaram a acessar indevidamente 4 pessoas no primeiro grupo, ou 2%, e 90 no segundo, ou 40% [@jiang2022].

O efeito é enorme, e três cuidados cabem. Um dos três autores dirigia a empresa que faz esse tipo de monitoramento, e o artigo declara isso. O estudo ocorreu em um só hospital. E o título o chama de não randomizado, embora o método diga que os avisos foram sorteados; o leitor fica sem saber o que impediu o nome mais forte. Ainda assim, a leitura qualitativa é convincente: quase toda repetição foi sobre o **mesmo paciente** do primeiro acesso [@jiang2022]. Curiosidade sobre alguém conhecido, e não roubo de dados.

Há um detalhe ético no desenho. Durante sete meses, 90 pessoas continuaram abrindo fichas alheias, e o sistema do hospital registrava. Do outro lado do grupo de controle havia pacientes, e o artigo não diz se alguém os avisou.

Para a clínica, a lição custa pouco. Uma vez por semana, Rute abre dez acessos sorteados e pergunta, sem acusar: "o que você estava resolvendo aqui?". O registro que alguém lê muda o comportamento. O registro que ninguém lê é um arquivo.

## A política que mora na cabeça de alguém
Entre as pessoas que Bauer e colegas entrevistaram havia um administrador central de rede que resolvia pedidos pelo telefone, de memória. Durante a própria entrevista ele atendeu uma ligação, entendeu que uma funcionária estava cobrindo outra em um departamento diferente, decidiu que cabia uma exceção temporária e mandou alguém fazer. Ele mesmo comentou que a documentação mais completa da organização era a memória dele [@bauer2009, p. 902].

É competência admirável, e um risco de três faces. Se ele falta, a política some, como em [aula:pessoachave]. Enquanto ele está lá, ninguém consegue contestar uma decisão, porque não há texto com que compará-la. E a exceção, resolvida em um minuto, fica sem fim marcado: o próprio administrador dizia não gostar de exceções porque é difícil lembrar que elas existem [@bauer2009, p. 903].

Outra pessoa do mesmo estudo descobriu o problema oposto, o da ficha que envelhece. Para saber quem tinha a chave de uma sala, consultava fichas de cartolina. Quando a fechadura era trocada, a ficha não era atualizada, e a cartolina continuava a afirmar um acesso que já não existia [@bauer2009, p. 904]. Memória sem texto e texto sem atualização falham de jeitos diferentes e terminam na mesma frase: "acho que é assim". O teste repetido resolve os dois, porque pergunta ao sistema, e não à memória nem à cartolina.

## Dentro da lista, muito antes de fora dela
Smetters e Good analisaram mais de dez anos de permissões de compartilhamento em uma organização de pesquisa. Entre os grupos criados pelas próprias pessoas, encontraram três cujo único integrante era o grupo que representa **todo mundo**, inclusive quem não tem conta. Os três estavam configurados como fechados, o que sugere que alguém acreditava estar restringindo [@smetters2009, p. 6]. Quem lê o nome do grupo vê uma porta. Quem abre o grupo vê a rua.

No mesmo acervo, só 5,2% dos quase 50 mil objetos tinham permissão própria; os outros herdavam a da pasta em que nasceram [@smetters2009, p. 9]. Isso explica por que a política real de uma organização mora em poucas decisões antigas. Se você tem uma hora para examinar acessos, gaste-a nas pastas do topo e no conteúdo dos grupos, e não nos arquivos.

## Quem paga pela regra bem escrita
Uma política correta também distribui incômodo, e ele não cai igual sobre todo mundo.

Cai sobre quem chegou há pouco. Estagiária, temporário, terceirizada: são os papéis que ninguém lembrou de escrever, e o padrão nega. O não vem com a mensagem implícita de que a pessoa é suspeita. Escreva as regras dos papéis passageiros **antes** da chegada.

Cai sobre quem trabalha fora do horário de quem aprova. Se Rute sai às 18h, a política tem duas versões: uma com exceção possível e outra sem. Nomeie quem decide à noite.

Cai sobre quem tem a folha usada contra si. Um registro de acessos feito para proteger tutores pode virar relógio de ponto de Caíque. A finalidade do registro também se escreve: serve para apurar acesso indevido, fica guardado por tanto tempo, é lido por tais pessoas. Quem fiscaliza dados pessoais dos outros deve essa mesma cortesia à equipe.

E pode cair sobre quem precisa da informação. "Não posso informar, é a LGPD" é uma frase que às vezes protege alguém e às vezes esconde preguiça. A regra bem escrita resolve isso, porque diz também o que **pode**. Se o tutor pede a própria ficha, a lei lhe dá acesso aos dados [@lgpd, art. 18]. Uma folha que só tem nãos está incompleta.

## Quando a folha simples não serve
Pare e procure outro desenho em quatro situações. Quando a mesma pessoa não pode ter dois acessos ao mesmo tempo, como cadastrar um fornecedor e pagá-lo: isso é separação de funções, uma restrição **entre** papéis [@sandhu1996]. Quando a maioria das regras depende do vínculo com o caso. Quando os papéis passam de algumas dezenas, e a grade deixa de caber na parede. E quando quem quer entrar é um adversário capaz: aí a folha continua necessária, e o trabalho é de uma pessoa especialista em segurança.

# agora
## A folha preenchida, em uma página
Copie, troque os nomes e leia em voz alta. A clínica é fictícia, e os prazos são exemplos.

| Item | Regra 1, preenchida |
|---|---|
| Frase | A recepção vê o telefone do tutor com consulta marcada, para confirmar a consulta |
| Dona | Rute, gerente |
| Ações incluídas | Ver na tela, uma ficha por vez |
| Fora da regra | Exportar, imprimir a lista inteira, alterar |
| Prazo | Enquanto a pessoa estiver na recepção; ajuda temporária leva data |
| Quem está no papel hoje | Caíque |
| Exceção | Rute responde no mesmo dia; à noite, a veterinária de plantão decide e anota |
| Testes de sim | Recepção pede o telefone de quem tem consulta |
| Testes de não | Estágio pede telefone; recepção pede CPF; recepção pede para apagar; ex-funcionária pede telefone |
| Última execução | Data, quem testou, quantos passaram de quantos |
| Portas por onde o dado sai | Tela, relatório mensal, cópia de segurança |
| Próxima revisão | Primeira segunda-feira de março, junho, setembro e dezembro |

A linha das portas costuma ser a mais reveladora. Se o relatório mensal traz o CPF e vai por e-mail para a recepção, a regra 1 já foi derrotada, e nenhum teste na tela mostrará isso.

## Quarenta minutos na segunda-feira
1. Escolha **um** dado que faria mal a alguém se fosse visto pela pessoa errada.
2. Pergunte a quem usa: "o que você faz com isto, e em que momento?". Anote verbos, e não cargos.
3. Escreva uma frase por papel, com campos pequenos. Feche com "o que não está escrito é negado".
4. Leia em voz alta para uma pessoa de cada papel, inclusive para a que chegou por último. Pergunte o que a impediria de trabalhar amanhã.
5. Monte a grade de papéis por campos e preencha a resposta esperada em cada casa.
6. Peça a alguém que tente os nãos de verdade, com a conta daquele papel. Se a conta não existir, você achou o primeiro defeito.
7. Marque a revisão no calendário antes de sair da sala.

Se aparecer resistência no quarto passo, ela é informação. "Vou precisar do CPF para o convênio" pode ser um campo que faltou, um processo que mudou ou um costume antigo. A regra muda no primeiro caso, o processo é conversado no segundo, e o costume é explicado no terceiro.

## Como dizer não sem ofender
São modelos de fala, para adaptar ao seu jeito e à sua equipe.

- Em vez de "você não tem permissão": "a folha não tem regra para o estágio. Me conta o que você vai fazer, e eu vejo se escrevemos uma".
- Em vez de "é a política": "o telefone resolve a ligação? Então o CPF fica de fora, porque protege o tutor e protege você se um dia perguntarem quem viu".
- Para quem manda: "posso abrir agora, com data para fechar na sexta. Escrevo o motivo e você assina?".
- Para quem perdeu um acesso: "você mudou de função, e o acesso antigo saiu junto. Se alguma tarefa ficou com você, me diga qual".

## Exercícios
::: exercicio 1. A frase que não responde
Reescreva como regra, com papel, campo e fim: "Os dados financeiros dos clientes só devem ser acessados por pessoas autorizadas".
:::

::: solucao
A frase original não responde a pedido nenhum, porque "autorizadas" remete a uma lista que não está ali. Uma versão possível: "A contabilidade vê o valor e a data das cobranças, para fechar o mês". Se outra pessoa precisar, escreve-se outra frase. O sinal de que ficou boa: você consegue responder sim ou não a "a recepção pode ver o valor da cobrança?".
:::

::: exercicio 2. Contar as casas
Uma escola tem 6 papéis, 8 campos e 3 ações. Quantas perguntas a tabela tem? Se a equipe fez 12 testes, em casas diferentes, quantas políticas passariam neles? Vale a pena testar tudo?
:::

::: solucao
São $6 \times 8 \times 3 = 144$ casas. Com 12 testes, sobram 132 casas livres, e $2^{132}$ políticas passam. O número assusta e não ajuda a decidir. O que ajuda: 144 perguntas simples cabem em uma tarde se alguém as preparar, e em segundos se a política estiver em um sistema que aceite testes. Se não houver tarde livre, comece pelos campos sensíveis: com 2 deles, são $6 \times 2 \times 3 = 36$ casas.
:::

::: exercicio 3. A ordem importa?
Um sistema antigo aplica a primeira regra que combinar com o pedido. A lista é: (a) a equipe vê a ficha; (b) a recepção não vê o CPF; (c) o resto é negado. O CPF faz parte da ficha, e a recepção faz parte da equipe. A recepção vê o CPF? Conserte de dois modos.
:::

::: solucao
Vê. O pedido combina com (a), que vem antes, e a regra (b) nunca é consultada para a recepção. Conserto 1: pôr (b) antes de (a). Funciona, e a segurança passa a depender da posição de uma linha. Conserto 2: trocar (a) por permissões de campos pequenos e apagar (b). A lista fica só com permissões, e a ordem deixa de importar. O segundo é mais trabalhoso hoje e mais difícil de quebrar amanhã. Em qualquer dos dois, acrescente o teste "recepção pede CPF, esperado não".
:::

::: exercicio 4. Juntar permissões inocentes
O estágio pode ver a agenda (hora, nome do animal, tipo de consulta). A recepção pode ver o telefone por nome de animal. Olívia passa a ter os dois papéis por uma semana. Que informação nova aparece, que nenhuma das duas regras previu? O que você muda?
:::

::: solucao
Ela consegue ligar telefone a tipo de consulta: sabe o contato de quem tem um animal em tratamento oncológico ou marcou uma eutanásia. As regras foram aprovadas em separado, e a junção não foi aprovada por ninguém. Mudanças possíveis: trocar o tipo de consulta por "retorno" ou "primeira vez" na agenda que o estágio vê; ou, durante a semana, dar a Olívia uma regra própria em vez de somar papéis. Acrescente à revisão a pergunta: "alguém tem dois papéis hoje, e o que se descobre juntando os dois?".
:::

::: exercicio 5. Quantas sobras a revisão deixa
Uma organização acumula 10 acessos esquecidos por mês e revisa a cada 6 meses. A revisão acerta 80%. Quantos restam logo após a revisão, em regime? O que reduz mais: passar a revisar a cada 3 meses ou subir o acerto para 90%?
:::

::: solucao
Pela fórmula $R = sT(1-q)/q$: com $T=6$ e $q=0{,}8$, $R = 60 \times 0{,}2/0{,}8 = 15$. Revisando a cada 3 meses, $R = 30 \times 0{,}25 = 7{,}5$. Subindo o acerto para 90%, $R = 60 \times 0{,}1/0{,}9 \approx 6{,}7$. Os dois quase empatam no que resta. Há uma diferença: revisar mais vezes também reduz o pico antes da revisão, de 75 para 37,5, enquanto o acerto maior o leva a 66,7. E uma terceira opção muda a entrada: se metade dos acessos nascer com data de fim, $s$ cai para 5 sem reunião nenhuma.
:::

## Um caso de qualificação: a noite, o registro e a denúncia
A Rede Araucária, fictícia, tem 9 clínicas veterinárias. Todos os dados abaixo são inventados.

- A política tem 11 papéis e 14 regras, e os 40 testes passam toda semana. Trinta e oito esperam sim, e dois esperam não.
- O registro mostra 2.300 usos da "entrada de emergência" no último trimestre, em 61.000 acessos. O motivo mais comum, em 70% deles, é a opção pronta "atendimento".
- Dois terços das emergências ocorrem entre 20h e 6h. À noite, uma veterinária cobre três unidades, e a política só libera o histórico da unidade em que a pessoa está lotada.
- Um tutor denuncia que uma funcionária contou a um vizinho que ele estava devendo. O registro mostra que ela abriu a ficha dele quatro vezes, com o motivo "atendimento". O animal não tinha consulta. Ela diz que emprestou a conta.
- A diretoria propõe acabar com a entrada de emergência e aumentar os testes para 200. A coordenação do plantão diz que, sem ela, haverá animais atendidos às cegas.

**Pedido.** Escreva uma recomendação de até duas páginas. Diga o que os 40 testes provam, o que fazer com a entrada de emergência, como tratar a denúncia e que três números você acompanharia.

::: solucao Uma resposta defensável, e onde outra seria aceita
**Os testes.** Provam que o trabalho previsto funciona. Com 2 testes de não, quase nada dizem sobre o que a política libera a mais. Duzentos testes do mesmo tipo não mudariam isso. A resposta espera que se peça a grade com a resposta esperada e testes de vizinhos para os campos sensíveis, e o dado de cobrança é um deles.

**A emergência.** São $2.300 / 61.000 \approx 3{,}8\%$ dos acessos, e cerca de 1.530 deles à noite. O padrão aponta para uma regra que falta: quem cobre três unidades precisa de acesso às três durante o plantão. Escrita essa regra, com hora de começo e fim, a exceção tende a encolher e volta a poder ser lida. Fechar a entrada de emergência antes disso troca um risco de privacidade por um risco clínico. Também é defensável manter a entrada como está por mais um mês para medir melhor, desde que a leitura do registro comece já.

**A denúncia.** Há quatro acessos sem consulta correspondente e uma conta emprestada. O registro prova que a **conta** abriu a ficha; não prova que foi a pessoa. A resposta deve preservar o registro, ouvir a funcionária, chamar quem cuida de dados pessoais e de relações de trabalho, avaliar com apoio jurídico o que comunicar ao tutor e à autoridade, e evitar conclusão antes da apuração. Deve notar que a empresa também falhou: aceitou "atendimento" como motivo para uma ficha sem atendimento e tolerava empréstimo de conta. Punir só a pessoa deixa a porta igual.

**Os números.** Bons candidatos: parcela das emergências cujo motivo permite entender o caso; tempo entre pedir uma regra e receber resposta; casas sensíveis da grade sem teste de não. Fraco: total de testes, porque sobe sem melhorar nada.

**Critérios de correção.** (1) Distingue teste de sim e de não. (2) Usa o horário para explicar a exceção. (3) Não trata o registro como prova de autoria. (4) Reconhece a tensão entre privacidade e cuidado, sem fingir que ela sumiu. (5) Dá dono e data a cada ação. (6) Diz o que não sabe. Perde pontos quem resolve tudo com mais rigor ou tudo com mais confiança.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Ler a política em grade, em vez de em lista de frases, ajuda pessoas sem formação técnica a achar permissões em excesso?

**Método.** Sorteio entre dois grupos, com a mesma política fictícia de 4 papéis e 6 campos e seis defeitos plantados, quatro largos e dois estreitos. Um grupo recebe a lista, o outro recebe a grade. Cada pessoa tem quinze minutos para marcar o que está errado, com uma folha que descreve o trabalho de cada papel.

**Dado.** Defeitos achados, falsos alarmes, tempo. A comparação principal é a de defeitos largos achados. Registre o plano antes de coletar.

**Ameaças à validade.** Participantes que são estudantes, e não gerentes. Uma política inventada, sem a história que faz alguém defender um acesso antigo. O efeito de atenção: quem sabe que há erro procura mais do que procuraria em uma terça-feira. E a grade pode ajudar com 24 casas e atrapalhar com 2.400. O estudo de Reeder e colegas é o ponto de partida natural [@reeder2008], e o de Jaferian mostra como medir acerto por tarefa [@jaferian2014].

# lembrar
## O que está firme e o que é aposta
**Provado**, dentro das premissas declaradas: uma lista só de permissões não depende da ordem; corrigir só por queixa não reduz a sobra; $k$ testes deixam $2^{n-k}$ políticas sem distinguir; em modelos com repasse livre de direitos, não há método geral que decida se um direito vai vazar.

**Medido**, com os limites ditos: cobrir as regras acha parte dos defeitos plantados; ver o efeito em grade ajuda; quem revisa acessos erra uma parcela relevante; avisar logo depois do acesso indevido reduziu a repetição em um hospital.

**Opinião com boa base**: escrever frases curtas, com campos pequenos, lidas por quem trabalha. Não encontramos, nesta busca, um estudo que compare organizações com política curta e testada e organizações com documento longo, medindo incidentes. A recomendação desta aula combina os estudos acima com argumento. Trate-a assim.

## Impedir antes ou cobrar depois
Duas escolas conversam pouco. A primeira herda Saltzer e Schroeder: negue por padrão, dê o menor privilégio, confira todo acesso. A segunda herda Povey: aceite que nenhuma regra prevê o mundo, deixe passar com registro e cobre.

O debate fica mais claro quando se olha o dano. Se o abuso pode ser desfeito, como uma alteração que volta atrás, cobrar depois é barato. Se não pode, como um diagnóstico contado ao vizinho, o registro chega tarde. A Corte Europeia, no caso finlandês, pediu as duas coisas em lugares diferentes do raciocínio: proteção que evite o acesso, e registro para que a pessoa possa se defender [@finlandia2008]. A combinação que a aula defende segue essa linha: negar por padrão o que não se desfaz, ter uma saída de emergência com nome e motivo, e ler o registro toda semana.

Quem discorda tem bons argumentos dos dois lados. Em um pronto-socorro, a primeira escola mata. Em um cadastro de vítimas de violência, a segunda mata.

## Uma máquina pode escrever a regra?
É a pergunta que mais cresceu nos últimos três anos. Jayasundara e colegas revisaram 49 trabalhos sobre transformar exigências em linguagem comum em políticas aplicáveis. Concluíram que as ferramentas gráficas ainda induzem erro humano e que os geradores automáticos, até ali, não eram confiáveis sem supervisão [@sok2023, p. 1-2].

Os resultados mais recentes são melhores e pedem leitura atenta. Em um banco de testes sintético, modelos de linguagem traduziram pedidos vagos de acesso à rede, do tipo "preciso acessar o nosso GitLab", com acerto de até 96,9% em rede pequena; alguns caíram abaixo de 20% quando a rede cresceu, e uma filtragem do contexto levou o melhor resultado a 98,7% [@wessner2026, p. 1-2]. Outro grupo examinou 228 projetos de programa públicos e verificou que de 40,6% a 55,7% das políticas escritas ali nem passavam na ferramenta de validação da própria linguagem. O sistema deles gera a política e, com um segundo modelo, os testes que ela deve satisfazer [@mostofa2026]. É a folha de Rute, com regra e teste escritos por autores diferentes.

Repare no que os números medem. Um acerto de 98,7% quer dizer cerca de 13 pedidos mal traduzidos em mil, sem aviso de quais. O desenho de Wessner e colegas leva isso a sério: a tradução é separada da aplicação, e a mudança passa por quem responde pelo serviço [@wessner2026, p. 2]. Para a clínica, uma recomendação prudente: use a máquina para propor frases e, principalmente, para sugerir os testes de não que você esqueceu. A aprovação continua sendo de Rute, porque é ela quem responde.

Outra linha aproveita o registro. Wu e colegas procuram o que a regra libera e ninguém usou, e sugerem um aperto [@wu2026, p. 2]. A ideia é atraente e carrega uma armadilha para lugares pequenos: o acesso que não foi usado em seis meses pode ser o da emergência. Falta de uso é uma pergunta, e não uma resposta.

## Problemas em aberto
::: aberto Como descobrir que uma permissão sobra, se ninguém sabe dizer o que é necessário?
Wu e colegas afirmam que uma descrição precisa do excesso raramente existe na prática, e partem do registro como substituto [@wu2026, p. 2]. **Investigar**: em uma organização, comparar três listas do que cada papel precisa, a do gestor, a de quem trabalha e a do registro. **Ameaça**: o registro mostra o que a regra atual permitiu, e não o que faria falta.
:::

::: aberto Regra gerada por modelo: quem percebe o erro?
Os estudos medem acerto contra uma resposta conhecida. Falta saber se a pessoa que aprova nota a regra larga demais quando ela vem bem escrita. **Investigar**: experimento em que pessoas aprovam regras corretas e regras com um alargamento, com e sem lista de vizinhos ao lado. **Ameaça**: em laboratório, ninguém tem outras quarenta aprovações na fila. Este problema é formulado pela aula a partir da recomendação de supervisão humana em [@sok2023].
:::

::: aberto O que cabe em uma folha?
Papel e campo falham quando a decisão depende do vínculo com o caso. Modelos com contexto resolvem no papel e no sistema, como nos trabalhos de Motta e de Soares, e tornam a política mais difícil de ler. **Investigar**: a partir de quantas condições uma pessoa sem formação técnica deixa de prever a resposta certa? **Dado**: acerto ao responder pedidos, variando o número de condições de zero a cinco. **Ameaça**: a familiaridade com o trabalho pode compensar a complexidade.
:::

## O que faria esta aula mudar de conselho
Um estudo com várias organizações pequenas em que negar por padrão aumentasse o número de cópias paralelas a ponto de expor mais dados do que antes. É uma hipótese séria, coerente com o que Koppel observou. Se ela se confirmar, o conselho passaria a começar pela pergunta sobre o trabalho e só depois pela regra. Também mudaria se a leitura de políticas geradas por máquina se mostrasse mais confiável que a escrita por pessoas, medida em lugares reais.

## Quando não usar
Não escreva uma política para um dado que qualquer pessoa pode ver sem mal nenhum, como o horário de funcionamento. Cada regra gasta atenção, e uma folha cheia de regras inofensivas esconde a que importa. O critério para escolher os poucos dados que merecem cuidado está em [aula:govminima].

## Para a segunda-feira, em quatro perguntas
1. Que pedido real de ontem a nossa política não sabe responder?
2. Quantos dos nossos testes esperam um não?
3. Quem saiu ou mudou de função nos últimos três meses, e o que ainda abre?
4. Quando foi a última vez que alguém leu o registro, e o que mudou por causa disso?
