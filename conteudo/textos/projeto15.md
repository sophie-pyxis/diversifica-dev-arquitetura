# ideia
## Um dossiê não descreve um sistema: ele sustenta uma frase
Zuleica preside a cooperativa e não vai ler cinco folhas para aprender arquitetura. Ela vai assinar uma frase: *podemos trocar a recarga sem que ninguém perca crédito e sem parar os ônibus*. Tudo o que está na pasta existe para dizer por que essa frase merece uma assinatura, e até onde.

As aulas deste nível ensinaram a fazer cada peça. [aula:c4cont] desenha, [aula:adr] registra, [aula:ameaca] pergunta o que pode dar errado, [aula:fitness] transforma regra em teste, [aula:corte] planeja a volta. O projeto junta as cinco. O que ele ensina de novo é o **trabalho entre elas**: ligar cada promessa a uma prova, e dizer em voz alta onde a ligação falta.

::: definicao Dossiê de solução
Um **dossiê** é uma afirmação sobre uma mudança, dividida em afirmações menores até que cada uma aponte para uma prova que outra pessoa consegue repetir. Uma **lacuna** é uma afirmação menor sem prova. Um dossiê está **pronto** quando toda lacuna que sobra está escrita, com nome e data, e quem decide a leu.
:::

Repare no que a definição não pede. Ela não pede que tudo esteja provado. Um dossiê sem lacunas costuma ser um dossiê em que ninguém procurou.

## A engenharia de segurança chegou aqui primeiro
Depois de acidentes graves em uma usina, uma fábrica e uma plataforma de petróleo, a Inglaterra passou a pedir que quem opera instalações perigosas **argumentasse** por que elas são seguras, em vez de só cumprir uma lista. O documento que faz isso é um argumento estruturado, apoiado em provas [@hawkins2025, p. 1; @graydon2016, p. 2]. A raiz é da filosofia. Nos anos 1950, Stephen Toulmin descreveu do que um argumento é feito: a afirmação, os dados, o motivo que liga um ao outro, e também as **exceções**, os casos em que a afirmação deixa de valer [@hawkins2025, p. 2].

[aula:respostaseguranca] conta como essa ideia entrou na segurança da informação. Aqui interessa outra parte: por que tantos desses documentos falharam. Richard Hawkins, da Universidade de York, reúne três queixas que se repetem [@hawkins2025, p. 3].

| Defeito | Como aparece em um dossiê de arquitetura |
|---|---|
| **Procurar só o que confirma** | Cinco testes, todos sobre coisas que a equipe já sabia que funcionavam |
| **Garantia depois do fato** | O ADR escrito na véspera da banca, para uma decisão tomada em março |
| **Exercício de papel** | O desenho impecável que ninguém abriu desde a aprovação |

No Brasil, a tese de Álvaro César Sobrinho, em Campina Grande, usou um argumento assim para ligar três coisas que costumam morar em gavetas diferentes: a exigência do regulador, o modelo do software e a prova de que ele a cumpre. O caso era um monitor cardíaco [@sobrinho2016]. Lemos o resumo.

Voltemos a Hawkins. O remédio dele não é uma notação nova. É a ordem do trabalho: a cada pedaço de argumento, parar e perguntar o que poderia derrubá-lo, antes de escrever o próximo [@hawkins2025, p. 5]. É o que esta aula faz com o caso da Linha Verde.

## Duas maneiras de derrubar uma prova
Quem contesta uma afirmação pode atacar dois lugares diferentes. Pode mostrar que ela é **falsa**: "a volta não funciona, falhou ontem". Ou pode mostrar que a prova **não chega até ela**: "o ensaio passou, e não testou isso" [@hawkins2025, p. 11]. O segundo ataque é o mais comum em arquitetura e o menos percebido, porque o teste está verde e é verdadeiro.

Olhe a folha da Linha Verde com essa pergunta. A volta foi testada: com a onda em 0%, os cem cartões vão para o legado. Passou. O que o teste provou? Que a **rota** muda. A frase que a presidência leu é outra: *dá para voltar sem perder crédito*. Para isso, o legado precisa ter os créditos feitos no sistema novo, e quem os leva é a seta 5, a cópia. **Nenhum dos cinco testes olha para a seta 5.**

Ninguém mentiu. A palavra "volta" cobriu duas afirmações, e a prova de uma foi parar na conta da outra.

```svg alt="Uma afirmação no topo apoiada em quatro partes; três têm um visto embaixo e a quarta, os dados voltam, tem uma interrogação tracejada" legenda="Leia de cima para baixo. A frase do topo precisa das quatro. O ensaio da rota não é prova de que os dados voltam."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="30" y="14" width="340" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="200" y="40" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">trocar sem perder crédito</text><path d="M200 56V76M56 76H344M56 76V92M152 76V92M248 76V92M344 76V92" fill="none" stroke="#a9bdd3" stroke-width="2" stroke-linecap="round" /><rect x="12" y="92" width="88" height="56" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="56" y="115" font-size="15" fill="#e6edf3" text-anchor="middle">um dono</text><text x="56" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">dos saldos</text><path d="M56 148V176" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" /><circle cx="56" cy="200" r="22" fill="#173a30" stroke="#34d399" stroke-width="2" /><path d="M46 200l7 8l13 -16" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linecap="round" /><rect x="108" y="92" width="88" height="56" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="152" y="115" font-size="15" fill="#e6edf3" text-anchor="middle">pedido</text><text x="152" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">não repete</text><path d="M152 148V176" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" /><circle cx="152" cy="200" r="22" fill="#173a30" stroke="#34d399" stroke-width="2" /><path d="M142 200l7 8l13 -16" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linecap="round" /><rect x="204" y="92" width="88" height="56" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="248" y="115" font-size="15" fill="#e6edf3" text-anchor="middle">cartão</text><text x="248" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">é da dona</text><path d="M248 148V176" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" /><circle cx="248" cy="200" r="22" fill="#173a30" stroke="#34d399" stroke-width="2" /><path d="M238 200l7 8l13 -16" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linecap="round" /><rect x="300" y="92" width="88" height="56" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="344" y="115" font-size="15" fill="#e6edf3" text-anchor="middle">os dados</text><text x="344" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">voltam</text><path d="M344 148V176" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-dasharray="6 5"/><circle cx="344" cy="200" r="22" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="344" y="207" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="150" y="250" font-size="15" fill="#34d399" text-anchor="middle">testado</text><text x="338" y="250" font-size="15" fill="#fb8b8b" text-anchor="middle">sem prova</text></svg>
```

## Um dossiê com cinco peças tem uma sexta, que é o mundo
O desenho da folha começa no aplicativo. Pergunte a Davi, o motorista, quem recarrega cartão, e ele responderá: "a fila do guichê". Suponha, com números inventados, que três em cada dez recargas sejam feitas no guichê do terminal, em dinheiro. O guichê não está no desenho. Ele grava direto no legado, como sempre gravou.

Agora siga um cartão da primeira onda. A pessoa recarrega no aplicativo, e o crédito nasce no sistema novo. Na sexta, recarrega no guichê, e o crédito nasce no legado. A cópia só anda em um sentido. **Os saldos têm dois donos desde o primeiro dia**, e a regra "só a recarga nova grava nos saldos" foi aprovada porque a vistoria leu o desenho, e o desenho não tinha o guichê.

Há mais dois ausentes. O ônibus precisa **ler** o saldo para abrir a catraca, e a folha não diz como. E o dinheiro recebido precisa chegar à contabilidade, que fica no ERP. As aulas de ERP e CRM mostraram o que acontece quando uma venda não encontra o documento seguinte ([aula:pontaponta]).

São três setas que faltavam. Nenhuma ferramenta as acharia, porque ferramenta compara o que está escrito com o que está escrito. O diagrama de contexto ([aula:c4ctx]) existe para essa conversa, e a Linha Verde pulou direto para os contêineres.

```svg alt="A recarga no centro, ligada a seis vizinhos; quatro estão tracejados: quem paga em dinheiro, quem atende no guichê, quem dirige o ônibus e o ERP" legenda="Os traços cheios já estavam na folha ou na cabeça da equipe. Os tracejados apareceram quando alguém perguntou a Davi."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><rect x="120" y="116" width="160" height="58" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="200" y="150" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Recarga</text><rect x="12" y="14" width="112" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="68" y="36" font-size="15" fill="#e6edf3" text-anchor="middle">quem usa</text><text x="68" y="56" font-size="15" fill="#e6edf3" text-anchor="middle">o aplicativo</text><path d="M68 66L150 116" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-linecap="round" /><rect x="144" y="14" width="112" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="36" font-size="15" fill="#e6edf3" text-anchor="middle">quem paga</text><text x="200" y="56" font-size="15" fill="#e6edf3" text-anchor="middle">em dinheiro</text><path d="M200 66L200 116" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="6 5"/><rect x="276" y="14" width="112" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="332" y="36" font-size="15" fill="#e6edf3" text-anchor="middle">quem atende</text><text x="332" y="56" font-size="15" fill="#e6edf3" text-anchor="middle">no guichê</text><path d="M332 66L250 116" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="6 5"/><rect x="12" y="222" width="112" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="68" y="244" font-size="15" fill="#e6edf3" text-anchor="middle">operadora de</text><text x="68" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">pagamentos</text><path d="M68 222L150 174" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-linecap="round" /><rect x="144" y="222" width="112" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="244" font-size="15" fill="#e6edf3" text-anchor="middle">quem dirige</text><text x="200" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">o ônibus</text><path d="M200 222L200 174" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="6 5"/><rect x="276" y="222" width="112" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="332" y="244" font-size="15" fill="#e6edf3" text-anchor="middle">ERP da</text><text x="332" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">cooperativa</text><path d="M332 222L250 174" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="6 5"/><text x="200" y="300" font-size="15" fill="#fb8b8b" text-anchor="middle">tracejado: não estava na folha</text></svg>
```

## O que esta aula entrega, e o que fica com as vizinhas
Você sai com um dossiê preenchido, uma tabela de correção e um roteiro para o seu. [aula:revisao15] cuida de conferir se as folhas dizem a mesma coisa. [aula:docdesenho] discute o documento de design como gênero. [aula:visoesconjunto] escolhe quantos desenhos fazer. [aula:ondas] defende uma sequência longa de ondas. Aqui, tudo isso vira uma entrega só, com nota.

# imagine
A pasta do palco acerta em um ponto que muita equipe de software esquece: a vistoria mede **o que está na planta**. Uma vistoria caprichada de outro palco não serve.

A imagem engana em três lugares.

**O palco se vê inteiro da calçada.** A fiscal dá a volta e conta as colunas. Um sistema não tem calçada. Ela só vê o que alguém desenhou, e uma coluna esquecida no desenho não aparece como buraco. É por isso que a pasta de software precisa de uma peça que a do palco dispensa: a lista do que ninguém conferiu.

**O palco é desmontado no domingo.** A pasta vale por um fim de semana. A da Linha Verde vale por meses, enquanto as peças mudam embaixo dela. A vistoria de março fala de uma fachada que em maio é outra. Prova tem validade, como leite.

**O vento não lê o plano.** Na cooperativa, as pessoas leem, e a pasta muda o que elas fazem. Se a primeira página diz "cinco de cinco", Zuleica dorme tranquila e ninguém marca plantão. A pasta de um palco descreve o risco. A sua também o **cria ou diminui**.

# preveja
## Dois especialistas leem o mesmo argumento. Quantos problemas acham em comum?
Entregue o dossiê a duas pessoas experientes, em separado. A primeira anota 15 defeitos. A segunda, 18. Quantos estão nas duas listas? Escreva o palpite.

William Greenwell e colegas fizeram isso com um argumento de segurança real, sobre reduzir a distância vertical entre aviões na Europa. Foram 15 e 18, e 29 defeitos diferentes no total [@greenwell2006, p. 2]. A conta é curta: $15 + 18 - 29 = 4$. **Quatro em comum.**

Leia com o cuidado que os próprios autores pedem. Parte da diferença veio do modo de anotar: um tipo de erro se repetia muitas vezes, uma pessoa parou de marcar e a outra marcou todas. Dois leitores, três documentos e a mesma equipe que depois criou a classificação é pouco para uma lei. Um dos documentos, bem escrito, quase não teve defeito [@greenwell2006, p. 3-4]. A direção, porém, serve para a sua banca: **uma leitura só, mesmo boa, deixa muito para trás**, e duas pessoas que concordam em pouco não estão sendo incompetentes. Estão olhando de lugares diferentes.

Nos três documentos havia raciocínio com defeito, e o mais frequente no primeiro era a prova verdadeira que não sustenta a frase logo acima dela. É o caso da seta 5.

