# ideia
## "Depende" só vira conhecimento quando diz de quê
Toda pessoa experiente responde "depende". A resposta tem uma teoria por trás, com cerca de sessenta anos, e saber o que ela afirma ajuda a separar um "depende" útil de um que encerra a conversa.

A **teoria da contingência** diz que o desempenho de uma unidade resulta do *ajuste* entre o seu contexto e os seus arranjos internos [@vandeven2013, p. 392]. Ela nasceu contra a ideia de que existia uma forma ótima de organizar qualquer empresa. Estudos dos anos 1960, como os de Burns e Stalker, Woodward, e Lawrence e Lorsch, encontraram formas diferentes funcionando bem em ambientes diferentes [@vandeven2013, p. 398]. Trocando os nomes, é a tese desta aula: outbox e saga não são boas nem ruins, combinam ou não com o fluxo.

::: definicao Prática contingente
Uma prática é contingente a uma característica do contexto quando o *sinal* ou o *tamanho* do seu efeito muda com essa característica. Dizer "depende do contexto" sem apontar a característica e o sentido da mudança não é uma afirmação que se possa testar.
:::

O `if` da aula é uma afirmação desse tipo. `sistemas > 1` diz que o outbox não tem efeito útil quando só há um sistema, e a razão é conhecida: sem segundo sistema não existe a janela tratada em [aula:duplaescrita]. Essa condição é forte porque tem mecanismo. Já `perda > 800` é um limite que alguém escolheu. As duas aparecem na mesma linha do programa, e merecem graus de confiança bem diferentes.

## Três respostas para a mesma pergunta
Nem todo mundo aceita que o ajuste se decida peça por peça.

| Posição | O que diz | Consequência para quem adapta |
|---|---|---|
| Contingência em pares | cada peça se ajusta a uma característica | dá para decidir item por item |
| Configuração | as peças funcionam em conjuntos coerentes | copiar metade pode ser pior do que não copiar |
| Práticas gerais | algumas práticas ajudam quase todo mundo | adaptar demais vira desculpa |

A segunda posição tem apoio empírico. Drazin e Van de Ven não acharam efeito das combinações testadas aos pares, e acharam para o padrão inteiro [@vandeven2013, p. 404]. Isso explica por que o desafio da aula proíbe pular passos: outbox sem consumidor que reconhece a chave não é "meio outbox", é outro desenho, com outro defeito.

A terceira também tem apoio, e forte. Bloom e colegas sortearam grandes tecelagens indianas para receber consultoria em práticas de gestão. As sorteadas aumentaram a produtividade em 11%, em média. A pergunta dos autores foi por que não tinham feito aquilo antes, e a resposta principal foi falta de informação, e não inadequação ao contexto [@bloom2013]. "Aqui é diferente" às vezes é verdade e às vezes é só desconhecimento.

Winter e Szulanski estudaram empresas que crescem repetindo o mesmo modelo em muitos lugares. Para eles, isso não é copiar sem pensar: há uma fase de descoberta do que compõe o modelo e só depois a repetição em escala [@winter2001]. A lição incomoda quem gosta de adaptar cedo. Quem muda uma prática antes de entendê-la não sabe o que mudou.

As três posições ficam compatíveis quando se separa o que é *núcleo* e o que é *ajuste*, e a parte "Linha a linha" faz isso com o outbox.

## Adaptar não é fazer menos
**Simplificar** é tirar algo que não produzia efeito. **Fazer pela metade** é tirar algo que produzia, sem saber. **Adaptar** é mudar mantendo o mecanismo, e registrar a mudança. Os três parecem iguais no dia da decisão, porque o resultado imediato é o mesmo: menos trabalho. A diferença aparece na primeira queda.

# imagine
A comparação da aula acerta ao pôr a decisão na carga, e não na pessoa. A mesma moradora vai a pé e aluga caminhão no mesmo mês. Ela acerta também em tratar o órgão como um caso à parte: ali a regra manda, e o preço do caminhão nem entra na conta.

Ela esconde que cargas *crescem*. O livro de hoje vira estante, a estante vira mudança, e ninguém avisa no dia em que a caminhada deixou de servir. E esconde que o caminhão não é uma escolha só do dia: exige garagem, motorista e manutenção também no mês em que nada é transportado. É a parte da conta que costuma faltar quando uma empresa pequena olha para o desenho de uma grande.

# preveja
## A empresa famosa usa, logo funciona
O palpite mais comum sobre arquitetura começa por um exemplo de sucesso. "As empresas que admiramos usam cinco serviços, saga e plantão." A frase pode ser verdadeira e não dizer nada sobre a prática. O programa cria 20 mil empresas em que a prática **não tem efeito nenhum**. O tamanho influencia as duas coisas: empresas grandes adotam mais e também têm mais sucesso.

```python rodar
import random


def empresa(dado):
    grande = dado.random() < 0.3
    adota = dado.random() < (0.8 if grande else 0.2)
    sucesso = dado.random() < (0.5 if grande else 0.1)
    return grande, adota, sucesso


def parte(grupo, coluna):
    return sum(e[coluna] for e in grupo) / len(grupo)


def comparar():
    dado = random.Random(14)
    todas = [empresa(dado) for _ in range(20_000)]
    famosas = [e for e in todas if e[2]]
    outras = [e for e in todas if not e[2]]
    print(f"usam a prática: famosas {parte(famosas, 1):.0%}, outras {parte(outras, 1):.0%}")
    for nome, tamanho in [("grandes", True), ("pequenas", False)]:
        com = [e for e in todas if e[0] == tamanho and e[1]]
        sem = [e for e in todas if e[0] == tamanho and not e[1]]
        print(f"{nome:8} sucesso com a prática {parte(com, 2):.0%}, sem ela {parte(sem, 2):.0%}")


comparar()
```

Entre as famosas, a prática é quase duas vezes mais comum. Dentro de cada tamanho, porém, o sucesso é igual com e sem ela. A diferença da primeira linha é o tamanho, visto por um espelho. Os números são inventados; o mecanismo é real, e nenhuma quantidade de histórias de sucesso o desfaz, porque todas vêm do mesmo grupo.

Duas perguntas protegem você. Quem usou a prática e não deu certo? E o que as empresas do *meu* tamanho que não a usam estão fazendo?

