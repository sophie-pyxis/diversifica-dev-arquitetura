# ideia
## "Congelar" é uma palavra para quatro decisões
Na primeira passada, o dia crítico virou janela: a mudança ocupa também os dias em que alguém observa o resultado. Fica uma pergunta que a folha de Caio não fazia: **proteger o dia de quê?** As empresas usam a mesma palavra, congelamento, para motivos diferentes, e cada motivo pede uma regra diferente.

Audris Mockus e colegas, ao descrever como a Meta trata o assunto, contam que a prática é muito usada e quase ausente da literatura científica [@mockus2025, p. 211:1]. O texto deles e o de outra equipe da mesma empresa permitem separar os motivos [@mockus2025, p. 211:12-13; @abreu2025].

| Motivo | O que se teme | Regra que combina | Erro comum |
|---|---|---|---|
| Muita gente usando | A mesma falha atinge mais pessoas | Segurar o que toca o caminho mais usado naquele dia | Segurar também o que ninguém usa |
| Pouca gente para consertar | A falha dura mais, porque a equipe está fora | Segurar mudanças sem autora ou autor de plantão | Achar que vale só para o pico |
| Um evento único | Aquela função específica precisa funcionar | Parar só ela, por horas | Parar a empresa inteira |
| Uma versão sendo estabilizada | O que se testa muda enquanto se testa | Parar de juntar novidades à versão | Usar a regra em quem publica todo dia |

Na Black Friday, a Meta alega os dois primeiros ao mesmo tempo: menos gente disponível e muito mais uso [@abreu2025]. No fim de semana comum, só o segundo. Um banco brasileiro no quinto dia útil tem o primeiro com força e o segundo quase nada, porque a equipe está toda lá. **Se o motivo é o segundo, dá para resolver com escala de plantão, e não com calendário.**

::: definicao Dia crítico, janela e congelamento, nesta aula
Um **dia crítico** para um serviço é um dia em que a mesma falha causa um dano bem maior que o de um dia comum, por atingir mais gente, por durar mais ou por não ter segunda chance. A **janela** de uma mudança vai da entrada até a hora em que a equipe deixa de observá-la de perto. O **congelamento** é a regra que diz que mudanças não entram quando a janela tocaria um dia crítico, com três informações: quais serviços, quais tipos de mudança e quem abre exceção.
:::

A definição é da aula, e a palavra "serviço" faz trabalho nela. Não existe dia crítico do banco. Existe dia crítico do pagamento, da folha, da abertura de contas. A abertura de contas talvez não tenha nenhum.

## Fechamento, pagamento e pico pedem proteções diferentes
O objetivo desta aula junta três palavras, e elas falham de modos diferentes.

**O fechamento** é sensível à **consistência**. Pouca gente olha o aplicativo às 23h do dia 31, e mesmo assim é uma péssima hora para trocar o cálculo de juros. O banco soma o mês com uma regra só. Se metade das contas foi calculada antes da mudança e metade depois, o total não tem explicação. O dano não aparece em falhas por minuto. Aparece dias depois, na conferência, e às vezes exige refazer o mês. Existem três relógios: o fechamento do dia, o do mês e o do ano. Uma mudança que atravessa a meia-noite já cruzou o primeiro.

**O pagamento** é sensível ao **prazo**. O dinheiro precisa chegar hoje. Uma hora de atraso às 10h se recupera até a noite. Às 22h do último dia, não.

**O pico** é sensível à **carga**. O que quebra é a capacidade, e quem sofre são todos, inclusive quem não recebeu salário nenhum.

O mesmo dia pode ser os três. O quinto dia útil é pagamento e pico. O último dia útil do mês é fechamento e, para muitos, pagamento. Escreva na folha qual dos três está protegendo, porque a lista do que para muda: no fechamento, param as mudanças de cálculo e de estrutura dos dados; no pagamento, as do caminho do dinheiro; no pico, as que gastam capacidade.

## A palavra vem do tempo em que a versão viajava em fita
A prática é mais velha que a internet. Quando uma versão saía de anos em anos, gravada em uma mídia ou dentro de um aparelho, corrigi-la depois era caríssimo ou impossível. Fazia sentido parar de mexer e só testar. No Linux, o período de estabilização durava em média 62 dias, segundo um levantamento que o grupo da Meta cita. Com serviços que publicam a toda hora, esse sentido perdeu o objeto. O grupo observa que, na Meta, o congelamento passou a ser marcado pelo calendário do mundo, e não pela maturidade da versão [@mockus2025, p. 211:3 e 211:18].

A mudança de sentido importa em uma migração. No sentido antigo, congelar **melhora** o que foi congelado, porque o tempo é usado para testar. No novo, congelar só **adia**. A mudança que espera na fila não fica melhor sozinha. Quem conta com o primeiro efeito e pratica o segundo se surpreende em janeiro.

O setor elétrico brasileiro usa o sentido novo sem usar a palavra. Nos fins de semana de votação de 2026, o operador do sistema bloqueou as manutenções com risco de corte, da madrugada de sábado à manhã de segunda, pediu equipes de sobreaviso e operou com fluxos menores [@ons2026]. Repare que são três medidas. Parar de mexer é só a primeira.

## Quatro nomes parecidos
- **Janela de manutenção** é a hora em que é **permitido** mexer, em geral de madrugada. O congelamento é o contrário: o período em que não é. Um serviço que nunca fecha não tem a primeira e ainda pode precisar do segundo.
- **Calendário de mudanças** é a lista de tudo o que vai mudar e quando. Serve para achar colisões. O calendário de dias críticos é a camada de baixo, sobre a qual aquela lista é desenhada.
- **Marco do projeto** é uma data que alguém prometeu. O dia crítico é uma data que ninguém escolheu. Quando os dois caem juntos, o marco é que deve andar.
- **Pausa de capacidade** é parar de criar carga artificial, como cópias em massa e relatórios pesados. Muitas vezes ela protege mais que parar mudanças, e quase nunca está na folha.

## O que fica nas aulas vizinhas
Decidir se os números permitem subir a onda é assunto de [aula:gateonda]: aqui, a onda está aprovada, e o dia é que não serve. A folga de máquina para copiar dados sem atrapalhar está em [aula:capacidademig]. A volta, em [aula:corte]. O caso dos incidentes que se repetem, em [aula:itil]. A primeira hora de uma crise, em [aula:primeirahora]. Os números do regulador britânico sobre mudanças grandes e pequenas já foram contados em [aula:bigbang]; aqui entram os das mudanças de emergência.

# imagine
## A floricultura fecha; o banco, não
**Onde acerta.** O dia da obra e os dias de adaptação são coisas diferentes, e o cliente encontra os segundos. O pico também é conhecido com um ano de antecedência. Decidir na quinta-feira é escolha, e não azar.

**Onde engana.** A floricultura pode trocar o balcão em uma semana de fevereiro, com a porta fechada. Um banco com pagamento instantâneo não tem semana de fevereiro. A cada mês voltam a folha, o vencimento dos impostos e o fechamento. O calendário de uma loja tem poucas datas cercadas de espaço. O de um banco é uma cerca com alguns buracos, e a próxima parte mede os buracos.

**O que esconde.** A dona da loja decide sozinha e trabalha no balcão no domingo. No banco, quem escolhe os dias parados não é quem passa a véspera de Natal de plantão, nem quem teve a correção adiada para janeiro. A pergunta "quem espera?" precisa estar na folha ao lado de "o que protegemos?".

# preveja
## "No pico, o dano é dez vezes maior": meça antes de repetir
Peça a três pessoas um palpite sobre quanto o movimento cresce no dia mais cheio. A resposta costuma vir em múltiplos de cinco ou dez. O Pix tem números públicos, e eles surpreendem.

Em 2025, o sistema do Banco Central liquidou em média 225 milhões de operações nas sextas-feiras e 148 milhões nos domingos [@bcbspi2025, p. 14]. O dia mais forte da semana tem **1,5 vez** o mais fraco. Agora por hora, no mesmo relatório: das 18h às 19h passam 13,3 milhões; das 4h às 5h, 1,1 milhão [@bcbspi2025, p. 14]. A hora cheia tem quase **13 vezes** a vazia.

Conclusão desconfortável para quem faz calendários: **para reduzir o número de pessoas atingidas, a hora vale muito mais que o dia.** Entrar às 5h de uma sexta expõe menos gente que entrar às 18h de um domingo.

A história tem outro lado, e ele impede a solução fácil de fazer tudo de madrugada. Às 4h, a equipe está com sono, o fornecedor não atende e o defeito que só aparece com carga não aparece. Ele espera o movimento da manhã. O livro de exercícios do Google faz o mesmo aviso: defeitos de desempenho costumam surgir só com carga pesada, e liberar fora do pico provavelmente não os provoca [@canario2018]. A saída usual é entrar em hora de movimento médio, com gente acordada, e para poucos: 1% ao meio-dia expõe menos que 100% às 4h.

::: limite O que a média não conta
São médias do sistema central, que liquida entre instituições. O recorde do Pix como um todo é maior e usa outra contagem: 331,3 milhões em 18 de dezembro de 2026 [@agenciabrasil2026]. Não divida um número pelo outro. E dentro de um banco com muitos salários, o quinto dia útil pode pesar bem mais que 1,5. Meça o seu.
:::

## Então por que proteger o dia?
Se o volume cresce tão pouco, o calendário precisa de um motivo melhor que "tem mais gente". Existem três, e nenhum é volume.

**A falha provocada pela própria carga.** Perto do limite, 20% a mais de pedidos não causam 20% a mais de espera, e sim uma fila que não acaba. A conta está em [aula:capacidademig] e em [aula:fila]. Haryadi Gunawi e colegas juntaram 597 quedas públicas de 32 serviços de internet, entre 2009 e 2015. Das 242 com causa informada, 54 envolviam atualização e 31 envolviam carga [@gunawi2016, p. 5-6]. São causas que se somam: um serviço enfraquecido pela primeira cai com a segunda.

