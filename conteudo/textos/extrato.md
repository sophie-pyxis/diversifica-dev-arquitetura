# ideia
## "Extrato" é uma palavra com onze donos
A primeira passada disse que a jornada só termina no desligamento. Falta dizer **de quê**. No Banco Alameda, que é fictício, a primeira semana do projeto foi gasta em uma pergunta que parecia boba: quem lê extrato?

Iara, a arquiteta, esperava três respostas. Voltou com onze.

| Quem lê | Como chega ao sistema antigo | De quanto em quanto tempo |
|---|---|---|
| Aplicativo e site | Pela fachada | O dia todo |
| Caixa eletrônico | Pela fachada | O dia todo |
| Guichê da agência | Pela fachada, em uma tela antiga | O dia todo |
| Arquivo em PDF para comprovar renda | Pela fachada | Todo dia |
| Compartilhamento pelo Open Finance | Por um serviço próprio, que lê o antigo | Todo dia |
| Atendimento por telefone | Tela do sistema antigo | Todo dia |
| Fechamento do mês | Direto na tabela | Mensal |
| Ouvidoria | Direto na tabela, por consulta | Quando há reclamação |
| Relatório de tarifas para a diretoria | Direto na tabela | Semestral |
| Extrato anual de tarifas e juros | Direto na tabela, em fevereiro | Anual |
| Ensaio de recuperação de desastre | Sistema antigo inteiro | Anual |

As quatro primeiras são a jornada que a cliente vê. As outras sete são a razão de o antigo existir. **Uma fachada só vê quem passa por ela.** Cinco dessas onze leituras iam direto à tabela ou ligavam o sistema inteiro.

```svg alt="Aplicativo, caixa eletrônico e agência passam pela fachada até o extrato antigo. Fechamento do mês, extrato anual e ouvidoria chegam ao antigo por setas tracejadas, sem passar pela fachada" legenda="Azul: quem a fachada vê. Rosa tracejado: quem vai direto. O painel da fachada pode marcar 100% no novo com as três setas de baixo ainda vivas."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="8" y="12" width="150" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="83" y="34" font-size="15" text-anchor="middle" fill="#e6edf3">Aplicativo</text><path d="M158 29L196 71" stroke="#6aaeff" stroke-width="2.5"/><rect x="8" y="54" width="150" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="83" y="76" font-size="15" text-anchor="middle" fill="#e6edf3">Caixa eletrônico</text><path d="M158 71L196 71" stroke="#6aaeff" stroke-width="2.5"/><rect x="8" y="96" width="150" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="83" y="118" font-size="15" text-anchor="middle" fill="#e6edf3">Agência</text><path d="M158 113L196 71" stroke="#6aaeff" stroke-width="2.5"/><rect x="196" y="52" width="86" height="38" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="239" y="76" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Fachada</text><path d="M282 71L303 71" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M312 71l-12 -7v14z" fill="#facc15"/><rect x="312" y="34" width="80" height="218" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="352" y="138" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">Extrato</text><text x="352" y="158" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">antigo</text><rect x="8" y="146" width="166" height="34" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="91" y="168" font-size="15" text-anchor="middle" fill="#e6edf3">Fechamento do mês</text><path d="M174 163L303 163" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="6 5" fill="none"/><path d="M312 163l-12 -7v14z" fill="#f472b6"/><rect x="8" y="188" width="166" height="34" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="91" y="210" font-size="15" text-anchor="middle" fill="#e6edf3">Extrato anual</text><path d="M174 205L303 205" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="6 5" fill="none"/><path d="M312 205l-12 -7v14z" fill="#f472b6"/><rect x="8" y="230" width="166" height="34" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="91" y="252" font-size="15" text-anchor="middle" fill="#e6edf3">Ouvidoria</text><path d="M174 247L303 247" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="6 5" fill="none"/><path d="M312 247l-12 -7v14z" fill="#f472b6"/><text x="243" y="152" font-size="15" text-anchor="middle" fill="#f472b6">por fora</text></svg>
```

O caso do middleware contado por Ian Cartwright, Rob Horn e James Lewis termina assim: tudo trocado, tráfego no novo, e relatórios importantes pararam de bater. Eles liam uma tabela interna que ninguém tinha listado [@cartwright2021]. Os mesmos autores deram nome a esse tipo de leitor, que junta dados de muitas áreas para apoiar decisões e enfia raízes na estrutura do sistema antigo [@cartwright2022].

## Quatro momentos em que alguém diz "acabou"
A palavra "pronto" tem dono também. Cada área encerra o projeto em um dia diferente, e nenhuma mente.

::: definicao Jornada migrada
Seja $K$ o conjunto de quem lê a jornada, $V$ o sistema antigo e $N$ o novo. A jornada está **migrada** quando as quatro condições valem ao mesmo tempo:
1. **Tráfego:** todo pedido de todo $k \in K$ é respondido por $N$.
2. **Dado:** $N$ não depende de $V$ para responder.
3. **Obrigação:** tudo o que $V$ guardava por exigência de lei, contrato ou auditoria tem outro lugar e outro responsável.
4. **Conta:** $V$ está desligado, sem licença, sem máquina e sem plantão.
:::

A definição é da aula. A ordem importa: a segunda é a que a captura de mudanças disfarça. Com 100% do tráfego no novo, o extrato da Alameda ainda nascia no banco antigo e chegava por cópia. Se o antigo parasse, o novo continuaria rápido, correto e congelado na última hora boa.

Um corolário evita uma briga de reunião. O extrato é uma leitura de movimentos que **outro** sistema grava. Enquanto a conta corrente gravar no antigo, a condição 2 não se cumpre para a jornada inteira. O que o projeto do extrato pode encerrar é a parte dele: programas, telas, tabelas derivadas e rotinas. Dizer isso no mês 1 evita prometer no mês 8 o desligamento de uma máquina que tem outros moradores. A sequência inteira de um banco é assunto de [aula:ondas].

## O extrato é um documento, e a regra brasileira diz o que vai nele
Quem trata o extrato como tela erra no requisito mais barato de cumprir. Várias normas falam dele pelo nome. A leitura abaixo foi feita em 29 de dezembro de 2026, nos textos do Banco Central, e serve para saber que perguntas levar à área jurídica. Não substitui a resposta dela.

| O que a norma pede | Onde | O que isso muda na migração |
|---|---|---|
| Para pessoa natural, dois extratos por mês sem tarifa, com os últimos 30 dias, no guichê ou no autoatendimento, e consulta pela internet sem tarifa | [@cmn3919, art. 2º] | O caixa eletrônico é parte da jornada, e não um resto |
| Tarifa debitada precisa aparecer no extrato de forma clara, com nome padronizado nos serviços prioritários | [@cmn3919, art. 17] | "Tarifa" cortada para caber na coluna é defeito, mesmo com o valor certo |
| Até 28 de fevereiro, extrato consolidado do ano anterior, com tarifas, juros e encargos mês a mês | [@cmn3919, art. 19] | Existe um leitor que aparece **uma vez por ano** |
| Redação clara em extratos, com datas, valores e encargos; identificação de quem recebeu o pagamento; fornecimento em tempo adequado | [@cmn4949, art. 4º] | Texto e atraso são requisitos, ao lado do valor |
| Registro das operações conservado por pelo menos dez anos, contados do primeiro dia do ano seguinte ao da operação | [@bcb3978, art. 28 e 67] | Desligar não é apagar |
| Trilhas de auditoria do processamento de ponta a ponta, com tempo de guarda definido | [@cmn4893, art. 3º, § 7º] | A comparação e a troca de rota também deixam rastro |
| Pelo menos doze meses de histórico no compartilhamento de transações | [@conjunta1, art. 5º, § 5º] | O recorte de dados do novo não pode ser de 90 dias |

A última linha tem um detalhe que só aparece no manual. A versão 8.0 entrou em vigor em 3 de novembro de 2026. Ela pede que a descrição da transação compartilhada seja, como regra geral, a mesma que a pessoa vê no histórico do aplicativo ou do site [@bcb759]. Logo, trocar "PGTO ALUGUEL" por "Pagamento de aluguel" na tela nova muda também o que outro banco recebe. Uma melhoria de texto virou mudança de contrato entre instituições.

## O que fica com as aulas vizinhas
Por que o extrato, e não o saldo ou a transferência, é uma conversa de [aula:primeirajornada]. A comparação de respostas tem aula própria, [aula:sombra], e mover o banco com carga e captura também, [aula:migrarbanco]. Decidir quem grava é de [aula:fonteverdade]. O ponto sem retorno é de [aula:corte]. A peça que desvia está em [aula:fachada], e o custo de manter dois sistemas, em [aula:dualrun].

Aqui essas peças aparecem juntas, em um caso só, na ordem em que doem.

# imagine
## O portão, a linha da madrugada e a gaveta do terminal
A mudança de terminal acerta no essencial: o último a sair é quem quase ninguém vê.

Ela engana em um ponto. A linha da madrugada roda uma vez por mês, e quem espera um mês a encontra. No extrato há uma linha que só passa em fevereiro. Nenhum guarda no portão, por mais atento, a veria em outubro.

Ela engana também sobre o que se fecha. Um terminal vazio é um prédio. Um sistema antigo é um prédio com uma gaveta: dez anos de bilhetes que alguém pode pedir. Trancar o portão com a gaveta dentro resolve a obra e cria um problema para quem vier perguntar.

E a imagem esconde quem se perde no caminho novo. A placa mudou de cor, o ponto mudou de lado, e a pessoa que decorou o trajeto volta para casa. Nos números, ela aparece como "queda de uso do canal antigo", que é o que o projeto queria ver.

# preveja
## "Nenhuma diferença quer dizer nenhum erro"
Caio, da tecnologia, tinha razão em comemorar: 60 mil respostas comparadas em um dia, nenhuma diferente. O que esse zero garante?

