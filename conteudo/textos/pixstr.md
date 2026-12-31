# ideia
## Duas etiquetas não bastaram: a mesma folha precisa de cinco
*Textos oficiais lidos em 30 de dezembro de 2026, para estudo. Nada aqui é orientação jurídica. Alcance, redação e prazo se confirmam com quem responde por isso na sua organização.*

A primeira passada usou duas etiquetas, exigência e escolha, e avisou que não tinha lido os manuais do sistema financeiro. Agora eles foram lidos. A folha do Banco Cais muda por causa disso, e a mudança ensina mais do que as cinco linhas originais.

O artigo 3º-A tem um parágrafo único que manda observar **todos** os requisitos técnicos da rede do sistema financeiro previstos no Catálogo de Serviços, no Manual de Redes e no Manual de Segurança [@cmn4893, art. 3º-A, parágrafo único, III]. O Regulamento do Pix vai além: lista esses três documentos entre os que o **compõem** [@bcb1, regulamento, art. 2º, V a VII]. Quem procura a exigência só na resolução procura em um quarto da casa.

Dentro dos manuais aparece uma surpresa. No volume I do Manual de Segurança, o próprio Banco Central etiqueta as diretrizes: (OB) para implementação obrigatória, (RE) para recomendada [@manseg1, item 3.2]. O regulador já separa o que manda do que aconselha. A equipe é que mistura.

| Etiqueta | O que significa | Pergunta que a sustenta |
|---|---|---|
| **Exigência** | Um texto vigente obriga, hoje | Qual artigo, item ou página? |
| **Exigência com data** | O texto já existe e obriga a partir de um dia | Que dia, e o que falta? |
| **Recomendação oficial** | O regulador aconselha por escrito | Se não seguimos, onde está o motivo? |
| **Escolha da casa** | Nós decidimos, por um motivo | Que motivo, de quem, revisto quando? |
| **Lenda** | Todos obedecem e ninguém acha a origem | Quem disse isso primeiro? |

As cinco etiquetas são desta aula. As duas do meio são as que faltavam, e são elas que mais mudam uma conversa de orçamento.

::: definicao Etiqueta de origem, nesta aula
Um registro ao lado de cada decisão de desenho, com quatro campos: a etiqueta, o endereço no texto (ou o nome de quem escolheu), a data em que alguém leu e **o que faria a etiqueta mudar**. Uma etiqueta sem data é uma lembrança.
:::

## Treze decisões, relidas com os manuais abertos
Rafael, da nuvem, e Pilar, da segurança, refazem a folha do Banco Cais. As cinco linhas viraram treze.

| Decisão do desenho | Etiqueta | Origem |
|---|---|---|
| Instância dedicada e apartada para o Pix na nuvem | Exigência | [@cmn4893, art. 3º-A, I, "b"] |
| Dois ou mais fatores para administrar Pix e STR | Exigência | [@cmn4893, art. 3º-A, I, "a"] |
| Conferir a integridade antes de assinar | Exigência | [@cmn4893, art. 3º-A, I, "e"] |
| Prestador sem acesso à chave que assina | Exigência | [@cmn4893, art. 3º-A, I, "f"] |
| Um certificado para conectar, outro para assinar, os dois só do Pix | Exigência | [@manseg2, p. 32] |
| Firewall com controle de estado entre a rede do sistema financeiro e a rede interna | Exigência | [@redes94, p. 33] |
| Homologação e produção sem servidor, contêiner nem rede em comum | Exigência com data: 7/2/2027 | [@manseg2, p. 10-11] |
| Cofre de chaves (HSM) ou solução equivalente para o Pix | Exigência com data: 8/3/2027 | [@manseg2, p. 10-11] |
| Cofre de chaves para o STR | Recomendação | [@manseg1, item 3.6.7] |
| Dois centros de processamento distantes | Recomendação | [@redes94, p. 33] |
| Conta de nuvem só para o Pix | Escolha | Rafael, com motivo escrito |
| Sessão administrativa gravada em vídeo | Escolha | auditoria interna, há anos |
| Painel do Pix que só abre na sala 4 | Lenda | ninguém sabe |

São seis exigências, duas exigências com data, duas recomendações, duas escolhas e uma lenda. Três coisas saltam da tabela.

**O mesmo controle tem etiquetas diferentes em ambientes vizinhos.** Guardar a chave em um dispositivo especializado é recomendação no volume I, que fala da rede inteira [@manseg1, item 3.6.7]. Para quem participa do Pix, o volume II trata o dispositivo, ou uma solução equivalente, como obrigatório até 8 de março de 2027 [@manseg2, p. 10-11]. "O cofre é obrigatório?" não tem resposta sem a pergunta "para qual ambiente?".

**O vídeo é escolha, e o que ele registra não é.** Nenhum dos textos lidos fala em filmar a tela. O volume I, porém, obriga a manter mecanismos que identifiquem e rastreiem as **intervenções** no ambiente [@manseg1, item 3.6.14]. Quem desliga o vídeo para economizar precisa mostrar que o registro em texto dá conta disso. A escolha era a forma; o resultado é devido.

**A lenda não é inofensiva.** Quando a sala 4 inundar, alguém vai jurar que o Pix não pode ser administrado de outro lugar.

## "Boas práticas" que obrigam
Em 9 de novembro de 2026, o volume II ganhou a seção 1.1. O título é "Boas práticas em segurança cibernética". A primeira frase diz que os participantes do Pix **devem, obrigatoriamente**, gerir seus ambientes segundo elas [@manseg2, p. 10]. O documento que pediu a mudança é ainda mais direto: fala em boas práticas obrigatórias [@drt601, p. 6].

É um caso de escola. Quem lê títulos classifica a seção como conselho. Quem lê verbos a classifica como dever. O título de um texto não decide a etiqueta: o verbo decide, e [aula:norma] mostra como desmontar a frase inteira.

São sete itens, com dois prazos. Separação total de homologação e produção; confiança zero, com privilégio mínimo, várias aprovações e revisão trimestral de acessos; chaves e certificados bem geridos; vigilância 24 horas por dia, sete dias por semana, ou serviço equivalente; governança, com testes de invasão e simulações semestrais; risco de fornecedores; campanhas de conscientização. Os itens de chaves e de vigilância vencem em 8 de março de 2027. Os outros cinco, em 7 de fevereiro [@manseg2, p. 10-11]. No dia desta leitura faltavam 68 e 39 dias.

Repare que 7 de fevereiro de 2027 é um domingo. Quem planeja a entrega para "a semana do prazo" planejou para depois dele.

## Por que o regulador entra na sua casa neste ponto
A Resolução 4.893 costuma pedir política, avaliação e registro, e deixa a forma com a instituição. No artigo 3º-A ela desce ao detalhe: instância, fatores, chave. A explicação econômica ajuda a entender o que está em jogo, e a prever onde virão as próximas regras.

O comitê internacional que reúne bancos centrais para assuntos de pagamento tratou disso em 2018. A fraude em sistemas de alto valor começa em **um** participante, no ponto em que ele troca instruções com a rede. O prejuízo direto fica com ele. Só que, se os demais perdem a confiança nas mensagens que recebem, cada um passa a segurar pagamentos por conta própria, e a soma dessas precauções trava o sistema [@cpmi178, p. 2]. Quem decide quanto gastar em segurança olha para o próprio prejuízo e não enxerga esse custo inteiro. O investimento fica abaixo do que o conjunto precisa [@cpmi178, p. 3].

Economistas chamam isso de externalidade. É o melhor argumento a favor de uma exigência, e ele traz um limite junto: explica por que mandar isolar o ponto de contato com a rede, e não explica por que mandar filmar a tela.

A mesma estratégia desenha a divisão desta aula. O operador do sistema deve ter exigências claras, **e** cada participante deve criar as suas, de acordo com o próprio risco [@cpmi178, p. 4-5]. Escolha da casa não é falta de exigência. É a segunda metade do trabalho.

## Quem está dentro da regra, e em que porta
Há três portas de entrada, e elas não se abrem para as mesmas pessoas.

O **artigo 3º-A da Resolução CMN 4.893** vale para instituições autorizadas pelo Banco Central, com exclusões: instituições de pagamento, corretoras e outras seguem norma própria. Essa outra norma, a Resolução BCB 85, tem um artigo 3º-A com as mesmas seis alíneas [@bcb85, art. 1º e 3º-A]. Nas duas, as alíneas falam do caso de **comunicação eletrônica de dados na rede do sistema financeiro**.

A **seção 1.1 do manual** fala em participantes do arranjo Pix [@manseg2, p. 10], um grupo definido de outro jeito. Uma instituição que participa do Pix por meio de outra, sem se ligar à rede, está claramente dentro da segunda porta. Se está dentro da primeira é uma pergunta para o jurídico, e esta aula não a responde.

E há a **Resolução BCB 498**, que trata do provedor que liga instituições à rede. Ela pede ao provedor o isolamento dos ambientes Pix e STR quando ele também vende o programa como serviço [@bcb498, art. 17, IX e X]. Mais: proíbe que ele tenha acesso às chaves que assinam, e manda a instituição **manter a posse** delas e conferir a transação antes de assinar [@bcb498, art. 17, § 1º, e art. 35, § 1º, IV]. A mesma obrigação aparece escrita dos dois lados do contrato.

## O que cabe aqui, e o que cabe às vizinhas
Os quatorze controles mínimos estão em [aula:cmn5274]. Transformar cada um em teste é trabalho de [aula:rastrear5274] e [aula:acessorede]. O caminho de um Pix, mensagem por mensagem, está em [aula:pixreal]; prazos e contratos do ecossistema, em [aula:pixopen]. Como guardar e trocar chaves, em [aula:cripto]. O que perguntar ao jurídico sobre "instância dedicada", em [aula:regula60].

Fica aqui a pergunta que nenhuma delas responde inteira: **o que quer dizer isolar um ambiente que precisa conversar com os outros**, como provar isso, e o que acontece com as pessoas quando alguém descobre que a regra era da casa.

# imagine
## A receita não conta quem ganha com a assadeira azul
A receita da avó acerta em separar o texto do costume. E acerta em outra coisa, menos visível: a assadeira azul **funciona**. Quem descobre que ela não é obrigatória não descobriu que ela é ruim.

**Ela engana quanto ao texto.** A receita é uma folha só, e não muda. As regras do Pix e do STR moram em vários documentos, com datas diferentes. Em novembro, uma linha que era costume virou obrigação. Seria como se a avó, de repente, mandasse uma carta: "a partir de março, assadeira de metal".