**O dano que não espera.** Quem recebe hoje para pagar hoje perde o prazo. Arna Olafsson e Michaela Pagel, com dados de um aplicativo de finanças pessoais, viram que o gasto sobe quando a renda chega, em todas as faixas de renda [@olafsson2018]. No dia do pagamento, a falha encontra a pessoa no momento em que ela precisa do dinheiro.

**A causa confundida.** Se algo quebra em um dia comum, a mudança de ontem é a primeira suspeita. No pico, há duas suspeitas, e a investigação dobra. A primeira passada mostrou isso ao ler a mudança C.

## "Se nada mudou, nada quebra"
O palpite mais caro sobre congelamentos é o de que eles garantem um período calmo. Em 4 de janeiro de 2021, primeiro dia útil do ano para muita gente, o Slack caiu. A equipe desfez as mudanças do dia, e elas não eram a causa. O que tinha mudado era o **uso**. Nas festas, o tráfego é o menor do ano. Na primeira segunda-feira, todos voltam com a memória local vazia e pedem mais dados que o normal. Nas palavras da empresa, vai-se do dia mais quieto a um dos maiores da noite para o dia. Uma peça de rede do fornecedor não cresceu no ritmo necessário, e os painéis de monitoramento dependiam da mesma peça [@nolan2021].

A lição para o calendário é dura: **o primeiro dia depois do feriado também é um dia crítico, e ninguém o põe na lista**, porque nenhuma lei o cria. A empresa decidiu pedir aumento prévio de capacidade ao fornecedor no fim das festas seguintes [@nolan2021].

## Quatro dias de observação pegam metade
Caio dizia que o defeito aparece no terceiro dia. Quanto aparece até o quarto? Elijah Adejumo e colegas acompanharam 25.579 alterações do Kubernetes, um sistema aberto usado em nuvem. Contando a partir do dia em que a alteração foi incorporada, 50% a 58% dos problemas foram achados na primeira semana, 72% em três semanas e cerca de 88% em dois meses [@adejumo2026, p. 6].

Um projeto aberto não é um banco, e boa parte daqueles problemas foi achada antes de chegar a alguém de fora. Ainda assim, a ordem de grandeza desmonta a ideia de janela completa. Quatro dias pegam os defeitos que gritam. Os que sussurram, como o arredondamento e a tarifa cobrada a menos, atravessam qualquer janela razoável. A próxima parte mostra por que alongar a janela não resolve.

# rodar
## 2027 no papel: 37 dias críticos e poucos buracos
A reunião da primeira passada tinha três datas. Um banco de varejo tem mais. Vamos marcar o ano de 2027 inteiro com quatro regras simples, válidas para o serviço de pagamentos: o quinto dia útil; o dia 20, ou o dia útil anterior; o último dia útil do mês, pelo fechamento; e a Black Friday com a primeira parcela do 13º. Cada dia crítico para junto com a véspera, como no calendário de três níveis.

O programa conta em quantos dias úteis uma mudança pode **começar** sem que a janela de observação toque um dia parado.

```python rodar
from datetime import date, timedelta

UM = timedelta(days=1)
FERIADOS = {
    (1, 1),
    (3, 26),
    (4, 21),
    (5, 1),
    (9, 7),
    (10, 12),
    (11, 2),
    (11, 15),
    (11, 20),
    (12, 25),
}


def util(d, sabado=False):
    limite = 6 if sabado else 5
    feriado = (d.month, d.day) in FERIADOS
    return d.weekday() < limite and not feriado


def quinto(mes):
    d = date(2027, mes, 1)
    n = util(d, sabado=True)
    while n < 5:
        d += UM
        n += util(d, sabado=True)
    return d


def recua(d):
    while not util(d):
        d -= UM
    return d


def criticos():
    dias = {date(2027, 11, 26), date(2027, 11, 30)}
    for mes in range(1, 13):
        fim = date(2027 + mes // 12, mes % 12 + 1, 1) - UM
        vinte = date(2027, mes, 20)
        dias |= {quinto(mes), recua(vinte), recua(fim)}
    return dias


def livres(observar):
    parados = criticos() | {d - UM for d in criticos()}
    ano = [date(2027, 1, 1) + UM * i for i in range(365)]
    uteis = [d for d in ano if util(d)]
    bons = [d for d in uteis if not any(d + UM * i in parados for i in range(observar + 1))]
    return len(bons), len(uteis)


print("dias críticos no ano:", len(criticos()))
for observar in (0, 2, 4, 7, 12):
    bons, uteis = livres(observar)
    print(f"observar mais {observar:>2} dias: {bons:>3} de {uteis} dias úteis servem")
```

Leia a coluna do meio de cima para baixo. Sem observar nada, sobram 187 dias, três em cada quatro. Com os quatro dias de observação da aula, sobram 94, ou 37%. Com uma semana, 42. **Com doze dias, nenhum.** Não existe em 2027 uma janela de treze dias corridos que escape de todas as datas.

```svg alt="Barras que caem: 187 dias sem observação, 135 com dois dias, 94 com quatro, 42 com sete e nenhum com doze, de um total de 254 dias úteis" legenda="Cada barra conta os dias em que uma mudança pode começar sem que a janela toque um dia parado. Em amarelo, os quatro dias usados na aula."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Dias que servem para começar, 2027</text><path d="M34 60H388" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><text x="388" y="54" font-size="15" text-anchor="end" fill="#a9b7c6">254 dias úteis</text><rect x="48" y="104.8" width="46" height="125.2" rx="4" fill="#34d399"/><text x="71" y="97.8" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">187</text><text x="71" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><rect x="118" y="139.6" width="46" height="90.4" rx="4" fill="#34d399"/><text x="141" y="132.6" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">135</text><text x="141" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><rect x="188" y="167.1" width="46" height="62.9" rx="4" fill="#facc15"/><text x="211" y="160.1" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">94</text><text x="211" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><rect x="258" y="201.9" width="46" height="28.1" rx="4" fill="#34d399"/><text x="281" y="194.9" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">42</text><text x="281" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><rect x="328" y="228.0" width="46" height="2.0" rx="4" fill="#34d399"/><text x="351" y="221" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">0</text><text x="351" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">dias de observação depois da mudança</text></svg>
```

Esse resultado muda a conversa. A pesquisa citada acima diz que muitos defeitos demoram três semanas ou mais. O calendário diz que não há três semanas livres. As duas coisas são verdade, e por isso o calendário **não pode** ser a defesa principal contra o defeito lento. Contra ele servem a conferência diária, em [aula:reconciliar], e a volta que continua aberta depois do pico, em [aula:corte].

::: limite O calendário do programa é simplificado
Usamos os feriados nacionais e a Sexta-Feira da Paixão, e ignoramos Carnaval, Corpus Christi e feriados de cidade e estado. O quinto dia útil conta o sábado, pela regra explicada na próxima parte. Um banco de verdade acrescenta datas e retira outras. O formato da curva, que despenca quando a observação cresce, resiste a essas trocas.
:::

## Separar por serviço devolve os dias
O número assustador saiu de uma escolha escondida: tratamos "o banco" como um serviço só, com todas as datas de todo mundo. Rodamos o mesmo programa com a lista de cada serviço. A divisão das datas é da aula, para mostrar o efeito.

| Serviço protegido | Datas no ano | Livres com 4 dias | Livres com 12 dias |
|---|---|---|---|
| Tudo junto | 37 | 37% | 0% |
| Entrada de salários e 13º | 14 | 76% | 50% |
| Impostos e guias | 12 | 80% | 54% |
| Fechamento do mês | 12 | 79% | 54% |
| Compras no cartão | 3 | 96% | 92% |

Nenhuma data deixou de ser protegida. Cada uma passou a parar só o que falharia nela. A equipe do cartão, que esperava em dois de cada três dias por causa do dia do imposto, quase não espera mais. E a janela de doze dias, impossível para o banco inteiro, cabe em metade do ano para a folha.

Há uma condição, e ela é de arquitetura. **Separar o calendário só vale se os serviços falham separados.** Se cartão, folha e impostos usam o mesmo banco de dados e o mesmo programa, uma mudança no cartão derruba a folha, e a linha de cima da tabela é a única honesta. O calendário revela, em dias perdidos, quanto custa a mistura. É um argumento para a diretoria que poucas propostas de separação de sistemas conseguem apresentar: "esta divisão nos devolve cem dias por ano".

## Cinco regras diante dos mesmos picos
Quanto cada regra protege? Depende de números que só a sua empresa tem. O programa abaixo usa números **inventados** para comparar formas de calendário, e o que interessa é a ordem entre elas, e não o valor.

São 90 dias, com 3 mudanças prontas por dia. Cada mudança tem 1,6% de chance de trazer um defeito, a média que o regulador britânico achou em 2019. O defeito aparece no próprio dia em 40% dos casos e se espalha pelos vinte seguintes. Em um dia de pico, ele pesa seis vezes mais. E há uma suposição importante: quando entram mais de 3 mudanças no mesmo dia, cada uma fica 5% mais arriscada por mudança a mais, porque elas se misturam.

```python rodar
PICOS = {26, 30, 36, 50}  # dias do período
DIAS = 90
CHEGAM = 3  # mudanças prontas por dia
CHANCE = 0.016  # defeito por mudança
APARECE = [0.40, 0.15, 0.10, 0.08, 0.07] + [0.0125] * 16
PESO = 6  # um defeito no pico pesa 6


def dano(entradas):
    total = 0
    for dia, n in enumerate(entradas):
        chance = CHANCE * (1 + 0.05 * max(0, n - CHEGAM))
        for atraso, parte in enumerate(APARECE):
            peso = PESO if dia + atraso in PICOS else 1
            total += n * chance * parte * peso
    return total


def agenda(aberto, por_dia):
    fila, entradas, espera = 0, [], 0
    for dia in range(DIAS + 60):
        fila += CHEGAM if dia < DIAS else 0
        n = min(fila, por_dia) if aberto(dia) else 0
        fila -= n
        espera += fila
        entradas.append(n)
    return entradas, espera / (CHEGAM * DIAS)


def toca(dia, janela):
    return any(dia + i in PICOS for i in range(janela))


regras = {
    "sem calendário": (lambda d: True, 6),
    "para só no dia": (lambda d: d not in PICOS, 6),
    "para a janela de 5 dias": (lambda d: not toca(d, 5), 6),
    "para 30 dias e solta tudo": (lambda d: not 22 <= d <= 51, 90),
    "para 30 dias e solta 6 por dia": (lambda d: not 22 <= d <= 51, 6),
}
for nome, (aberto, por_dia) in regras.items():
    entradas, espera = agenda(aberto, por_dia)
    print(f"{nome:<31} dano {dano(entradas):4.1f}   espera {espera:4.1f} dias")
```

