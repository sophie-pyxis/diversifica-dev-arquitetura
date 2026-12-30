# ideia
## A cópia é uma afirmação sobre a origem, com hora marcada

A primeira passada mostrou uma carga que leva a marca de exclusão junto. Falta dizer, com precisão, o que uma cópia promete. Sem isso, "está certo" vira opinião.

Chame de $E(t)$ o conteúdo da tabela do ERP no instante $t$. Cada linha tem um número de registro, que não muda, e um estado: os valores dos campos e a marca, ativa ou apagada. Chame de $C$ o conteúdo da cópia.

::: definicao Cópia fiel em um instante
$C$ é fiel a $E(t)$ quando, para todo número de registro **ativo** em $C$ ou em $E(t)$, a linha existe nos dois lados, está ativa nos dois e tem os mesmos valores.
:::

Dois detalhes da definição mudam o trabalho.

**O instante faz parte da frase.** "A cópia bate com o ERP" não quer dizer nada enquanto o ERP se mexe. "A cópia das 22h bate com o ERP das 22h" pode ser conferido.

**A definição só fala dos ativos.** Uma linha apagada que ficou na cópia e já saiu da origem não quebra a promessa, desde que a cópia saiba que ela está apagada. Essa folga parece um detalhe. Ela vai resolver o problema mais incômodo desta aula, o da limpeza do banco.

## Quatro jeitos de saber o que mudou, conhecidos desde os anos 1990

Descobrir mudanças em um sistema que não foi feito para contá-las é um problema antigo. Em 1996, Wilburt Labio e Hector Garcia-Molina listaram três saídas para esse caso: alterar o programa para que ele avise, ler o arquivo de registro do banco, ou comparar a fotografia de hoje com a de ontem [@labio1996, p. 63]. Eles não vendiam a terceira. Diziam que ela não acompanha bem o crescimento dos dados, e que mesmo assim era a que restava para muita gente.

O mesmo artigo comenta um quarto caminho, proposto dez anos antes por outra equipe: acrescentar a cada linha duas colunas, um endereço e um **carimbo de hora**. Labio e Garcia-Molina o descartam com um motivo que vale até hoje: quem monta a análise em geral não pode mexer nas tabelas da origem [@labio1996, p. 65]. O Protheus é um caso em que o dono das tabelas acabou oferecendo as duas colunas.

| Método | No Protheus, seria | O que não vê |
|---|---|---|
| Fotografias comparadas | Ler tudo, ou uma faixa, e comparar | O que mudou e voltou entre duas leituras |
| Carimbo de hora | O campo `S_T_A_M_P_` | A linha que deixou de existir |
| Gatilho | Já é o que mantém o carimbo | O que o gatilho não foi feito para guardar |
| Registro do banco | Recurso do banco, fora do ERP | O que já saiu do registro quando você leu |

A última coluna é a que importa ao escolher. A leitura do registro tem aula própria, em [aula:cdc], e a marca d'água em geral está em [aula:incremental]. Aqui interessa o que o Protheus muda na conta. São três coisas: a exclusão lógica, o número de registro e uma limpeza que apaga de vez.

## O que a TOTVS documenta, e o que ela deixa para você testar

Lemos as páginas públicas do TDN, o portal técnico da TOTVS, em 30 de dezembro de 2026. Elas mudam sem aviso: confira a sua versão.

**A marca.** `D_E_L_E_T_` guarda um caractere: branco para linha ativa, asterisco para excluída. A linha excluída continua no banco. Na exclusão, um segundo campo, `R_E_C_D_E_L_`, recebe o número do registro, para que duas linhas apagadas com a mesma chave única não colidam [@tdnqueries].

**O número de registro.** `R_E_C_N_O_` é a chave primária de todas as tabelas de dados, um inteiro de 4 bytes [@tdnqueries]. Quem dá o número é o DBAccess, o programa que liga o Protheus ao banco. A partir do Protheus 12, a tarefa pode passar para o próprio banco, em tabelas definidas assim no dicionário [@tdnrecno].

**A hora da mudança.** `S_T_A_M_P_` é preenchido pelo banco: na inclusão, por um valor padrão; em **qualquer** alteração, por um gatilho. A hora é UTC. Linhas que já existiam quando o campo foi criado ficam **nulas** até alguém alterá-las [@tdnstamp]. Existe também `I_N_S_D_T_`, com o momento da inclusão [@tdnboas].

**A limpeza.** A eliminação física só acontece quando alguém executa o comando PACK, que exige a tabela aberta em modo exclusivo [@tdnisam].

Isso responde a uma pergunta que muita equipe deixa em aberto: *a exclusão muda o carimbo?* Pelo que está escrito, sim. Apagar no Protheus é alterar dois campos de controle, e o gatilho reage a qualquer alteração. Repare que essa conclusão é **da aula**, montada com duas páginas. Nenhuma delas diz "a exclusão atualiza `S_T_A_M_P_`" com essas palavras. Por isso ela vira um teste de cinco minutos, que está em "Agora você", e não uma certeza.

Uma segunda pergunta continua sem resposta pública: depois de um PACK, o número mais alto pode voltar a ser usado? No SQL Server, quando o próprio banco numera, a Microsoft afirma que os valores não são reaproveitados [@msidentity]. Para a numeração feita pelo DBAccess, não encontramos nada. A saída é desenhar uma carga que aguente os dois casos.

# imagine
## O quadro do cinema ensina o risco, e esconde a borracha

A história de Iara acerta no principal: pular a linha riscada parece capricho e é perda de informação. O risco no quadro **é** a notícia.

Ela esconde três coisas.

**O quadro tem três linhas.** Iara relê tudo em dez segundos. Com 40 milhões de linhas, reler tudo passa da noite. Quase toda a dificuldade desta aula nasce daí: escolher o que não reler, sem deixar de saber.

**Uma vez por semana alguém passa a borracha.** O gerente apaga do quadro as sessões riscadas, para abrir espaço. Se Iara viu o risco na terça, a borracha da quarta não faz diferença. Se ela não passou na terça, chega na quinta e encontra um espaço vazio, igual ao espaço que nunca teve sessão. Nenhuma atenção de quinta recupera o que faltou na terça.

**Ninguém no cinema se incomoda com a cópia.** Em uma empresa, a linha riscada tem dono. Quem passa a ver os riscos passa a ver quem risca, e isso muda relações. Voltaremos a essa parte com nomes e números.

# preveja
## "O número de registro só cresce, então leio dali em diante"

É a primeira ideia de quase todo mundo, e funciona na demonstração. A cópia guarda o maior número que já viu. Na noite seguinte, lê o que vier depois.

O número cresce quando uma linha **nasce**. Uma correção de valor e uma exclusão mexem em linhas antigas, com números antigos. Essa carga nunca volta a elas. Ela é ótima para um diário em que só se acrescenta, e errada para uma tabela de notas ou pedidos.

Há um segundo buraco, menos conhecido. Quando um programa pede o número do registro no meio de uma inclusão, o servidor grava a linha **já marcada como apagada**, com os campos ainda incompletos, e tira a marca no fim. A TOTVS explica o motivo: gravar uma linha ativa e incompleta poderia violar um índice único [@tdninsert]. Se a sua leitura enxergar a linha nesse intervalo, ela entra na cópia como apagada. Na noite seguinte está ativa no ERP, e a carga por número já passou dela.

Guarde a consequência, porque ela contraria a intuição: **uma linha marcada pode voltar a ser ativa.** Quem "otimiza" a carga pulando registros que a cópia já tem como apagados perde vendas.

## "Reler tudo toda noite pelo menos é seguro"

Reler tudo conserta valores e marcas. Não conserta a **ausência**. A linha que saiu de vez da origem não vem na leitura, e a carga que insere ou atualiza não tem o que fazer com quem não veio. O experimento da próxima parte mostra uma carga completa errando pelo resto da vida pelo mesmo motivo que a carga filtrada.

## "A soma bateu, então a cópia está certa"