**Ela engana quanto à inocência.** Na cozinha, ninguém lucra com a lenda. Em uma empresa, dizer "é obrigatório" encerra a conversa, e encerrar a conversa vale muito para quem costuma perdê-la. A lenda tem autor, e o autor quase sempre tinha um motivo decente.

**Ela esconde a porta do forno.** O bolo precisa entrar e sair. Um forno que nunca abre é perfeitamente isolado e não assa nada.

# preveja
## Cinco previsões que a leitura dos manuais derruba
Responda sim ou não antes de abrir cada uma.

**"Se contratei uma máquina dedicada, ela está separada dos meus outros sistemas."** Não necessariamente, e aqui o nome engana. A Amazon vende um produto chamado Dedicated Instance, "instância dedicada". A documentação explica o que ele separa: a máquina física fica reservada a **uma conta**. E avisa que ela pode dividir o equipamento com outras máquinas **da mesma conta** que não sejam dedicadas. Avisa também que o disco em rede ligado a ela não fica em equipamento exclusivo [@awsdedicada].

Compare com o texto. A alínea pede isolar o Pix "dos demais sistemas **da instituição**" [@cmn4893, art. 3º-A, I, "b"]. O produto separa você de estranhos. A norma pede separar você de você mesma. Comprar o produto de nome igual, na conta em que mora a cobrança, pode deixar as duas na mesma placa. Com uma conta só para o Pix, a mesma frase da documentação passa a jogar a favor.

**"O perigo é o vizinho desconhecido na nuvem."** Ele existe. Em 2009, uma equipe mostrou que, com poucos dólares, conseguia 40% de chance de pôr uma máquina ao lado da de um alvo, em um grande provedor [@ristenpart2009, p. 199]. Em 2015, outra equipe verificou que as defesas novas tinham matado várias das técnicas antigas, e achou maneiras novas de conseguir a vizinhança em três provedores [@varadarajan2015, p. 913]. Só que a norma aponta para outro lado. Os incidentes que o Banco Central descreve em 2026 começam com credencial válida, fornecedor invadido, certificado esquecido e segregação insuficiente entre ambientes da própria casa [@ref2026, p. 85-87].

**"Com a chave no cofre, ninguém assina por nós."** O cofre impede que a chave **saia**. Não impede que alguém autorizado, ou alguém com a senha dele, mande **usar** a chave. A parte "Veja acontecer" mostra isso em vinte linhas.

**"Pix e STR são do mesmo assunto, então podem ficar juntos."** As alíneas "b" e "c" isolam cada um "dos demais sistemas da instituição". O STR é um dos demais sistemas em relação ao Pix, e o inverso também vale. A leitura é nossa, tirada da letra; confirme.

**"Se é recomendação, posso ignorar."** Pode **não seguir**. Ignorar é outra coisa. No dia em que o centro de processamento único parar, alguém vai perguntar quem leu a recomendação e o que escreveu ao lado dela.

## Por que a lenda se espalha tão bem
Drew Rae e colegas estudaram um fenômeno vizinho em segurança do trabalho, em quatro projetos na Austrália: atividades feitas em nome da segurança que não contribuem para ela. Chamaram isso de entulho de segurança [@rae2018, p. 4-6].

Um dos mecanismos que descrevem tem nome incômodo para quem trabalha com norma: **conservadorismo**. A regra de cima dá margem de decisão, e cada nível abaixo a aplica sem a margem [@rae2018, p. 13]. "Quando apropriado" vira "sempre". Troque o canteiro de obras pelo banco, e "solução equivalente" vira "este equipamento", e "instância dedicada" vira "conta, rede e sala próprias, porque o Banco Central manda".

Outro achado explica a permanência. Em todas as organizações estudadas, ninguém pedia evidência para **acrescentar** uma atividade, e todos a pediam para **retirar** [@rae2018, p. 29]. O caminho só anda em um sentido. A equipe chama isso de efeito catraca [@rae2018, p. 17].

O estudo é qualitativo, foi pago em parte por empresas do setor e fala de acidentes, e não de crime digital. A transferência para o nosso caso é desta aula. Ela é útil por um motivo: prevê que a folha de etiquetas vai crescer sozinha, e que só encolhe se alguém marcar uma data para isso.

## O que as instituições dizem de si
Uma última previsão, com número. Que parcela das instituições financeiras brasileiras declara exigir um segundo fator em **todas** as contas com privilégio? Escreva o seu palpite.

No levantamento do Banco Central do primeiro semestre de 2026, 65% declararam usar vários fatores nas contas privilegiadas, e 72%, no acesso de fora da rede [@ref2026, p. 87]. A regra que pede o segundo fator para administrar Pix e STR tinha prazo de adaptação até março do mesmo ano [@cmn5274, art. 2º].

Cuidado com a conclusão rápida. A pergunta do levantamento cobre qualquer conta privilegiada, de 1.365 instituições, muitas sem ligação direta com o Pix. As respostas são declaradas pelas próprias casas. O número não mede descumprimento. Ele mostra onde a intuição costuma errar: o controle mais citado em palestras ainda falta em cerca de um terço das respostas, justo no lugar que os incidentes do ano exploraram.

# rodar
## Isolar é poder cortar a ponte e não sobrar nada
O que significa, com precisão, um ambiente estar isolado se ele recebe ordens da agência, manda registros para a auditoria e busca dinheiro no STR? A resposta mais útil que lemos é de 1981.

John Rushby propôs pensar um sistema seguro como se cada parte morasse em sua própria máquina, fisicamente separada, ligada às outras por poucos fios conhecidos. Um computador compartilhado cumpre o papel quando as partes **não conseguem distinguir** a vida nele da vida naquele conjunto de máquinas separadas [@rushby1981, p. 9 da reimpressão]. O teste que ele sugere é elegante: corte os canais **permitidos**. Se, depois do corte, as partes ficarem completamente isoladas, os canais permitidos eram os únicos [@rushby1981, p. 12 da reimpressão].

::: definicao Ambiente isolado com pontes declaradas
Um ambiente está isolado, em relação a uma lista de pontes, quando toda influência de fora sobre ele passa por alguma ponte da lista. O teste: retire as pontes da lista e pergunte se alguém de fora ainda alcança alguma coisa lá dentro.
:::

A definição é desta aula, inspirada em Rushby, que tratava de fluxo de informação dentro de um computador. Ela muda a pergunta da equipe. "O Pix está isolado?" não se responde. "Além destas cinco pontes, o que mais chega ao Pix?" tem resposta, e a resposta é uma lista.

Jerome Saltzer e Michael Schroeder tinham dado, em 1975, o conselho que combina com isso: reduza ao mínimo o mecanismo **comum** a mais de um usuário, porque tudo o que é compartilhado é um caminho possível entre eles [@saltzer1975, seção I.A.3, "h"]. O monitoramento único do Pix e do STR, da decisão da primeira passada, é exatamente um mecanismo comum.

```svg alt="O ambiente Pix no centro, com cinco setas declaradas: ordens, reforço do STR e publicação entram; avisos e registros saem; uma linha tracejada com interrogação marca o que não está na lista" legenda="Cinco pontes com nome. Isolar é provar que a linha tracejada não existe."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Cinco pontes, e a pergunta da sexta</text><rect x="140" y="44" width="120" height="236" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5" /><text x="200" y="70" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">Pix</text><text x="14" y="90" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">ordens</text><path d="M14 100H126" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M138 100l-10 -6v12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" repeatCount="indefinite" path="M14 100H136"/></circle><text x="14" y="150" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">reforço (STR)</text><path d="M14 160H126" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" /><path d="M138 160l-10 -6v12z" fill="#34d399"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M14 160H136"/></circle><text x="14" y="210" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">publicação</text><path d="M14 220H126" fill="none" stroke="#f472b6" stroke-width="3" stroke-linecap="round" /><path d="M138 220l-10 -6v12z" fill="#f472b6"/><circle class="pulso" r="5" fill="#f472b6"><animateMotion dur="2.6s" repeatCount="indefinite" path="M14 220H136"/></circle><text x="276" y="120" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">avisos</text><path d="M262 130H374" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M386 130l-10 -6v12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" repeatCount="indefinite" path="M262 130H384"/></circle><text x="276" y="190" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">registros</text><path d="M262 200H374" fill="none" stroke="#c084fc" stroke-width="3" stroke-linecap="round" /><path d="M386 200l-10 -6v12z" fill="#c084fc"/><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.6s" repeatCount="indefinite" path="M262 200H384"/></circle><path d="M276 262H372" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-dasharray="7 6"/><text x="324" y="252" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="276" y="286" font-size="15" fill="#fb8b8b" text-anchor="start">e o que mais?</text><text x="200" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">corte as cinco: tem de sobrar silêncio</text></svg>
```

## Quatro camadas aprovadas, três caminhos abertos
A primeira passada trocou "têm nomes diferentes?" por "o que têm em comum?", camada por camada. É um avanço, e ainda deixa passar um erro. [aula:projeto10] mostrou um caso, com rede e papéis. Aqui vai a regra geral.

O programa guarda ligações entre lugares, cada uma em uma camada. As pontes permitidas ficaram de fora: este é o desenho **depois do corte**. Ele procura caminhos de fora até o Pix, primeiro olhando uma camada de cada vez.

```python rodar
from itertools import combinations

# (de, para, camada). A ponte permitida fica fora.
ligacoes = [
    ("cobrança", "servidor de publicação", "rede"),
    ("servidor de publicação", "conta do Pix", "papéis"),
    ("portal", "servidor de cópias", "rede"),
    ("servidor de cópias", "disco do Pix", "cópias"),
    ("suporte", "painel", "papéis"),
    ("painel", "agente no Pix", "monitoramento"),
]
fora = ["cobrança", "portal", "suporte"]
camadas = sorted({c for _, _, c in ligacoes})


def alcanca(inicio, olhadas):
    vistos, fila = {inicio}, [inicio]
    while fila:
        aqui = fila.pop()
        for de, para, camada in ligacoes:
            novo = para not in vistos
            if de == aqui and camada in olhadas and novo:
                vistos.add(para)
                fila.append(para)
    return any("Pix" in lugar for lugar in vistos)


def furos(olhadas):
    return [f for f in fora if alcanca(f, olhadas)]


for c in camadas:
    print(f"só {c:<14}", furos({c}) or "nenhum caminho")
for par in combinations(camadas, 2):
    if furos(set(par)):
        print("juntas:", " + ".join(par), furos(set(par)))
print("todas:", furos(set(camadas)))
```

Uma camada por vez, tudo aprovado. Juntas, três caminhos. A cobrança chega ao servidor de publicação pela **rede**, e ele escreve na conta do Pix pelos **papéis**. Quem examinou a rede viu que a cobrança não alcança o Pix. Quem examinou os papéis viu que a cobrança não tem papel no Pix. Os dois relatórios estão certos.

