# ideia
## Uma réplica guarda um trecho inicial do registro
Um banco de dados que replica por registro transforma cada mudança em uma linha numerada de um **registro de mudanças**, o *log*. O líder escreve a linha, confirma a transação e envia a linha às cópias. Cada cópia lê o registro na mesma ordem e refaz as mudanças. Se a cópia aplicou as linhas de 1 a 57 de um registro que já tem 60, o estado dela é exatamente o estado que o líder teve logo depois da linha 57.

Essa propriedade tem nome e definição. Helt e outros a chamam de consistência de prefixo monotônico: o que a cópia mostra corresponde sempre a um trecho contíguo do começo do registro, e os trechos mostrados só crescem [@helt2022]. A palavra **prefixo** quer dizer isso: um pedaço que começa no início e não tem buracos.

::: definicao Réplica assíncrona, atraso de uma escrita e idade da cópia
Numere as transações na ordem em que o líder as confirmou. A transação $i$ é confirmada no instante $c_i$ e fica visível na cópia no instante $v_i \ge c_i$, com $v_1 \le v_2 \le \dots$ porque a ordem é mantida.
- O **atraso da escrita** $i$ é $v_i - c_i$.
- A **idade da cópia** no instante $t$, escrita $A(t)$, é $t - c_m$, em que $m$ é a mais antiga transação já confirmada e ainda não visível na cópia. Se não falta nenhuma, $A(t) = 0$.
- A cópia tem **antiguidade limitada** por $L$ quando toda leitura feita nela em $t$ enxerga todas as transações confirmadas até $t - L$.
:::

**As duas primeiras medidas** parecem falar de coisas diferentes: uma acompanha a escrita, a outra olha a cópia. Elas se controlam mutuamente, e isso permite medir uma e prometer a outra.

::: lema Limitar o atraso de cada escrita é limitar a idade da cópia
Se $v_i - c_i \le L$ para toda transação, então $A(t) \le L$ em todo instante. Se existe uma transação com $v_i - c_i > L$, então há instantes em que $A(t) > L$.
:::
::: demonstracao
Primeira parte. Seja $m$ a transação mais antiga que falta no instante $t$. Como ela não está visível, $v_m > t$. Pela hipótese, $c_m \ge v_m - L > t - L$, logo $A(t) = t - c_m < L$.

Segunda parte. Tome $t$ entre $c_i + L$ e $v_i$. A transação $i$ falta na cópia, e a mais antiga que falta não é posterior a ela: $c_m \le c_i$. Então $A(t) = t - c_m \ge t - c_i > L$.
:::

**O que o limite não promete.** O lema diz que nada com mais de $L$ segundos falta. Ele não diz que a leitura traz o valor mais novo, nem que a pessoa verá a própria escrita feita há menos de $L$ segundos. Essa segunda promessa é o assunto da aula sobre ler o que acabei de gravar.

```svg alt="Registro do líder com as linhas 53 a 60 e, abaixo, a cópia com as linhas 53 a 57 aplicadas e as linhas 58, 59 e 60 tracejadas, por chegar" legenda="Cada quadrado é uma mudança e cada cor é uma conta. A cópia para sempre em um corte limpo, sem buracos. Só as contas das linhas 58 a 60 podem dar leitura antiga."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="20" y="34" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">líder: linhas 53 a 60</text><text x="20" y="134" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">cópia</text><rect x="20" y="46" width="39" height="42" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="39.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">53</text><rect x="20" y="146" width="39" height="42" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="39.5" y="173" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">53</text><rect x="65" y="46" width="39" height="42" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="84.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">54</text><rect x="65" y="146" width="39" height="42" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="84.5" y="173" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">54</text><rect x="110" y="46" width="39" height="42" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="129.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">55</text><rect x="110" y="146" width="39" height="42" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="129.5" y="173" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">55</text><rect x="155" y="46" width="39" height="42" rx="4" fill="#c084fc" stroke="none" stroke-width="2" /><text x="174.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">56</text><rect x="155" y="146" width="39" height="42" rx="4" fill="#c084fc" stroke="none" stroke-width="2" /><text x="174.5" y="173" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">56</text><rect x="200" y="46" width="39" height="42" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="219.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">57</text><rect x="200" y="146" width="39" height="42" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="219.5" y="173" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">57</text><rect x="245" y="46" width="39" height="42" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="264.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">58</text><rect x="245" y="146" width="39" height="42" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="264.5" y="173" font-size="16" fill="#fb8b8b" text-anchor="middle">58</text><rect x="290" y="46" width="39" height="42" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="309.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">59</text><rect x="290" y="146" width="39" height="42" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="309.5" y="173" font-size="16" fill="#fb8b8b" text-anchor="middle">59</text><rect x="335" y="46" width="39" height="42" rx="4" fill="#34d399" stroke="none" stroke-width="2" /><text x="354.5" y="73" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">60</text><rect x="335" y="146" width="39" height="42" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="354.5" y="173" font-size="16" fill="#fb8b8b" text-anchor="middle">60</text><path d="M242 98V206" stroke="#facc15" stroke-width="2.5"/><text x="130" y="214" font-size="15" fill="#34d399" text-anchor="middle">estado que existiu</text><text x="312" y="214" font-size="15" fill="#fb8b8b" text-anchor="middle">ainda falta</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M264 92V142"/></circle></svg>
```

## Uma cópia atrasada responde certo na maior parte das vezes
Do modelo sai uma consequência que contraria a intuição. A leitura da conta de Rui em uma cópia atrasada só é antiga se **a conta de Rui** aparece no trecho que falta. O resto do banco pode ter mudado mil vezes, e a resposta continua correta.

Por isso é preciso separar três perguntas: quanto a cópia está atrás, qual é a chance de uma leitura ser antiga, e quanto custa uma leitura antiga naquela tela. A primeira pertence à cópia. A segunda depende do encontro entre escritas e leituras na mesma chave. A terceira pertence ao negócio. Um painel que mostra só a primeira não responde às outras duas.

Há medições grandes da segunda pergunta. Lu e outros registraram por 12 dias, em agosto de 2015, todos os pedidos feitos a um em cada um milhão de objetos do grafo social do Facebook, mais de 2,7 bilhões de pedidos. Só 0,00039% das leituras de vértices e 0,00070% das leituras de arestas deram um resultado que um sistema linearizável não daria [@lu2015, p. 7-8]. **Linearizável** quer dizer que toda leitura enxerga a última escrita já confirmada, como se existisse uma cópia só. Os autores atribuem a taxa baixa a duas causas: escritas raras, uma a cada 450 operações em vértices, e pedidos que se concentram no mesmo lugar [@lu2015, p. 8].

O mesmo estudo mostra o outro lado. O tipo de aresta "curtir", muito escrito e muito lido, respondeu sozinho por cerca de 60% das anomalias de arestas [@lu2015, p. 9]. A média de um sistema inteiro esconde a chave em que o problema mora.

## De onde veio a ideia: quem escreve e quando se propaga
Gray, Helland, O'Neil e Shasha propuseram em 1996 uma forma de comparar os esquemas de cópia, com duas perguntas: a mudança chega às cópias **dentro** da transação ou **depois** dela? E quem pode escrever: um dono ou qualquer nó [@gray1996, p. 175]?

| | Um dono escreve | Qualquer nó escreve |
|---|---|---|
| Propaga dentro da transação | cópias iguais; a escrita espera por elas | cópias iguais; conflitos viram espera e impasse |
| Propaga depois | **a réplica desta aula**: um líder e cópias que chegam atrasadas | cópias divergem e alguém precisa reconciliar |

O alerta que dá nome ao artigo recai sobre a coluna da direita: com dez vezes mais nós e tráfego, o modelo prevê mil vezes mais impasses ou reconciliações [@gray1996, p. 174]. Com um dono por objeto, o conflito entre escritas é resolvido no dono, e o preço que resta é a leitura antiga. A escolha desta aula, então, já é uma troca: aceita leitura antiga para não ter escrita em conflito.

O artigo dá também um limite de capacidade que muita equipe descobre tarde. Se cada nó guarda tudo, cada nó refaz todas as escritas. Dois servidores com 1 transação de escrita por segundo cada um precisam, somados, de quatro unidades de trabalho, e não de duas [@gray1996, p. 176]. Réplica multiplica leitura; não multiplica escrita.

## O que cada autor chama de antigo
A palavra "atraso" esconde pelo menos cinco medidas, e trocar uma pela outra gera acordo falso em reunião.

| Autores | Como medem | Serve para | O que não vê |
|---|---|---|---|
| Röhm e outros, 2002 | razão entre a hora da última escrita aplicada e a da última escrita do líder, de 0 a 1 [@rohm2002, p. 3] | cada consulta pedir um mínimo de frescor | quais chaves mudaram |
| Yu e Vahdat, 2000 | três eixos: erro numérico, erro de ordem e idade [@yu2000, p. 1] | limitar "quanto" e não só "quando" | exige que a aplicação declare o peso de cada escrita |
| Bailis e outros, 2012 | chance de ler a última versão $t$ segundos depois da escrita, ou uma das últimas $k$ [@bailis2012, p. 777-780] | prever e comparar configurações | falhas, que o modelo deixou de fora |
| Helt e outros, 2022 | tempo entre a transação aparecer no líder e aparecer na cópia [@helt2022, p. 3] | provar que um método acompanha ou não o líder | o envio, que os autores supõem imediato |
| Lyerly e outros, 2025 | toda leitura vê o que foi gravado há 2 segundos ou mais [@lyerly2025, p. 189] | prometer algo a quem programa | a escrita da própria pessoa dentro dos 2 segundos |

O programa calcula várias dessas medidas para a mesma cópia, no mesmo instante. Os dados são inventados.

