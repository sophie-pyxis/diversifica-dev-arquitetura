# ideia
## Uma revisão misturada faz três coisas ao mesmo tempo
Esta aula tem três ingredientes, e eles costumam ser vendidos como um só. Separá-los permite saber qual está funcionando com você.

::: definicao Recuperar, espaçar, intercalar
- **Prática de recuperação**: responder de memória, em vez de reler. O que muda é *o que você faz*.
- **Espaçamento**: deixar tempo entre dois encontros com o mesmo assunto. O que muda é *quando*.
- **Intercalação**: alternar assuntos diferentes, em vez de esgotar um antes do próximo. O que muda é *ao lado de quê*.
:::

É possível ter um sem os outros. Reler um capítulo depois de uma semana é espaçado e não recupera nada. Fazer vinte exercícios seguidos sobre outbox, de memória, recupera sem intercalar. E intercalar quase sempre espaça de brinde, porque entre dois exercícios de quórum passam outros. Essa mistura é um problema para a pesquisa. Yan e colegas defendem que os dois mecanismos, a atenção às diferenças e o tempo entre exemplos, agem juntos, e notam que os experimentos costumam variar os dois de uma vez [@yan2020, p. 9].

Os efeitos também foram achados por caminhos diferentes. O do espaçamento remonta a Ebbinghaus, no fim do século XIX [@ramgopal2026, p. 1]. O da recuperação tem estudos desde 1909 [@pan2018, p. 4]. A intercalação em conteúdos de escola ganhou força bem mais tarde.

## Por que lembrar muda a memória
Uma prova parece um termômetro: mede e não altera. A pesquisa diz que ela altera. Karpicke e Roediger ensinaram 40 pares de palavras em suaíli e inglês e, depois do primeiro acerto, variaram o que cada pessoa continuava fazendo com aquele par. Uma semana depois, quem continuou se testando lembrava cerca de 80%. Quem parou de se testar lembrava 36% ou 33%, tenha ou não continuado a estudar [@karpicke2008, p. 967]. Umas 80 apresentações a mais para estudo não mudaram quase nada.

O porquê ainda se discute. Yang e colegas, com 222 estudos em sala de aula, encontram apoio para três explicações que podem agir juntas: o teste é mais um contato com o conteúdo; ele treina a mesma operação que a prova vai pedir; e quem sabe que será testado estuda melhor [@yang2021]. Cada uma dá um conselho diferente. Se vale a segunda, pratique no *formato* em que vai precisar usar. Quem precisa explicar um timeout em uma reunião deve explicar em voz alta, e não marcar alternativas.

A intercalação tem outra explicação dominante, o **contraste**. Ver lado a lado dois casos parecidos chama atenção para o que os separa. Em bloco, a atenção vai para o que os exemplos do bloco têm em comum [@yan2020, p. 5]. As duas coisas são úteis, em momentos distintos, e esta aula está no segundo momento.

## Por que justamente este nível
Sistemas distribuídos têm um vocabulário cheio de vizinhos: número e versão, recusa e silêncio, quórum e consenso, repetir e compensar. Cada um foi aprendido em sua própria aula, com o título à vista. No incidente, o título não vem. Quem trata um silêncio como recusa paga duas vezes, e sabia definir as duas palavras. A aula irmã [aula:revisao13] cuida do que é reconhecer um problema de desenho. Aqui o assunto é o calendário e a mistura: quando voltar, o que pôr ao lado de quê e quanto esperar disso.

# imagine
O treino da goleira acerta no ponto principal: com dez bolas no mesmo canto, a leitura do chute deixa de ser treinada, e ninguém percebe, porque as defesas saem bonitas.

A comparação também traz um aviso que não estava previsto. Dutra testou, em sua tese na UFMG, o saque por cima do vôlei, uma habilidade esportiva complexa. No primeiro experimento, a combinação que levou à melhor aprendizagem foi a prática *constante em blocos*, com intervalo curto entre as tentativas [@dutra2022, p. 7]. Misturar não é uma lei do treino. Para um movimento que ainda está sendo montado, repetir pode servir melhor.

O que decide é a pergunta que a situação faz. Se a dificuldade está em *executar*, o bloco ajuda. Se está em *escolher*, só a mistura treina. Por isso esta aula vem no fim do nível, e não no começo.

# preveja
## A sensação de aprender aponta para o lado errado
Você acaba de reler uma aula e tudo parece claro. Qual é a chance de explicar o mesmo conteúdo daqui a uma semana? A previsão que as pessoas fazem é ruim de um modo consistente.

- No estudo de Karpicke e Roediger, os quatro grupos previram o mesmo, perto de metade das palavras. Dois lembraram 80%, e dois, um terço [@karpicke2008, p. 967].
- Em um experimento com textos, um grupo leu a passagem cerca de 14 vezes, e outro leu 3 vezes e meia e se testou três vezes. Cinco minutos depois, quem releu foi melhor, e estava *mais confiante*. Uma semana depois, 40% contra 61% [@roediger2006, p. 252-253].
- Kornell e Bjork ensinaram o estilo de pintores com quadros em bloco ou misturados. A mistura funcionou melhor. Mesmo depois do próprio resultado, os participantes avaliaram o bloco como mais eficaz [@kornell2008].
- Em uma disciplina de física, estudantes acertaram mais depois da lista intercalada e acharam que tinham aprendido menos com ela [@samani2021, p. 2].

O padrão tem lógica. A facilidade do momento é um sinal que se sente na hora. A lembrança futura não se sente. Quem usa o primeiro sinal para prever o segundo escolhe, de boa-fé, o treino que menos ajuda. Hartwig, Rohrer e Dedrick pediram a universitários que montassem calendários de estudo de matemática, e a maioria julgou melhores os que tinham pouco espaço e pouca mistura [@hartwig2022].

## Acertar todas também engana
Você respondeu às quatro perguntas do fim da aula e acertou as quatro. Está pronta? O programa calcula, antes de qualquer outra informação, a chance de que seu acerto *real* passe de 80%.

```python rodar
def chance_de_saber(certas, total, limite=0.8, passos=20_000):
    peso = acima = 0.0
    for i in range(passos):
        p = (i + 0.5) / passos
        v = p**certas * (1 - p) ** (total - certas)
        peso += v
        acima += v if p > limite else 0
    return acima / peso


for certas, total in [(1, 1), (4, 4), (7, 8), (12, 12), (14, 16)]:
    print(
        f"{certas:2} de {total:2}: chance de acertar mais de 80% "
        f"das próximas = {chance_de_saber(certas, total):.0%}"
    )
```

Quatro acertos em quatro deixam um terço de chance de você não estar no nível que imagina. Uma pergunta só não diz quase nada. O cálculo supõe perguntas de dificuldade parecida e independentes, e parte da ideia de que qualquer nível era igualmente provável. Mude essas hipóteses e o número muda. A direção fica: poucas perguntas fáceis de acertar dão muita confiança e pouca informação. É o mesmo raciocínio que [aula:projeto14] aplica a testes de software.