A solução de "Agora você" mostrou uma contagem empatada com soma diferente. Uma dissertação de mestrado da Universidade Estadual do Colorado ajuda a ver o tamanho disso. Hajar Homayouni gerou conferências automáticas para as cargas de dois hospitais, que já tinham sido testadas à mão por amostras. Achou onze violações que ninguém tinha visto. Duas eram de contagem de linhas. As outras nove apareceram ao comparar médias e valores extremos [@homayouni2018, p. 67]. É um projeto só, e o número não vale como taxa geral. Vale como aviso: quem confere só quantidade teria visto duas.

O que cada conferência deixa passar, com prova, está em [aula:reconciliar].

# rodar
## Trinta noites, quatro regras e uma limpeza

O programa simula uma tabela durante 30 noites. A cada dia nascem 100 linhas, 12 são corrigidas e 8 são marcadas como apagadas. Na noite 20, a manutenção remove de vez as marcadas. Quatro cargas trabalham lado a lado:

- **só ativos:** relê a tabela inteira, com o filtro do relatório;
- **número novo:** lê os registros acima do maior já copiado;
- **carimbo:** lê o que mudou no dia, com a marca;
- **tudo:** relê a tabela inteira, com a marca.

A coluna `erro` compara o total de linhas ativas da cópia com o do ERP. Os valores são inventados. É uma simulação em Python: ela não reproduz o Protheus, e sim a lógica das regras.

```python rodar
import random


def noites(limpeza_antes_da_carga):
    s = random.Random(15)
    erp, copias, lidas = {}, {}, {}
    regras = ("só ativos", "número novo", "carimbo", "tudo")
    for r in regras:
        copias[r], lidas[r] = {}, 0
    proximo = 1
    for noite in range(1, 31):
        for _ in range(100):
            erp[proximo] = [s.randint(1, 90), False, noite]
            proximo += 1
        vivos = [k for k, v in erp.items() if not v[1]]
        for k in s.sample(vivos, 12):
            erp[k] = [erp[k][0] + 5, False, noite]
        for k in s.sample(vivos, 8):
            erp[k] = [erp[k][0], True, noite]
        if noite == 20 and limpeza_antes_da_carga:
            erp = {k: v for k, v in erp.items() if not v[1]}
        for r in regras:
            c = copias[r]
            topo = max(c, default=0)
            lote = {
                k: list(v)
                for k, v in erp.items()
                if (r == "só ativos" and not v[1])
                or (r == "número novo" and k > topo)
                or (r == "carimbo" and v[2] == noite)
                or r == "tudo"
            }
            c.update(lote)
            lidas[r] += len(lote)
        if noite == 20 and not limpeza_antes_da_carga:
            erp = {k: v for k, v in erp.items() if not v[1]}
    certo = sum(v[0] for v in erp.values() if not v[1])
    for r in regras:
        total = sum(v[0] for v in copias[r].values() if not v[1])
        print(f"{r:<12}{lidas[r]:>8}{total - certo:>+8}")


print("limpeza antes da carga da noite 20")
print(f"{'regra':<12}{'lidas':>8}{'erro':>8}")
noites(True)
print("limpeza depois da carga da noite 20")
noites(False)
```

Leia primeiro o bloco de cima, em que a limpeza veio **antes** da carga daquela noite.

A regra "só ativos" leu 42.780 linhas para errar por 9.665. Ela é a segunda mais cara e a mais errada: cada exclusão, dia após dia, ficou ativa na cópia. A regra do número novo erra um pouco menos em valor, por sorte: perde também as correções, que aqui sempre somavam.

As duas últimas empatam em +358. Uma leu 44.740 linhas e a outra, 3.507. **Reler tudo não ajudou em nada.** O erro das duas é o mesmo: as oito linhas marcadas no dia 20 foram removidas antes de qualquer carga ver a marca. Esse erro não aumenta nem diminui. Ele fica.

Agora o bloco de baixo. A única mudança foi a ordem na noite 20: primeiro a carga, depois a limpeza. O erro foi a zero nas duas, e a cópia ficou fiel sem nenhuma peça nova.

## Por que a ordem resolve

::: teorema A limpeza é inofensiva quando a marca já viajou
Suponha que a limpeza só remova linhas marcadas. Se toda linha marcada na origem já está marcada na cópia no momento em que a limpeza começa, então uma cópia fiel antes da limpeza continua fiel depois dela.
:::

::: demonstracao
Seja $x$ uma linha removida. Por hipótese, ela estava marcada na origem e já estava marcada na cópia. A definição de cópia fiel só trata das linhas ativas em um dos lados, e $x$ não é ativa em nenhum: na origem deixou de existir, na cópia está apagada. As linhas que não foram removidas não mudaram. Logo, a condição da definição continua valendo para todas as linhas ativas.
:::

A hipótese "a limpeza só remova linhas marcadas" vem da descrição do PACK [@tdnisam]. Alguém que apague linhas ativas por fora, direto no banco, quebra a hipótese, e com ela a garantia.

E como cumprir a segunda condição, se as pessoas continuam trabalhando? O próprio PACK ajuda: ele exige a tabela em modo exclusivo. A sequência segura cabe em uma frase: **a tabela fecha, a carga roda uma última vez, a conferência bate, a limpeza começa.** O preço é o tempo da carga somado à parada. Com carga por carimbo, são minutos. Com a releitura completa da Rede Aurora, seriam 7 horas de sistema fechado, e ninguém aceitaria.

```svg alt="Duas sequências: marca, carga e limpeza deixam erro zero; marca, limpeza e carga deixam um erro que não some" legenda="As mesmas três caixas, em duas ordens. Compare a posição da carga em relação à limpeza."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="16" y="30" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">ordem segura</text><rect x="14" y="44" width="112" height="46" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="70" y="73" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">marca</text><path d="M128 67H134" stroke="#64748b" stroke-width="2.5"/><path d="M133 62L142 67L133 72Z" fill="#64748b"/><rect x="144" y="44" width="112" height="46" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="73" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">carga</text><path d="M258 67H264" stroke="#64748b" stroke-width="2.5"/><path d="M263 62L272 67L263 72Z" fill="#64748b"/><rect x="274" y="44" width="112" height="46" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="330" y="73" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">limpeza</text><text x="200" y="114" font-size="15" fill="#34d399" text-anchor="middle">a cópia já sabia: erro zero</text><text x="16" y="150" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">ordem que perde</text><rect x="14" y="164" width="112" height="46" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="70" y="193" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">marca</text><path d="M128 187H134" stroke="#64748b" stroke-width="2.5"/><path d="M133 182L142 187L133 192Z" fill="#64748b"/><rect x="144" y="164" width="112" height="46" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="193" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">limpeza</text><path d="M258 187H264" stroke="#64748b" stroke-width="2.5"/><path d="M263 182L272 187L263 192Z" fill="#64748b"/><rect x="274" y="164" width="112" height="46" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="330" y="193" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">carga</text><text x="200" y="234" font-size="15" fill="#fb8b8b" text-anchor="middle">a marca sumiu antes de viajar: erro fixo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M14 67H386"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M14 187H386"/></circle></svg>
```

## Sem a ordem, nenhuma leitura do que mudou descobre a falta

Vale a pena provar o contrário também, porque é aqui que as equipes insistem em ajustar o filtro.

::: teorema Uma lista de mudanças não revela uma remoção
Nenhuma carga que receba só as linhas presentes e alteradas desde a última leitura consegue, em todos os casos, distinguir uma linha que não mudou de uma linha que foi removida.
:::

::: demonstracao
Compare dois mundos. A cópia é igual nos dois, e nela a linha $x$ está ativa. No mundo A, $x$ continua na origem e ninguém mexeu nela. No mundo B, $x$ foi marcada e removida entre as duas leituras. Todas as outras linhas são iguais nos dois mundos. No mundo A, $x$ não entra na lista, porque não mudou. No mundo B, não entra porque não existe. A carga recebe exatamente a mesma entrada nos dois e, portanto, faz a mesma coisa nos dois. Se mantém $x$ ativa, erra em B. Se apaga $x$, erra em A.
:::