Quatro leituras, da menos para a mais surpreendente.

1. **Parar só no dia crítico quase não ajuda.** O dano cai de 5,3 para 5,0. Os defeitos que caem no pico vieram, em boa parte, de mudanças dos dias anteriores. É o erro da folha de Caio, agora com número.
2. **Parar a janela ajuda mais, e custa espera.** O dano vai a 4,8, com quase três dias de fila em média.
3. **Congelar trinta dias e soltar tudo de uma vez dobra o dano.** O dano sobe para 10,7, porque noventa mudanças entram juntas no primeiro dia aberto.
4. **Congelar trinta dias e soltar aos poucos dá quase o mesmo dano da janela**, com mais de três vezes a espera.

O ganho do calendário nesta conta é modesto: 9%. Ele depende do peso do pico. Refizemos com outros pesos. Se um defeito no pico pesa trinta vezes mais, a janela corta o dano quase pela metade, de 9,9 para 5,6. Se pesa só o dobro, **nenhum** calendário melhora nada, e a espera é prejuízo puro. A pergunta "vale a pena congelar?" virou outra, que dá para responder: quantas vezes pior é, para nós, uma falha no dia 20?

## A conta de quando vale adiar
O programa tem uma fórmula por trás. Ela cabe em uma linha e serve para decidir uma mudança de cada vez.

::: teorema Adiar compensa quando o pico pesa mais que a mistura e a espera
Uma mudança pronta traz um defeito com chance $p$, que causa dano 1 em dia comum e $H$ em dia crítico. Se entrar agora, uma fração $a$ dos defeitos apareceria no dia crítico. Se for adiada, nenhum aparece no dia crítico, a chance de defeito passa a $p\,g$, com $g \ge 1$ por entrar misturada com outras, e a espera custa $p\,e$. Então adiar reduz o custo esperado se, e somente se,

$$ 1 + a\,(H-1) > g + e $$
:::

::: demonstracao
Entrando agora, o dano esperado é $p\,[a H + (1-a)] = p\,[1 + a(H-1)]$. Adiando, é $p\,g + p\,e$. Divida os dois por $p$, que é positivo, e compare.
:::

Use os números do programa, com $H=6$. Uma mudança que entraria **no** dia crítico tem $a = 0{,}40$ e lado esquerdo igual a 3. Adiar compensa mesmo que a mistura dobre o risco. Uma que entraria quatro dias antes tem $a = 0{,}07$ e lado esquerdo 1,35. Se o adiamento a fizer entrar em um lote com outras dez, a mistura pode comer o ganho inteiro.

Daí sai a justificativa dos **três níveis** da primeira passada. O nível parado é para onde $a$ é grande. O nível "com cuidado" é para onde $a$ é pequeno e vale a pena só reduzir a chance e o tempo de volta. Não é meio-termo político. É a mesma conta com outro $a$.

## O que acontece com a fila quando o portão abre
O congelamento não faz as pessoas pararem de trabalhar. As mudanças ficam prontas e esperam.

::: teorema O tempo para esvaziar cresce com a ocupação da equipe
Ficam prontas $\lambda$ mudanças por dia, e a equipe consegue publicar e observar até $\mu > \lambda$ por dia. Depois de um congelamento de $T$ dias, a fila só volta a zero depois de $T\,\dfrac{\rho}{1-\rho}$ dias, com $\rho = \lambda/\mu$. E, se uma fração $f$ dos dias do ano fica congelada, a fila só não cresce para sempre se $f < 1-\rho$.
:::

::: demonstracao
Ao fim do congelamento há $\lambda T$ mudanças na fila. A partir daí, a cada dia entram $\lambda$ e saem $\mu$, e a fila encolhe $\mu-\lambda$ por dia. O tempo até zero é $\lambda T/(\mu-\lambda)$. Divida numerador e denominador por $\mu$ para obter $T\rho/(1-\rho)$. Para o ano, saem no máximo $\mu(1-f)$ por dia em média, e entram $\lambda$. A fila é limitada se $\mu(1-f) > \lambda$, isto é, $f < 1-\rho$. O modelo trata os fluxos como contínuos e regulares; com variação, a espera real é maior.
:::

| Ocupação antes do congelamento | Dias para esvaziar depois de 30 dias parados |
|---|---|
| 50% | 30 |
| 75% | 90 |
| 90% | 270 |

Uma equipe ocupada em 90% leva nove meses para se recuperar de um mês parado, e antes disso chega o próximo congelamento. A segunda metade do resultado é ainda mais séria. Se só 37% dos dias úteis servem para começar, a equipe precisa conseguir publicar, em cada dia bom, quase três vezes o que fica pronto por dia. Senão a fila cresce o ano inteiro.

A medicina viveu essa conta em escala mundial. Um grupo internacional estimou, em 2020, que doze semanas de interrupção pela pandemia cancelariam 72% das cirurgias marcadas de adultos. Se depois os países operassem 20% acima do normal, levariam uma mediana de **45 semanas** para zerar a fila [@covidsurg2020]. A nossa fórmula, com os mesmos números, dá 43. A diferença entre parar doze semanas e esperar quarenta e cinco é o preço de ter pouca folga.

## A primeira semana aberta, passo a passo
O Banco Alameda, fictício, parou as mudanças de pagamento por dez dias úteis em dezembro. São 30 mudanças prontas, e a equipe publica e observa bem 5 por dia. Veja a diferença entre abrir o portão e abrir a comporta.

**Véspera da reabertura.** Denise não pergunta "o que está pronto?". Pergunta, para cada item da fila: "ainda precisamos disto?". Seis saem. Duas viraram uma só. Restam 23.

**Primeiro dia.** O uso está voltando, e a manhã é tratada como dia crítico: nada entra antes das 14h. Caio propõe começar pelas maiores, "para ganhar tempo". A folha manda o contrário. Entram três pequenas que **reduzem** risco, entre elas o conserto do alerta que falhou no pico.

**Segundo dia.** Cinco mudanças, espaçadas por duas horas, cada uma com quem a escreveu presente. Às 16h, um erro. Há uma suspeita, e não vinte. A volta leva quatro minutos.

**Terceiro ao quinto dia.** Mais quinze, no mesmo ritmo. Uma que toca o cálculo de juros fica para depois do fechamento.

**Fim da semana.** A fila está zerada, com uma mudança devolvida. Denise anota dois números para o próximo calendário: quantas mudanças a fila perdeu só por alguém perguntar, e quantas suspeitas havia quando algo quebrou.

# linhas
## Linha 1: as datas brasileiras, uma a uma, com a fonte e o dia da leitura
"Dias críticos: 26 de novembro, 30 de novembro e 20 de dezembro." A primeira passada pediu que alguém conferisse a fonte oficial a cada ano. Fizemos isso em 29 de dezembro de 2026. A tabela traz o que encontramos, e não substitui a área jurídica nem a de folha.

| O que acontece | Data | De onde vem | O que observar |
|---|---|---|---|
| Salário mensal | Até o quinto dia útil do mês seguinte | CLT, art. 459 [@clt459] | O sábado conta, como se vê a seguir |
| 13º, adiantamento | Entre fevereiro e novembro | Lei 4.749, art. 2º [@lei4749] | O prazo final é o último dia de novembro |
| 13º, restante | Até 20 de dezembro | Lei 4.749, art. 1º [@lei4749] | Em 2026 caiu em um domingo |
| Depósito do FGTS | Até o dia 20 de cada mês | Lei 8.036, art. 15 [@lei8036] | Coincide com outros vencimentos |
| Tributos federais | Vários; muitos por volta do dia 20 e no fim do mês | Agenda mensal [@agenda2026] | Muda todo mês; confira na Receita |
| Aposentadorias e pensões | Cerca de dez dias úteis, na virada do mês | Calendário anual do INSS [@inss2027] | Publicado em dezembro do ano anterior |
| Pix | Todo dia, 24 horas | Regulamento do Pix [@bcb1] | Não há hora de fechar |
| Black Friday | Quarta sexta-feira de novembro, em geral | Comércio, sem lei | Cresce para a semana inteira |

**A dúvida do sábado tem resposta.** O desafio da primeira passada terminou com 6 ou 7 de dezembro de 2027, conforme o sábado contasse ou não. A instrução que orienta a fiscalização do trabalho diz que, na contagem dos dias, **entra o sábado** e ficam de fora o domingo e o feriado, inclusive o municipal. Diz também que, se o pagamento for feito pelo banco, o dinheiro precisa estar à disposição da pessoa até o quinto dia útil [@in2mtp, art. 14]. Para dezembro de 2027, dá segunda-feira, dia 6. Acordo coletivo pode antecipar, e quem confirma é a área de folha.

A regra cria uma armadilha que o programa da parte anterior revelou. Em junho e em novembro de 2027, o quinto dia útil cai em um **sábado**. Quem paga por crédito em conta tende a antecipar para a sexta. O pico anda para trás, e o calendário feito só com a letra da lei protege o dia errado.

**Dezembro de 2026 mostrou o pico andando para trás.** O quinto dia útil, contando o sábado, era o sábado, dia 5. Uma agenda contábil já trazia os salários no dia 4 [@agenda2026], e foi na sexta, 4, que o Pix bateu recorde, com 330,5 milhões de transações. O prazo do 13º era o domingo, 20. O recorde seguinte veio na sexta, 18: 331,3 milhões de transações e 220,7 bilhões de reais [@agenciabrasil2026]. Nos dois casos, a data da lei ficou vazia e a véspera útil encheu. É uma coincidência de calendário forte, e não prova de causa: também eram sextas-feiras de dezembro, com o comércio cheio.