## O que acontece quando se imita
Zhou e colegas passaram sete meses, somados, dentro de equipes de três empresas, com tamanhos entre 50 e mais de mil pessoas em desenvolvimento. Chamaram um dos achados de abuso de microsserviços, ligado à busca de tecnologia da moda. Na maior delas, algumas partes tinham sido separadas por engano e foram juntadas de novo pelos próprios arquitetos [@zhou2022, p. 8]. São três casos, observados de perto. Não dizem com que frequência isso ocorre.

Su, Li e Taibi procuraram o caminho de volta. Em uma revisão que incluiu textos de profissionais, acharam apenas quatro casos bem documentados de retorno de microsserviços a um programa só. O custo foi o motivo mais comum, seguido de complexidade [@su2023, p. 3]. Quatro é pouco, e a própria escassez pede cuidado: empresas anunciam migrações com mais gosto do que recuos.

## A média zero que esconde dois efeitos
Há um erro inverso, o de quem lê "o estudo não encontrou efeito" e conclui que tanto faz. Se a prática ajuda fluxos grandes e atrapalha os pequenos, a média pode dar perto de zero, com efeitos fortes nos dois lados. Dybå, Sjøberg e Cruzes atribuem ao contexto boa parte da variação entre estudos em engenharia de software, e notam que a área ainda procura sobretudo relações universais [@dyba2012]. Briand e colegas vão além: para eles, a maioria dos problemas da área não tem solução universal, e a pesquisa deveria partir de problemas reais em contextos declarados e generalizar aos poucos [@briand2017, p. 3].

```svg alt="Gráfico com o tamanho do fluxo no eixo horizontal e o efeito da prática no vertical. Uma linha sobe de negativo, nos fluxos pequenos, a positivo, nos grandes. Uma linha tracejada horizontal marca a média, perto de zero" legenda="A linha cheia é o efeito em cada tamanho. A tracejada é a média, que não descreve nenhum dos lados. O ponto em que a cheia cruza o zero é a pergunta que interessa a você."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><rect x="40" y="30" width="170" height="180" fill="#3b1f24" opacity="0.5"/><rect x="210" y="30" width="170" height="180" fill="#173a30" opacity="0.5"/><path d="M40 24V210H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M40 120H380" stroke="#a9b7c6" stroke-width="1.5"/><text x="30" y="125" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><path d="M50 196L370 44" stroke="#6aaeff" stroke-width="4"/><path d="M40 112H380" stroke="#facc15" stroke-width="3" stroke-dasharray="8 6"/><circle cx="210" cy="120" r="7" fill="#e6edf3"/><text x="120" y="52" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">atrapalha</text><text x="300" y="196" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">ajuda</text><text x="48" y="104" font-size="15" fill="#facc15" text-anchor="start">média</text><text x="210" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">tamanho do fluxo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M50 196L370 44"/></circle></svg>
```

# rodar
## A conta da média protege quem é grande
A regra da aula compara a perda mensal com o custo mensal da peça. Para uma organização grande, é uma boa regra. Para uma pequena, ela pode estar errada mesmo com os números certos, porque a perda não chega em prestações. O programa supõe um acidente de 60 mil, com chance de 1% ao mês, e uma proteção de 800 por mês que o elimina. A média da perda é 600. Pela regra da aula, a proteção não compensa.

```python rodar
def quebra(caixa, sobra, perda, chance, meses):
    vivas, quebrou = {caixa: 1.0}, 0.0
    for _ in range(meses):
        novo = {}
        for valor, peso in vivas.items():
            for depois, p in [
                (valor + sobra, 1 - chance),
                (valor + sobra - perda, chance),
            ]:
                if depois < 0:
                    quebrou += peso * p
                else:
                    novo[depois] = novo.get(depois, 0) + peso * p
        vivas = novo
    return quebrou


CHANCE, PERDA, PROTECAO = 0.01, 60_000, 800
print(f"perda média por mês: {CHANCE * PERDA:.0f}; proteção por mês: {PROTECAO}")
for nome, caixa, sobra in [
    ("pequena", 20_000, 1_000),
    ("média", 100_000, 5_000),
    ("grande", 1_000_000, 50_000),
]:
    sem = quebra(caixa, sobra, PERDA, CHANCE, 60)
    com = quebra(caixa, sobra - PROTECAO, 0, 0, 60)
    print(f"{nome:8} fecha em 5 anos: sem proteção {sem:5.1%}, com ela {com:5.1%}")
```

Para a empresa pequena, seguir a média significa uma chance em três de fechar em cinco anos. Para a grande, a mesma decisão é correta. **O mesmo fluxo, a mesma perda e o mesmo custo pedem respostas diferentes**, e a diferença está em quanto cada uma aguenta de uma vez só.

Isso muda a leitura de "empresas pequenas precisam de menos proteção". Elas precisam de menos *peças para cuidar*. Contra uma perda que as fecharia, precisam de mais cautela do que uma grande. As duas coisas se conciliam escolhendo proteções de outro tipo: um limite de valor por operação, um seguro, um parceiro que assuma parte do risco. O limite de R\$ 15 mil por transação que o regulamento do Pix impõe a alguns participantes pode ser lido assim: em vez de exigir a mesma estrutura de todos, reduz o tamanho do pior dia [@bcb1]. A leitura é desta aula, não da norma.

Acrescente então uma terceira pergunta à regra da aula: *esta perda, uma única vez, cabe no caixa?* Se não cabe, a média não decide.

## Mudar de desenho também custa
O segundo problema do limite fixo aparece com o tempo. A aula manda rever a decisão a cada semestre. Se o volume oscila em volta do limite, a revisão manda construir, desmontar e construir de novo. O programa simula 60 meses de um fluxo que cresce devagar, com variação de um mês para o outro, sob três regras.

```python rodar
import random


def trocas(volumes, sobe, desce):
    grande, vezes = False, 0
    for volume in volumes:
        if not grande and volume >= sobe or grande and volume < desce:
            grande, vezes = not grande, vezes + 1
    return vezes


def historia(dado):
    volumes, nivel = [], 70
    for _ in range(60):
        nivel += 1
        volumes.append(nivel + dado.gauss(0, 12))
    return volumes


def comparar():
    dado = random.Random(3)
    historias = [historia(dado) for _ in range(2_000)]
    for sobe, desce in [(100, 100), (105, 95), (115, 85)]:
        medias = sum(trocas(h, sobe, desce) for h in historias) / len(historias)
        print(f"sobe em {sobe}, desce abaixo de {desce}: {medias:.1f} trocas em 60 meses")


comparar()
```