O remédio precisa trazer uma informação que a lista não tem. São três os candidatos: a **lista completa dos números de registro**, um aviso de que a limpeza vai acontecer, ou o registro do banco, que guarda a própria remoção.

O primeiro é mais barato do que parece. Cada número ocupa 4 bytes. Os 40 milhões de linhas da Rede Aurora dão 160 MB de números, contra a tabela inteira com todos os campos. O banco ainda pode responder pelo índice da chave primária, sem abrir as linhas. A comparação é a operação que Labio e Garcia-Molina descrevem: juntar as duas listas pela chave e olhar o que sobrou de cada lado [@labio1996, p. 65].

```sql rodar
create table chaves_erp (recno integer);
insert into chaves_erp values (1), (3), (4), (6);
create table copia (recno integer, valor integer,
                    apagado boolean);
insert into copia values
  (1, 100, false), (2, 50, true), (3, 70, false),
  (4, 30, false), (5, 80, false);
select coalesce(c.recno, e.recno) as recno,
       case when c.recno is null then 'falta copiar'
            when c.apagado then 'saiu, e a cópia sabia'
            else 'saiu, e a cópia não sabia' end as leitura
from copia c full join chaves_erp e on e.recno = c.recno
where c.recno is null or e.recno is null
order by 1;
```

Leia as três situações como três recados diferentes. O registro 2 saiu, e a cópia já o tinha como apagado: a limpeza seguiu a ordem combinada, e não há nada a fazer. O registro 5 saiu, e a cópia ainda o tinha como ativo: é o defeito do teorema. O registro 6 existe só no ERP: nasceu depois da carga, ou se perdeu. Uma conferência que junta os três em "3 diferenças" produz susto e pouca ação.

## A cópia pode ter um total que o ERP nunca teve

Falta um efeito que não depende de exclusão. A carga lê em lotes, e o ERP não para entre um lote e outro.

Imagine duas notas, uma no primeiro lote, com 100, e outra no sétimo, com 200. O ERP soma 300. Às 22h00 a carga lê a primeira nota: 100. Às 22h20, alguém corrige uma digitação e passa 40 da primeira para a segunda. O ERP mostra 60 e 240, e continua somando 300. Às 22h40 a carga lê a segunda: 240. A cópia soma **340**.

Nenhum lote está errado. Cada um é verdadeiro na sua hora. O conjunto é que não corresponde a hora nenhuma. A literatura de bancos de dados chama isso de *read skew*, leitura torta: ler uma parte antes e outra depois de uma mudança que devia ser vista inteira [@berenson1995, p. 9]. O PostgreSQL avisa que, no seu modo padrão, dois comandos seguidos podem ver dados diferentes, mesmo dentro da mesma transação [@pgiso].

```svg alt="O ERP mostra 100 e 200, depois 60 e 240, sempre 300; a cópia leu 100 às 22h00 e 240 às 22h40 e soma 340" legenda="Em cima, três fotos do ERP, sempre com 300. Embaixo, o que a carga levou de cada hora."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="120" y="28" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">22h00</text><text x="230" y="28" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">22h20</text><text x="340" y="28" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">22h40</text><text x="12" y="66" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">ERP</text><rect x="80" y="42" width="80" height="62" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="120" y="67" font-size="17" fill="#e6edf3" text-anchor="middle">100</text><text x="120" y="94" font-size="17" fill="#e6edf3" text-anchor="middle">200</text><text x="120" y="124" font-size="15" fill="#a9b7c6" text-anchor="middle">soma 300</text><rect x="190" y="42" width="80" height="62" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="230" y="67" font-size="17" fill="#e6edf3" text-anchor="middle">60</text><text x="230" y="94" font-size="17" fill="#e6edf3" text-anchor="middle">240</text><text x="230" y="124" font-size="15" fill="#a9b7c6" text-anchor="middle">soma 300</text><rect x="300" y="42" width="80" height="62" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="340" y="67" font-size="17" fill="#e6edf3" text-anchor="middle">60</text><text x="340" y="94" font-size="17" fill="#e6edf3" text-anchor="middle">240</text><text x="340" y="124" font-size="15" fill="#a9b7c6" text-anchor="middle">soma 300</text><text x="12" y="186" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">cópia</text><path d="M120 132V160M340 132V160" stroke="#facc15" stroke-width="2.5" stroke-dasharray="4 4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M120 132V176"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M340 132V176"/></circle><rect x="80" y="162" width="80" height="40" rx="7" fill="#33290a" stroke="#facc15" stroke-width="2"/><text x="120" y="189" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">100</text><rect x="300" y="162" width="80" height="40" rx="7" fill="#33290a" stroke="#facc15" stroke-width="2"/><text x="340" y="189" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">240</text><text x="230" y="189" font-size="22" fill="#facc15" text-anchor="middle" font-weight="700">+</text><text x="200" y="234" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">a cópia soma 340, e o ERP nunca somou</text></svg>
```

O mesmo acontece entre tabelas. Quem lê os cabeçalhos das notas às 22h e os itens às 23h encontra itens sem cabeçalho e conclui que há corrupção.

Há três respostas, com preços diferentes.

**Ler tudo dentro de uma fotografia do banco.** Muitos bancos oferecem um modo em que a transação inteira enxerga um só instante. O preço é uma transação longa no banco de produção, que obriga o banco a guardar versões antigas. A conversa é com quem administra o banco.

**Aceitar a torção e corrigir na noite seguinte.** A primeira nota mudou às 22h20, depois de ser lida. Uma carga por carimbo que recomece das 22h00 vai buscá-la. A cópia fica errada por um dia e se endireita sozinha. Para um painel de tendência, serve. Diga isso no painel.

**Publicar só o que já fechou.** O relatório de hoje mostra até ontem. Mudanças em dias fechados são raras, e a torção quase some. É a resposta mais barata, e a que mais gente recusa antes de saber o preço das outras.

::: limite O que a simulação não mostra
As 30 noites não têm duas pessoas gravando ao mesmo tempo, nem rede, nem carga que cai no meio. O carimbo do programa é a noite, exato por construção. Na vida real ele tem um defeito próprio, e a próxima parte começa por ele.
:::

# linhas
## Linhas 8 e 9: atualizar dois campos de cinco cria uma linha que nunca existiu

A carga da primeira passada, ao encontrar um registro repetido, troca o valor e a marca. Filial e número da nota ficam como estavam. Para aprender a propagar a exclusão, é suficiente. Em produção, há dois casos em que isso dá errado.

O primeiro é comum: alguém corrige outro campo, e a cópia nunca fica sabendo. O segundo é raro e pior. Suponha que, depois de uma limpeza, o número 4 volte a ser usado, agora por outra nota, de outra filial.

```sql rodar
create table copia (recno integer primary key, filial varchar,
                    doc varchar, valor integer, apagado boolean);
insert into copia values (4, '01', '000012', 30, true);
create table lote as
select 4 as recno, '02' as filial, '000044' as doc,
       900 as valor, false as apagado;
insert into copia select * from lote
on conflict (recno) do update
set valor = excluded.valor, apagado = excluded.apagado;
select * from copia;
```

A cópia diz que a filial 01 emitiu a nota `000012` no valor de 900. A nota `000012` valia 30 e foi apagada. A de 900 é a `000044`, da filial 02. O resultado é uma **quimera**: cabeça de uma linha, corpo de outra. Contagem e soma geral batem com o ERP. O total por filial não bate.

A correção tem duas camadas. A primeira é barata: **atualize todas as colunas copiadas**, e não só as que você espera que mudem. A linha passa a ser inteira, seja a antiga ou a nova. A segunda serve para quem precisa guardar a história: use como chave o número de registro **mais** o momento da inclusão, `I_N_S_D_T_`, se a tabela o tiver. O dicionário só passou a oferecer a opção de criar esse campo a partir da versão 12.1.2410 [@tdnsx2]. Dois registros que reaproveitem o número terão nascido em horas diferentes.

