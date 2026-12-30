# ideia
## A promessa vale para uma sessão, não para o banco inteiro
Exigir que toda leitura veja toda escrita custa caro, como mostra a aula de réplica e atraso. A saída desta aula é pedir menos: cada pessoa enxerga um banco coerente com **o que ela mesma fez e viu**. Quem formulou isso foram Terry e outros, em 1994, em um projeto de computação móvel da Xerox. Eles chamaram de **sessão** a sequência de leituras e escritas de uma aplicação e definiram quatro garantias que uma sessão pode pedir, cada uma em separado [@terry1994, p. 140-141].

Para dizê-las com precisão, usamos duas relações entre operações. Escreva $a \to b$ quando $a$ vem antes de $b$ na mesma sessão. Escreva $a \Rightarrow r$ quando a leitura $r$ foi respondida por uma cópia que já tinha a escrita $a$. Viotti e Vukolić reescrevem as garantias nesse estilo ao comparar dezenas de modelos de consistência [@viotti2016].

::: definicao As quatro garantias de sessão
- **Ler a própria escrita.** Se $w \to r$, então $w \Rightarrow r$. O que gravei aparece para mim.
- **Leitura monotônica.** Se $w \Rightarrow r_1$ e $r_1 \to r_2$, então $w \Rightarrow r_2$. O que já vi não some.
- **Escritas monotônicas.** Se $w_1 \to w_2$, toda cópia que tem $w_2$ tem também $w_1$, nesta ordem.
- **Escrita depois da leitura.** Se $w_1 \Rightarrow r$ e $r \to w_2$, toda cópia que tem $w_2$ tem também $w_1$, nesta ordem.
:::

**Repare em quem se beneficia.** As duas primeiras protegem quem está na sessão. As duas últimas protegem os outros: se Rosa corrige um cadastro que acabou de ler, ninguém verá a correção sem o cadastro. Terry e outros destacam essa diferença [@terry1994, p. 143].

Nenhuma das quatro promete o valor mais novo. Se o irmão de Rosa paga uma conta no mesmo instante, ela pode não ver, e todas as garantias continuam respeitadas.

## O protocolo é um resumo do que a sessão já sabe
O número 8 devolvido no exemplo parece um detalhe de programação. Ele resume um conjunto inteiro. Em uma cópia que aplica as mudanças em ordem, "estou na versão 8" quer dizer "tenho as escritas de 1 a 8". Comparar dois números equivale a perguntar se um conjunto contém o outro. Por isso o protocolo cabe em poucos bytes.

::: teorema Um número é suficiente quando há um líder e cópias em ordem
Suponha um líder que numera as escritas em ordem, e cópias que aplicam essa sequência sem saltos. A sessão guarda $m$, o maior entre os números das próprias escritas e as posições das cópias que já lhe responderam. Uma leitura só é aceita de uma cópia na posição $p \ge m$, e depois dela $m$ passa a ser $p$. Então a sessão tem as quatro garantias.
:::
::: demonstracao
*Ler a própria escrita.* Se a sessão gravou $w$ com número $n$, então $m \ge n$ dali em diante, porque $m$ nunca diminui. A cópia aceita está em $p \ge m \ge n$ e aplica sem saltos, logo contém $w$.

*Leitura monotônica.* A primeira leitura veio de uma cópia em $p_1$, que continha exatamente as escritas até $p_1$. Depois dela, $m \ge p_1$. A segunda cópia está em $p_2 \ge p_1$ e contém todas elas.

*Escritas monotônicas.* O líder dá a $w_2$ um número maior que o de $w_1$. Uma cópia que tem $w_2$ tem todas as anteriores, inclusive $w_1$, e as aplicou nesta ordem.

*Escrita depois da leitura.* A cópia lida estava em uma posição que o líder já tinha alcançado, então $w_2$ recebe um número maior que o de tudo o que foi visto. O resto é igual ao caso anterior.
:::

**As duas últimas garantias saíram de graça.** Elas não usaram $m$: vieram do líder único e da ordem. Em um sistema em que qualquer nó aceita escrita, as quatro precisam de trabalho, e o resumo vira um vetor, com um número por nó [@terry1994, p. 146]. Este teorema é da aula. Ele adapta ao caso de um líder o que Terry e outros fazem com vetores.

```svg alt="Duas caixas: na primeira, gravei a 8 leva a ler da 8 em diante e já vi a 9 leva a ler da 9 em diante; na segunda, gravar 8 e depois 9, ou ver a 8 e gravar a 9, obriga toda cópia a ter a 8 antes da 9" legenda="À esquerda, o que a sessão fez. À direita, o que fica proibido desobedecer. As duas de baixo valem em toda cópia, para qualquer pessoa."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><rect x="8" y="30" width="384" height="108" rx="10" fill="none" stroke="#34d399" stroke-width="2" /><text x="20" y="22" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">protegem você</text><rect x="8" y="176" width="384" height="108" rx="10" fill="none" stroke="#facc15" stroke-width="2" /><text x="20" y="168" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">protegem os outros</text><rect x="20" y="42" width="130" height="32" rx="6" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="85.0" y="63" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">gravei a 8</text><path d="M158 58H206" stroke="#a9b7c6" stroke-width="3"/><path d="M212 58l-9-6v12z" fill="#a9b7c6"/><text x="222" y="64" font-size="15" fill="#e6edf3" text-anchor="start">leio da 8 em diante</text><rect x="20" y="94" width="130" height="32" rx="6" fill="#c084fc" stroke="none" stroke-width="2" /><text x="85.0" y="115" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">já vi a 9</text><path d="M158 110H206" stroke="#a9b7c6" stroke-width="3"/><path d="M212 110l-9-6v12z" fill="#a9b7c6"/><text x="222" y="116" font-size="15" fill="#e6edf3" text-anchor="start">leio da 9 em diante</text><rect x="20" y="188" width="130" height="32" rx="6" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="85.0" y="209" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">8, depois 9</text><path d="M158 204H206" stroke="#a9b7c6" stroke-width="3"/><path d="M212 204l-9-6v12z" fill="#a9b7c6"/><text x="222" y="210" font-size="15" fill="#e6edf3" text-anchor="start">8 antes da 9</text><rect x="20" y="240" width="130" height="32" rx="6" fill="#c084fc" stroke="none" stroke-width="2" /><text x="85.0" y="261" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">vi 8, gravo 9</text><path d="M158 256H206" stroke="#a9b7c6" stroke-width="3"/><path d="M212 256l-9-6v12z" fill="#a9b7c6"/><text x="222" y="262" font-size="15" fill="#e6edf3" text-anchor="start">8 antes da 9</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M158 58H206"/></circle></svg>
```

Juntas, as quatro garantias equivalem à **consistência causal**: ninguém vê um efeito sem ver a causa. Viotti e Vukolić atribuem o resultado a Brzezinski, Sobaniec e Wawrzyniak [@viotti2016], e Bailis o usa para decidir quais garantias sobrevivem a uma partição de rede [@bailis2015, p. 44]. A consequência prática é que devolver e exigir um número, em um banco com um líder, compra uma das formas mais fortes de coerência que não obrigam a esperar todas as cópias.

## Trinta anos do mesmo mecanismo
A ideia reaparece com nomes diferentes, sempre pelo mesmo incômodo.

- **1994.** Terry e outros contam o caso do Grapevine, um sistema distribuído de correio: a pessoa trocava a senha, tentava entrar com a nova e às vezes ouvia "senha inválida", porque o servidor consultado ainda não a tinha recebido [@terry1994, p. 142].
- **2006.** Daudjee e Salem chamam o defeito de **inversão de transação**: a consulta feita depois da compra enxerga o banco de antes da compra. Propõem garantir a ordem dentro da sessão e não entre sessões [@daudjee2006, p. 716].
- **2008.** O PNUTS, do Yahoo, põe o mecanismo na interface: a escrita devolve a versão, e a leitura "crítica" recebe a versão mínima aceita [@cooper2008]. É o programa desta aula, em escala mundial.
- **2019.** O Zanzibar, do Google, usa um protocolo opaco para decisões de permissão, e o guarda junto do conteúdo protegido [@pang2019, p. 35-36].
- **2020.** O FlightTracker, do Facebook, transforma o protocolo em um conjunto de escritas por pessoa, que acompanha todas as consultas de uma página [@shi2020, p. 407-408].
- **2026.** O PostgreSQL 19 traz o comando `WAIT FOR LSN`, que faz uma cópia esperar até uma posição do registro. A documentação cita ler a própria escrita como uso [@pgwait].