## Onde mora o erro de um dossiê que parecia certo?
Uma equipe argumenta com cuidado, revisa quarenta vezes, traz desenvolvimento, operação e usuária para contestar. O sistema cai assim mesmo. Onde estava o defeito: em um teste, em uma peça ou na primeira linha?

Kimio Kuramitsu contou o caso de um serviço de exercícios de programação no Japão, em que ele era o dono do projeto. O argumento cresceu de 4 para 134 elementos em quarenta versões [@kuramitsu2016, seção Aspen Cases]. A queda veio no meio de uma aula. A frase "os servidores aguentam crescer" nunca tinha sido testada com tráfego, e ninguém a contestou: usuária e dono confiaram, por conhecerem pouco do assunto.

O defeito mais fundo estava no topo. O sistema fora pensado para cem estudantes entregando tarefas **de casa**, com no máximo cinco conexões ao mesmo tempo. Quarenta estudantes em uma sala apertam o botão juntos. A suposição da primeira linha estava errada, e todas as provas abaixo dela precisaram ser refeitas [@kuramitsu2016, seção Failure recovery].

Traga para a Linha Verde. "A fachada aguenta" foi pensado para recargas espalhadas pelo dia. E no quinto dia útil, quando cai o salário?

## Quanto custa a convivência que "dura três meses"?
A folha promete dois sistemas por três meses. Aposte: em projetos de bilhetagem de verdade, a convivência custa o previsto?

O estado de Victoria, na Austrália, trocou o bilhete dos trens, bondes e ônibus de Melbourne. O orçamento previa 106,8 milhões de dólares australianos para manter o sistema antigo durante a transição. Foram gastos cerca de **200,1 milhões além disso** [@vago2015, p. 6]. Quase o triplo do previsto. O caso completo está na parte "Quebre de propósito".

Um caso não é uma média. A mesma auditoria lista onze outros lugares, e nenhum levou menos de três anos para implantar o cartão [@vago2015, p. 6]. A Linha Verde é minúscula perto delas. Mesmo assim, "três meses" merece a pergunta que a próxima parte vai fazer.

# rodar
## A conta que a vistoria não fez
A vistoria contou testes: cinco feitos, cinco aprovados. Há outra conta possível, que começa pelo desenho. Para cada seta, pergunte três coisas: **que decisão a criou, que ameaça foi escrita contra ela e que teste responde a essa ameaça?** O programa faz isso com as cinco setas da folha e com as três que apareceram quando Davi falou do guichê.

```python rodar
TESTE_DE = {
    "cartão de outra pessoa": "dona do cartão",
    "recarga repetida": "repetição",
    "fachada fora do ar": None,
}
SETAS = {
    "1 app pede à fachada": ("ondas", "cartão de outra pessoa"),
    "2 fachada envia a onda": ("ondas", "fachada fora do ar"),
    "3 fachada envia o resto": ("ondas", "fachada fora do ar"),
    "4 recarga nova grava": ("ondas", "recarga repetida"),
    "5 cópia para o legado": ("ondas", None),
    "6 guichê recarrega": (None, None),
    "7 ônibus lê o saldo": (None, None),
    "8 dia vai ao ERP": (None, None),
}


def falta(decisao, ameaca):
    if not decisao:
        return "decisão, ameaça e teste"
    if not ameaca:
        return "ameaça e teste"
    return "nada" if TESTE_DE[ameaca] else "teste"


lacunas = {s: falta(*partes) for s, partes in SETAS.items()}
for seta, lacuna in lacunas.items():
    print(f"{seta:25} falta: {lacuna}")
inteiras = list(lacunas.values()).count("nada")
print(f"setas inteiras: {inteiras} de {len(SETAS)}")
```

"Cinco de cinco" e "duas de oito" descrevem a mesma pasta. A primeira conta tem como denominador **o que alguém lembrou de testar**. A segunda, o que o sistema faz. A vistoria não estava errada. Estava dividindo pelo número errado.

Olhe a seta 5. Ela tem decisão e não tem ameaça. Ninguém escreveu "e se a cópia atrasar ou parar?", e por isso ninguém sentiu falta do teste. As setas 2 e 3 estão melhores do que parecem: a ameaça está escrita, e o buraco tem nome. **Uma lacuna declarada custa uma semana. Uma lacuna muda custa o que custar.**

A tabela tem um limite que vale repetir. As setas 6, 7 e 8 só entraram porque uma pessoa falou. O programa confere a lista; não a completa.

## As regras do desenho, rodando
Uma regra de arquitetura escrita em prosa pode ser lida de dois jeitos. Escrita como teste, só de um. O programa abaixo faz as recargas de um dia em um modelo mínimo: Iara aperta duas vezes no aplicativo, com a mesma chave, e Davi recarrega no guichê. Quatro regras conferem o resultado em três situações.

```python rodar
PEDIDOS = [
    ("p1", "Iara", "app", 20),
    ("p1", "Iara", "app", 20),
    ("p2", "Davi", "guichê", 30),
]
CAIXA = 50


def dia(guiche_grava_em, copia_ligada):
    novo, legado, donos = {}, {}, set()
    for chave, cartao, canal, valor in PEDIDOS:
        no_guiche = canal == "guichê"
        dono = guiche_grava_em if no_guiche else "novo"
        donos.add(dono)
        if dono == "novo":
            novo[chave] = (cartao, valor)
        if dono == "legado" or copia_ligada:
            legado[chave] = (cartao, valor)
    return novo, legado, donos


def confere(novo, legado, donos):
    soma = sum(valor for _, valor in novo.values())
    aqui, la = novo.items(), legado.items()
    return {
        "um dono dos saldos": donos == {"novo"},
        "voltar não perde crédito": aqui <= la,
        "seguir não perde crédito": la <= aqui,
        "o dia fecha com o caixa": soma == CAIXA,
    }


CASOS = {
    "guichê solto": dia("legado", True),
    "cópia parada": dia("novo", False),
    "conserto": dia("novo", True),
}
for nome, caso in CASOS.items():
    print(nome)
    for regra, passou in confere(*caso).items():
        print(f"   {regra:25} {'passa' if passou else 'REPROVA'}")
```

**Guichê solto** é o sistema como a folha o descreveu, mais o guichê que ela esqueceu. Três regras caem de uma vez. Repare que "voltar não perde crédito" passa: o legado tem tudo. É a metade boa que esconde a ruim, porque *seguir em frente* perderia os 30 de Davi.

**Cópia parada** é o contrário. Tudo parece saudável, o dia fecha com o caixa, e a volta deixou de existir. Se alguém mudar a onda para 0% nesse dia, 50 reais somem. O teste da rota, aquele que passou, continuaria verde.

**Conserto** põe o guichê atrás da fachada e vigia a cópia. As quatro passam. A repetição de Iara não aparece como regra porque está dentro da outra: com 20 somados duas vezes, o dia fecharia em 70, e não em 50.

O que o modelo não tem: rede, atraso, fila, duas pessoas ao mesmo tempo. Ele prova que as regras **sabem reprovar**, e isso é o mínimo que se pede de um teste antes de confiar nele. [aula:fitness] discute o que fazer com regras que nunca reprovaram.

## Que provas vencem quando uma peça muda
Em maio, a equipe troca a fachada por uma versão mais rápida. Que páginas do dossiê deixam de valer? Omar Jaradat, Patrick Graydon e Iain Bate propuseram anotar, em cada prova, a lista do que foi usado para produzi-la, com a versão. Quando algo muda, um programa aponta as provas vencidas [@jaradat2014, p. 1]. É a ideia do `make`, que só refaz o que ficou velho, aplicada a argumentos.

```python rodar
USA = {
    "teste de repetição": {"recarga nova"},
    "teste da dona do cartão": {"recarga nova", "cadastro"},
    "ensaio da volta": {"fachada", "cópia", "legado"},
    "teste de queda": {"fachada", "app"},
    "conferência do dia": {"recarga nova", "ERP"},
    "ata da onda de 5%": {"ensaio da volta", "teste de queda"},
}


def vencidas(mudou):
    """provas que usam, direta ou indiretamente, o que mudou"""
    marcadas, fila = [], [mudou]
    while fila:
        peca = fila.pop(0)
        for prova, entradas in USA.items():
            if peca in entradas and prova not in marcadas:
                marcadas.append(prova)
                fila.append(prova)
    return marcadas


for mudou in ("fachada", "recarga nova", "cadastro", "ERP"):
    print(f"mudou: {mudou}")
    for prova in vencidas(mudou):
        print(f"   refazer: {prova}")
```

A terceira linha da primeira mudança é a que ninguém espera. A **ata** da diretoria também venceu. A onda de 5% foi aprovada com base em dois ensaios feitos na fachada antiga. A decisão pode continuar boa, e precisa de alguém que a releia sabendo disso.

Um aviso sobre a primeira linha do programa: a lista de cada prova foi escrita por uma pessoa. Se o teste de queda também depende do contrato com a operadora de telefonia e ninguém anotou, a mudança do contrato passa sem alarme.

## Quanto dura "três meses"?
A folha tem um preço, três meses com dois sistemas, e um plano com regras: avançar, esperar ou voltar. As duas coisas estão na mesma página e nunca foram comparadas. Suponha que, em cada semana, a onda avance com 70% de chance, espere com 20% e volte a zero com 10%. Suponha que o legado só possa ser desligado depois de **quatro semanas boas seguidas** com todos os cartões no novo. Os números são palpites para você trocar.

```python rodar
AVANCA, ESPERA, VOLTA = 0.70, 0.20, 0.10
FIM = 7  # três avanços até 100% e quatro semanas boas seguidas


def uma_semana(chance):
    nova = [0.0] * (FIM + 1)
    nova[FIM] = chance[FIM]
    for ponto in range(FIM):
        # esperar em 100% zera a conta das semanas boas
        parado = min(ponto, 3)
        nova[ponto + 1] += chance[ponto] * AVANCA
        nova[parado] += chance[ponto] * ESPERA
        nova[0] += chance[ponto] * VOLTA
    return nova


def terminou_ate(semanas):
    chance = [1.0] + [0.0] * FIM
    for _ in range(semanas):
        chance = uma_semana(chance)
    return chance[FIM]


for prazo in (7, 13, 26, 39, 52):
    print(f"até a semana {prazo:2}: {terminou_ate(prazo):4.0%}")
```

Sete semanas é o plano perfeito, e acontece uma vez em doze. Treze semanas, os três meses da folha, chegam em **40%** dos futuros. Para ter 90% de chance, é preciso prometer nove meses.

```svg alt="Cinco barras: 8% na semana 7, 40% na 13, 75% na 26, 90% na 39 e 96% na 52" legenda="A altura é a chance de tudo ter terminado até aquela semana. Os números vêm do programa, com chances inventadas."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">chance de já ter desligado o legado</text><path d="M20 200H380" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><rect x="30" y="189.2" width="46" height="10.8" rx="4" fill="#6aaeff" /><text x="53" y="181.2" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">8%</text><text x="53" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">7</text><rect x="102" y="146" width="46" height="54" rx="4" fill="#facc15" /><text x="125" y="138" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">40%</text><text x="125" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">13</text><rect x="174" y="98.75" width="46" height="101.25" rx="4" fill="#6aaeff" /><text x="197" y="90.75" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">75%</text><text x="197" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">26</text><rect x="246" y="78.5" width="46" height="121.5" rx="4" fill="#34d399" /><text x="269" y="70.5" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">90%</text><text x="269" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">39</text><rect x="318" y="70.4" width="46" height="129.6" rx="4" fill="#6aaeff" /><text x="341" y="62.4" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">96%</text><text x="341" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">52</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">semana</text><text x="200" y="260" font-size="15" fill="#facc15" text-anchor="middle">amarelo: os três meses prometidos</text></svg>
```

Não há nada errado com o plano. As regras que o tornam seguro são as mesmas que o tornam lento, e a folha contou a segurança sem contar o tempo. A frase honesta para Zuleica: "em quatro chances de dez acabamos em três meses; peço dinheiro para nove, e volto aqui no terceiro com o que aprendemos". Se ela só puder pagar três, isso não muda a conta. Muda a **decisão**, e é melhor saber na segunda-feira.

A maior fraqueza do modelo é tratar toda semana como igual. As primeiras ensinam mais e falham mais. Troque os 70, 20 e 10 pelos números das suas três primeiras ondas assim que os tiver.

# linhas
## Seis folhas, e a pergunta que derruba cada uma
| Folha | Afirma que | A pergunta que a derruba |
|---|---|---|
| 1. A frase | A mudança merece uma assinatura | O que teria de acontecer para você dizer "não troquem"? |
| 2. O desenho | Estas são as peças, e é assim que falam | Quem usa o sistema e não está aqui? |
| 3. As decisões | Escolhemos sabendo o que recusamos | Que decisão grande ninguém registrou? |
| 4. Ameaças e regras | O que tememos está vigiado | Que seta não tem ameaça nenhuma? |
| 5. A migração | Dá para chegar lá, e dá para voltar | Qual é o último dia em que voltar funciona? |
| 6. As lacunas | Isto nós ainda não sabemos | Quem escreveu esta folha, e foi a mesma pessoa que escreveu as outras? |