::: teorema Repetir a carga não muda a cópia
Se a carga grava todas as colunas de cada linha pela chave, e a origem não mudou entre as duas execuções, executar o mesmo lote duas vezes deixa a cópia igual à que uma execução deixaria. Isso vale para lotes repetidos em qualquer ordem.
:::

::: demonstracao
Tome uma linha qualquer da cópia. Se a chave dela não está em nenhum lote, nenhuma execução a toca. Se está, cada execução grava os mesmos valores, porque a origem não mudou e todas as colunas são gravadas. Depois da primeira gravação, a linha já tem esses valores, e as seguintes não alteram nada. A ordem não importa porque linhas de chaves diferentes não interferem entre si.
:::

A frase "a origem não mudou" pesa. Se mudou, a segunda leitura traz um estado **mais novo**, o que é bom. O perigo é o contrário: uma leitura antiga, atrasada na rede, gravada depois de uma nova. A equipe da Netflix que construiu o DBLog tratou isso como requisito do sistema: uma versão anterior da linha não pode ser entregue depois de uma posterior [@andreakis2020, p. 1]. Em uma carga noturna, a regra prática é uma execução por tabela de cada vez, com trava.

## Linha 6: dividir pelo número, e não pela posição

`BETWEEN 1 AND 1000` divide pelo valor da chave. A alternativa que muita gente escreve é por posição: pule mil linhas, traga mil. As duas parecem iguais, até alguém remover uma linha no meio do caminho.

```sql rodar
create table erp (recno integer, nota varchar);
insert into erp values
  (1, 'A'), (2, 'B'), (3, 'C'), (4, 'D'), (5, 'E');
create table por_posicao as
select * from erp order by recno limit 2 offset 0;
create table por_faixa as
select * from erp where recno between 1 and 2;
delete from erp where recno = 1;
insert into por_posicao
select * from erp order by recno limit 2 offset 2;
insert into por_faixa
select * from erp where recno between 3 and 4;
select (select string_agg(nota, ' ' order by recno)
        from por_posicao) as por_posicao,
       (select string_agg(nota, ' ' order by recno)
        from por_faixa) as por_faixa;
```

Entre o primeiro lote e o segundo, a linha 1 saiu. Tudo andou uma posição para a frente. A leitura por posição pulou as duas primeiras do que sobrou, B e C, e **a nota C nunca foi lida**. Ninguém recebeu erro. A leitura por faixa não se abala: C tem o número 3, e a faixa de 3 a 4 continua sendo a dela.

::: teorema Faixas de uma chave que não muda leem cada linha uma vez
Se as faixas não se sobrepõem, cobrem todos os números até o limite e o número de uma linha nunca muda, então toda linha que existe durante a carga inteira é lida exatamente uma vez.
:::

::: demonstracao
O número da linha pertence a uma única faixa, porque elas cobrem tudo e não se sobrepõem. Como o número não muda, a linha está nessa faixa quando ela é lida, e não está em nenhuma outra. A linha existe durante a carga inteira, logo existe nesse momento.
:::

Há também o custo. Para pular $n$ linhas, o banco em geral precisa passar por elas. Com lotes de tamanho $b$ em uma tabela de $N$ linhas, a leitura por posição percorre $b + 2b + \dots + N$, cerca de $N^2/(2b)$ linhas. Com 40 milhões e lotes de 100 mil, são 8 bilhões de linhas percorridas para copiar 40 milhões: 200 vezes a tabela. Por faixa, com o índice da chave, o banco vai direto ao começo de cada uma.

O DBLog usa a mesma ideia com uma variação: guarda a última chave lida e pede as próximas acima dela. Assim os lotes têm sempre o mesmo tamanho, mesmo com buracos na numeração, e a carga recomeça do último lote completo [@andreakis2020, p. 3].

E o limite de cima? Leia o maior número **antes** do primeiro lote e pare nele. O que nascer durante a carga fica para a próxima. Sem limite, uma tabela muito ativa faz a carga perseguir um fim que se afasta.

## O carimbo conta quando a linha foi alterada, e não quando ficou visível

Agora a leitura só do que mudou. A regra parece completa: guarde a hora da última carga e leia tudo com carimbo maior ou igual.

A armadilha está em duas horas diferentes. O gatilho grava a hora em que a alteração **foi feita**. As outras pessoas só enxergam a alteração quando a transação é **confirmada**. Entre uma e outra pode haver um segundo ou vinte minutos.

A TOTVS publica a função que cada banco usa para obter a hora: `GETUTCDATE()` no SQL Server, `sys_extract_utc(systimestamp)` no Oracle e `timezone('utc', now())` no PostgreSQL [@tdnstamp]. A última esconde uma surpresa. No PostgreSQL, `now()` devolve a hora em que a transação **começou**, e o valor não muda até o fim dela [@pgdatetime]. Uma rotina de fechamento que abre a transação às 21h30 e altera uma nota às 22h10 carimba a nota com 21h30.

No quadro, a primeira carga lê às 22h00, e a segunda, na noite seguinte. A nota B foi alterada às 21h58 e confirmada às 22h05.

```sql rodar
create table mudanca (nota varchar, carimbo time, visivel time);
insert into mudanca values
  ('A', '21:50', '21:50'),
  ('B', '21:58', '22:05'),
  ('C', '22:30', '22:31');
select nota, carimbo, visivel,
       visivel <= time '22:00' as na_primeira,
       visivel > time '22:00' and carimbo >= time '22:00'
         as na_segunda,
       visivel > time '22:00'
         and carimbo >= time '22:00' - interval 15 minute
         as com_folga
from mudanca
order by nota;
```

B não aparece na primeira carga, porque às 22h00 ninguém de fora a enxergava. Também não aparece na segunda, porque o carimbo dela é anterior às 22h00. **Nenhuma carga futura vai buscá-la.** Se B era uma exclusão, a venda apagada fica ativa na análise. A última coluna mostra o conserto: recomeçar de quinze minutos antes.

```svg alt="Linha do tempo: a nota B recebe o carimbo às 21h58, a carga lê às 22h00 e a nota só fica visível às 22h05; a próxima busca começa depois do carimbo, e com folga começa antes" legenda="A faixa amarela é o tempo em que a mudança existe e ninguém a vê. A barra de baixo cobre o carimbo; a do meio, não."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">a nota B</text><path d="M20 96H380" stroke="#64748b" stroke-width="3"/><path d="M110 96H320" stroke="#facc15" stroke-width="7"/><circle cx="110" cy="96" r="8" fill="#facc15"/><text x="110" y="80" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">21h58</text><circle cx="220" cy="96" r="8" fill="#6aaeff"/><text x="220" y="80" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">22h00</text><circle cx="320" cy="96" r="8" fill="#34d399"/><text x="320" y="80" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">22h05</text><text x="110" y="124" font-size="15" fill="#facc15" text-anchor="middle">carimbo</text><text x="220" y="124" font-size="15" fill="#6aaeff" text-anchor="middle">carga lê</text><text x="320" y="124" font-size="15" fill="#34d399" text-anchor="middle">visível</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M110 96H320"/></circle><text x="16" y="166" font-size="15" fill="#fb8b8b" text-anchor="start">a próxima carga procura desde as 22h00:</text><path d="M220 182H380" stroke="#fb8b8b" stroke-width="8"/><text x="16" y="216" font-size="15" fill="#34d399" text-anchor="start">com folga, procura desde as 21h45:</text><path d="M60 232H380" stroke="#34d399" stroke-width="8"/></svg>
```

::: teorema Uma folga maior do que o atraso não perde mudança
Suponha que toda alteração seja confirmada no máximo $L$ depois do seu carimbo, medido no relógio do banco. Suponha que cada carga $k$ comece no instante $r_k$ desse relógio, veja tudo o que foi confirmado até $r_k$ e leia as linhas com carimbo maior ou igual a $r_{k-1} - L$. Então toda alteração confirmada entre $r_{k-1}$ e $r_k$ é lida pela carga $k$, ou uma versão mais nova da mesma linha é.
:::