## Os autores discordam sobre o que é uma sessão
A garantia vale "dentro da sessão". Tudo depende de onde a sessão começa e termina, e os autores respondem de formas diferentes.

| Autores | O que é a sessão | Consequência |
|---|---|---|
| Terry e outros, 1994 | uma abstração que a aplicação define; no caso da senha, dura a vida da conta e atravessa logout e reinício [@terry1994, p. 143] | alguém precisa guardar o estado por muito tempo |
| Vogels, 2009 | o contexto de acesso ao armazenamento; se ele cai, começa outro, e as garantias não passam de um para o outro [@vogels2009] | uma queda de conexão apaga a promessa |
| Daudjee e Salem, 2006 | um rótulo dado a cada transação; um rótulo só para todas dá a garantia forte, um para cada dá a fraca [@daudjee2006, p. 717] | o tamanho da sessão vira um botão de ajuste |
| Shi e outros, 2020 | a pessoa, em qualquer aparelho; uma leitura vê as escritas dos pedidos dela que **já terminaram** e as do próprio pedido [@shi2020, p. 409] | pedidos simultâneos da mesma pessoa não se enxergam |

A última linha merece atenção. As definições anteriores supõem uma sequência de operações, uma depois da outra. Um aplicativo real dispara dez chamadas ao mesmo tempo, em dois aparelhos. Não existe "antes" entre elas. Shi e outros resolveram isso relaxando a promessa até o ponto que as pessoas que programam já esperavam.

Para o Banco Alameda, a pergunta de projeto deixa de ser "temos leitura da própria escrita?" e passa a ser "entre o que e o que?". Entre duas telas do mesmo aparelho, o app guarda o número. Entre o celular e o notebook de Rosa, alguém no servidor precisa guardá-lo.

## O que não substitui a garantia
- **Limite de idade.** "Nada com mais de 2 segundos falta" ainda permite que o pagamento de um segundo atrás não apareça. Lyerly e outros mantêm as duas promessas juntas porque uma não contém a outra [@lyerly2025, p. 189].
- **Idempotência.** Impede que a **mesma** intenção seja executada duas vezes. A pessoa enganada pela tela cria uma intenção nova.
- **Leitura do valor mais novo.** Contém as garantias de leitura da sessão, e custa a espera que se queria evitar.

# imagine
## O que o protocolo da secretaria ensina e o que esconde
A história acerta no gesto central: quem escreve recebe um número, e quem lê mostra o número. O porteiro não precisa ligar para ninguém quando a lista dele já passou do 8. Só a dúvida custa uma ligação.

Ela esconde três coisas. Primeiro, o porteiro compara números porque a secretaria é **uma só** e numera em ordem. Com duas secretarias numerando por conta própria, "8" não diria de qual delas. O protocolo teria de levar os dois números.

Segundo, a história supõe que você guarda o papel. Se ele ficou em outra roupa, o porteiro volta a mostrar a lista de ontem com toda a segurança. No sistema, a roupa trocada é o segundo aparelho, a aba nova, o aplicativo reinstalado.

Terceiro, ninguém pergunta o que acontece se a secretaria pegar fogo e for reaberta a partir da cópia da portaria, que ia até o 7. A próxima alteração receberá o número 8, e o seu protocolo passará a apontar para a alteração de outra pessoa. A parte que quebra de propósito volta a esse caso.

# preveja
## Quatro previsões erradas sobre a própria escrita
**"Com um segundo de folga, todo mundo já vê."** Em 2010, no SimpleDB, a chance de ler o valor novo ficava em torno de 33% até 450 milissegundos e passava de 99% só depois de meio segundo. Em 21 das 258 rodadas de medição ainda houve leitura antiga depois de um segundo inteiro [@wada2011, p. 135-136]. O experimento usava um único programa, que gravava e lia em seguida: exatamente o caso de Rosa.

**"Quem vê a própria escrita também não volta atrás."** São promessas independentes. O programa abaixo enumera todas as histórias de uma sessão pequena: uma leitura, uma escrita que recebe o número 2, e mais duas leituras, cada uma respondida por uma cópia em qualquer posição. Outra pessoa grava a versão 3.

```python rodar
from collections import Counter
from itertools import product

MINHA = 2
contagem = Counter()
for antes, depois, final in product((0, 1), range(4), range(4)):
    ve_a_propria = depois >= MINHA and final >= MINHA
    nunca_volta = antes <= depois <= final
    contagem[ve_a_propria, nunca_volta] += 1

for (propria, avanca), quantas in sorted(contagem.items(), reverse=True):
    print(f"vê a própria escrita: {propria!s:5}  nunca volta: {avanca!s:5}  {quantas:2} histórias")
```

Há 2 histórias em que Rosa vê o próprio pagamento nas duas leituras e mesmo assim vê o tempo andar para trás: primeiro a versão 3, depois a 2. O pagamento dela está lá, e o depósito do irmão apareceu e sumiu. Há 10 em que o tempo só avança e o pagamento falta. Um teste que grava e lê uma vez não separa os quatro casos.

**"A mesma conexão resolve."** Resolve enquanto a cópia for a mesma. O TAO, no Facebook, dependia disso: a escrita atualizava os caches no caminho de volta, e a pessoa ficava presa a um grupo de caches. A promessa se quebrava quando o balanceador mudava o caminho, quando um cache caía antes da replicação ou quando a consulta ia a outro sistema, como um índice de busca. Com o crescimento, cada uma dessas condições ficou mais difícil de manter, e o desenho foi trocado [@shi2020, p. 408].

**"É raro demais para importar."** Depende do que já foi feito. Em 12 dias de pedidos ao TAO, em 2015, só 0,00016% das leituras filtradas de vértices contrariaram a ordem da própria pessoa [@lu2015, p. 8]. O sistema já protegia quem escrevia. A taxa mede o que sobrou depois da proteção, e não o que aconteceria sem ela.

# rodar
## Quanto custa exigir a versão
O programa atualizou a cópia em uma linha escolhida por nós. Em produção ela chega quando chega, e a política decide quem espera. Compare três: ler sem exigir, dormir um tempo fixo, ou exigir a versão com um teto de espera e desviar para a escrita quando o teto acaba.

Seja $X$ o tempo que a escrita leva para aparecer na cópia, e $s$ o tempo entre gravar e ler. Escreva $G(t) = \Pr[X > t]$ para a chance de a escrita ainda faltar $t$ segundos depois. Com teto $T$:
- sem exigir nada, a chance de leitura antiga é $G(s)$;
- exigindo a versão, a chance de desviar para a escrita é $G(s + T)$, e nenhuma leitura é antiga;
- a espera é $X - s$, cortada em zero por baixo e em $T$ por cima.

A média de uma variável entre 0 e $T$ é a área sob a curva da chance de ela passar de cada valor. Então
$$ E[\text{espera}] = \int_0^T \Pr[X - s > u]\,du = \int_s^{s+T} G(t)\,dt $$
A espera média é a área sob a curva do atraso entre o momento da leitura e o teto. Essa forma serve para qualquer distribuição, inclusive a que você medir.

O programa usa um atraso inventado com corpo e cauda: 98% das escritas aparecem em 0,1 segundo em média, e 2% demoram 5 segundos em média. Rosa volta à tela 0,2 segundo depois de pagar.