A medicina enfrentou a mesma pergunta. Uma cirurgia feita em algumas dezenas de pessoas sem complicação é segura? Ernst Eypasch e colegas lembraram aos cirurgiões uma conta curta. Quando nada de ruim foi visto em $n$ casos, o risco ainda pode chegar a cerca de $3/n$, com 95% de confiança [@eypasch1995]. Lemos o resumo, e a conta é refeita adiante.

Com 60 mil comparações, o teto é de 5 em 100 mil. Parece nada. Em 6 milhões de consultas por dia, são **300 extratos errados** por dia, todos compatíveis com o zero da planilha. O zero é uma informação sobre o tamanho da amostra tanto quanto sobre o sistema.

## "Dois minutos de atraso pegam pouca gente"
O segundo palpite trata o atraso e a consulta como coisas sem ligação. No dia de pagamento, elas têm a mesma causa.

Arna Olafsson e Michaela Pagel estudaram pessoas que acompanham contas por um aplicativo financeiro. O resumo do trabalho diz que a **chegada da renda faz as pessoas entrarem no aplicativo**. Diz também que a atenção cresce quando há dinheiro em conta e cai quando há dívida [@olafsson2017]. É um grupo que escolheu usar aquele aplicativo, e não a população de um banco.

A consequência para o Alameda é nossa. O salário que congestiona a cópia é o mesmo que faz abrir o extrato. **O pior atraso e o maior público chegam na mesma manhã.** Uma média do mês esconde os dois. Quem decide pela média está planejando para o dia 17.

## "Ninguém usou, pode desligar"
A terceira previsão confunde duas frases: *não vi uso* e *não há uso*. Entre elas há um medidor, um período e um conjunto de portas vigiadas. O aplicativo sumiu do registro porque migrou. A ouvidoria podia ter sumido porque a consulta dela nunca passou pelo registro.

Na Meta, a ferramenta que remove programas sem uso junta duas buscas: quem **cita** o componente no código e quem o **chamou** de verdade, pelos registros de operação [@meta2023b]. As duas falham em lugares diferentes. A empresa conta que, mesmo assim, há remoções erradas que viram aprendizado. E, quando uma porta ainda recebe um único pedido por dia, a decisão de fechá-la **não é da ferramenta**: é do negócio [@meta2023a].

Foi exatamente o que aconteceu no mês 10 do Alameda. O pedido dizia "ninguém usou em 7 dias". A frase era correta e respondia a outra pergunta.

# rodar
A primeira passada mostrou uma manhã. Aqui está a jornada inteira, com cinco programas que rodam na sua máquina, sem rede. O banco, as pessoas e os valores são inventados.

```svg alt="Barras em escada: inventário nos meses 1 e 2, sombra em 3 e 4, 1% e 25% de 5 a 7, 100% de 8 a 10, pausas em 11 e 12, arquivo e fim de 13 a 15" legenda="O tráfego chega a 100% no mês 8. A jornada acaba no 15. Quase metade do tempo fica depois da festa."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="10" y="14" width="47" height="24" rx="6" fill="#a9b7c6" fill-opacity=".35" stroke="#a9b7c6" stroke-width="2.5"/><text x="65.4" y="32" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">inventário</text><rect x="61" y="46" width="47" height="24" rx="6" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2.5"/><text x="116.19999999999999" y="64" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">sombra</text><rect x="112" y="78" width="72" height="24" rx="6" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2.5"/><text x="192.39999999999998" y="96" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">1% e 25%</text><rect x="188" y="110" width="72" height="24" rx="6" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2.5"/><text x="268.6" y="128" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">100%</text><rect x="264" y="142" width="47" height="24" rx="6" fill="#f472b6" fill-opacity=".35" stroke="#f472b6" stroke-width="2.5"/><text x="254.0" y="160" font-size="15" text-anchor="end" fill="#f472b6" font-weight="700">pausas</text><rect x="315" y="174" width="72" height="24" rx="6" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2.5"/><text x="304.79999999999995" y="192" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">arquivo e fim</text><text x="21.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="122.6" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="198.79999999999998" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><text x="249.6" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="325.79999999999995" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">13</text><text x="376.59999999999997" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">mês</text></svg>
```

## Meses 1 e 2: a lista, e o registro que ainda não existia
A equipe fez três buscas, porque cada uma enxerga um tipo de leitor. Na **agenda de tarefas** apareceram o fechamento e o relatório semestral. No **registro de acesso ao banco** apareceram a ouvidoria e uma conta de serviço sem dono. Nas **conversas** apareceu o extrato anual. Quem contou foi Lurdes, que o produz há nove anos: "Eu ligo o programa na segunda semana de fevereiro. Fora disso, nem lembro que ele existe."

A busca revelou outro defeito. O registro de acesso guardava 90 dias. Um leitor anual é invisível para um registro que esquece em três meses. Moacir mudou a guarda para 14 meses no mesmo dia. **Foi a decisão mais barata do projeto, e só valia se fosse tomada no começo:** ninguém consegue registrar o passado.

## Meses 3 e 4: na sombra, a primeira semana é sobre o comparador
O sistema novo passou a receber uma cópia de cada consulta, sem que ninguém visse a resposta. No primeiro dia, 38% das respostas eram diferentes. Quase nenhuma por erro de conta.

```python rodar
antigo = [
    ("05/06", "PGTO ALUGUEL", -1200.0),
    ("05/06", "TAR PACOTE SERV", -29.9),
    ("05/06", "SALARIO", 3100.0),
]
novo = [
    ("2028-06-05", "Salário", 3100.0),
    ("2028-06-05", "Pagamento de aluguel", -1200.0),
    ("2028-06-05", "Pacote", -29.9),
]
NOMES = {
    "PGTO ALUGUEL": "Pagamento de aluguel",
    "SALARIO": "Salário",
    "TAR PACOTE SERV": "Tarifa: pacote de serviços",
}


def limpa_antigo(linha):
    data, texto, valor = linha
    dia, mes = data.split("/")
    return f"2028-{mes}-{dia}", NOMES[texto], valor


def compara(a, b):
    so_antigo = sorted(set(a) - set(b))
    so_novo = sorted(set(b) - set(a))
    return so_antigo, so_novo


print("iguais sem arrumar?", antigo == novo)
velho, recente = compara(map(limpa_antigo, antigo), novo)
print("sobra no antigo:", velho[0][1])
print("sobra no novo:  ", recente[0][1])
somas = [sum(v for *_, v in lado) for lado in (antigo, novo)]
print("soma igual?", round(somas[0] - somas[1], 2) == 0)
```

Depois de arrumar data, ordem e nomes, sobra uma linha. O valor bate. A soma bate. O que falta é a palavra **tarifa**. Um comparador que só olhasse valores daria a resposta por igual, e o banco teria uma tela que esconde uma cobrança.

Arrumar antes de comparar é necessário, e cada arrumação é uma diferença que você decidiu não ver. A lista delas precisa de dono e de motivo, porque vira parte do acordo. No Alameda, a coluna "motivo" da linha da ordem dizia: "a ordem dentro do mesmo dia não tem significado". Rosa, do atendimento, discordou. Muita gente confere de cima para baixo com o caderno na mão. A ordem foi restaurada.

## Mês 5: quanto vale um zero
Zero diferença em mil comparações e zero em seis milhões são duas notícias. A conta sai de uma pergunta: que taxa de erro $p$ ainda teria 5% de chance de não aparecer em $n$ sorteios? É a que resolve $(1-p)^n = 0{,}05$.

```python rodar
CONSULTAS = 6_000_000


def teto(n):
    return 1 - 0.05 ** (1 / n)


print("comparadas   teto de erro    erros por dia")
for n in (1_000, 60_000, 1_500_000, 6_000_000):
    erros = teto(n) * CONSULTAS
    print(f"{n:10}   1 em {1 / teto(n):9.0f}   {erros:12.0f}")

print("\ndias de sombra até 3.000 casos de cada tipo")
for tipo, um_em in (
    ("conta comum", 1),
    ("conta conjunta", 40),
    ("conta com bloqueio", 20_000),
    ("troca de titular", 100_000),
):
    print(f"{tipo:20} {3_000 / (CONSULTAS / um_em):8.1f}")
```

A primeira tabela mostra por que a sombra vem antes do 1%. Na sombra, todas as consultas são comparadas, e um dia de zeros limita o erro a três por dia. No 1%, seriam 300.

A segunda tabela é a mais útil. Os casos não vêm em quantidades iguais. Um dia de sombra dá certeza sobre a conta comum e quase nenhuma sobre a troca de titular, que levaria 50 dias para juntar três mil exemplos. A escolha da equipe foi não esperar: montou uma coleção com esses casos raros e a passou pelos dois sistemas à noite. **O erro costuma morar onde a amostra é pequena.**

A conta supõe casos sorteados e independentes. Um defeito que só aparece no último dia do mês não é nenhuma das duas coisas. Por isso a sombra atravessou dois fechamentos antes de alguém falar em 1%.

A subida para 1% começou por quem trabalha no banco. É um bom começo, porque essas pessoas sabem descrever um defeito, e um mau retrato. Todas recebem o salário no mesmo dia, do mesmo pagador. Quase nenhuma tem conta conjunta com os pais, conta de comércio ou bloqueio judicial. Quase todas usam telefone novo. O zero dessa semana dizia pouco sobre a cidade. Por isso a etapa teve duas metades: duas semanas de funcionários, para ouvir relatos, e duas de pessoas sorteadas entre todas as faixas de conta, para medir. Como escolher o grupo é assunto de [aula:coorte].