```python rodar
escritas = [("ana", 0.0), ("rui", 2.0), ("ana", 3.0), ("bia", 7.0), ("rui", 7.5), ("ana", 8.0)]
aplicadas = 3
agora = 10.0

falta = escritas[aplicadas:]
ultima_na_copia = escritas[aplicadas - 1][1]
ultima_no_lider = escritas[-1][1]
print("posição:", len(falta), "escritas por aplicar")
print("idade da última aplicada:", agora - ultima_na_copia, "s")
print("espera da mais antiga por aplicar:", agora - falta[0][1], "s")
print("índice de frescor:", round(ultima_na_copia / ultima_no_lider, 3))
for conta in ("ana", "rui", "bia", "leo"):
    print(conta, "versões atrás:", sum(1 for nome, hora in falta if nome == conta))
```

A cópia está 3 escritas atrás. A última que ela aplicou é de 7 segundos antes. A mais antiga que falta espera há 3 segundos: esta é a idade $A(t)$ da definição. O índice de frescor dá 0,375. E, para a conta de Leo, o atraso é zero em qualquer medida, porque ninguém mexeu nela.

A diferença entre 7 e 3 não é detalhe. Entre os segundos 3 e 7 ninguém escreveu nada, então a cópia não estava devendo coisa alguma. Medir a hora da última escrita aplicada confunde **líder quieto** com **cópia parada**, um engano que volta na parte linha por linha.

## O que se parece com réplica e pede outro raciocínio
- **Cache.** Guarda respostas, e só as que alguém pediu. A réplica recebe todas as mudanças, pedidas ou não. No cache cada item tem a própria idade, e dois itens lidos juntos podem ser de épocas diferentes. Na réplica por prefixo, tudo o que se lê em uma mesma fotografia é da mesma época.
- **Cópia de segurança.** Serve para voltar no tempo. A réplica repete o erro do líder segundos depois: se alguém apaga a tabela, a cópia apaga também. O caso do GitLab, na parte que quebra de propósito, mostra o que acontece quando as duas falham juntas.
- **Cópia em quórum.** A leitura consulta várias cópias e compara versões. É o assunto da aula de quórum e consenso.
- **Modelo de leitura.** Também atrasa, mas guarda os dados em outro formato, feito para uma tela.

Sousa, em tese defendida na Universidade Federal do Ceará, propõe um arranjo misto para bancos em nuvem: um grupo pequeno de cópias atualizado dentro da transação e um grupo de leitura atualizado depois, com uma fila por cópia. Quando chega uma consulta que toca dado com mudança pendente, a cópia aplica a fila antes de responder [@sousa2013, p. 77-79]. A tese mostra que "síncrona ou assíncrona" não é propriedade do sistema inteiro. É uma decisão por cópia e, como veremos, pode ser por transação.

# imagine
## Onde o quadro do restaurante ajuda e onde engana
O quadro acerta no essencial: ele mostra um estado que a cozinha teve de verdade, e quem o lê não recebe nenhum aviso de que ficou velho.

Ele engana em três pontos. O primeiro é o conteúdo. Quem reescreve o quadro copia só o prato de agora, e uma mudança que durou cinco minutos pode nunca aparecer. A réplica por registro aplica **todas** as mudanças, em ordem. É isso que lhe permite assumir o lugar do líder, e é isso que a faz atrasar quando as mudanças são muitas.

O segundo é o ritmo. Na história, o atraso vem de alguém demorar a passar pela entrada. Em um banco, ele nasce de três lugares: a viagem pela rede, a fila de mudanças por aplicar e a disputa com as próprias consultas que a cópia atende. A fila é a que cresce sem teto.

O terceiro é a quantidade de quadros. Com um só, a pessoa vê o passado, mas em ordem. Com dois quadros atualizados em momentos diferentes, ela pode ler o prato novo em um e o antigo no outro. Esse é o caso de Davi na parte que quebra de propósito.

# preveja
## Cinco previsões que costumam falhar
Quem projeta uma tela sobre uma réplica faz previsões, quase sempre sem perceber. Estas cinco aparecem em incidentes e em medições publicadas.

**"O atraso médio é pequeno, então está tudo bem."** O serviço de replicação da Meta entregava 99,993% das mudanças em até 2 segundos, e mesmo assim o time construiu outro sistema só para a cauda. As equipes de produto perguntavam qual era o atraso **máximo** entre regiões, e a resposta honesta ia de milissegundos a horas [@lyerly2025, p. 187-197]. Uma pessoa desenvolvedora chegou a escrever um laço que consultava o banco por até 40 minutos à espera de um dado [@lyerly2025, p. 188].

**"A chance de ler o novo sobe aos poucos."** Em 2010, Wada e outros gravaram um valor a cada 3 segundos em um serviço de nuvem, o SimpleDB, e leram 50 vezes por segundo, durante 11 dias. A chance de ler o valor novo ficou perto de 33% do instante da escrita até 450 milissegundos, e então saltou: aos 507 milissegundos já era de 98% [@wada2011, p. 135-136]. Um patamar e um degrau, sem rampa. Os autores imaginam três cópias, uma imediata e duas que seguram a mudança por meio segundo, e marcam essa explicação como conjectura [@wada2011, p. 140].

**"Quem viu o novo não volta ao antigo."** No mesmo experimento, em pares de leituras seguidas dentro dessa janela, 23,36% viram o valor novo e depois o antigo. A segunda leitura era praticamente independente da primeira [@wada2011, p. 136].

**"Mais cópias deixam a leitura mais atual."** Depende de qual conta se faz. Para uma leitura sorteada entre cópias, mais cópias pioram o instante logo após a escrita: em uma das configurações modeladas por Bailis e outros, a chance de ler o valor novo no momento da confirmação cai de 57,5% com 2 cópias para 21,1% com 10 [@bailis2012, p. 784]. Já quando a cópia está atrasada porque atende leituras demais, acrescentar cópias reduz a carga de cada uma e a deixa alcançar o líder. Foi o que o GitHub fez em 2018 para sair de uma pane [@github2018]. As duas afirmações são verdadeiras porque os atrasos têm causas diferentes.

**"Faltam dois milhões de linhas e aplicamos mil por segundo: em meia hora acabou."** A conta esquece as mudanças que continuam chegando. O GitHub publicou uma estimativa de duas horas por extrapolação em linha reta, e a recuperação das cópias seguiu outra curva, mais lenta, porque a Europa e os Estados Unidos acordaram e a escrita aumentou [@github2018]. A parte seguinte faz essa conta do jeito completo.

::: debate A leitura antiga é rara ou é comum?
Dois estudos parecem se contradizer. Lu e outros acharam uma anomalia em centenas de milhares de leituras [@lu2015]. Yang e outros mediram, em uma carga de negociação da Alibaba com metade de leituras, que cerca de 98% das leituras na cópia vinham antigas [@yang2023, p. 3763].

As perguntas são diferentes. O primeiro conta leituras de **qualquer** objeto em uma rede social, com uma escrita a cada 450 operações e caches que já protegem quem escreveu. O segundo usa uma carga em que metade dos pedidos altera dados e a leitura cai sobre o que acabou de mudar. Ler um percentual de leitura antiga sem saber a proporção de escritas e a relação entre quem escreve e quem lê não informa nada sobre o seu sistema.
:::

# rodar
## Por que o atraso não é um número fixo
O programa desta parte usou 3 segundos fixos. Em produção o atraso é a soma de dois termos que se comportam de modos opostos:
$$ v_i - c_i = \underbrace{D_i}_{\text{envio}} + \underbrace{Q_i}_{\text{fila e aplicação}} $$
O envio $D_i$ tem um piso físico e varia pouco. A fila $Q_i$ é zero quase sempre e enorme de vez em quando. Os três modelos abaixo tratam de cada regime: carga normal, pico e contas muito disputadas.

## Em carga normal, a folga decide a cauda
Suponha que as mudanças cheguem à cópia ao acaso, a uma taxa média $\lambda$, e que a cópia aplique uma de cada vez, a uma taxa média $\mu > \lambda$. Com chegadas de Poisson e tempos de aplicação exponenciais, o tempo total que uma mudança passa na cópia, espera mais aplicação, tem distribuição exponencial de parâmetro $\mu - \lambda$ [@adan2015, p. 33-34]:
$$ \Pr[Q > t] = e^{-(\mu - \lambda)\,t} $$
O percentil 99, o valor que só 1% das mudanças ultrapassa, sai de igualar o lado direito a 0,01:
$$ t_{99} = \frac{\ln 100}{\mu - \lambda} $$
O que aparece embaixo é a **folga** $\mu - \lambda$, e não a taxa $\mu$. Passar de 90% para 95% de uso corta a folga pela metade e dobra a cauda, sem que nada tenha quebrado. O programa compara a conta com uma simulação de 400 mil mudanças por linha.

```python rodar
import math
import random


def simular(uso, mu=1000.0, mudancas=400_000):
    espera, atrasos = 0.0, []
    for _ in range(mudancas):
        servico = random.expovariate(mu)
        atrasos.append(espera + servico)
        espera = max(0.0, espera + servico - random.expovariate(uso * mu))
    return sorted(atrasos)[int(0.99 * mudancas)]


random.seed(14)
for uso in (0.5, 0.8, 0.9, 0.95):
    conta = math.log(100) / (1000.0 * (1 - uso))
    print(
        f"uso {uso:.0%}: p99 pela conta {conta * 1000:5.1f} ms, simulado {simular(uso) * 1000:5.0f} ms"
    )
```

Os valores são pequenos porque a taxa escolhida é alta, mil por segundo. O formato é o que importa: a mesma equipe que vê 9 milissegundos com metade da capacidade vê dez vezes isso com 95%.

::: limite O que este modelo deixa de fora
Chegadas reais vêm em rajadas, uma mudança pode ser uma carga de um milhão de linhas, e aplicar várias em paralelo muda a conta. Todos esses fatores engordam ou encurtam a cauda. Use a fórmula para entender por que a folga manda. Para prometer um número, meça.
:::

## No pico, o atraso ainda piora depois que a carga caiu
Agora a taxa de chegada passa da capacidade durante um tempo $T$. O acaso perde importância e vale um modelo de fluido: a fila enche à diferença das taxas e esvazia à diferença das taxas.