**As datas se empilham.** Na agenda de dezembro de 2026, o dia 18 juntava a segunda parcela do 13º, o FGTS, a contribuição sobre o 13º, o documento de quem emprega em casa e outras obrigações, dez ao todo [@agenda2026]. Cada área conhece a sua. Só quem junta as listas vê o dia inteiro.

**O feriado municipal é o buraco clássico.** A contagem muda de cidade para cidade. Um banco nacional tem quinto dia útil em mais de uma data no mesmo mês. Para o sistema central, vale proteger a mais cedo e a mais tarde.

## Linha 2: quanto observar, sem copiar os quatro dias
"A equipe observa o resultado por mais 4 dias corridos." O número era do caso. Para achar o seu, use o próprio histórico, em meia hora:

1. Liste os últimos vinte defeitos causados por mudança. Para cada um, anote o dia em que a mudança entrou e o dia em que alguém percebeu.
2. Ordene as diferenças. Veja em que dia estão 50%, 80% e 95%.
3. Observe de perto até os 80%. Para os outros, escreva **que evento** os revela: o fechamento, a fatura, o extrato anual.
4. Marque esses eventos como datas de conferência, e não como dias parados.

O passo 4 separa duas coisas que o calendário costuma misturar. Proteger o dia 30 porque há muita gente é uma regra. Olhar com atenção no dia 30 porque é quando os erros de saldo aparecem é outra. A mudança que entrou no dia 12 deve estar **no ar** no dia 30, para que o fechamento a teste, com alguém olhando.

## Linhas 3, 4 e 5: o pedido precisa dizer de que serviço fala
Os três pedidos da folha têm data e não têm conteúdo. O pedido A muda o quê? Se for a tela de abertura de conta, a Black Friday talvez não importe. Se for o limite do cartão, importa muito. Um calendário por **serviço e tipo de mudança** libera dias sem aumentar o risco.

| | Toca pagamento, saldo ou acesso | Toca outro serviço ao cliente | Só uso interno |
|---|---|---|---|
| Mudança grande ou sem volta ensaiada | Para na janela inteira | Para no dia e na véspera | Segue, com aviso |
| Pequena, com volta em minutos | Para no dia e na véspera | Segue, para poucos primeiro | Segue |
| Correção de incidente ou de segurança | Caminho de emergência | Caminho de emergência | Segue |

A Meta percorreu esse caminho em três etapas, e o relato traz números. Primeiro, um bloqueio total, contestado por quem só mudava ferramenta interna. Depois, listas de pastas perigosas, escolhidas por especialistas. Por fim, uma nota de risco calculada para cada mudança [@mockus2025, p. 211:13-14]. Em uma análise do passado, segurando a mesma fração das mudanças, **27%**, a lista dos especialistas teria pegado 38% das que causaram queda, e a nota calculada, 61% [@mockus2025, p. 211:14-15]. Na parada do fim de 2023, a empresa segurou 16% das mudanças. Entraram 42% mais mudanças que no ano anterior, e as quedas diminuíram 52% [@mockus2025, p. 211:17].

A parte "Quebre de propósito" diz por que não se deve acreditar nesse 52% como efeito da nota. A direção, porém, interessa a qualquer banco: **parar menos coisas, e escolher melhor quais.**

E um banco consegue escolher? Eileen Kapel e colegas examinaram 175 mil mudanças de um ano no ING, 2,4% das quais causaram incidente. A nota de risco usada na empresa vinha de regras preenchidas à mão, e na separação entre mudanças boas e ruins quase empatava com o sorteio: 0,55 em uma escala em que 0,5 é cara ou coroa e 1 é perfeito. O melhor dos modelos estatísticos nessa medida chegou a 0,71 [@kapel2026, p. 4 e 6-7]. Leia as duas notícias juntas. O formulário em que alguém marca "risco baixo" vale pouco. O modelo é melhor e ainda erra muito. Antes de liberar por risco, confira se a **sua** classificação já acertou alguma coisa: pegue os últimos cinquenta incidentes e veja que risco a folha dizia.

## Em que estado a migração atravessa o pico
Um projeto comum pode ficar guardado durante o dia crítico. Uma migração, não: ela já está no ar, com uma parte das contas no sistema novo. "Parar" significa escolher em que posição ficar. São três opções, e a discussão costuma pular direto para a primeira.

**Ficar onde está.** Mantém o percentual atual. O pico vira um teste do sistema novo com carga real e exposição conhecida. Exige que essa posição tenha passado alguns dias comuns em observação, e que a volta esteja ensaiada para o volume do pico, e não para o de terça-feira.

**Recuar um degrau antes.** De 50% para 25% na antevéspera. Parece prudente, e é uma **mudança**, na pior semana. Só vale se recuar for rotina, feita várias vezes, e se o antigo aguentar a carga de volta. Sistema antigo que perdeu máquinas depois da onda não aguenta.

**Avançar para fugir do antigo.** Às vezes o sistema antigo é o que não suporta o pico. Aí o risco está em ficar. A decisão precisa ser tomada com semanas de antecedência, porque a janela da onda também conta.

Em qualquer das três, o dia crítico dá uma medida que nenhum outro dá. Combine antes o que será anotado: a fila mais longa, a peça que chegou mais perto do limite, o que o atendimento ouviu. Essas anotações entram no critério da próxima onda, em [aula:gateonda].

## O que se faz a mais, e não só o que se deixa de fazer
O operador elétrico não se limitou a proibir manutenção: pôs gente de sobreaviso e reduziu os fluxos. Para um serviço bancário, a lista de véspera cabe em seis linhas. É sugestão da aula.

1. **Capacidade pedida antes, e não automática.** O caso do Slack mostra que uma peça que "cresce sozinha" pode não crescer a tempo. Peça o aumento com data, inclusive ao fornecedor.
2. **Redução automática desligada.** A mesma equipe viu servidores serem retirados no meio da crise, porque a espera parecia ociosidade [@nolan2021].
3. **Pausa nas cargas adiáveis:** cópia da migração, relatórios, reprocessamentos.
4. **Painel que não depende do que vigia.** Abra-o pela rede de casa, na véspera, e confirme.
5. **Pessoas com nome e turno**, atendimento incluído, e a frase pronta para o cliente.
6. **A volta ensaiada nesta semana**, com a versão que está no ar.

## Voltar uma versão é mudança?
A pergunta aparece às 20h do dia crítico, e a folha precisa ter respondido. A nossa sugestão: **voltar para o que estava no ar ontem é sempre permitido, sem aprovação prévia, com aviso.** Qualquer outra resposta faz a pessoa de plantão hesitar com o serviço quebrado, à espera de assinatura.

A regra tem uma condição: a volta precisa ser só do programa. Se a mudança alterou a forma dos dados, ou se o sistema novo já gravou coisas que o antigo não entende, "voltar" é uma operação nova, com risco próprio. Aí ela segue o caminho de emergência. A diferença está em [aula:expandir] e em [aula:corte], e deve estar escrita em cada mudança **antes** de ela entrar: "volta simples" ou "volta com dado".

Existe também a mudança que ninguém chama de mudança. Ligar uma opção, alterar um limite, carregar uma tabela de tarifas, trocar uma senha de sistema, renovar um certificado. Se ela pode derrubar o serviço, está dentro do calendário. Certificados merecem uma linha só deles, porque vencem em data fixa e não consultam o seu calendário: liste os que vencem dentro da janela e renove antes.

## A mudança de emergência: um caminho estreito, rápido e com memória
Em dia parado, "só correção de incidente". A frase precisa de um caminho, ou vira porta dos fundos.

**O que é.** Uma mudança que não pode esperar porque a espera causa dano **maior** que o risco de fazê-la com menos conferência. Serve para consertar o que está quebrado, fechar uma falha de segurança que está sendo explorada ou cumprir uma ordem com prazo legal. "O cliente importante pediu" não entra.

**Quanto acontece.** As financeiras britânicas estudadas pelo regulador fizeram mais de 33 mil em 2019, entre 3% e 5% do total. Em algumas empresas, chegavam a quase 20%. Causaram novo incidente em 1,5% dos casos, um pouco **menos** que as outras [@fca2021]. O regulador oferece duas explicações: o incidente novo pode ter sido somado ao que já estava aberto, ou as equipes tomam mais cuidado. As duas mudam a conclusão, e o dado não escolhe entre elas.

**O que não se dispensa.** A pressa autoriza inverter a ordem de alguns passos, e não eliminá-los. Um caminho mínimo, sugestão da aula:

1. **Quem está no incidente pede**, com uma frase: o que está quebrado, para quem, e o que piora se esperar.
2. **Outra pessoa confere.** Uma só, que não escreveu a mudança. Cinco minutos.
3. **A volta é dita em voz alta antes.** Se não há volta, isso muda quem decide.
4. **Uma pessoa com cargo aprova**, de uma lista de três nomes com telefone, válida naquele dia.
5. **Entra para poucos primeiro**, sempre que o sistema permitir, mesmo na emergência.
6. **Fica registrada na hora**, ainda que em uma mensagem.
7. **É revista até o segundo dia útil**: a correção fica, é refeita direito ou sai?

A regra europeia para o setor financeiro pede exatamente as duas pontas. A minuta final das autoridades exige procedimentos para mudanças de emergência com proteção adequada, e também que elas sejam documentadas, reavaliadas, avaliadas e **aprovadas depois** de feitas, inclusive as soluções provisórias. Exige ainda independência entre quem aprova e quem pede ou executa [@eba2024, art. 17]. Ela não vale para bancos brasileiros por si só. É um bom modelo de texto.

**O caminho normal decide o tamanho da porta dos fundos.** O programa de pesquisa DORA recomenda que o processo comum seja tão rápido e confiável que sirva também para as emergências [@dora2026]. É o inverso do costume. Onde o caminho normal leva três semanas, toda mudança importante descobre que é urgente.