## Mês 6: a manhã dos 130 segundos, por dentro
Moacir explicou que a fila cresce no dia do salário. Dá para refazer a conta dele. A captura aplica 3.000 movimentos por segundo. Em dia calmo, chegam 1.200. No dia 5, chegaram 4.000 por segundo, durante seis minutos e meio.

```python rodar
CAPTURA, CALMO, PICO = 3000, 1200, 4000


def simula(captura):
    fila, pior, acima = 0, 0, 0
    for segundo in range(1200):
        chega = PICO if 60 <= segundo < 450 else CALMO
        fila = max(0, fila + chega - captura)
        atraso = fila / captura
        pior = max(pior, atraso)
        acima += atraso > 5
    return pior, acima


print("captura por segundo   pior atraso   tempo acima de 5 s")
for captura in (3000, 3500, 3900, 3950, 4500):
    pior, acima = simula(captura)
    longe = f"{acima / 60:.1f} minutos"
    print(f"{captura:19}   {pior:9.1f} s   {longe:>17}")
```

```svg alt="Gráfico do atraso. Fica em zero, sobe em linha reta de 1 a 7,5 minutos até 130 segundos enquanto os salários entram e desce até perto de 11 minutos. Uma linha tracejada marca o limite de 5" legenda="Faixa amarela: chega mais do que a captura aplica. O atraso só para de subir quando ela acaba, e ainda leva minutos para descer."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="200" y="22" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Atraso da cópia, em segundos</text><path d="M46 40V196H390" stroke="#a9b7c6" stroke-width="2" fill="none"/><rect x="77" y="40" width="203" height="156" fill="#facc15" fill-opacity=".12"/><text x="150.0" y="58" font-size="15" text-anchor="middle" fill="#facc15">salários entram</text><path d="M46.0 196.0H77L280 46.5L389 192.6" stroke="#fb8b8b" stroke-width="3.5" fill="none"/><path d="M46 190.2H390" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="38" y="51.5" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">130</text><text x="38" y="188.25" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">5</text><text x="77.2" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">1 min</text><text x="280.0" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">7,5</text><text x="384.0" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">11</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">minutos desde o começo da medida</text></svg>
```

O 130 da primeira passada sai daí: $390 \times (4000-3000)/3000$. E o quadro diz algo que surpreendeu Caio. Subir a captura em 17%, para 3.500, ainda deixa quase um minuto de atraso. Só perto de 3.950 o limite de 5 segundos é respeitado. **A tolerância de 5 segundos quase não ajuda:** para um pico longo, a captura precisa ter o tamanho do pico, e não da média. A seção "Linha a linha" mostra a regra geral.

O pico durou seis minutos e meio. O atraso ficou acima do limite por quase dez. Quem olhou o tráfego às nove e dez viu tudo normal e concluiu que o problema tinha passado.

## Mês 7: quantas pessoas veem o dado velho
O limite de 5 segundos parecia severo demais para as finanças. Quanto se perde com 30? A resposta depende de quando as pessoas conferem. Suponha que 30% das consultas venham logo depois de um movimento da própria pessoa, e que o intervalo entre o movimento e a consulta tenha média de dez minutos.

```python rodar
from math import exp

NO_NOVO = 1_500_000
LOGO_DEPOIS, MEDIA = 0.30, 600

print("atraso   consultas sem o movimento recente")
for atraso in (5, 30, 130, 600):
    chance = 1 - exp(-atraso / MEDIA)
    velhas = NO_NOVO * LOGO_DEPOIS * chance
    print(f"{atraso:4} s   {velhas:12.0f}")
```

Com 5 segundos de atraso o dia inteiro, cerca de 3.700 consultas não mostram o que a pessoa acabou de fazer. Com 30, são 22 mil. Com 130, perto de 88 mil. É um retrato do pior caso, já que o atraso não dura o dia todo. A forma ensina: no começo da curva, cada segundo pesa por igual, e **não existe um número a partir do qual ninguém percebe**. O limite é uma escolha sobre quantas Rosas vão atender o telefone.

A captura foi reforçada para 4.500 no mês 7, e o dia 5 seguinte passou com atraso máximo de 2 segundos. A mudança para 100% veio no mês 8.

## Mês 10: o pedido de desligar e a janela
O tráfego estava no novo havia dois meses. A equipe olhou 7 dias e não viu ninguém. O programa refaz a busca com janelas diferentes, contando os dias desde o último uso de cada leitor.

```python rodar
ultimo_uso = {
    "fechamento do mês": 12,
    "ouvidoria": 40,
    "aplicativo": 61,
    "relatório semestral": 97,
    "extrato anual": 242,
    "ensaio de desastre": 324,
}
ja_migrou = {"aplicativo"}

for janela in (7, 35, 100, 400):
    vistos = [nome for nome, dias in ultimo_uso.items() if dias <= janela and nome not in ja_migrou]
    print(f"{janela:3} dias: {len(vistos)}", ", ".join(vistos))
```

```svg alt="Seis pontos em uma linha do tempo: fechamento há 12 dias, ouvidoria há 40, aplicativo há 61, semestral há 97, extrato anual há 242 e ensaio de desastre há 324. Embaixo, barras de 7, 35 e 100 dias" legenda="Cada barra mostra até onde uma janela enxerga. Nem a de 100 dias alcança os dois pontos rosas da esquerda."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="22" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Dias antes do pedido de desligar</text><circle cx="377" cy="54" r="7" fill="#6aaeff"/><text x="362.84" y="59" font-size="15" text-anchor="end" fill="#e6edf3">fechamento, 12</text><circle cx="351" cy="80" r="7" fill="#6aaeff"/><text x="336.8" y="85" font-size="15" text-anchor="end" fill="#e6edf3">ouvidoria, 40</text><circle cx="331" cy="106" r="7" fill="#6aaeff"/><text x="317.27" y="111" font-size="15" text-anchor="end" fill="#e6edf3">aplicativo, 61</text><circle cx="298" cy="132" r="7" fill="#6aaeff"/><text x="283.78999999999996" y="137" font-size="15" text-anchor="end" fill="#e6edf3">semestral, 97</text><circle cx="163" cy="158" r="7" fill="#f472b6"/><text x="176.94" y="163" font-size="15" text-anchor="start" fill="#e6edf3">extrato anual, 242</text><circle cx="87" cy="184" r="7" fill="#f472b6"/><text x="100.68" y="189" font-size="15" text-anchor="start" fill="#e6edf3">ensaio de desastre, 324</text><path d="M388 216H381" stroke="#fb8b8b" stroke-width="6"/><text x="373.49" y="221" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">janela de 7</text><path d="M388 238H355" stroke="#facc15" stroke-width="6"/><text x="347.45" y="243" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">janela de 35</text><path d="M388 260H295" stroke="#34d399" stroke-width="6"/><text x="287.0" y="265" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">janela de 100</text></svg>
```

Com 35 dias, o conserto da primeira passada, aparece o fechamento. É um grande avanço, e deixa quatro leitores no escuro. Dois deles nem uma janela de 100 dias alcança. A regra "maior do que o ciclo mais longo que você conhece" continua certa. O ponto é o **conhece**: foi Lurdes, e não o registro, quem avisou de fevereiro.

## Meses 11 a 15: o fim em cinco tardes
**Mês 11.** Com data anunciada, o antigo ficou fora do ar por uma hora, em uma terça-feira. Ninguém ligou. Na semana seguinte, por um dia. A ouvidoria ligou às 10h20: a consulta deles tinha sido copiada para uma segunda planilha, que ninguém listara.

**Mês 12.** Uma semana inteira fora do ar, atravessando o fechamento. Silêncio. O fechamento já lia do novo.

**Mês 13.** Faltava fevereiro. Esperar custaria mais um mês de dois sistemas, e o erro só apareceria na véspera do prazo. A equipe fez diferente: gerou no novo o extrato anual **do ano anterior** e o comparou com o que tinha sido entregue às pessoas. Acharam uma diferença. O antigo somava os juros do cheque especial pelo dia do débito. O novo, pelo dia da competência. Lurdes levou a questão à área responsável antes de haver prazo correndo.

**Mês 14.** O extrato anual saiu do sistema novo, em 20 de fevereiro, com o antigo parado e ainda inteiro. Os registros que precisam durar dez anos foram para um arquivo, com índice, dona e um teste de leitura feito por alguém de fora do projeto.

**Mês 15.** Moacir apagou os programas do extrato antigo, revogou os acessos e encerrou o contrato. Rosa mandou para o grupo a foto da última tela. Caio escreveu a linha que faltava no diário: *acabou.*

## O diário inteiro, em uma tabela
| Mês | Etapa | O que ficou provado | O que ainda não se sabia |
|---|---|---|---|
| 1 e 2 | Inventário | Onze leitores, com nome | Se havia o décimo segundo |
| 3 e 4 | Sombra | Contas certas, em dois fechamentos | Se as pessoas entenderiam a tela |
| 5 | 1% | A tela funciona para gente de verdade | O dia cheio |
| 6 | 25%, parada | A captura não aguenta o dia 5 | Quanto reforçar |
| 7 | 25%, de novo | Um dia de pagamento dentro do limite | O volume inteiro |
| 8 a 10 | 100% | O volume inteiro | Quem ainda lia o antigo por fora |
| 11 e 12 | Pausas | O décimo segundo leitor: a segunda planilha | Fevereiro |
| 13 e 14 | Ensaio e extrato anual | O leitor mais raro, com um ano de antecedência | Se o arquivo serviria a um estranho |
| 15 | Fim | Tudo o que a definição pede | O que ninguém pensou em perguntar |

A última coluna é a que mantém a equipe honesta. Cada etapa responde a uma pergunta e deixa outra aberta, e a de baixo só começa quando alguém consegue escrever o que falta saber. A última linha não se resolve. Ela é a razão dos 30 dias com a máquina parada e inteira.