::: demonstracao
Seja uma alteração com carimbo $s$, confirmada em $c$, com $r_{k-1} < c \le r_k$. Como $c - s \le L$, temos $s \ge c - L > r_{k-1} - L$. O carimbo passa no filtro. Como $c \le r_k$, a carga a enxerga. Se a linha foi alterada de novo antes da leitura, a carga vê a versão mais nova. O carimbo dela não é menor do que $r_{k-1} - L$, pela mesma conta aplicada a essa versão, que foi confirmada depois de $c$.
:::

A prova diz exatamente o que combinar com quem administra o banco:

- **Meça $L$.** É a transação mais longa que grava nessa tabela, e não um número redondo. No PostgreSQL, conte desde o começo da transação.
- **Use o relógio do banco.** Pergunte a hora ao banco no começo da carga, antes do primeiro lote, e guarde essa. O relógio da máquina que extrai pode estar adiantado, e está em outro fuso.
- **Não guarde o maior carimbo visto.** Parece equivalente e não é: se a última linha lida tiver carimbo 21h59, a próxima carga parte dali, e a prova deixa de valer se você não descontar a folga também.
- **A repetição é de graça para a correção.** Linhas lidas duas vezes não fazem mal, pelo teorema anterior. O custo é de leitura: com mudanças bem espalhadas pelo dia, uma folga de 2 horas acrescenta perto de um doze avos.

::: limite O que o carimbo ainda não cobre
**Linhas antigas.** Elas têm carimbo nulo até a primeira alteração [@tdnstamp]. Nenhuma comparação com nulo é verdadeira, e o filtro as ignora em silêncio. A primeira carga precisa ser completa.

**Tabelas sem o campo.** Uma página da própria TOTVS avisa que ele ainda não está em todas as tabelas [@tdnsfa]. A página não diz a data.

**Atualização do sistema.** As regras de atualização do dicionário dizem que o indicador `X2_STAMP` é sempre sobrescrito nos pacotes gerados pelo Gestão de Ambientes [@tdnsx2]. A página não diz o que acontece com o campo que já existe no banco. Verifique, no começo de cada carga, se o campo e o gatilho continuam lá, e pare se não estiverem.

**A remoção definitiva.** É o teorema da parte anterior.
:::

## Três horas que mudam o dia

O carimbo está em UTC. Quem trabalha no horário de Brasília está três horas atrás. Uma nota corrigida às 21h30 do dia 14 tem carimbo de 00h30 do dia **15**.

Para a carga, isso é inofensivo se todas as horas vierem do banco e em UTC. O estrago aparece no relatório. Alguém agrupa "correções por dia" direto pelo carimbo, e tudo o que aconteceu depois das 21h migra para o dia seguinte. No último dia do mês, migra para o mês seguinte. Converta para o horário local **antes** de cortar a data.

Outra perda é silenciosa. A TOTVS avisa que, em uma consulta feita de dentro do Protheus, o campo chega só com a data, sem a hora, a não ser que a consulta o converta em texto [@tdnstamp]. Uma marca d'água que perdeu a hora vira meia-noite. A carga relê o dia inteiro, o que é seguro, ou começa da meia-noite seguinte, o que perde um dia.

## O relógio também arredonda

No SQL Server, o campo é do tipo `DATETIME` [@tdnstamp], que arredonda para passos de 3 ou 4 milésimos de segundo [@msdatetime]. Duas alterações próximas podem ter o mesmo carimbo. Por isso a comparação é "maior **ou igual**", e por isso o carimbo não serve para ordenar mudanças. Ele diz *procure por aqui*. A linha diz *estou assim*.

# quebre
## O filtro certo no lugar errado já tinha um parente em 1977

O defeito da primeira passada tem uma forma geral: **a correção acontece na origem, e a cópia só recebe os nascimentos**. Um caso bem documentado é mais velho do que o Protheus.

M. Lynne Markus estudou dois sistemas em duas grandes indústrias. Em um deles, uma fábrica que ela chama de Athens tinha o próprio controle de produção, em computador, desde 1971. A sede da divisão instalou outro, comum às fábricas. Athens passou a alimentar os dois. Quando uma contagem física corrigia o estoque, a equipe registrava a correção **só no sistema antigo**, que era o que ela usava. O novo ficava cada vez mais desatualizado. A cada seis meses, mais ou menos, depois das reclamações da sede, a fábrica apagava tudo e recarregava uma fotografia [@markus1980, p. 23].

Está tudo ali: a carga que não leva mudança, a distância que cresce, a recarga completa como remédio que não trata a causa. E mais uma coisa, que nenhum filtro explica. Athens não corrigia o sistema da sede porque **não olhava para ele**. A cópia não tinha utilidade para quem a alimentava, e tinha para quem queria ver a fábrica de longe.

## A carga que termina bem sem ter lido nada

Um defeito quieto merece uma trava. A senha venceu, a visão foi recriada vazia ou o filtro de data ficou no futuro. A leitura devolve zero linhas, sem erro. Numa carga que só insere e atualiza, nada acontece, e o painel mostra ontem. Numa carga que apaga o que não veio, a cópia inteira fica marcada como apagada.

Homayouni descreve um parente próximo: em uma carga incremental, datas de início e fim configuradas de forma diferente entre as etapas fazem uma parte dos dados ser extraída e nunca chegar ao destino [@homayouni2018, p. 48].

Duas travas pegam a maioria desses casos. A primeira compara o volume com o costume: se a noite traz menos de um décimo do normal, pare e chame alguém. A segunda proíbe exclusão em massa: se a carga quer apagar mais de 1% da cópia de uma vez, pede confirmação de uma pessoa. Os dois limites são pontos de partida da aula, e não resultado de estudo. Ajuste-os com o seu histórico.

## Quando a limpeza foi um pedido de alguém

O teorema da ordem diz que a limpeza não estraga a cópia: a linha some do ERP e continua na análise, marcada. Para o total, é inofensivo. Para uma pessoa que pediu a eliminação dos próprios dados, é o contrário do que se prometeu.

Fidelidade e eliminação são deveres diferentes, e a mesma carga não cumpre os dois sozinha. A saída é tratar o pedido como um acontecimento próprio, com lista e responsável, que percorre todas as cópias. Marcar não apaga, e nem todo dado pode ser eliminado antes do prazo de guarda. Os papéis e os limites estão em [aula:lgpd], e o que acontece nos arquivos da análise, em [aula:apagardelta].

## Ligar o carimbo na tabela maior, em dezembro

O campo de carimbo parece um pedido pequeno. Vale olhar o que a pessoa que administra o ERP escuta quando alguém diz "é só ligar".

Ligar significa acrescentar uma coluna a uma tabela em uso e instalar um gatilho que roda **em cada alteração**, para sempre. A TOTVS recomenda abrir a tabela em modo exclusivo ao criar o campo, e indica as chaves de configuração geral para ambientes novos, montados do zero [@tdnboas]. Não encontramos medida pública de quanto o gatilho pesa. Quem administra vai responder por ele às duas da manhã. Quem pediu, não.

A hesitação tem história. Em 1996, Labio e Garcia-Molina já escreviam que quem administra o sistema reluta em dar acesso ao registro do banco, porque ele costuma exigir privilégios altos [@labio1996, p. 63]. Trinta anos depois, a cena se repete com outras palavras, e a equipe de dados ainda a conta como teimosia.

Um pedido que respeita os dois lados tem tamanho: uma tabela, primeiro no ambiente de teste, com a rotina mais pesada da empresa medida antes e depois, fora do fechamento, com o caminho de volta escrito. Se a medida vier ruim, a janela de 90 dias continua servindo, e a equipe de dados aceita o atraso.

## A coluna que mostra quem apaga

Este caso é fictício, como os números.