```python rodar
import math

rapido, lento, parte_lenta = 0.1, 5.0, 0.02


def ainda_falta(t):
    return (1 - parte_lenta) * math.exp(-t / rapido) + parte_lenta * math.exp(-t / lento)


def espera_media(inicio, teto):
    corpo = (
        (1 - parte_lenta)
        * rapido
        * (math.exp(-inicio / rapido) - math.exp(-(inicio + teto) / rapido))
    )
    cauda = parte_lenta * lento * (math.exp(-inicio / lento) - math.exp(-(inicio + teto) / lento))
    return corpo + cauda


inicio = 0.2
print(f"sem exigir versão: {ainda_falta(inicio):.1%} das leituras vêm antigas")
print(f"pausa fixa de 1 s: 1000 ms de espera, {ainda_falta(inicio + 1):.1%} antigas")
for teto in (0.1, 0.3, 1.0):
    print(
        f"versão com teto de {teto} s: {espera_media(inicio, teto) * 1000:4.1f} ms de espera, "
        f"{ainda_falta(inicio + teto):.1%} vão à escrita, 0 antigas"
    )
```

```svg alt="Três políticas: sem exigir versão, espera zero e 15,2% antigas; pausa fixa, 1000 milissegundos e 1,6% antigas; versão com teto, 18,2 milissegundos e nenhuma antiga" legenda="Barras azuis, quanto a pessoa espera. Vermelhas, quantas vezes ela é enganada. Só a terceira linha tem as duas curtas; o preço dela são os 2,5% que desviam para a escrita."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="150" y="24" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">espera média</text><text x="280" y="24" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">leitura antiga</text><text x="12" y="66" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">sem exigir</text><text x="12" y="86" font-size="15" fill="#a9b7c6" text-anchor="start">lê na hora</text><rect x="150" y="48" width="3" height="18" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="150" y="86" font-size="15" fill="#6aaeff" text-anchor="start">0 ms</text><rect x="280" y="48" width="82.08" height="18" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2" /><text x="280" y="86" font-size="15" fill="#fb8b8b" text-anchor="start">15,2%</text><path d="M12 97H388" stroke="#2b3947" stroke-width="1.5"/><text x="12" y="128" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">pausa fixa</text><text x="12" y="148" font-size="15" fill="#a9b7c6" text-anchor="start">1 segundo</text><rect x="150" y="110" width="120.0" height="18" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="150" y="148" font-size="15" fill="#6aaeff" text-anchor="start">1000 ms</text><rect x="280" y="110" width="8.64" height="18" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2" /><text x="280" y="148" font-size="15" fill="#fb8b8b" text-anchor="start">1,6%</text><path d="M12 159H388" stroke="#2b3947" stroke-width="1.5"/><text x="12" y="190" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">versão</text><text x="12" y="210" font-size="15" fill="#a9b7c6" text-anchor="start">teto de 0,3 s</text><rect x="150" y="172" width="3" height="18" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="150" y="210" font-size="15" fill="#6aaeff" text-anchor="start">18,2 ms</text><rect x="280" y="172" width="3" height="18" rx="3" fill="#34d399" stroke="none" stroke-width="2" /><text x="280" y="210" font-size="15" fill="#34d399" text-anchor="start">0%</text></svg>
```

Três leituras desses números. A pausa fixa custa 1.000 milissegundos a todas as pessoas e ainda deixa 1,6% de leituras antigas: paga o máximo e não entrega a garantia. Exigir a versão com teto de 0,3 segundo custa 18,2 milissegundos em média, porque quase todo mundo segue assim que a cópia chega. E passar o teto de 0,3 para 1 segundo só reduz o desvio de 2,5% para 1,6%, porque o que sobra é cauda, e cauda não se vence esperando um pouco mais.

## Quanto trabalho volta para a escrita
O desvio tem de caber no banco principal. A conta de leituras por segundo que voltam é um produto:
$$ \text{desvio} = R \times f \times G(s + T) $$
em que $R$ é a taxa de leituras e $f$ a fração feita por quem gravou há pouco. Com 20.000 leituras por segundo, 5% delas logo após uma escrita e os 2,5% da tabela, voltam 25 por segundo. No dia em que a cópia parar, $G$ vale 1, e voltam as 1.000. O número que dimensiona o limite de desvio é o segundo.

Há uma medida pública dessas frações. No FlightTracker, 0,2% das leituras do TAO levam um protocolo não vazio, e 3% dessas tratam de mudanças que ainda não chegaram pela replicação [@shi2020, p. 419]. Multiplicando, cerca de 6 leituras em cada 100 mil precisam de algo além da cópia local. Esta multiplicação é da aula. O valor é de uma rede social em que quase toda leitura é do que outros escreveram. Em um banco, $f$ tende a ser maior.

## O mesmo programa, agora com um banco de verdade
O PostgreSQL 19 traz as duas metades do mecanismo. O trecho abaixo é para leitura e não foi executado aqui: ele precisa de um líder e uma cópia. O `LSN` é a posição no registro, o número 8 da história.

```sql
-- no líder, depois de confirmar o pagamento
UPDATE conta SET saldo = saldo - 40 WHERE id = 7;
SELECT pg_current_wal_insert_lsn();

-- na cópia, antes de consultar
WAIT FOR LSN '0/0306EE20' WITH (TIMEOUT '300ms', NO_THROW);
SELECT saldo FROM conta WHERE id = 7;
```

A resposta do `WAIT` é um texto: `success`, `timeout` ou `not in recovery`. Com `NO_THROW`, o prazo esgotado **não** vira erro, e o programa precisa olhar a resposta antes de confiar na consulta seguinte [@pgwait]. Quem esquece essa checagem volta à primeira linha da tabela, com 0,3 segundo de atraso a mais.

# linhas
## O número precisa nascer no lugar certo
No programa, `escrita["versao"] += 1` e o desconto do saldo parecem duas linhas soltas. O teorema da primeira parte só vale se elas forem uma coisa só. Há duas falhas clássicas aqui.

A primeira é gerar o número **antes** de confirmar. Se a sessão recebe a posição do registro em um instante anterior à confirmação, uma cópia pode alcançar essa posição sem ter o pagamento. A leitura passa no teste e vem antiga. A documentação do PostgreSQL exige que a posição guardada esteja no fim da confirmação ou depois dela [@pgwait]. Por isso o exemplo consulta a posição depois do `UPDATE` já confirmado.

A segunda é tratar o número como hora. Relógios de máquinas diferentes discordam, e a comparação perde o sentido. A hora só serve de protocolo quando o sistema controla o erro do relógio. É o que o Zanzibar faz, apoiado em um serviço de tempo global, e ainda assim ele entrega um valor **opaco** a quem usa, para que ninguém invente horários próprios [@pang2019, p. 36].

Esconder o conteúdo tem outra vantagem. Quem recebe um protocolo opaco só pode devolvê-lo. O formato pode mudar de número para vetor sem que nenhuma tela seja reescrita. O FlightTracker mudou o formato 22 vezes em produção [@shi2020, p. 418].

## Por conta, por parte ou pelo banco inteiro
O exemplo usa uma versão por conta. A posição do registro é uma versão do banco inteiro. As duas estão certas e cobram preços diferentes.

| O número cobre | Tamanho do protocolo | Quando a cópia é recusada sem necessidade |
|---|---|---|
| uma conta | cresce com as contas tocadas | nunca |
| uma parte do banco (*shard*) | um número por parte tocada | quando falta algo de **outra** conta na mesma parte |
| o banco inteiro | um número | quando falta qualquer coisa, de qualquer pessoa |

É a diferença entre atraso da cópia e atraso da chave, vista na aula de réplica. Se a cópia está 10 segundos atrás e Rosa só alterou o endereço, um protocolo do banco inteiro recusa também a consulta de extrato. Shi e outros descartaram números globais por esse motivo: com a cópia alguns segundos atrás, nenhuma leitura poderia ser atendida localmente [@shi2020, p. 409].

Com mais de uma parte, o protocolo é uma lista de pares. Juntar dois protocolos é ficar com o maior número de cada parte, e uma cópia serve quando cobre **todos** os pares exigidos.

```js rodar
const juntar = (a, b) => {
  const r = { ...a };
  for (const [parte, n] of Object.entries(b)) r[parte] = Math.max(r[parte] ?? 0, n);
  return r;
};
const cobre = (copia, exigido) =>
  Object.entries(exigido).every(([parte, n]) => (copia[parte] ?? 0) >= n);

const celular = { contas: 8, cartoes: 3 };
const notebook = { contas: 6, limites: 2 };
const sessao = juntar(celular, notebook);
console.log("sessão:", sessao);

const copias = {
  A: { contas: 9, cartoes: 2, limites: 5 },
  B: { contas: 8, cartoes: 3, limites: 2 },
};
for (const [nome, copia] of Object.entries(copias)) {
  console.log(nome, "tudo:", cobre(copia, sessao), "| só contas:", cobre(copia, { contas: sessao.contas }));
}
```