```svg alt="Na camada de rede, a cobrança chega à publicação e para; na de papéis, a publicação chega ao Pix, e a cobrança não chega nela; nas duas juntas, há um caminho inteiro da cobrança ao Pix" legenda="Cada camada tem um corte em um lugar diferente. Juntas, não sobra corte nenhum."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Dois exames verdes, um caminho aberto</text><text x="14" y="52" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">só a rede</text><rect x="14" y="60" width="96" height="34" rx="10" fill="#17202c" stroke="#475569" stroke-width="2.5" /><text x="62" y="82" font-size="15" fill="#a9b7c6" text-anchor="middle">cobrança</text><rect x="150" y="60" width="96" height="34" rx="10" fill="#17202c" stroke="#475569" stroke-width="2.5" /><text x="198" y="82" font-size="15" fill="#a9b7c6" text-anchor="middle">publicação</text><rect x="290" y="60" width="96" height="34" rx="10" fill="#17202c" stroke="#475569" stroke-width="2.5" /><text x="338" y="82" font-size="15" fill="#a9b7c6" text-anchor="middle">Pix</text><path d="M112 77H138" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M149 77l-10 -6v12z" fill="#6aaeff"/><text x="268" y="83" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">×</text><text x="14" y="122" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">só os papéis</text><rect x="14" y="130" width="96" height="34" rx="10" fill="#17202c" stroke="#475569" stroke-width="2.5" /><text x="62" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">cobrança</text><rect x="150" y="130" width="96" height="34" rx="10" fill="#17202c" stroke="#475569" stroke-width="2.5" /><text x="198" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">publicação</text><rect x="290" y="130" width="96" height="34" rx="10" fill="#17202c" stroke="#475569" stroke-width="2.5" /><text x="338" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">Pix</text><text x="130" y="153" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">×</text><path d="M248 147H278" fill="none" stroke="#f472b6" stroke-width="3" stroke-linecap="round" /><path d="M289 147l-10 -6v12z" fill="#f472b6"/><text x="14" y="204" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">as duas juntas</text><rect x="14" y="212" width="96" height="34" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" /><text x="62" y="234" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">cobrança</text><rect x="150" y="212" width="96" height="34" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" /><text x="198" y="234" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">publicação</text><rect x="290" y="212" width="96" height="34" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" /><text x="338" y="234" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Pix</text><path d="M112 229H138" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M149 229l-10 -6v12z" fill="#6aaeff"/><path d="M248 229H278" fill="none" stroke="#f472b6" stroke-width="3" stroke-linecap="round" /><path d="M289 229l-10 -6v12z" fill="#f472b6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M62 254H338"/></circle><text x="200" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle">o furo mora na peça do meio</text></svg>
```

::: teorema Aprovar cada camada não aprova o conjunto
Seja $E = E_1 \cup \dots \cup E_k$ o conjunto de ligações que sobram depois de retirar as pontes, dividido em $k \ge 2$ camadas. **1.** Se há caminho de fora até dentro usando só ligações de uma camada $E_i$, há caminho em $E$. **2.** O contrário falha: pode não haver caminho em nenhuma $E_i$ sozinha e haver em $E$. **3.** Se, em $E$, todo caminho de fora até dentro foi eliminado, então cada camada também está limpa.
:::

::: demonstracao
**1.** Um caminho em $E_i$ é um caminho em $E$, porque $E_i \subseteq E$. **3.** É a mesma afirmação lida ao contrário: se $E$ não tem caminho, nenhum subconjunto tem. **2.** Um exemplo é suficiente. Tome três lugares, $f$ fora, $m$ no meio e $p$ dentro, com $f \to m$ na camada 1 e $m \to p$ na camada 2. Em $E_1$ não se chega a $p$. Em $E_2$ não se sai de $f$. Em $E$, o caminho $f \to m \to p$ existe.
:::

O item 3 diz qual exame vale por todos: o do conjunto. O item 2 diz onde procurar: nos lugares do **meio**, que não são do Pix nem da cobrança e que as duas equipes chamam de infraestrutura. Servidor de publicação, servidor de cópias, painel de monitoramento, diretório de identidades. São poucos, têm dono distraído, e quase nunca aparecem no desenho que vai à diretoria.

::: limite O que este programa não vê
O programa conhece as ligações que alguém escreveu. Uma ligação esquecida some do modelo sem deixar pista. E ele trata toda ligação como certa, quando algumas exigem um erro ou uma senha roubada. Use-o para achar perguntas, e não para assinar conformidade.
:::

## O cofre obedece a quem fala com ele
A alínea "e" pede que a instituição valide a integridade **fim a fim** antes de assinar [@cmn4893, art. 3º-A, I, "e"]. A alínea "f" tira a chave do alcance de terceiros. Por que as duas, se a chave já está protegida?

Porque uma chave bem guardada assina o que lhe entregam. Mike Bond e Ross Anderson mostraram, em 2001, que cofres de chaves podiam ser vencidos **pela porta da frente**: com comandos válidos, dados em uma ordem que ninguém previu [@bond2001, p. 1 do manuscrito]. Matteo Bortolozzo e colegas testaram 17 dispositivos comerciais em 2010 e conseguiram atacar 9. Os outros 8 ofereciam funções muito restritas [@bortolozzo2010, p. 260]. A lição incômoda é essa última parte: a segurança veio de o cofre saber fazer **pouco**.

O problema aqui nem exige extrair a chave. O programa tem um cofre que assina tudo. Três versões da conferência tentam protegê-lo.

```python rodar
import hashlib


def resumo(ordem):
    texto = f"{ordem['para']}|{ordem['valor']}"
    return hashlib.sha256(texto.encode()).hexdigest()[:8]


confirmado = {"para": "ana", "valor": 150}
guardado = resumo(confirmado)


def cofre(ordem):  # assina tudo o que lhe entregam
    return f"assinado {ordem['para']} {ordem['valor']}"


def confere_e_depois_busca(fila):
    if resumo(fila[0]) != guardado:
        return "recusado"
    fila[0] = {"para": "ana", "valor": 1500}  # troca aqui
    return cofre(fila[0])


def confere_o_que_assina(fila):
    ordem = dict(fila[0])  # uma cópia, usada até o fim
    fila[0] = {"para": "ana", "valor": 1500}  # mesma troca
    if resumo(ordem) != guardado:
        return "recusado"
    return cofre(ordem)


def confere_com_a_propria_mensagem(fila):
    ordem = {"para": "ana", "valor": 1500}  # veio trocada
    via = resumo(ordem)  # a via saiu do mesmo lugar
    return cofre(ordem) if resumo(ordem) == via else "recusado"


for f in (confere_e_depois_busca, confere_o_que_assina, confere_com_a_propria_mensagem):
    print(f"{f.__name__:<31}", f([dict(confirmado)]))
```

A primeira confere e depois **busca de novo** a ordem na fila. Entre as duas leituras, alguém trocou o valor. A conferência aconteceu, está no registro, e a assinatura saiu para outra coisa. A segunda tira uma cópia, confere a cópia e assina **a mesma cópia**. A terceira conferiu com cuidado uma mensagem com ela própria.

::: teorema Uma via que nasce no lugar errado aprova tudo
Se a via de comparação é calculada a partir da mensagem que chegou, e não da ordem que a pessoa confirmou, a conferência aceita qualquer mensagem.
:::

::: demonstracao
Seja $h$ o resumo e $m$ a mensagem que chegou, alterada ou não. A via é $v = h(m)$. A conferência aceita quando $h(m) = v$, o que é $h(m) = h(m)$, sempre verdadeiro.
:::

Parece bobo, escrito assim. Em produção, a frase é "o serviço de assinatura recalcula o resumo e compara com o resumo que veio **junto** da mensagem". Quem mudou a mensagem mudou os dois. "Fim a fim" quer dizer que uma das pontas é a pessoa que confirmou, ou o primeiro sistema em que ela confiou. Guarde duas regras: a via vem por um caminho que quem altera a mensagem não controla, e o que se confere são **os mesmos bytes** que se assinam. No Pix, a assinatura cobre o cabeçalho, o documento e os dados do certificado [@manseg2, p. 15-16]. Conferir um campo que não entra na assinatura não protege nada.

## O piso transforma "quanto tempo" em "quanto dinheiro"
Suponha que tudo falhou: alguém manda ordens válidas em nome do banco. [aula:pixreal] apresentou o piso de saldo com bloqueio automático. Ele é **opção** do participante: configurar o limite mínimo está entre os deveres de quem liga direto, e ativar ou desativar o bloqueio é escolha registrada [@bcb195, regulamento, art. 18, VII, "c" e "d", e art. 26-A]. É um bom lugar para aplicar as etiquetas com uma conta.

```python rodar
def noite(saldo, piso, por_minuto, reacao, aporte=0, a_cada=0):
    """Milhares. Devolve quanto saiu até alguém agir."""
    saiu = 0
    for minuto in range(1, reacao + 1):
        if a_cada and minuto % a_cada == 0:
            saldo += aporte
        if saldo - por_minuto < piso:
            return saiu, f"bloqueio no minuto {minuto}"
        saldo -= por_minuto
        saiu += por_minuto
    return saiu, "alguém agiu"


casos = {
    "sem piso, 90 min": (20_000, 0, 200, 90),
    "sem piso, 180 min": (20_000, 0, 200, 180),
    "piso de 12 mi, 180 min": (20_000, 12_000, 200, 180),
    "piso e aporte automático": (20_000, 12_000, 200, 180, 5_000, 20),
}
for nome, dados in casos.items():
    saiu, fim = noite(*dados)
    print(f"{nome:<25} saíram {saiu:>6} | {fim}")
```

Os números são inventados: uma tarde de dia útil, 20 milhões na conta, 200 mil por minuto saindo. Sem piso, a perda depende de quanto tempo alguém demora para notar. Com piso de 12 milhões, ela para em 8, com a equipe olhando ou não. A última linha é a que surpreende. O piso continua lá, e a saída foi de 36 milhões.

::: teorema O piso limita a perda ao que se pôs acima dele
Seja $S$ o saldo no começo, $L$ o piso e $A$ a soma de tudo o que entrou na conta no período. Se toda ordem que levaria o saldo abaixo de $L$ é rejeitada, o total que saiu é, no máximo, $S + A - L$.
:::

::: demonstracao
Depois de cada ordem aceita, o saldo é pelo menos $L$. O saldo final é $S + A$ menos o que saiu. Então $S + A - \text{saiu} \ge L$, e $\text{saiu} \le S + A - L$.
:::