# rodar
## O treino em bloco mede metade da habilidade
Resolver um problema sem título exige dois passos: escolher a ferramenta e executá-la. O programa cria três pessoas com habilidades diferentes nesses passos e compara a nota no treino em bloco, em que o título já escolheu, com a nota em uma prova misturada.

```python rodar
import random


def rodada(escolhe, executa, misturado, dado, perguntas=2_000):
    certas = 0
    for _ in range(perguntas):
        sabe_qual = not misturado or dado.random() < escolhe
        certas += sabe_qual and dado.random() < executa
    return certas / perguntas


def comparar():
    dado = random.Random(14)
    print(f"{'pessoa':8}{'escolhe':>9}{'executa':>9}{'treino em bloco':>17}{'prova misturada':>17}")
    for nome, escolhe, executa in [
        ("Bia", 0.95, 0.80),
        ("Caio", 0.45, 0.95),
        ("Dora", 0.70, 0.85),
    ]:
        bloco = rodada(escolhe, executa, False, dado)
        prova = rodada(escolhe, executa, True, dado)
        print(f"{nome:8}{escolhe:9.0%}{executa:9.0%}{bloco:17.0%}{prova:17.0%}")


comparar()
```

Caio tem a melhor nota no treino e a pior na prova. Ele não desaprendeu. O treino nunca perguntou o que ele não sabia. Bia parecia a mais fraca e é quem se sai melhor.

::: teorema O bloco não informa sobre a escolha
Suponha que cada pessoa escolha a ferramenta certa com probabilidade $c$ e a execute com probabilidade $e$, de forma independente. Em treino com o título à vista, a chance de acerto é $e$. Então nenhum número de exercícios em bloco, por maior que seja, permite estimar $c$.
:::
::: demonstracao
A probabilidade de observar $k$ acertos em $n$ exercícios em bloco é $\binom{n}{k} e^k (1-e)^{n-k}$. Ela não contém $c$. Duas pessoas com o mesmo $e$ e valores diferentes de $c$ geram exatamente a mesma distribuição de resultados, e nenhum cálculo sobre esses resultados pode separá-las. Na prova misturada, a chance é $c\,e$, que depende dos dois.
:::

A demonstração é curta, e a consequência é grande: *a boa nota no bloco não é evidência fraca de que você sabe escolher; não é evidência nenhuma*. O modelo simplifica demais em um ponto. Na vida real, escolher mal às vezes ainda leva a uma resposta aceitável, e executar treina um pouco a escolha. A direção, no entanto, combina com o maior teste em sala de aula que encontramos: 54 turmas de matemática foram sorteadas entre listas em bloco e intercaladas por quatro meses. Um mês depois, em uma prova sem aviso, 61% contra 38% [@rohrer2020, p. 2].

```svg alt="Duas filas de oito exercícios. Na de cima, em bloco, aparecem quatro de quórum e quatro de outbox, e só o primeiro de cada grupo exige escolher. Na de baixo, intercalada, todos exigem escolher" legenda="Contorno amarelo: ali a pessoa precisou decidir de que assunto se trata. Em bloco, isso acontece na virada. Na mistura, acontece sempre."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="16" y="32" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">em bloco</text><rect x="16" y="44" width="40" height="40" rx="6" fill="#6aaeff" stroke="#facc15" stroke-width="5"/><text x="36" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="63" y="44" width="40" height="40" rx="6" fill="#6aaeff" stroke="none" stroke-width="5"/><text x="83" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="110" y="44" width="40" height="40" rx="6" fill="#6aaeff" stroke="none" stroke-width="5"/><text x="130" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="157" y="44" width="40" height="40" rx="6" fill="#6aaeff" stroke="none" stroke-width="5"/><text x="177" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="204" y="44" width="40" height="40" rx="6" fill="#34d399" stroke="#facc15" stroke-width="5"/><text x="224" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="251" y="44" width="40" height="40" rx="6" fill="#34d399" stroke="none" stroke-width="5"/><text x="271" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="298" y="44" width="40" height="40" rx="6" fill="#34d399" stroke="none" stroke-width="5"/><text x="318" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="345" y="44" width="40" height="40" rx="6" fill="#34d399" stroke="none" stroke-width="5"/><text x="365" y="71" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><text x="384" y="32" font-size="15" fill="#facc15" text-anchor="end">escolhas: 2</text><text x="16" y="140" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">misturada</text><rect x="16" y="152" width="40" height="40" rx="6" fill="#6aaeff" stroke="#facc15" stroke-width="5"/><text x="36" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="63" y="152" width="40" height="40" rx="6" fill="#34d399" stroke="#facc15" stroke-width="5"/><text x="83" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="110" y="152" width="40" height="40" rx="6" fill="#6aaeff" stroke="#facc15" stroke-width="5"/><text x="130" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="157" y="152" width="40" height="40" rx="6" fill="#34d399" stroke="#facc15" stroke-width="5"/><text x="177" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="204" y="152" width="40" height="40" rx="6" fill="#34d399" stroke="#facc15" stroke-width="5"/><text x="224" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="251" y="152" width="40" height="40" rx="6" fill="#6aaeff" stroke="#facc15" stroke-width="5"/><text x="271" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><rect x="298" y="152" width="40" height="40" rx="6" fill="#34d399" stroke="#facc15" stroke-width="5"/><text x="318" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">O</text><rect x="345" y="152" width="40" height="40" rx="6" fill="#6aaeff" stroke="#facc15" stroke-width="5"/><text x="365" y="179" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">Q</text><text x="384" y="140" font-size="15" fill="#facc15" text-anchor="end">escolhas: 8</text><rect x="16" y="226" width="18" height="14" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="42" y="238" font-size="15" fill="#a9b7c6" text-anchor="start">Q: quórum</text><rect x="216" y="226" width="18" height="14" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="242" y="238" font-size="15" fill="#a9b7c6" text-anchor="start">O: outbox</text></svg>
```

## Quando voltar: um modelo de brinquedo e um estudo de verdade
Voltar logo é inútil, porque nada foi esquecido e o esforço é pequeno. Voltar tarde demais também, porque já não há o que fortalecer. O programa põe as duas forças em uma conta só. A lembrança cai com o tempo; uma recuperação que dá certo deixa a memória mais firme, e tanto mais quanto maior foi o esquecimento vencido. Os números são inventados.

```python rodar
def resta(dias, firmeza):
    return 1 / (1 + dias / firmeza)


def lembranca(intervalo, prova, firmeza=4):
    antes = resta(intervalo, firmeza)
    ganhou = firmeza * (1 + 12 * (1 - antes))
    return antes * resta(prova, ganhou) + (1 - antes) * resta(prova, firmeza)


print("prova em  melhor intervalo  fração  sem nada  melhor  4x mais")
for prova in [7, 30, 120]:
    melhor = max(range(prova + 1), key=lambda d: lembranca(d, prova))
    a, b, c = [lembranca(d, prova) for d in (0, melhor, 4 * melhor)]
    print(f"{prova:3} dias {melhor:11} dias {melhor / prova:8.0%} {a:9.0%} {b:7.0%} {c:8.0%}")
```