A cópia A tem mais novidades em contas e está atrasada em cartões, então não serve para uma tela que mostra tudo. Para uma tela só de contas, ela serve. A operação de recortar o protocolo ao que a consulta toca é o que torna o esquema barato [@shi2020, p. 415].

::: lema Juntar protocolos nunca perde uma garantia
Seja $a \sqcup b$ o protocolo com o maior número de cada parte. Uma cópia cobre $a \sqcup b$ se, e somente se, cobre $a$ e cobre $b$. A ordem e a repetição das junções não mudam o resultado.
:::
::: demonstracao
Em cada parte $i$, a cópia está em $p_i$. Cobrir a junção é $p_i \ge \max(a_i, b_i)$, que é o mesmo que $p_i \ge a_i$ e $p_i \ge b_i$. Valendo em toda parte, sai a primeira afirmação. O máximo é comutativo, associativo e não muda ao repetir um termo, e isso passa para a junção parte a parte.
:::

**Esse lema é o que permite errar com segurança.** Mensagens fora de ordem, repetidas, de aparelhos diferentes: juntar tudo dá o mesmo protocolo. E um protocolo que exige **demais** só custa espera. Quem exige de menos quebra a promessa.

## A leitura também devolve um número
O programa desta aula só guarda a versão da escrita. Para não voltar atrás, a sessão precisa guardar também a posição da cópia que respondeu. Terry e outros mostram um atalho e o preço dele. O ideal seria devolver apenas as escritas que influíram na resposta. Como isso é difícil de calcular, a cópia devolve a própria posição inteira. A garantia se mantém, e a sessão fica mais exigente do que precisava [@terry1994, p. 146].

O efeito aparece em uso. Rosa lê uma vez da cópia mais adiantada, e o protocolo dela salta para a posição dessa cópia. Dali em diante, as cópias um pouco atrasadas são recusadas, embora nada da conta de Rosa tenha mudado. Uma pessoa que só lê passa a pagar esperas por escritas alheias. Há três respostas, e nenhuma é universal: números por parte, para limitar o contágio; garantir só a própria escrita, e aceitar que o resto oscile; ou preferir a mesma cópia enquanto ela responder, já que a última cópia usada é sempre aceitável [@terry1994, p. 147].

## Onde guardar o protocolo
```svg alt="Quatro molduras uma dentro da outra: tela, app, sessão no servidor e serviço por pessoa, da menor para a maior" legenda="Quanto mais para fora o protocolo é guardado, mais lugares ele cobre, e mais longe fica de quem pergunta."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="8" y="10" width="384" height="240" rx="12" fill="#17202c" stroke="#c084fc" stroke-width="2" /><text x="200" y="40" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">serviço, por pessoa</text><rect x="30" y="60" width="340" height="178" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="200" y="90" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">sessão no servidor</text><rect x="52" y="110" width="296" height="116" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="200" y="140" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">app: um aparelho</text><rect x="74" y="160" width="252" height="54" rx="12" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="200" y="190" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">tela: uma aba</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M100 192V34"/></circle></svg>
```

| Lugar | Cobre | Falha quando |
|---|---|---|
| memória da tela | uma aba | a página é recarregada |
| cookie ou armazenamento do app | um aparelho | a pessoa troca de aparelho |
| sessão no servidor | os aparelhos ligados a ela | a sessão expira ou cai |
| serviço próprio, por pessoa | todos os aparelhos e serviços internos | o serviço cai |

O serviço próprio acrescenta uma decisão de ordem. O FlightTracker grava o protocolo da pessoa **antes** de confirmar a escrita a ela. Se essa gravação falha, a aplicação recebe um erro, mesmo que o dado já esteja no banco. Os autores chamam isso de sucesso não confirmado e o aceitam porque a promessa só vale para escritas que a pessoa soube que deram certo [@shi2020, p. 414].

::: limite O sucesso não confirmado e o dinheiro
Em uma rede social, uma publicação que deu erro e aparece depois é um incômodo. Em um pagamento, é a porta da duplicidade: a pessoa vê o erro e tenta de novo. O desenho do FlightTracker precisa, no Banco Alameda, da chave de idempotência ao lado. A tentativa repetida leva a **mesma** chave, porque é a mesma intenção.
:::

O protocolo também precisa encolher, senão cresce para sempre. O truque é combinar duas garantias. Se nenhuma cópia com mais de 60 segundos de atraso responde leituras, uma escrita de 61 segundos atrás está em todas as que respondem, e pode sair do protocolo [@shi2020, p. 413].

::: teorema Um limite de idade permite esquecer
Se toda cópia que responde contém as escritas confirmadas até $t - L$, retirar do protocolo as escritas confirmadas antes de $t - L$ não quebra a leitura da própria escrita.
:::
::: demonstracao
Seja $w$ uma escrita da sessão, confirmada em $c$, e $r$ uma leitura no instante $t$. Se $c \le t - L$, a cópia que responde contém $w$ pela hipótese, esteja $w$ no protocolo ou não. Se $c > t - L$, a escrita ainda está no protocolo, e a leitura só é aceita de uma cópia que a contém. Com relógios que diferem em até $\varepsilon$, troque $L$ por $L + \varepsilon$ na hora de esquecer.
:::

**A hipótese é forte.** Ela obriga a retirar do rodízio a cópia que passou do limite, uma decisão da aula de réplica. Os autores registram que essa parte ainda não estava em todos os sistemas deles e que, na cauda do atraso, a promessa podia falhar [@shi2020, p. 419].

## Esperar na cópia tem regras próprias
O `WAIT FOR LSN` parece um detalhe de sintaxe, mas a documentação dedica vários parágrafos a um risco: a sessão espera a cópia avançar, e a cópia não avança por causa da própria sessão. Uma consulta aberta segura uma fotografia antiga dos dados, e essa fotografia pode bloquear a aplicação do registro. Por isso o comando é recusado dentro de função, com fotografia aberta, ou com trava enquanto a posição não chegou. A recomendação é emiti-lo fora de transação ou como o primeiro comando dela [@pgwait].

A regra vale além do PostgreSQL. **Primeiro espere, depois abra o que depende da espera.** Um serviço que pega uma conexão do conjunto, abre transação e então espera a cópia pode esgotar as conexões justamente quando a cópia atrasa.

## O cache repete o problema, com uma corrida a mais
Entre a tela e a cópia costuma haver um cache. Limpar o item quando o dado muda parece suficiente. A ordem dos fatos pode enganar: uma leitura lenta busca o valor antigo, o pagamento entra e limpa o cache, e só então a leitura lenta guarda o que tinha buscado.

```svg alt="Sequência: a leitura lenta lê a versão 7 do banco; o banco grava a 8 e limpa o cache; a leitura lenta guarda a 7 no cache, que fica velho" legenda="O tempo corre de cima para baixo. A limpeza chega antes do valor que deveria limpar."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="8" y="8" width="116" height="30" rx="6" fill="#c084fc" stroke="none" stroke-width="2" /><text x="66" y="28" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">leitura lenta</text><path d="M66 38V262" stroke="#c084fc" stroke-width="2" stroke-dasharray="4 5"/><rect x="142" y="8" width="116" height="30" rx="6" fill="#34d399" stroke="none" stroke-width="2" /><text x="200" y="28" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">banco</text><path d="M200 38V262" stroke="#34d399" stroke-width="2" stroke-dasharray="4 5"/><rect x="276" y="8" width="116" height="30" rx="6" fill="#facc15" stroke="none" stroke-width="2" /><text x="334" y="28" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">cache</text><path d="M334 38V262" stroke="#facc15" stroke-width="2" stroke-dasharray="4 5"/><path d="M200 74H72" stroke="#c084fc" stroke-width="3"/><path d="M66 74l9-6v12z" fill="#c084fc"/><text x="133.0" y="65" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">lê a 7</text><rect x="148" y="94" width="104" height="30" rx="6" fill="#1c3a30" stroke="#34d399" stroke-width="2" /><text x="200" y="114" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">grava a 8</text><path d="M200 156H328" stroke="#34d399" stroke-width="3"/><path d="M334 156l-9-6v12z" fill="#34d399"/><text x="267.0" y="147" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">limpa</text><path d="M66 206H328" stroke="#fb8b8b" stroke-width="3"/><path d="M334 206l-9-6v12z" fill="#fb8b8b"/><text x="133" y="197" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">guarda a 7</text><rect x="282" y="226" width="104" height="30" rx="6" fill="#3f2226" stroke="#fb8b8b" stroke-width="2" /><text x="334" y="246" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">7, velha</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" repeatCount="indefinite" path="M66 206H326"/></circle></svg>
```