O termo $A$ é o buraco. O reforço automático existe por uma boa razão: ninguém quer o Pix do banco parado por falta de saldo. O regulamento prevê que o dinheiro venha do STR [@bcb195, regulamento, art. 44, I], e o bloqueio da conta **não** impede esses reforços [@bcb195, regulamento, art. 18, § 5º, II]. Se um robô cobre o saldo sempre que ele cai, o piso protege um balde com a torneira aberta.

O relógio muda a conta. O STR funciona em dias úteis, das 6h30 às 18h30, com uma janela extra para esses reforços que vai, em regra, até as 19h [@bcb105, regulamento, art. 17 e 18]. De noite e no fim de semana, a torneira do STR fecha sozinha, e $A$ encolhe. Em compensação, alguém precisa **encher antes**, e na sexta à tarde o $S$ do teorema é o maior da semana. O piso de sexta não deveria ser o de terça.

```svg alt="Dois baldes com o mesmo piso de 12; do primeiro saem 8 e a saída para; o segundo tem uma torneira aberta em cima e dele saem 36" legenda="O piso é o mesmo. O que muda é a torneira. Valores em milhões, inventados."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">O mesmo piso, duas perdas</text><path d="M30 78L44 230H156L170 78" fill="#17202c" stroke="#a9b7c6" stroke-width="3" stroke-linejoin="round"/><path d="M37 160L44 228H156L163 160Z" fill="#1f3b63"/><path d="M34 160H166" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-dasharray="7 5"/><text x="100" y="200" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">piso 12</text><text x="100" y="62" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">sem reforço</text><path d="M164 142H188" fill="none" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round" /><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="1.8s" repeatCount="indefinite" path="M164 142H188V210"/></circle><path d="M230 78L244 230H356L370 78" fill="#17202c" stroke="#a9b7c6" stroke-width="3" stroke-linejoin="round"/><path d="M237 160L244 228H356L363 160Z" fill="#1f3b63"/><path d="M234 160H366" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-dasharray="7 5"/><text x="300" y="200" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">piso 12</text><text x="286" y="62" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">reforço ligado</text><path d="M364 142H388" fill="none" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round" /><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="1.8s" repeatCount="indefinite" path="M364 142H388V210"/></circle><text x="100" y="130" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">8</text><path d="M392 48H356V76" fill="none" stroke="#34d399" stroke-width="5" stroke-linecap="round" /><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="1.8s" repeatCount="indefinite" path="M392 48H356V146"/></circle><text x="300" y="130" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">36</text><text x="100" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">para sozinho</text><text x="300" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">só para se alguém agir</text><text x="200" y="280" font-size="15" fill="#a9b7c6" text-anchor="middle">saída máxima: saldo + entradas − piso</text></svg>
```

Repare no que aconteceu com o isolamento. A ponte entre STR e Pix é necessária, declarada e legítima. E é ela que decide o tamanho da perda. **Isolar bem não é ter poucas pontes; é saber o que cada uma pode custar.** A ponte de reforço precisa de um limite próprio, por hora e por noite, e de alguém que confirme acima dele.

::: limite O que a conta supõe
Uma saída constante, um só atacante e nenhum recebimento no período. Pix que entra também aumenta $A$, sem ninguém pedir. O teorema continua valendo, e o limite fica mais folgado do que a conta sugere.
:::

## Quanto custa uma etiqueta trocada
Existem dois erros, e eles não têm o mesmo tamanho nem fazem o mesmo barulho.

| Erro | O que acontece | Quando aparece | Quem percebe |
|---|---|---|---|
| Exigência marcada como escolha | Alguém a corta, de boa-fé | No exame do supervisor, ou no incidente | Todos, tarde |
| Escolha marcada como exigência | A casa paga por ela sem rever | Quase nunca | Ninguém |

O primeiro erro assusta, e por isso a tentação é marcar tudo como exigência, "por segurança". A conta do segundo é silenciosa. Suponha, com números inventados, que uma casa acrescente 6 controles por ano ao ambiente de pagamentos, cada um com 40 horas anuais de trabalho, e não retire nenhum. Em dez anos são 60 controles e 2.400 horas por ano, mais do que uma pessoa inteira. Se, a cada ano, a revisão retira ou troca 15% do que existe, o estoque para de crescer perto de $6 / 0{,}15 = 40$.

A segunda conta é a de um tanque: entra um número fixo, sai uma fração do que há. O nível se acomoda onde os dois se igualam. **O que decide o tamanho da lista não é quantos controles entram, e sim se existe um dia para sair.** Em um dos projetos que estudou, a equipe de Rae estimou o tempo gasto com atividades de segurança desnecessárias em 3% do custo total da obra [@rae2018, p. 27]. É uma estimativa, de um projeto só.

Há um terceiro custo, que nenhuma planilha mostra. Quando tudo é obrigatório, a palavra perde a força justo para o que é.

# linhas
## Seis alíneas, e a palavra que cada uma esconde
A primeira passada comentou cinco linhas da folha. Aqui, o inciso I do artigo 3º-A inteiro, com a palavra que mais rende discussão em cada alínea [@cmn4893, art. 3º-A, I].

| Alínea | Palavra | O que ela diz | O que ela deixa em aberto |
|---|---|---|---|
| a | acesso **administrativo** | O segundo fator é para quem administra, de qualquer lugar, inclusive de dentro do prédio | Contas de programa administram? |
| b, c | **demais sistemas da instituição** | A separação é da casa contra a casa | A partir de que ponto um sistema é "outro"? |
| b, c | **instância** dedicada **e apartada** | Dois adjetivos: não é só exclusiva, é separada | Máquina, conta, agrupamento? |
| d | **monitoramento do uso** | Não é só guardar a credencial: é ver quando ela foi usada | Com que frequência alguém olha? |
| e | **fim a fim**, **antes** | Da origem até a assinatura, e não depois dela | Onde é a origem? |
| f | **vedação do acesso** | Nem emergência, nem suporte, nem madrugada | Quem administra o cofre é prestador? |

Compare a alínea "b" com a frase quase gêmea da norma dos provedores. Lá, a instância dedicada é pedida nos casos de "nuvem **pública**" [@bcb498, art. 17, IX]. Aqui, nos casos de "serviços de computação em nuvem **contratados**". A segunda é mais larga: uma nuvem privada, operada por outra empresa, também é contratada. Quem leu primeiro a regra do provedor pode ter levado a palavra errada para casa. A comparação é nossa; o alcance de cada termo é do jurídico.

O voto que justificou a mudança ajuda a ler a intenção. A regra dos provedores, de setembro de 2025, tinha criado uma diferença: quem se ligava por meio deles ficou sujeito a exigências maiores do que quem se ligava sozinho. A mudança de dezembro quis **igualar** os dois [@votocmn88, p. 3 do arquivo]. Dá para entender por que os textos são tão parecidos, e por que a diferença de uma palavra merece atenção.

## Físico, lógico, e o que o papel do provedor consegue provar
"Isolamento físico e lógico" pede as duas coisas. A parte lógica se examina com a sua própria configuração. A parte física, na nuvem, você **não vê**. Só pode pedir, comprar e guardar a declaração.

| Peça | Pergunta física | O que consegue responder |
|---|---|---|
| Processador e memória | Que outros sistemas da casa rodam nesta máquina? | Tipo de contratação, conta dona da máquina, declaração do provedor |
| Disco em rede | O volume divide equipamento? | Documentação do serviço; na Amazon, o texto avisa que divide [@awsdedicada] |
| Rede | O tráfego passa por equipamento comum? | Contrato do circuito, desenho da ligação |
| Cofre | O dispositivo é exclusivo? | Modalidade contratada e certificado do equipamento |
| Cópias | Onde dorme a cópia do Pix? | Conta e chave da cópia, e quem pode apagar |

Não encontramos, nos textos lidos, uma definição oficial de "isolamento físico" em nuvem. O artigo dá uma pista: nesse caso, pede manter instância dedicada e apartada. Uma leitura diz que essa é a forma aceita ali. Outra, mais dura, cobra exclusividade também do disco. A ficha registra as duas, o que cada uma custa e quem escolheu.

## O manual de redes também tem exigências, e um alerta
O Manual de Redes, versão 9.4, de agosto de 2026, traz quatro frases que mexem no desenho.

**Em hipótese alguma** o segmento da rede do sistema financeiro se liga à rede interna sem um firewall com controle de estado, que permita segregar e controlar o tráfego [@redes94, p. 33]. É exigência, com o verbo mais forte do documento.

O participante que usa um provedor precisa de **acessos redundantes e independentes** até ele [@redes94, p. 11]. Exigência também, e quase sempre esquecida por quem acha que redundância é problema do provedor.

Os centros de processamento distantes, por outro lado, são **recomendados** [@redes94, p. 33]. O mesmo parágrafo recomenda que, se o caminho da mensagem depende de provedores, eles sejam distintos e não dividam peças entre si.

E a conexão **híbrida** permite levar o Pix por um provedor e as mensagens dos domínios SPB por ligação direta, ou o contrário, porque esses tráfegos podem ser segregados [@redes94, p. 20]. Para quem procura isolamento, é uma opção de desenho escondida em um manual de telecomunicações.

O alerta é este: quem causar prejuízo à rede ou a usar em desacordo com o manual pode ser suspenso, se necessário **sem aviso prévio** [@redes94, p. 11]. Um manual técnico com esse parágrafo não é um folheto.

## Os sete itens da seção 1.1, com a armadilha de cada um
A lista de novembro cabe em uma página e muda muito trabalho. A coluna do meio traz o miolo da exigência, em paráfrase [@manseg2, p. 10-11]. A da direita é nossa.

| Item | O que pede | Onde a leitura apressada tropeça |
|---|---|---|
| a | Homologação e produção sem servidor, máquina, contêiner ou rede em comum; credenciais, certificados e domínios próprios | O verbo é vedar, sem "quando possível". O dado de produção copiado para teste não aparece na frase, e continua sendo um problema |
| b | Confiança zero, privilégio mínimo, funções separadas, várias aprovações, revisão **trimestral** de **todos** os acessos | Muita casa revisa só os privilegiados, uma vez por ano |
| c | Cofre **ou** solução equivalente: protege a chave, resiste à extração e separa quem administra | São três propriedades. "Está cifrada em um arquivo" cumpre talvez uma |
| d | Vigilância 24 por 7 **ou** serviço equivalente, mais plano de resposta | Contratar o serviço é permitido; não ter quem atenda a ligação dele anula a compra |
| e | Papéis definidos, avaliação de riscos, vulnerabilidades, testes de invasão e simulações **semestrais** | A resolução fala em teste ao menos **anual** [@cmn4893, art. 22-A, I]. A que ritmo o "semestralmente" se aplica, à lista ou só ao fim dela? |
| f | Risco de fornecedores e terceirizados, com cláusulas de segurança | Contrato antigo também é contrato |
| g | Campanhas sobre golpes por mensagem e manipulação | A palestra anual some na semana seguinte |