Com um limite único, o desenho mudaria treze vezes. Com uma faixa, em que se sobe em 115 e só se desce abaixo de 85, são duas. O preço da faixa é ficar algum tempo com o desenho "errado". Vale quando trocar custa mais do que esperar, o que é a regra em arquitetura.

O regulador bancário brasileiro usa a mesma ideia. As instituições são divididas em cinco segmentos conforme o porte, para que a regra seja proporcional. Subir de segmento exige cumprir o critério por três semestres seguidos. Descer exige, em geral, cinco, com exceções previstas no texto [@cmn4553]. É uma faixa no tempo, em vez de no volume, e assimétrica de propósito.

```svg alt="Linha de volume que sobe com oscilações e cruza uma faixa entre 85 e 115. Dentro da faixa nada muda. O desenho troca uma vez, quando a linha passa do limite de cima" legenda="Acompanhe a linha azul. Ela cruza o meio várias vezes, e o desenho não muda. Só ao passar de 115 ele troca, e só voltaria abaixo de 85."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><rect x="40" y="106.0" width="344" height="57.0" rx="0" fill="#22303f" stroke="none" stroke-width="2" /><path d="M40 106H384" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><text x="34" y="111.0" font-size="15" fill="#a9b7c6" text-anchor="end">115</text><path d="M40 163H384" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><text x="34" y="168.0" font-size="15" fill="#a9b7c6" text-anchor="end">85</text><path d="M46 195L65 169L84 184L103 150L122 165L141 127L160 154L179 117L198 142L217 112L236 133L255 93L274 116L293 85L312 127L331 78L350 100L369 72" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="255" cy="93" r="8" fill="none" stroke="#facc15" stroke-width="3"/><text x="241" y="78.7" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">troca aqui</text><text x="380" y="183.0" font-size="15" fill="#a9b7c6" text-anchor="end">dentro da faixa, nada muda</text><rect x="46" y="214" width="209" height="20" rx="4" fill="#334155" stroke="none" stroke-width="2" /><text x="150.5" y="229" font-size="15" fill="#e6edf3" text-anchor="middle">transação</text><rect x="255" y="214" width="117" height="20" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="313.5" y="229" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">outbox</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M46 195L65 169L84 184L103 150L122 165L141 127L160 154L179 117L198 142L217 112L236 133L255 93L274 116L293 85L312 127L331 78L350 100L369 72"/></circle></svg>
```

::: experimento Meça a sua faixa
Pegue 24 meses de volume de um fluxo seu. Rode a função `trocas` com um limite único e com duas faixas. Depois estime quantas horas custou a última mudança de desenho. Multiplique. Se o resultado da faixa estreita passa do custo de manter a peça ociosa por um ano, alargue.
:::

# linhas
## O que cada coluna da tabela esconde
O programa descreve um fluxo por três medidas: `sistemas`, `perda` e `regra`. Clarke e O'Connor reuniram, de várias áreas da engenharia de software, os fatores de situação que influem no processo de desenvolvimento. Chegaram a 44 fatores em 8 grupos, com 170 subfatores [@clarke2012, p. 17]. Ninguém decide com 170 colunas. A pergunta é por que três bastariam aqui.

A resposta está no mecanismo. As proteções deste nível tratam de uma família de falhas: efeitos que atravessam mais de um lugar. `sistemas` diz se a falha é possível, `perda` diz quanto ela dói e `regra` diz se a escolha é sua. Um fator entra na tabela quando muda uma dessas três respostas. O tamanho da equipe, por exemplo, não altera a perda. Altera o *custo* da peça, que na aula é constante e, na vida, é a coluna que mais varia entre uma empresa e outra.

Se você só puder acrescentar uma coluna, acrescente esta: **quem cuida disso às três da manhã?** Uma peça sem resposta tem custo maior do que qualquer estimativa.

## O núcleo que não se negocia e o resto
Na área da saúde, adaptar práticas com evidência a novos lugares é um campo de pesquisa. A orientação ADAPT, publicada no BMJ por um grupo de consenso, parte de duas constatações: aproveitar uma intervenção que já tem evidência pode ser mais eficiente do que criar outra, e implantá-la sem ajuste em um contexto novo pode dar errado. O caminho proposto começa por avaliar o encaixe, planeja mudanças que preservem as *funções* da intervenção e então decide quanto precisa ser reavaliado [@moore2021]. A palavra-chave é função. O formato pode mudar; aquilo que produz o efeito, não.

A orientação traz um critério de honestidade que falta em arquitetura: se as mudanças alteraram o mecanismo, trate o resultado como uma intervenção *nova*, com o cuidado de quem está criando, e não de quem está copiando [@moore2021]. Um outbox sem a transação perdeu o direito de citar a experiência alheia com outbox.

Aplicado ao outbox, isso vira um teste. O programa percorre três cenários de queda e aplica cinco mudanças que alguém proporia em uma reunião. Conta pagamentos perdidos, pagamentos em dobro e a pior espera até o crédito ou até a conferência apontar a falta.

```python rodar
def mundo(junto=True, chave=True, intervalo=1, confere=1):
    perdidos, dobrados, espera = 0, 0, 0
    for queda in [
        "nenhuma",
        "depois do fato",
        "depois de entregar",
    ]:
        aviso = junto or queda != "depois do fato"
        entregas = 0 if not aviso else 2 if queda == "depois de entregar" else 1
        creditos = min(entregas, 1) if chave else entregas
        perdidos += creditos == 0
        dobrados += creditos > 1
        espera = max(espera, intervalo if aviso else confere * 1440)
    return perdidos, dobrados, espera


mudancas = {
    "como na aula": {},
    "publica a cada 60 min": {"intervalo": 60},
    "confere por semana": {"confere": 7},
    "aviso fora da transação": {"junto": False},
    "  e confere por semana": {"junto": False, "confere": 7},
    "consumidor sem chave": {"chave": False},
}
print(f"{'mudança':25}perdidos  dobrados  pior espera")
for nome, m in mudancas.items():
    p, d, e = mundo(**m)
    print(f"{nome:25}{p:8}  {d:8}  {e:7} min")
```