```python rodar
banco = {"versao": 7, "saldo": 100}
cache = {}


def leitura_lenta():
    visto = dict(banco)
    yield "leu do banco a versão " + str(visto["versao"])
    cache["simples"] = visto
    if visto["versao"] >= cache.get("minima", 0):
        cache["com_versao"] = visto
    yield "guardou no cache"


leitura = leitura_lenta()
print(next(leitura))
banco.update(versao=8, saldo=60)
cache.pop("simples", None)
cache["minima"] = 8
print("pagamento gravado e cache limpo")
print(next(leitura))
print("cache simples:", cache.get("simples"))
print("cache com versão:", cache.get("com_versao", "vazio, a próxima leitura vai ao banco"))
```

O cache simples ficou com a versão 7 depois de limpo, e ficará com ela até expirar. Nada na próxima limpeza conserta isso, porque a limpeza deste pagamento já passou. O cache com versão mínima recusou o valor velho.

Nishtala e outros descrevem o mesmo defeito no uso de memcached no Facebook, com o nome de gravação antiga, e a correção por **concessão**: quem encontra o cache vazio recebe um bilhete, e a limpeza invalida os bilhetes em aberto. Quem volta com um bilhete vencido não consegue gravar [@nishtala2013, p. 388]. A concessão usa um bilhete por falta, e a versão mínima usa um número por mudança. As duas resolvem a corrida. Só a versão mínima serve também para a pergunta "este valor já inclui o meu pagamento?".

Há ainda uma terceira pergunta, a de coerência entre itens: o saldo e a lista de lançamentos lidos do cache são do mesmo instante? Ports, em tese de doutorado no MIT, construiu um cache que garante isso, com fotografias um pouco antigas e coerentes, e mediu desempenho a até 5% de um cache sem a garantia [@ports2012]. Coerência entre itens e ver o próprio pagamento são compras diferentes. Uma fotografia coerente de cinco segundos atrás tem soma certa e não tem o pagamento.

A norma do HTTP ajuda menos do que parece. Um cache precisa invalidar o endereço alvo quando uma escrita passa **por ele** com sucesso, e quem pede pode sugerir idade máxima, mas os caches não são obrigados a atender a esse pedido [@rfc9111]. A norma fala de idade e não tem um campo para "esta versão ou mais nova". O protocolo, nesse caso, precisa ir no endereço ou em um cabeçalho da aplicação.

# quebre
## Dormir um segundo é uma aposta; pagar duas vezes é a perda
A parte curta mostrou a leitura antiga depois da espera fixa. O dano vem depois. A pessoa que vê o saldo antigo decide com base nele. A chave de idempotência protege contra a repetição da mesma chamada, e não contra uma decisão nova tomada diante de uma tela errada.

Schultz e outros, ao explicar as opções do MongoDB, usam um caso parecido em uma rede social: perder uma publicação curta é aceitável, porque a pessoa escreve de novo, mas publicar duas vezes é ruim. A receita que sugerem é ler com consistência causal, para que ela saiba com certeza se a publicação entrou [@schultz2019, p. 2074]. O motivo é instrutivo: a garantia serve para que a pessoa **decida bem**, mais do que para mostrar um número bonito.

## A garantia que a rede pode tomar
Existe um limite que nenhum desenho contorna.

::: teorema Ler a própria escrita não combina com responder sempre
Se toda cópia alcançável deve responder a leituras e escritas mesmo isolada das demais, e a pessoa pode passar de uma cópia a outra, então ler a própria escrita não pode ser garantido.
:::
::: demonstracao
Duas cópias, A e B, estão separadas por um corte de rede. Rosa alcança a A e grava $w$. Pela hipótese, A precisa aceitar sem falar com B. Depois a rede de Rosa muda, e ela só alcança a B, que continua isolada da A. A leitura chega à B, que não tem $w$ e não tem como saber dela. Se responder, a garantia se perde. Se esperar, deixa de responder sempre.
:::

O argumento é de Bailis e outros, que chamam de **disponibilidade com aderência** o meio-termo: a garantia volta a ser possível se a pessoa puder continuar falando com a mesma cópia [@bailis2013, seção 5.1.3]. O protocolo não anula o teorema. Ele muda o que acontece no pior caso: em vez de responder errado em silêncio, a cópia B **sabe** que não pode responder, e a tela mostra "atualizando". Terry e outros já diziam isso ao definir "garantia": ou o sistema a cumpre, ou avisa que não consegue [@terry1994, p. 141].

O desvio para a escrita também não escapa. Se Rosa não alcança o líder, ele não existe para ela.

## Depois da troca de líder, o 8 pode ser outro
A numeração supõe um líder. Quando ele cai e uma cópia assume, as escritas que não tinham chegado se perdem, e o líder novo **reusa** os números. O protocolo de Rosa passa a apontar para a escrita de outra pessoa.

```python rodar
lider = [(1, "pix 10"), (2, "pix 15"), (3, "Rosa paga 40")]
copia = lider[:2]
protocolo = lider[-1][0]
print("Rosa recebeu o protocolo", protocolo)

lider = copia + [(3, "Davi paga 5")]
atual = lider[-1][0]
print("só o número:", "atendido" if atual >= protocolo else "atrasado", "|", lider[-1][1])

era_do_protocolo, era_atual = 1, 2
if era_atual != era_do_protocolo:
    print("com a era: o protocolo é de outro líder, conferir a escrita")
```

```svg alt="Dois registros iguais até a posição 2; na era 1 a posição 3 é o pagamento de Rosa, tracejado; na era 2 a posição 3 é o pagamento de Davi" legenda="As duas primeiras posições foram herdadas. O protocolo 3 de Rosa, comparado só pelo número, aponta para o pagamento de Davi."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="16" y="26" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">era 1, líder antigo</text><text x="16" y="136" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">era 2, líder novo</text><rect x="16" y="38" width="74" height="54" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="53" y="72" font-size="20" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="98" y="38" width="74" height="54" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="135" y="72" font-size="20" fill="#14181d" text-anchor="middle" font-weight="700">2</text><rect x="180" y="38" width="200" height="54" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="204" y="72" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">3</text><text x="296" y="71" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">Rosa paga 40</text><rect x="16" y="148" width="74" height="54" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="53" y="182" font-size="20" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="98" y="148" width="74" height="54" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="135" y="182" font-size="20" fill="#14181d" text-anchor="middle" font-weight="700">2</text><rect x="180" y="148" width="200" height="54" rx="4" fill="#17202c" stroke="#c084fc" stroke-width="2" /><text x="204" y="182" font-size="20" fill="#c084fc" text-anchor="middle" font-weight="700">3</text><text x="296" y="181" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">Davi paga 5</text><path d="M172 34V206" stroke="#facc15" stroke-width="3"/><text x="172" y="228" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">corte: 2</text><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">mesmo número, escritas diferentes</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="3s" repeatCount="indefinite" path="M94 94V146"/></circle></svg>
```

O sistema responde "atendido", e o pagamento de Rosa não está lá. É a pior falha desta aula, porque o mecanismo de proteção afirma que está tudo certo.