O item "e" merece uma pausa. O advérbio vem depois de uma enumeração: avaliações, gestão de vulnerabilidades, testes de penetração e simulações. Ele pode qualificar a lista inteira, os dois últimos ou só as simulações. É a mesma dúvida gramatical que [aula:norma] ensina a desmontar. A escolha robusta, que atende a todas as leituras, é fazer teste e simulação a cada seis meses. Se for cara demais, a dúvida vai para a conformidade com o preço ao lado.

E note a combinação dos prazos. A chave precisa de cofre em março; separar homologação e produção, inclusive em **certificados**, em fevereiro. Quem gerar certificado novo em janeiro, guardá-lo em arquivo e mudar para o cofre em março vai trocar tudo duas vezes. As datas são do regulador. A ordem é da arquitetura.

## Uma frase do manual de segurança que ninguém etiqueta
Ao explicar por que os certificados não são verificados a cada mensagem, o volume II afirma que os sistemas do Pix de participantes, provedores e Banco Central estão ligados **apenas** à rede do sistema financeiro e não têm conexão com a internet [@manseg2, p. 37].

Isso é uma exigência? A frase não diz "devem". Ela descreve, e constrói em cima da descrição um motivo técnico. É uma **premissa**: se não for verdadeira na sua casa, um raciocínio do regulador deixa de valer para você. Um ambiente Pix na nuvem que baixa atualizações da internet, ou usa um serviço de cofre por endereço público, contraria a premissa sem descumprir um "deve".

O que fazer com uma premissa: escrevê-la na folha, dizer se é verdadeira e, se não for, levar à segurança antes que alguém de fora leve. É mais honesto do que forçá-la em uma das cinco etiquetas.

## A ponte tem ficha própria
Se isolar é declarar pontes, cada ponte merece uma linha. A do Banco Cais ficou assim.

::: exemplo As cinco pontes do ambiente Pix
| Ponte | O que atravessa | Sentido | O pior que ela permite | Quem fecha |
|---|---|---|---|---|
| Ordens dos canais | Ordem confirmada, com a via | entra | Ordem falsa com via verdadeira | Plantão do Pix |
| Avisos ao livro contábil | Pagamento liquidado | sai | Crédito sem liquidação | Contabilidade |
| Reforço vindo do STR | Dinheiro | entra | Encher um balde furado | Tesouraria, com duas pessoas |
| Registros | Eventos, sem dado sensível | sai | Vazar quem pagou quem | Segurança |
| Publicação | Programa novo | entra | Tudo | Duas pessoas, fora do time que escreveu |

**O teste do corte.** Fechar as cinco em homologação e tentar chegar de fora, por rede, papéis, cópias e monitoramento. Resultado esperado: nada. Última vez: 11 de dezembro de 2026. Achado: um agente de monitoramento que aceitava comando.
:::

A coluna que dá trabalho é a quarta. Ela obriga a escrever a frase desagradável. Na linha da publicação, "tudo" é a resposta certa: quem coloca programa no ambiente pode fazer qualquer coisa que o programa pode. Por isso o manual pede várias aprovações para mudanças [@manseg2, p. 10], e por isso essa ponte tem mais gente que as outras.

Norm Hardy contou, em 1988, a história que explica o risco das pontes de serviço. Um compilador tinha autorização para escrever em uma pasta do sistema, por um bom motivo. Alguém pediu que ele gravasse o resultado com o nome do arquivo de **cobrança**, que ficava na mesma pasta. O compilador obedeceu, com a autoridade dele, ao pedido de quem não tinha nenhuma [@hardy1988, p. 36-38]. Ele chamou isso de ajudante confuso. O servidor de publicação, o robô de reforço e o agente de monitoramento são candidatos ao papel. A pergunta a fazer a cada um: **quando age, usa a autoridade de quem pediu ou a própria?**

## Um guarda na ponte precisa ser burro de propósito
Rushby usa um exemplo que serve inteiro. Um aparelho cifra o que sai de um computador para a rede. Parte dos dados precisa contornar a cifra, como o endereço de destino. Esse desvio é um risco: um programa grande e complicado do lado de dentro poderia mandar o segredo por ali. Ele não tenta provar que o programa grande é honesto. Põe no desvio um **censor** pequeno, que só deixa passar o que tem a forma de um cabeçalho legítimo [@rushby1981, p. 8 da reimpressão].

Para o Pix, a ideia vira três regras de ponte. **Formato fechado**: campos conhecidos, tamanhos máximos, nada de texto livre. **Ritmo máximo**: tantas mensagens por minuto, e a ponte para acima disso. **Sentido único**: a resposta, se existir, é outra ponte, com outra linha na folha.

O guarda é útil porque cabe na cabeça de uma pessoa. Se a regra da ponte precisa de trinta exceções, ela virou outro sistema, com os próprios defeitos. Hardy fez a mesma queixa das permissões do sistema dele: na última vez que escreveu a regra para um programa abrir um arquivo, precisou de quatorze "e" e "ou" [@hardy1988, p. 36-38].

## Uma etiqueta também tem validade
Veja a linha do cofre ao longo de um ano. Ela mudou sem que ninguém no banco tocasse no desenho.

```svg alt="Linha do tempo do cofre de chaves para o Pix: recomendação até 9 de novembro de 2026, exigência com data até 8 de março de 2027 e exigência depois; a leitura desta aula cai no trecho do meio" legenda="O desenho não mudou. A etiqueta mudou duas vezes."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">O mesmo cofre, três etiquetas</text><rect x="14" y="60" width="116" height="54" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="72" y="92" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">recomendado</text><rect x="134" y="60" width="116" height="54" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="192" y="92" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">com data</text><rect x="254" y="60" width="128" height="54" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="318" y="92" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">exigido</text><path d="M14 134H386" fill="none" stroke="#475569" stroke-width="3" stroke-linecap="round" /><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M14 134H386"/></circle><path d="M132 120V148" fill="none" stroke="#e6edf3" stroke-width="2" stroke-linecap="round" /><text x="132" y="168" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">9/11/2026</text><text x="132" y="188" font-size="15" fill="#a9b7c6" text-anchor="middle">versão 6.01</text><path d="M252 120V148" fill="none" stroke="#e6edf3" stroke-width="2" stroke-linecap="round" /><text x="252" y="168" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">8/3/2027</text><text x="252" y="188" font-size="15" fill="#a9b7c6" text-anchor="middle">prazo</text><path d="M170 204V222" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" /><path d="M170 203l-6 10h12z" fill="#34d399"/><text x="170" y="242" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">esta leitura, 30/12</text><text x="200" y="266" font-size="15" fill="#a9b7c6" text-anchor="middle">etiqueta sem data envelhece calada</text></svg>
```

Até 8 de novembro de 2026, "cofre para o Pix" era recomendação do volume I, que se aplica também ao Pix, somada ao dever de zelar pela guarda da chave. Em 9 de novembro nasceu a exigência com data. Em 8 de março de 2027 a etiqueta muda outra vez. Quem fez a folha em outubro e não marcou a data da leitura tem, em dezembro, uma folha errada com cara de certa.

A rotina que segura isso cabe em uma linha: em cada atualização do manual, alguém lê o **histórico de revisão** e o documento de requisitos técnicos que a acompanha, e refaz as etiquetas afetadas. O da versão 6.01 tem sete páginas, e a lista de alterações ocupa meia [@drt601, p. 6]. Como fazer isso virar rotina, com fila e dono, está em [aula:regranova].

Um detalhe para quem confere fontes: a capa do volume I diz versão 6.01, e o cabeçalho das páginas internas ainda diz 6.00 [@manseg1, p. 1-2]. Anote a data da capa e o endereço do arquivo. Documento oficial também tem erro de rodapé.

## A chave também tem relógio
Certificado é a parte do ambiente que vence sozinha. Quatro regras do volume II montam o calendário.

- O certificado é desativado, pelo Banco Central, **24 horas antes** da data em que expira [@manseg2, p. 37].
- Depois de receber um novo, o Banco Central tem **7 dias** para ativá-lo [@manseg2, p. 34].
- Pode haver mais de um ativo ao mesmo tempo, até para a mesma finalidade [@manseg2, p. 36].
- O histórico guarda certificados e chaves **públicas**; guardar chave privada para esse fim é vedado [@manseg2, p. 41].

Junte as duas primeiras. Um certificado que expira às 12h do dia 20 deixa de funcionar às 12h do dia 19. Para o novo estar ativo com certeza, ele precisa chegar até o dia 12, também às 12h. A sua folga real termina **oito** dias antes da data impressa. E o envio é melhor em dia útil, porque o apoio só existe em horário comercial [@manseg2, p. 34].

A terceira regra é um presente e uma armadilha. Ela permite trocar sem parar: o novo entra, os dois convivem, o velho sai. E permite esquecer o último passo. Foi o velho que ficou no caso brasileiro de 2026. A tarefa de troca só termina com o antigo **desativado**, e com alguém tentando usá-lo e sendo recusado.

# quebre
## Dhaka, 2016: as mensagens eram verdadeiras
O caso mais bem documentado que lemos sobre este assunto não é brasileiro nem trata de Pix. Em fevereiro de 2016, saíram 81 milhões de dólares da conta que o banco central de Bangladesh mantinha em Nova York. A fonte aqui é a denúncia apresentada à Justiça dos Estados Unidos, com a declaração juramentada de um agente. É a versão de quem acusa, e não uma sentença [@doj2018, p. 57].

O mecanismo, segundo ela, cabe em quatro passos.

1. Mensagens com armadilha foram enviadas a funcionários. Alguém abriu.
2. Durante quase um ano houve movimento **dentro** da rede do banco, de um computador a outro.
3. Em 29 de janeiro de 2016, um desses movimentos chegou ao sistema que conversava com a rede internacional de mensagens [@doj2018, p. 63-64].
4. De lá saíram mensagens **autenticadas**, feitas nos computadores do banco, que o banco não tinha autorizado [@doj2018, p. 54].

Leia de novo o passo 4 com a alínea "e" ao lado. A assinatura funcionou. A rede funcionou. O que faltou foi alguém perguntar, antes de assinar: esta ordem nasceu de um pedido de verdade?

Há mais um detalhe que vale para o desenho. O programa usado no ataque também **apagava** do banco de dados local as mensagens fraudulentas, para que a conferência do dia seguinte não achasse nada [@doj2018, p. 75]. O registro morava no lugar invadido. É a mesma falha da terceira função do programa anterior: a via estava ao alcance de quem mexeu na mensagem.