Há três tipos de linha. Publicar de hora em hora só mexe na espera: é ajuste, e quem conhece o fluxo pode decidir. Conferir por semana *parece* ajuste, e na terceira linha não muda nada. Tirar o aviso da transação ou a chave do consumidor muda o resultado do dinheiro: é núcleo.

A quinta linha é a mais instrutiva. A conferência semanal era inofensiva enquanto o núcleo estava inteiro. Com o aviso fora da transação, a conferência passa a ser a única defesa, e o prazo dela vira o prazo do erro: de um dia para sete. **Uma mudança segura pode deixar de ser segura por causa de outra.** É a posição da configuração, aparecendo em poucas linhas de código.

```svg alt="Círculo central com três itens do núcleo do outbox: fato e aviso juntos, chave em cada aviso, quem recebe lembra. Em volta, quatro itens ajustáveis: intervalo, ferramenta, tamanho do lote e hora da conferência" legenda="Dentro do círculo, o que produz o efeito: mudar ali é fazer outro desenho. Fora, o que se ajusta à casa. A conferência fica na borda, porque depende do estado do núcleo."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><circle cx="200" cy="150" r="96" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="200" y="92" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">núcleo</text><text x="200" y="124" font-size="15" fill="#e6edf3" text-anchor="middle">fato e aviso juntos</text><text x="200" y="156" font-size="15" fill="#e6edf3" text-anchor="middle">chave no aviso</text><text x="200" y="188" font-size="15" fill="#e6edf3" text-anchor="middle">destino lembra</text><rect x="8" y="10" width="120" height="34" rx="4" fill="#22303f" stroke="#6aaeff" stroke-width="2" /><text x="68.0" y="32" font-size="15" fill="#e6edf3" text-anchor="middle">intervalo</text><rect x="272" y="10" width="120" height="34" rx="4" fill="#22303f" stroke="#6aaeff" stroke-width="2" /><text x="332.0" y="32" font-size="15" fill="#e6edf3" text-anchor="middle">ferramenta</text><rect x="8" y="252" width="120" height="34" rx="4" fill="#22303f" stroke="#6aaeff" stroke-width="2" /><text x="68.0" y="274" font-size="15" fill="#e6edf3" text-anchor="middle">lote</text><rect x="272" y="252" width="120" height="34" rx="4" fill="#22303f" stroke="#6aaeff" stroke-width="2" /><text x="332.0" y="274" font-size="15" fill="#e6edf3" text-anchor="middle">conferência</text><path d="M92 44L126 82" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 4"/><path d="M308 44L274 82" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 4"/><path d="M92 252L126 218" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 4"/><path d="M308 252L274 218" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 4"/></svg>
```

## Registre a adaptação, não só a decisão
Stirman e colegas criaram um roteiro para descrever mudanças em práticas de saúde. Ele pergunta, entre outras coisas, quando a mudança foi feita, se foi planejada, quem decidiu, o que mudou, se ela preserva os elementos centrais e por quê [@stirman2019]. Troque "prática de saúde" por "padrão de arquitetura" e o roteiro serve quase sem edição:

| Pergunta | Exemplo para o repasse do frete |
|---|---|
| O que mudou? | o publicador roda a cada 60 minutos, e não a cada minuto |
| Foi planejado? | sim, antes de ir ao ar |
| Quem decidiu? | a dona do fluxo e quem cuida do plantão |
| Preserva o núcleo? | sim: aviso na transação, chave e memória no destino |
| Por quê? | a transportadora fecha as contas uma vez por dia |
| O que faria voltar atrás? | contrato com prazo menor que duas horas |

A última linha é acréscimo desta aula. Sem ela, a adaptação fica órfã: daqui a dois anos, alguém encontrará um intervalo estranho e não saberá se pode mexer. O lugar natural desse registro é o documento de decisão, tratado em [aula:adr].

## Nove de nove: a adaptação que ninguém podia contar
A tabela acima supõe que alguém possa preenchê-la sem medo. Nem sempre pode. O grupo de laticínios, as pessoas e os números desta cena são fictícios.

O grupo comprou uma queijaria de 14 pessoas. Todas as sete unidades seguem o mesmo padrão de sistemas distribuídos, com nove itens: outbox, chave no destino, conferência diária, saga, plantão de 24 horas e mais quatro. Uma vez por ano, cada unidade marca **sim** ou **não** em cada um. O painel da diretora de tecnologia, Clarice, mostra 100% há dois anos.

Em junho, a queijaria pagou duas vezes 38 produtores de leite. Jurandir, arquiteto do grupo, vai ajudar e abre o código. Dos nove itens, há cinco.

Ivonete, que cuida sozinha dos sistemas da queijaria, não disfarça: "marquei sim em tudo. Um **não** abre comitê, plano de ação e reunião toda semana. Eu tenho 60 horas por mês para sistemas. Só o plantão de 24 horas pede uma pessoa acordada as 720 horas do mês. E o formulário não tem *não se aplica*".

### Uma mentira pequena com vários autores
Não falta quem veja aqui uma pessoa desonesta. Olhe os quatro itens ausentes antes de aceitar.

| Item ausente | Pela pergunta desta aula | Era grave? |
|---|---|---|
| Saga | há dois passos, sem o que coordenar | não |
| Plantão de 24 horas | nada roda depois das 22h | não |
| Chave no destino | o aviso pode chegar duas vezes | **sim**, é núcleo |
| Conferência diária | era a última defesa | **sim**, é núcleo |

Ivonete sabia dos dois primeiros e tinha razão neles. Dos outros dois, não sabia: achou que "outbox pronto" já incluía a chave. O **sim** falso escondeu, no mesmo gesto, uma adaptação boa e um buraco. Se ela pudesse ter escrito o que mudou, alguém teria visto o buraco em uma leitura de dez minutos.

Isso combina com um estudo de Gabriel Szulanski sobre 122 transferências de boas práticas dentro de oito empresas. A explicação costumeira para a prática que não pega é falta de vontade. As barreiras maiores que ele encontrou eram outras: quem recebe ainda não tem o conhecimento para aproveitar, não está claro o que faz a prática funcionar, e a relação entre quem manda e quem recebe é difícil [@szulanski1996]. Patricia Bromley e Walter Powell chamam de desacoplamento a distância entre a regra e a prática, e avisam de outra menos notada: cumprir tudo e o resultado não vir [@bromley2012]. Dos dois lemos o resumo. Nenhum trata de software, e nenhum absolve um formulário falso.