A sexta folha não aparece nos modelos que se copiam por aí. É a que mais ajuda quem decide, e a primeira que some quando o prazo aperta.

## O desenho: comece pelas pessoas e termine nas setas
O nível de contexto pergunta quem precisa do sistema e de que sistemas ele precisa. Para a Linha Verde, a resposta tem quatro pessoas e dois vizinhos: quem recarrega pelo aplicativo, quem recarrega em dinheiro, quem atende no guichê, quem dirige; a operadora de pagamentos e o ERP. Só depois disso os contêineres fazem sentido.

No nível de contêineres, o projeto pede uma tabela ao lado da figura. A figura faz as pessoas entenderem. A tabela permite conferir.

| Seta | De, para | O que passa | Espera resposta? | Se falhar |
|---|---|---|---|---|
| 1 | aplicativo e guichê, fachada | pedido de recarga, com chave | sim, até 3 s | a tela diz "não confirmado" e guarda a chave |
| 2 | fachada, recarga nova | o pedido dos cartões da onda | sim | a fachada responde "não confirmado" |
| 3 | fachada, legado | o pedido dos outros cartões | sim | igual à 2 |
| 4 | recarga nova, saldos | um crédito por chave | sim, na mesma transação | nada foi gravado |
| 5 | recarga nova, legado | cópia do crédito | não, vai para uma fila | a fila cresce, e o plantão é avisado |
| 6 | ônibus, saldos | consulta do saldo | sim, até 300 ms | usa a lista da madrugada e aceita uma viagem |
| 7 | recarga nova, ERP | o total do dia, por forma de pagamento | não, uma vez por noite | o dia fica aberto até alguém fechar |

A última coluna é a que separa um desenho de uma arquitetura. [aula:c4din] ajuda quando uma linha dela precisar de figura própria. Repare que o guichê perdeu a seta que tinha: entrou na primeira.

## As decisões: quatro registros são suficientes, se forem os certos
Um dossiê com vinte ADRs esconde os três que importam. Para escolher, use um critério só: **registre o que custaria caro descobrir de novo**. A Linha Verde tem quatro.

1. Ondas atrás de uma fachada, e não uma virada única.
2. O guichê passa pela fachada **antes** da primeira onda.
3. Sem sinal, o ônibus aceita uma viagem e cobra depois.
4. O ERP recebe um lançamento por dia, e não um por recarga.

O segundo nasceu da pergunta de Davi e mudou a data de tudo. O terceiro parece um detalhe de programação, e é uma decisão de dinheiro: alguém vai viajar sem saldo, e a cooperativa escolheu preferir isso a deixar uma pessoa no ponto. Uma equipe de tecnologia não pode tomá-la sozinha.

O quarto vem do que se aprendeu em ERP e CRM. Com 2 mil recargas por dia, um documento por recarga seriam 60 mil por mês no ERP. Alguns contratos cobram por documento criado por sistema de fora ([aula:licencaindireta]). Com um lançamento por dia e por forma de pagamento, são três por dia, 90 por mês. O preço da economia: o ERP não consegue mais responder de quem era uma recarga. Essa resposta mora na recarga nova, e o lançamento leva a contagem e um identificador que permite chegar à lista. [aula:casoerpcrm] mostra a mesma troca com pedidos.

Há uma pergunta contábil escondida, e ela não é de arquitetura: dinheiro recebido por uma viagem que ainda não aconteceu é receita? Leve à contadora antes de escolher a conta. O desenho só garante que ela tenha os dois números, o recebido e o já viajado.

### O nível diz quem assina e mostra o que falta na página
Cada registro da entrega leva mais três linhas: o nível, quem propôs e quem assina. A escada de cinco níveis é um modelo original de Sophie Pyxis, autora do curso, e está explicada em [aula:adr]. O alcance escolhe o degrau, e um desfazer caro sobe um. Aplicada à Linha Verde:

| Registro | Nível, e por quê | Quem assina | O que o nível pede e ainda falta |
|---|---|---|---|
| 1. Ondas e fachada | **4 estratégico**: alcança a cooperativa inteira e o dinheiro dela | Zuleica, pela presidência, e Nair, pela arquitetura | custo total em 3 anos e análise de privacidade |
| 2. Guichê primeiro | **3 plataforma**: muda o trabalho de três times | Nair, depois dos comentários do guichê | nada |
| 3. Uma viagem sem sinal | **4 estratégico**: é uma regra de cobrança, e não um detalhe do leitor | Zuleica e Nair, depois de ouvir motoristas | análise de privacidade: a dívida fica ligada ao cartão |
| 4. Um lançamento por dia | **3 plataforma**: seria 2, e refazer meses fechados no ERP custa caro | Nair, com a contadora nos comentários | nada |

A última coluna é a que trabalha. A pergunta sobre dado pessoal estava na folha 6 com data de 30 de março, quatro semanas **depois** da assinatura. O nível 4 a pede antes. A saída honesta é pedir menos: em 2 de março, Zuleica assina só até a porta 0, que não move crédito de lugar. As outras portas esperam os campos que faltam.

Repare também no que não está na tabela. A biblioteca que gera a chave do pedido é nível 1, operacional. O time decide e anota em poucas linhas. Pedir isso à presidente a ensina a assinar sem ler.

Assinar muda a decisão? Em um torneio de previsões com mais de mil pessoas sorteadas em grupos, quem prestava contas acertou mais [@chang2017, p. 610]. Não era arquitetura. E quem responde só pelo processo pode se abrigar no costume [@chang2017, p. 612]. Por isso o registro pede o nome **e** o motivo.

## As pessoas que o dossiê toca, em uma folha que elas podem ler
O desenho começa pelas pessoas que **usam** o sistema. Existe outra lista, mais curta e mais difícil: as pessoas cujo trabalho muda com ele. O projeto pede uma página sobre elas. Ela fica fora da pasta da banca e obedece a uma regra da prática da autora: **escreva só o que você mostraria à própria pessoa**.

| Quem | O que protege | O que pode perder | O que o projeto deve a ela |
|---|---|---|---|
| Zuleica, presidência | a confiança de quem a elegeu | a data que já contou por aí | a notícia ruim antes da reunião, e não nela |
| Dona Lurdes, guichê | oito empregos e quem paga em dinheiro | o jeito de atender que ela inventou em anos | uma resposta sobre o futuro do guichê |
| Davi, motoristas | quem está no ponto às 5h | tempo de garagem para testar leitores | hora paga, e o crédito do ADR 3 |
| Rogério, aplicativo | a tela que ele prometeu melhorar | a liberdade de gravar direto | ouvir o que a regra lhe tirou |
| Caíque, operação | o domingo da equipe | o sono, por nove meses | escala escrita e folga depois de cada ensaio |
| A contadora | um dia que fecha | o detalhe de cada recarga | poder dizer não ao ADR 4 |

Preencha a segunda coluna antes da terceira. Quem começa pelo que a pessoa vai perder tende a escrever "resiste à mudança", e essa frase não caberia em uma folha que ela pudesse ler.

Falta uma linha, e ela é a mais difícil de escrever: **Nair**. Ela protege o desenho. Pode perder a imagem de quem pensou em tudo. O que deve às outras é dizer cedo onde não pensou.

A última coluna vira trabalho. Duas dívidas dessa tabela não cabem em arquitetura nenhuma, a do guichê e a de Zuleica. As próximas partes cuidam delas.

## As regras: o que cada uma vigia, onde roda e quem acorda
| Regra | Onde roda | Quando reprova |
|---|---|---|
| Só a recarga nova grava nos saldos | na esteira, lendo as permissões do banco | a mudança não entra |
| A mesma chave não soma duas vezes | na esteira, com o pedido repetido | a mudança não entra |
| Quem não é dono do cartão recebe "não" | na esteira | a mudança não entra |
| Todo crédito novo está no legado em até 10 minutos | em produção, a cada minuto | a onda não avança; com 30 minutos, plantão |
| O dia fecha: soma da recarga nova = caixa = ERP | em produção, às 5h | a onda volta a 0% |
| Com a fachada fora, o aplicativo avisa em até 5 s | em ensaio, uma vez por mês | a data da próxima onda cai |
| O legado não recebe pedidos depois de 30 de novembro | na esteira, com data | a esteira para e cobra uma decisão |

São três na esteira a cada mudança, duas em produção, uma em ensaio e uma com data marcada. [aula:tiposfitness] dá os nomes dessas diferenças. O que o projeto cobra é que as três colunas estejam preenchidas. Uma regra sem a terceira é um alarme em uma sala vazia.

A última regra é a mais estranha e a mais útil. Ela **programa a própria reprovação**. Em 1º de dezembro, se o legado ainda estiver recebendo pedidos, a esteira para e alguém precisa escolher: desligar, ou assinar um novo prazo com o preço ao lado. É a decisão da folha 1 voltando sozinha à mesa.

## Quanto vale cada tipo de prova
"Testado" é uma palavra que cobre coisas muito diferentes. Escreva ao lado de cada afirmação a letra da prova que ela tem.

| Letra | A prova é | Um exemplo da Linha Verde |
|---|---|---|
| E | Alguém experiente disse | "O fornecedor garante" |
| D | Está desenhado ou decidido | A seta 5 existe no diagrama |
| C | Passou em um modelo ou na esteira | O pedido repetido somou uma vez |
| B | Foi ensaiado com as peças de verdade | A fachada foi derrubada no domingo |
| A | Foi visto em produção, por alguém que não o construiu | Dona Lurdes, do guichê, contou o caixa |

A escala é desta aula. Ela não diz que tudo precisa de A. Diz que a frase de cima **não pode ser mais forte que a prova mais fraca de que depende**. Se a volta tem prova B e a cópia tem D, a volta sem perda de crédito tem D.

## Por que muitas dúvidas pequenas fazem uma grande
A frase de Zuleica só é verdadeira se todas as partes forem. Quanto se pode duvidar do todo, conhecendo a dúvida de cada parte?

::: teorema A soma das dúvidas
Uma afirmação $A$ vale sempre que valem $A_1, \dots, A_n$. Seja $d_i$ a chance de $A_i$ ser falsa. Então a chance de $A$ ser falsa é no máximo $d_1 + \dots + d_n$, **qualquer que seja a relação entre as partes**. E a chance de as partes valerem todas juntas é no máximo $1 - \max_i d_i$.
:::
::: demonstracao
Se $A$ é falsa, ao menos uma $A_i$ é falsa, porque todas verdadeiras garantiriam $A$. Logo a chance de $A$ ser falsa não passa da chance de *alguma* $A_i$ ser falsa. A chance de uma união de eventos é no máximo a soma das chances, porque a soma conta mais de uma vez os casos em que duas falham juntas, e nunca deixa um caso de fora. Isso dá a primeira parte.

Para a segunda: "todas valem" está contido em "$A_i$ vale", para cada $i$. Então sua chance é no máximo $1 - d_i$ para todo $i$, e em particular para o maior $d_i$.
:::

Três consequências, para usar na segunda-feira.

**Dividir em mais partes não diminui a dúvida.** Seis partes com 5% cada uma permitem até 30% de dúvida no todo.

**Não é preciso supor independência.** A conta vale mesmo se a mesma equipe cansada tiver escrito todos os testes, que é quando a multiplicação de chances engana.

**O melhor dia de trabalho vai para a maior dúvida barata.** O exercício 10 mostra a conta com seis partes.

::: debate Pôr número na dúvida ajuda ou atrapalha?
**Atrapalha.** Patrick Graydon e Michael Holloway examinaram doze técnicas que calculam a confiança em um argumento. Quase nenhuma tinha sido testada: os autores mostravam um exemplo que dava certo. E a dupla encontrou casos em que o resultado não fazia sentido. Em um deles, vinte perigos bem controlados viravam confiança **muito baixa** no sistema, porque a técnica multiplicava dúvidas pequenas [@graydon2016, resumo e p. 45].

**Ajuda.** O teorema acima mostra que esse efeito não é só defeito da técnica. Se as vinte dúvidas forem verdadeiras, a soma pode ser grande mesmo. O que a crítica derruba é a origem dos números. "5%" dito por alguém que nunca mediu é opinião com casa decimal.

**A posição desta aula.** Use a soma para **ordenar** o trabalho, com números grosseiros, e nunca a mostre à diretoria como "81% de confiança". À diretoria, mostre a letra da prova e a lista das lacunas.
:::

## Por que seguir a cadeia até o fim encontra tudo o que venceu
O terceiro programa seguiu as provas em cadeia: a fachada venceu os ensaios, e os ensaios venceram a ata. Ele não deixou nada para trás?