A documentação do `WAIT` avisa disso com todas as letras: o comando compara só o número da posição e não sabe de qual **linha do tempo** ela veio, e a aplicação que precisa dessa certeza deve conferir por conta própria [@pgwait]. A correção é levar no protocolo um par, a era do líder e a posição. Eras diferentes não se comparam com "maior que": o par antigo pede uma verificação na escrita. Esse é um bom motivo para conferir a existência do pagamento pela chave dele, e não só pela posição.

## A promessa para na fronteira do serviço
O caso de Rosa tem uma pessoa e um banco. Três situações escapam.

**Outra pessoa foi avisada.** Rosa transfere, e o irmão recebe uma notificação. Ele abre a tela, e a cópia dele ainda não tem o depósito. O protocolo está com Rosa. No FlightTracker, o aviso leva junto o protocolo de quem escreveu, e sem ele 0,5% dessas leituras viriam antigas [@shi2020, p. 417-419].

**A permissão mudou antes do conteúdo.** Rosa retira o acesso de um ex-funcionário e depois publica um documento na pasta. Se a verificação usa a lista antiga com o documento novo, ele lê o que não devia. Os autores do Zanzibar chamam isso de problema do novo inimigo, e a solução é guardar o protocolo **junto do documento**: quem verifica o acesso exige uma lista ao menos tão nova quanto o conteúdo [@pang2019, p. 35-36]. Aqui a leitura antiga é falha de segurança. O TAO resolvia casos assim mandando leituras críticas, como as de autenticação, à região principal [@bronson2013, p. 55].

**Um trabalho em segundo plano continua a tarefa.** Um pedido grava e agenda um envio de comprovante, que roda em outra máquina e lê de outra cópia. No Skybridge, há o relato de uma pane em que ações assíncronas não viam o dado do pedido original, tentavam de novo em massa e entupiram as filas [@lyerly2025, p. 187]. O protocolo precisa viajar na mensagem do trabalho.

## O que a prática revelou depois
Shi e outros contam duas surpresas que nenhum artigo teórico previa.

A primeira é a **identidade**. Saber de quem é o protocolo foi mais difícil do que esperavam: há chamadas antes do login, depois do logout, e pessoas que administram contas de empresas [@shi2020, p. 419]. Em um banco, há a pessoa, o procurador, a conta conjunta e o gerente. A qual sessão pertence um pagamento feito pelo procurador?

A segunda é que a garantia virou um **detector de defeitos**. Antes dela, uma leitura antiga sempre podia ser atraso passageiro. Com ela, uma só leitura antiga é erro comprovado. Assim apareceram inconsistências permanentes em caches, índices e até na replicação do banco, escondidas até então no meio das passageiras [@shi2020, p. 419].

::: limite O que pesa contra estes estudos
O FlightTracker, o Skybridge, o TAO e o Zanzibar foram descritos por quem os construiu, em empresas com milhares de máquinas e leituras muito mais numerosas que escritas. Os próprios autores avisam que o custo só se paga quando um protocolo serve a muitas consultas da mesma página [@shi2020, p. 419]. O resultado de Daudjee e Salem, de que a garantia por sessão custa quase o mesmo que nenhuma, vem de **simulação**, com cinco execuções por ponto e carga sintética [@daudjee2006, p. 722]. E ninguém, entre os trabalhos lidos para esta aula, mediu a pessoa: quantas pagam de novo ao ver o saldo antigo, ou o que entendem de "atualizando".
:::

Uma pergunta parecida aparece fora das grandes empresas. Costa, em dissertação na Universidade de Fortaleza, trata bancos replicados em redes móveis de conexão intermitente, em que se lê e escreve em qualquer cópia, e propõe um protocolo sem ponto único de falha que deixa a pessoa escolher o nível de isolamento [@costa2010]. É o cenário de 1994 com outro equipamento, e continua atual para quem paga em um ônibus com sinal ruim.

## "Aqui funcionou": o que cinco testes conseguem dizer
Uma leitura antiga só vira defeito comprovado se alguém acreditar em quem a viu. O hospital veterinário, as pessoas e os números desta cena são fictícios.

O chamado tem três voltas:

**Gislaine, auxiliar da noite:** Registrei o remédio do Bidu às 2h10, abri a ficha na sala ao lado e não estava lá. Registrei de novo. Agora há duas doses na ficha, e eu dei uma.

**Ramiro, suporte:** Testei cinco vezes, gravou e apareceu em todas. Não reproduzido. Orientar a usuária a não clicar duas vezes.

**Gislaine:** Eu não cliquei duas vezes.


Ramiro foi cuidadoso. Repetiu cinco vezes, coisa que muita gente não faz. Falta perguntar o que cinco acertos provam. Use a lei de atraso inventada na parte "Veja rodar": 98% das escritas aparecem em 0,1 segundo em média, e 2% demoram 5 segundos em média. Quem testa abre a ficha uns 2 segundos depois de gravar.

```python rodar
from math import exp


def falta(t):
    return 0.98 * exp(-t / 0.1) + 0.02 * exp(-t / 5)


chance = falta(2)
print(f"uma tentativa ver o defeito: {chance:.1%}")
print(f"cinco testes sem ver nada:   {(1 - chance) ** 5:.0%}")
voltas = 400
print(f"casos por noite em {voltas}:       {voltas * chance:.1f}")
```

Com o defeito **presente**, cinco testes passam limpos em 93% das vezes. E, em 400 voltas à ficha por noite, ele aparece umas cinco. O teste de Ramiro quase não distingue os dois mundos. Além disso, ele gravou e leu no mesmo computador, e Gislaine trocou de sala. Se a sala ao lado lê de outra cópia, os dois nem fizeram a mesma experiência.

Mona Erfani Joorabchi e colegas juntaram 32 mil relatos marcados como não reproduzidos, em seis repositórios de software. Eram 17% de todos, em média. Dos que acabaram consertados, os autores olharam 120, e 66% tinham sido reproduzidos, sim, em algum momento [@joorabchi2014]. Lemos o resumo, e ele trata de relatos entre quem desenvolve, e não de suporte a uma clínica. Para a cena, fica uma leitura modesta: **"não reproduzido" descreve o teste, e não a pessoa que relatou**.

### Quem precisa provar o quê
Gislaine responde pela dose. Às 7h, a veterinária da manhã viu duas linhas com o nome dela e perguntou, diante do tutor do cachorro, se tinha dado o dobro. Ela não tinha. A ficha dizia que sim, e a palavra dela valia menos do que a ficha.

Ramiro fecha 40 chamados por dia e é medido por isso. No ano passado, a maioria dos registros dobrados era mesmo clique duplo. A hipótese dele nasceu de casos reais.

Noêmia coordena a clínica. O medo dela é a madrugada em que alguém **não** registra de novo, confia na ficha vazia e aplica outra dose. Há um precedente grave na medicina humana. Nos acidentes com a máquina de radioterapia Therac-25, nos anos 1980, um defeito do programa fazia a tela indicar que a dose não tinha saído. Quem operava repetia, e a dose já tinha saído [@elish2019, p. 51]. A causa era outra, e o dano também. A forma é a desta aula: a tela diz que não aconteceu, e uma pessoa responsável age de acordo.

### O que fazer até a garantia chegar
A garantia completa, com a versão devolvida no comando e exigida em todas as telas, leva seis semanas. Até lá, há três respostas possíveis.

- **Papel ao lado do computador.** Funciona amanhã. Cobra tempo de quem já está sozinha à noite e cria um terceiro lugar para conferir.
- **Bloquear a segunda dose igual em menos de quatro horas.** Evita a linha dobrada. E trava a auxiliar no dia em que a segunda dose for mesmo necessária.
- **Perguntar em vez de bloquear.** A gravação responde na hora com a ficha já atualizada. Uma segunda dose igual, consultada no banco de escrita, abre a pergunta: "você registrou esta dose às 2h10. É outra aplicação?".

Noêmia escolheu a terceira. Ela custa uma leitura a mais na escrita por dose, e um toque a mais para quem aplica de verdade a segunda. E deixa um buraco, que ela mandou escrever no aviso do plantão: quem só **abre** a ficha em outra sala ainda pode vê-la velha por alguns segundos. O chamado foi reaberto, com um campo novo para o suporte: "em que computador gravou, em qual leu, e quanto tempo depois?".