Sejam $\lambda_1 > \mu$ a taxa no pico, $\lambda_0 < \mu$ a taxa normal e o pico de 0 a $T$. A fila máxima acontece no fim do pico:
$$ B_{\max} = (\lambda_1 - \mu)\,T $$
Depois do pico ela cai à taxa $\mu - \lambda_0$, e a cópia só fica em dia em
$$ t_{\text{fim}} = T + \frac{(\lambda_1 - \mu)\,T}{\mu - \lambda_0} $$

O atraso em **tempo** conta outra história. No instante $t$ a cópia aplicou $\mu t$ mudanças. A mudança que ela está aplicando chegou no instante $\mu t / \lambda_1$, enquanto restarem mudanças do pico. O atraso é a diferença:
$$ t - \frac{\mu t}{\lambda_1} = t\left(1 - \frac{\mu}{\lambda_1}\right) $$
Essa expressão **cresce** com $t$ e continua crescendo depois de $T$, até a última mudança do pico ser aplicada, em $t^{*} = \lambda_1 T / \mu$. Ali o atraso é máximo:
$$ t^{*} - T = T\left(\frac{\lambda_1}{\mu} - 1\right) $$

::: exemplo Uma hora de pico no Banco Alameda, com números inventados
A cópia aplica 1.000 mudanças por segundo. Das 12h às 13h chegam 1.500 por segundo. A fila máxima, às 13h, é de $500 \times 3600 = 1{,}8$ milhão de mudanças. O atraso às 13h é de 20 minutos. O gráfico de escritas volta ao normal, a equipe relaxa, e às 13h30 o atraso chega a 30 minutos, o pior do dia.
:::

```python rodar
capacidade = 1000
pico, minutos_de_pico = 1500, 60


def fila_e_atraso(normal):
    chegadas, aplicadas, minuto = [0], 0, 0
    maior_fila, maior_atraso = (0, 0), (0, 0)
    while True:
        minuto += 1
        ritmo = pico if minuto <= minutos_de_pico else normal
        chegadas.append(chegadas[-1] + ritmo * 60)
        aplicadas = min(chegadas[-1], aplicadas + capacidade * 60)
        origem = next(m for m, total in enumerate(chegadas) if total >= aplicadas)
        maior_fila = max(maior_fila, (chegadas[-1] - aplicadas, minuto))
        maior_atraso = max(maior_atraso, (minuto - origem, minuto))
        if aplicadas == chegadas[-1]:
            return maior_fila, maior_atraso, minuto


for normal in (600, 800, 900, 950):
    fila, atraso, fim = fila_e_atraso(normal)
    print(
        f"normal {normal}/s: fila {fila[0]:,} no min {fila[1]}; "
        f"atraso {atraso[0]} min no min {atraso[1]}; em dia no min {fim}"
    )
```

A tabela tem três lições. A fila máxima e o atraso máximo acontecem em momentos diferentes, então um painel que só mostra a fila anuncia melhora enquanto as telas pioram. O atraso máximo não depende da taxa normal. E o fim depende muito dela: com 600 por segundo a cópia fica em dia no minuto 135; com 950, no minuto 660, onze horas depois do começo. Passar de 80% para 95% de uso normal multiplica por quatro o tempo de recuperação.

```svg alt="Gráfico de 0 a 210 minutos: a fila sobe até o minuto 60 e cai até zero no 210; o atraso em tempo sobe até o minuto 90 e só então cai" legenda="Linha cheia, a fila. Tracejada, o atraso que a pessoa sente. Entre os minutos 60 e 90 a fila já encolhe e o atraso ainda cresce. Cada curva tem a própria escala."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M40 30V220H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="40" y="40" width="97.14285714285714" height="180" rx="0" fill="#22303f" stroke="none" stroke-width="2" /><text x="88.57142857142857" y="56" font-size="15" fill="#a9b7c6" text-anchor="middle">pico</text><path d="M40.0 220L137.1 60L380.0 220" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M40.0 220L185.7 120.8L380.0 220" fill="none" stroke="#facc15" stroke-width="4" stroke-dasharray="9 5"/><text x="146.85714285714286" y="62" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">fila</text><text x="146.85714285714286" y="192.8" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">atraso em tempo</text><text x="44" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="137.14285714285714" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">60</text><text x="185.71428571428572" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">90</text><text x="380.0" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">210</text><text x="212" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">minutos</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M40.0 220L185.7 120.8L380.0 220"/></circle></svg>
```

O padrão é conhecido em produção. Em um trecho do banco da Meta, a carga diária de inserções passava da capacidade da cópia, o atraso chegava a mais de duas horas e levava outras duas para voltar a zero [@helt2022, p. 12].

## Em contas disputadas, a média do sistema não diz nada
Falta a segunda pergunta da primeira parte: dado um atraso, qual é a chance de uma leitura ser antiga? Suponha que a conta $x$ receba escritas ao acaso, a uma taxa $w_x$, e que a cópia esteja $L$ segundos atrás. A leitura é antiga quando houve ao menos uma escrita em $x$ nos últimos $L$ segundos. Em um processo de Poisson, a chance de não haver nenhuma é $e^{-w_x L}$, então
$$ \Pr[\text{antiga}] = 1 - e^{-w_x L} $$
Para uma conta parada a chance é zero. Para uma conta com muitas escritas por segundo ela se aproxima de 1, por menor que seja $L$. A média do sistema depende de como as leituras se distribuem. Se as pessoas leem justamente o que mudou, a média sobe.

O programa supõe 100 mil contas com movimento desigual: a segunda recebe metade da primeira, a terceira um terço, e assim por diante. São 500 escritas por segundo no total e 2 segundos de atraso. Os números são inventados.

```python rodar
import math


def chances(contas=100_000, escritas=500, atraso=2.0):
    peso = [1 / (i + 1) for i in range(contas)]
    soma = sum(peso)
    peso = [p / soma for p in peso]
    antiga = [1 - math.exp(-escritas * p * atraso) for p in peso]
    por_igual = sum(antiga) / contas
    pelo_movimento = sum(a * p for a, p in zip(antiga, peso))
    return antiga[0], antiga[999], por_igual, pelo_movimento


primeira, milesima, por_igual, pelo_movimento = chances()
print(f"conta mais movimentada: {primeira:.1%}")
print(f"conta de posição 1.000: {milesima:.2%}")
print(f"leitura de conta sorteada por igual: {por_igual:.2%}")
print(f"leitura que segue o movimento: {pelo_movimento:.1%}")
```

O mesmo atraso e o mesmo banco dão 0,62% ou 46,1%, conforme quem lê. A primeira conta serve para uma auditoria que percorre todas as contas. A segunda se parece com um aplicativo, em que a pessoa abre a conta porque algo aconteceu nela. É a explicação, em miniatura, da distância entre os dois estudos da parte anterior.

::: experimento Meça o seu caso em uma tarde
1. Escolha uma tela e registre, por uma hora, a chave e o instante de cada leitura e de cada escrita. Chave embaralhada, sem dado pessoal.
2. Para um atraso $L$ de 0,1, 1 e 10 segundos, conte as leituras em que houve escrita da mesma chave nos $L$ segundos anteriores.
3. Separe as leituras em que a escrita foi da própria pessoa. Elas são as que geram reclamação.
O resultado é uma curva de leituras antigas por atraso, e ela diz qual limite vale a pena comprar. Ameaça à validade: uma hora de terça-feira não representa o dia do pagamento.
:::

## Quem lê o dado velho pode ser quem leva a culpa
O programa mostrou que tudo depende de quem lê. Isso tem uma consequência humana: as leituras antigas não se espalham por igual, e caem sobre quem **acabou** de fazer alguma coisa. A companhia de água, as pessoas e os números desta cena são fictícios.

Osvaldo chega às 10h31 para cortar a água de uma casa. O tablet diz: "conta em aberto". Nilce mostra no celular o comprovante das 10h12. Ele confere de novo, e a tela repete a resposta, com uma linha embaixo: "consultado às 10h31". No formulário, a opção mais próxima do que está acontecendo é "cliente alega ter pago". Ele marca, pede desculpa e corta. A palavra "alega" fica na ficha dela.

O tablet lê de uma cópia, que naquela manhã estava 25 minutos atrás do líder. Tudo o que ele sabia era o mundo das 10h06. A hora na tela era a da **pergunta**, e ninguém ali tinha como saber que não era a do **dado**.

### 0,02% no painel, 4% na porta
Tainá cuida dos bancos e tinha um painel tranquilo: 1,9 milhão de leituras por dia nas cópias, 380 antigas, 0,02%. Só que o aviso de corte faz as pessoas pagarem. De 480 visitas diárias, 96 são de quem pagou nas duas horas anteriores. Com 25 minutos de atraso, $96 \times 25/120 = 20$ dessas casas aparecem como devedoras. São 4% das visitas, no lugar em que o erro seca a torneira de uma família.

Todos tinham um motivo. Gervásio, da cobrança, escreveu a regra "vale o sistema" porque um em cada nove comprovantes mostrados na porta era falso. Tainá mantinha a regra "nenhuma tela nova lê do líder", porque ele passa o dia a 82% de uso. Osvaldo já tinha sido advertido por deixar um corte para depois. E Nilce tinha pago.

### Foi obediência ao computador?
Parece um caso de confiança cega na máquina. Saar Alon-Barkat e Madalina Busuioc testaram essa ideia em três experimentos na Holanda, o último com 1.345 servidores públicos. Cada pessoa recebia uma nota, dada por um algoritmo ou por especialistas, que contrariava outra informação à vista. A grande maioria **contrariou a nota**, e a do algoritmo não foi mais seguida que a humana [@alonbarkat2022, p. 7 e 11 do PDF].

O segundo experimento traz um alerta diferente: o conselho pesou mais quando combinava com um estereótipo sobre a pessoa avaliada. O terceiro, feito logo depois de um escândalo com famílias acusadas de fraude, não repetiu isso [@alonbarkat2022, p. 1 e 11 do PDF]. São decisões de questionário, sobre renovar ou não o contrato de um professor inventado, sem chefe nem meta.