::: teorema A lista das provas vencidas
Cada prova tem uma lista do que usou: peças ou outras provas. Diga que uma prova **depende** de uma peça se a peça está na lista dela, ou se está na lista de alguma prova de que ela depende. O procedimento que começa pela peça mudada e vai marcando toda prova cuja lista contém algo já marcado termina, e marca exatamente as provas que dependem da peça.
:::
::: demonstracao
*Termina.* Cada prova entra na fila no máximo uma vez, porque só entra quando é marcada, e só é marcada se ainda não estava. O número de provas é finito.

*Só marca o que depende.* Por indução na ordem das marcações. A primeira marcada tem a peça na própria lista. Uma marcada depois tem na lista algo já marcado: a peça, ou uma prova que, por hipótese, depende dela. Nos dois casos, depende.

*Marca tudo o que depende.* Se uma prova depende da peça, existe uma cadeia que vai da peça até ela, em que cada elo está na lista do seguinte. O primeiro elo depois da peça é marcado quando a peça sai da fila. Cada elo marcado entra na fila e, ao sair, marca o seguinte. Logo a prova é marcada.
:::

O teorema protege contra esquecer uma consequência. **Não protege contra uma lista incompleta.** Se a ata não disser em que ensaios se apoiou, nenhuma mudança a vencerá, e ela parecerá eterna. O trabalho humano está em escrever a lista no dia em que a prova nasce, quando ainda se sabe do que ela precisou.

## A migração: seis portas e um último dia
| Porta | Para abrir | Fecha para trás? |
|---|---|---|
| 0. Guichê na fachada, onda em 0% | Duas semanas com o caixa do guichê batendo | Não |
| 1. 5% dos cartões | Fachada derrubada de propósito, e o aplicativo avisou | Não |
| 2. 25% | Duas semanas boas; um quinto dia útil no meio | Não |
| 3. 100% | A conferência das 5h fechou por dez dias seguidos | Não, enquanto a cópia andar |
| 4. Desligar a cópia | Quatro semanas boas em 100% | **Sim** |
| 5. Desligar o legado | Uma pessoa da contabilidade leu um extrato antigo no arquivo novo | Sim |

A porta 0 não estava na folha. Com ela, o primeiro risco da fachada é corrido **sem mover um crédito de lugar**: todos os pedidos passam por ela e continuam indo para o legado. Se a fachada for ruim, descobre-se antes de haver dados divididos. [aula:strangler] mostra a mesma manobra em outro caso.

A coluna da direita guarda a informação mais importante do plano. O ponto sem retorno não é a onda de 100%. É o dia em que alguém desliga a cópia para economizar uma fila. Escreva essa data em vermelho e o nome de quem pode autorizá-la.

# quebre
## O atalho reprovado tinha um motivo
Na parte curta, alguém ligou a fachada direto nos saldos, e a vistoria barrou. Foi um acerto, e deixa uma pergunta sem dono: **por que a pessoa fez aquilo?** Porque a tela demorava a mostrar o crédito, e Davi reclamou em nome de quem espera no ponto.

Uma regra que reprova sem que ninguém ouça o motivo empurra o atalho para onde a regra não olha. Na próxima vez, ele não será uma seta no desenho. Será uma planilha. O conserto da folha, fazer a fachada **perguntar** em vez de gravar, funciona porque atende ao motivo. Toda reprovação de uma regra de arquitetura merece duas linhas no dossiê: o que caiu, e que necessidade estava por trás.

## Um caso real: o cartão de Melbourne
Em julho de 2005, o estado de Victoria assinou o contrato de um cartão inteligente para trens, bondes e ônibus, o myki. Ele substituiria um sistema que vencia em 2007. A auditoria-geral do estado publicou dez anos depois o que encontrou [@vago2015]. Leia com a pasta da Linha Verde aberta ao lado.

**A frase.** O escopo e o contrato inicial eram ambiciosos demais e vagos [@vago2015, p. x]. Dois anos viraram mais de nove. O orçamento subiu 55%, perto de 550 milhões de dólares australianos [@vago2015, p. ix].

**A convivência.** O sistema antigo só foi desligado em Melbourne em dezembro de 2012. Os 200,1 milhões a mais para mantê-lo, que você viu em "Preveja", são, na leitura desta aula, o preço de um "três meses" escrito sem conta [@vago2015, p. 5-6].

**Quem ficou fora do desenho.** Passageiros de ônibus pagavam a zona errada. Um dos motivos: se a pessoa que dirigia não digitasse a rota certa no painel, o sistema adivinhava a parada pelo satélite. Três datas prometidas para o conserto, em 2011, 2012 e 2013, passaram. O que reduziu o problema foi parar de pedir a memória de quem dirige: a escala do dia passou a ser carregada antes, e a pessoa só tocava em "próxima viagem" [@vago2015, p. 34-35]. **Cobrar a mais foi, de longe, a reclamação mais comum** desde o começo [@vago2015, p. x].

**A prova que não chegava até a frase.** A empresa contratada informava que os aparelhos ficavam disponíveis de 99,8% a 99,9% do tempo. O órgão público mandou gente olhar, e encontrou de 95% a 98% [@vago2015, p. 30]. O contrato pagava incentivo a partir de 99,5%.

```svg alt="Quatro pares de barras: 0,1 e 2%; 0,1 e 4%; 0,2 e 5%; 0,2 e 3%" legenda="Compare as duas barras de cada período. Dados da auditoria de Victoria, convertidos aqui de disponível para parado."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">tempo com aparelhos parados</text><text x="14" y="74" font-size="15" fill="#e6edf3" text-anchor="start">jan a mar 2012</text><rect x="150" y="48" width="3.6" height="16" rx="4" fill="#94a3b8" /><text x="161.6" y="61" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">0,1%</text><rect x="150" y="68" width="72" height="16" rx="4" fill="#fb8b8b" /><text x="230" y="81" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">2,0%</text><text x="14" y="126" font-size="15" fill="#e6edf3" text-anchor="start">mai a jul 2012</text><rect x="150" y="100" width="3.6" height="16" rx="4" fill="#94a3b8" /><text x="161.6" y="113" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">0,1%</text><rect x="150" y="120" width="144" height="16" rx="4" fill="#fb8b8b" /><text x="302" y="133" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">4,0%</text><text x="14" y="178" font-size="15" fill="#e6edf3" text-anchor="start">set a nov 2012</text><rect x="150" y="152" width="7.2" height="16" rx="4" fill="#94a3b8" /><text x="165.2" y="165" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">0,2%</text><rect x="150" y="172" width="180" height="16" rx="4" fill="#fb8b8b" /><text x="338" y="185" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">5,0%</text><text x="14" y="230" font-size="15" fill="#e6edf3" text-anchor="start">mar e abr 2013</text><rect x="150" y="204" width="7.2" height="16" rx="4" fill="#94a3b8" /><text x="165.2" y="217" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">0,2%</text><rect x="150" y="224" width="108" height="16" rx="4" fill="#fb8b8b" /><text x="266" y="237" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">3,0%</text><rect x="20" y="264" width="16" height="14" rx="4" fill="#94a3b8" /><text x="42" y="277" font-size="15" fill="#94a3b8" text-anchor="start">segundo o alarme da empresa</text><rect x="20" y="286" width="16" height="14" rx="4" fill="#fb8b8b" /><text x="42" y="299" font-size="15" fill="#fb8b8b" text-anchor="start">segundo quem foi olhar</text></svg>
```

Ninguém precisou mentir. A disponibilidade era calculada a partir de alarmes automáticos, e um aparelho podia travar a tela para quem passava e continuar conversando com a central [@vago2015, p. 30]. Uma conta desta aula, supondo que as visitas estavam certas: em cada período, o alarme enxergou só entre 2,5% e 6,7% do tempo parado. No pior caso, os aparelhos ficaram parados 4% do tempo, e o relatório contou 0,1%.

Traduza: "a fachada ficou 99,9% no ar, segundo a fachada". Uma peça não é boa testemunha de si mesma. A regra de disponibilidade da Linha Verde precisa ser medida **de fora**, por um celular no terminal que tenta uma recarga de um real a cada cinco minutos.

**A pergunta que ninguém respondeu.** Nenhum dos órgãos responsáveis avaliou se os benefícios prometidos tinham acontecido [@vago2015, p. xiii]. O órgão do tesouro pediu dispensa da avaliação. Um dos motivos: não tinha acesso ao estudo que justificara o gasto, um documento reservado de outro governo [@vago2015, p. xiii]. O dossiê existia e não estava ao alcance de quem precisava dele.

::: limite O que esse caso não prova
É um projeto estatal gigantesco, com 23.500 aparelhos e uma empresa contratada. Auditorias procuram falhas. O próprio relatório lembra que cinco anos ou mais eram comuns em cartões de outras cidades [@vago2015, p. 5]. Ele não mostra que um dossiê melhor teria evitado o atraso. Mostra que perguntas simples, quem opera, quem mede, quanto dura, ficaram sem resposta por anos.
:::

## Onze anos depois, a mesma cidade
Em 2026, a mesma auditoria examinou a troca **do** myki por um sistema novo. A comparação é rara e boa de ler. A entrega agora é em fases. Os leitores novos entendem os cartões velhos, há sempre um sistema funcionando, e voltar atrás é possível se uma função falhar [@vago2026, p. 2]. As lições da migração gradual estão ali.

E alguns buracos voltaram. Antes de assinar, o departamento foi avisado de que o cronograma da empresa era otimista e sem detalhe. Não tratou disso e deixou para depois. Vieram a disputa, seis meses de contrato parado, 18 meses de atraso e 136,8 milhões a mais [@vago2026, p. 8]. O novo calendário **não tem folga nenhuma**, e as fases mais difíceis ainda não tinham plano detalhado. Entre elas está converter os cartões antigos, com o saldo dentro [@vago2026, p. 8-9].

É a folha 6 de um dossiê, escrita pela auditoria. As lacunas eram conhecidas, e estavam em um parecer. Faltou que estivessem **na página que se assina**.

## No Brasil: o cartão antes do guichê
Lucia Recena, em seu mestrado na UFPE, contou a história de projetos de bilhetagem em cidades brasileiras. Dois deles valem por um curso.

**Belém, 1997 a 1999.** Chegaram a ser distribuídos cerca de 360 mil cartões de estudante. Muitos saíram com foto trocada ou duplicada, e o cadastro registrava 581 mil estudantes, perto do dobro do que havia antes. As empresas de ônibus e o órgão público discordaram de quem pagaria o segundo lote. A cidade **voltou às carteiras antigas**, e 400 mil cartões foram inutilizados [@recena2006, p. 45-46]. A volta existia, e foi usada. Custou os cartões.

**São Paulo, a terceira tentativa.** O sistema entrou em funcionamento sem validadores em todos os ônibus e sem postos de venda suficientes, em linhas de onde se tirou a pessoa que cobrava. Sem ter onde comprar o bilhete, a população deixou de pagar, a evasão disparou e o processo foi interrompido. O Bilhete Único, que começou em 2004, manteve o posto de quem cobra [@recena2006, p. 49].

O segundo caso é o guichê da Linha Verde, em tamanho de metrópole. O desenho tinha cartão, validador e central. **Faltou a pessoa que tem dinheiro na mão e nenhum lugar para trocá-lo por crédito.**

A dissertação reúne a memória de documentos e de especialistas da área, com a visão de quem defende que o órgão público conduza esses projetos. As empresas talvez contassem Belém de outro jeito.

## O dossiê mente quando a frase de cima é vaga
"O sistema é seguro, robusto e escalável." Nenhuma prova a sustenta, porque nenhuma prova a contradiz. Greenwell e colegas encontraram palavras ambíguas entre os defeitos de dois dos três argumentos que leram, e em um deles os dois leitores não concordaram sobre **quais** eram as ambíguas [@greenwell2006, p. 2-4].

Três consertos que cabem em uma linha.

| Frase vaga | Frase que pode cair |
|---|---|
| "A volta está garantida" | "Até a porta 4, voltar para 0% leva menos de 10 minutos e não perde crédito" |
| "Alta disponibilidade" | "Um celular no terminal consegue recarregar em 99 de cada 100 tentativas, das 5h à meia-noite" |
| "Dados protegidos" | "Quem atende no guichê vê o saldo, e não vê por onde a pessoa andou" |

A terceira lembra algo que a folha não disse. O cartão guarda a hora e a linha de cada viagem. Isso conta onde uma pessoa mora, trabalha e reza. É dado pessoal que o projeto não pediu para ter, e o dossiê precisa de uma linha sobre ele. [aula:cia] e [aula:menorpriv] dão as perguntas.