Três coisas valem a leitura. O melhor intervalo não é zero. Errar para mais custa menos do que não esperar nada: quatro vezes o intervalo ideal ainda ganha com folga de uma sessão única. E o melhor intervalo cresce com o prazo da prova, mas como *fração* do prazo ele encolhe.

```svg alt="Curva da lembrança em uma prova 30 dias depois, conforme o intervalo entre estudo e revisão. Começa em 12% sem intervalo, sobe rápido até 31% perto de 3 dias e cai devagar até cerca de 17% com 30 dias" legenda="A subida é rápida, e a descida é lenta. Na dúvida entre voltar cedo e voltar tarde, espere um pouco mais. Curva do modelo de brinquedo."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M50 30V210H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 162H384" stroke="#334155" stroke-width="1"/><text x="44" y="167.0" font-size="15" fill="#a9b7c6" text-anchor="end">10%</text><path d="M50 114H384" stroke="#334155" stroke-width="1"/><text x="44" y="119.0" font-size="15" fill="#a9b7c6" text-anchor="end">20%</text><path d="M50 66H384" stroke="#334155" stroke-width="1"/><text x="44" y="71.0" font-size="15" fill="#a9b7c6" text-anchor="end">30%</text><path d="M50.0 153.5L55.5 102.5L61.0 78.9L66.5 67.9L72.0 63.2L77.5 61.8L83.0 62.3L88.5 63.8L94.0 65.9L99.5 68.3L105.0 70.8L110.5 73.3L116.0 75.8L121.5 78.3L127.0 80.6L132.5 82.9L138.0 85.1L143.5 87.1L149.0 89.1L154.5 91.0L160.0 92.8L165.5 94.5L171.0 96.1L176.5 97.6L182.0 99.1L187.5 100.5L193.0 101.8L198.5 103.1L204.0 104.3L209.5 105.4L215.0 106.5L220.5 107.6L226.0 108.6L231.5 109.6L237.0 110.5L242.5 111.4L248.0 112.3L253.5 113.1L259.0 113.9L264.5 114.6L270.0 115.4L275.5 116.1L281.0 116.8L286.5 117.4L292.0 118.1L297.5 118.7L303.0 119.3L308.5 119.8L314.0 120.4L319.5 120.9L325.0 121.5L330.5 122.0L336.0 122.5L341.5 122.9L347.0 123.4L352.5 123.8L358.0 124.3L363.5 124.7L369.0 125.1L374.5 125.5L380.0 125.9" fill="none" stroke="#6aaeff" stroke-width="4"/><text x="50" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="83" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="182" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="380" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">30</text><text x="215" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">dias entre estudo e revisão</text><circle cx="83" cy="62" r="7" fill="#34d399"/><text x="95" y="52.29794535615295" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">3 dias: 31%</text><circle cx="50" cy="154" r="7" fill="#fb8b8b"/><text x="64" y="167.52941176470588" font-size="15" fill="#fb8b8b" text-anchor="start">sem intervalo: 12%</text><text x="270" y="139.37360890302068" font-size="15" fill="#e6edf3" text-anchor="middle">cai devagar</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50.0 153.5L55.5 102.5L61.0 78.9L66.5 67.9L72.0 63.2L77.5 61.8L83.0 62.3L88.5 63.8L94.0 65.9L99.5 68.3L105.0 70.8L110.5 73.3L116.0 75.8L121.5 78.3L127.0 80.6L132.5 82.9L138.0 85.1L143.5 87.1L149.0 89.1L154.5 91.0L160.0 92.8L165.5 94.5L171.0 96.1L176.5 97.6L182.0 99.1L187.5 100.5L193.0 101.8L198.5 103.1L204.0 104.3L209.5 105.4L215.0 106.5L220.5 107.6L226.0 108.6L231.5 109.6L237.0 110.5L242.5 111.4L248.0 112.3L253.5 113.1L259.0 113.9L264.5 114.6L270.0 115.4L275.5 116.1L281.0 116.8L286.5 117.4L292.0 118.1L297.5 118.7L303.0 119.3L308.5 119.8L314.0 120.4L319.5 120.9L325.0 121.5L330.5 122.0L336.0 122.5L341.5 122.9L347.0 123.4L352.5 123.8L358.0 124.3L363.5 124.7L369.0 125.1L374.5 125.5L380.0 125.9"/></circle></svg>
```

O estudo de verdade tem a mesma forma, com números próprios. Cepeda e colegas ensinaram fatos a mais de 1.350 pessoas, variaram a data da revisão até três meses e meio e a da prova até um ano. O melhor intervalo ficou em torno de 20% a 40% do prazo quando a prova vinha em uma semana, e de 5% a 10% quando vinha em um ano [@cepeda2008]. O modelo acerta o desenho e erra os valores para prazos longos, o que é mais uma razão para confiar nos dados, e não nele.

Aplique à recomendação da aula, "refaça daqui a dois dias". Se você quer lembrar na semana que vem, dois dias são 29% do prazo, dentro da faixa. Para lembrar daqui a um ano, a mesma faixa aponta uma revisão entre 18 e 37 dias depois. As duas recomendações estão certas, para objetivos diferentes. Falta à aula dizer: *para quando?*

# linhas
## Número e versão não são duas proteções que se somam sempre
O resumo desta aula diz "id contra repetição, versão contra desordem". No programa da aula, as duas convivem bem. Vale perguntar por quê, porque a resposta é um ótimo caso de contraste. O programa abaixo gera todas as ordens de chegada de três mensagens com uma repetida, e testa quatro combinações de proteção em dois tipos de mensagem. No primeiro, cada mensagem traz o *total* de lugares livres, como na aula. No segundo, traz a *diferença*: menos 10, menos 10, menos 20.

```python rodar
from itertools import permutations

ESTADO = [("m1", 1, 90), ("m2", 2, 80), ("m3", 3, 60)]
DIFERENCA = [("m1", 1, -10), ("m2", 2, -10), ("m3", 3, -20)]


def consumir(chegada, soma, por_id, por_versao):
    lugares, versao, vistos = 100, 0, set()
    for id, v, valor in chegada:
        if por_id and id in vistos or por_versao and v <= versao:
            continue
        vistos.add(id)
        versao = max(versao, v)
        lugares = lugares + valor if soma else valor
    return lugares


def erros(mensagens, soma, **regras):
    ordens = {o for repetida in mensagens for o in permutations([*mensagens, repetida])}
    return sum(consumir(o, soma, **regras) != 60 for o in ordens), len(ordens)


print(f"{'proteção':16}{'traz o total':>14}{'traz a diferença':>18}")
for nome, i, v in [
    ("nenhuma", False, False),
    ("número", True, False),
    ("versão", False, True),
    ("as duas", True, True),
]:
    celulas = [erros(m, s, por_id=i, por_versao=v) for m, s in [(ESTADO, False), (DIFERENCA, True)]]
    print(
        f"{nome:16}"
        + "".join(f"{f'{e} de {t} erradas':>{w}}" for (e, t), w in zip(celulas, [16, 18]))
    )
```