Faltava a ficha do Bidu. A segunda linha foi anulada, com o motivo: "registro repetido por atraso da tela; uma dose aplicada". E Ramiro escreveu a Gislaine.

::: exercicio Reabra um chamado que você fechou errado
Você respondeu "não reproduzido" e agora sabe que o seu teste não podia ver o defeito. Escreva a mensagem a quem relatou, em até cinco frases.
:::
::: solucao
Uma versão: "Gislaine, reabri o seu chamado. Você relatou certo: a sala ao lado lê de uma cópia que às vezes demora, e eu testei no mesmo computador. Também sugeri que você tinha clicado duas vezes, sem ter como saber, e isso eu retiro. A ficha do Bidu já mostra uma dose só. A partir de hoje, a tela pergunta antes de gravar a segunda; se a ficha aparecer vazia outra vez, me mande a sala e a hora."

**Correção, de 0 a 5.** Diz com clareza que o relato estava certo (1). Explica por que o teste não viu (1). Retira a suposição sobre a pessoa, e não só o diagnóstico (1). Conserta o registro que ficou contra ela (1). Pede o dado que ajuda da próxima vez, sem transferir a ela o trabalho de provar (1). Perde ponto quem escreve "pedimos desculpas por eventuais transtornos".
:::

**Um degrau acima.** Uma principal conta quantos chamados foram fechados como "não reproduzido" nos últimos três meses e procura neles as palavras "sumiu", "voltou" e "dobrou". É uma medida barata de leitura antiga, e já está paga. Uma diretora percebe que a meta de chamados fechados por dia ensinou a equipe a encerrar a dúvida no ponto em que ela fica cara. O que ela mede no suporte decide em quem a empresa acredita.

# agora
## Exercícios, da tela do app à prova
Tente antes de abrir a solução. Os números são inventados.

::: exercicio O que a tela aceita
O app de Rosa gravou a versão 8 e já mostrou a versão 9. Chegam, nesta ordem, respostas com as versões 7, 8, 9, 11 e 10. Quais a tela mostra? Qual garantia cada recusa protege?
:::
::: solucao
Mostra a 9 e a 11. A 7 falha nas duas garantias: não tem a escrita dela e é anterior ao que já viu. A 8 tem a escrita, e seria um passo atrás em relação à 9. A 10 chega depois da 11 e também seria um passo atrás. A 9 repetida pode ser aceita, porque a garantia proíbe voltar e permite ficar no lugar.
:::

::: exercicio Dimensionar a espera e o desvio
O atraso da cópia é exponencial com média de 80 milissegundos. As pessoas voltam à tela 50 milissegundos depois de gravar. O teto é de 200 milissegundos. Calcule a chance de leitura antiga sem protocolo, a fração que desvia e a espera média. Com 8.000 leituras por segundo, 10% logo após uma escrita, quantas desviam por segundo? E com a cópia parada? O líder tem folga para 300.
:::
::: solucao
Com $G(t) = e^{-t/80}$, em milissegundos: sem protocolo, $G(50) = 53{,}5\%$ das leituras vêm antigas. Desviam $G(250) = 4{,}4\%$. A espera média é a área entre 50 e 250, isto é, $80\,(0{,}5353 - 0{,}0439) = 39{,}3$ milissegundos.

São 800 leituras por segundo logo após uma escrita. Em dia normal desviam 35. Com a cópia parada, desviam as 800, e o líder só tem folga para 300. O limite de desvio precisa existir e ficar abaixo de 300. As outras 500 recebem "atualizando", com a confirmação do pagamento na tela, que não depende do saldo.
:::

::: exercicio Uma história que quebra só uma
Escreva a menor história de uma sessão que respeita ler a própria escrita e viola a leitura monotônica. Depois, uma que faz o contrário. Use $w_n$ para a escrita de número $n$ e $r[p]$ para uma leitura respondida na posição $p$.
:::
::: solucao
Viola só a monotônica: $r[1],\, r[0]$. Não há escrita da sessão, então nada a cobrar da primeira garantia. São duas leituras, o mínimo possível, porque voltar atrás exige um antes e um depois. Se a história precisar conter uma escrita: $w_2,\, r[3],\, r[2]$.

Viola só a da própria escrita: $w_2,\, r[1]$. Há uma única leitura, e com uma só ninguém volta atrás. Um teste que faz uma escrita e uma leitura nunca encontrará o primeiro defeito.
:::

::: exercicio Escolher o lugar do protocolo
Para cada caso, diga onde guardar o protocolo e o que acontece se ele se perder: (a) a tela de saldo logo após o pagamento, no mesmo aparelho; (b) Rosa paga no celular e abre o notebook; (c) a gerente abre a conta de Rosa a pedido dela, por telefone; (d) o comprovante por correio, gerado em segundo plano.
:::
::: solucao
(a) No app. Se o app reinicia, a primeira leitura pode vir antiga; guardar no armazenamento do aparelho resolve. (b) No servidor, por pessoa. Se o serviço falha, há duas escolhas: mostrar com a hora do dado ou recusar. (c) A gerente está em outra sessão. Rosa pode ditar o número do pagamento, e a tela da gerente consulta **aquele pagamento** na escrita, em vez de esperar que o saldo da cópia sirva. (d) Na mensagem que agenda o trabalho. Se ele se perde, o trabalho deve ler da escrita: roda uma vez e não tem ninguém esperando, então pode pagar o preço.
:::

::: exercicio Sobreviver à troca de líder
O protocolo passa a ser o par (era, número). A cada troca, o líder novo publica o **corte**: a última posição que herdou da era anterior. Defina quando uma cópia da era atual pode responder "contida", "atrasada" ou "perdida", e prove que nenhuma resposta "contida" é falsa. Suponha que os cortes não são apagados e que toda cópia que responde já descartou o que passou do corte.
:::
::: solucao
Seja o protocolo $(e, n)$, a era atual $E$ e o corte $k_i$ de cada era $i < E$. Se $n > k_i$ para algum $i$ com $e \le i < E$, a resposta é "perdida". Senão, é "contida" quando a posição $p \ge n$, e "atrasada" nos outros casos.

*Prova.* A escrita $w$ foi feita na era $e$, na posição $n$. Afirmo que, se $n \le k_i$ para todo $i$ de $e$ a $E-1$, então $w$ ocupa a posição $n$ na sequência da era $E$. Por indução: vale na era $e$, por definição. Se vale na era $i$, o líder da era $i+1$ herdou exatamente as posições até $k_i$ da sequência da era $i$, e como $n \le k_i$, herdou $w$ na posição $n$. Posições herdadas não são reescritas, então vale na era $i+1$. Uma cópia da era $E$ em $p \ge n$ aplicou todas as posições até $p$, e entre elas $w$.

*O outro lado.* Se $n > k_i$ na primeira troca em que isso ocorre, $w$ existia na sequência da era $i$ e não foi herdada. Qualquer coisa na posição $n$ dali em diante é outra escrita. "Perdida" é verdade, a não ser que alguém a tenha refeito com outro número. Por isso a mensagem à pessoa sai de uma busca pela chave do pagamento.

```python rodar
cortes = {1: 7, 2: 12}
ERA_ATUAL = 3


def situacao(era, numero, posicao):
    for e in range(era, ERA_ATUAL):
        if numero > cortes[e]:
            return "perdida na troca, avisar"
    return "contida" if posicao >= numero else "atrasada, esperar"


for protocolo in ((1, 7), (1, 8), (2, 10), (3, 15), (3, 18)):
    print(protocolo, situacao(*protocolo, posicao=15))
```
:::