A diferença ajuda a ler a cena. Osvaldo **não acreditou** na tela. Ele não tinha botão, nem autorização, para agir conforme o que via. Treiná-lo para "questionar o sistema" cobraria dele uma coragem que a regra pune. E a pesquisa deixa uma pergunta para Gervásio medir: em quais bairros o comprovante é aceito com um sorriso, e em quais vira "alega"?

### O conserto técnico resolve 20 de 36
Tainá propôs uma exceção: a consulta da porta lê do líder. São 480 leituras por dia, que não mudam os 82%. A regra contra telas novas tinha sido escrita para milhões delas.

Só que as equipes recebem 36 comprovantes por dia. A leitura no líder acerta 20. Outros 12 são de pagamentos que o banco ainda não informou, e nesses o líder também está atrasado: ele é uma cópia do que aconteceu no banco. Quatro são falsos.

Por isso entrou uma segunda parte. Com comprovante, o corte espera 24 horas. Isso custa quatro novas visitas por dia, R\$ 152. Cortar as 32 casas que pagaram custava R\$ 2.432 por dia, entre a visita e a religação, sem contar o dia sem água. Gervásio aceitou com uma condição justa: rever em 60 dias, porque a história da espera vai correr, e os comprovantes falsos podem aumentar.

A tela mudou em duas linhas. "Dados até 10h06" tomou o lugar de "consultado às 10h31". E "cliente alega" virou "comprovante das 10h12, posterior aos dados do sistema". Tainá pediu ainda que alguém relesse as fichas antigas e ligasse para as famílias. Foi a parte mais cara, em horas e em constrangimento.

::: exercicio A tela e a frase
Em uma academia, a catraca nega a entrada: "mensalidade em aberto". A aluna diz que pagou há dez minutos. A catraca lê de uma cópia, que hoje está 15 minutos atrás. Escreva o texto da tela e o que a pessoa da recepção diz, em até quatro frases.
:::
::: solucao
Uma versão. Tela: "Não encontrei o pagamento de dezembro. Meus dados vão até 18h05." Recepção: "O sistema está uns 15 minutos atrasado, então o seu pagamento pode não ter chegado aqui. Pode entrar; eu confiro às 19h. Se ele não aparecer, mando mensagem, e a gente vê juntas."

**Correção, de 0 a 5.** A tela diz até quando vão os dados, e não a hora da consulta (2). A fala põe a dúvida no sistema, e não na pessoa (1). Quem está na recepção tem autorização para agir (1). Diz o que acontece se o pagamento não aparecer, sem ameaça (1). "O sistema diz que a senhora não pagou" zera a questão, mesmo dito com gentileza.
:::

**Um degrau acima.** Uma principal acrescenta duas colunas ao inventário de telas: quem sofre se o dado estiver velho, e se essa pessoa tem como contestar. Uma diretora procura a própria assinatura na cena. A meta que ela aprovou conta cortes por dia, e a religação sai do orçamento de outra área. Osvaldo cumpriu a meta às 10h35. O erro dela só apareceria na planilha do vizinho.

# linhas
## O caminho de uma mudança tem quatro paradas
No programa, `hora + atraso <= agora` resume em uma soma um caminho com várias etapas. No PostgreSQL, a mudança percorre estas: o líder grava a linha no próprio disco; a cópia recebe e escreve a linha no sistema operacional; a cópia força a linha para o disco; a cópia **aplica** a linha, e só então uma consulta a enxerga. A documentação dá um nome e uma medida a cada trecho [@pgmedida].

```svg alt="Linha com quatro paradas, líder, escreveu, gravou e aplicou, e três medidas que começam no líder e terminam em cada uma das outras paradas" legenda="As três medidas saem do mesmo ponto e param em lugares diferentes. Só a última fala de leitura antiga."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><path d="M50 62H350" stroke="#a9b7c6" stroke-width="3"/><circle cx="50" cy="62" r="13" fill="#6aaeff"/><text x="50" y="34" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">líder</text><circle cx="150" cy="62" r="13" fill="#a9b7c6"/><text x="150" y="34" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">escreveu</text><circle cx="250" cy="62" r="13" fill="#34d399"/><text x="250" y="34" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">gravou</text><circle cx="350" cy="62" r="13" fill="#facc15"/><text x="350" y="34" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">aplicou</text><path d="M50 99V113M50 106H150M150 99V113" stroke="#a9b7c6" stroke-width="3" fill="none"/><text x="56" y="126" font-size="15" fill="#a9b7c6" text-anchor="start">write_lag: rede</text><path d="M50 143V157M50 150H250M250 143V157" stroke="#34d399" stroke-width="3" fill="none"/><text x="56" y="170" font-size="15" fill="#34d399" text-anchor="start">flush_lag: a mudança não se perde</text><path d="M50 187V201M50 194H350M350 187V201" stroke="#facc15" stroke-width="3" fill="none"/><text x="56" y="214" font-size="15" fill="#facc15" text-anchor="start">replay_lag: a consulta já vê</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M50 62H350"/></circle></svg>
```

| Coluna em `pg_stat_replication` | Vai da gravação no líder até o aviso de que a cópia... | Pergunta que responde |
|---|---|---|
| `write_lag` | escreveu, sem forçar o disco | a rede está lenta? |
| `flush_lag` | gravou no disco | se o líder sumir agora, a cópia tem esta mudança? |
| `replay_lag` | aplicou | uma consulta na cópia já vê esta mudança? |

Separar as paradas muda o diagnóstico. Se `write_lag` é baixo e `replay_lag` cresce, a rede está bem e a cópia não consegue aplicar. A própria documentação sugere essa leitura: diferença grande entre o que foi recebido e o que foi aplicado indica que as mudanças chegam mais depressa do que são refeitas [@pgreplica].

## Esperar pela cópia pode não acabar com a leitura antiga
O caminho em quatro paradas explica um engano caro. A equipe liga a **replicação síncrona** e conclui que a cópia agora está sempre atual. No PostgreSQL, a espera tem níveis, e o nível padrão da replicação síncrona espera a mudança chegar ao disco da cópia, não às consultas [@pgreplica].

| `synchronous_commit` | A confirmação espera | Protege contra perda | A cópia já mostra a mudança |
|---|---|---|---|
| `local` | o disco do líder | não | não |
| `remote_write` | a cópia escrever, sem forçar o disco | em parte | não |
| `on` | o disco da cópia | sim | **não necessariamente** |
| `remote_apply` | a cópia aplicar | sim | sim, nas cópias síncronas |

Durabilidade e visibilidade são compras separadas. O nível `on` paga ao menos uma ida e volta de rede por escrita [@pgreplica] e ainda admite que a leitura seguinte, na cópia, venha antiga. O nível `remote_apply` resolve a leitura, só nas cópias que participam da espera, e coloca no caminho de cada escrita o termo que mais varia: a fila de aplicação.

O nível pode ser escolhido por transação [@pgreplica]. Uma transferência grande pode esperar a cópia, e o registro de um clique, não.

Um caso-limite merece nota. Se o líder cair enquanto uma transação espera a cópia, ao voltar ele a marca como confirmada, sem certeza de que a cópia a recebeu [@pgreplica]. "Síncrona" descreve o que acontece antes de a pessoa receber o sucesso. Não descreve o que existe em cada disco no meio de uma pane.

## Por que uma cópia fica para trás mesmo com a mesma máquina
Uma cópia faz menos trabalho que o líder: não interpreta o comando nem escolhe o plano de execução. Parece que ela sempre acompanha. Mas o líder executa muitas transações **ao mesmo tempo**, e a cópia precisa chegar ao mesmo resultado na mesma ordem. Se a forma de garantir a ordem tirar o paralelismo, a cópia perde.

Cecchet, Candea e Ailamaki relataram isso em 2008, a partir de instalações em clientes: horas de parada na troca de líder, porque o líder processava em paralelo e a cópia aplicava em série o que faltava. A saída usual era frear o líder [@cecchet2008, p. 3]. Helt e outros transformaram o relato em teorema.

Considere uma transação que insere um comentário e soma 1 ao contador do vídeo. No líder, cada inserção corre livre, e só a soma no contador espera a vez. Na cópia, um método comum compara transações inteiras: se duas mexem em uma mesma linha, aplica uma **depois** da outra, inclusive a parte que não tinha conflito.

```svg alt="Três linhas do tempo: no líder as inserções correm juntas e as somas em fila; na cópia por transação tudo corre em fila; na cópia por linha as inserções se sobrepõem e só as somas esperam" legenda="Cada cor é uma transação e o amarelo é a linha disputada. Por transação, a cópia põe em fila também o que não tinha conflito, e a sobra se acumula."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="14" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">líder</text><rect x="14" y="34" width="60" height="16" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><rect x="74" y="34" width="30" height="16" rx="3" fill="#facc15" stroke="#6aaeff" stroke-width="2" /><rect x="14" y="54" width="60" height="16" rx="3" fill="#34d399" stroke="none" stroke-width="2" /><rect x="104" y="54" width="30" height="16" rx="3" fill="#facc15" stroke="#34d399" stroke-width="2" /><rect x="14" y="74" width="60" height="16" rx="3" fill="#c084fc" stroke="none" stroke-width="2" /><rect x="134" y="74" width="30" height="16" rx="3" fill="#facc15" stroke="#c084fc" stroke-width="2" /><text x="14" y="122" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">cópia, por transação</text><rect x="74" y="132" width="42" height="18" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><rect x="116" y="132" width="21" height="18" rx="3" fill="#facc15" stroke="#6aaeff" stroke-width="2" /><rect x="140" y="132" width="42" height="18" rx="3" fill="#34d399" stroke="none" stroke-width="2" /><rect x="182" y="132" width="21" height="18" rx="3" fill="#facc15" stroke="#34d399" stroke-width="2" /><rect x="206" y="132" width="42" height="18" rx="3" fill="#c084fc" stroke="none" stroke-width="2" /><rect x="248" y="132" width="21" height="18" rx="3" fill="#facc15" stroke="#c084fc" stroke-width="2" /><text x="14" y="180" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">cópia, por linha</text><rect x="104" y="190" width="21" height="16" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><rect x="125" y="190" width="21" height="16" rx="3" fill="#facc15" stroke="#6aaeff" stroke-width="2" /><rect x="134" y="210" width="21" height="16" rx="3" fill="#34d399" stroke="none" stroke-width="2" /><rect x="155" y="210" width="21" height="16" rx="3" fill="#facc15" stroke="#34d399" stroke-width="2" /><rect x="164" y="230" width="21" height="16" rx="3" fill="#c084fc" stroke="none" stroke-width="2" /><rect x="185" y="230" width="21" height="16" rx="3" fill="#facc15" stroke="#c084fc" stroke-width="2" /><rect x="214" y="40" width="20" height="14" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="240" y="52" font-size="15" fill="#e6edf3" text-anchor="start">inserir comentário</text><rect x="214" y="64" width="20" height="14" rx="3" fill="#facc15" stroke="none" stroke-width="2" /><text x="240" y="76" font-size="15" fill="#e6edf3" text-anchor="start">somar no contador</text><path d="M14 262H386" stroke="#a9b7c6" stroke-width="2"/><path d="M388 262l-9-5v10z" fill="#a9b7c6"/><text x="200" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle">tempo</text><path d="M272 128V156" stroke="#fb8b8b" stroke-width="3"/><text x="282" y="147" font-size="15" fill="#fb8b8b" text-anchor="start">fica para trás</text></svg>
```