Quando a mensagem traz o total, a versão sozinha resolve tudo, inclusive a repetição, e o número sozinho falha em dois terços das ordens. Quando traz a diferença, é o contrário: o número resolve tudo. Acrescentar a versão **estraga**. Uma diferença que chega atrasada ainda precisa ser somada, e a regra da versão a joga fora.

A pergunta que separa os dois casos não está no nome da proteção. Está no conteúdo: *esta mensagem substitui o que eu sei ou se acrescenta a ele?* Um consumidor que soma não pode descartar o que chegou tarde. Se precisa da ordem, guarda o que chegou cedo e espera o que falta. O tema continua em [aula:mensagens] e em [aula:leituramodelo].

## Os pares que este nível confunde
A tabela é o material de contraste da revisão. Cubra a coluna do meio e tente dizer a diferença em uma frase. Se a frase sair com o mesmo verbo para os dois, o par ainda está misturado.

| Par | A pergunta que separa | Onde refazer |
|---|---|---|
| silêncio e recusa | alguém *decidiu* alguma coisa? | [aula:falhaparcial] |
| chave de idempotência e token de proteção | quero repetir sem efeito, ou barrar quem perdeu a vez? | [aula:lockdist] |
| quórum e consenso | é suficiente que os grupos se encontrem, ou é preciso escolher um valor só? | [aula:quorum] |
| réplica atrasada e réplica errada | o valor existiu um dia? | [aula:replica] |
| hora maior e fato posterior | os dois relógios são o mesmo? | [aula:relogio] |
| repetir e compensar | já passei do ponto sem volta? | [aula:saga] |
| descartar e segurar | quem espera pode esperar mais? | [aula:descarte] e [aula:pressao] |
| fila de falhas e fila de espera | alguém precisa *olhar* para isto? | [aula:dlq] |
| dividir e replicar | falta espaço de escrita ou de leitura? | [aula:shard] |
| convergir e estar certo | todas as cópias iguais violam alguma regra? | [aula:crdt] |

Leia a última linha com calma. Duas réplicas de venda do Teatro Aurora podem convergir para o mesmo total, sem perder nenhuma mensagem, e ter vendido a mesma poltrona duas vezes. Convergência é uma promessa sobre as cópias, e não sobre o teatro.

## O que os estudos medem, em uma escala só
Tamanhos de efeito aparecem como `g` ou `d`: a diferença entre as médias dos grupos, dividida pela variação entre as pessoas. O número é abstrato. O programa o traduz de dois jeitos, supondo notas em forma de sino: em que posição do grupo de comparação ficaria a pessoa mediana do outro grupo, e com que frequência alguém sorteado de um supera alguém sorteado do outro.

```python rodar
from statistics import NormalDist

estudos = [
    ("lembrar, sala de aula", 0.499),
    ("transferir para outra pergunta", 0.40),
    ("intercalar, geral", 0.42),
    ("intercalar, com sorteio de turmas", 0.83),
    ("lembrar, matemática", 0.18),
    ("intercalar listas de palavras", -0.39),
]
normal = NormalDist()
print(f"{'estudo':33}{'efeito':>7}{'posição':>9}{'par sorteado':>14}")
for nome, d in estudos:
    print(f"{nome:33}{d:7.2f}{normal.cdf(d):9.0%}{normal.cdf(d / 2**0.5):14.0%}")
```

Um efeito de 0,50 leva a pessoa do meio da turma para a posição 69 em 100. É muito para uma mudança que não custa dinheiro. Mas, ao comparar duas pessoas ao acaso, quem usou a técnica perde em mais de um terço das vezes. **Um bom efeito médio convive com muita gente para quem não funcionou**, e a sua experiência individual não refuta nem confirma o estudo.

```svg alt="Seis efeitos em uma régua de menos 0,5 a 1. Lembrar em sala 0,50; transferir 0,40; intercalar no geral 0,42; intercalar em 54 turmas 0,83; lembrar em matemática 0,18, marcado como incerto; intercalar listas de palavras menos 0,39" legenda="Direita do zero: a técnica ajudou. O ponto vazado tem intervalo de confiança que inclui o zero. O ponto à esquerda é um caso em que o bloco foi melhor."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M150 16V232" stroke="#334155" stroke-width="1"/><text x="150.0" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">-0,5</text><path d="M228 16V232" stroke="#e6edf3" stroke-width="2"/><text x="227.5" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><path d="M305 16V232" stroke="#334155" stroke-width="1"/><text x="305.0" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">0,5</text><path d="M382 16V232" stroke="#334155" stroke-width="1"/><text x="382.5" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="8" y="39" font-size="15" fill="#e6edf3" text-anchor="start">lembrar, sala</text><path d="M228 34H305" stroke="#6aaeff" stroke-width="4"/><circle cx="305" cy="34" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="3"/><text x="8" y="75" font-size="15" fill="#e6edf3" text-anchor="start">transferir</text><path d="M228 70H290" stroke="#6aaeff" stroke-width="4"/><circle cx="290" cy="70" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="3"/><text x="8" y="111" font-size="15" fill="#e6edf3" text-anchor="start">misturar, geral</text><path d="M228 106H293" stroke="#facc15" stroke-width="4"/><circle cx="293" cy="106" r="8" fill="#facc15" stroke="#facc15" stroke-width="3"/><text x="8" y="147" font-size="15" fill="#e6edf3" text-anchor="start">misturar, 54 turmas</text><path d="M228 142H356" stroke="#facc15" stroke-width="4"/><circle cx="356" cy="142" r="8" fill="#facc15" stroke="#facc15" stroke-width="3"/><text x="8" y="183" font-size="15" fill="#e6edf3" text-anchor="start">lembrar, matem.</text><path d="M228 178H255" stroke="#6aaeff" stroke-width="4"/><circle cx="255" cy="178" r="8" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="8" y="219" font-size="15" fill="#e6edf3" text-anchor="start">misturar palavras</text><path d="M167 214H228" stroke="#fb8b8b" stroke-width="4"/><circle cx="167" cy="214" r="8" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="3"/></svg>
```

Os números vêm de Yang e colegas para recuperação em sala [@yang2021]; de Pan e Rickard para transferência, com intervalo de confiança de 0,31 a 0,50 [@pan2018, p. 2]; de Brunmair e Richter para a intercalação em geral e para listas de palavras [@brunmair2019]; do ensaio de Rohrer e colegas [@rohrer2020, p. 2]; e de Murray, Horner e Göbel para recuperação em matemática [@murray2025]. Não compare linhas como se fosse um campeonato. Cada uma usou um grupo de comparação, um prazo e um tipo de prova.