# linhas
## O acordo de igualdade, escrito antes do primeiro teste
A primeira linha do diário diz "nenhuma resposta diferente". Diferente em quê? Sem definir, cada diferença vira uma discussão, e quem tem mais pressa ganha. No Alameda, o acordo coube em uma folha.

| Campo | O que conta como igual | O que não se perdoa | Quem decide |
|---|---|---|---|
| Valor de cada movimento | Igual ao centavo | Nada | Contabilidade |
| Saldo mostrado | Igual, no mesmo instante de referência | Saldo sem a hora | Contabilidade |
| Quantidade de movimentos | Igual | Faltar ou repetir uma linha | Contabilidade |
| Ordem no mesmo dia | A do antigo | Trocar de um dia para outro | Atendimento |
| Texto da tarifa | O nome do serviço, inteiro | Sumir a palavra que diz que é cobrança | Área de normas |
| Quem recebeu o pagamento | Nome completo | Abreviação que não identifica | Área de normas |
| Demais textos | Pode melhorar, com lista publicada | Mudar sem avisar o Open Finance | Produto |
| Hora do movimento | Mesma hora de Brasília | Dia trocado perto da meia-noite | Tecnologia |

Repare na última coluna. Tecnologia decide uma linha em oito. Quando o acordo é escrito só por ela, as outras sete saem com a opinião de quem programa. O erro da tarifa cortada nasceu assim: uma pessoa cuidadosa achou a palavra redundante.

A cláusula da meia-noite evitou um defeito comum. Um movimento das 23h58 em Brasília tem outra data no relógio universal. Se o novo grava em horário universal e mostra o dia sem converter, a pessoa paga no dia 30 e lê dia 1º. O valor está certo, a soma está certa, e o extrato do mês está errado.

## Três causas para uma diferença, e só uma é defeito do novo
A equipe do GitHub publicou uma ferramenta que roda o código velho e o novo lado a lado e registra as divergências. A experiência deles tem uma frase que toda migração descobre sozinha: em geral o defeito está no novo, **às vezes está no antigo, ou nos dados** [@toth2016]. Lá também se escreveu por que só testar é pouco: dado de produção tem defeito, as pessoas se acostumam com o que veem, e isso passa a ser o esperado.

No Alameda, as diferenças caíram em três caixas:

- **Defeito do novo.** A maioria. Conserta e repete.
- **Defeito do antigo.** Desde 2011, o antigo mostrava em dobro o estorno feito no mesmo dia da compra. Ninguém reclamava, porque o saldo estava certo.
- **Regra que ninguém escreveu.** O antigo escondia movimentos de um centavo. Parecia defeito. Era um acordo de 2009 para não assustar as pessoas com depósitos de teste.

A segunda caixa abre um dilema de verdade. Copiar o defeito mantém a igualdade e leva o erro para mais dez anos. Corrigir quebra a comparação e muda, sem aviso, o que uma pessoa vê. Cartwright, Horn e Lewis chamam de armadilha a promessa de "tudo igual ao antigo": o esforço é maior do que se imagina, e acaba reconstruindo atalhos que só existiam por causa de limites que já sumiram [@cartwright2021b].

A saída da equipe foi separar no tempo. **Primeiro igual, depois melhor.** O estorno em dobro foi copiado, com um número de registro e uma data. Dois meses depois dos 100%, foi corrigido, com aviso na tela. A comparação nunca precisou conviver com uma correção, e a correção nunca se escondeu atrás da migração. O preço é escrever de propósito um defeito conhecido. Quem não aceita esse preço tem uma alternativa honesta: corrigir **no antigo** antes, e comparar depois.

## Quanto passado carregar
A captura traz o que muda de hoje em diante. O extrato precisa também do que já aconteceu. Quanto? A primeira resposta da equipe foi "90 dias, que é o que o aplicativo mostra". Três leitores da lista a derrubaram.

- O **compartilhamento** pelo Open Finance exige pelo menos doze meses [@conjunta1, art. 5º, § 5º].
- O **extrato anual** de fevereiro precisa do ano anterior inteiro. Em fevereiro, isso quer dizer até quatorze meses para trás.
- O **ensaio** com o ano passado, que ainda nem existia no plano, precisa de mais um ano.

Ficou em 26 meses no sistema novo, e o resto no arquivo. O número saiu dos leitores, e não do tamanho do disco. A carga em si tem dificuldades próprias, como a de não deixar uma linha velha passar por cima de uma nova enquanto o banco continua recebendo gravações. [aula:migrarbanco] trata delas.

Uma armadilha merece menção: o passado foi gravado por **versões anteriores** do antigo. Em 2024, a tarifa de pacote tinha outro código. As respostas de hoje batiam, e o extrato de 2024 saía sem nome. A sombra não viu, porque quase ninguém consulta 2024 em um dia comum. Foi a coleção de casos raros que achou.

## Quantos campos carregar
A captura do extrato já lia quatro cadastros do antigo. Somados, eles têm 310 campos. O extrato usa 27. Dora, analista de dados, fez um pedido que parecia economizar trabalho de todo mundo: "Já que a captura está aberta, tragam tudo. Depois a gente vê o que serve".

O pedido dela tem história. Na última vez em que precisou de um campo novo, Dora esperou cinco semanas. Pedir tudo de uma vez é a resposta sensata de quem aprendeu que cada pedido entra em uma fila. Moacir, que opera a captura, também gostou: configurar "todos" leva um minuto. Rosa, do atendimento, lembrou que dois daqueles campos guardam o motivo de um bloqueio de conta, escrito à mão por quem atendeu. Iara precisava recomendar, e não mandava em nenhum dos três.

| Caminho | O que se ganha | O que se paga |
|---|---|---|
| Levar os 310 | Nenhum pedido novo por um bom tempo | 283 campos sem leitor, que alguém precisa descrever, proteger e apagar no prazo |
| Levar tudo menos o sensível | Quase o mesmo conforto | Alguém precisa achar cada campo sensível hoje, e adivinhar os de amanhã |
| Levar, **pelo nome**, os que respondem a uma pergunta aprovada | O resto não entra, nem por acidente | Cada campo novo é um pedido, e a exploração livre acaba |

A lei brasileira ajuda a escolher. O princípio da necessidade limita o tratamento ao mínimo para a finalidade, com dados pertinentes, proporcionais e não excessivos [@lgpd, art. 6º, III]. "Depois a gente vê" não é uma finalidade.

Existe também uma razão para desconfiar da vontade de levar tudo, e ela vale para quem desenha tanto quanto para Dora. Jiwoong Shin e Dan Ariely fizeram quatro experimentos com um jogo de portas. Quando uma opção ameaçava sumir, as pessoas gastavam esforço e dinheiro para mantê-la, mesmo parecendo pouco interessante, e continuavam gastando depois de informadas sobre os resultados. O último experimento sugere que pesa mais a aversão a perder do que o gosto pela flexibilidade [@shin2004]. Lemos o resumo. Era um jogo de computador, e a ponte para os campos de um cadastro é nossa.

O argumento tem um limite, e foi Dora quem o achou: **"o que não for capturado hoje não volta"**. Um campo que o antigo guarda sem histórico, como a situação atual do pacote de tarifas, muda e apaga o que havia antes. Recusar esse campo agora é perder o passado dele. Iara separou os pedidos por essa pergunta, e não por gosto. Havia três campos sem histórico com uso provável. Os três entraram, com finalidade escrita e uma data para sair se ninguém os usasse.

A escolha final foi de 30 campos: os 27 do extrato e os três de Dora. E veio com um compromisso, porque uma lista curta só é justa quando o caminho para aumentá-la funciona. Pedido de campo tem resposta em **cinco dias úteis**. Se passar disso, vai para a pauta da diretora de dados, e não para uma segunda mensagem. Em três meses, chegaram nove pedidos. Seis entraram, dois já existiam com outro nome, e um esperou a área dizer para quê.

Um grupo ficou de fora por outro motivo. Dora queria os campos de receita de tarifas, e havia dois sistemas com valores diferentes. Ninguém tinha decidido qual deles vale. Carregar os dois daria a impressão de que o assunto era de dados. Definição que falta se resolve com quem responde pelo número, e isso está em [aula:conflitonumero].

::: exercicio Dora pede mais um
Dora escreve: "Preciso do campo de profissão, para um estudo futuro sobre perfis". Responda em até cinco linhas.
:::

::: solucao
"Dora, posso trazer em cinco dias úteis se me disser duas coisas: que pergunta o estudo responde e quem vai usar a resposta. Se o estudo ainda está em desenho, sugiro esperar, porque a profissão tem histórico no antigo e nada se perde até lá. Se quiser, marco uma conversa para ver se uma faixa mais larga já responderia. Fica registrado como pedido em aberto, com o seu nome e a data de hoje."

**Critérios.** Diz o que falta para o sim, em vez de recusar? Verifica se esperar causa perda? Oferece uma versão com menos detalhe? Registra e dá data? Quem respondeu "a LGPD não permite" usou a lei como porta fechada, e errou: ela pede finalidade e proporção, e não proíbe o campo.
:::

Um degrau acima, quem é principal mede a fila: se o prazo de cinco dias estoura toda semana, a regra vira pedágio, e as pessoas voltam a pedir tudo. Quem dirige pergunta o contrário do costume. Em vez de "que dados temos?", "que dados paramos de guardar neste ano?".

## A captura precisa ter quase o tamanho do pico
O programa do mês 6 mostrou um caso. A regra vale para qualquer pico constante.

::: teorema Quanto a captura precisa aplicar
Durante um tempo $T$ chegam $a$ movimentos por segundo, e a captura aplica $c$ por segundo, com $c < a$ e fila vazia no começo. O pior atraso é $T(a-c)/c$. Para que ele não passe de $L$, é necessário e suficiente que

$$ c \;\ge\; a\,\frac{T}{T+L}. $$
:::