::: exercicio Um verificador de histórias
Escreva um programa que recebe o registro das operações de uma sessão, com a versão vista em cada leitura, e aponta as violações das duas garantias de leitura. Use-o para mostrar que a resposta depende de quem é a sessão. O que um resultado limpo prova?
:::
::: solucao
```python rodar
historia = [
    ("celular", "grava", 8),
    ("celular", "le", 8),
    ("notebook", "le", 7),
    ("notebook", "le", 9),
    ("celular", "le", 8),
]


def defeitos(historia, sessao_de):
    gravou, viu, achados = {}, {}, []
    for ordem, (aparelho, acao, versao) in enumerate(historia, 1):
        s = sessao_de(aparelho)
        if acao == "grava":
            gravou[s] = max(gravou.get(s, 0), versao)
            continue
        if versao < gravou.get(s, 0):
            achados.append(f"passo {ordem}: não viu a própria escrita")
        if versao < viu.get(s, 0):
            achados.append(f"passo {ordem}: voltou no tempo")
        viu[s] = max(viu.get(s, 0), versao)
    return achados


for nome, sessao_de in (("aparelho", lambda a: a), ("pessoa", lambda a: "Rosa")):
    print(f"sessão por {nome}:", *(defeitos(historia, sessao_de) or ["nenhum defeito"]), sep="\n  ")
```

O mesmo registro não tem defeito se a sessão é o aparelho, e tem três se a sessão é Rosa. A definição da sessão precisa estar escrita antes do teste.

Um resultado limpo prova que **aquela** história respeitou as garantias. Não prova que o sistema as respeita. Para procurar defeitos, provoque-os: pare a cópia, troque o líder, mude a pessoa de cópia entre a escrita e a leitura. E use versões numeradas por escrita, porque dois valores iguais (100, depois 100 de novo) escondem um passo atrás.
:::

## Um roteiro de pesquisa: o que a pessoa faz diante do saldo antigo
Os trabalhos desta aula medem leituras. Este mede decisões, em pequena escala.

**Pergunta.** Depois de pagar, a forma como a tela trata o atraso muda a chance de a pessoa pagar de novo?

**Desenho.** Um protótipo sem dinheiro real e três telas sorteadas entre participantes: saldo antigo sem aviso, saldo antigo com a hora do dado, e "pago, saldo atualizando". Cada pessoa vê uma só. A tarefa é pagar uma conta e dizer o que faria em seguida.

**Tamanho.** Para distinguir 40% de 15% com 5% de erro e 80% de poder, a conta usual pede cerca de 49 pessoas por grupo. As duas proporções são palpites. Faça um piloto antes.

**Análise.** Diferença entre proporções com intervalo de confiança. Registre a hipótese e a regra de parada antes de coletar.

**Ameaças.** Pagar em um protótipo não dói, e as pessoas tendem a responder o que parece certo. Quem aceita participar pode ter mais prática com aplicativos do que a clientela real. Recrute também quem usa leitor de tela e quem tem pouca familiaridade digital, porque um aviso que só aparece em cor não chega a todos.

**Ética.** Consentimento, nenhum dado bancário, e a revisão ética que a sua instituição exige para pesquisa com pessoas.

**O que mudaria a conclusão.** Se a hora do dado reduzir a repetição tanto quanto o "atualizando", a solução mais barata serve para mais telas do que esta aula supõe.

# lembrar
## O debate: qual é a promessa padrão?
Todos os autores aceitam que a leitura eventual pura é pouca coisa para quem usa um aplicativo. Eles discordam sobre o que oferecer por padrão.

**Ler a própria escrita, por pessoa.** Shi e outros rejeitam garantias mais fortes porque obrigariam uma cópia alguns segundos atrasada a recusar quase tudo, e rejeitam o limite de idade sozinho porque ele não garante que a pessoa veja o que fez [@shi2020, p. 409]. Funciona quando o incômodo principal é a pessoa não se reconhecer na tela.

**As duas promessas juntas.** Cinco anos depois, na mesma empresa, Lyerly e outros apontam o que ficou de fora: escritas de outras pessoas e de processos automáticos, a leitura em outra região, e o trabalho de integrar cada serviço novo. A resposta foi somar um limite de 2 segundos para todos [@lyerly2025, p. 189]. Funciona quando a tarefa envolve mais de uma pessoa.

**Nenhuma promessa parcial.** Yang e outros preferem que a cópia sempre leia o atual, e citam o motivo que esta aula conhece: quem acabou de pagar e vê o pedido em aberto [@yang2023, p. 3754]. Funciona dentro de um centro de dados.

A nota de 2020 já dizia que oferecer a leitura da própria escrita e o limite de idade ao mesmo tempo seria interessante e viável [@shi2020, p. 409]. O percurso sugere uma leitura, que é desta aula: a garantia por sessão é o primeiro degrau porque é a que a pessoa consegue **notar sozinha**. O limite de idade vem depois, porque quem percebe a falta dele é outra pessoa.

## Que promessa fazer em cada caso
| Situação | Promessa | Como | Se não der |
|---|---|---|---|
| Rosa volta ao saldo depois de pagar | própria escrita e não voltar atrás | versão devolvida no comando, teto de 300 ms | "pago, saldo atualizando" |
| Rosa abre o notebook | a mesma, por pessoa | protocolo guardado no servidor | saldo com a hora do dado |
| O irmão recebe o aviso do depósito | ver o que o aviso anuncia | protocolo dentro do aviso | o aviso mostra o valor, sem depender do saldo |
| A gerente consulta a conta | limite de idade | pulso e rodízio, da aula de réplica | hora do dado |
| O sistema decide um limite de crédito | valor atual | leitura no líder | recusar |
| Alguém perde um acesso | permissão ao menos tão nova quanto o conteúdo | protocolo guardado com o conteúdo | negar |

As duas últimas linhas falham fechadas: sem certeza, a resposta é não. As quatro primeiras falham informando. A diferença está no dano, e não na tecnologia.

## O que ainda está em aberto
::: aberto A sessão da pessoa entre regiões
O FlightTracker depende de manter cada pessoa em uma região. Os autores planejavam mover a sessão junto com ela [@shi2020, p. 419]. O trabalho de 2025 registra que, por padrão, a garantia ainda vale só dentro da região, porque buscar o protocolo em outra acrescentaria espera demais a cada página [@lyerly2025, p. 189].

**Como investigar.** Comparar três desenhos em simulação com atrasos medidos entre regiões: protocolo no aparelho, protocolo que muda de casa com a pessoa, e protocolo copiado para todas.

**Dado.** Registros de troca de região por pessoa, sem identificação.

**Ameaça.** A frequência de troca varia muito entre viajantes, redes móveis e desvios por falha, e a média esconde os três.

**O que mudaria a conclusão.** Se quase toda troca vier de desvio por falha, o caso raro é também o pior momento, e o protocolo no aparelho ganha força.
:::
::: aberto Consertar um total sem recalcular tudo
Quando a consulta devolve uma lista, dá para achar a escrita que falta e acrescentá-la. Quando devolve só uma contagem ou uma soma, o sistema detecta que está velha e não sabe o que somar [@shi2020, p. 416-419]. O total do dia no painel é desse tipo.

**Como investigar.** Guardar, com cada total, a posição até onde ele foi calculado, e aplicar por cima as escritas do protocolo que vieram depois. Medir para quais operações isso dá o valor exato.

**Ameaça.** Somas aceitam esse conserto. Máximos com remoção e contagens de itens distintos, não.

**O que mudaria a conclusão.** Se a maior parte dos totais usados em telas for soma ou contagem simples, o conserto local cobre quase tudo.
:::
::: aberto Verificar a garantia em produção
A garantia por pessoa transformou leitura antiga em defeito comprovado e revelou inconsistências permanentes [@shi2020, p. 419]. O método usado em 2015 amostrava objetos, e por isso não alcança garantias que dependem de vários objetos ao mesmo tempo [@lu2015, p. 3].

**Como investigar.** Amostrar **pessoas** em vez de objetos, guardar todas as operações delas por um período curto e passar o verificador do último exercício.

**Ameaça.** A amostra por pessoa guarda comportamento individual. É dado pessoal, e precisa de base legal, prazo e proteção.

**O que mudaria a conclusão.** Se as violações se concentrarem em poucos tipos de tela, a proteção pode ser dirigida a elas.
:::

## O que levar para a próxima tela
Escreva a promessa com sujeito: **quem** vê o quê, **depois** de quê. Devolva o número na resposta do comando, junto com a era do líder. Junte protocolos pelo maior, nunca pelo último que chegou. Dê um teto à espera e outro ao desvio. E, quando não puder cumprir, diga isso na tela, porque a pessoa decide com o que vê.