# quebre
## Quando a técnica não funcionou
A prática de recuperação é um dos resultados mais repetidos da psicologia da aprendizagem. Justamente por isso, vale conhecer onde ela falhou.

**Pela internet, com voluntários pagos.** Em 2026, Sigayret e colegas publicaram dois experimentos em uma plataforma de participantes. Usaram materiais já testados, correção das respostas e prova posterior. Não acharam diferença entre se testar e reler, em nenhum dos dois. O dado que mais informa está no caminho: dos 426 recrutados para o segundo experimento, 129 chegaram ao fim, e mais da metade não cumpriu a instrução de escrever por três minutos [@sigayret2026, p. 5-6]. Os autores atribuem o resultado ao pouco envolvimento e avisam que a perda de participantes reduziu a força do estudo. É uma explicação plausível, dada depois do fato, e portanto a ser testada.

**Em matemática.** A revisão de Murray e colegas achou só sete estudos que comparavam testar-se e reler em matemática. O efeito médio foi 0,18, com intervalo que inclui o zero. Para o espaçamento o resultado foi firme e menor do que em outras áreas: 0,28 [@murray2025]. Os autores lembram uma dificuldade que vale para quem estuda programação: em muitos estudos não se sabe se a pessoa resolveu de memória ou com o exemplo aberto ao lado.

**Sem correção.** Silva comparou copiar e escrever de memória com crianças de 5º ano em uma escola pública brasileira. Sem mostrar a palavra certa depois da tentativa, deu empate: 5,0 contra 4,7 palavras em 15, quatro dias depois [@silva2022, p. 22]. Com a correção, lembrar ganhou [@silva2022, p. 30]. Para esta revisão, a regra é direta: responder no papel e *não conferir* é fazer metade do exercício.

**Com atenção total e palavras soltas.** Cruz trabalhou com 40 universitários em sua dissertação na UFMG. Quando faziam outra tarefa ao mesmo tempo, evocar foi melhor do que reler. Com atenção focada, não houve diferença na evocação livre, e no teste de reconhecimento reler foi melhor [@cruz2018, p. 5].

O que os casos têm em comum? Em nenhum deles a memória funcionou ao contrário. Mudaram o esforço real, a correção, o tipo de prova e o prazo. São as condições de uso da técnica, e elas raramente aparecem na frase "teste-se em vez de reler".

## Lembrar a resposta não é saber usar
Aqui está o limite que mais importa para quem estuda arquitetura. Ramgopal e colegas acompanharam 230 estudantes por um semestre, com três sessões espaçadas por semana e uma prova três semanas depois da última. O plano foi registrado antes. Nas perguntas repetidas, quem tinha se testado foi melhor. Nas perguntas *relacionadas*, com resposta diferente, não houve ganho geral de acerto. Análises exploratórias indicaram transferência positiva em parte dos casos e *negativa* em outros: a resposta decorada atrapalhou [@ramgopal2026, p. 1 e 15].

Pan e Rickard, com 122 experimentos, acham transferência média de 0,40. Ela é maior para perguntas de aplicação e quase desaparece para conteúdo que não foi praticado e para problemas com exemplo resolvido. Ao corrigir para o viés de publicação, a previsão cai bastante, e muitas vezes não sobra transferência quando faltam as condições favoráveis: resposta elaborada, bom desempenho no treino e semelhança entre o que se praticou e o que se pede [@pan2018, p. 2].

A consequência é prática. Decorar "o outbox promete ao menos uma vez" ajuda a responder essa pergunta. Para reconhecer o outbox em um chamado escrito por alguém do atendimento, é preciso praticar com chamados. É por isso que os exercícios abaixo quase nunca citam o nome da aula.

::: debate Funciona com material complexo?
**Van Gog e Sweller** reuniram estudos em que o efeito diminui ou some conforme cresce o número de elementos que precisam ser pensados juntos, e lembraram que isso já fora notado um século antes [@vangog2015].

**Karpicke e Aue** responderam no mesmo ano. Para eles, a complexidade não foi definida de modo mensurável; nenhum dos experimentos com exemplos resolvidos a manipulou; e a revisão deixou de fora estudos com material complexo e efeito positivo. Nos dados dos próprios adversários, uma reanálise favorece um efeito pequeno e positivo, e não efeito nenhum, em uma razão de cerca de 4 para 1 [@karpicke2015, p. 324]. Para eles, o que falhou foi o *modo* de recuperar: completar lacunas em frases soltas exige menos do que reconstruir a ideia inteira [@karpicke2015, p. 323].

**Em que condição cada lado ajuda você.** Se ainda não consegue acompanhar uma saga com o texto aberto, testar-se nela rende pouco: estude um caso resolvido primeiro. Se acompanha com o texto aberto e trava sem ele, chegou a hora de recuperar, e com folha em branco, não com lacunas. Essa divisão é uma leitura da aula, compatível com os dois artigos e não testada por eles.
:::

## O preço que o gráfico não mostra
O ensaio das 54 turmas é o mais forte a favor da mistura, e seus autores listam o que ele não resolve. Listas intercaladas provavelmente tomam mais tempo, e o tempo não foi medido. Se foi maior, o ganho *por hora* é menor do que parece. O efeito também pode ser menor em provas mais próximas. E dois ingredientes talvez sejam necessários: um pouco de prática em bloco no primeiro contato e correção das respostas, que estiveram presentes no estudo [@rohrer2020, p. 21-22].

Some a isso a origem dos dados. Na revisão de Agarwal e colegas sobre experimentos em escolas, só 6% vinham de fora de países ocidentais, ricos e industrializados [@agarwal2021, p. 2]. As dissertações e a tese brasileiras citadas aqui são pequenas, e valem também por isso: mostram condições que a literatura maior quase não cobre.

E em programação? O que encontramos é animador e fraco como prova. Smith e colegas compararam dois semestres de um curso de Python, um com oito avaliações e outro com duas. Com mais avaliações, o desempenho em escrever código foi de 9,1 a 13,5 pontos percentuais maior. Eram turmas diferentes, sem sorteio, como os autores ressaltam [@smith2023, p. 1 e 6]. Moraes e colegas viram notas melhores entre 18 estudantes que espaçaram e misturaram questionários do que entre 29 que não o fizeram [@moraes2023, p. 412]. Quem espaça por conta própria já é diferente de quem não espaça. Não encontramos nesta busca um experimento com sorteio sobre intercalação com profissionais de software.

# agora
## Doze casos sem etiqueta
Todos são do Teatro Aurora, fictício, com números inventados. Responda no papel, **com uma frase de justificativa**, antes de abrir a solução. Marque com um ponto os que acertou com dúvida: eles voltam para a fila junto com os erros. A ordem é misturada de propósito. Faça quatro por vez, em dias diferentes.