::: demonstracao
A fila cresce $a-c$ por segundo e chega ao máximo no fim do pico: $T(a-c)$ movimentos. O último a entrar espera todos os que estão à frente, aplicados a $c$ por segundo. O atraso dele é $T(a-c)/c$, e os que chegaram antes esperam menos. Impor $T(a-c)/c \le L$ dá $Ta - Tc \le Lc$, isto é, $Ta \le c\,(T+L)$. ∎
:::

Com $T = 390$ segundos e $L = 5$, a fração é $390/395 = 98{,}7\%$. A captura precisa aplicar 3.949 dos 4.000. Se o pico durasse dez segundos, a fração seria $10/15$, e dois terços bastariam. **A tolerância ajuda em pico curto e desaparece em pico longo.** Folha de pagamento é pico longo.

Três coisas ficam fora da conta. A chegada real não é constante, e o que manda é o pior trecho. A fila pode não estar vazia quando o pico começa. E a captura que divide o trabalho em várias filas pode ter uma delas cheia com as outras vazias, se todos os salários vierem da mesma empresa. A documentação do serviço de captura da AWS avisa que não há promessa de atraso máximo, e que ele pode chegar a minutos ou mais [@awsdms]. O limite de 5 segundos é, portanto, uma promessa **do banco**, apoiada em uma peça que não promete nada. Alguém precisa medir e ter um plano para quando ela falhar.

## "Quão velho" tem duas réguas
O atraso em segundos parece a medida natural. Peter Bailis e colegas, ao estudar bancos com cópias, separaram duas perguntas. Quanto tempo depois da gravação a leitura já a enxerga? E quantas **versões** atrás ela pode estar [@bailis2012, p. 777]?

Para o extrato, a segunda régua é a que a pessoa sente. Quem não movimentou a conta desde ontem lê um extrato perfeito com uma cópia uma hora atrasada. Quem acabou de pagar o aluguel está **um movimento** atrás com cinco segundos. Daí uma regra mais fina do que o limite global: a tela só precisa do antigo quando **aquela conta** tem movimento que a cópia ainda não recebeu.

Dá para saber isso? Sim, se a gravação devolver um número de ordem, e a leitura disser até qual número a cópia chegou. A mecânica, com as garantias e as provas, está em [aula:lerescrita]. No Alameda ela entrou no mês 7, só para quem tinha pagado algo naquela sessão. A devolução ao antigo, que levava 100% das consultas do dia de pagamento, passou a levar as poucas que precisavam.

## O p95 deixa cinco por cento de fora, e eles têm nome
O tempo do novo era ótimo: 95% das consultas em até 395 milissegundos. E as outras 5%? São 75 mil consultas por dia com um quarto do tráfego. A pergunta certa é se elas estão espalhadas ou concentradas.

Estavam concentradas. A pessoa comum tem trinta movimentos no mês. A padaria da esquina tem quatro mil. A consulta dela demorava seis segundos no novo e dois no antigo, que tinha um índice feito para isso há quinze anos. O p95 geral não se mexia, porque padarias são menos de 5% das consultas. **Uma medida única por jornada deixa um grupo inteiro piorar em silêncio.**

O acordo ganhou uma linha: o p95 vale **para cada faixa de tamanho de conta**, e nenhuma pode ficar pior do que era. O mesmo cuidado serve ao atraso, às diferenças e às reclamações. A conta de juntar grupos e perder o que acontece dentro deles volta em várias aulas deste curso. Aqui ela custaria a confiança de quem usa o extrato para fechar o caixa às dez da noite.

## Uma volta automática que não fica indo e vindo
A regra do primeiro acordo era: passou de 5 segundos, a fachada devolve ao antigo. O atraso, na vida real, treme. A equipe testou a regra com meia hora de medidas de um dia comum.

```python rodar
medidas = [3, 6, 4, 6, 4, 7, 9, 6, 4, 6, 3, 4, 2, 1, 1, 1, 1, 2]


def uma_regra(atrasos, limite=5):
    lado, trocas = "novo", 0
    for atraso in atrasos:
        certo = "antigo" if atraso > limite else "novo"
        trocas += certo != lado
        lado = certo
    return trocas


def duas_regras(atrasos, sai=5, volta=2, calma=3):
    lado, trocas, bons = "novo", 0, 0
    for atraso in atrasos:
        bons = bons + 1 if atraso <= volta else 0
        if lado == "novo" and atraso > sai:
            lado, trocas = "antigo", trocas + 1
        elif lado == "antigo" and bons >= calma:
            lado, trocas = "novo", trocas + 1
    return trocas


print("um limite só:      ", uma_regra(medidas), "trocas")
print("sai em 5, volta em 2:", duas_regras(medidas), "trocas")
```

Com um limite só, a rota troca oito vezes. Para uma pessoa com a tela aberta, o pagamento aparece, some e reaparece. É pior do que um extrato atrasado de forma constante, porque parece que o banco perdeu e achou o dinheiro dela. Com dois limites, um para sair e outro mais exigente para voltar, são duas trocas. O nome técnico é **histerese**, o mesmo truque do termostato que não liga e desliga a cada décimo de grau.

Falta conferir a outra ponta. A volta automática manda gente ao antigo no pior dia do mês. Em junho, o antigo ainda tinha tamanho para isso. Em outubro, com dois meses sem carga, ninguém sabia. A cada mês, a equipe mandou 10% das consultas ao antigo por dez minutos, de propósito. No dia em que esse ensaio parou, a volta deixou de existir, e isso foi escrito no diário com data. É a pergunta de [aula:corte].

## A hora na tela é uma promessa pequena que se cumpre
Rosa pediu que a tela mostrasse a hora da última atualização. O pedido parece um enfeite. É a única linha do projeto que fala com quem não sabe que existe um projeto.

O texto passou por três versões:

1. "Dados atualizados às 9h12." Correta. Rosa perguntou: *e o pagamento que eu fiz às 9h13?*
2. "Movimentos feitos depois das 9h12 podem não aparecer." Melhor. Diz a consequência.
3. "Pagou agora e não apareceu? Ele pode levar alguns minutos para entrar aqui. **Não pague de novo.** Veja o comprovante." Foi a que ficou, e só aparece quando o atraso passa do limite.

A terceira existe por causa de uma pessoa: a senhora que pagou o aluguel duas vezes. As duas primeiras informam. A terceira evita o dano. O comprovante vem do sistema que gravou o pagamento, e não da cópia. Se viesse da cópia, faria a mesma promessa vazia.

O manual do Open Finance também trata a hora como dado: o saldo compartilhado leva a data e a hora da última captura [@bcb759]. Faz sentido que a cliente receba o mesmo cuidado que outra instituição.

## A sombra também é um tratamento de dados
Mandar uma cópia de cada consulta ao sistema novo parece um detalhe de engenharia. São os extratos de todas as pessoas do banco em mais um lugar, com mais uma equipe olhando diferenças. Quem analisa a planilha de divergências vê o aluguel, a farmácia e o salário de alguém.

O Alameda tomou quatro cuidados. A comparação roda **dentro** do ambiente protegido, e a planilha recebe o tipo da diferença e um número de caso, sem nome nem valor. Quem precisa abrir o caso pede acesso, e o acesso fica registrado. As respostas guardadas para comparar somem em sete dias. E o ambiente novo recebeu os mesmos controles do antigo **antes** da primeira cópia, e não depois dos 100%.

A regra de segurança do setor pede trilhas de auditoria do processamento de ponta a ponta, sem abrir exceção para ambiente em teste no trecho que lemos [@cmn4893, art. 3º, § 7º]. A pergunta para a área responsável é direta: *a sombra está na lista de tratamentos de dados do banco?*

## O dinheiro do fim, separado no começo
Quem projeta uma usina nuclear precisa pensar no dia de desmontá-la, a ponto de reservar recursos para isso. Hyrum Wright usa esse exemplo para dizer que software quase nunca é pensado assim: a cultura premia lançar, e o fim fica sem dono [@wright2020].

No Alameda, a reserva foi modesta e mudou o desfecho. O orçamento aprovado no mês 1 tinha uma linha chamada "depois dos 100%": duas pessoas por cinco meses e o arquivo de dez anos. Ela não podia ser usada para outra coisa. No mês 9, com a festa feita, dois projetos novos pediram Moacir e Caio. A linha os segurou.

Sem a reserva, a conta é conhecida. As pessoas saem no dia em que o tráfego chega a 100%, o antigo fica com quem tiver tempo, e cada mês custa 240 mil. **Uma migração que só tem dinheiro até os 100% foi planejada para não terminar.**

## Quem diz "para", e com que informação
Um limite sem dono é uma sugestão. Na manhã dos 130 segundos, Caio retirou o próprio pedido, e isso foi sorte: ele teve grandeza. O diário passou a dizer quem decide cada passo.

| Passagem | Quem autoriza | Quem pode parar sozinho | Prova exigida |
|---|---|---|---|
| Sombra para 1% | Iara | Qualquer pessoa da equipe | Dois fechamentos sem diferença aberta |
| 1% para 25% | Iara e Rosa | Rosa, Moacir ou o plantão | Atraso, tempo e diferenças por faixa de conta |
| 25% para 100% | A diretora de canais | Os mesmos | Um dia de pagamento inteiro dentro do limite |
| 100% para pausas | A diretora de canais, com normas e auditoria | Qualquer área da lista | Todos os leitores com nome e destino |
| Apagar | As mesmas, por escrito | Auditoria | Arquivo testado e 30 dias de máquina parada |

A terceira coluna é a que dá força às outras. **Parar precisa ser mais leve do que avançar.** Avançar pede reunião. Parar pede uma mensagem, e a explicação vem depois. Rosa usou esse direito uma vez, no mês 7, por causa de oito ligações parecidas. Era uma falha do comprovante, sem relação com o extrato. Ninguém a cobrou por isso, e na vez seguinte ela falou cedo de novo.