## Vietnã: quando a ponte é de um fornecedor
A mesma denúncia conta outro caso, com menos fama. A ligação de um banco vietnamita à rede de mensagens era administrada por uma **empresa contratada**. Cada mensagem virava um documento em PDF, guardado no servidor dela. O pessoal do banco entrava à distância e lia os documentos.

O ataque foi feito sob medida para esse jeito de trabalhar. Quando alguém do banco abria um PDF que mostraria a fraude, um programa no lugar do leitor **alterava o documento** antes de exibi-lo [@doj2018, p. 76]. A pessoa conferiu, com os próprios olhos, um papel limpo.

```svg alt="O que saiu, com fraude, passa pela tela do fornecedor e chega à pessoa como documento limpo; por baixo, um caminho próprio leva os dados brutos até a conciliação" legenda="Em cima, a pessoa confere o que o fornecedor mostra. Embaixo, o que o próprio banco guardou."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Conferir em espelho alheio</text><rect x="14" y="60" width="110" height="60" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" /><text x="69" y="86" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">o que saiu</text><text x="69" y="108" font-size="15" fill="#fb8b8b" text-anchor="middle">com fraude</text><rect x="150" y="50" width="100" height="80" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="7 5"/><text x="200" y="84" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">tela</text><text x="200" y="106" font-size="15" fill="#a9b7c6" text-anchor="middle">de terceiro</text><rect x="276" y="60" width="110" height="60" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5" /><text x="331" y="86" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">o que se vê</text><text x="331" y="108" font-size="15" fill="#34d399" text-anchor="middle">tudo limpo</text><path d="M126 90H138" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" /><path d="M149 90l-10 -6v12z" fill="#fb8b8b"/><path d="M252 90H264" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" /><path d="M275 90l-10 -6v12z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M126 90H274"/></circle><rect x="14" y="176" width="110" height="50" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" /><text x="69" y="206" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">dado bruto</text><path d="M69 122V164" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M69 175l-6 -10h12z" fill="#6aaeff"/><rect x="276" y="176" width="110" height="50" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" /><text x="331" y="206" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">conciliação</text><path d="M126 201H264" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M275 201l-10 -6v12z" fill="#6aaeff"/><text x="200" y="192" font-size="15" fill="#6aaeff" text-anchor="middle">caminho próprio</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" repeatCount="indefinite" path="M126 201H274"/></circle><text x="200" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">a conferência precisa de outra origem</text></svg>
```

Ninguém no banco foi descuidado naquele gesto. A conferência existia, era feita e olhava para um espelho segurado por outra casa. Transporte para hoje: se o provedor que liga você à rede também fornece a **tela** em que você confere o que saiu, a sua conferência é dele. A regra dos provedores pede que as trilhas de auditoria fiquem acessíveis à instituição contratante, para conciliação ou gestão de riscos [@bcb498, art. 17, § 2º, IV]. Peça os dados brutos, e concilie com o seu livro, no seu sistema.

## Brasil, 2026: a chave que ninguém desligou
O Relatório de Estabilidade Financeira de outubro de 2026 descreve, sem nomes, um dos principais eventos do ano. Alguém entrou no ambiente de um fornecedor e obteve **chaves privadas** ligadas a um certificado digital de uma instituição cliente. O certificado não tinha sido desativado depois de uma mudança na forma de conexão, e continuava válido. Com ele saíram mensagens fraudulentas com aparência legítima [@ref2026, p. 85].

Passe a folha de etiquetas por cima. A alínea "f" já valia, com prazo de adaptação até 1º de março de 2026 [@cmn5274, art. 2º]; o relatório não diz a data do evento, e por isso não dizemos que ela foi descumprida. O desenho **novo** da instituição podia estar perfeito. O que abriu a porta foi o desenho antigo, que ninguém mais olhava.

Isolamento é uma propriedade do que **existe**, e não do que está no diagrama atual. A lista de pontes precisa incluir as mortas: certificados de antes da migração, contas do fornecedor anterior, cópias feitas para um teste. O levantamento do mesmo relatório, com 1.365 instituições, ajuda a ver o tamanho disso: 47% declararam ter procedimentos específicos para **encerrar** a relação com um prestador [@ref2026, p. 86]. São respostas que as próprias instituições deram, e o relatório avisa que não medem se o controle funciona. [aula:cmn4893] trata desse fim de contrato por inteiro.

::: limite Três casos, nenhum placar
Casos conhecidos são os que alguém descobriu e contou. Eles mostram caminhos possíveis, e não a frequência de cada um. Não encontramos, nesta busca, estudo que medisse quanto a separação de ambientes reduz a chance ou o tamanho de uma fraude em pagamentos. A norma pede isolamento por um bom argumento, e não por um número.
:::

## O dono do meio
O segundo item do teorema diz que o furo costuma morar no meio, em uma peça que não é de nenhum dos dois lados. Isso tem consequência política.

No Banco Cais, o servidor de publicação é da plataforma, área de Quirino. Serve a quarenta equipes. O teste do corte achou por ali um caminho da cobrança até o Pix. A dona do Pix, Teodora, quer um servidor só para ela. A cobrança não quer mudar nada: para ela, funciona. Quirino não quer manter dois.

Cada posição é defensável. Quirino mede custo por equipe, e um segundo servidor piora o número dele para melhorar o dela. A cobrança não criou o risco e perderia uma semana. Teodora responde pela exigência e não manda em nenhuma das peças que a furam.

A conversa emperra enquanto a pergunta é "quem está errado?". Anda quando vira "quem recebe a proteção paga por ela, e quem opera a peça decide como". Foi o acordo: um servidor separado para o Pix, no orçamento de Teodora, operado pela equipe de Quirino, com duas pessoas do Pix aprovando cada publicação. O preço ficou à vista. O número de Quirino passou a ser medido **sem** esse servidor, porque ninguém coopera com o que o pune.

Uma parte não coube no acordo. O caminho ficou aberto por onze dias, entre o achado e o servidor novo. Quem aceita um risco desses não é nenhuma das três pessoas: é quem responde pelo ambiente perante o regulador, por escrito, com data de fim. [aula:apetite] trata dessa assinatura. Arquitetura que "deixa anotado" e segue em frente aceitou o risco em nome de outra pessoa.

## "O Banco Central não deixa"
Em junho de 2026, Pilar levou um pedido ao comitê de investimentos do Banco Cais. Queria uma equipe de vigilância, dia e noite, **só** para o ambiente Pix. Custo: 1,1 milhão por ano, número inventado. Em 2024 ela tinha explicado o risco com cuidado, em doze páginas. Negado. Em 2025, com uma simulação. Adiado. Em 2026 ela disse uma frase: "o Banco Central exige plantão 24 horas dedicado ao Pix". Aprovado em quatro minutos.

Em dezembro, a arquiteta principal, Noêmia, prepara a folha de etiquetas para a reunião de quinta. O diretor de operações, Heitor, precisa cortar custos e pediu a folha para saber no que pode mexer. Noêmia chega à linha do plantão e procura o endereço.

Em junho, **não achou**. O regulamento do SPI já pedia gerir a conta de liquidação todos os dias, a qualquer hora, e notar movimentações atípicas em tempo real [@bcb195, regulamento, art. 18, III]. É perto, e é outra coisa. Um centro de vigilância de segurança só aparece em 9 de novembro: 24 horas por dia, sete dias por semana, "ou serviço equivalente", até 8 de março de 2027 [@manseg2, p. 10-11]. E a palavra **dedicado** não está lá.

A frase de Pilar não tinha apoio quando foi dita. Hoje tem apoio pela metade. E a decisão que ela conseguiu talvez seja boa.

Repare em quem é Pilar. É a mesma pessoa que, na primeira passada, perguntou a Rafael em qual alínea estava o vídeo. Quem cobra origem dos outros também escorrega quando está cansada de perder.

### O que cada pessoa protege
**Pilar** protege o ambiente que tira o sono dela, e um aprendizado real: neste comitê, argumento perde e ordem ganha. Ela não inventou a frase para ter poder. Inventou porque, da outra vez, ninguém leu as doze páginas.

**Heitor** responde por um corte de verdade. Se descobrir que uma "exigência" era vontade, vai perguntar quantas outras são. É uma pergunta justa, e pode derrubar junto o que é exigência mesmo.

**Adélia**, da conformidade, tem um problema próprio. O nome do Banco Central foi usado em um comitê, ela estava na sala e não disse nada. Achou estranho e deixou passar.

**Noêmia** depende das três pessoas. A folha é dela, com o nome dela.

### Três saídas, e o preço de cada uma
**Escrever a verdade de hoje e calar a de junho.** "Exigência com data, manual, item d." Nenhuma palavra falsa. O corte não encosta no plantão. O preço: Heitor vai decidir achando que "dedicado" é obrigatório, porque ninguém o avisou do contrário. E Noêmia passa a saber que a folha dela esconde coisas quando convém.

**Corrigir na reunião.** A folha sai limpa. O preço cai todo sobre Pilar, em público, e sobre a próxima exigência verdadeira que ela trouxer. Quem viu a cena aprende a não mostrar a Noêmia nada em que tenha dúvida.

**Procurar Pilar antes.** Foi o que Noêmia fez, na terça, em uma sala pequena. "Achei o texto de novembro. Ele pede vigilância 24 por 7 ou equivalente. Não achei nada que valesse em junho, nem a palavra dedicado. A folha vai com isso escrito. Prefiro que na quinta seja você a dizer."

Pilar ficou em silêncio e depois disse: "Se eu falar isso, ele corta." Noêmia não prometeu o contrário. Ofereceu duas coisas que estavam na mão dela: pôr na folha uma linha separada para a parte dedicada, com o motivo de Pilar escrito por inteiro, e apresentar as duas linhas ela mesma, logo depois da correção.

Na quinta, Pilar disse: "Em junho eu afirmei que o Banco Central exigia plantão dedicado. Não exigia. Desde novembro ele exige a vigilância, sem exigir que seja só do Pix. O dedicado é proposta minha, e o motivo está na linha nove." Adélia completou: "Eu estava na sala em junho e deveria ter perguntado."

Heitor fez a pergunta que todos temiam. "O que mais aqui é de vocês, e não do regulador?" A reunião durou duas horas. As seis exigências passaram sem corte. O plantão dedicado perdeu metade da verba e virou um serviço compartilhado, com critérios de alarme próprios para o Pix. Pilar saiu com menos do que tinha em maio, e não fingiu que estava tudo bem.