::: exercicio A fila que ninguém pediu
Entram 50 pedidos por segundo. Cada um levava 0,4 segundo. O parceiro de pagamento ficou lento, e agora cada um leva 2 segundos. O servidor aceita 60 pedidos ao mesmo tempo. O que acontece, e o que você faz primeiro?
:::
::: solucao
Antes havia $50 \times 0{,}4 = 20$ em andamento. Agora seriam $50 \times 2 = 100$, e só cabem 60. O servidor atende no máximo $60 / 2 = 30$ por segundo, e 20 por segundo sobram, em fila crescente. Primeiro, limite quantos pedidos podem ficar presos no parceiro, com prazo curto, para o resto do site continuar. Aumentar os 60 só leva o problema para o parceiro. **Confunde com:** falta de máquina. Refaça [aula:little] e [aula:breaker].
:::

::: exercicio O e-mail de ontem
Uma pessoa recebeu às 9h um e-mail dizendo "restam 80 lugares". O site mostrava 60 desde a noite anterior. Nenhuma mensagem se perdeu. O que faltou?
:::
::: solucao
Chegou tarde uma mensagem mais velha, e o consumidor aplicou a última *a chegar*, e não a mais nova. Como ela traz o total, comparar a versão resolve. Se trouxesse "vendidos 20", descartar seria o erro. **Confunde com:** repetição, que um registro de números já vistos trataria e que aqui não ajudaria. Refaça [aula:mensagens].
:::

::: exercicio Duas vendedoras e uma poltrona
Uma máquina pegou a trava da poltrona A1 por 10 segundos e ficou parada 14. Outra pegou a trava, vendeu e saiu. A primeira voltou e gravou. A trava funcionou como prometido? Que verificação faltou, e onde?
:::
::: solucao
Funcionou: ela prometia expirar. Faltou o *destino* recusar quem perdeu a vez, comparando o número que acompanha cada concessão da trava. Um prazo maior reduz a frequência e não elimina o caso. No teatro, uma restrição de unicidade por poltrona e sessão faria o papel sem trava nenhuma. **Confunde com:** chave de idempotência, que serviria se fosse a *mesma* compra repetida. Refaça [aula:lockdist].
:::

::: exercicio A página que piora com o crescimento
A página inicial chama 5 serviços em paralelo. Cada um passa de 1 segundo em 1% das vezes. A equipe quer chegar a 20 serviços. Que fração das visitas passará de 1 segundo, se as demoras forem independentes?
:::
::: solucao
Com 5, $1 - 0{,}99^5 \approx 4{,}9\%$. Com 20, $1 - 0{,}99^{20} \approx 18{,}2\%$. Nenhum serviço piorou. A página espera pelo mais lento, e o painel de cada serviço continuará verde. **Confunde com:** a média, que não muda. Refaça [aula:cauda].
:::

::: exercicio O silêncio do parceiro
A reserva de hotel do pacote de estreia não respondeu em 30 segundos. O pagamento e o ingresso já saíram. O programa deve cancelar os dois?
:::
::: solucao
Ainda não. O hotel não recusou; não se sabe o que houve. Consulte pela chave da reserva, ou repita com a mesma chave, até haver uma resposta. Com recusa clara, compense na ordem planejada. Se o prazo da pessoa acabar antes, essa é uma decisão de negócio, tomada com o estado `desconhecido` gravado, e alguém precisa ir atrás da reserva que pode existir. **Confunde com:** recusa. Refaça [aula:falhaparcial] e [aula:saga].
:::

::: exercicio Cinco cópias
O cadastro tem 5 réplicas. A escrita espera 3 e a leitura pergunta a 2. A equipe diz que "maioria na escrita garante leitura nova". Está certa? Quais são as duas saídas, e o que cada uma custa?
:::
::: solucao
Não: $3 + 2 = 5$, que não passa de 5. As duas consultadas podem ser as que não receberam. Ler de 3 resolve e deixa a leitura mais lenta. Escrever em 4 também, e a escrita para quando duas réplicas caem. E, mesmo com os grupos se encontrando, uma escrita *em andamento* ainda pode aparecer e sumir entre duas leituras. **Confunde com:** consenso. Refaça [aula:quorum].
:::

::: exercicio Vinte e sete
O parceiro caiu por um minuto. O registro dele mostra 27 vezes o tráfego normal. O aplicativo, o servidor e a biblioteca de rede tentam três vezes cada. O que você muda, e em que camada?
:::
::: solucao
$3 \times 3 \times 3 = 27$. Escolha uma camada para repetir, em geral a que conhece a chave e o prazo da pessoa, e desligue as outras. Espalhe as esperas e limite as repetições a uma parcela do tráfego. **Confunde com:** falta de capacidade do parceiro. Refaça [aula:cascata].
:::

::: exercicio A compra que sumiu
Ana comprou, foi para "meus ingressos" e não viu nada. Atualizou, e apareceu. A leitura vem de uma réplica com até 3 segundos de atraso. Cite duas soluções que não obriguem todo mundo a ler do líder.
:::
::: solucao
Mandar para o líder só a própria pessoa, por alguns segundos depois da compra. Ou devolver, com a compra, a posição gravada, e pedir à réplica que espere alcançá-la. A primeira depende de o atraso ficar dentro do limite; a segunda acompanha o atraso real. **Confunde com:** perda de dado. Refaça [aula:lerescrita].
:::

::: exercicio Quem chegou antes
Dois pedidos pela última poltrona foram anotados por máquinas diferentes: 20:00:00,120 e 20:00:00,180. Os relógios delas podem divergir em até 100 milissegundos. Quem foi primeiro?
:::
::: solucao
Pelas marcas, não dá para saber: 60 milissegundos cabem dentro da divergência. A saída é outra pergunta: *quem decide?* Um só lugar, o banco que tem a restrição de unicidade, coloca os dois em fila, e a ordem dele passa a ser a ordem. Diga isso no regulamento da venda. **Confunde com:** precisão, como se mais casas decimais ajudassem. Refaça [aula:relogio].
:::

::: exercicio A estreia que derruba uma máquina só
As vendas foram divididas por espetáculo em 8 máquinas. Na estreia, uma fica em 100% e sete em 5%. Dobrar para 16 máquinas ajuda?
:::
::: solucao
Não: o espetáculo da estreia continua inteiro em uma delas. A chave de divisão concentra a carga. Dividir esse espetáculo por setor da plateia espalha as vendas e complica a pergunta "quantos lugares restam?", que passa a somar partes. Antes disso, uma fila de entrada pode custar menos. **Confunde com:** falta de máquinas. Refaça [aula:shard].
:::