## Guardar dez anos sem manter o sistema ligado
"Precisamos manter o antigo por causa da lei" foi a frase mais repetida do mês 10. Ela mistura guardar o **registro** com manter o **sistema**. A circular exige conservar informações por no mínimo dez anos [@bcb3978, art. 67]. Não exige que elas morem na máquina de 1998.

O arquivo que substituiu o antigo tem cinco propriedades, e cada uma responde a um pedido que alguém fará:
- **Legível sem o programa velho.** Formato aberto, com o significado de cada campo ao lado.
- **Encontrável.** Índice por conta e por data. Dez anos em fita sem índice são dez anos perdidos.
- **Completo e provado.** Contagem e soma por mês, conferidas com o antigo ainda ligado.
- **Vigiado.** Cada consulta fica registrada, com nome e motivo. É o extrato de milhões de pessoas.
- **Com fim.** O prazo termina, e o dado também. Guardar para sempre não é prudência: é risco sem dono.

O teste de aceitação foi feito por uma pessoa da auditoria, de fora do projeto. Pedido: "o extrato de março de 2019 da conta tal, com as tarifas". Ela levou onze minutos, sem ligar para ninguém. Se tivesse precisado ligar para Moacir, o arquivo dependeria de Moacir, e o mês 15 não teria começado.

# quebre
A primeira passada quebrou a jornada com uma janela curta. Estas são as outras falhas, na ordem em que o calendário as traz. As do Banco Alameda são inventadas. As de fora têm fonte.

## O comparador que esperava, e por isso não via
Por que a comparação do mês 6 deu zero diferença com 130 segundos de atraso? Porque ela era educada. Antes de comparar, esperava a cópia alcançar o antigo. Foi uma boa ideia na sombra: sem a espera, todo atraso apareceria como erro de conta, e a equipe perderia semanas.

Só que a espera apaga do resultado a pergunta que mais importava para quem usa. O comparador respondia: *quando os dados chegam, a conta está certa?* A senhora do aluguel perguntava: *agora, o meu pagamento está aí?* São duas medidas, e cada uma precisa do próprio número no painel.

A lição vale para qualquer teste em paralelo. **Escreva ao lado de cada medida o que ela foi feita para não ver.** No diário do Alameda, a linha ficou assim: "diferenças: zero, sem contar atraso, texto melhorado e movimentos de um centavo". A frase ficou feia e verdadeira.

## O zero que era do medidor
No mês 9, o painel de uso do antigo mostrou zero para o Open Finance. Comemoraram por um dia. O serviço tinha trocado de credencial, e o registro contava pela credencial velha. O uso continuava lá, com outro nome.

Zero é o valor de uma medida que funciona e de uma que quebrou. Para distinguir, é preciso um sinal que **deveria** aparecer. Moacir criou um leitor de mentira: um programa que consulta o antigo todo dia às 4h, com nome conhecido. Se ele some do painel, quem quebrou foi o painel. O dia em que o antigo for desligado, ele será o último a reclamar.

A Meta usa outra proteção contra o próprio medidor. Além de grafos e registros, a ferramenta procura o **nome** do componente em texto puro, em todo o código, porque há chamadas montadas por pedaços de texto que nenhuma análise reconhece [@meta2023b]. É uma busca grosseira, e a grosseria é a virtude dela.

## A última função era a que ninguém via
Em um aeroporto europeu, estudado por Stefan Strobl em seu doutorado, a troca do sistema central de voos chegou ao ponto em que o novo já mandava. O que ainda prendia o antigo? Não eram os voos. Era o que vinha **depois** deles: a extração para a contabilidade e a extração para as estatísticas [@strobl2019, p. 59].

O padrão se repete no middleware de Cartwright, com os relatórios da diretoria, e no Alameda, com o extrato anual. A função que sobra tem três marcas: roda de tempos em tempos, lê direto do banco e pertence a uma área que não foi à reunião de abertura. Um roteiro barato sai daí. No mês 1, convide quem **recebe** números, e não só quem opera telas. Pergunte à contabilidade, às normas, à auditoria e à ouvidoria: *que papel ou arquivo você recebe daqui, e quem reclamaria se ele não chegasse?*

Strobl registra ainda que o projeto do aeroporto fez uma análise extensa dos registros de uso do antigo para achar funções escondidas, e visitou quem trabalhava com ele [@strobl2019, p. 101]. O autor conta essas escolhas entre os fatores de sucesso, em um estudo de quatro casos, sem grupo de comparação.

## O extrato anual que não podia esperar
Suponha que ninguém tivesse falado com Lurdes. O antigo é desligado em novembro. Em janeiro, o ano fecha. Na segunda semana de fevereiro, Lurdes liga o programa, e não há banco para ler. Faltam duas semanas para 28 de fevereiro, com uma obrigação que cita a data [@cmn3919, art. 19].

As saídas possíveis nessa hora são todas ruins: religar uma máquina desmontada, reconstruir a regra de cabeça ou montar o extrato por planilha. Nenhuma foi testada, e o prazo não muda.

A equipe discutiu três caminhos no mês 10, com tempo:

| Caminho | Custo | Risco que sobra |
|---|---|---|
| Esperar fevereiro com o antigo ligado | Quatro meses a 240 mil: 960 mil | A diferença só aparece em fevereiro, com o prazo correndo |
| Desligar e refazer se precisar | Quase nada agora | Descobrir na pior hora |
| Gerar no novo o extrato do ano **passado** e comparar com o que foi entregue | Três semanas de duas pessoas | Regra que mudou este ano não é testada |

Escolheram o terceiro, com um acréscimo: antes de comparar, Lurdes listou o que tinha mudado na regra desde então. Foi assim que o critério dos juros apareceu em janeiro, e não no dia 25 de fevereiro.

A ideia serve para tudo o que é raro. **Um evento anual não precisa ser esperado: pode ser repetido com o ano passado.** Quem tem doze meses de história tem doze fechamentos para ensaiar.

## Quem ficou sem o extrato
O painel dizia que o uso do caixa eletrônico caiu 9% no mês 8. Caio leu como avanço: as pessoas estavam indo para o aplicativo. Rosa pediu para ouvir as ligações.

Uma pesquisa de mestrado no Maranhão observou 12 pessoas idosas, clientes de um mesmo banco, usando o autoatendimento. Todas sacavam e consultavam saldo. **Oito das doze** tiravam extrato ali. Metade usava o caixa com a ajuda de alguém [@castro2017, p. 85 e 86]. É um grupo pequeno, de uma cidade, e não mede o país. Ele mostra **como** o extrato é usado por quem não está no painel do aplicativo.

A tela nova do caixa tinha juntado "saldo" e "extrato" em um botão só, "Minha conta". Para quem projetou, era uma tela a menos. Para quem decorou o caminho, ou o recebeu decorado de uma filha, o extrato tinha sumido. A queda de 9% era isso.

O conserto foi devolver a palavra. A lição de medida é mais larga: em uma migração, **a queda de uso de um canal é ambígua**. Pode ser gente que mudou de caminho ou gente que parou de conseguir. Só se distingue olhando a mesma pessoa: quem deixou de tirar extrato no caixa passou a consultar em outro lugar? No Alameda, um terço não.

O mesmo estudo ouviu os motivos. Entre as pessoas com menos anos de escola, havia desconfiança da máquina: não acreditavam que o dinheiro chegasse à outra pessoa, porque **não viam a entrega**. Entre as com ensino superior, o receio era de assalto [@castro2017, p. 92]. Para quem não vê a entrega, o extrato em papel é a entrega. Tirá-lo do caminho, mesmo por um mês, tira a prova.

O texto também tem consequência de longo alcance. Flavia Carvalho perguntou a 1.019 pessoas o que é débito e o que é crédito. Entre as 480 sem formação em contabilidade, foi forte a concordância com a ideia de que débito é dívida e crédito é direito. A autora vê aí a influência do direito **e do extrato bancário** [@carvalho2012]. Lemos o resumo. Para quem escreve os rótulos de um extrato, é um aviso: essa folha ensina a milhões de pessoas o que as palavras querem dizer.

## O aviso que ninguém obedece
No mês 8, a equipe pôs no antigo a mensagem "sistema em desativação, use o novo". Dois meses depois, o atendimento por telefone continuava lá.

O livro de engenharia do Google separa dois tipos de aposentadoria. A **consultiva** avisa, não tem prazo e espera que as pessoas saiam. A **obrigatória** tem prazo, equipe e poder. A experiência relatada é que o aviso reduz um pouco os usos novos e raramente faz alguém migrar [@wright2020]. O motivo é de custo: quem mexe no próprio trabalho para sair do antigo paga hoje, e o benefício é de outra área.

O mesmo capítulo sugere duas coisas que o Alameda fez. A equipe que quer desligar **faz a migração dos outros**, porque aprende na primeira e repete nas demais. E o antigo sai do ar em pausas anunciadas, cada vez mais longas, para que dependências desconhecidas apareçam enquanto há volta [@wright2020]. A pausa de um dia encontrou a planilha da ouvidoria. Nenhum registro teria encontrado, porque ela lia um arquivo exportado.

Há um limite ético nessa técnica. A pausa causa dano de propósito, e o dano deve cair sobre quem pode ligar e ser atendido na hora: áreas internas, avisadas, em horário comercial. Nunca sobre a cliente no caixa.

## O antigo que ficou "por segurança"
No mês 12, as finanças perguntaram por que não deixar a máquina desligada em um canto, "por via das dúvidas". Desligada, ela não custa quase nada.