**No serviço público brasileiro**, Eduardo Sousa descreveu, em dissertação na UnB, como um tribunal decidia. Dentro da janela de manutenção, bastava avisar o comitê. Fora dela, se fosse emergência, a chefia de quem pedia aprovava. Se não fosse, o comitê decidia. O que determinava o caminho era o horário e a urgência, e **nada olhava o risco** [@sousa2019, p. 46-48]. O retrato é de uma organização, em 2019, feito por quem trabalhava no tema. A pergunta serve a todas: a chefia de quem pede é a pessoa certa para dizer se é mesmo urgente?

```svg alt="Cinco passos de cima para baixo: segunda pessoa, volta dita em voz alta, aprovação, poucas pessoas primeiro, revisão depois" legenda="Leia de cima para baixo. A pressa encurta cada passo e leva parte da conferência para depois. Nenhum dos cinco desaparece."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">O que a pressa pode e não pode cortar</text><rect x="40" y="46" width="344" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="54" y="71" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Segunda pessoa</text><text x="374" y="71" font-size="15" text-anchor="end" fill="#a9b7c6">5 minutos, nunca zero</text><circle cx="20" cy="65" r="8" fill="#6aaeff"/><rect x="40" y="94" width="344" height="38" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="54" y="119" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Volta dita em voz alta</text><text x="374" y="119" font-size="15" text-anchor="end" fill="#a9b7c6">antes de entrar</text><circle cx="20" cy="113" r="8" fill="#c084fc"/><rect x="40" y="142" width="344" height="38" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="54" y="167" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Aprovação</text><text x="374" y="167" font-size="15" text-anchor="end" fill="#a9b7c6">um de três nomes</text><circle cx="20" cy="161" r="8" fill="#facc15"/><rect x="40" y="190" width="344" height="38" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="54" y="215" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Poucas pessoas primeiro</text><text x="374" y="215" font-size="15" text-anchor="end" fill="#a9b7c6">depois todas</text><circle cx="20" cy="209" r="8" fill="#34d399"/><rect x="40" y="238" width="344" height="38" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="54" y="263" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Revisão depois</text><text x="374" y="263" font-size="15" text-anchor="end" fill="#a9b7c6">até o 2º dia útil</text><circle cx="20" cy="257" r="8" fill="#f472b6"/><path d="M20 73V249" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><circle class="pulso" r="5" fill="#fff"><animateMotion dur="4s" repeatCount="indefinite" path="M20 65V257"/></circle></svg>
```

## Duas exceções pedidas na mesma manhã
O caminho estreito tem uma porta, e alguém fica nela. Em uma fábrica fictícia de chocolates, o pico é a Páscoa, 28 de março de 2027, e as mudanças param no dia 1º. A porta é de Marcelino, que cuida da operação. A equipe consegue pôr no ar e vigiar **uma** exceção por dia.

Na terça-feira, 9 de março, chegam dois pedidos.

**8h50, por mensagem no telefone.** Gláucia, diretora comercial: "Preciso ligar hoje o *leve 3, pague 2* no site. Já está testado. São R\$ 342 mil até a Páscoa". Marcelino responde às 9h10: "deixa comigo".

**9h30, pelo formulário.** Odete, da qualidade: "Ajuste no modelo de etiqueta. Prioridade: média". O sistema devolve: "seu pedido será avaliado em até seis dias úteis".

O formulário tinha um campo para anexo e nenhum para a consequência. No anexo estava o que importava. Quando o nome do produto é longo, a impressora corta a última linha da etiqueta. Em quatro das 120 etiquetas, a linha cortada é "contém castanhas".

### Ninguém ali queria pôr uma pessoa em risco
Gláucia faz o trabalho dela. Campanha de Páscoa que começa depois da Páscoa vale zero, e ela traz o número pronto. Odete seguiu a regra que a fábrica lhe ensinou, escreveu "média" porque "alta" exigia a assinatura de uma chefia em viagem, e achou que alguém abriria o anexo. Marcelino não prefere vendas a gente. Ele leu uma mensagem com valor e prazo, e um formulário que falava em modelo de etiqueta.

Às 11h, Odete vai até a sala dele com uma barra na mão. Ele lê a etiqueta duas vezes e fica pálido.

A primeira decisão não é sobre software. A produção dos quatro produtos para na hora, e a área regulatória é chamada para decidir o que fazer com o que já saiu. A segunda é qual das duas mudanças ocupa o dia. Marcelino tem três respostas:

- **A etiqueta hoje, para todos os produtos.** Resolve de vez. E mexe na impressão das 120 na semana em que ela não pode parar.
- **A etiqueta hoje, para quatro produtos e uma impressora**, com uma pessoa conferindo as primeiras caixas. Se falhar, param quatro, e não 120. A campanha espera até quinta.
- **Etiqueta colada à mão, sem mudança nenhuma**, e a campanha hoje. Não toca no sistema. Depende de ninguém esquecer uma caixa, em três turnos, por dezenove dias.

Ele escolhe a segunda. O preço é de dois dias de campanha, cerca de R\$ 36 mil pela conta de Gláucia. Ele liga para ela antes de escrever: "eu disse que dava hoje, e errei. Fica para quinta, e o motivo é este". Ela se irrita, ouve o motivo e pergunta o que a loja deve dizer a quem comprou. É a melhor pergunta da manhã.

### A lista que ele nunca tinha somado
Na sexta-feira, Marcelino junta os pedidos de exceção da temporada.

| Origem | Pedidos | Aprovados | Espera pela resposta |
|---|---|---|---|
| Comercial | 6 | 6 | Uma hora ou menos |
| Todas as outras áreas | 8 | 3 | Seis dias úteis, na maioria |

Ele não encontra um caso de favor. Encontra duas portas. Pela do telefone passa quem tem o número dele. A outra tem fila, campo obrigatório e nenhuma pergunta sobre quem se machuca. Os cinco recusados foram recusados **sem conversa**, e ele não sabe dizer se algum era como o de Odete.

O que se sabe sobre exceções dadas por julgamento próprio puxa para os dois lados. Em quinze empresas que passaram a usar um teste na contratação, gerentes que mais contrariavam a recomendação acabaram com contratações piores, em média [@hoffman2017]. Contra isso, um experimento deu à metade de 428 empresas que vendem a prazo um botão para ajustar a nota calculada por uma máquina. O risco melhorou, e **só** entre os clientes sobre os quais quase não havia informação pública. Onde havia disputa pelo cliente, quem podia ajustar ficou com risco maior e vendeu mais [@costello2019, p. 2, 5 e 6]. Do primeiro, lemos o resumo. Contratar e dar crédito não são publicar mudanças. A leitura da aula é uma suspeita útil: o julgamento de Marcelino vale mais quando ele sabe algo que o calendário não sabe, e vale menos quando a pressa vem de uma disputa por venda.

::: exercicio Uma porta só
Reescreva o pedido de exceção com, no máximo, quatro campos. Ele precisa servir para Gláucia e para Odete, e caber em uma mensagem de telefone. Depois, escreva a regra que diz qual dos dois vai primeiro.
:::
::: solucao
Uma versão: "1. O que acontece, e com quem, se esperarmos até o fim da parada? 2. O que quebra se a mudança der errado, e como se volta? 3. Qual é a versão menor que resolve? 4. A partir de que hora deixa de adiantar?" A regra: "Dano a pessoas passa na frente de dinheiro, sem comparar valores. Entre dois pedidos do mesmo tipo, vai primeiro o que perde o sentido antes. Resposta no mesmo dia para todos, com o motivo, e a lista fica visível para todas as áreas."

**Correção, de 0 a 5.** O primeiro campo pergunta pela consequência e por quem a sofre (1). Pede a volta (1). Pede a versão menor (1). A regra serve sem saber quem pediu (1). Há resposta com motivo e prazo também para o não (1). Perde dois pontos quem mantém um campo de prioridade preenchido por quem pede: foi ele que escondeu a castanha.
:::

**Um degrau acima.** Quem é principal soma as exceções por porta de entrada antes de discutir o critério. Gláucia, que é diretora, tem outra lição. Ela nunca pediu para passar na frente. Tinha o número de Marcelino, usou, e ele respondeu em vinte minutos porque ela é quem é. Cada atalho desses ensinou à fábrica que assunto importante chega pelo telefone. Odete, pensando em quem ia comer a barra, pegou a fila. Quem dirige conserta isso usando a porta comum, à vista de todos, na primeira vez em que tiver pressa.

## Quem escreve o calendário, e como ele vira acordo
Um calendário feito só pela operação tem as datas de carga e esquece a campanha. Feito só pelo negócio, protege tudo. O que costuma funcionar é uma sequência curta, repetida duas vezes por ano.

**Primeiro, cada área traz as suas datas com o motivo.** Sem motivo, a data não entra. "Sempre foi assim" vai para uma lista à parte, com prazo para alguém explicar.

**Depois, a operação devolve a conta.** Com essas datas e esta janela, sobram tantos dias. É o momento em que a conversa fica séria, porque a área que pediu a data vê o que ela custa às próprias entregas.

**Então, corta-se.** O melhor critério de corte é uma pergunta: "no ano passado, o que quase deu errado nesse dia?". Se ninguém lembra de nada, a data desce um nível.

**Por fim, publica-se com seis meses, em um lugar só**, no formato que as ferramentas leem, para que a trava seja automática e não dependa de alguém lembrar. A ferramenta bloqueia; a exceção continua sendo de gente.

Uma regra de convivência evita a maior parte das brigas: **data nova, pedida em cima da hora, vale como pedido, e não como veto.** Quem esqueceu a campanha negocia com quem já tinha a janela marcada.

## A folha do calendário, preenchida
Uma linha por data e por serviço. Caso fictício.