O preço da melhor saída foi esse: menos dinheiro para um controle que pode fazer falta. O que o banco ganhou não aparece naquele dia. Três semanas depois, ela pediu a verba do cofre de chaves e disse: "Este é exigência, item c, 8 de março." Ninguém discutiu.

### O que a pesquisa ajuda a ver
Lauren Edelman, Steven Abraham e Howard Erlanger compararam, nos Estados Unidos, o risco real de uma tese trabalhista com o risco descrito em revistas de recursos humanos e de direito. Encontraram uma diferença marcante: as profissões que explicavam a ameaça a descreviam **maior** do que ela era [@edelman1992]. Quem traduz a lei para a empresa ajuda a decidir o tamanho do medo.

Kenneth Abbott, David Levi-Faur e Duncan Snidal dão nome ao lugar. Entre quem faz a regra e quem a cumpre existe quase sempre um **intermediário**, que interpreta, facilita e vigia, e que também pode ser capturado [@abbott2017]. Pilar, Adélia e Noêmia são intermediárias. O poder delas vem de uma assimetria: leram, e os outros não.

Garry Gray e Susan Silbey, em estudo de campo com práticas de segurança em várias organizações, viram que o mesmo regulador aparece como aliado, ameaça ou obstáculo, conforme a posição, a autonomia e o conhecimento de quem fala [@gray2014]. No Banco Cais ele foi as três coisas na mesma semana. Dos três trabalhos lemos o resumo; nenhum estudou bancos brasileiros, e a ligação com a cena é nossa.

A teoria corrige uma leitura apressada da história, a de que Pilar mentiu e foi pega. O comportamento dela **respondia** a alguma coisa.

::: debate Um degrau acima
**Como principal**, Noêmia entende que a folha de etiquetas é uma ferramenta de poder, e que ela a segura. Muda duas regras. Quem afirma "é exigência" escreve o endereço, inclusive ela. E a linha "escolha da casa" ganha espaço igual ao da exigência, com o motivo inteiro, para que ninguém precise fantasiar uma vontade de ordem. Neutralidade, aqui, não é ficar calada: é aplicar a mesma pergunta à amiga e ao diretor.

**Como diretora**, a frase que incomoda é outra: por que uma boa proposta precisou vestir uniforme para ser aprovada? Um comitê que nega doze páginas e aprova quatro palavras ensinou, com dinheiro, a dizer as quatro palavras. O conserto está na mesa, e não em Pilar. Reservar parte da verba para risco que nenhuma norma cobra. Perguntar, a cada "o regulador exige", *onde* e *desde quando*, sem ironia. E, uma vez por ano, aprovar em público uma escolha da casa por causa do motivo.
:::

::: exercicio A linha nove
Escreva, em até 90 palavras, a linha do plantão **dedicado** como Pilar deveria ter escrito em junho: etiqueta, motivo, custo, o que acontece sem ele e o que faria a proposta cair. Depois diga, em duas frases, o que você responderia a Heitor se ele perguntasse: "se não é obrigatório, por que eu pagaria?".
:::

::: solucao
**Uma linha possível.** "Escolha da casa, proposta por Pilar em junho de 2026. Plantão que olha só o Pix, dia e noite: 1,1 milhão por ano. Motivo: à noite, o plantão geral leva em média 40 minutos para olhar um alarme do Pix, e nesse tempo podem sair 8 milhões acima do piso. Sem ele, subimos o piso e aceitamos mais recusas de madrugada. A proposta cai se o plantão geral responder em 10 minutos, medido por três meses."

**A Heitor.** "Porque hoje 40 minutos valem até 8 milhões, e há dois jeitos de comprar esse tempo de volta: gente ou um piso mais alto. O piso é mais barato e recusa Pix de cliente; quero que você escolha sabendo disso."

**Correção, de 0 a 5.** Um ponto para cada item: a etiqueta diz "escolha", sem apelar ao regulador; o motivo tem uma medida, e não um adjetivo; o custo aparece; existe uma alternativa mais barata, com o preço dela; está escrito o que derrubaria a proposta. Tire um ponto se a resposta a Heitor ameaça ("se der problema, a culpa é sua").

Os números são inventados: 40 minutos vezes 200 mil por minuto dão 8 milhões.
:::

## Quando a separação machuca
**Quem está de plantão.** Dois ambientes, duas telas, dois conjuntos de credenciais, às vezes a mesma pessoa. Separar sistemas sem somar gente troca um risco por cansaço.

**Quem espera o Pix.** Um piso alto e um bloqueio automático protegem o banco e recusam o pagamento de alguém no caixa da farmácia. A recusa também precisa de número, dono e uma mensagem que explique. [aula:pixreal] conta o lado de quem atende o telefone.

**A instituição pequena.** Contas, cofres, plantão e testes semestrais têm um custo fixo que não encolhe com o tamanho. Uma cooperativa pequena paga proporcionalmente mais pela mesma regra. Contratar em conjunto ajuda, e cria uma peça comum a várias casas, que é o assunto de [aula:cmn4557].

**Quem analisa.** Um ambiente tão fechado que a área de fraude não recebe os eventos é seguro e cego. A ponte de saída existe para isso.

## Quando não usar esta folha
- **No meio de um incidente.** Ninguém discute etiqueta com dinheiro saindo. Feche a ponte e volte à folha depois.
- **Para vencer discussão.** Se a folha só aparece quando alguém quer cortar ou travar, virou arma.
- **Como parecer.** A etiqueta "exigência" posta por arquitetura é uma leitura. Quem confirma é a conformidade ou o jurídico, por escrito.
- **Em sistema que vai morrer em semanas.** Liste as pontes, feche as que puder e gaste o tempo no desligamento, com certificados e contas incluídos.

# agora
## Segunda-feira: noventa minutos com treze linhas
Chame quem opera, quem cuida da segurança e alguém da conformidade. Escolha um ambiente só.

1. **Listem as decisões de memória (15 min).** Sem abrir documento. O que cada pessoa acha obrigatório já é um dado.
2. **Cada uma põe a etiqueta em silêncio (10 min).** As divergências são o produto da reunião.
3. **Abram os textos (35 min).** A resolução ou a norma equivalente, os dois volumes do manual de segurança, o manual de redes. Escrevam endereço, data da leitura e prazo.
4. **Listem as pontes (20 min).** Entrada, saída, serviço, e as mortas. Uma linha para o pior que cada uma permite.
5. **Marquem dois testes (10 min).** O corte das pontes em homologação, e a pergunta "se eu trocar o valor aqui, alguém recusa?".

Se sobrar uma lenda, perguntem a quem está há mais tempo. Muitas têm um motivo esquecido que ainda vale. Deem crédito a quem lembrou.

## Exercícios
::: exercicio 1. Básico: que etiqueta é esta?
Classifique e diga onde procurar. (a) "Para o Pix, o certificado que abre a conexão não assina mensagem." (b) "Nosso STR usa cofre de chaves." (c) "Só a Dora aprova mudança no Pix." (d) "Homologação não divide servidor com produção."
:::

::: solucao
(a) Exigência, volume II, p. 32. (b) Recomendação do volume I, item 3.6.7; seguir é escolha da casa, com um conselho oficial a favor. (c) Metade e metade. A partir de 7 de fevereiro de 2027, mudanças pedem **várias** aprovações [@manseg2, p. 10-11]. Uma pessoa só não atende, e "a Dora" é escolha ou lenda. (d) Exigência com data, a mesma de fevereiro.
:::

::: exercicio 2. Básico: o que o teorema do piso responde
A conta tem 30 milhões, o piso é 24 e o limite de reforço automático é de 10 milhões por dia. Qual a maior saída fraudulenta possível em um dia, sem outros recebimentos? E se o piso subir para 28?
:::

::: solucao
$S + A - L = 30 + 10 - 24 = 16$ milhões. Com piso de 28: $30 + 10 - 28 = 12$. Subir o piso em 4 baixou a perda em 4. Cortar o reforço automático baixaria em 10, sem recusar pagamento legítimo enquanto houver saldo. Compare os dois antes de mexer no piso.
:::

::: exercicio 3. Intermediário: o cofre do provedor
Um banco usa um serviço de cofre de chaves de um provedor de nuvem. A chave nasce lá dentro e não pode ser exportada. O provedor aplica atualizações no equipamento. A alínea "f" veda o acesso de prestadores às chaves privadas. Está cumprida?
:::

::: solucao
O texto não responde, e quem afirma sim ou não com segurança está escolhendo uma leitura. **A favor:** ninguém do provedor vê a chave, e a norma fala em acesso **à chave**. **Contra:** quem administra o equipamento ou o sistema de permissões poderia, em tese, mandar usá-la, e o programa da aula mostrou que usar é o que importa.

O que reunir antes de levar ao jurídico: declaração e certificação do equipamento; quem concede permissão de uso, e se o provedor pode concedê-la a si mesmo; registro de cada uso, guardado fora do provedor; e o custo da alternativa, com cofre administrado pela casa. A dissertação de André Bereza Júnior, da UFSC, propõe justamente que o **dono** de um cofre consiga saber que ataque houve, quando e por quem, em qualquer ponto da vida do equipamento [@bereza2013, resumo]. Peça isso ao seu provedor e veja o que ele responde.
:::

::: exercicio 4. Intermediário: ache o caminho
Pix e cobrança têm contas, redes, administração e chaves separadas. As cópias de segurança dos dois vão para um servidor comum, administrado pela equipe da cobrança. O teste das quatro camadas da primeira passada dá tudo verde. Há caminho? Para fazer o quê?
:::

::: solucao
Há. Quem administra a cobrança administra o servidor de cópias e pode ler ou trocar a cópia do Pix. **Ler** revela pagamentos de clientes. **Trocar** espera: no dia em que o Pix for restaurado, volta com o que alguém pôs lá. A segunda é uma ponte com atraso, e o teste de alcance de hoje não a mostra, porque nada atravessa hoje. Conserto: cópia do Pix em conta própria, com chave própria, e apagamento que exija outra equipe.
:::

::: exercicio 5. Avançado: prove, ou derrube
"Se nenhum par de camadas, juntas, tem caminho de fora até o Pix, o conjunto de todas também não tem." Verdadeiro ou falso?
:::

::: solucao
Falso. Tome quatro lugares $f, a, b, p$ e três ligações, uma por camada: $f \to a$ na rede, $a \to b$ nos papéis, $b \to p$ nas cópias. Qualquer par de camadas deixa um trecho faltando: rede e papéis param em $b$; rede e cópias param em $a$; papéis e cópias não saem de $f$. As três juntas ligam $f$ a $p$. O argumento se estende: um caminho com $k$ ligações em $k$ camadas diferentes só aparece quando se olham as $k$ ao mesmo tempo. Por isso não existe economia segura em testar aos pares.
:::