::: exercicio Contar sem combinar
Duas bilheterias funcionam sem rede entre si e juntam os contadores depois. O total de vendidos sai certo em qualquer ordem de junção. A gerente pergunta se pode deixar assim no dia da lotação. O que você responde?
:::
::: solucao
O total ficará certo, e a casa pode ter vendido além da lotação. A união garante que as cópias fiquem iguais. "Nunca passar de 400" exige combinar antes: por exemplo, dar a cada bilheteria uma cota e trocar cotas quando houver rede. O preço é uma bilheteria esgotar com a outra ainda vendendo. **Confunde com:** convergência com correção. Refaça [aula:crdt] e [aula:cap].
:::

::: exercicio A mensagem que voltou na segunda (nível de qualificação)
O consumidor de créditos guarda as chaves vistas por 24 horas. Uma mensagem falhou na sexta às 18h e foi para a fila de falhas *depois* de o crédito ter sido gravado, porque a confirmação se perdeu. Na segunda às 9h, alguém reprocessa a fila inteira. (a) O que acontece? (b) Qual condição geral evita o problema? (c) Aumentar a guarda para 7 dias resolve? (d) Proponha um desenho que não dependa de prazo.
:::
::: solucao
(a) Passaram 63 horas, e a chave foi apagada. A mensagem parece nova, e o crédito acontece duas vezes.

(b) Seja $G$ o tempo de guarda e $R$ o maior intervalo possível entre a primeira aplicação e a última entrega da mesma mensagem, incluindo repetição automática, fila de falhas e ação de uma pessoa. É preciso $G > R$. A condição é necessária e suficiente se a chave é gravada na mesma transação do crédito: com $G > R$, toda entrega repetida encontra a chave; com $G < R$, existe uma entrega depois da limpeza.

(c) Só se $R$ for menor que 7 dias *por construção*. Uma fila de falhas sem prazo tem $R$ sem limite. Faça a fila expirar em 5 dias, ou faça o reprocessamento consultar o destino para mensagens mais velhas que $G$.

(d) Torne a chave permanente onde o fato é permanente: uma restrição de unicidade na própria tabela de créditos. O custo é um índice que cresce com os créditos, que já seriam guardados de qualquer modo. Outra saída é a mensagem trazer o total com versão, e o consumidor guardar um número por conta. **Confunde com:** defeito na fila de falhas, que fez o que prometeu. Refaça [aula:dlq], [aula:outbox] e [aula:projeto14].
:::

## Os doze casos em grupo, e a chefia pedindo as notas
Feita a sós, esta revisão só expõe você a si mesma. Em grupo, ela ganha plateia, e às vezes ganha uma planilha. O terminal de contêineres, as pessoas e os números desta cena são fictícios.

Um terminal portuário opera um sistema que conversa com navios, alfândega e transportadoras. Juçara junta seis pessoas e aplica os doze casos acima. No caso do silêncio do parceiro, Glória, 22 anos de casa, responde antes de todos: "sem resposta em 30 segundos, cancela e pede de novo". Ela não disse "acho". Dois colegas que tinham escrito "consultar pela chave" apagam a resposta.

Juçara viu os dois apagarem. Ela podia corrigir Glória ali. Preferiu outra ordem: "antes da solução, cada um lê em voz alta o que estava escrito **primeiro**, inclusive o que foi riscado". Os dois leram. Glória ouviu, pensou e disse: "eles têm razão. É o que eu faço no telefone há vinte anos: ligo e pergunto se chegou. Não sei por que aqui respondi outra coisa".

### Errar com certeza não é o pior erro
Janet Metcalfe e Bridgid Finn estudaram erros ditos com muita confiança. Depois da correção, eles eram **mais** fáceis de consertar do que os erros ditos com dúvida. E, quando a pessoa dizia "no fundo eu já sabia", costumava haver verdade nisso: com uma segunda chance, ela chegava à resposta certa mais vezes [@metcalfe2011]. Eram estudantes universitários com perguntas de conhecimento geral, sem chefia por perto. O estudo ajuda a ler a frase de Glória com generosidade. Não diz o que acontece quando o erro é público e a reputação está em jogo.

Dois erros aconteceram naquela mesa, e só um era dela. O outro foi de quem sabia e apagou. Se ninguém pedisse as respostas riscadas, o grupo teria saído achando que todos erraram juntos.

### O pedido de Haroldo
Na sexta-feira, Haroldo, gerente do plantão, escreve: "me manda as notas? Preciso escolher quem fica sozinho de madrugada a partir de maio". O pedido parece invasivo, e tem um motivo sério. Se ele escolher mal, um navio fica parado, e uma pessoa fica sozinha com um problema que não sabe tratar.

Juçara tinha dito que a revisão era para aprender. Antes de falar de combinado, ela faz uma conta: o que doze casos dizem sobre duas pessoas, uma que acerta 80% de verdade e outra que acerta 70%?

```python rodar
from math import comb


def chances(n, p):
    return [comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(n + 1)]


def empata_ou_passa(n, forte, fraca):
    a, b = chances(n, forte), chances(n, fraca)
    return sum(a[i] * b[j] for i in range(n + 1) for j in range(i, n + 1))


for n in [12, 48, 200]:
    print(f"{n:>3} casos: {empata_ou_passa(n, 0.80, 0.70):.0%}")
```

Com doze casos, a pessoa que sabe menos empata ou fica na frente em mais de um terço das vezes. O ranking que Haroldo pediria não serve nem para o que ele quer. É a mesma lição das quatro perguntas da parte "Preveja", agora com o emprego de alguém dentro.

### Três respostas possíveis
**Mandar as notas.** Ele decide hoje. Na próxima revisão, seis pessoas vão estudar para não aparecer, e as respostas riscadas não serão mais lidas em voz alta.

**Recusar e parar aí.** O combinado fica de pé. Haroldo escolhe do mesmo jeito, por impressão, e quem fala com mais certeza leva vantagem. Naquela semana, seria Glória no pior dia dela.

**Separar as duas coisas.** Ele recebe hoje os **pares** que o grupo confundiu, sem nomes: quatro de seis trocaram silêncio por recusa. Para o plantão, haverá outra atividade, avisada antes: cada pessoa conduz dois incidentes simulados, com a lista do que se espera na mão e Haroldo na sala. Quem não passar repete, acompanhada.

Juçara propõe a terceira. O preço é claro. Leva três semanas, e até lá o plantão continua em dupla, com seis noites pagas a mais. Haroldo aceita, com uma pergunta justa: "e se você souber que alguém é um risco?". Ela responde que dirá à própria pessoa, e a ele, no mesmo dia, sem esperar atividade nenhuma. Sigilo de estudo não cobre perigo.

Uma metanálise de 24 estudos, quase todos em sala de aula, dá apoio parcial a essa separação. Exercícios de teste antes da prova **reduziram** a ansiedade diante dela, com efeito médio de 0,52. Quando a pessoa precisava lembrar sem alternativas para marcar, como aqui, o resultado foi menor e incerto. Os autores recomendam que esses exercícios não valham nota [@yang2023, p. 15, 19, 20 e 28 do manuscrito]. São estudantes, e a prova deles não decide quem dorme.