::: teorema Aplicar por transação não limita o atraso
Adaptado de Helt e outros [@helt2022, p. 4]. No líder, cada operação leva $e$, e a cada $e$ uma nova transação confirma. Cada transação faz $n$ escritas, das quais $n-1$ em linhas próprias e a última em uma linha comum a todas. Na cópia, cada operação leva $d \le e$, cada transação é aplicada por um só trabalhador e transações com alguma linha em comum são aplicadas uma depois da outra. Se $n\,d > e$, para qualquer $L$ existe uma transação com atraso maior que $L$.
:::
::: demonstracao
Conte as transações a partir de $i = 0$. No líder, a transação $i$ confirma em $c_i = c_0 + i\,e$. Todas compartilham uma linha, então a cópia as aplica em série e cada uma ocupa $n\,d$. A transação $i$ termina na cópia no mínimo $n\,d$ depois da anterior:
$$ v_i \ge v_{i-1} + n\,d $$
A primeira só começa depois de confirmada, logo $v_0 \ge c_0 + n\,d$. Repetindo a desigualdade, $v_i \ge c_0 + (i+1)\,n\,d$. O atraso é
$$ v_i - c_i \ge (i+1)\,n\,d - i\,e = i\,(n\,d - e) + n\,d $$
Como $n\,d - e > 0$, o lado direito cresce sem teto com $i$. Dado $L$, qualquer $i > L / (n\,d - e)$ serve.
:::

**A condição é modesta.** Com a cópia duas vezes mais rápida por operação, três escritas por transação já violam o limite. O que importa não é a velocidade de cada operação, e sim quantas o líder consegue sobrepor e a cópia não.

O caminho de saída é aplicar **por linha**: só escritas na mesma linha respeitam ordem entre si.

::: teorema Aplicar por linha limita o atraso, se houver trabalhador livre
Suponha que o líder segure a trava de uma linha por pelo menos $e$ em cada escrita e só a solte ao confirmar, que a cópia aplique uma escrita em $d \le e$, que haja sempre um trabalhador livre e que as mudanças cheguem à cópia em até $D$ após a confirmação, sempre com o mesmo tempo de envio. Então toda escrita é aplicada em até $D + d$ depois de confirmada.
:::
::: demonstracao
Por indução nas escritas de uma mesma linha. A primeira chega em $c_1 + D$, encontra um trabalhador livre e termina em $c_1 + D + d$. Suponha que a escrita $k$ terminou até $c_k + D + d$. A escrita $k+1$ da mesma linha só conseguiu a trava no líder depois de $c_k$ e a segurou por ao menos $e$, logo $c_{k+1} \ge c_k + e \ge c_k + d$. Ela chega à cópia em $c_{k+1} + D$, instante em que a anterior já terminou, pois $c_k + D + d \le c_{k+1} + D$. Começa ao chegar e termina em $c_{k+1} + D + d$. Escritas em linhas diferentes não se esperam.
:::

**Esta segunda demonstração** é da aula e usa hipóteses generosas. O artigo prova algo mais geral: nenhum método correto pode impor menos restrições que a ordem por linha, então o paralelismo do líder está sempre ao alcance da cópia [@helt2022, p. 6]. O programa simula os dois métodos com $n = 8$ e $d = e/2$.

```python rodar
def atraso(transacoes, n, e, d, por_linha):
    fim_copia, fim_quente = 0.0, 0.0
    for i in range(transacoes):
        no_lider = (n + i) * e
        if por_linha:
            fim_quente = max(fim_quente, no_lider) + d
            fim_copia = max(no_lider + d, fim_quente)
        else:
            fim_copia = max(fim_copia, no_lider) + n * d
        ultimo = fim_copia - no_lider
    return ultimo


for total in (100, 1_000, 10_000):
    t = atraso(total, n=8, e=1.0, d=0.5, por_linha=False)
    l = atraso(total, n=8, e=1.0, d=0.5, por_linha=True)
    print(f"{total:6} transações: por transação {t:8.1f}, por linha {l:.1f}")
```

Com aplicação por transação o atraso cresce 3 unidades a cada transação, exatamente $n\,d - e = 8 \times 0{,}5 - 1$. Com aplicação por linha ele fica em meia unidade para sempre.

Aplicar por linha cria um problema novo: no meio do caminho a cópia pode ter o contador somado e o comentário ainda ausente, um estado que o líder nunca teve. Por isso o método separa **aplicar** de **mostrar**. As consultas leem uma fotografia fechada em um ponto do registro, e uma fotografia nova só é publicada quando todas as linhas até o ponto seguinte foram aplicadas [@helt2022, p. 6-7]. A visibilidade anda em degraus, e o tamanho do degrau entra no atraso. Nos testes dos autores, com fotografias a cada 10 milissegundos, a mediana do atraso foi de 87 milissegundos sem leitores e de 160 com 16 clientes lendo sem parar, com máximo abaixo de 300 [@helt2022, p. 9].

## Leituras longas e aplicação disputam a mesma cópia
Uma consulta de relatório na cópia precisa que certas versões antigas das linhas continuem lá. O registro que chega do líder pode mandar apagá-las. No líder, quem limpa espera; na cópia não há escolha, porque a limpeza já aconteceu. Sobram duas saídas: adiar a aplicação, e o atraso cresce para todos, ou cancelar a consulta. O PostgreSQL deixa a equipe dizer quanto tempo tolera, com `max_standby_streaming_delay` [@pgstandby].

A consequência de projeto é direta. A mesma cópia não serve bem ao painel que precisa de dado fresco e ao relatório de quarenta minutos. A documentação recomenda espera curta na cópia que existe para assumir o lugar do líder, e espera longa, até infinita, na que existe para consultas demoradas [@pgstandby]. São duas cópias com contratos diferentes.

## Quem paga a espera: a escrita, a leitura ou ninguém
Toda forma de esconder o atraso move uma espera de lugar. Yang e outros nomeiam duas. Na **espera na confirmação**, a escrita só termina quando as cópias aplicaram. Na **espera na leitura**, a cópia pergunta ao líder em que ponto ele está e segura a resposta até chegar lá [@yang2023, p. 3755].

Uma conta mostra a diferença. Suponha $N$ cópias com atrasos independentes e exponenciais de média $m$. Esperar **todas** custa, em média, o maior dos $N$ atrasos:
$$ E[\max] = m\left(1 + \tfrac{1}{2} + \dots + \tfrac{1}{N}\right) $$
Esperar **a primeira** custa o menor, $m/N$. Com três cópias e média de 10 milissegundos, são 18,3 contra 3,3. Com dez cópias, 29,3 contra 1. Esperar a primeira protege contra perda se o líder sumir, e nada diz sobre a leitura nas outras nove. Esta conta é da aula, e a dedução está no exercício 5.

Na espera na leitura quem paga é só quem lê, e só quando a cópia está de fato atrás. Em compensação, cada leitura faz uma pergunta ao líder. Yang e outros mediram o efeito: com esse desenho, passar de 1 para 8 cópias aumentou a vazão em apenas 21,05%, porque as perguntas afogavam o líder [@yang2023, p. 3764]. A proposta deles tem duas ideias que servem além do produto. Uma resposta do líder vale para todas as leituras que chegaram à cópia **antes** de a pergunta sair. E a cópia só precisa esperar se a mudança que falta for na tabela ou na página que a consulta toca [@yang2023, p. 3757-3758]. É a distinção entre atraso da cópia e atraso da chave, posta para trabalhar.

Há também quem organize as cópias em fila. Na **replicação em cadeia**, de van Renesse e Schneider, a escrita entra pela primeira, passa de uma em uma, e a última responde tanto a escritas quanto a leituras. Como tudo o que a última conhece já passou por todas, a leitura é sempre atual [@renesse2004, p. 93]. O preço é que só uma máquina responde às leituras de cada objeto, e a escrita percorre a cadeia inteira. O ganho de escala vem de distribuir objetos diferentes por cadeias diferentes.

## Medir o atraso sem ser enganado pelo silêncio
A forma intuitiva de medir é perguntar à cópia a hora da última transação aplicada e subtrair de agora. No PostgreSQL essa hora vem de `pg_last_xact_replay_timestamp()`, e ela é o instante em que a transação foi confirmada **no líder** [@pgfuncoes]. Se ninguém grava nada de madrugada, a diferença cresce sozinha, e o alarme toca com a cópia perfeita. A parte da definição já mostrou isso com 7 segundos contra 3.

A correção é o **pulso**: o líder grava uma linha com a hora em intervalos fixos, haja movimento ou não. A Meta grava um a cada 500 milissegundos no próprio fluxo de replicação [@lyerly2025, p. 189].