## Seis maneiras de um dossiê bonito enganar
Usman Gohar e colegas juntaram objeções reais a argumentos de segurança, de dez artigos, e as organizaram em sete famílias [@gohar2025, p. 3]. A amostra é pequena, e eles dizem isso. Escolhemos as que mais servem a uma banca de arquitetura e as traduzimos.

- **A parte vale pelo todo.** Cada serviço passa nos seus testes. Ninguém testou a conversa entre eles.
- **Ninguém reclamou, logo está certo.** Oito semanas sem chamado provam que não houve chamado. Dona Lurdes pode ter parado de ligar.
- **A prova é de outro lugar.** "A mesma fachada funciona em outra cooperativa", com um décimo dos cartões.
- **O requisito envelheceu.** O limite de três segundos veio da época em que o aplicativo só mostrava horário.
- **A medida é a errada.** Mede-se o tempo da fachada, e a pessoa espera o do celular.
- **O necessário passa por suficiente.** "Temos cópia de segurança" é verdade. Alguém já restaurou uma?

Use a lista ao contrário: escolha uma família por dia e tente derrubar **o seu próprio** dossiê com ela.

## Quem o dossiê deixa mais fraco
Um dossiê dá poder a quem escreve bem. Dona Lurdes sabe mais sobre recarga do que qualquer pessoa da banca, e nunca escreveu um ADR. Se a única maneira de discordar for um comentário na ferramenta, ela não discorda. A lacuna do guichê teria chegado à rua.

Há outra perda. Escrever quem decidiu, em que dia e com que prova protege a organização, e assusta quem assina. Em uma casa que pune, a folha 6 virá vazia. No caso japonês, o nome de cada pessoa ficava registrado ao lado da afirmação, e o autor viu nisso um incentivo para não afirmar sem prova [@kuramitsu2016, seção Accountability, rebuttals, and revision]. Também pode ser um incentivo para **calar**. As duas leituras cabem no mesmo desenho, e o que decide é o que acontece com a primeira pessoa que admite não saber.

Por isso a regra desta aula para bancas: a pessoa que trouxe uma lacuna não é a mesma que ganha a tarefa de resolvê-la. Se for, ninguém traz a segunda.

## A pergunta de Dona Lurdes não era sobre a tela
O ADR 2 ficou uma semana aberto a comentários do guichê. A tela nova recebeu onze sugestões. Na sexta, Dona Lurdes fica depois do turno e pergunta outra coisa: "quando todo mundo recarregar pelo celular, o guichê fecha?".

Nair tem três respostas prontas, e todas são ruins. "Ninguém falou em fechar" é verdade e foge da pergunta. "Isso não é da arquitetura" também é verdade, e quem trouxe a mudança foi ela. "Claro que não" é gentil, e ela não tem como saber.

**A pergunta tem conta.** São 2 mil recargas por dia, 600 no guichê, 75 para cada uma das oito pessoas. Se a parte em dinheiro cair de três em dez para uma e meia, serão 37 ou 38 para cada uma. O projeto não prevê isso em folha nenhuma. Também não prevê o contrário. Uma decisão com esse tamanho estava escondida em um silêncio.

E há uma troca que ninguém disse em voz alta. O projeto precisa que o guichê treine, teste, confira o caixa até ele bater por duas semanas e diga onde a tela falha. Está pedindo ajuda a oito pessoas para construir algo que talvez dispense quatro. **Elas já fizeram essa conta.** A arquiteta foi a última a saber.

### Três caminhos, e o preço de cada um
**Seguir e não tocar no assunto.** O prazo se mantém. As sugestões param, sem que ninguém diga por quê, e o próximo buraco do desenho aparece na rua.

**Pedir a Zuleica uma garantia de emprego.** É o que mais acalma. Se ela a der por pressa e não puder cumprir, a perda será maior do que a do silêncio.

**Levar a pergunta a quem decide, antes da porta 0, e escrevê-la na folha 6.** Custa duas semanas, porque a diretoria só se reúne no fim do mês. Pode vir uma resposta de que ninguém gosta. E a mudança ganha uma opositora com motivo, se a resposta for sim.

Nair escolhe o terceiro. A linha nova da folha 6 diz: "O que acontece com as oito pessoas do guichê se o dinheiro cair pela metade? Pode custar a ajuda delas, e a confiança de quem não tem celular. Zuleica, com as oito na sala, antes da porta 0." Ela mostra o texto a Dona Lurdes antes de mostrá-lo à presidência. (A folha 6 que você lerá em "Agora você" é a da semana anterior, e ainda não traz essa linha.)

A resposta veio, e não foi inteira. Ninguém será dispensado até o fim da migração. Depois disso, a cooperativa **não promete**. Duas pessoas pediram para aprender a conferência das 5h. Uma procurou outro emprego. Dona Lurdes continuou a apontar defeitos, e passou a dizer "eu acho que" com menos cuidado.

### O que se sabe sobre chamar quem usa
Jun He e William King juntaram 82 estudos sobre a participação de quem usa no desenvolvimento de sistemas. O benefício existe e é de mínimo a moderado. Aparece mais em atitudes, como aceitar o sistema, do que em produtividade. A recomendação deles separa dois motivos para chamar alguém: se você quer aceitação, a pessoa precisa se envolver de verdade; se quer um sistema melhor, precisa trazer o que sabe do trabalho [@he2008]. Lemos o resumo. A Linha Verde queria a segunda coisa e quase pagou só com a aparência da primeira.

Há um resultado mais incômodo. Allan Lind, Ruth Kanfer e Christopher Earley mostraram que opinar antes de uma decisão faz o processo parecer mais justo. Opinar **depois**, sem chance de mudar nada, também faz, em grau menor [@lind1990]. Lemos o resumo. Dá para ler isso como receita: escute no fim, que as pessoas saem satisfeitas. É o uso que esta aula recusa. Se a decisão está tomada, diga que está tomada, e pergunte só sobre o que ainda pode mudar.

::: exercicio Responda a Dona Lurdes hoje
Ela perguntou se o guichê fecha. Você não sabe, e quem decide só se reúne em duas semanas. Escreva o que diria, em até seis frases.
:::
::: solucao
Uma versão: "Não sei, e devia ter feito essa pergunta antes da senhora. Este projeto pode diminuir o movimento do guichê, e hoje ninguém decidiu o que acontece com vocês se isso ocorrer. Eu não tenho poder para prometer nada sobre emprego. O que eu posso fazer é pôr a pergunta na folha que Zuleica precisa ler antes de começarmos, e escrevi assim: posso lhe mostrar? A reunião é no dia 26, e pedi que vocês oito estejam na sala. Até lá, se a senhora preferir não ajudar com a tela, eu entendo."

**Correção, de 0 a 5.** Admite que não sabe e que a pergunta procede (1). Diz o que está fora do próprio poder (1). Dá um passo concreto com data (1). Mostra o texto antes de levá-lo para cima (1). Deixa a pessoa livre para não ajudar, sem castigo (1). Zero no total para quem promete que ninguém perde o emprego.
:::

**Um degrau acima.** Quem é principal inclui em todo dossiê a pergunta "de quem é o trabalho que diminui se isto der certo?", e a faz antes de pedir ajuda a essa pessoa. Uma diretora olha para o documento em que aprovou o projeto. A justificativa falava em "ganho de eficiência no atendimento". **O guichê leu essa frase meses antes de Nair.** Quem assina uma economia sem dizer de onde ela sai deixa para a arquiteta, em uma sexta à noite, uma conversa que era sua.

## Quando não fazer um dossiê destes
**Se a mudança se desfaz em um dia**, um ADR e um teste resolvem. [aula:reversivel] ajuda a separar.

**Se ninguém vai decidir com ele.** Um dossiê para "documentar" o que já está no ar é outro gênero, mais curto, e não precisa de alternativas recusadas que ninguém considerou.

**Se a pergunta é se o problema existe.** Antes de seis folhas, passe uma manhã no guichê.

**Se a pressa é verdadeira.** Com o legado parado, desenhe em um quadro, tire foto, aja, e escreva a folha 6 no dia seguinte. É a única que não dá para reconstruir depois, porque a memória apaga justamente as dúvidas.

# agora
## O dossiê da Linha Verde, preenchido
As seis folhas abaixo são o projeto do nível, pronto para a sala. Tudo é fictício. Leia como quem vai assinar: a cada frase, pergunte que prova a sustenta e em que folha ela está.

::: exemplo Folha 1. A frase
**Pedimos** autorização para trocar a recarga do cartão, em portas, e 162 mil para manter dois sistemas por até nove meses (18 mil por mês). Quem decide: a presidência, em 2 de março.

**O que a assinatura de 2 de março libera.** Só a porta 0. As outras esperam o custo em três anos e a análise de privacidade, que o ADR 1 ainda não tem.

**Afirmamos** que ninguém perde crédito e que nenhum ônibus para por causa da troca. Prova mais fraca de que essa frase depende: **C**, a cópia para o legado, testada em modelo e ainda não em produção.

**Prazo.** Quatro chances em dez de terminar em três meses; nove em dez, em nove. Voltamos aqui no terceiro mês com os números reais.

**Recusamos** a virada única, porque uma falha atinge 40 mil cartões na hora do trabalho; e uma API na frente do antigo, porque a espera de um dia continua.

**Paramos se** a conferência das 5h achar diferença que ninguém explica em 24 horas.

**O que mais nos preocupa** está na folha 6. Leia antes de assinar.
:::

::: exemplo Folha 2. O desenho
**Contexto.** Quatro pessoas: quem recarrega pelo aplicativo (7 em cada 10 recargas), quem recarrega em dinheiro no guichê (3 em cada 10), quem atende no guichê, quem dirige. Dois sistemas vizinhos: a operadora de pagamentos e o ERP.

**Contêineres que executam.** Aplicativo, tela do guichê, fachada, recarga nova, legado, leitor do ônibus. **Que guardam.** Saldos, fila da cópia.

**Setas.** Sete, na tabela da parte "Linha a linha", cada uma com verbo, espera e o que acontece se falhar.

**O que este desenho não mostra.** Onde cada peça está instalada. A fachada tem duas cópias no mesmo prédio, e uma queda de energia derruba as duas.
:::

::: exemplo Folha 3. As decisões
**ADR 1. Ondas atrás de uma fachada.** *Contexto:* 40 mil cartões, ônibus que não param. *Decisão:* desviar 5%, 25% e 100%. *Preço:* dois sistemas e uma peça no caminho de todos. *Recusadas:* virada única; API sobre o legado. *Rever se:* a conferência achar diferença sem explicação, ou passar o nono mês. *Nível:* 4, estratégico. *Propôs:* Caíque. *Assinam:* Zuleica e Nair, por enquanto até a porta 0.

**ADR 2. O guichê entra pela fachada antes da primeira onda.** *Contexto:* três em cada dez recargas são em dinheiro e gravam direto no legado. *Decisão:* trocar a tela do guichê primeiro, com a onda em 0%. *Preço:* quatro semanas a mais e treino para oito pessoas. *Recusadas:* copiar nos dois sentidos, porque cria dois donos ([aula:bidirecional]); deixar o guichê para o fim, porque o cartão da onda ficaria com dois saldos. *Rever se:* a fila do guichê passar de dez minutos. *Nível:* 3, plataforma. *Propôs:* Caíque. *Assina:* Nair, depois de uma semana de comentários com o guichê. *Porta nova para quem ataca:* a tela do guichê, com um acesso por pessoa.

**ADR 3. Sem sinal, o ônibus aceita uma viagem.** *Decisão:* o leitor usa a lista da madrugada; se o saldo não cobrir, libera uma viagem e cobra depois. *Preço:* até 900 reais por mês de viagens não pagas, estimativa. *Recusada:* negar a viagem, porque deixa alguém no ponto por falha nossa. *Rever se:* passar de 2 mil reais em um mês. *Nível:* 4, estratégico. *Propôs:* Davi, pelos motoristas. *Assinam:* Zuleica e Nair. *Em três anos:* até 32.400 reais.

**ADR 4. Um lançamento por dia no ERP.** *Decisão:* total por forma de pagamento, com contagem e identificador do dia. *Preço:* o ERP não responde de quem era cada recarga. *Recusada:* um documento por recarga, 60 mil por mês. *Rever se:* a contabilidade precisar do detalhe mais de duas vezes por mês. *Nível:* 3, plataforma. *Propôs:* Rogério, que lidera o aplicativo. *Assina:* Nair, com a contadora nos comentários.
:::