A Rede Aurora ligou a cópia com a marca de exclusão. Pela primeira vez, a sede enxerga os pedidos apagados. Antes, para ver um, era preciso estar na filial.

Noemi, da equipe de dados, faz uma consulta de curiosidade e para na primeira linha. A filial 07 apaga 4,1% dos pedidos. As outras duas que ela olhou apagam perto de 1%. Ela mostra a Ramiro, o diretor comercial, em uma conversa de corredor. Na mesma tarde ele escreve: "Quero na segunda um ranking de quem mais apaga pedido, por pessoa. Todo mês. Já imagino o que é".

Dalva dirige a filial 07 há nove anos. Fica sabendo pelo motorista.

### O que cada um está protegendo

Ramiro responde por uma margem que caiu, e pedido apagado é um lugar onde desvio se esconde. Perguntar é obrigação dele. Dalva responde por vinte e duas pessoas que vão ler esse ranking como acusação, sem ter sido ouvidas. Noemi quer que o trabalho sirva para alguma coisa, e percebe tarde que contou um número antes de entendê-lo.

E há Otto, que administra o ERP e está em silêncio na reunião. Ele sabe algo que os outros não sabem: há um ano, a pedido da diretoria, retirou dos vendedores a permissão de corrigir a condição de pagamento de um pedido já gravado.

### A segunda coluna muda a primeira

Noemi refaz a pergunta. Dos pedidos apagados, quantos foram digitados de novo, para o mesmo cliente e com o mesmo valor?

```sql rodar
create table pedido as
select f.filial, n as registro, n as cliente,
       100 + n % 41 as valor, n <= f.apagados as apagado
from (values ('01', 2000, 22), ('03', 1000, 12),
             ('07', 3000, 126)) as f(filial, pedidos, apagados),
     range(1, 3001) as t(n)
where n <= f.pedidos;
insert into pedido
select p.filial, p.registro + 3000, p.cliente, p.valor, false
from pedido p
join (values ('01', 7), ('03', 3), ('07', 99)) as r(filial, n)
  on r.filial = p.filial and p.registro <= r.n;
with marcado as (
  select p.*, exists (
    select 1 from pedido q
    where q.filial = p.filial and q.cliente = p.cliente
      and q.valor = p.valor and q.registro > p.registro
      and not q.apagado) as refeito
  from pedido p
)
select filial, count(*) as linhas,
       count(*) filter (where apagado) as apagados,
       count(*) filter (where apagado and refeito) as refeitos,
       round(100.0 * count(*) filter (where apagado)
             / count(*), 1) as pct_apagado,
       round(100.0 * count(*)
               filter (where apagado and not refeito)
             / count(*), 1) as pct_sem_volta
from marcado group by filial order by filial;
```

Na filial 07, 99 dos 126 apagados voltaram. Descontados esses, sobram 0,9%, o mesmo que a filial 03. A equipe de Dalva não apaga mais vendas do que as outras. Ela **corrige** mais, pelo único caminho que o sistema deixou: apagar e digitar de novo. Um telefonema explica o motivo: a 07 vende para oficinas, que mudam a forma de pagamento na hora de fechar.

O número de 4,1% era verdadeiro. A frase "a filial 07 apaga demais" era uma interpretação, e viajou mais depressa do que a conta. Repare também no limite da segunda coluna: um pedido refeito com outro valor aparece como apagado sem volta. E 27 pedidos apagados sem volta continuam sem explicação. A maioria deve ser desistência de cliente. "Deve ser" não é prova.

### O que fazer na segunda-feira

**Entregar o ranking por pessoa** atende o diretor e custa caro. Uma síntese de 94 amostras, com 23.461 pessoas, não encontrou ganho de desempenho com o monitoramento eletrônico e encontrou mais estresse [@ravid2022, p. 2 do manuscrito]. Nesta empresa há um custo mais imediato: a equipe da 07 aprende a não apagar. Deixa o pedido errado ativo e abre outro. O painel melhora, e a cópia passa a carregar venda que não existe.

**Esconder a coluna** protege Dalva hoje e desmonta o que a aula inteira construiu. A marca é o que faz a cópia ser fiel. E, se houver desvio, alguém escolheu não ver.

**Entregar por filial e por causa, depois de Dalva ler primeiro**, é o que Noemi propõe. O quadro mostra apagados, refeitos e sem volta, sem nome de pessoa. Os 27 vão para quem faz controle interno, que tem método e dever de sigilo para olhar caso a caso. A permissão que Otto retirou volta para a mesa. O preço é real: uma semana de atraso, um diretor contrariado e a chance de que, entre os 27, haja algo que uma semana ajude a esconder. Por isso ela avisa o controle interno **no mesmo dia**, e não na segunda.

Suspeita sobre uma pessoa não se resolve em painel. Vai para o canal que a empresa tem para isso, com reserva, e a pessoa tem direito de ser ouvida.

### O que a pesquisa previa

O outro sistema que Markus estudou é quase esta cena. Contadores das divisões guardavam as próprias transações e mandavam resumos à sede, já com as situações incomuns explicadas. Com o sistema novo, tudo caiu em um banco único, e a sede passou a poder olhar por dentro de cada divisão a qualquer hora [@markus1980, p. 13-14]. Quem ganhou acesso gostou. Quem perdeu o controle reclamou por anos, e uma divisão manteve os livros antigos em paralelo por dois [@markus1980, p. 15].

A previsão geral dela serve a quem extrai dados: a distribuição que deixa o desempenho de um grupo mais visível tende a ser recusada por esse grupo e bem recebida por quem quer influenciá-lo [@markus1980, p. 10]. São dois casos, em empresas dos Estados Unidos nos anos 1970, e a autora defende uma tese. Ela mesma examina a explicação rival, a de que o sistema era só ruim de usar, e reconhece que ela dá conta de boa parte do que se viu [@markus1980, p. 27-29].

Um estudo brasileiro equilibra o quadro. Diogo Nóbrega entrevistou dez pessoas que usavam o ERP de uma empresa pública de saneamento, seis anos depois da implantação. Elas contaram muita resistência no começo, com medo de perder o posto [@nobrega2009, p. 131]. Também disseram, na maioria, estar satisfeitas com a rapidez que ele trouxe [@nobrega2009, p. 147]. Resistir a um sistema e aprovar o resultado dele cabem na mesma pessoa, em anos diferentes. A resistência traz informação: aqui, trazia a permissão retirada.

O que muda o clima, na síntese de Ravid e colegas, é saber o que se coleta. Mais transparência veio com atitudes melhores: associação de 0,25, com intervalo de 0,11 a 0,39 [@ravid2022, p. 33 do manuscrito]. É correlação, e pequena a moderada. Aponta para o gesto mais barato da história: **avisar as filiais, antes de ligar a cópia, que os apagados passariam a ser vistos, por quem e para quê**. Ninguém fez isso. A aula [aula:metricaspessoas] cuida do que medir e do que deixar de medir.

### Um degrau acima

Quem é referência entre áreas aprende a tratar uma extração nova como uma mudança de visibilidade, e pergunta antes: *quem passa a ver o quê sobre quem?* A pergunta cabe no mesmo documento que lista as tabelas.

Quem está na diretoria deveria reler a história pelo começo. A regra que tirou a permissão foi dela. Fez subir o número de exclusões e ninguém mediu esse efeito. Um ano depois, a mesma diretoria viu o número e procurou um culpado na filial. O painel mostrava a consequência de uma decisão da sede com o endereço da filial 07.

# agora
## O teste de cinco minutos que substitui uma opinião

Antes de confiar no carimbo, faça este roteiro no **ambiente de teste**, em uma tabela que você vai extrair, com quem administra o ERP ao lado. Use as telas do sistema, e não comandos direto no banco: é o caminho das telas que você quer conhecer.