### O que Jurandir faz com o que ouviu
Ivonete contou porque confiou nele. Ele tem três caminhos, e nenhum sai de graça.

- **Consertar e calar.** Os dois itens entram em duas semanas, e ela fica protegida. Só que as outras seis unidades talvez tenham o mesmo buraco, e ele passa a guardar um segredo que um dia será perguntado.
- **Relatar o formulário falso.** É verdadeiro, e a próxima pessoa a quem ele perguntar algo vai mentir também.
- **Contar o fato e o motivo, com ela sabendo antes.** Ele não pode prometer que não haverá consequência.

Ele disse a ela, ainda na queijaria: "isto eu não posso guardar, porque houve pagamento em dobro. Posso contar como aconteceu, e quero que você leia antes de eu mandar. Quer escrever a sua parte?". Ela quis. Pediu para trocar "omitiu" por "não havia onde declarar", e deixou no texto que não avisou ninguém do que faltava. As duas frases eram justas.

O formulário ganhou uma terceira resposta, **atendemos de outro jeito**, com as perguntas da tabela acima e validade de um ano. Itens de núcleo não aceitam essa resposta. As sete unidades tiveram 30 dias para refazer a declaração sem punição pelo que estava errado. Quatro das outras seis mudaram alguma linha. O painel caiu de 100% para 71%: 45 dos 63 itens cumpridos à risca, 13 atendidos de outro jeito e 5 que faltavam de verdade.

O preço apareceu em lugares diferentes. Clarice levou ao conselho um número pior do que o do ano anterior. Jurandir ganhou 13 adaptações para ler todo ano. E quem tinha implantado os nove itens de verdade, em uma unidade grande, perguntou por que fez tudo aquilo. A resposta honesta é que ali havia volume que justificava, e que isso também deveria estar escrito.

::: exercicio Peça uma dispensa que se sustente
O padrão da empresa exige um plantão de 24 horas. O seu sistema funciona das 6h às 22h, e a equipe tem duas pessoas. Escreva o pedido de adaptação em até seis linhas.
:::
::: solucao
Uma versão: "Pedimos atender o item 7 de outro jeito. O item existe para que uma parada não passe a noite sem resposta. Nada nosso roda das 22h às 6h: o que chega nesse período fica na fila e é tratado de manhã, com até oito horas de espera. No lugar do plantão, haverá um alarme às 5h30 se a fila não andar, e uma de nós atende. Isso não cobre uma falha de segurança à noite, e para ela precisamos do plantão do grupo. Vale por um ano, ou até o sistema passar a funcionar depois das 22h."

**Correção, de 0 a 5.** Diz para que serve o item, e não só que ele é pesado (1). Mostra que a função continua atendida, com número (1). Declara o que **não** fica coberto (2). Dá prazo e o fato que encerra a dispensa (1). Pedido que só fala do tamanho da equipe recebe no máximo 1.
:::

**Um degrau acima.** Uma principal mede um padrão também pelas exceções declaradas. Zero exceções em sete unidades tão diferentes era o sinal, e ficou dois anos no painel, em verde. Uma diretora reconhece o que o verde custou. Ela pediu 100%, cobrou quem dizia **não** com reunião semanal e recebeu exatamente o que pediu. Ivonete assinou o formulário, e foi Clarice quem definiu o preço de dizer a verdade nele.

## A regra brasileira já vem com régua
A terceira condição do programa, `regra`, é um sim ou não. Os textos em vigor são mais finos. Foram lidos em 26 de dezembro de 2026; confirme com o jurídico quais alcançam você.

**Proporcional não quer dizer opcional.** A Resolução CMN 4.893 manda que a política de segurança cibernética seja compatível com o porte, o perfil de risco e o modelo de negócio da instituição, com a natureza das operações e com a sensibilidade dos dados (art. 2º, § 1º). Os testes de continuidade no relatório anual não têm dispensa por porte nesse texto (art. 8º, § 1º, IV) [@cmn4893]. O tamanho muda o *como*.

**A meta do Pix acompanha o volume.** A disponibilidade mensal exigida é de 99,5% para quem passa de 2% das transações do sistema, 99,0% entre 0,5% e 2%, 98,5% entre 0,1% e 0,5% e 95,0% para os demais [@bcbtempos, p. 20]. O mesmo desenho pode sobrar em uma categoria e faltar em outra. E a categoria muda a cada ano, com o volume.

**O parceiro entra na sua conta.** O índice deve refletir tudo o que afeta o serviço ao usuário final e está sob responsabilidade do participante *ou de seus parceiros*, incluindo o provedor de tecnologia e o liquidante, seja qual for a origem da parada. Falhas da infraestrutura do Banco Central ficam de fora [@bcbtempos, p. 18]. Contratar tira de você o trabalho, e não a meta.

**Há deveres sem faixa.** Tratar pedidos repetidos devolvendo a mesma resposta é dever de participantes diretos e indiretos do sistema de liquidação do Pix, sem distinção de tamanho (art. 17, IV) [@bcb195]. É núcleo por escrito.

**Há uma porta de entrada.** Desde 1º de janeiro de 2025, só instituições autorizadas pelo Banco Central podem pedir adesão ao Pix (art. 3º, § 8º). Quem oferece conta precisa de ao menos R\$ 5 milhões de capital e de patrimônio líquido desde janeiro de 2026, com exceção das cooperativas de crédito (art. 3º-A) [@bcb1]. Para a cooperativa da aula, que não é de crédito nem instituição autorizada, "virar participante" não é uma tarefa de tecnologia. A opção de contratar um parceiro ganha aí o seu argumento mais forte.

**Na proteção de dados, há alívio com condição.** Agentes de pequeno porte podem ter registro e política de segurança simplificados, não são obrigados a indicar encarregado e têm alguns prazos em dobro. O alívio não vale, em regra, para quem faz tratamento de alto risco, que combina um critério geral, como a larga escala, e um específico, como a decisão só automatizada ou o uso de dados sensíveis (arts. 3º, 4º, 9º, 11, 13 e 14) [@anpd2]. Repare no desenho: o que retira o benefício é a *carga*, e não o tamanho da empresa. É a comparação do livro e do órgão, em texto legal.

# quebre
## A média do painel tem parente nos modelos de maturidade
O painel da aula tira a média de cinco disponibilidades e apresenta um número que não descreve nada. O mesmo erro, com outra roupa, aparece quando alguém diz "nossa maturidade é 3,2".