| Campo | Exemplo |
|---|---|
| Data e motivo | 6 de dezembro de 2027, quinto dia útil. Salários |
| Serviço protegido | Entrada de salários, saldo, Pix, acesso ao aplicativo |
| O que para | Tudo que toca esses serviços, do dia 5 ao dia 6. Mudança grande, desde o dia 2 |
| O que segue | Abertura de conta, ferramentas internas, correções de texto |
| O que aumenta | Capacidade reservada desde a véspera; mais duas pessoas de plantão; fornecedor avisado |
| Quem abre exceção | Denise; na falta dela, dois nomes, com telefone |
| Fonte e data da leitura | CLT, art. 459, e instrução da fiscalização, art. 14; lidas em 29/12/2026 |
| Quando reler | Primeira semana de outubro, com a área de folha |
| O que faremos no dia seguinte | Ordem de saída da fila, no máximo 4 por dia |

As duas últimas linhas são as que faltam em quase todo calendário. Sem a de releitura, a folha envelhece em silêncio. Sem a do dia seguinte, o congelamento só mudou a data do problema.

# quebre
## A cerca cria a corrida que devia evitar
A primeira passada mostrou o erro de olhar só o dia da mudança. Existe um segundo erro, do lado de quem acertou o calendário: achar que as pessoas vão se comportar como antes depois que ele for publicado.

No Kubernetes, cada versão tem uma data de congelamento conhecida. Em um dia comum, umas 10 alterações por versão ficam prontas. Nas últimas 48 horas antes do portão fechar, ficam prontas cerca de 70. Em uma das versões, o congelamento foi adiado em duas semanas. A corrida mudou de lugar junto: 48 alterações na semana do prazo antigo, 110 na do novo [@adejumo2026, p. 5]. É a prova mais limpa que encontramos de que o prazo **causa** o acúmulo.

As alterações da última semana tiveram problema achado depois da versão 2,5 vezes mais que as anteriores. O palpite natural é o de que gente apressada escreve pior. As autoras e os autores testaram esse palpite e outros três, e nenhum explicou quase nada. Seguindo cada alteração pelos mesmos 180 dias, o total de problemas foi parecido. O que mudou foi **quando** apareceram: a alteração que entrou tarde teve menos tempo de ser testada antes de chegar às pessoas [@adejumo2026, p. 5-6].

Transporte para o banco. A mudança que entra no último dia permitido, às 17h, não é necessariamente malfeita. Ela é a menos observada de todas, e vai passar o pico inteiro no ar. **O portão do calendário deve fechar a uma janela de distância do dia crítico, e a fila da última semana precisa ter limite por dia.** Sem o limite, o calendário troca mudanças espalhadas por um lote na porta.

::: limite Um projeto, uma versão preliminar
É um único projeto, com testes automáticos fortes e regra rígida, e o texto é de dezembro de 2026, ainda sem publicação em revista. As autoras e os autores avisam que uma diferença pequena na qualidade não pode ser descartada, e que parte da análise foi decidida depois de ver os dados.
:::

## Janeiro: o que se sabe e o que se repete
"O pior dia é o primeiro depois do congelamento." A frase circula em toda equipe de operação, e a conta da parte anterior mostra por que ela **pode** ser verdade. Fomos procurar a medida.

Não encontramos nesta busca um estudo revisado por pares que acompanhe incidentes antes, durante e depois de um congelamento, com comparação. O que existe são pedaços:

- O acúmulo é admitido por quem congela. A equipe do Prime Video, da Amazon, escreve que as paradas a cada transmissão ao vivo atrasam entregas, criam acúmulo de mudanças pendentes e exigem tratamento especial para as urgentes [@kurup2026, p. 1].
- A parada é comum. Em uma pesquisa de dezembro de 2026 com 100 empresas americanas grandes, 46% tinham congelado as mudanças não emergenciais [@techtarget2026]. Quem perguntou vende ferramenta para incidentes, e a pesquisa não diz o que houve depois.
- Lotes menores e frequentes andam junto com mais sucesso, no levantamento do regulador britânico [@fca2021]. É correlação: as empresas mais modernas fazem as duas coisas.
- No Firefox, passar a ciclos curtos não aumentou de modo significativo os defeitos percebidos depois da versão, e eles foram consertados mais depressa [@khomh2012].

Portanto, trate o "efeito janeiro" como hipótese boa, com mecanismo conhecido e tamanho ignorado. A sua empresa pode medir o dela em uma tarde. Um exercício adiante mostra como.

## O 52% que não prova o que parece provar
O número da Meta é o mais citado do assunto: 42% mais mudanças e 52% menos quedas no fim de 2023, comparado com o fim de 2022. Leia como quem revisa um artigo.

**É um antes e depois, sem grupo de comparação.** Entre um inverno e outro mudaram o tráfego, as equipes, os produtos e os outros controles. O artigo não isola a nota de risco [@mockus2025, p. 211:17].

**Quem mede é quem fez.** As autoras e os autores são da empresa e participaram da construção. O texto diz isso, e usa a palavra "enorme" para o próprio sucesso.

**Mudança arriscada segurada não some.** Se ela entrou em janeiro e quebrou em janeiro, a conta do inverno não a vê. O próprio artigo diz que as paradas curtas servem principalmente para **adiar** a queda até haver gente para consertar [@mockus2025, p. 211:19].

**O que resiste à crítica** é a análise do passado: com a mesma quantidade segurada, a nota calculada pega bem mais mudanças perigosas que a lista dos especialistas. É uma comparação justa entre dois modos de escolher. Não diz quanto dano se evita ao usá-los.

## Dezembro de 2021: a correção que não podia esperar
Em dezembro de 2021, foi divulgada uma falha gravíssima em uma biblioteca de registro muito usada em programas Java de empresas. A nota de gravidade era 10, a máxima [@apache2021]. O centro de segurança britânico orientou a procurar sinais de ataque a partir de 10 de dezembro e revisou o alerta em 13, 14, 15, 16, 17, 18 e 20 [@ncsc2021]. Pense nessas datas ao lado do calendário brasileiro: a janela da segunda parcela do 13º.

Houve um agravante instrutivo. A primeira versão corrigida era incompleta em certas configurações, e saiu outra. Depois apareceu mais uma falha, e saiu uma terceira [@apache2021; @ncsc2021]. Quem congelou sem caminho de emergência ficou exposto. Quem abriu o caminho fez **três** mudanças em plena janela proibida.

Três regras saem do episódio:

- **O calendário precisa dizer antes o que fura o calendário.** Segurança explorada agora é um motivo escrito, e não uma discussão às 23h.
- **A emergência raramente vem sozinha.** Reserve gente para a segunda e a terceira.
- **Saber onde a peça está vale mais que correr.** Quem tinha a lista de programas que usavam a biblioteca mudou só o necessário. Quem não tinha mudou tudo, na semana errada.

## O Pix não tem segunda-feira de Carnaval
Um banco que nasceu fechando às 16h carrega o hábito de fazer mudança "quando fecha". O regulamento do Pix define o pagamento instantâneo como disponível 24 horas por dia, em todos os dias do ano [@bcb1]. O sistema central tem disponibilidade mínima de 99,90%, em uma média de três meses, e fechou 2025 em 99,98% [@bcbspi2025, p. 18]. No Open Finance, a regra é explícita: a parada **programada** também entra na conta da indisponibilidade [@in615]. Avisar é respeito com o cliente. Não é desconto na conta.

E o centro também falha. Em 19 de janeiro de 2026, uma segunda-feira, o diretório que traduz chaves em contas ficou fora do ar das 14h31 às 15h10, por problemas internos, segundo o Banco Central [@istoe2026]. São 39 minutos. Não sabemos se houve mudança envolvida, e o comunicado não diz. Para quem tinha uma onda em observação naquela tarde, a lição é outra: **o seu painel ficou vermelho sem culpa sua.** Quem não compara o novo com o antigo no mesmo minuto teria voltado uma mudança boa.

## A medicina discute isso há décadas, e ainda não fechou a conta
A pergunta "é perigoso fazer isto perto do fim de semana?" tem uma literatura imensa em hospitais. Ela ensina humildade.

Paul Aylin e colegas examinaram 4,1 milhões de cirurgias **marcadas** na Inglaterra. O risco de morrer em 30 dias foi maior quanto mais tarde na semana: 44% maior na sexta que na segunda, em chances ajustadas. O raciocínio é o da janela. As complicações graves aparecem nas primeiras 48 horas, e para quem opera na sexta elas caem no fim de semana [@aylin2013]. É a mudança C da primeira passada, com um paciente no lugar do sistema.

Parece resolvido, e não é. O estudo usa dados administrativos. Pacientes diferentes podem ser marcados em dias diferentes, e os próprios autores discutem quanto disso o ajuste alcança. Uma metanálise de 97 estudos sobre internação encontrou risco 19% maior no fim de semana. Quando separou por diferença de número de profissionais, o risco continuou maior em todos os grupos [@pauls2017]. A explicação óbvia, falta de gente, não deu conta sozinha.

E há a troca anual de médicos em formação, todos no mesmo mês. Uma revisão de 39 estudos achou resultados mistos, com os trabalhos de melhor qualidade mostrando com mais frequência aumento da mortalidade e queda da eficiência na época da troca [@young2011]. É o equivalente a trocar a equipe de plantão na véspera do pico.

O que levar para o calendário: **efeito medido não é causa entendida.** A regra "nada na sexta" pode ajudar por motivos diferentes: menos gente, gente mais cansada, mudanças mais difíceis deixadas para o fim. Se o motivo é gente, a solução é escala, e ela funciona também na terça. Em programação, o estudo que ficou famoso por ligar o dia da semana aos consertos encontrou padrões em dois projetos [@sliwerski2005]. Não autoriza regra geral.

## O calendário também distribui poder
Regra com exceção tem um guichê, e o guichê tem fila. Vale olhar quem passa.

Na Meta, 16% das mudanças foram seguradas na parada de 2023, e 5,7% de todas entraram depois que a pessoa escreveu uma justificativa [@mockus2025, p. 211:17]. Ou seja, cerca de um terço das seguradas passou. Pode ser sinal de bom senso, porque o autor sabia algo que a nota não via. Pode ser sinal de que qualquer frase serve. O artigo não diz o que aconteceu com essas mudanças, e é a pergunta que você deve fazer sobre as suas.