1. Escolha uma linha antiga e anote o carimbo. Se vier nulo, está de acordo com a documentação.
2. Corrija um campo pela tela. O carimbo deve mudar.
3. Apague a linha pela tela. Confira `D_E_L_E_T_` e veja se o carimbo mudou **de novo**. Esta é a linha que decide o desenho.
4. Inclua uma linha. Veja se o carimbo nasce preenchido.
5. Rode uma importação em massa ou uma rotina de fechamento. Compare o carimbo com a hora em que ela terminou: a diferença é a sua primeira medida de $L$.
6. Compare a hora do carimbo com a do relógio da parede. Devem estar a três horas de distância em Brasília.

Guarde o resultado com a data, a versão do Protheus, a do DBAccess e o banco. Refaça depois de cada atualização. Se o passo 3 falhar, você poupou meses de um painel que só cresce.

## Um acordo de leitura, em uma página

A técnica resolve metade. A outra metade é um combinado escrito entre quem extrai e quem responde pelo sistema. Este é o da Rede Aurora, fictício, já preenchido.

| Assunto | O que ficou combinado |
|---|---|
| O que sai | 6 tabelas, colunas listadas, com marca e número de registro. Nenhum dado de folha |
| Quando | Das 22h às 3h. Se passar das 3h, a carga para sozinha e recomeça do último lote |
| Quem lê no banco | Um usuário só de leitura, com dono e data de revisão |
| Limpeza | Avisada com 5 dias. A carga roda com a tabela fechada; Noemi confirma; Otto limpa |
| Atualização do ERP | Otto avisa; o teste do carimbo é refeito antes da primeira noite |
| Quem vê as exclusões | Gerente da filial, controle interno e auditoria. Por pessoa, só o controle interno |
| Se o ERP ficar lento | Otto desliga a carga sem pedir licença. A conversa vem depois |

A última linha costuma surpreender a equipe de dados, e é a que mais compra confiança. Quem pode parar a carga tem menos motivo para impedir que ela comece.

Falta perguntar se a leitura direta do banco é permitida no **seu** contrato, em especial se o fornecedor hospeda o sistema. O portal de atendimento da TOTVS recusou a nossa leitura automática, e por isso não afirmamos nada sobre a regra. Peça a resposta por escrito. A aula irmã, [aula:sapextrair], mostra o que acontece quando essa pergunta fica para o fim, e [aula:acordoescrito] ajuda a redigir.

## Exercícios, do reconhecimento à qualificação

::: exercicio 1. Qual defeito é este?
Associe cada sintoma a uma causa provável. (a) A cópia tem sempre mais dinheiro do que o ERP, e a diferença cresce devagar. (b) A diferença apareceu em um dia, não cresce e não some. (c) O total geral bate, e o total por filial não. (d) A diferença muda de sinal e some no dia seguinte.
:::

::: solucao
(a) Exclusões que não chegam: filtro de ativos na extração, ou marca fora do `DO UPDATE`. (b) Uma limpeza antes da carga, ou uma alteração confirmada tarde demais em uma carga sem folga. (c) Um campo que a carga não atualiza, como a filial, ou um número de registro reaproveitado. (d) Leitura torta: a tabela mudou entre um lote e outro. O item (b) tem duas respostas boas. Procure no diário da manutenção para separar.
:::

::: exercicio 2. Quanto de folga?
Em uma tabela, o carimbo é da hora da alteração. A transação mais longa medida em um mês durou 11 minutos. O banco vai migrar para PostgreSQL. A equipe quer usar 15 minutos de folga. O que você pergunta?
:::

::: solucao
Primeiro, 11 minutos é o maior valor **observado**, e não um limite. O fechamento anual não entrou no mês medido. Segundo, no PostgreSQL o carimbo passa a ser o do começo da transação [@pgdatetime]. A distância até a confirmação deixa de ser "da alteração ao fim" e vira a transação inteira, que pode ser bem maior. É preciso medir de novo, com essa definição. Como a leitura repetida não estraga a cópia, a folga pode ser generosa. Duas horas custam perto de 8% a mais de linhas lidas, se as mudanças forem uniformes ao longo do dia. Uma conferência semanal continua necessária para o que passar das duas horas.
:::

::: exercicio 3. A impressão digital que falha a cada cem dias
Para achar linhas alteradas em uma tabela sem carimbo, a equipe guarda, por linha, um resumo de 32 bits dos campos e compara com o da noite anterior. Labio e Garcia-Molina calculam que, com cerca de 1,79 milhão de linhas, passam em média 2.430 dias até uma comparação errar [@labio1996, p. 67]. Refaça a conta para 40 milhões de linhas. O que você recomenda?
:::

::: solucao
Duas linhas diferentes têm o mesmo resumo com chance $e = 2^{-32}$. A chance de uma noite sem nenhum erro entre $n$ comparações é $(1-e)^n$, e a espera média é $1/(1-(1-e)^n)$, perto de $2^{32}/n$ quando $n$ é pequeno diante de $2^{32}$. Com 1.789.570 linhas dá 2.400 dias. Os 2.430 do artigo vêm de arredondar $e$ para $2{,}3 \times 10^{-10}$. Com 40 milhões dá **108 dias**. Pouco mais de três meses. Com 64 bits, a espera passa de cem bilhões de dias. Recomende 64 bits.

Há uma ressalva a favor dos 32. A conta supõe que todas as linhas mudaram, porque só uma linha alterada pode ser confundida com uma igual. Se mudam 60 mil por noite, a espera sobe para cerca de 196 anos. O número do artigo é um pior caso.
:::

::: exercicio 4. Prove que "nunca reler apagados" é errado
Um colega propõe: "se a cópia já tem o registro como apagado, pule; ele não volta". Mostre uma sequência de acontecimentos, compatível com o que a TOTVS documenta, em que a regra perde uma venda. Depois diga que hipótese a tornaria correta.
:::

::: solucao
Um programa começa a incluir a nota 500 e pede o número do registro. O servidor grava a linha marcada como apagada [@tdninsert]. A carga lê nesse instante e copia "500, apagada". O programa termina, e a marca é retirada. Na noite seguinte, a regra encontra 500 como apagada na cópia e pula. A nota está ativa no ERP e apagada na análise, para sempre.

A sequência exige que a carga enxergue o estado intermediário. Se a inclusão inteira correr dentro de uma transação e a carga só ler o que foi confirmado, o intervalo fica invisível. A regra seria correta se a marca fosse definitiva: uma vez apagada, nunca ativa. A documentação não promete isso.
:::

::: exercicio 5. O que muda se a limpeza não avisar?
A empresa que mantém o banco faz a limpeza quando quer. A carga usa carimbo, com folga. Proponha a menor mudança que devolve a fidelidade, diga em quanto tempo o erro é descoberto e o que se perde da história.
:::

::: solucao
Leia toda semana a lista completa dos números de registro e junte com a cópia. O que estiver ativo na cópia e ausente na origem foi removido sem que a marca viajasse. Marque como apagado, com um campo a mais: "descoberto por ausência". O erro dura no máximo uma semana. Perdem-se a hora da exclusão e o estado final da linha: se o valor foi corrigido antes de ser apagada, ninguém saberá.

Trava obrigatória: se a lista vier vazia ou muito menor que a anterior, não marque nada e chame alguém. Uma lista cortada no meio, tratada como verdade, apaga metade da cópia.
:::

::: exercicio 6. Responda a Ramiro
Escreva a mensagem de Noemi ao diretor, em até 120 palavras. Depois, em voz alta, responda à réplica dele: "Você está protegendo quem?".
:::

::: solucao
Um exemplo: "Ramiro, o número que mostrei estava incompleto, e a falha foi minha. A filial 07 apaga 4,1% dos pedidos, mas 99 dos 126 foram digitados de novo no mesmo valor. Sem eles, fica em 0,9%, igual à 03. A causa provável é a permissão de corrigir pagamento, retirada há um ano. Restam 27 sem explicação: passei a lista hoje ao controle interno, que pode olhar caso a caso. Na sexta entrego o quadro por filial e por causa, depois de Dalva conferir. Recomendo não fazer ranking por pessoa. Você decide se devolvemos a permissão com registro de quem usou?"