Níveis de maturidade são *ordinais*: o 4 vem depois do 3, e nada diz que a distância entre eles é igual à distância entre 1 e 2. O programa compara duas equipes, avaliadas em três áreas, trocando apenas os rótulos dos níveis. A ordem dos níveis nunca muda.

```python rodar
equipes = {"Aurora": [1, 5, 3], "Brisa": [3, 3, 3]}
rotulos = {
    "1 a 5": [1, 2, 3, 4, 5],
    "dobra a cada nível": [1, 2, 4, 8, 16],
    "degrau no nível 3": [1, 2, 9, 10, 11],
}
for nome, valores in rotulos.items():
    medias = {e: sum(valores[n - 1] for n in ns) / 3 for e, ns in equipes.items()}
    print(
        f"{nome:19}",
        "  ".join(f"{e} {m:.2f}" for e, m in medias.items()),
    )
print(
    f"{'menor nível':19}",
    "  ".join(f"{e} {min(ns)}" for e, ns in equipes.items()),
)
```

As equipes empatam, depois Aurora vence, depois Brisa vence. Nenhum fato mudou. Quem escolheu os rótulos escolheu a vencedora.

::: teorema Quando a média de níveis significa alguma coisa
Duas equipes foram avaliadas em níveis de 1 a $K$. Para cada $j$, seja $F_X(j)$ a fração de áreas em que a equipe $X$ está no nível $j$ ou acima. Então $X$ tem média maior ou igual à de $Y$ para *todos* os rótulos crescentes se, e somente se, $F_X(j) \ge F_Y(j)$ para todo $j$. Se nenhuma das duas domina a outra nesse sentido, existem rótulos que dão a vitória a cada uma.
:::
::: demonstracao
Seja $r_1 < r_2 < \dots < r_K$ uma escolha de rótulos. Uma área no nível $n$ contribui com $r_n = r_1 + \sum_{j=2}^{n} (r_j - r_{j-1})$. Somando as áreas e dividindo pelo total, a média de $X$ é
$$ M_X = r_1 + \sum_{j=2}^{K} (r_j - r_{j-1})\, F_X(j). $$
Logo $M_X - M_Y = \sum_{j=2}^{K} (r_j - r_{j-1})\,(F_X(j) - F_Y(j))$, e todo degrau $r_j - r_{j-1}$ é positivo. Se todas as diferenças de $F$ são maiores ou iguais a zero, a soma também é.

Para a volta, suponha que $F_X(i) < F_Y(i)$ para algum $i$. Escolha o degrau $i$ enorme e os outros iguais a 1. O termo negativo domina, e $M_X < M_Y$. Se existe também um $j$ com $F_X(j) > F_Y(j)$, um degrau enorme em $j$ dá a vitória a $X$.
:::

Existe um uso honesto: mostre o perfil, área por área. Quando as áreas dependem umas das outras, como as proteções desta aula, o *menor* nível informa mais do que a média, porque é nele que a falha entra.

## O que a evidência sobre maturidade sustenta
Um modelo de maturidade promete duas coisas: dizer onde você está e indicar o próximo passo. As críticas mais úteis testam cada promessa.

::: debate Maturidade ajuda?
**A favor, com dados brasileiros.** O projeto iMPS acompanhou empresas que adotaram o MPS.BR, modelo nacional pensado também para as pequenas. Na rodada de 2009, com 135 questionários, a satisfação dos clientes e a produtividade mediana eram maiores nos níveis mais altos, e mais de 98% das empresas se diziam ao menos parcialmente satisfeitas com o modelo [@travassos2009, p. 19].

**Os mesmos dados, lidos de novo.** Entre as 43 empresas acompanhadas de 2008 a 2009, o relato foi de mais faturamento, mais clientes e mais retorno, mas também de custo médio de projeto maior e produtividade *menor*. Só 25 das 43 responderam sobre produtividade [@travassos2009, p. 22]. Os autores avisam que pode haver variáveis de contexto não identificadas influenciando os resultados [@travassos2009, p. 26].

**Como as duas leituras cabem juntas.** Comparar empresas de níveis diferentes, no mesmo ano, mistura o efeito do modelo com o tipo de empresa que chega aos níveis altos, como no programa das vencedoras. Acompanhar a mesma empresa separa melhor, e mostra um custo de entrada. E satisfação de quem investiu em um selo mede, em parte, o investimento.
:::

A segunda promessa, a do próximo passo, foi examinada em 2026 por Wolf e colegas em três modelos de maturidade usados na preparação para a troca de algoritmos criptográficos. Eles falhavam de modo sistemático em dar critérios que dois avaliadores aplicassem da mesma forma e em ligar o resultado a um caminho de melhoria [@wolf2026, p. 16]. É outro assunto, com só três modelos. O teste, porém, serve para qualquer um que lhe ofereçam: *duas pessoas dariam a mesma nota? A nota diz o que fazer na segunda-feira?*

## Empresas pequenas não são grandes em miniatura
Durmuş e colegas revisaram 61 artigos sobre melhoria de processo em pequenas e médias empresas, de 2007 a 2020, e encontraram **28 modelos** diferentes [@durmus2021, p. 411]. A dificuldade mais citada, em 34 artigos, foi falta de recursos: tempo, dinheiro e gente que acumula funções [@durmus2021, p. 416]. Os dois números juntos contam uma história. Criar um modelo mais leve é a resposta habitual a "o modelo é pesado", e a oferta de modelos já passou da demanda.

Silva mostra o caminho por dentro, em uma dissertação na Universidade Federal de Goiás. Partindo de um modelo brasileiro de teste com 108 práticas em cinco níveis [@silva2015, p. 18], ela considera a adoção cara e complexa para micro e pequenas empresas, e propõe uma versão que começa pelos dois primeiros níveis, divididos em estágios [@silva2015, p. 82]. O resumo e a conclusão que lemos descrevem a construção do modelo, e não uma medida de resultado em empresas. Essa é uma lacuna comum no tema: propor a versão leve é bem mais frequente do que testar se ela funciona.

Barranqueiros entrevistou seis startups brasileiras sobre a adoção de métodos ágeis. Encontrou perfis bem diferentes: a maioria conhecia as práticas e buscava especialistas, e algumas tinham várias deficiências [@barranqueiros2016]. "Startup" e "pequena" são rótulos largos demais para decidir desenho. Use as colunas da tabela, e não o nome da categoria.