::: teorema O que o pulso garante
O líder grava um pulso com a própria hora a cada $h$ segundos, na mesma sequência das transações, e o relógio dele não anda para trás. A cópia aplica em ordem. Se o último pulso visível na cópia traz a hora $s$, e o relógio de quem lê difere do relógio do líder em no máximo $\varepsilon$, então a idade da cópia no instante $t$ é no máximo $(t - s) + \varepsilon$. Se cada mudança leva no máximo $D$ para ficar visível, o valor medido nunca passa de $D + h + \varepsilon$.
:::
::: demonstracao
A cópia aplicou o pulso gravado em $s$ e aplica em ordem, então aplicou tudo o que foi confirmado antes de $s$. A transação mais antiga que falta tem $c_m \ge s$ no relógio do líder. A idade real é $t' - c_m \le t' - s$, em que $t'$ é o instante atual no relógio do líder. Como $t' \le t + \varepsilon$, a idade é no máximo $t - s + \varepsilon$.

Para a segunda parte, no instante $t'$ todos os pulsos gravados até $t' - D$ estão visíveis. O mais recente deles foi gravado depois de $t' - D - h$. Logo $s > t' - D - h$, e o valor medido $t - s$ é menor que $D + h + (t - t') \le D + h + \varepsilon$.
:::

**A primeira metade** garante que o pulso nunca esconde atraso. A segunda diz quanto ele pode exagerar: um pulso por segundo não serve para vigiar um limite de meio segundo. O exemplo tem uma cópia em dia e outra parada, em um banco sem pagamentos há cinco minutos.

```sql rodar
create table registro (segundo double, tipo varchar);
insert into registro values (0, 'pagamento');
insert into registro select i * 0.5, 'pulso' from range(1, 601) t(i);

create table copia (nome varchar, aplicou_ate double);
insert into copia values ('A, em dia', 299.6), ('B, parada', 0.2);

select nome,
       300 - max(segundo) filter (where tipo = 'pagamento') as pelo_ultimo_pagamento,
       300 - max(segundo) as pelo_pulso
from copia join registro on segundo <= aplicou_ate
group by nome order by nome;
```

Pelo último pagamento, as duas cópias parecem iguais, com 300 segundos. Pelo pulso, uma está a meio segundo e a outra a cinco minutos.

Um último cuidado de leitura: `replay_lag` descreve as mudanças **recentes**, e a documentação avisa que ele não prevê quanto falta para a cópia alcançar o líder [@pgmedida]. Para prever, use a conta do pico, com a taxa que ainda está chegando.

# quebre
## Davi é um caso de uma classe maior
Cada réplica do exemplo respondeu com um prefixo válido. O erro nasceu da composição: duas leituras corretas, em cópias diferentes, formaram uma história impossível. A consistência de prefixo vale **dentro** de uma cópia. Entre cópias ela exige que a sessão carregue algo ou fique presa a uma delas, e Helt e outros deixam esse ponto fora do alcance do método que propõem [@helt2022, p. 3]. A aula sobre ler o que acabei de gravar trata disso a fundo. Aqui interessam as falhas em que o sistema inteiro cai.

## GitLab, 2017: a cópia que parou de acompanhar
Em 31 de janeiro de 2017 o GitLab.com tinha um líder e uma cópia, usada só para assumir em caso de falha. Um aumento de carga fez a cópia atrasar. O líder apagou trechos do registro que a cópia ainda não tinha recebido, e a replicação parou de vez. A saída era reconstruir a cópia. Durante a operação, já perto da meia-noite, uma pessoa da equipe apagou o diretório de dados do servidor errado: o líder [@gitlab2017].

As cópias de segurança não ajudaram. A rotina diária falhava em silêncio por diferença de versão da ferramenta, e os avisos de erro por correio eram rejeitados. O serviço voltou depois de cerca de 18 horas, a partir de uma fotografia do disco tirada seis horas antes para outro fim. O relatório estima ao menos 5.000 projetos, 5.000 comentários e 700 contas perdidos [@gitlab2017].

É tentador guardar só a parte do comando errado. A sequência técnica ensina mais:
1. O atraso tem um **ponto sem volta**. Enquanto o líder guarda o trecho que falta, a cópia alcança. Quando ele apaga, a cópia deixa de existir como cópia.
2. A folga entre atraso e ponto sem volta é uma medida que se pode vigiar. O relatório não menciona alarme sobre ela.
3. O conserto de uma cópia é uma operação de risco feita sob pressão, no pior momento.

O PostgreSQL tem uma trava para o primeiro ponto, os *replication slots*: o líder não apaga o que a cópia ainda não recebeu. A documentação avisa do preço: uma cópia desligada faz o líder guardar registro até encher o disco, e por isso existe um teto configurável [@pgreplica]. A escolha é entre perder a cópia e arriscar o líder. Não há terceira opção, e convém decidir antes.

## GitHub, 2018: 43 segundos de rede, 24 horas de conserto
Em 21 de outubro de 2018, uma manutenção cortou por 43 segundos a ligação entre dois pontos da rede do GitHub na costa leste. Um sistema automático elegeu líderes novos na costa oeste. Os líderes antigos tinham alguns segundos de escritas que não haviam chegado ao outro lado, e os novos passaram a receber escritas próprias. Nenhum dos dois lados continha o outro [@github2018].

A partir daí o atraso governou a recuperação. O serviço ficou degradado por 24 horas e 11 minutos. Depois de os líderes voltarem à costa leste, dezenas de cópias estavam horas atrás, e cada pedido tinha boa chance de cair em uma delas. Com a chegada do horário de pico, o atraso passou a aumentar. O que resolveu foi acrescentar cópias para dividir as leituras e deixar cada máquina com fôlego para aplicar [@github2018].

Um dos grupos mais movimentados tinha 954 escritas que não chegaram ao outro lado [@github2018]. O número dá escala ao risco: a perda na troca de líder é, em média, a taxa de escrita vezes o atraso naquele instante. A documentação do PostgreSQL diz o mesmo em palavras: a quantidade perdida é proporcional ao atraso no momento da troca [@pgreplica].

## O roteador que derruba o líder
A decisão registrada nesta aula manda a leitura ao líder quando a cópia está atrás. Em um dia normal, é a escolha certa. Em um dia ruim, ela liga dois problemas em um só. A cópia atrasa porque está sobrecarregada. O roteador a retira. As restantes recebem mais leituras e atrasam também. No fim, o líder recebe tudo, justamente quando está mais ocupado.

O programa faz essa conta com números inventados: cada máquina suporta 1.000 unidades de trabalho por segundo, aplicar as escritas custa 400 em **cada** máquina e há 2.200 de leitura para repartir.

```python rodar
CAPACIDADE, ESCRITA, LEITURA = 1000, 400, 2200


def rodada(copias, teto_de_retirada):
    ativas = copias
    for passo in range(1, 5):
        por_copia = LEITURA / ativas + ESCRITA if ativas else 0
        no_lider = ESCRITA + (0 if ativas else LEITURA)
        print(
            f"  passo {passo}: cópias ativas {ativas}, a {por_copia / CAPACIDADE:.0%}, "
            f"líder a {no_lider / CAPACIDADE:.0%}"
        )
        if ativas == 0 or por_copia <= CAPACIDADE:
            return
        ativas = max(ativas - 1, copias - teto_de_retirada)


print("4 cópias:")
rodada(4, 4)
print("3 cópias, retira toda cópia atrasada:")
rodada(3, 3)
```

Com quatro cópias, cada uma trabalha a 95%, e ninguém nota nada. A perda de uma única máquina leva as outras a 113%, e a regra "retire toda cópia atrasada" transforma a falta de uma em falta de todas. O líder acaba com 260% da capacidade.

```svg alt="Barras de uso: 95% com quatro cópias, 113% com três, 150% com duas, 260% com uma e 260% no líder sozinho, com um traço marcando 100%" legenda="De cima para baixo, o uso de cada máquina depois de cada retirada. O traço é a capacidade. A regra que protege da leitura antiga leva ao último degrau."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="120" y="46" font-size="15" fill="#e6edf3" text-anchor="end">4 cópias</text><rect x="128" y="28" width="91.19999999999999" height="26" rx="3" fill="#34d399" stroke="none" stroke-width="2" /><text x="136" y="47" font-size="16" fill="#14181d" text-anchor="start" font-weight="700">95%</text><path class="move" d="M20 50v16l-5-6m5 6l5-6" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="120" y="86" font-size="15" fill="#e6edf3" text-anchor="end">3 cópias</text><rect x="128" y="68" width="108.47999999999999" height="26" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2" /><text x="136" y="87" font-size="16" fill="#14181d" text-anchor="start" font-weight="700">113%</text><path class="move" d="M20 90v16l-5-6m5 6l5-6" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="120" y="126" font-size="15" fill="#e6edf3" text-anchor="end">2 cópias</text><rect x="128" y="108" width="144.0" height="26" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2" /><text x="136" y="127" font-size="16" fill="#14181d" text-anchor="start" font-weight="700">150%</text><path class="move" d="M20 130v16l-5-6m5 6l5-6" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="120" y="166" font-size="15" fill="#e6edf3" text-anchor="end">1 cópia</text><rect x="128" y="148" width="249.60000000000002" height="26" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2" /><text x="136" y="167" font-size="16" fill="#14181d" text-anchor="start" font-weight="700">260%</text><path class="move" d="M20 170v16l-5-6m5 6l5-6" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="120" y="206" font-size="15" fill="#e6edf3" text-anchor="end">só o líder</text><rect x="128" y="188" width="249.60000000000002" height="26" rx="3" fill="#facc15" stroke="none" stroke-width="2" /><text x="136" y="207" font-size="16" fill="#14181d" text-anchor="start" font-weight="700">260%</text><path d="M224 16V228" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="6 5"/><text x="224" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">capacidade de uma máquina</text></svg>
```

A armadilha é que o sistema tinha capacidade para operar um pouco pior, com leituras um pouco mais antigas, e a regra não permitia. Os autores do Skybridge descrevem a defesa que usam: um limite para as leituras desviadas. Acima dele, o cache responde com o que tem e dispara um alarme. Quem não pode aceitar dado antigo pede o modo contrário, em que a leitura falha em vez de mentir [@lyerly2025, p. 196]. O mesmo artigo relata um estado do qual o serviço não saía sem intervenção: consultas mais caras tiravam recursos da replicação, o que gerava mais consultas caras. A correção foi dar prioridade à replicação dentro da máquina [@lyerly2025, p. 197].

Para o Banco Alameda, isso acrescenta duas regras à decisão: nunca retirar mais que uma fração fixa das cópias, e reservar no líder uma cota para o desvio. A autorização de pagamento usa a cota. O extrato espera ou mostra a hora do dado.

## O que é frágil nos estudos citados
- **Bailis e outros (2012).** O modelo supõe tempos independentes entre cópias e deixa falhas de fora, e as distribuições de produção foram ajustadas a partir de resumos, não de dados brutos [@bailis2012, p. 783-785]. A validação foi feita em três máquinas. A ordem de grandeza ajuda; a segunda casa decimal, não.
- **Wada e outros (2011).** Os próprios autores perguntam se alguém pode confiar no resultado e respondem que o fornecedor pode mudar tudo sem aviso [@wada2011, p. 141]. Eles não viram leitura antiga no Amazon S3, cuja documentação, na época, só prometia consistência eventual para sobrescritas [@wada2011, p. 137]. Hoje a documentação promete leitura forte após a escrita [@s3docs]. Medição em nuvem tem data de validade.
- **Lu e outros (2015).** As taxas são um limite inferior: na dúvida sobre relógios, o método deixa de acusar [@lu2015, p. 9]. A empresa estudou a si mesma, e a carga é de rede social.
- **Yang e outros (2023), Verbitski e outros (2017).** Quem mede é quem vende. Os concorrentes aparecem sem nome no primeiro. No segundo, o atraso da cópia do Aurora sobe de 2,62 para 5,38 milissegundos entre 1.000 e 10.000 escritas por segundo, enquanto o do MySQL chega a 300 segundos [@verbitski2017, p. 1048]. A comparação é real e também escolhe um adversário que aplicava mudanças em série.
- **Helt e outros (2022).** O teorema vale para um líder que usa travas em duas fases, e os autores avisam que a prova de que o desenho acompanha o líder não se estende a nenhuma implementação específica [@helt2022, p. 6].

A direção dos resultados resiste a essas críticas. Os números, não. Leve o raciocínio e meça de novo.

## Quanto custa a alternativa forte
A resposta "então use replicação síncrona com consenso" também tem preço medido no Brasil. Ferreira, em dissertação na Universidade Federal de São Carlos, pôs um protocolo de consenso na frente do Redis e comparou com a replicação nativa: o desempenho caiu de 8,4 a 12,4 vezes [@ferreira2023]. O alcance é limitado: a carga do teste não tinha mistura com leituras, e a própria dissertação pede testes mais próximos do tráfego real [@ferreira2023, p. 70]. Diana, em dissertação na Universidade de São Paulo, comparou, em redes de longa distância, a consistência eventual com a de linha do tempo, em que um mestre ordena as escritas, e observou desempenho semelhante quando os acessos têm alta localidade [@diana2013].

Lidos juntos, os dois trabalhos dizem onde está a conta. Ordenar escritas em um dono próximo custa pouco. Fazer cada escrita esperar um acordo entre máquinas custa muito.

# agora
## Exercícios, do balcão à banca
Tente cada um antes de abrir a solução. Os números são inventados.

::: exercicio Quem pode responder
O líder está na linha 60 do registro. A cópia A aplicou até a 60, a B até a 57 e a C até a 41. A conta de Bia mudou nas linhas 30 e 58. A de Caio, só na 44. A de Leo, na 12. Quais cópias respondem certo para cada conta? E para um relatório que soma as três contas no mesmo instante?
:::
::: solucao
Bia: só a A, porque a linha 58 falta em B e em C. Caio: A e B, já que a linha 44 falta só em C. Leo: as três. O relatório que precisa do total **atual** só pode vir da A. Se ele aceita o total de um instante passado, qualquer uma serve, porque cada cópia mostra um estado que existiu inteiro. O que não serve é somar Bia lida em A com Caio lido em C: essa soma pode nunca ter existido.
:::

::: exercicio Quantas cópias comprar
Cada máquina suporta 1.000 unidades de trabalho por segundo e a equipe não passa de 70% de uso. Aplicar as escritas custa 250 unidades por segundo em cada cópia. Há 5.000 leituras por segundo, de 1 unidade cada, todas nas cópias. Quantas cópias são necessárias? E se a operação precisar continuar com uma cópia fora? O que acontece se as escritas dobrarem?
:::
::: solucao
Cada cópia tem $700 - 250 = 450$ unidades para leitura. São $5000 / 450 = 11{,}1$, portanto 12 cópias, e 13 para tolerar a falta de uma. Com o dobro de escritas, a aplicação custa 500, sobram 200 e são necessárias 25 cópias, 26 com folga. A leitura não mudou e a conta dobrou. É o limite de Gray e outros [@gray1996, p. 176] em forma de orçamento: cada cópia nova refaz todas as escritas. Quando a aplicação consome quase tudo, a saída é dividir os dados, assunto de outra aula.
:::

::: exercicio O aviso para o atendimento
Um pico de 30 minutos traz 2.500 mudanças por segundo a uma cópia que aplica 2.000. Depois a taxa volta a 1.200. Calcule a fila máxima, o atraso máximo, quando ele acontece e quando a cópia fica em dia. Escreva a frase que você mandaria ao atendimento no minuto 30.
:::
::: solucao
Fila máxima: $500 \times 1800 = 900$ mil mudanças, no minuto 30. Atraso máximo: $30 \times (2500/2000 - 1) = 7{,}5$ minutos, no minuto $30 \times 2500/2000 = 37{,}5$. Em dia: $30 + 900\,000 / 800 / 60 = 48{,}75$ minutos.

Uma frase honesta: "O extrato pode mostrar dados de até 8 minutos atrás. Isso ainda vai piorar um pouco nos próximos minutos e deve se normalizar em cerca de 20 minutos, se o movimento não voltar a subir. Pagamentos não são afetados." A condição sobre o movimento faz parte da estimativa. Foi ela que faltou na estimativa pública do GitHub [@github2018].
:::

::: exercicio Esperar todas ou esperar uma
Prove que o maior de $N$ atrasos independentes e exponenciais de média $m$ tem média $m\,(1 + 1/2 + \dots + 1/N)$. Depois compare: a espera na confirmação paga isso a cada escrita. Na espera na leitura, uma fração $p$ das leituras encontra a cópia atrás e espera, em média, $m$. Com $R$ leituras por escrita, para qual $p$ as duas custam o mesmo tempo total?
:::
::: solucao
Ordene os atrasos. O menor de $N$ exponenciais de taxa $1/m$ é exponencial de taxa $N/m$, logo tem média $m/N$. A exponencial não tem memória: passado o primeiro, os $N-1$ restantes recomeçam do zero, e o próximo demora em média $m/(N-1)$. Repetindo até o último e somando, $m/N + m/(N-1) + \dots + m/1$, que é o resultado.

A leitura que encontra a cópia atrás também espera $m$ em média, pela mesma falta de memória. O custo por escrita é $R\,p\,m$. As duas empatam em $p = (1 + 1/2 + \dots + 1/N) / R$. Com 3 cópias e 20 leituras por escrita, $p = 9{,}2\%$. Abaixo disso, esperar na leitura custa menos tempo no total.

```python rodar
m = 10.0
for copias in (2, 3, 5, 10):
    todas = m * sum(1 / k for k in range(1, copias + 1))
    primeira = m / copias
    print(f"{copias:2} cópias: esperar todas {todas:4.1f} ms, a primeira {primeira:4.1f} ms")
print(
    "equilíbrio com 3 cópias e 20 leituras por escrita:",
    f"{sum(1 / k for k in (1, 2, 3)) / 20:.1%}",
)
```

A conta soma o tempo de pessoas diferentes como se valesse o mesmo. Se quem escreve é um caixa com fila na frente e quem lê é um relatório, o empate não decide nada. Ela também ignora a pergunta ao líder que cada leitura faz, o gargalo que Yang e outros mediram [@yang2023, p. 3764].
:::

::: exercicio Um pulso para um limite de 2 segundos
O banco promete extrato com até 2 segundos de idade. Em operação normal uma mudança leva no máximo 0,3 segundo para ficar visível, e os relógios divergem em até 50 milissegundos. De quanto em quanto tempo o pulso pode ser gravado para que o painel não acuse uma cópia saudável? Que valor medido deve tirar a cópia do rodízio?
:::
::: solucao
Uma cópia saudável mede no máximo $D + h + \varepsilon = 0{,}35 + h$. A idade real pode superar o valor medido em até $\varepsilon$, então a cópia deve sair quando o medido passar de $2 - 0{,}05 = 1{,}95$. Para não haver alarme falso, $0{,}35 + h \le 1{,}95$, ou $h \le 1{,}6$ segundo. Escolha bem menos, como 0,5: o valor medido fica mais perto da idade real, e a perda de um pulso não vira alarme. A Meta também antecipa o limite, em 50 milissegundos, por causa dos relógios [@lyerly2025, p. 196].
:::

::: exercicio Juntar mudanças da mesma linha
Volte ao teorema da aplicação por transação. Um só trabalhador aplica tudo, com $n\,d > e$, e por isso o atraso cresce sem teto. Uma pessoa propõe: a cópia espera $b$ transações, aplica todas as escritas próprias e grava **uma vez** a linha comum, com o valor final. (a) Para quais $n$, $d$ e $e$ existe um $b$ que limita o atraso? (b) Com $n = 3$, $d = 0{,}4$ e $e = 1$, qual $b$ dá o menor atraso máximo? (c) Que garantia se conserva e o que se perde?
:::
::: solucao
(a) Um lote chega a cada $b\,e$ e custa $b\,(n-1)\,d + d$. A fila de lotes não cresce quando o custo não passa do intervalo:
$$ b\,(n-1)\,d + d \le b\,e \iff b\,\bigl(e - (n-1)\,d\bigr) \ge d $$
Se $(n-1)\,d < e$, serve qualquer $b \ge d / (e - (n-1)d)$. Se $(n-1)\,d \ge e$, nenhum lote resolve, porque as escritas próprias já ocupam o trabalhador inteiro. Juntar mudanças elimina o custo da linha comum e mais nada.

(b) A condição dá $b \ge 0{,}4 / 0{,}2 = 2$. Quando o lote cabe no intervalo, a primeira transação do lote espera $(b-1)\,e$ até o lote fechar, mais o custo dele:
$$ (b-1) + 0{,}8\,b + 0{,}4 = 1{,}8\,b - 0{,}6 $$
O menor valor permitido é $b = 2$, com atraso 3. Ele está no limite exato, com uso de 100% do trabalhador, e qualquer oscilação faz a fila crescer. Com $b = 3$ o atraso máximo é 4,8 e sobra folga de 0,2 por lote. Em produção, 3 ou 4 é a escolha prudente.

```python rodar
def maior_atraso(b, n=3, e=1.0, d=0.4, transacoes=30_000):
    livre, pior = 0.0, 0.0
    for lote in range(transacoes // b):
        primeira, ultima = lote * b * e, (lote * b + b - 1) * e
        livre = max(livre, ultima) + b * (n - 1) * d + d
        pior = max(pior, livre - primeira)
    return pior


for b in (1, 2, 3, 4, 8):
    print(f"lote de {b}: maior atraso {maior_atraso(b):,.1f}")
```

(c) A cópia continua mostrando prefixos, contanto que só publique no fim de cada lote. Perdem-se os estados intermediários: ninguém verá na cópia o contador passar por cada valor. Para uma tela, tanto faz. Para um consumidor que reage a **cada** mudança, como uma trilha de auditoria, é perda de informação. A Meta usou uma ideia parecida do lado de quem escreve, juntando as atualizações do contador de comentários, antes de trocar o método de aplicação [@helt2022, p. 12].
:::

::: exercicio Cinco perguntas para um folheto
Um fornecedor afirma: "nossas réplicas têm 5 milissegundos de atraso". Escreva cinco perguntas que decidem se o número serve para a tela de saldo.
:::
::: solucao
1. É média, percentil 99 ou máximo? A cauda é o que gera reclamação.
2. Medido entre quais paradas: chegada, disco ou visível para consulta?
3. Com que taxa de escrita, e quantas transações disputavam a mesma linha?
4. Com quantas leituras na cópia ao mesmo tempo, e com alguma consulta longa?
5. O que acontece com a leitura quando o limite estoura: espera, falha, desvia ou responde antigo sem avisar?
Uma sexta, se houver tempo: quem mediu?
:::

## Um roteiro de pesquisa que cabe em três semanas
**Pergunta.** Em um PostgreSQL com uma cópia, quanto do atraso de aplicação vem de linhas disputadas e quanto vem de consultas longas na cópia?

**Desenho.** Dois contêineres na mesma máquina, sem dado real. Quatro cenários: linhas disputadas ou não, consulta longa na cópia ou não. Mesma taxa de escrita em todos, abaixo da capacidade. Dez execuções de dez minutos por cenário, em ordem sorteada, com os primeiros dois minutos descartados.

**Medida.** Pulso a cada 100 milissegundos e o percentil 99 da idade por execução. A unidade de análise é a execução, não o segundo: medidas vizinhas no tempo são parecidas, e tratá-las como independentes inventa precisão.

**Análise.** Diferença entre cenários com intervalo de confiança por reamostragem das execuções, e a interação entre os dois fatores.

**Ameaças.** Na mesma máquina, líder e cópia disputam processador e disco, então o experimento exagera o efeito. O envio é quase zero, e o resultado fala da fila e não da rede. A aplicação física do PostgreSQL não é nenhum dos métodos do teorema, e por isso o que se testa é a disputa por recurso.

**O que mudaria a conclusão.** Se o efeito da consulta longa desaparecer ao mudar `max_standby_streaming_delay`, a causa é o conflito de limpeza, e não a disputa por processador.

# lembrar
## O debate de hoje: a leitura antiga é um problema resolvido?
Há três posições publicadas, e cada uma tem razão dentro de um conjunto de condições.

**Atraso curto é bom o bastante, e deve ser previsto.** Bailis e outros mostram que, em configurações comuns, a leitura fica atual em dezenas de milissegundos com alta probabilidade. Propõem tratar isso como previsão, com percentil, ao lado da latência [@bailis2012, p. 776-777]. Vale para dados em que uma leitura antiga custa pouco e as falhas são raras, porque o modelo as deixa de fora.

**A previsão não consola quem está na cauda, e o limite precisa ser garantido.** Lyerly e outros partem de um sistema que já entregava 99,993% em 2 segundos e constroem um caminho paralelo só com os metadados das escritas. Com ele, uma leitura que não pode ser provada fresca é refeita, e a taxa vai a 99,99998% para quem aceita que a leitura falhe [@lyerly2025, p. 197-198]. Vale quando muitas equipes programam sobre o mesmo dado e cada exceção vira código de contorno.

**A leitura antiga pode acabar.** Yang e outros defendem que, com rede rápida e controle fino do que mudou, a cópia lê sempre o atual quase ao custo de ler o antigo [@yang2023, p. 3754]. Vale em um centro de dados, com um líder e uma rede de acesso direto à memória. Eles mesmos atribuem a maior parte do ganho aos dois controles de software, e só 4% a 6% da vazão ao envio pela rede rápida [@yang2023, p. 3763-3764].

Esta síntese é da aula: as três posições discordam menos sobre fatos do que sobre **quem deve conhecer o atraso**. Na primeira, a equipe de operação. Na segunda, a plataforma. Na terceira, ninguém. Entre regiões distantes a terceira não está disponível, porque alguém terá de esperar a viagem.

## Que limite cada tela merece
Terry usou um jogo de beisebol para mostrar que pessoas diferentes, lendo o mesmo placar, precisam de garantias diferentes. O árbitro que decide se o jogo acabou precisa do valor atual. A pessoa que narra no rádio precisa de um placar que tenha existido e que não ande para trás. Quem escreve a crônica depois do jantar aceita dado de até uma hora, porque sabe que o jogo terminou há mais tempo que isso [@terry2013, p. 7-10]. A tabela aplica o método ao Banco Alameda. A classificação é da aula.

| Leitura | O que uma resposta antiga causa | Garantia mínima | De onde ler |
|---|---|---|---|
| Autorizar pagamento | dinheiro que não existe | valor atual | líder, com cota reservada |
| Extrato, logo após pagar | a pessoa paga de novo | a própria escrita | cópia que já a tenha, ou líder |
| Extrato, em outro momento | estranheza | limite de tempo, com a hora na tela | cópia |
| Total do dia no painel | decisão com número velho | prefixo e limite de minutos | cópia |
| Fechamento contábil de ontem | erro permanente | limite menor que o tempo desde o fechamento | cópia, com verificação do limite |
| Contagem para sugerir um recurso | nada | nenhuma | qualquer cópia |

A linha do fechamento é a da crônica: a leitura é correta em uma cópia atrasada **se** alguém verificar que o atraso é menor que o tempo desde o fim do dia. Sem a verificação, ela costuma ser correta, o que é bem diferente.

## O que a pesquisa ainda trata como aberto
::: aberto Provar que uma implementação acompanha o líder
Helt e outros provam que aplicar por linha não perde paralelismo, e declaram que não provam limite de atraso para uma implementação específica. Deixam para depois a extensão do modelo a líderes que usam controle otimista [@helt2022, p. 4-6].

**Como investigar.** Especificar o agendador e a publicação de fotografias, com hipóteses explícitas sobre trabalhadores e disco, e procurar cargas adversas com um gerador automático.

**Dado.** Registros reais de escrita, sem conteúdo.

**Ameaça.** O gerador só encontra as cargas que sabe descrever.

**O que mudaria a conclusão.** Uma carga realista em que a aplicação por linha perde para o líder por causa do agendador, e não das travas.
:::
::: aberto Quanto dá para apertar o limite entre continentes
O Skybridge replica 99% das janelas em cerca de 700 milissegundos, e os autores veem espaço para limites abaixo de 2 segundos. Ao mesmo tempo, dizem que nessa escala a diferença entre relógios já aparece no resultado [@lyerly2025, p. 198-199].

**Como investigar.** Variar o limite prometido e medir leituras refeitas, leituras recusadas e tempo de resposta, com relógios de precisões diferentes.

**Ameaça.** Uma só empresa tem essa escala, e o resultado pode não valer em escalas menores.

**O que mudaria a conclusão.** Se a taxa de leituras refeitas crescer devagar com o aperto, o limite de 2 segundos é escolha de produto, e não de engenharia.
:::
::: aberto Medir a inconsistência que se comprou
Ferreira mede quanto desempenho custa a consistência forte e aponta a metade que falta: injetar falhas e contar as inconsistências que a alternativa barata de fato produz [@ferreira2023, p. 70]. Sousa deixa como trabalho futuro combinar vários níveis de consistência com cópias que entram e saem conforme a carga [@sousa2013, p. 102].

**Como investigar.** Injetar cortes de rede e trocas de líder em dois arranjos, com a mesma carga, e contar escritas perdidas e leituras antigas por mil operações, ao lado do custo.

**Ameaça.** O tipo e a frequência das falhas injetadas decidem o resultado. É preciso justificá-los com registros de incidentes.

**O que mudaria a conclusão.** Se as perdas se concentrarem na troca de líder, o investimento certo é em troca controlada, e não em esperar a cópia a cada escrita.
:::

## O que levar para a próxima decisão
Diga o atraso com três fatos: o percentil que você promete, a parada do caminho em que mediu e o que acontece com a leitura quando o limite estoura. Vigie a folga, porque ela muda antes da cauda. Vigie a distância até o ponto sem volta, porque depois dele não há cópia. E escolha o limite de cada tela pelo custo de uma resposta antiga naquela tela, não pela média do banco.