Ela custa em quatro lugares. O contrato de licença segue. Os dados de milhões de pessoas ficam em um equipamento sem correção de segurança e sem vigia. A memória de como religar se perde em semanas, e a opção de voltar vira ficção. E, enquanto ela existir, cada dúvida será respondida com "a gente religa", o que adia o arquivo bem feito. O custo completo dessa espera está em [aula:dualrun].

A resposta de Iara foi um prazo: 30 dias desligada e intacta, depois de o arquivo passar no teste da auditoria. Trinta dias porque era um ciclo de fechamento. Depois disso, apagar.

## O que os casos de fora permitem dizer
Procuramos relatos completos de uma migração de extrato, com desligamento, contados por quem não a vendeu. Não encontramos nesta busca. O que existe é parecido e parcial.

- **Stripe, 2017.** Uma migração de centenas de milhões de objetos com o serviço no ar, em quatro passos, o último deles remover o modelo velho [@stripe2017]. É o relato da própria empresa, sobre dados que ela controla por inteiro.
- **Green Button, 2020.** Um estudo de caso de strangler fig em um sistema de nome Green Button, publicado em conferência [@li2020]. Não abrimos o texto, e por isso ele entra só como pista de leitura.
- **Aeroporto, 2019.** O desligamento dependendo de contabilidade e estatística, em uma tese [@strobl2019].
- **Meta, 2023.** A remoção de um produto inteiro, contada pela empresa, com a ordem certa de apagar: primeiro quem usa, depois o que é usado [@meta2023a].

Nenhum mede quanto tempo o desligamento levou em relação ao planejado, nem quantos leitores apareceram depois do corte. As proporções deste texto (metade do tempo depois dos 100%, cinco leitores fora da fachada) são de um caso inventado. Use-as como perguntas para o seu.

## Quando não seguir este roteiro
- **O antigo vai morrer junto com o resto.** Se a conta corrente inteira sai em seis meses, um projeto só para o extrato cria uma cópia que nascerá e morrerá no período.
- **O gargalo é a tela, e não o sistema.** Se o antigo responde bem e o texto é que confunde, troque o texto.
- **Não há quem cuide da captura.** O desenho inteiro se apoia nela. Sem plantão para ela, ler do antigo com um limite de carga é mais honesto.
- **O banco é pequeno.** Com 20 mil contas, uma troca em um fim de semana, com ensaio e volta, pode custar menos do que quinze meses de cuidado. [aula:bigbang] discute esse limite.

# agora
## O roteiro, do primeiro dia ao último
1. **Aumente a guarda do registro de acesso para mais de um ano.** Faça isso antes de qualquer desenho.
2. **Liste quem lê, por três caminhos:** agenda de tarefas, registro de acesso e conversa. Pergunte a quem recebe papel, e não só a quem abre tela.
3. **Escreva o acordo de igualdade**, campo por campo, com quem decide cada um.
4. **Decida quanto passado carregar** pelo leitor que olha mais longe.
5. **Compare na sombra por um ciclo completo**, com uma coleção de casos raros à parte.
6. **Suba por etapas presas a condições.** Uma delas precisa ser o seu pior dia do mês.
7. **Troque a rota de cada leitor que vai por fora.** A equipe do projeto faz a mudança por eles.
8. **Ensaie com o ano passado** tudo o que acontece uma vez por ano.
9. **Pause o antigo com aviso:** uma hora, um dia, uma semana.
10. **Prove o arquivo com alguém de fora.** Depois apague, revogue, encerre o contrato e escreva a data.

Os passos 7 a 10 são os que costumam ficar sem gente. Reserve as pessoas no mês 1, com o nome delas no plano.

## A folha de cada leitor
Uma linha por leitor, preenchida por quem o usa. Esta é a do extrato anual.

| Pergunta | Resposta |
|---|---|
| Quem é? | Extrato anual de tarifas e juros |
| Quem responde por ele? | Lurdes; na ausência, Davi |
| De quanto em quanto tempo? | Uma vez por ano, segunda semana de fevereiro |
| Como lê hoje? | Direto na tabela de movimentos |
| O que acontece se faltar? | O banco perde um prazo de norma, em 28 de fevereiro |
| Para onde vai? | Consulta do sistema novo, com 26 meses |
| Como foi provado? | Ano passado refeito e comparado, em janeiro |
| Quando deixou de ler o antigo? | 20 de janeiro, com registro |

A quinta linha é a que muda prioridades. "Alguém fica sem um gráfico" e "o banco descumpre uma data" não podem ter a mesma cor na planilha.

## O aviso de pausa, pronto para adaptar
A pausa só ensina se quem depende souber a quem ligar. Este é o texto que o Alameda mandou às áreas internas antes da pausa de um dia.

"No dia 14 de novembro, das 8h às 18h, o extrato antigo ficará fora do ar **de propósito**. Queremos descobrir quem ainda depende dele antes de desligá-lo de vez, em dezembro. Clientes não serão afetados: aplicativo, site e caixa já usam o sistema novo. Se o seu trabalho parar, ligue para Moacir, no ramal 4410. Ele religa em até dez minutos e marca com você a mudança. Ligar é ajudar: não há queixa boba."

Cinco peças fazem o texto funcionar: dia e hora, a intenção, quem **não** será afetado, um nome com telefone e um prazo de volta que já foi cronometrado. A última frase também conta. Uma área que se sente culpada por ainda usar o antigo não liga. Ela dá um jeito, e o jeito aparece em fevereiro.

## Uma conversa sobre o último mês
As finanças pedem para encurtar. "O tráfego está todo no novo há três meses. Por que ainda pago 240 mil?"

Iara não defende o processo. Mostra a lista: onze nomes, nove riscados. "Faltam dois. Um é a ouvidoria, que muda na sexta. O outro é fevereiro. Posso desligar hoje. Se eu desligar, em fevereiro alguém aqui vai assinar que não entregamos o extrato anual. Ou posso ensaiar com o ano passado em três semanas e desligar com isso provado."

A diretora de finanças pergunta quanto custam as três semanas. É menos do que um mês do antigo. Ela escolhe o ensaio e pede uma coisa em troca: que a lista chegue a ela toda sexta-feira, com os nomes. A partir dali, a lista andou mais depressa. **O que destrava o fim de uma migração costuma ser uma lista curta de nomes na mão de quem paga.**

## Exercícios
::: exercicio Quanto vale o zero
Uma equipe comparou 12 mil respostas e não viu diferença. O sistema recebe 800 mil consultas por dia. Qual é o teto aproximado de respostas erradas por dia, com 95% de confiança? Quantas comparações sem diferença seriam precisas para baixar o teto a 10 por dia?
:::
::: solucao
Pela regra, a taxa pode chegar a $3/12.000 = 0{,}00025$. Em 800 mil consultas, são 200 por dia. Para 10 por dia, a taxa precisa ser $10/800.000 = 0{,}0000125$, e $3/0{,}0000125 = 240$ mil comparações. São vinte vezes mais, porque o teto cai na proporção em que a amostra cresce. As duas contas supõem casos sorteados. Se as 12 mil vieram todas de uma segunda-feira, elas não falam do dia de pagamento.
:::

::: exercicio A captura do dia 5
No dia de pagamento chegam 9.000 movimentos por segundo durante quatro minutos. O limite de atraso é de 10 segundos. Quanto a captura precisa aplicar por segundo? E se o banco convencesse as empresas a espalhar os pagamentos por vinte minutos, com o mesmo total?
:::
::: solucao
$c \ge 9.000 \times 240/250 = 8.640$ por segundo. Espalhado, o total é $9.000 \times 240 = 2.160.000$ movimentos em 1.200 segundos, ou 1.800 por segundo. A captura precisa de $1.800 \times 1.200/1.210 \approx 1.785$. A mudança de agenda reduz a máquina a um quinto, sem tocar em programa. Nem sempre é possível. Vale perguntar antes de comprar.
:::

::: exercicio Migrada ou não?
Aplique as quatro condições a cada situação: (a) 100% do tráfego no novo, que lê uma cópia mantida por captura do antigo; (b) o antigo desligado, com os discos em um depósito, sem índice; (c) tudo no novo, arquivo provado, e uma licença do antigo que renova sozinha em março.
:::
::: solucao
(a) Cumpre o tráfego. Não cumpre o dado, porque o novo depende do antigo para continuar em dia. Se a gravação ainda está no antigo por decisão, o projeto do extrato pode encerrar **a sua parte** e dizer isso com essas palavras. (b) Cumpre tráfego e, talvez, dado. Não cumpre a obrigação: um registro que ninguém encontra não está à disposição de ninguém. (c) Falta a conta. É a pendência mais fácil de esquecer, e a única que manda boleto.
:::

::: exercicio A janela que não alcança
Prove que, se um leitor usa o sistema a cada $P$ dias, exatamente, uma janela de $W \ge P$ dias sempre o vê, em qualquer data. Depois mostre por que, para um leitor que aparece ao acaso, em média uma vez a cada $P$ dias, nenhuma janela dá certeza.
:::
::: solucao
Se os usos ocorrem nos dias $t_0, t_0+P, t_0+2P, \dots$, qualquer intervalo de comprimento $P$, fechado de um lado, contém exatamente um deles. Uma janela com $W \ge P$ contém um intervalo desses. Logo o leitor aparece. ∎

Para um leitor ao acaso, com chegadas independentes a uma taxa de $1/P$ por dia, a chance de nenhum uso em $W$ dias é $e^{-W/P}$. Com $W = P$, ela é de 37%. Com $W = 3P$, ainda é de 5%. Nunca chega a zero. A ouvidoria é desse tipo. Por isso a janela é completada com conversa e pausas: elas não dependem de o leitor ter aparecido por acaso.
:::