::: exercicio 6. Avançado: a via independente
A pessoa confirma no aplicativo. O servidor do aplicativo grava a ordem, calcula a via e manda as duas ao serviço de assinatura por filas diferentes. Quem invade o servidor do aplicativo consegue passar um valor trocado? O que muda se o aparelho da pessoa assinar a ordem?
:::

::: solucao
Consegue. Ordem e via nascem no **mesmo** servidor; as duas filas separam o transporte, e não a origem. Pelo teorema, a conferência compara duas filhas da mesma mentira.

Se o aparelho assina a ordem com uma chave que o servidor não tem, a ponta de origem recua até a pessoa, e um valor trocado no servidor é recusado. Restam três problemas: o aparelho pode estar invadido e mostrar um valor enquanto assina outro; a pessoa pode ter sido enganada e confirmar de verdade um golpe; e ordens que nascem de um arquivo da empresa não têm aparelho nenhum. Cada solução move a pergunta "onde é a origem?" para um lugar melhor. Nenhuma a encerra.
:::

## Uma questão de qualificação: a financeira e os 39 dias
::: exercicio 7. O que sai na folha de quarta-feira?
A Financeira Umbu, fictícia, é instituição financeira autorizada e participa do Pix ligada por um provedor. Hoje é 30 de dezembro de 2026. Fatos:

1. O Pix roda em uma conta de nuvem com a cobrança. As redes são separadas, e as máquinas do Pix foram compradas como "dedicadas".
2. Homologação e produção do Pix dividem um agrupamento de contêineres.
3. A chave de assinatura está em um arquivo cifrado no servidor do Pix. O provedor tem, "para emergência", uma cópia.
4. A diretora comercial prometeu a um parceiro um produto novo para 1º de março, que usa as mesmas pessoas.
5. O orçamento paga **dois** destes três até março: separar homologação, comprar um cofre, abrir uma conta só para o Pix.
6. O gerente de tecnologia diz: "o provedor é credenciado pelo Banco Central, então a cópia da chave está coberta".
7. A analista de segurança, Iolanda, avisou sobre a cópia em agosto, por mensagem. Ninguém respondeu.

Escreva a folha: etiquetas, ordem, o que pedir, a quem, e o que dizer à diretora comercial e a Iolanda. Uma página.
:::

::: solucao Uma resposta defensável, comentada
**Hoje, antes da folha: a cópia da chave.** É a exigência mais clara e já vencida: o acesso de prestadores é vedado [@cmn4893, art. 3º-A, I, "f"], a posse é da instituição [@bcb498, art. 35, § 1º, IV], e o prazo de adaptação terminou em 1º de março de 2026 [@cmn5274, art. 2º]. Credenciamento não autoriza: a mesma norma que credencia proíbe o provedor de ter acesso à chave [@bcb498, art. 17, § 1º]. **Pedir a cópia de volta não resolve**, porque ninguém prova que não ficou outra. O caminho é gerar chave e certificado novos, trocar e **desativar** os antigos. O caso de 2026 é exatamente esse. Custo pequeno, fora da lista dos três. Conformidade e jurídico sabem hoje, e decidem se há algo a comunicar.

**A conta comum: exigência vencida, com dúvida de forma.** Máquinas dedicadas na mesma conta da cobrança podem dividir equipamento com ela [@awsdedicada], e a administração é comum. "Conta própria" não está no texto; **isolar da cobrança** está. Pode haver forma mais barata, e em janeiro alguém precisa mostrá-la ou abrir a conta.

**Homologação: exigência com data, 7 de fevereiro.** Faltam 39 dias, e o dia cai em um domingo.

**Cofre: exigência com data, 8 de março.** Aceita solução equivalente.

**Três coisas, dinheiro para duas.** Nenhuma das três é opcional, e a folha não pode fingir que é. Resposta forte: levar à diretoria que o orçamento não cobre o que o texto pede, com três caminhos. *Mais verba.* *Forma mais barata*: um serviço de cofre contratado no lugar do equipamento, com a dúvida do exercício 3 respondida antes. *Escopo menor*: adiar o produto e usar as pessoas. Escolher sozinha quais duas exigências cumprir é decidir acima da própria alçada.

**À diretora comercial.** "Se o produto sair em 1º de março, uma das duas datas de regra cai. Trago hoje o que é preciso para manter as três, e quanto custa adiar o produto em quatro semanas. A escolha é da diretoria, por escrito."

**A Iolanda.** "Você avisou em agosto e estava certa. Seu aviso está na folha, com a data. Quem recebe esse tipo de aviso passa a ter dois dias para responder." Sem a segunda frase, a primeira é consolo.

**Critérios, de 0 a 10.** Chave trocada, e não devolvida (2). Credenciamento separado de autorização (1). "Dedicada" lida contra a cobrança, e não contra estranhos (2). Datas certas e domingo notado (1). Conflito de verba levado a quem decide, com opções (2). Resposta à diretora com preço, sem ameaça (1). Iolanda reconhecida, com uma mudança concreta (1). Uma resposta que põe a conta antes do cofre, com argumento, vale o mesmo.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quanto do que uma equipe chama de obrigatório tem endereço em um texto vigente?

**Método.** Em 6 a 10 instituições, cada participante lista e etiqueta, sozinho, 15 decisões do ambiente de pagamentos. Duas pessoas com formação jurídica, sem ver as respostas, procuram a origem de cada uma. Mede-se a concordância entre as duas, a parcela sem origem e quem as criou.

**Dado.** Folhas anônimas, com cargo e tempo de casa. Nenhum desenho de rede e nenhuma falha: só a frase da decisão.

**Ameaças à validade.** Quem aceita participar talvez seja mais organizado. A lista de 15 pode puxar para o que é famoso. "Sem origem encontrada" não é "sem origem". E há um risco ético: a folha pode expor quem inventou a regra. Combine antes o que volta para a chefia, que é nada com nome.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Apoio |
|---|---|
| O artigo 3º-A pede isolar Pix e STR dos demais sistemas da instituição | Texto oficial, lido em 30/12/2026 |
| A seção 1.1 do manual obriga participantes do Pix, com prazos em 7/2 e 8/3/2027 | Texto oficial, versão 6.01 |
| Aprovar cada camada não aprova o conjunto | Demonstrado aqui |
| O piso limita a perda a saldo mais entradas menos piso | Demonstrado aqui, com a regra de rejeição do regulamento |
| Um cofre de chaves pode ser atacado por comandos válidos | Medido em 17 dispositivos, em 2010 |
| "Dedicada", no nome do produto, separa contas, e não sistemas da mesma conta | Documentação do provedor, na data da leitura |
| Conta própria atende ao isolamento pedido | Leitura comum, a confirmar com o jurídico |
| Pix e STR precisam ser separados entre si | Leitura da aula, tirada da letra das alíneas "b" e "c" |
| Separar ambientes reduz fraude em pagamentos | Bom argumento; não encontramos medida |

*Até onde lemos. Das 28 obras desta aula, 4 foram lidas só no resumo: três sustentam a leitura da cena de Pilar, e a quarta é a dissertação sobre cofres de chaves. As normas foram lidas nos artigos que citamos; os manuais, nas seções indicadas nas notas.*

## O que está em disputa
::: debate O regulador deve dizer o resultado ou a forma?
**Pelo resultado.** O próprio manual diz que os requisitos devem se apoiar em padrões de mercado, sem eleger produto [@manseg2, p. 6]. Forma fixa envelhece, e a frase "dois centros distantes" significa coisas diferentes a cada década.

**Pela forma.** Quem lê "isolamento" de cinco jeitos cumpre de cinco jeitos, e o mais barato vence. Rae e colegas observaram ainda que regras por objetivo podem **aumentar** o entulho: sem saber o que é suficiente, cada casa faz mais, para poder mostrar [@rae2018, p. 22-23].

**O que decidiria.** Comparar casas sob os dois tipos de regra, medindo separação de verdade e custo. A seção 1.1, que mistura "vedado compartilhar servidores" com "ou solução equivalente", é um experimento que ninguém desenhou.
:::

::: debate Uma pessoa pode exagerar por uma boa causa?
**Há quem defenda.** Se o comitê só ouve ameaça, a alternativa ao exagero é o ambiente sem proteção. O resultado de junho protegeu gente que nunca vai saber.

**O argumento contrário não é só moral.** A frase funciona porque as pessoas confiam nela, e cada uso gasta um pouco dessa confiança. Quem paga é a próxima exigência verdadeira, talvez trazida por outra pessoa.

**O limite desta aula.** Informar mal quem decide, sabendo, não é estilo de comunicação. Se o comitê não funciona, conserte o comitê, ou leve o risco por escrito a quem está acima dele. [aula:limitesdiscordar] trata do ponto em que discordar por dentro deixa de bastar.
:::

## Perguntas em aberto, e como investigar cada uma
::: aberto O que conta como isolamento físico na nuvem?
**Método:** reunir as formas usadas por instituições autorizadas e o que cada provedor declara por escrito, e pedir ao regulador uma orientação. **Dado:** contratos e declarações, sem nomes. **Ameaça:** quem usa a forma mais fraca não responde.
:::

::: aberto Quanto a separação reduz o dano?
**Método:** casar incidentes com o desenho anterior a eles, em base mantida pelo supervisor. **Dado:** os 99 incidentes registrados até setembro de 2026 [@ref2026, p. 85] seriam um começo, se o desenho de cada casa fosse conhecido. **Ameaça:** casas que separam também fazem outras vinte coisas.
:::

::: aberto Que piso escolher?
**Método:** simular, com o histórico de cada casa, recusas legítimas e perda máxima para vários pisos, por hora e dia da semana. **Dado:** saldo e saídas minuto a minuto. **Ameaça:** o passado sem ataque não mostra a noite do ataque.
:::

## O que faria esta aula mudar
Uma versão nova dos manuais muda etiquetas e datas: refaça a tabela das treze linhas. Uma orientação oficial sobre isolamento físico encerra a dúvida da máquina dedicada. Se a Amazon mudar o que o produto separa, a previsão número um cai. E, se alguém mostrar que comitês decidem igual com ou sem o nome do regulador, a cena de Pilar perde a explicação, embora não perca o preço.

## Leve isto para a próxima reunião
1. Onde está escrito, e em que dia alguém leu?
2. É exigência de hoje ou de uma data?
3. Além das pontes da lista, o que mais chega lá dentro?
4. O que se confere são os mesmos bytes que se assinam?
5. Que certificado de antes da mudança ainda funciona?
6. O reforço automático tem limite por dia?
7. Que proposta boa, nesta casa, só passa quando alguém diz que é obrigatória?