Três perguntas revelam se a exceção virou privilégio. **Quem pede?** Se são sempre as mesmas duas áreas, elas planejam mal ou mandam mais. **Quem recebe não?** Uma lista de recusas vazia, em um ano, lembra o comitê que aprova tudo, já discutido em [aula:bigbang]. **O que houve depois?** Exceções que deram certo ensinam que a data podia ser menor. As que deram errado ensinam o contrário. Sem o registro, não ensinam nada.

O efeito inverso também existe. Em algumas empresas, "estamos em congelamento" vira a resposta para qualquer pedido incômodo, de novembro a fevereiro. O calendário publicado, com fim marcado, protege a empresa das duas coisas: de quem fura e de quem se esconde.

## Quem paga pelos dias parados
**Quem está de plantão.** O congelamento é vendido como descanso para a equipe. Pode ser. Também pode concentrar em três pessoas o Natal inteiro, sem mudança e com pico. Pergunte quem trabalhou nos últimos dois dezembros. Se a lista for a mesma, o calendário tem um dono invisível. As regras de jornada e descanso valem nesses dias, e estão em [aula:sustentavel].

**Quem espera a correção.** Uma parada de seis semanas adia o recurso novo. Adia também o conserto do botão que o leitor de tela não lê. Para quem depende dele, o congelamento é a continuação do defeito. Ponha na folha uma linha com os consertos que ficaram presos, e quem eles atingem.

**Quem tem outro calendário.** A lista de dias críticos reflete quem a escreveu. Festas religiosas de minorias, o pagamento de um programa social, a safra de uma região e a matrícula de uma universidade são picos para alguém. O atendimento sabe quais são. A área de folha, não.

**O terceiro que não leu a sua folha.** O regulador britânico conta que fornecedores costumam não comunicar as próprias mudanças, e que 22% dos incidentes ocorridos em terceiros, em 2019, vieram de mudança deles [@fca2021]. O seu dia parado pode ser o dia de manutenção do fornecedor. Peça o calendário dele por contrato.

## Quando não congelar
- **Quando nenhum serviço tem pico.** Se o pior dia tem o movimento de um dia bom, a regra só custa.
- **Quando a mudança reduz o risco do pico.** A que aumenta a capacidade ou conserta o defeito que apareceu no pico passado deveria entrar **antes** dele, com folga. Congelar cedo demais a prende do lado errado.
- **Quando se sabe voltar em segundos e entrar para 1%.** A janela encolhe, e o calendário encolhe com ela.
- **Quando já quase não há dia livre.** Se a conta mostra menos de um terço dos dias, a resposta não é proteger mais dias. É diminuir o tamanho das mudanças, separar serviços e encurtar a volta.

# agora
## Exercícios, do dedo no calendário à demonstração
::: exercicio 1. Junho de 2027
1º de junho de 2027 é uma terça-feira, e não há feriado nacional antes do dia 8. (a) Qual é o quinto dia útil pela contagem da fiscalização do trabalho? (b) Se a empresa paga por crédito em conta e o banco não processa a folha no sábado, em que dia o movimento deve subir? (c) Uma mudança com quatro dias de observação pode começar em 1º de junho?
:::

::: solucao
(a) Terça 1, quarta 2, quinta 3, sexta 4, sábado 5. É o sábado, dia 5. (b) O dinheiro precisa estar à disposição até o dia 5, e então a tendência é creditar na sexta, 4. (c) A janela vai do dia 1º ao 5 e toca os dois. Não pode, se o serviço for o de pagamentos. O calendário deve proteger de quinta, 3, a sábado, 5, e a mudança pode começar na segunda, 7, se o dia 7 for livre para aquele serviço.
:::

::: exercicio 2. Adiar ou entrar com cuidado?
Uma falha no dia do 13º custa ao seu serviço oito vezes a de um dia comum. A mudança está pronta, e se entrar hoje 10% dos defeitos dela apareceriam naquele dia. Se esperar, entra em um lote que a torna 60% mais arriscada, e a espera custa o equivalente a 20% do dano médio. (a) O que manda a conta? (b) Que valor de $H$ deixaria as duas opções empatadas? (c) O que você faria para mudar a conta sem mexer na data?
:::

::: solucao
(a) Lado esquerdo: $1 + 0{,}10 \times 7 = 1{,}7$. Lado direito: $1{,}6 + 0{,}2 = 1{,}8$. Entrar hoje sai um pouco melhor, e a diferença é pequena demais para decidir sozinha. (b) $1 + 0{,}1(H-1) = 1{,}8$ dá $H = 9$. (c) Reduzir a mistura: garantir que ela saia sozinha do congelamento, com $g$ perto de 1. Aí adiar custa $1{,}2$ e vence com folga. Ou entrar para 5% das pessoas hoje, o que divide o dano sem mudar as chances.
:::

::: exercicio 3. A fila de janeiro
A equipe deixa prontas 4 mudanças por dia útil e consegue publicar e observar 5. O congelamento dura 20 dias úteis. (a) Quantos dias úteis até a fila zerar? (b) A gerente propõe publicar 20 por dia na primeira semana. O que acontece com o risco? (c) Que fração do ano essa equipe pode passar congelada sem que a fila cresça para sempre?
:::

::: solucao
(a) $\rho = 0{,}8$, e $20 \times 0{,}8/0{,}2 = 80$ dias úteis, quatro meses. (b) Com 20 por dia, a fila de 80 some em uma semana. Cada incidente passa a ter 20 suspeitas, e com 1,6% de chance por mudança a chance de ao menos um incidente por dia vai a $1-0{,}984^{20} \approx 28\%$, contra 8% com cinco. E a equipe só consegue observar 5: as outras quinze entram sem ninguém olhando. (c) Menos de $1-0{,}8 = 20\%$ dos dias úteis, cerca de 50 dias. O calendário rígido da parte "Veja acontecer" fecha 160.
:::

::: exercicio 4. Meça o seu efeito janeiro
Você tem três anos de registros: data de cada mudança, data de cada incidente e, em parte deles, a mudança que o causou. O congelamento vai de 15 de dezembro a 5 de janeiro. Que comparação você faz para saber se o período seguinte é pior, e que erro precisa evitar?
:::

::: solucao
Compare a taxa de incidentes **por mudança** e **por dia** nas três semanas depois do congelamento com a das mesmas semanas do calendário em outro mês sem parada, como agosto. As duas taxas respondem a coisas diferentes. Se a taxa por dia sobe e a por mudança não, o problema é volume. Se a por mudança sobe, há mistura ou pressa.

Erros a evitar. Contar só incidentes com mudança identificada: em janeiro a equipe está mais cheia e preenche menos. Comparar com dezembro, que estava parado. Esquecer que o uso também volta em janeiro, como no Slack: separe os incidentes de carga. Com três anos, os números são pequenos; mostre a contagem, e não só o percentual.
:::

::: exercicio 5. Dois congelamentos curtos ou um longo?
Pelo modelo de fila desta aula, compare um congelamento de $T$ dias com dois de $T/2$, separados por tempo suficiente para a fila zerar. Mostre que o tempo total de recuperação é igual, e que a espera acumulada das mudanças cai pela metade.
:::

::: solucao
O tempo de recuperação é $T\rho/(1-\rho)$, proporcional a $T$. Dois períodos de $T/2$ somam o mesmo total.

A espera acumulada é a área sob a curva da fila. Em um congelamento de $T$ dias, a fila sobe de 0 a $\lambda T$ e depois desce até 0 em $T\rho/(1-\rho)$ dias. É um triângulo de altura $\lambda T$ e base $T + T\rho/(1-\rho) = T/(1-\rho)$. A área é $\dfrac{\lambda T^2}{2(1-\rho)}$. Com $T/2$, cada triângulo tem um quarto da área, e dois somam metade. A espera cresce com o **quadrado** da duração. É o argumento matemático contra o congelamento único de fim de ano: três paradas curtas em volta das datas esperam menos que uma longa por cima de todas.
:::

::: exercicio 6. O calendário de quem não é banco
Escolha um serviço de fora do setor financeiro: a matrícula de uma universidade, a marcação de consultas de um posto de saúde ou a venda de ingressos de um teatro. Escreva três datas críticas, diga para cada uma se o motivo é mais gente, menos equipe ou falta de segunda chance, e aponte uma data que só o atendimento conheceria.
:::

::: solucao
Um exemplo com o posto de saúde. **Primeiro dia de abertura da agenda do mês**: mais gente, e sem segunda chance, porque as vagas acabam. **Semana da campanha de vacinação**: mais gente, em horário concentrado. **Entre o Natal e o Ano-Novo**: menos equipe para consertar, com movimento normal ou baixo; escala de plantão resolve melhor que parada.

A data que só o atendimento conhece: o dia em que passa o ônibus da zona rural. Naquele dia, meia hora fora do ar custa a viagem inteira de quem veio. Nenhuma lei, nenhum painel e nenhuma agenda contábil mostram isso.

Uma resposta fraca lista feriados. Uma boa diz **para quem** o dia é crítico.
:::

```svg alt="Um triângulo grande em cima e dois pequenos embaixo, com metade da altura e metade da base cada um" legenda="A altura é o número de mudanças na fila; a área é a espera somada. Cada triângulo pequeno tem um quarto da área do grande."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Dividir a parada corta a espera ao meio</text><path d="M30 120H388M30 240H388" stroke="#a9b7c6" stroke-width="2"/><path d="M40 120L130 56L310 120Z" fill="#fb8b8b" opacity=".85"/><text x="318" y="84" font-size="15" text-anchor="start" fill="#fb8b8b">uma longa</text><path d="M40 240L85 208L175 240ZM205 240L250 208L340 240Z" fill="#34d399" opacity=".85"/><text x="200" y="184" font-size="15" text-anchor="middle" fill="#34d399">duas curtas</text><text x="40" y="140" font-size="15" text-anchor="start" fill="#a9b7c6">fila ao longo do tempo</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">Área = espera total</text></svg>
```