::: exercicio Copiar o defeito?
O antigo mostra uma compra parcelada com a data da fatura, e não com a da compra. O novo mostra a data da compra, que é a correta. A comparação acusa 4% de diferenças. Escreva três opções e diga qual você defenderia, com o motivo.
:::
::: solucao
(1) Copiar o defeito agora, com registro e data para corrigir depois. Mantém a comparação limpa. (2) Corrigir o antigo antes. A comparação continua limpa e a mudança é visível, mas alguém precisa mexer em um sistema que vai morrer. (3) Aceitar a diferença por regra no comparador. É a mais rápida, e esconde qualquer outro erro de data nesses 4%.

A defesa mais sólida depende de quem é afetado. Se a data errada leva alguém a perder o prazo de contestar uma compra, a opção 2, já. Se é só um incômodo, a opção 1. A 3 só serve se a regra for estreita: aceita a diferença **apenas** quando a data do novo é igual à da compra, e acusa todo o resto.
:::

## Um caso com mais de uma resposta defensável
::: exercicio Caso de qualificação: o extrato da Cooperativa Pé de Serra
A Cooperativa Pé de Serra, fictícia, tem 90 mil cooperados. O extrato novo atende 100% do aplicativo há quatro meses. Fatos na sua mesa:
- O registro de acesso ao antigo guarda 60 dias. Nesse período aparecem dois leitores: o fechamento mensal e uma conta de serviço que ninguém reconhece, com um acesso por semana.
- Hoje é 10 de novembro. O extrato anual de tarifas sai em fevereiro, por um programa escrito por uma pessoa que se aposentou.
- O antigo custa 38 mil por mês. O contrato renova por doze meses se ninguém avisar até 30 de novembro. A saída antecipada custa quatro mensalidades.
- Um terço dos cooperados tira extrato no caixa da sede. O caixa já usa o novo. As reclamações subiram 20% no mês da troca e voltaram ao normal.
- O arquivo de dez anos existe em cópias de segurança. Ninguém tentou lê-las.
- A diretoria quer anunciar o fim do projeto na assembleia de 15 de dezembro.

O que você recomenda fazer até 30 de novembro, até a assembleia e até março? O que diria na assembleia?
:::
::: solucao
**Até 30 de novembro**, a decisão que não espera é a do contrato. Há duas posições defensáveis. *Avisar a saída* e aceitar o prazo como disciplina: só é responsável se houver como manter o antigo por mais uns meses, em contrato mensal ou em uma cópia local. *Deixar renovar e sair depois* tem conta clara: até março são quatro mensalidades de uso, 152 mil, mais quatro de multa, outros 152 mil, contra 456 mil do ano inteiro. A primeira pergunta ao fornecedor é se existe extensão de quatro meses. Perguntar custa um telefonema, e muda o problema.

**Até a assembleia:** descobrir a conta sem dono. Uma pausa curta e avisada, em horário de atendimento, resolve em um dia o que duas reuniões não resolveram. Tentar ler uma das cópias de segurança. Aumentar a guarda do registro, ainda que tarde. Refazer o extrato anual do ano passado no novo, porque a autora do programa se aposentou e a regra pode estar só ali. Procurá-la, com respeito e pagamento, é uma opção séria.

**Até março:** extrato anual entregue pelo novo, com o antigo parado e inteiro. Depois, arquivo provado e fim.

**Na assembleia:** "o extrato novo atende todo mundo; o sistema antigo será desligado em março, depois do extrato anual". É menos festivo e sobrevive a fevereiro. Anunciar o fim em dezembro obriga alguém a escolher, em janeiro, entre a verdade e a promessa.

**Critérios de correção (10 pontos).** Vê que 60 dias não alcançam fevereiro (2). Trata o contrato como a decisão com prazo e faz a conta (2). Tem um plano para a conta sem dono que não é "desligar e ver" sem aviso (1). Reconhece que cópia nunca lida não é arquivo (2). Olha a queixa do terço que usa o caixa, e pergunta se o normal voltou porque as pessoas aprenderam ou desistiram (1). Propõe uma frase verdadeira para a assembleia (1). Diz que fato mudaria a recomendação (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Depois que o tráfego chega a 100% no sistema novo, quanto tempo passa até o antigo ser desligado, e o que explica a demora?

**Método.** Estudo de casos múltiplos, com 8 a 12 organizações. Para cada uma, reconstrua as datas das quatro condições por documento: painel de tráfego, última gravação no antigo, aceite do arquivo, encerramento do contrato. Entreviste uma pessoa de tecnologia, uma de finanças e uma área que lia por fora. Conte quantos leitores foram descobertos **depois** dos 100%, e por que meio.

**Dado.** Órgãos públicos são um bom começo, porque contratos e aditivos são publicados.

**Ameaças à validade.** Quem aceita a entrevista tende a ter terminado bem. A lembrança encurta o que foi chato. "Desligado" muda de sentido entre as pessoas, e por isso as quatro condições são medidas em separado. Com 12 casos, dá para propor explicações e não para estimar proporções.

**O que contaria como surpresa.** Leitores escondidos serem raros, e a demora vir quase toda de contrato e de falta de gente. O remédio mudaria de técnica para orçamento.

# lembrar
## O que está firme e o que é aposta

| Afirmação | Base |
|---|---|
| Zero diferença em $n$ casos ainda permite taxa de até $3/n$ | Provado, com casos sorteados [@eypasch1995] |
| A captura precisa ter quase o tamanho de um pico longo | Provado nesta aula, para pico constante |
| Uma janela menor que o ciclo pode não ver o leitor | Provado nesta aula |
| A renda faz as pessoas abrirem a conta | Observado em usuários de um aplicativo [@olafsson2017] |
| O último a sair costuma ser contabilidade, estatística ou obrigação | Poucos casos [@strobl2019; @cartwright2021]; ninguém mediu a frequência |
| Aviso sem prazo quase não move ninguém | Experiência relatada de uma empresa [@wright2020] |
| Existe obrigação anual e de dez anos ligada ao extrato | Texto da norma, lido em 29/12/2026 [@cmn3919; @bcb3978] |
| Metade do tempo vem depois dos 100% | Só no caso inventado |

## O que ainda se discute
::: debate Igual primeiro ou melhor de uma vez?
Quem defende copiar tudo diz que só assim a comparação prova alguma coisa. Cartwright, Horn e Lewis respondem que a igualdade completa é uma armadilha cara, porque parte do que se copia ninguém usa, e pode ser legítima em alguns casos [@cartwright2021b]. O livro do Google lembra que, se o novo fosse idêntico, ninguém teria motivo para mudar [@wright2020].

As posições falam de coisas diferentes. Para **valores** e **obrigações**, a igualdade é a prova mais barata que existe. Para **telas** e **caminhos**, ela conserva o cansaço de 2009. O extrato tem os dois dentro, e o acordo por campo existe para não escolher uma resposta só. O que falta é evidência: não encontramos nesta busca uma comparação entre migrações que copiaram e que redesenharam, com o mesmo tipo de sistema.
:::

::: debate Mostrar o atraso ou esconder?
Mostrar a hora da atualização é honesto, e passa para a pessoa o trabalho de interpretar. Esconder dá uma tela limpa e uma surpresa ruim. Há uma terceira via, que é não ter atraso para quem acabou de gravar. Ela custa mais e nem sempre está pronta. O Alameda usou as três em meses diferentes. Se uma frase na tela evita de fato o pagamento em dobro é uma pergunta de experimento, e a frase desta aula não foi testada com ninguém.
:::

::: limite Até onde esta aula vai
O Banco Alameda não existe. Os números dele foram escolhidos para que as contas ficassem visíveis. As normas citadas valem na data da leitura, não esgotam o que um banco deve cumprir e pedem a leitura de quem responde por elas. Instituições de pagamento seguem regras próprias. A aula trata de uma jornada de leitura. Migrar quem **grava** muda o problema de tamanho.
:::

## Problemas em aberto, e como investigar
**Descobrir leitores que não se identificam.** *Pergunta:* que combinação de agenda, registro, busca em código e pausa acha mais leitores por dia de trabalho? *Método:* plantar leitores conhecidos em um ambiente de ensaio e medir quantos cada técnica encontra. *Ameaça:* os plantados são mais bem-comportados do que os reais.

**Medir a leitura velha que alguém percebeu.** Bailis e colegas mostram como prever a chance de uma leitura estar atrasada [@bailis2012]. Falta a outra metade: quando ela está atrasada, quem percebe e o que faz? *Método:* cruzar atraso por conta com a ação seguinte da pessoa, como repetir o pagamento ou ligar. *Cuidado:* é dado bancário. Só com base legal, sem identificar ninguém e com aprovação de quem protege esses dados.

**Saber quando parar de guardar.** O arquivo de dez anos tem fim previsto. *Pergunta:* as organizações apagam de fato no prazo? *Dado:* políticas de guarda publicadas, comparadas com o que as auditorias encontram.

## O que faria esta aula mudar de ideia
- Um levantamento em que leitores fora da fachada sejam raros. O inventário de dois meses pareceria exagero.
- Um experimento que mostre que pausas avisadas causam mais dano do que os leitores que revelam.
- Uma mudança de norma. Se o extrato anual deixar de existir, fevereiro sai da história, e o método continua: procure o leitor mais raro que **sobrou**.

## Três perguntas para a segunda-feira
1. *Por quantos dias o nosso registro de acesso lembra?* Se for menos de um ano, mude hoje. É a decisão que não se recupera depois.
2. *Qual é o leitor mais raro da nossa jornada, e quem é a Lurdes dele?* Se a resposta for "não tem", ainda não perguntaram à área certa.
3. *Quem assina que acabou, e o que essa pessoa precisa ver?* Escreva as quatro condições no plano, com um nome em cada uma.

A senhora do aluguel nunca soube que houve uma migração. No dia 5 do mês seguinte, pagou, abriu o extrato e viu o pagamento lá. Era esse o projeto.