::: exemplo Folha 4. Ameaças e regras
| Seta | O que pode dar errado | Regra que vigia | Prova hoje |
|---|---|---|---|
| 1 | Outra pessoa recarrega ou consulta um cartão | quem não é dono recebe "não" | C |
| 2 e 3 | A fachada cai | o aplicativo avisa em até 5 s | B, ensaio de 22 de fevereiro |
| 4 | O mesmo pedido soma duas vezes | uma chave, um crédito | C |
| 5 | A cópia para e ninguém nota | crédito no legado em até 10 minutos | C |
| 6 | O leitor fica com lista velha | a hora da lista aparece para quem dirige | D |
| 7 | O dia não fecha | recarga = caixa = ERP às 5h | C |

**O ensaio de 22 de fevereiro.** Caíque derrubou a fachada em um domingo, às 3h. Na primeira vez, 22 minutos até o tráfego voltar ao legado. Na terceira, 6. Com 300 recargas por hora no pico, são 110 pessoas esperando, ou 30.
:::

::: exemplo Folha 5. A migração
**Portas** de 0 a 5, na tabela da parte "Linha a linha". Uma decisão por semana, na segunda-feira, por Caíque e Dona Lurdes. **Qualquer uma das duas pessoas pode dizer "espera".** Avançar exige as duas.

**Como voltar.** Onda em 0% na configuração, 6 minutos no último ensaio. Vale até a porta 4.

**O último dia da volta.** O dia em que a cópia for desligada. Só a presidência autoriza, por escrito.

**Desligar o legado.** Previsto para 30 de novembro. A regra com data reprova em 1º de dezembro. Antes: extratos de cinco anos lidos por uma pessoa da contabilidade no arquivo novo.
:::

::: exemplo Folha 6. O que ainda não sabemos
| Lacuna | O que pode custar | Quem vai olhar, e quando |
|---|---|---|
| A fachada aguenta o quinto dia útil? | Fila no aplicativo na hora do salário | Nair, antes da porta 2 |
| As duas cópias da fachada dividem a mesma energia | Todos sem recarga | Caíque, até 20 de março |
| O leitor de 14 ônibus antigos entende a lista nova? | 14 ônibus sem cobrar | Davi, na garagem, até 9 de março |
| Por quanto tempo guardamos onde cada pessoa andou? | Dado pessoal sem motivo | Zuleica com o jurídico, até 30 de março, antes da porta 1 |
| Quanto o ADR 1 custa em três anos? | Assinar o preço de nove meses como se fosse o inteiro | Contabilidade e Caíque, até 20 de março |
| O fornecedor do ERP cobra pelo lançamento diário? | Conta inesperada | Contabilidade, antes da porta 0 |

**O que esta folha não consegue listar:** aquilo em que ninguém pensou. Três pessoas de fora da equipe a leram: uma motorista, uma atendente e a contadora. A segunda acrescentou a linha dos ônibus antigos.
:::

Confira as costuras. Os 162 mil da folha 1 são 9 vezes 18. Agora aplique a regra da prova mais fraca. A folha 1 diz que a prova mais fraca é C. Na folha 4, a linha do ônibus tem D, e a frase de cima promete que "nenhum ônibus para". **A folha 1 está mais forte do que deveria.** Ou a linha 6 ganha um ensaio na garagem, ou a frase muda. Um dossiê preenchido por uma aula também tem lacuna, e você acabou de ver como se acha uma.

## Se você prefere partir de um sistema que existe
O seu dossiê pode ser sobre um sistema inventado, do seu trabalho com nomes trocados, ou de um projeto aberto. Três projetos da autora do curso servem de base, com licença MIT. Faça uma cópia para a sua conta (*fork*) e trabalhe nela. Os três rodam no seu computador. Os dois primeiros usam dado sintético, nunca foram postos em uma nuvem de verdade e dizem isso. A aula continua inteira sem eles.