## Um caso de qualificação: a semana do dia 20
::: exercicio 7. Caso para prova de qualificação
**Os fatos.** O Banco Alameda, fictício, está na terceira onda da migração. É quinta-feira, 16 de dezembro de 2027. O calendário parou os serviços de pagamento do dia 16 ao dia 21.

1. Às 9h, a equipe descobre que o sistema novo arredonda para baixo o rendimento de uma aplicação. Diferença média de 3 centavos por cliente, em 210 mil clientes. O extrato sai no dia 31.
2. Às 10h, o fornecedor da biblioteca de acesso publica uma correção de segurança, nota 9,1, "sem exploração conhecida".
3. A diretoria comercial pede para ligar no dia 17 o novo limite do cartão, já testado, prometido na campanha de Natal.
4. A fila tem 74 mudanças prontas. A equipe publica e observa 5 por dia útil, e ficam prontas 4.
5. O contrato de manutenção do sistema antigo prevê parada do fornecedor na madrugada do dia 19, avisada em outubro para um endereço de correio de alguém que saiu.
6. Na semana, o plantão são as mesmas três pessoas do ano passado.
7. Em 2026, a volta de uma mudança no dia 18 levou 50 minutos. O ensaio deste ano deu 9.

**A pergunta.** O que entra, o que espera, e o que você faz com a semana seguinte? Uma página para Denise, com o motivo de cada linha.
:::

::: solucao
**O arredondamento espera.** É defeito real, com 210 mil pessoas. O dano não cresce até o dia 31, e pode ser corrigido com acerto antes do extrato. Entra no dia 22, primeiro dia livre, com o recálculo conferido. Vale avisar hoje a área que emite o extrato. Quem tratou como emergência por causa do número de clientes confundiu tamanho com urgência.

**A correção de segurança é a decisão difícil.** Duas respostas passam. *Entrar já*, para poucos primeiro, porque a peça protege o acesso e a nota é alta; exige volta ensaiada nela, e não no ensaio geral de 9 minutos. *Esperar até o dia 22 com proteção no lugar*: bloquear o caminho de ataque por configuração, vigiar tentativas e escrever o gatilho: "se surgir exploração conhecida, entra em duas horas". Não passa: esperar sem gatilho. O passado mostra que o "sem exploração" muda em um dia.

**O limite do cartão não entra ligado para todos.** Não é emergência. A promessa de campanha é um custo, e não um risco maior. Alternativa: ligar para uma lista pequena, ou honrar a promessa por atendimento até o dia 22. Também é preciso perguntar como a campanha foi marcada sem ler o calendário. A resposta é de processo.

**A parada do fornecedor é o achado do caso.** Cai na madrugada do dia 19, véspera do pico, no sistema para onde a volta aponta. Se a volta for necessária naquela hora, ela não existe. Ligar hoje e pedir adiamento; se for impossível, nada que dependa dessa volta fica em observação no dia 19. Trocar o endereço do aviso por uma caixa da equipe.

**A fila de 74** cresce 4 por dia útil durante a parada. No ritmo de 5, leva mais de 74 dias úteis para zerar. Publicar tudo no dia 22 é a pior saída. Uma boa página propõe três filas: as que reduzem risco primeiro; as pequenas, no ritmo; e as que ninguém mais precisa, que saem da lista. Perguntar uma a uma costuma eliminar várias.

**As três pessoas.** Revezar já, com nome. Uma equipe cansada piora a chance de cada decisão acima.

**Critérios de correção.** Separou urgência de tamanho? Deu gatilho escrito à falha de segurança? Achou o conflito entre a volta e a parada do fornecedor? Fez a conta da fila? Distinguiu promessa de risco? Tratou o plantão? Disse o que o fato 7 prova e o que não prova: 9 minutos é ensaio, sem pico? Quem respondeu "tudo espera, é dia parado" cumpriu a folha e não leu os fatos.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Depois de um congelamento anunciado, as mudanças do primeiro dia aberto causam mais problemas que as de um dia comum, por mudança?

**Material.** Projetos abertos que congelam em datas publicadas e registram cada alteração. O estudo do Kubernetes publicou dados e programas, e olhou para a corrida **antes** do portão. Aqui interessa o outro lado: a primeira semana depois que ele reabre.

**Método.** Para cada reabertura, compare as alterações dos três primeiros dias com as de dias comuns do mesmo ciclo. Acompanhe todas pelo **mesmo** número de dias a partir da entrada, para não repetir o erro que o estudo original denuncia. Ajuste por tamanho, tipo e autoria. Como controle, invente uma reabertura falsa no meio do ciclo e verifique que ela não mostra efeito.

**O que publicar.** O plano antes dos dados, a lista de alterações e o resultado, inclusive se for nulo.

**Ameaças.** Projeto aberto não tem clientes esperando nem pico de uso. "Problema" aqui é alteração revertida ou consertada depois, e muita falha nunca é ligada à sua origem. Um resultado nulo com poucas reaberturas diz pouco.

## Para segunda-feira: o calendário em uma hora
1. **Dez minutos.** Escolha **um** serviço. Escreva as datas em que uma falha nele é bem pior. Para cada uma, diga por quê: mais gente, menos equipe ou sem segunda chance.
2. **Dez minutos.** Mande a lista a três pessoas: atendimento, folha ou finanças, e o maior fornecedor. Pergunte o que falta.
3. **Quinze minutos.** Pegue os últimos vinte defeitos causados por mudança e veja em quantos dias foram percebidos. Use os 80%.
4. **Dez minutos.** Marque as janelas em um calendário e conte os dias que sobraram. Se for menos de um terço, separe por tipo de mudança antes de publicar.
5. **Dez minutos.** Escreva o caminho de emergência em sete linhas, com três nomes e telefones.
6. **Cinco minutos.** Escreva a primeira linha do dia seguinte: quantas mudanças saem por dia, e em que ordem.

# lembrar
## O que está firme e o que é aposta
**Está firme**, porque é regra lida na fonte em 29 de dezembro de 2026: o salário mensal até o quinto dia útil, com o sábado na contagem da fiscalização; o restante do 13º até 20 de dezembro; o FGTS até o dia 20; o Pix disponível o tempo todo. Regras mudam. A data da leitura faz parte da afirmação.

**Está firme**, porque foi demonstrado, dentro das suposições do modelo: a fila leva $T\rho/(1-\rho)$ para esvaziar; a espera cresce com o quadrado da duração; adiar compensa quando $1+a(H-1)$ passa de $g+e$.

**Está medido, em um lugar**: a corrida acompanha o prazo, e a alteração tardia é menos testada, e não pior, no Kubernetes; a nota de risco escolhe melhor que a lista de especialistas, na Meta; o formulário de risco quase não distinguia nada, no ING.

**É aposta**: que o primeiro dia depois do congelamento seja o pior; que três níveis sejam melhores que dois; que proteger a véspera compense em todo serviço. São práticas razoáveis, à espera de alguém que as meça.

## Parar o relógio ou aprender a andar na chuva?
::: debate Três posições sobre os dias parados
**"Pare tudo."** Quem vive da operação no fim do ano lembra que a regra curta é a única que se cumpre às duas da manhã. Exceção gera discussão, e discussão gera erro. Tem razão quando a volta é lenta, a equipe é pequena e o serviço é um só.

**"Congelar é sintoma."** Quem defende entrega contínua diz que a organização que tem medo de mudar em dezembro deveria ter medo o ano inteiro. O caminho é diminuir cada mudança até que ela não assuste. O programa DORA sustenta que aprovações pesadas levam a lotes maiores e menos frequentes, com mais risco [@dora2026]. Tem razão sobre a causa. Subestima o cliente que recebe hoje.

**"Congele o risco, e não o calendário."** É a posição da Meta e da equipe do Prime Video: deixar passar o que é seguro e segurar o resto [@mockus2025; @kurup2026]. Tem razão quando existe dado para dizer o que é seguro. O resultado do ING avisa que a nota que a empresa já usa pode não saber.

A posição desta aula é uma sequência. Comece pela regra curta, para um serviço, em poucos dias. Meça a sua classificação de risco enquanto isso. Libere por risco quando ela provar que acerta. E gaste o que economizou em espera para diminuir a volta, que é o que faz o calendário encolher de verdade.
:::

## Problemas em aberto
**Quanto do ganho de um congelamento é adiamento?** **Como investigar:** registrar o destino de cada mudança segurada: entrou depois, mudou, foi abandonada? E se causou problema depois. **Dado:** fila de mudanças de várias empresas, com a mesma definição de incidente. **Ameaça:** só participa quem tem registro bom, e quem tem registro bom costuma ter operação boa.

**O calendário protege ou desloca o dano para quem não está nele?** **Como investigar:** cruzar reclamações por município e data de feriado ou pagamento local com os dias parados do banco. **Ameaça:** reclamação mede quem sabe reclamar, assunto de [aula:audiencia].

**A janela pode ser aprendida?** A curva de quando os defeitos aparecem varia por tipo de mudança. **Como investigar:** estimar uma curva por tipo e simular calendários com janelas diferentes. **Ameaça:** a data em que o defeito foi *percebido* depende de haver alguém olhando, e durante o congelamento olha-se menos.

## O que faria esta aula mudar de conselho
Dois resultados mudariam o texto. Se um estudo com comparação mostrasse que congelar aumenta o dano total, somando o antes e o depois, o conselho passaria a ser "só o dia, só o serviço, e nada além". Se as folhas de pagamento passassem a ser pagas em dias espalhados, o que o pagamento instantâneo já permite, metade desta tabela perderia o sentido. A segunda mudança não depende de tecnologia. Depende de quem paga.

## Se você guardar cinco frases
- Diga qual serviço, qual motivo e até quando. "Dezembro" não é uma regra.
- A hora do dia expõe mais gente que o dia da semana.
- O portão fecha antes do pico, a uma janela de distância, e não na véspera.
- O dia depois do congelamento também é um dia crítico.
- A emergência tem caminho escrito, uma segunda pessoa e revisão depois.