::: exercicio Responda a quem pediu as notas
Você prometeu a um grupo que a revisão era para aprender. A chefia pede os resultados por pessoa. Escreva a resposta em até seis frases.
:::
::: solucao
Uma versão: "Haroldo, eu disse ao grupo que era para aprender, e quero manter isso. As notas também enganariam você: com doze casos, quem sabe menos empata ou passa em um terço das vezes. O que já posso dar é o que o grupo confunde: quatro de seis tratam silêncio como recusa. Para o plantão, proponho dois incidentes simulados por pessoa, avisados, com você na sala, até o dia 24. Até lá, a dupla continua. Se eu vir um risco antes disso, falo com a pessoa e com você no mesmo dia."

**Correção, de 0 a 5.** Mantém o combinado e diz qual era (1). Reconhece a necessidade de quem pediu (1). Dá uma razão além da promessa, que também sirva a ele (1). Oferece outro caminho, com data e custo (1). Diz em que caso o sigilo não vale (1).
:::

**Um degrau acima.** Uma principal decide, antes de qualquer revisão ou simulado, para que servem os resultados, quem os vê e o que nunca será feito com eles. Escreve isso no convite. Uma diretora pergunta por que Haroldo precisou pedir a nota de um grupo de estudo. O terminal pôs gente sozinha de madrugada durante anos, sem combinar o que é estar pronta. Faltava um critério, e a falta dele empurrou um gerente cuidadoso para o primeiro número que apareceu.

## Monte a sua fila de revisão
O programa recebe o histórico de acertos de cada pergunta e diz quando voltar. Cada acerto seguido alonga o intervalo; um erro volta ao começo.

```python rodar
respostas = {
    "timeout não é recusa": [True, True, True],
    "leitura e escrita se cruzam": [True, False],
    "token contra trava vencida": [False],
    "versão ou número da mensagem": [False, True],
}
INTERVALOS = [2, 7, 21, 60]


def proxima(historico):
    seguidas = 0
    for certa in historico:
        seguidas = seguidas + 1 if certa else 0
    return INTERVALOS[min(seguidas, len(INTERVALOS) - 1)]


fila = sorted(respostas, key=lambda q: (proxima(respostas[q]), q))
for pergunta in fila:
    print(f"daqui a {proxima(respostas[pergunta]):2} dias: {pergunta}")
```

Troque as perguntas pelas suas. Os intervalos de 2, 7, 21 e 60 dias são uma escolha da aula, próxima das faixas de Cepeda e colegas, e não um ótimo demonstrado. Acerto com dúvida entra como erro.

## Um roteiro de pesquisa para um trimestre
**Pergunta.** Casos misturados ajudam profissionais a reconhecer problemas de sistemas distribuídos *novos*, em comparação com os mesmos casos em bloco?

**Desenho.** 60 pessoas que já fizeram este nível, sorteadas em dois grupos. Os dois resolvem os mesmos 24 casos em quatro semanas, com correção. Muda só a ordem. Seis semanas depois, sem aviso do conteúdo, todos recebem 12 chamados inéditos.

**Medida.** Primeiro, se a pessoa nomeou o problema certo; depois, se a ação proposta serve. Duas pessoas corrigem sem saber o grupo. Registre o *tempo* gasto em cada caso, que é a lacuna apontada por Rohrer e colegas [@rohrer2020, p. 22].

**Ameaças.** Com 30 por grupo, só um efeito grande, perto de 0,7, aparece com boa chance; anuncie isso antes. Quem desiste no meio não desiste ao acaso. Profissionais conversam entre si.

**O que mudaria a conclusão.** Se a mistura ganhar por caso e empatar por hora, o conselho da aula passa a depender de quanto tempo você tem.

# lembrar
## O calendário que a evidência sustenta
| Quando | O que fazer | Em que se apoia |
|---|---|---|
| hoje | quatro casos, no papel, com correção | recuperar com retorno |
| em 2 dias | os que errou ou acertou com dúvida, misturados a outros quatro | faixa de 20% a 40% para uma semana |
| em 1 mês | os pares confundidos, com casos *novos* | faixa de 5% a 10% para um ano, e a transferência limitada |
| no próximo incidente real | escrever qual par estava em jogo antes de ler a conclusão | inferência desta aula |

Se só puder guardar uma linha, guarde a terceira. Reencontrar a *mesma* pergunta treina a resposta. Encontrar outra, com o mesmo par por trás, treina o reconhecimento.

## O que está firme e o que não está
Está firme que responder de memória, com correção, costuma superar reler em provas que vêm dias ou semanas depois; e que espaçar supera concentrar. Está bem apoiado, com efeitos variáveis, que misturar ajuda quando os assuntos se parecem e a dificuldade é escolher. Está em disputa quanto disso alcança problemas complexos e inéditos. E está quase sem teste o caso que mais interessa aqui: profissionais, no trabalho, com sistemas.

::: aberto A mistura rende por hora?
Nenhum estudo anterior de matemática intercalada havia medido o tempo gasto, segundo Rohrer e colegas [@rohrer2020, p. 22]. **Como investigar:** registrar tempo por exercício em plataforma e comparar grupos com o mesmo *tempo*, em vez do mesmo número de exercícios. **Ameaça:** fixar o tempo muda também quantos exercícios cada um faz. **O que mudaria a conclusão:** um empate por hora tornaria a mistura uma questão de preferência fora das semanas de prova.
:::

::: aberto Quando a resposta decorada atrapalha
Ramgopal e colegas viram sinais de transferência negativa em análises exploratórias [@ramgopal2026, p. 1]. Falta confirmar com hipótese declarada antes. **Como investigar:** treinar metade das pessoas com uma versão de cada caso e metade com duas versões de respostas opostas, e testar com uma terceira. **Por que importa:** quem aprendeu "timeout, então repita" precisa também do caso em que repetir é o erro.
:::

::: aberto O efeito chega a quem já trabalha?
As revisões grandes tratam de estudantes. Existe uma tese brasileira sobre a prática em treinamento de empresas, defendida na PUCRS em 2019, cujo texto está fechado; por isso não a usamos como evidência. **Como investigar:** aproveitar treinamentos obrigatórios, que já têm data e público, e sortear o formato da revisão. **Ameaça:** nesses cursos muita gente quer só terminar, a mesma condição em que Sigayret e colegas não acharam efeito [@sigayret2026, p. 6].
:::

## Como fechar o nível
Escolha os três pares em que mais hesitou. Para cada um, escreva um chamado curto, na voz de alguém que usa o sistema, sem nenhuma palavra técnica. Troque com uma colega, ou guarde para o mês que vem. Criar o caso obriga a saber o que separa os dois lados, e a pessoa que recebe treina o que nenhum resumo treina.