## O parceiro também falha, e a conta tem limites conhecidos
O conserto da aula multiplica as disponibilidades e avisa: "se as falhas forem independentes". E se não forem? Dá para saber até onde o resultado pode ir, sem supor nada.

::: teorema Limites da disponibilidade em série
Se um pagamento precisa de $n$ partes, com disponibilidades $a_1, \dots, a_n$, a disponibilidade do conjunto $A$ satisfaz
$$ \max\Bigl(0,\; 1 - \sum_{i} (1 - a_i)\Bigr) \;\le\; A \;\le\; \min_i a_i. $$
:::
::: demonstracao
O conjunto para quando ao menos uma parte para. O tempo em que alguma está parada é no máximo a soma dos tempos parados, $\sum_i (1-a_i)$, com igualdade se eles nunca coincidem. Isso dá o limite de baixo. E o conjunto só funciona quando a parte $i$ funciona, para cada $i$, logo $A \le a_i$ para todo $i$. A igualdade ocorre quando todas as paradas cabem dentro da maior.
:::

```python rodar
from math import prod


def limites(partes):
    pior = max(0, 1 - sum(1 - a for a in partes))
    return pior, prod(partes), min(partes)


for nome, partes in [
    ("cinco serviços", [0.995] * 5),
    ("três serviços", [0.995] * 3),
    ("dois e o parceiro", [0.995, 0.995, 0.97]),
    ("um só e o parceiro", [0.995, 0.97]),
]:
    pior, independentes, melhor = limites(partes)
    print(f"{nome:19} pior {pior:.2%}  indep. {independentes:.2%}  melhor {melhor:.2%}")
```

A hipótese de independência quase não importa no lado ruim: 97,52% contra 97,50%. O que muda tudo é o lado bom. Se os cinco serviços caem *juntos*, por estarem no mesmo banco ou na mesma máquina, a disponibilidade fica em 99,5%. Dito de outro modo, separar em serviços que dependem uns dos outros troca uma parada comum por cinco paradas espalhadas.

As duas últimas linhas trazem o parceiro, com 97%. Nenhum esforço interno passa desse teto. Uma participante da categoria C, com meta de 98,5%, não a cumpre com esse contrato, e o manual conta a parada do parceiro como dela. Antes de otimizar o que é seu, leia a cláusula de disponibilidade do que não é.

## Quando a peça que falta é a integridade
Reduzir demais também tem caso estudado. Laigner e colegas analisaram nove aplicações abertas de microsserviços e ouviram mais de 120 profissionais. Ao separar os dados, muitas equipes perdem a verificação que o banco fazia entre tabelas, e as aplicações estudadas não mostravam sinal de tê-la substituído. O resultado são registros órfãos [@laigner2021, p. 7]. A equipe adotou a parte visível da prática, os serviços separados, e deixou para trás o que os bancos faziam em silêncio. É o "fazer pela metade" da parte "A ideia".

# agora
## Exercícios
::: exercicio Ajuste, simplificação ou metade?
Classifique cada mudança em um outbox com consumidor idempotente: (a) trocar a tabela por uma coluna `avisado` na própria tabela de pagamentos; (b) apagar avisos entregues depois de 30 dias; (c) apagar as chaves vistas pelo consumidor depois de 1 hora; (d) publicar em lotes de 200.
:::
::: solucao
(a) Ajuste, se houver um só aviso por pagamento: fato e aviso continuam na mesma transação. Com dois avisos por fato, uma coluna só não diz qual saiu. (b) Ajuste: o aviso já cumpriu a função. (c) Metade: uma repetição que chegue duas horas depois parece nova. O prazo da chave precisa superar o da maior demora possível, incluindo reprocessamento manual. (d) Ajuste, com preço: uma queda no fim do lote repete até 200 avisos, e a memória do consumidor passa a trabalhar de verdade.
:::

::: exercicio A perda cabe no caixa?
Uma empresa tem caixa de 30 mil, sobra 2 mil por mês e enfrenta uma perda de 45 mil com chance de 0,5% ao mês. A proteção custa 300 por mês. O que diz a média? Em quantos meses ela deixa de correr o risco de fechar com *uma* ocorrência? Qual a chance de fechar antes disso?
:::
::: solucao
A média da perda é 225, menor que 300: pela média, não proteger. Com sobra de 2 mil, o caixa no mês $k$ é $30 + 2k$ mil, e a ocorrência é paga com o caixa já somado do mês. Ela quebra se $30 + 2k < 45$, isto é, para $k \le 7$. A chance de ao menos uma ocorrência em 7 meses é $1 - 0{,}995^7 \approx 3{,}4\%$. A proteção pode então ser *temporária*: compre-a por sete meses, por 2.100, e reveja. Adaptar inclui adaptar no tempo.
:::

::: exercicio Leia a régua
Uma instituição autorizada tem 0,3% das transações do Pix e usa um provedor com 98,9% de disponibilidade contratada. O sistema próprio fica em 99,4%. Ela cumpre a meta da categoria? O que muda se o volume dobrar?
:::
::: solucao
Com 0,3%, está na categoria C, com meta de 98,5%. O conjunto fica entre $1 - 0{,}011 - 0{,}006 = 98{,}3\%$ e 98,9%. Se as paradas forem independentes, $0{,}989 \times 0{,}994 \approx 98{,}31\%$: não cumpre. Se o volume dobrar para 0,6%, ela passa à categoria B, com meta de 99,0%, acima do teto do provedor. Nenhuma melhoria interna resolve: o contrato precisa mudar antes de julho, mês em que a nova categoria passa a valer.
:::

::: exercicio Desmonte uma média
Três áreas da equipe Cedro estão nos níveis 2, 2 e 5. As da equipe Ipê, em 3, 3 e 3. Mostre rótulos em que cada uma vence. Existe alguma mudança de *uma* área que faça Ipê vencer com quaisquer rótulos?
:::
::: solucao
Com os rótulos de 1 a 5 as médias empatam em 3. Com 1, 2, 3, 4, 20, Cedro tem $(2+2+20)/3 = 8$ e Ipê, 3. Com 1, 2, 10, 11, 12, Cedro tem $16/3 \approx 5{,}3$ e Ipê, 10. Para Ipê dominar, é preciso $F$ maior ou igual em todo $j$. Cedro tem um terço das áreas no nível 5, então Ipê precisa de ao menos uma área no 5. Com 3, 3 e 5, as frações são: nível 2 ou mais, 1 contra 1; nível 3, 1 contra 1/3; níveis 4 e 5, 1/3 contra 1/3. Ipê passa a vencer ou empatar sempre.
:::