À réplica, uma resposta possível: "A sua decisão. Um ranking errado some com a prova e com a equipe. Se houver desvio, o controle interno acha com método, e eu entrego a ele tudo o que tenho."

Dê um ponto para cada item, de 0 a 5: assume o próprio erro sem se arrastar; traz o número novo e o limite dele; aponta a causa sem culpar a diretoria; encaminha a suspeita ao canal certo no mesmo dia; termina com uma decisão que é do diretor.
:::

## Uma questão de qualificação

::: exercicio 7. Três sistemas, uma noite
A Cooperativa Lajeado, fictícia, juntou três empresas. Cada uma tem o seu Protheus. A empresa A tem carimbo em todas as tabelas, testado. A B tem carimbo só nas tabelas criadas depois de 2024. A C está em uma versão antiga, sem o campo, com 25 milhões de linhas de itens e 3 horas livres por noite; ler tudo leva 5 horas. A diretoria quer, em 60 dias, um painel único de margem, atualizado todo dia. A equipe de C diz que o sistema será trocado em um ano. Proponha a carga de cada empresa, o que o painel promete e o que você recusa. Há mais de uma resposta defensável.
:::

::: solucao Uma resposta comentada
**A:** carimbo com folga medida, lista de números de registro por semana e limpeza combinada.

**B:** as tabelas novas seguem A. Para as antigas, criar o campo é possível, e as linhas existentes ficarão nulas. Uma primeira carga completa resolve, se ela **começar depois** de o gatilho estar instalado. Na ordem contrária, uma mudança feita entre a leitura e a instalação se perde.

**C:** não vale instalar nada novo em um sistema com um ano de vida. Uma janela recente por noite, por data de movimento, e a tabela inteira repartida pelo fim de semana. Se só a noite existir, 25 milhões em 5 horas são 5 milhões por hora, e 3 horas dão 15 milhões: a tabela cabe em duas noites, sem folga para a janela. Reparta em três ou quatro.

**O painel promete** dias fechados, com a data da última conferência ao lado de cada empresa. A e B valem até ontem. Em C, uma mudança antiga pode demorar até quatro dias. Somar as três em um número só, sem esse aviso, é a falha mais provável do projeto.

**O que recusar:** um único mecanismo para as três, por elegância, e a promessa de tempo quase real.

**Outra resposta boa** deixa C fora do painel até a troca e entrega A e B em 30 dias. Perde um terço da visão e ganha confiança. Defenda-a pelo custo de construir algo que será jogado fora.

*Correção, de 0 a 10.* Dois pontos pela ordem entre gatilho e primeira carga em B. Dois pela conta de C. Dois por tratar remoção definitiva em cada empresa. Dois por dizer no painel a idade do dado. Um por medir a folga em vez de escolhê-la. Um por perguntar quem administra C e o que essa pessoa ganha ajudando um projeto que anuncia o fim do sistema dela.
:::

## Uma pesquisa pequena que cabe em um semestre

**Pergunta.** Com que frequência uma carga por carimbo sem folga perde alterações em um ERP real, e quanto a folga custa?

**Método.** Em um ambiente de teste, repetir uma carga de trabalho gravada de um mês, com a rotina de fechamento. Registrar, para cada alteração, o carimbo e a hora da confirmação, lida no registro do banco. Calcular, para folgas de 0 a 4 horas, quantas alterações escapam e quantas linhas são lidas a mais.

**Ameaças à validade.** Uma empresa só, um banco só. O ambiente de teste tem menos disputa por linhas, e por isso transações mais curtas. O ideal seria repetir em SQL Server e PostgreSQL, porque a hora do carimbo significa coisas diferentes nos dois.

# lembrar
## O que está firme, o que foi lido e o que é escolha

**Provado aqui.** A limpeza não estraga uma cópia que já recebeu as marcas. Uma lista de mudanças não revela uma remoção. Uma folga maior do que o atraso não perde alteração. Faixas de chave leem cada linha uma vez. Cada prova vale dentro das hipóteses escritas nela.

**Documentado pela TOTVS**, em páginas públicas lidas em 30 de dezembro de 2026: os campos de controle, o gatilho, a hora em UTC, o nulo das linhas antigas, a inclusão que nasce marcada e o PACK em modo exclusivo. Várias páginas não trazem data ou têm mais de dez anos. A versão instalada na sua empresa manda.

**Conclusão da aula, sem frase oficial que a diga:** a exclusão lógica muda o carimbo. Teste.

**Não encontrado:** se um número de registro pode voltar depois da limpeza na numeração feita pelo DBAccess, e quanto o gatilho custa em desempenho.

**Escolha de projeto:** a janela de 90 dias, os limites das travas, a semana entre listas de números. Mude com os seus dados.

Dos estudos e páginas citados lemos o texto, inteiro ou em parte, e a lista de fontes diz quais partes. Nenhum ficou só no resumo.

## Carimbo, fotografia ou registro do banco?

::: debate Qual método merece ser o padrão?
**A favor do registro do banco.** A equipe do DBLog o escolheu porque ele traz inclusões, alterações e **remoções**, na ordem em que foram confirmadas [@andreakis2020, p. 3]. Machado e colegas, em um trabalho brasileiro com uma siderúrgica, também partem dele. Citam uma comparação em que foi o método de menor impacto no banco [@machado2019, p. 5]. A carga deles caiu de uma hora para menos de um segundo por lote de cem registros, e eles mesmos avisam que a comparação não é justa: o sistema anterior era antigo, em lote e em uma máquina só [@machado2019, p. 17].

**A favor da leitura por consulta.** Ela pede um usuário de leitura, e não privilégio alto sobre o banco. Funciona igual nos três bancos. Quem herda a carga lê um `SELECT` e entende. E o registro do banco guarda pouco tempo de história: o próprio DBLog precisa ler as tabelas em lotes para formar a cópia inicial [@andreakis2020, p. 1].

**Como a aula decide.** Se o painel é diário, consulta com carimbo testado e lista de números por semana. Se alguém precisa do dado em minutos, ou a limpeza acontece sem aviso, o registro do banco compensa o trabalho. Nos dois casos, a conferência continua. Ela é a única peça que não depende de a carga estar certa.
:::

## Problemas em aberto

::: aberto Uma cópia que saiba dizer de que hora ela é
O DBLog cerca cada lote com duas marcas gravadas no registro do banco, para situar a leitura entre as mudanças [@andreakis2020, p. 4]. Quem só tem `SELECT` não dispõe disso. *Como investigar:* gravar no banco de origem uma tabela de marcas é tecnicamente pequeno, mas exige escrita, que o acordo de leitura costuma negar. Medir com que frequência a leitura torta altera um total publicado diria se o esforço vale. *Ameaça:* a resposta depende muito de quanto a empresa trabalha à noite.
:::

::: aberto Quanto uma exclusão conta sobre o desenho de uma tela
Na história da filial 07, apagar era um jeito de corrigir. Não encontramos, nesta busca, estudo que classifique exclusões lógicas de um ERP pelo motivo. *Como investigar:* cruzar apagados com inclusões seguintes do mesmo cliente e entrevistar quem apagou. *Ameaça:* quem é entrevistado sobre exclusões sabe que está sendo observado.
:::

## O que faria esta aula mudar de conselho

Uma frase oficial da TOTVS sobre exclusão e carimbo tornaria o teste uma formalidade. Uma medida pública mostrando que o gatilho pesa muito em tabelas grandes devolveria a janela de 90 dias ao primeiro lugar. Uma regra do fornecedor que proíba ler o banco levaria tudo isto para a API, assunto de [aula:protheusrest].

## Se você guardar quatro frases

1. Ser apagado é uma mudança, e mudança se copia.
2. Primeiro a carga, depois a limpeza.
3. O carimbo diz quando alguém mexeu; a folga cobre o tempo até todo mundo ver.
4. Antes de mostrar quem apaga, pergunte por que apagar foi o caminho.