| Projeto | O que aproveitar | O que precisa ser seu | Pronto quando |
|---|---|---|---|
| [case-ml-scoring-api](https://github.com/sophie-pyxis/case-ml-scoring-api): uma API de nota de crédito que pode ser chamada duas vezes | `docs/architecture.md` liga cada qualidade a um teste; oito ADRs curtos; a separação entre regras e adaptadores | O contexto em C4, que a pasta não traz como figura. Uma regra nova: `service.py` não importa web nem banco. Um plano para trocar SQLite por outro banco com pedidos chegando | A regra reprova quando você põe `import sqlite3` em `service.py`, e volta a passar quando tira |
| [case-beverage-sales-lakehouse](https://github.com/sophie-pyxis/case-beverage-sales-lakehouse): cargas de vendas que só aparecem depois de conferidas | O ADR 0004, substituído pelo 0005, com o defeito que motivou a troca | O plano de migração de quem ainda abre a pasta da tabela direto. O README admite que esses leitores veem dado sem conferência | O plano tem portas, um último dia da volta e uma regra com data que reprova o acesso direto |
| [adr_hub](https://github.com/sophie-pyxis/adr_hub): um arquivo de decisões que sabe qual valia em cada dia | O ADR 0008 separa o dia em que uma decisão é aprovada do dia em que ela vale | Os seus quatro ADRs, com as duas datas. Diga em que intervalo a decisão nova já estava aprovada e a velha ainda valia | Outra pessoa responde, só com os seus registros, "que regra valia em 10 de abril?" |

Escolha um, e não os três. O que a banca vai avaliar é a parte da terceira coluna. Copiar o desenho pronto e trocar as cores é visível em cinco minutos.

## Como corrigir um dossiê
São 20 pontos. Use para o seu e para o de outra pessoa.

| Critério | 0 | 1 | 2 | Peso |
|---|---|---|---|---|
| **A frase** | Tema ou adjetivo | Afirmação que pode ser falsa | Também diz quem decide, quando, e o que faria parar | 1 |
| **O desenho** | Caixas sem verbo | Contexto e contêineres coerentes | Todas as pessoas e todas as setas, com o que acontece na falha | 2 |
| **As decisões** | Só o que foi escolhido | Alternativas, preço e revisão | As decisões caras estão todas ali, cada uma com nível, quem propôs, quem assina e os campos que o nível pede. Quem não é da tecnologia tomou ao menos uma | 1 |
| **As regras** | "Vamos testar" | Uma roda e já reprovou uma vez | Cada ameaça tem regra, lugar e pessoa, ou uma lacuna declarada | 2 |
| **A migração** | Uma data | Portas com critério | O último dia da volta, a prova de que os dados voltam e o prazo com chance | 2 |
| **As provas** | "Testado" | Tipo de prova ao lado da afirmação | A frase de cima não passa da prova mais fraca | 1 |
| **As lacunas** | Não há folha 6 | Há, escrita pela equipe | Alguém de fora acrescentou uma linha | 1 |

**De 16 a 20:** vá à sala. **De 11 a 15:** volte às linhas com zero ou um. **Até 10:** a ideia pode ser ótima, e ainda não dá para saber.

Acima da soma, há dois vetos. **Reprova** o dossiê que diz que a volta funciona sem mostrar que os dados voltam. E reprova o que não tem folha 6. Os pesos são escolha desta aula. Se mudar os seus, mude antes de ler.

**À parte, cinco pontos sobre as pessoas.** Não entram na soma dos 20, para que ninguém compense uma volta sem prova com uma boa conversa. Dê um ponto por item: alguém que perde com a mudança foi ouvido **antes** da decisão, e uma página mudou por causa disso; a folha das pessoas poderia ser lida por cada uma delas; quem assina soube da pior notícia antes da banca; está escrito que trabalho diminui se der certo, e quem responde por isso; quem trouxe uma ideia aparece com o nome ao lado dela. **De 0 a 2**, adie a banca uma semana e vá conversar.

Uma turma de mestrado na Holanda usa tabelas assim, em um curso em que quatro pessoas estudam e documentam um sistema aberto de verdade. A equipe que ensina publicou as suas, linha por linha [@vandeursen2017, p. 7-9 do relatório]. Dois resultados da pesquisa com a turma interessam a você. Um quarto das pessoas não achou útil a revisão que **recebeu**. Ninguém disse que foi inútil **escrever** uma [@vandeursen2017, p. 4 do relatório]. Responderam 48 de 104, e é opinião, não medida de aprendizado. Mesmo assim: corrija o dossiê de alguém antes de entregar o seu.

## Quarenta minutos de banca
Um roteiro que cabe no tempo e deixa espaço para o que importa.

1. **Quatro minutos.** Leia a folha 1 em voz alta e a folha 6 logo em seguida. As lacunas antes do desenho.
2. **Seis minutos.** O desenho, seguindo **uma** recarga: a de Dona Lurdes, em dinheiro, na sexta às 18h.
3. **Dez minutos.** A pior ameaça, com a regra reprovando na tela. Quebre algo de propósito e mostre o vermelho.
4. **Quinze minutos.** Perguntas. Uma pessoa anota as que ninguém soube responder: elas entram na folha 6.
5. **Cinco minutos.** Quem decide diz o que decidiu, com as próprias palavras.

O terceiro passo é o que as bancas lembram. Uma tela verde pede confiança. Uma tela que fica vermelha quando deve **mostra** por que confiar.

## Oito perguntas que a banca fará
| Pergunta | O que uma boa resposta contém |
|---|---|
| Qual é a parte mais fraca? | Uma linha da folha 6, a data e o que se faz até lá |
| Quem usa o sistema e não foi ouvido? | Um nome, ou "ninguém do turno da noite; falamos na quinta" |
| Se a volta for às 7h de uma segunda, o que a pessoa no ponto vê? | A frase que aparece na tela, e não o nome da peça |
| Que teste de vocês já reprovou? | O dia, o motivo e o que mudou |
| Por que não comprar pronto? | O ADR que diz, ou a confissão de que falta |
| Quem apaga a peça provisória? | Uma pessoa, uma data e uma regra que cobra |
| O que o ERP enxerga disso? | Os três números que precisam bater |
| O que vocês fariam com o dobro do dinheiro? | Uma lacuna que sairia da lista. "Nada" também serve, se for verdade |

## Antes da banca, com quem já prometeu
A folha 1 diz quatro chances em dez de acabar em três meses. Uma semana antes da banca, Nair descobre no jornal do bairro uma frase de Zuleica: "em três meses, o crédito cai na hora". Ela falou de boa-fé. A primeira folha, meses atrás, dizia três meses, e foi Nair quem a escreveu.

Levar o número novo direto à banca seria correto e cruel. Zuleica o ouviria diante de seis pessoas, com a entrevista na memória de todas, e defenderia a data. Suavizar o número na folha seria gentil e falso. Sobra a conversa a duas, que tem um risco próprio: **parecer combinação**. Por isso Nair decide antes o que não está à venda. A forma de contar se discute. Os 40% não.

"Zuleica, a data de três meses saiu da minha primeira folha, e eu errei: contei o plano perfeito. Refiz a conta. Há quatro chances em dez de cumprirmos. Com nove meses, são nove em dez. Isso vai estar na primeira página na segunda, e eu não queria que você lesse lá."

Zuleica fica em silêncio. Depois diz: "você sabe quantas vezes repeti isso?". E, um pouco mais tarde: "e se a gente tirar esse quadro da página e eu explico de viva voz?".

É um pedido humano, e a resposta é não. Quem assina com Zuleica, e quem vai cobrar as duas daqui a um ano, lê a página. Nair oferece o que pode ceder: pôr ao lado do prazo o que a cooperativa **consegue** anunciar já. "Antes da primeira onda, o guichê inteiro vai estar na tela nova, e nenhum crédito terá mudado de lugar." É menor do que a promessa do jornal. É verdade.

**O que custou.** Zuleica corrigiu a data em público, e um conselheiro usou isso contra ela. Nair perdeu, por algumas semanas, o acesso rápido que tinha à presidência. A arquitetura não ganhou a banca com esse gesto. Ganhou o direito de ser acreditada no terceiro mês, quando voltar com os números reais.

::: exercicio Noventa segundos com quem prometeu
Escolha uma promessa que alguém acima de você já fez e que a sua conta não sustenta. Fale em voz alta, em até noventa segundos, e grave. Depois ouça uma vez, contando só as frases em que **você** aparece como parte do erro.
:::
::: solucao
**Correção, de 0 a 5.** A notícia vem nos primeiros vinte segundos (1). Diz o número e o que ele supõe (1). Assume a sua parte, se houver, e não inventa uma se não houver (1). Diz o que não vai mudar na página (1). Oferece algo verdadeiro que a pessoa possa dizer em público (1).

Tire um ponto se você usou "infelizmente" para adiar o número. Tire dois se pediu segredo à outra pessoa: a conversa a duas serve para dar tempo, e não para decidir no lugar da banca.
:::

**Um degrau acima.** Quem é principal nunca entrega uma data sem a chance escrita ao lado, porque sabe que a data viaja sozinha. "Três meses" cabe em uma manchete. "Quatro chances em dez" não cabe. Uma diretora, no lugar de Zuleica, repara no que fez com a primeira folha: achou o prazo ótimo, não perguntou como tinha sido calculado e foi contar. **Se a boa notícia não recebe pergunta nenhuma e a má recebe vinte, a equipe aprende qual das duas trazer.**

## Uma resposta por escrito: "a arquitetura bloqueou"
A banca quer ver a regra que reprova. O time quer ver como você trata quem foi reprovado. Esta parte da entrega é uma mensagem.

::: exercicio Segunda-feira, 8h10
O atalho que ligava a fachada aos saldos foi reprovado na sexta. Rogério, que lidera o aplicativo, escreve a Zuleica, com cópia para Nair:

"Na nossa versão, o crédito aparecia na hora. A arquitetura bloqueou. Davi me cobra todo dia no terminal, e, sinceramente, essa fachada não serve."

O que Nair sabe:

1. A mensagem automática dizia só "regra 1 reprovada".
2. O ADR 1, assinado por Zuleica e por ela, diz que os saldos têm um dono.
3. O conserto, a fachada perguntar em vez de gravar, foi sugerido em um comentário às 19h de sexta. Ninguém avisou Rogério.
4. Rogério mediu 40 recargas no fim da tarde. Seis passaram dos 3 segundos que o desenho promete.

Escreva a resposta de Nair, em até dez linhas, com Zuleica em cópia. Depois, em duas linhas, diga que hipótese você faz sobre o que há por trás da mensagem e como a conferiria.
:::
::: solucao
**Uma resposta que se defende.** "Rogério, você tem razão em dois pontos. O aviso de sexta citou a regra sem dizer o motivo, e a nossa sugestão ficou em um comentário que ninguém mostrou a você. A regra existe porque, com duas peças gravando, a mesma recarga pode somar duas vezes. Está no ADR 1, que Zuleica e eu assinamos. Davi precisa ver o crédito cedo, e isso continua de pé: proponho que a fachada pergunte à recarga nova. Olhamos juntos hoje, às 14h? As suas seis recargas lentas são um problema do desenho, e não do seu time. Trago a medição da fachada na quarta. Se ela não couber nos 3 segundos, o ADR volta à mesa."

**A hipótese.** A fachada tirou do time do aplicativo uma escolha que era dele, e talvez seja isso que incomoda. Confira perguntando, às 14h: "o que vocês deixaram de decidir por causa dela?". Com qualquer resposta, 6 em 40 continuam lentas. **Uma objeção pode vir com um receio junto e estar certa.**

**Critérios, 10 pontos.** Reconheceu as duas falhas da arquitetura: 2. Deu o motivo da regra em uma frase que Davi entenderia: 2. Levou as seis recargas a sério, com nome e data: 2. Ofereceu um caminho que atende Davi: 1. Disse o que reabriria a decisão: 1. Tratou o motivo de Rogério como pergunta: 2. Perde 3 quem pede a Zuleica que imponha a regra, e 3 quem fala a ela do caráter de Rogério.
:::

## Exercícios
As empresas, as pessoas e os números são fictícios.

::: exercicio 1. Básico: afirmação, prova ou lacuna?
Classifique: (a) "a recarga nova é idempotente"; (b) "em 22 de fevereiro, 3h, a fachada foi derrubada, e o aviso apareceu em 4 segundos"; (c) "não sabemos se o leitor antigo entende a lista"; (d) "usamos as melhores práticas do mercado"; (e) "o fornecedor tem certificado".
:::
::: solucao
(a) Afirmação. Pode ser falsa, e ainda não traz prova. (b) Prova, com dia, hora e resultado. (c) Lacuna, e das boas: diz exatamente o que falta. (d) Nem uma coisa nem outra. Nada a contradiz. (e) Prova **de outra coisa**. O certificado fala do fornecedor; pergunte que afirmação do dossiê ele sustenta. Se nenhuma, sai.
:::

::: exercicio 2. Básico: o que vence?
A Linha Verde troca o cadastro de cartões, de onde a recarga nova lê quem é dono de quem. Use a lista do terceiro programa. Que provas vencem? Que prova **deveria** vencer e não está ligada?
:::
::: solucao
Pelo programa, só o teste da dona do cartão. Falta uma ligação. A primeira onda escolhe cartões por um número tirado do cadastro. Se a numeração mudar, um cartão pode trocar de lado no meio da onda, e o ensaio da volta foi feito com a numeração antiga. "Cadastro" deveria estar na lista do ensaio.

A lição está no segundo pedaço. O programa responde certo à lista que recebeu.
:::

::: exercicio 3. Intermediário: começar na segunda?
Recalcule a decisão da parte curta com estes números inventados. Na semana da primeira onda, a chance de a fachada cair no horário de pico é de 10%. Sem ensaio, a volta leva 60 minutos. Com ensaio, 6. No pico são 300 recargas por hora. Adiar uma semana custa 2 mil pessoas esperando um dia pelo crédito, como já esperam hoje. (a) Quantas pessoas ficam sem recarga, em média, em cada caminho? (b) O que a média esconde? (c) Decida.
:::
::: solucao
(a) Sem ensaio: $0{,}1 \times 300 = 30$ pessoas em média. Com ensaio: $0{,}1 \times 30 = 3$.

(b) Que ninguém vive a média. Em nove semanas de dez, zero pessoas. Na décima, 300 pessoas ao mesmo tempo, sem saber por quê, com alguém procurando o procedimento. E as 2 mil do outro lado não perdem nada que tenham hoje.

(c) Ensaiar primeiro. A diferença entre os caminhos é uma semana de um serviço que **já existe assim**, contra um dia ruim que ninguém praticou. Começar na segunda se defende se a data tiver um motivo externo, como o fim do contrato do legado, e se a fachada servir só aos 2 mil voluntários. Quem responde "o risco é de 10%" sem dizer o tamanho do dia ruim ainda não informou quem decide.
:::

::: exercicio 4. Intermediário: a recarga de presente
Zuleica quer que Tom possa recarregar o cartão de Iara. Escreva o ADR em até oito linhas, diga que regra da folha 4 muda e o que **não** pode mudar.
:::
::: solucao
**ADR 5. Recarregar o cartão de outra pessoa.** *Contexto:* famílias recarregam umas pelas outras no guichê, e o aplicativo recusa. *Decisão:* qualquer pessoa identificada pode **somar** crédito em um cartão pelo número. *Preço:* um número digitado errado credita um estranho; a tela mostra só as iniciais antes de confirmar. *Recusada:* exigir autorização de quem é dono, porque a avó de Iara não usa aplicativo. *Rever se:* houver mais de cinco enganos por mês.

A regra "quem não é dono recebe não" se divide em duas: **somar** passa a ser permitido, e **consultar** continua proibido. Tom pode dar 20 a Iara e não pode ver quanto ela tem nem por onde andou.

O que não pode mudar: uma chave, um crédito. E a mudança do teste entra no mesmo dia que a do ADR. Se o teste for apagado antes, por alguns dias ninguém saberá se consultar estava aberto de propósito.
:::

::: exercicio 5. Intermediário: quantas lacunas ninguém viu?
Davi e Caíque leram o dossiê em separado. Davi achou 12 problemas. Caíque, 10. Cinco estavam nas duas listas. (a) Quantos diferentes foram achados? (b) Estime o total pela razão usada em [aula:antiadr]. (c) Por que essa estimativa provavelmente é **baixa** aqui?
:::
::: solucao
(a) $12 + 10 - 5 = 17$. (b) $12 \times 10 / 5 = 24$. Faltariam 7.

(c) A conta supõe que todo problema tem a mesma chance de ser visto, e que uma pessoa não influencia a outra. Os problemas visíveis aparecem nas duas listas, aumentam o número em comum e puxam a estimativa para baixo. O guichê, antes de alguém falar dele, tinha chance zero para quem só lia o desenho. A conta estima o que **aquele tipo de leitura** deixaria passar. Para o resto, troque de leitor: chame a contadora.
:::

::: exercicio 6. Intermediário: uma regra que cobra a saída
Escreva, em prosa precisa ou em código, a regra "o legado não recebe pedidos depois de 30 de novembro". Diga onde ela roda, o que mostra ao reprovar e o que impede alguém de só trocar a data.
:::
::: solucao
**Regra.** "Se hoje é depois de 30 de novembro e a configuração da fachada ainda tem o legado como destino, reprove." Roda na esteira a cada mudança **e** uma vez por dia, porque em dezembro pode não haver mudança nenhuma.

**Mensagem.** "O legado deveria estar desligado desde 30/11 (ADR 1). Cada mês custa 18 mil. Desligue pela porta 5 ou registre um novo prazo com a presidência."

**Contra a troca silenciosa.** A data não mora no teste. Mora no ADR, e o teste a lê de lá. Mudar a data exige mudar a decisão, que tem outra pessoa como revisora. Nada impede duas pessoas de combinar. A regra não prende ninguém: ela garante que o adiamento seja uma **escolha com nome**, e não um esquecimento.
:::

::: exercicio 7. Avançado: cinco dias, seis dúvidas
A frase principal depende de seis partes. A tabela traz a dúvida de hoje, a dúvida depois do trabalho e quantos dias ele leva.

| Parte | Hoje | Depois | Dias |
|---|---|---|---|
| Um dono dos saldos | 2% | 2% | 0 |
| Pedido repetido | 2% | 2% | 0 |
| Dona do cartão | 3% | 3% | 0 |
| Cópia para o legado | 15% | 4% | 2 |
| Guichê | 20% | 3% | 4 |
| Queda da fachada | 25% | 5% | 3 |

(a) Qual é o limite da dúvida total hoje? (b) Com cinco dias, onde gastar? (c) E com nove? (d) Se as partes forem independentes, quanto é a dúvida de hoje? Por que não usar esse número?
:::
::: solucao
(a) $2+2+3+15+20+25 = 67\%$. É um teto, e não uma previsão.

(b) O ganho por dia: cópia, $11/2 = 5{,}5$ pontos; guichê, $17/4 = 4{,}25$; fachada, $20/3 = 6{,}7$. Fachada e cópia cabem nos cinco dias e tiram 31 pontos: sobra um teto de 36%. O guichê sozinho tiraria 17.

(c) Tudo cabe em $2+4+3 = 9$. O teto cai para $2+2+3+4+3+5 = 19\%$.

(d) $1 - 0{,}98 \times 0{,}98 \times 0{,}97 \times 0{,}85 \times 0{,}80 \times 0{,}75 \approx 52\%$. O número é menor e depende de uma suposição falsa: a mesma equipe, a mesma pressa e o mesmo desenho sem guichê produziram as seis partes. Quando uma falha, as outras ficam mais suspeitas.

Repare no que a conta (b) não diz. O guichê é a segunda maior dúvida, fica por último na fila e envolve três em cada dez pessoas que recarregam. Se ele ficar para depois, a porta 0 também fica.
:::

::: exercicio 8. Avançado: a testemunha de si mesma
Um aparelho fica parado uma parte $p$ do tempo. O alarme dele percebe só uma fração $c$ desse tempo. (a) Escreva a disponibilidade informada e mostre que ela nunca é menor que a verdadeira. (b) No caso australiano, em um período, o informado foi 99,8% e as visitas viram 95,0%. Quanto vale $c$? (c) O contrato exige 99,5%. Em 200 visitas ao acaso, você encontra 3 aparelhos parados. Dá para afirmar que a exigência não foi cumprida? E com 10? Use o fato de que, com 0,5% de paradas, a chance de ver 3 ou mais em 200 é de 8%, e a de ver 10 ou mais é menor que uma em um milhão.
:::
::: solucao
(a) O informado é $1 - c\,p$. Como $0 \le c \le 1$, $c\,p \le p$, e portanto $1 - c\,p \ge 1 - p$. O erro tem um sentido só: o alarme **sempre** favorece quem é medido.

(b) $c = 0{,}2/5{,}0 = 4\%$.

(c) Com 3, não. Um serviço dentro do contrato daria esse resultado oito vezes em cem, e a acusação seria apressada. Com 10, sim, se as visitas foram mesmo ao acaso. Se a fiscal foi às estações de que mais reclamam, os 10 falam das piores estações.

Escreva isso no contrato **antes**: quantas visitas, sorteadas como, por quem, e que número encerra a discussão.
:::

::: exercicio 9. Avançado: três dossiês, uma peça comum
Três projetos da cooperativa usam a mesma fachada: recarga, bilhete de estudante e aluguel de bicicletas. Cada dossiê afirma "se a fachada cair, a volta leva 6 minutos", com o mesmo ensaio como prova. (a) O que há de errado com três dossiês corretos? (b) Que afirmação nenhum deles faz? (c) Onde ela deveria morar?
:::
::: solucao
(a) O ensaio foi feito com **um** projeto passando pela fachada. Com três, a queda é dos três, e a mesma pessoa de plantão precisa voltar três rotas. Os 6 minutos valem para a primeira.

(b) "A fachada aguenta os três no mesmo dia, e uma pessoa consegue tirar os três de lá." Nenhum projeto é dono dela, e por isso nenhum a escreve.

(c) Em um quarto dossiê, curto, da própria fachada, com dono e com a soma dos picos. Os três passam a apontar para ele. É o erro da parte pelo todo, na escala de uma casa inteira, e o motivo pelo qual arquitetura de soluções não termina na borda de uma solução.
:::

## Uma questão de qualificação: a conta de água
::: exercicio 10. O que você assinaria?
A autarquia de águas de Lagoa Mansa, fictícia, vai trocar o sistema que transforma leituras de hidrômetro em conta. O ERP emite a cobrança. Hoje é 20 de abril. A equipe pede autorização para desligar o antigo em 1º de julho. Fatos na pasta:

1. A frase da folha 1: "nenhuma casa receberá conta errada".
2. O sistema novo calculou em paralelo por oito semanas, para 52 mil casas. O **total** faturado bate com o antigo, com diferença de 0,02%.
3. Em um anexo: 988 casas têm valor diferente nos dois sistemas. Metade para mais, metade para menos.
4. Outro anexo: 701 dessas casas têm tarifa social. As casas com tarifa social são 9.360.
5. As 14 regras do desenho estão verdes. Três delas não rodam desde março, quando a esteira mudou.
6. A volta foi ensaiada em fevereiro. Em abril, a tabela de leituras mudou de formato.
7. Quem lê hidrômetro corrige leitura por telefone com a central, que grava no antigo.
8. O contrato do antigo se renova por 12 meses em 1º de julho, por 240 mil, se ninguém avisar até 2 de maio.

(a) Que afirmações da pasta estão sem prova, ou com prova vencida? (b) Que fato decide? Mostre a conta. (c) O que fazer até 2 de maio? (d) Escreva a folha 1 que você assinaria, em até oito linhas.
:::
::: solucao
**(a)** *"Nenhuma casa"* já é falsa: são 988 diferenças, e ninguém sabe qual sistema está certo em cada uma. *O total que bate* não prova nada sobre as casas, porque metade para mais e metade para menos se cancelam. *As 14 regras:* 11 têm prova, três têm lembrança. *A volta:* prova vencida pela mudança de formato. *O desenho:* falta a pessoa que lê o hidrômetro, e falta a seta do telefone. Enquanto ela existir, desligar o antigo desliga as correções.

**(b)** O quarto. Entre as casas com tarifa social, $701/9.360 = 7{,}5\%$ divergem. Entre as outras 42.640, são 287, ou 0,67%. A diferença é **onze vezes** mais comum em quem tem menos folga para pagar uma conta errada. Isso aponta para uma causa, provavelmente a regra do desconto, e não para ruído. E transforma um defeito técnico em uma injustiça com endereço.

**(c)** A data de 2 de maio é real, e aceita três respostas. *Avisar que não renova* economiza 240 mil e tira a rede de baixo de um sistema com 988 contas em dúvida. *Deixar renovar* compra um ano e a tentação de usá-lo inteiro. *Negociar três a seis meses*, com a carta de não renovação pronta para o dia 30, é a que esta aula defende. Se a empresa recusar, renove: 240 mil divididos por 52 mil casas são menos de cinco reais por casa, e uma conta errada custa mais que isso a quem a recebe. Também se defende não renovar, se o antigo puder ser mantido só para consulta e a tarifa social continuar sendo calculada nele. É preciso dizer como.

**(d) Uma folha possível.** "Pedimos autorização para passar as contas **sem** tarifa social ao sistema novo em 1º de julho, e prazo até outubro para as outras. Afirmamos que, nas 42.640 casas sem tarifa social, cada diferença foi explicada, uma a uma, antes do corte. Hoje faltam 287. Não afirmamos nada ainda sobre as 9.360 com tarifa social: 701 divergem, e procuramos a causa. O antigo continua ligado, com contrato de seis meses em negociação. As três regras paradas voltam a rodar esta semana, e a volta será ensaiada de novo em 10 de maio, com o formato atual. As correções por telefone passam a gravar no novo antes de qualquer corte. Paramos se uma casa for cobrada a mais e a explicação demorar mais de dois dias."

**Critérios de correção.** (1) Viu que o total igual esconde 988 diferenças: 1 ponto. (2) Comparou as taxas dos dois grupos, com número: 3. (3) Tratou regra parada e volta antiga como prova vencida: 2. (4) Pôs no desenho quem lê o hidrômetro: 1. (5) Deu uma resposta com data para o contrato, e disse o preço: 1. (6) Trocou a frase impossível por uma que pode ser conferida: 1. (7) Escreveu quem fica protegido enquanto a causa não aparece: 1. Quem pediu "mais testes" sem dizer quais fica em 3. Quem separou os grupos de outro modo, por bairro ou por leiturista, e justificou, ganha a nota do item 2.

Separar por tarifa também tem um risco, e merece uma linha: o grupo que fica no antigo pode virar o grupo que ninguém prioriza. Ponha a data de outubro na mesma regra que cobra o desligamento.
:::

## O seu projeto, em quatro encontros
Faça em dupla, se puder. Cada encontro leva hora e meia.

1. **A frase e as pessoas.** Escreva a afirmação. Liste quem usa, quem opera, quem paga e quem perde. Converse com uma dessas pessoas antes do segundo encontro.
2. **O desenho e as setas.** Contexto, contêineres e a tabela com a coluna "se falhar". Conte as setas sem ameaça.
3. **Decisões e regras.** De três a cinco ADRs, com nível e assinatura. Ponha **uma** regra para rodar, e faça-a reprovar na frente da sua dupla.
4. **Migração e lacunas.** Portas, último dia da volta, prazo com chance. Escreva a folha 6 e entregue-a a alguém de fora, com uma pergunta: "quem usa isto e não está aqui?".

Depois, troque com outra dupla e corrija com a tabela. O seu dossiê melhora na hora em que você lê o alheio.

## Um roteiro de pesquisa para um semestre
**Pergunta.** Obrigar a preencher, para cada seta, decisão, ameaça e teste faz as equipes acharem mais lacunas do que pedir um dossiê com as mesmas seções?

**Quem.** De 20 a 30 equipes de três pessoas, de cursos ou empresas, sorteadas em dois grupos.

**Desenho.** Todas recebem a descrição de um sistema com dez lacunas plantadas: cinco visíveis no texto e cinco que só aparecem perguntando a uma pessoa disponível na sala, que responde o que lhe perguntarem. Um grupo usa a tabela por seta. O outro, um modelo com seções.

**Medida.** Lacunas achadas de cada tipo, contadas por duas pessoas que não sabem o grupo. Alarmes falsos. Número de perguntas feitas à pessoa.

**Ameaças.** Quem planta as lacunas conhece a hipótese; peça-as a outra equipe. Três horas não são três meses. E a tabela pode fazer a equipe olhar só para as setas que desenhou.

**O que mudaria a conclusão.** Se a tabela achar mais lacunas do texto e **menos** das que dependem de perguntar, ela é uma boa segunda etapa e uma péssima primeira.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| A dúvida do todo não passa da soma das dúvidas das partes | provado aqui, sem supor independência |
| Seguir a cadeia de listas acha toda prova vencida | provado aqui, **se** as listas estiverem completas |
| Um alarme automático nunca informa mais parada do que houve | provado aqui, para alarmes sem falso positivo |
| Dois leitores experientes acham defeitos diferentes | visto em um estudo pequeno, com três documentos |
| Bilhetagem costuma levar anos, e a convivência custa caro | documentado por uma auditoria, com a lista de doze lugares |
| Calcular a confiança de um argumento dá um número confiável | contestado; doze técnicas examinadas, quase nenhuma testada |
| Um dossiê com lacunas declaradas leva a decisões melhores | aposta desta aula |
| "Três meses" termina em três meses em 40% dos casos | conta com chances inventadas; refaça com as suas |

## O que está em disputa hoje
::: debate O dossiê se escreve antes ou junto?
**Antes.** A decisão precisa de um documento para ser tomada, e quem assina não pode assinar um alvo que anda.

**Junto.** Escrito no fim, ele vira defesa do que já foi feito [@hawkins2025, p. 3]. No serviço japonês, o argumento foi revisto quarenta vezes, e foi a revisão depois da falha que achou a suposição errada no topo [@kuramitsu2016, seção Failure recovery].

**A posição desta aula.** A folha 1 e a folha 6 nascem no primeiro dia e mudam toda semana. O que se congela é uma **versão**, com data, para cada porta. Quem assinou a porta 1 não assinou a porta 3.
:::

::: debate Quem deve conferir o dossiê?
**Alguém de fora.** Quem construiu procura o que confirma. Uma revisão independente faz parte do método de York [@hawkins2025, p. 5].

**As pessoas que sofrem com o erro.** Kuramitsu apostou nelas: desenvolvimento, operação e usuária se contestam, porque cada uma pagaria pelo engano da outra. A operadora fez nove objeções antes de o serviço abrir. A usuária quase não objetou, por conhecer pouco do assunto [@kuramitsu2016, seções Development agreement e Service agreement].

**Onde isso nos deixa.** O caso mostra as duas coisas. Interesse sem conhecimento cala, e conhecimento sem interesse assina. Uma banca precisa de uma pessoa de cada, e de alguém que traduza.
:::

::: debate Uma assistente de inteligência artificial pode escrever as objeções?
**Pode ajudar.** Uma lista de famílias de objeção, como a de Gohar e colegas, é um bom roteiro para uma máquina percorrer, e há grupos testando isso [@gohar2025, p. 2].

**Não resolve.** Ela contesta o que está na pasta. O guichê não estava. E um dossiê escrito e contestado pela mesma ferramenta concorda consigo mesmo com muita elegância.

**Use assim.** Escreva as suas objeções primeiro. Depois peça as dela, e guarde na folha 6 as que você não soube responder.
:::

## Perguntas em aberto, e como investigar cada uma
::: aberto Um dossiê melhor leva a uma troca melhor?
Hawkins propõe o método e o ilustra com um exemplo; não mede o resultado [@hawkins2025]. **Pergunta:** migrações com lacunas declaradas na aprovação têm menos voltas de emergência? **Método:** reunir de 40 a 60 migrações encerradas, contar as lacunas declaradas sem saber o final e comparar por tamanho. **Ameaça:** equipes boas escrevem melhor **e** migram melhor. **Mudaria a conclusão:** nenhuma relação depois de separar por experiência da equipe.
:::

::: aberto Quanto tempo uma prova continua valendo?
Jaradat e colegas marcam a prova como suspeita quando uma peça muda [@jaradat2014, p. 1]. Em um sistema que muda todo dia, tudo fica suspeito. **Pergunta:** que mudanças de fato invalidam um ensaio de volta? **Método:** repetir o ensaio depois de cada uma de cem mudanças e anotar quais o fariam falhar. **Ameaça:** cem mudanças de uma casa não falam por outra. **Mudaria a conclusão:** falhas concentradas em um tipo de mudança, que permitiria ensaiar só quando ele aparece.
:::

::: aberto Quem escreve lacunas, e o que acontece com essa pessoa?
**Pergunta:** o número de lacunas declaradas cai depois que alguém é cobrado por uma? **Método:** ler dossiês de vários anos em uma organização que aceite abri-los, antes e depois de casos conhecidos, e entrevistar quem escreveu. **Ameaça:** quem se calou também se cala na entrevista. **Mudaria a conclusão:** o número não mudar, o que tornaria exagerado o cuidado que esta aula pede.
:::

## Uma folha para a véspera da banca
1. **Que frase eu quero assinada, e o que a tornaria falsa?**
2. **Qual é a prova mais fraca de que ela depende?**
3. **Que seta não tem ameaça nenhuma?**
4. **Os dados voltam, ou só a rota?**
5. **Qual é o último dia da volta, e quem pode autorizá-lo?**
6. **Que prova venceu desde a última versão?**
7. **Quem mede, e é a mesma peça que está sendo medida?**
8. **Quem usa isto e não está no desenho?**

Se só houver tempo para uma, fique com a oitava. As outras sete se respondem com a pasta aberta. A oitava só se responde fora dela.

## O que faria esta aula mudar
- Um estudo em que equipes com a tabela por seta deixem passar mais gente esquecida do que equipes sem ela.
- Bancas mostrando que a folha 6 foi usada para punir, e não para decidir. O conselho passaria a ser proteger antes de pedir.
- Um método de medir confiança que tenha sido testado contra sistemas que falharam. As letras dariam lugar a números.

Aqui termina o nível. Ele começou em [aula:decisao], separando o que é caro de desfazer do que é detalhe. Termina com uma pasta fina que outra pessoa consegue ler sem você. **Se ela consegue discordar de você usando só a pasta, o dossiê está pronto.**