::: exercicio Prove que a adaptação é segura (nível de qualificação)
Um outbox publica a cada $T$ minutos. A conferência entre os dois lados roda a cada $C$ minutos e trata como falta todo pagamento sem crédito com mais de $m$ minutos. Suponha que uma entrega leve no máximo $e$ minutos e que não haja quedas. Ache a condição para que não exista alarme falso. Depois mostre que, com até $q$ quedas seguidas do publicador, a condição muda de forma previsível, e diga o que isso ensina sobre mexer em $T$ sozinho.
:::
::: solucao
Um fato confirmado logo depois de uma leitura espera quase $T$ pela seguinte e mais até $e$ pela entrega. A idade máxima sem crédito é menor que $T + e$. Não há alarme falso se $m \ge T + e$. A condição é também necessária se todo atraso até $T+e$ pode acontecer: com $m$ menor, um fato no pior instante, visto por uma conferência no momento errado, dispara o alarme.

Com $q$ quedas seguidas, cada uma perde uma rodada inteira. A idade máxima passa a $(q+1)T + e$, e a condição vira $m \ge (q+1)T + e$.

$T$ aparece multiplicado por $q+1$. Passar de 1 para 60 minutos com $m = 10$ quebra a condição mesmo sem queda. A mudança era "de ajuste" quanto ao dinheiro, e não quanto ao *alarme*: quem recebe uma centena de falsos por dia deixa de olhar, e a conferência morre sem que ninguém a desligue. Toda adaptação de $T$ precisa vir com a de $m$. O valor de $C$ não entra na condição; ele só define quanto tempo uma falta *verdadeira* fica sem ser vista, até $m + C$.
:::

## Um roteiro de pesquisa para um semestre
**Pergunta.** Em empresas com até 50 pessoas, que parte das proteções de sistemas distribuídos adotadas perdeu algum elemento do núcleo?

**Método.** Estudo de casos múltiplos com 8 a 12 empresas, escolhidas por fluxo (pagamento, estoque, agenda), e não por fama. Em cada uma, leitura do código com uma lista fechada de elementos do núcleo, definida e publicada antes da coleta. Depois, uma entrevista baseada nas perguntas de Stirman e colegas, para saber se a perda foi decidida ou acidental.

**Medida.** Para cada elemento: presente, ausente por decisão, ausente sem que se soubesse. A terceira categoria é o resultado principal.

**Ameaças.** Empresas que abrem o código podem ser as mais cuidadosas. Dois leitores independentes devem classificar cada caso, com a concordância informada. Doze casos não estimam proporção nacional; servem para descobrir *quais* elementos se perdem e por quê.

**O que mudaria a conclusão.** Se quase toda ausência for decidida e registrada, o problema não é cópia pela metade, e a recomendação da aula perde força.

# lembrar
## A versão curta da decisão
1. A falha é possível neste fluxo? Se não atravessa sistemas, pare na transação.
2. Uma regra decide por você? Leia a régua dela antes de fazer contas.
3. A perda, uma única vez, cabe no caixa? Se não, reduza o tamanho do pior dia.
4. Só então compare médias, com o custo real de cuidar da peça.
5. Escolha a menor peça *inteira*. Anote o que ajustou e o que faria voltar atrás.

A ordem importa. Quem começa pela quarta pergunta, a mais fácil de pôr em planilha, dá resposta precisa a um problema que talvez não seja o seu.

## Onde a discussão continua
::: debate Contexto ou regra geral
Briand e colegas defendem pesquisa em contexto declarado e consideram a generalização supervalorizada [@briand2017]. O experimento de Bloom e colegas mostra um conjunto de práticas simples que ajudou em média, em empresas que as julgavam dispensáveis [@bloom2013]. As duas posições falam de coisas diferentes. Uma prática pode ter efeito médio positivo e *ainda* variar muito. A pergunta prática é qual erro custa mais no seu caso: adotar algo inútil, ou recusar algo útil dizendo "aqui é diferente". Para prazos e chaves de idempotência, recusar custa mais. Para saga, costuma ser o contrário. Este julgamento é da aula, não dos estudos.
:::

::: aberto Que características do contexto importam de verdade
A lista de 44 fatores de Clarke e O'Connor foi montada a partir da literatura, e os próprios autores a chamam de ponto de partida [@clarke2012, p. 18]. Falta saber quais deles mudam o *efeito* de cada prática. **Como investigar:** repetir a mesma mudança em muitas equipes, com o contexto medido antes, e testar interações declaradas de antemão. **Ameaça:** com 44 fatores e poucas equipes, alguma interação aparece por acaso. **O que mudaria a conclusão:** achar três ou quatro fatores que expliquem quase toda a variação tornaria a tabela da aula uma ferramenta, em vez de uma sugestão.
:::

::: aberto Versões leves funcionam?
Há 28 modelos de melhoria para pequenas empresas na revisão de Durmuş e colegas [@durmus2021, p. 411], e a pergunta sobre qual parte de cada um produz resultado continua sem uma resposta que tenhamos encontrado nesta busca. **Como investigar:** retirar um elemento por vez em empresas que já usam o modelo e medir retrabalho e defeitos por alguns meses. **Ameaça:** quem aceita participar já está motivado.
:::

::: aberto Quando voltar atrás
Só quatro casos de retorno documentados entraram na revisão de Su e colegas [@su2023, p. 2]. Não se sabe se o retorno é raro ou se é raro *contar*. **Como investigar:** acompanhar por alguns anos repositórios abertos que adotaram microsserviços e medir quantos juntam serviços sem anunciar. Seria uma medida que não depende da vontade de ninguém de escrever sobre um recuo.
:::

## O que faria esta aula mudar de resposta
Um serviço contratado que entregasse saga pronta, com operação incluída e contrato de disponibilidade, derrubaria o custo de cuidar e moveria o limite. Uma mudança de norma moveria outro. E um estudo que medisse o efeito por tamanho de empresa trocaria os números inventados por números de verdade. Até lá, trate os limites do programa como o que são: um lugar para escrever os seus.
