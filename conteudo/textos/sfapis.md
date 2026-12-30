# ideia
## Três contratos passam pela mesma porta
A primeira passada deu três hábitos: seguir o endereço, gravar por chave e contar chamadas. Cada um deles é a metade de um **contrato**, uma promessa entre quem chama e quem responde. Convém ver a outra metade, porque é nela que as integrações quebram.

::: definicao Os três contratos
- **Leitura.** O servidor promete que cada registro da consulta está em alguma página e que a falta de endereço significa fim. Quem lê promete seguir todos os endereços sem interpretá-los.
- **Escrita.** O servidor promete que a mesma chave leva à mesma ficha. Quem grava promete que o conteúdo repetido pode ser aplicado de novo sem mudar o resultado.
- **Orçamento.** O servidor aceita até $Q$ chamadas em qualquer janela de 24 horas. Quem chama promete caber, somado a todos os outros que usam a mesma organização.
:::

Os três têm naturezas diferentes. O primeiro é sobre **completude**: não faltar ninguém. O segundo é sobre **repetição**: não sobrar ninguém. O terceiro é sobre **convivência**: não tirar o lugar de ninguém. Um programa pode cumprir dois e violar o terceiro durante meses. O caso mais comum é o terceiro, porque nenhum teste de uma equipe só o enxerga.

## O endereço é um bilhete fechado de propósito
A resposta traz `nextRecordsUrl`, e a primeira passada pediu que ele fosse tratado como bilhete fechado. A regra parece capricho até se ler o motivo escrito por quem desenha APIs em grande escala. O guia público do Google para as próprias APIs manda que o marcador de página seja **opaco**, impossível de interpretar por quem recebe. A razão é direta: se der para desmontá-lo, alguém vai desmontar, e a partir daí o formato interno vira parte do contrato e não pode mais mudar [@aip158].

O mesmo guia traz a versão geral do defeito da página curta. O servidor pode devolver menos registros do que o pedido, inclusive **zero**, antes do fim. O marcador vazio é o único sinal de que acabou [@aip158]. A documentação da Salesforce diz algo compatível: até 2.000 registros por vez, e a página pode vir menor conforme o tamanho e a complexidade dos registros [@apirest68, p. 303]. São duas empresas concorrentes chegando à mesma regra. Quem programa contra qualquer API paginada pode adotá-la como padrão: **conte com o marcador, nunca com o tamanho**.

Há uma diferença que merece nota. A resposta da Salesforce traz também `done` e `totalSize`. Eles servem para conferir, e não para decidir quando parar.

## Idempotente não quer dizer "pode repetir quando quiser"
A gravação por chave externa costuma ser descrita com uma palavra só, **idempotente**. A norma do HTTP é precisa: um método é idempotente quando o efeito pretendido de vários pedidos **idênticos** é o mesmo de um [@rfc9110, seção 9.2.2]. O método PATCH, usado nessa gravação, não tem essa garantia por natureza, mas pode ser usado de um modo que a tenha [@rfc5789, seção 2].

Em símbolos, se $f$ é a gravação, idempotência é $f(f(x)) = f(x)$. Leia o que a fórmula **não** diz. Ela não diz que $f$ e outra gravação $g$ podem trocar de ordem. Se alguém corrige o cadastro entre o primeiro envio e a repetição, a repetição apaga a correção. A seção sobre a repetição que chega atrasada mostra isso acontecendo, com o remédio.

[aula:idem] constrói a chave de idempotência do zero. Aqui o assunto é o que sobra de risco depois que a chave existe.

## A cota é uma janela que anda, e isso muda o planejamento
"Cem mil por dia" sugere um pote que enche à meia-noite. Não é assim. O limite vale para o total de chamadas em 24 horas corridas, somando toda a organização [@limites2026, p. 2-4]. O exemplo do próprio documento ajuda: uma organização de teste, com 15.000 chamadas, que gastou 14.500 às 5h de quarta e 499 às 23h, só pode fazer mais uma até as 5h de quinta [@limites2026, p. 5].

::: definicao Cota por janela corrida
Seja $c(s, t]$ o número de chamadas entre os instantes $s$ e $t$. A cota é respeitada se, para **todo** instante $t$, $c(t - 24\text{h},\, t] \le Q$. Um limite por dia de calendário exige isso só para os instantes de meia-noite, e por isso é mais fraco: permite até $2Q$ em um intervalo curto em volta da virada.
:::

Existem outros desenhos. No **balde de fichas**, fichas pingam em ritmo constante e se acumulam até um máximo. No **balde furado**, os pedidos saem em ritmo fixo e o excesso cai fora. A janela corrida conta o que houve no último período [@farkiani2025, seção I]. [aula:limite] mostra como construir cada um do lado de quem responde. Do lado de quem chama, a pergunta prática é uma: *quando eu volto a poder?* Com fichas, em instantes. Com a janela de 24 horas, só quando as chamadas de ontem saírem da conta.

## O volume não escolhe a API sozinho
A primeira passada comparou 40.000, 200 e 16 chamadas. Falta uma opção intermediária que muda a conta. A API REST aceita um pedido **composto**, com até 25 pedidos dentro, dos quais até 5 podem ser gravações em grupo, e a documentação diz que o conjunto conta como **uma** chamada [@apirest68, p. 356-357]. Cinco grupos de 200 são 1.000 registros por chamada.

```python rodar
from math import ceil


def por_api(registros):
    return {
        "um por chamada": registros,
        "grupo de 200": ceil(registros / 200),
        "5 grupos em 1 pedido": ceil(registros / 1_000),
        "arquivo": 3 + 10 + 3,
    }


volumes = (50, 2_000, 40_000, 1_000_000)
tabela = {v: por_api(v) for v in volumes}
print(f"{'':22}" + "".join(f"{v:>10}" for v in volumes))
for nome in tabela[50]:
    linha = "".join(f"{tabela[v][nome]:>10}" for v in volumes)
    print(f"{nome:22}{linha}")
```

A última linha supõe um arquivo só, de até 100 MB, que é o tamanho recomendado para envio [@limites2026, p. 8], e dez perguntas sobre o andamento.

As 40.000 atualizações da bilheteria cabem em 40 chamadas pela porta comum. Isso enfraquece um argumento que se ouve muito, o de que a Bulk API é necessária "por causa da cota". Com 40 contra 16, a cota deixou de decidir. O que decide são outras perguntas:

| Pergunta | Puxa para REST em grupo | Puxa para arquivo |
|---|---|---|
| Alguém espera a resposta? | sim | não |
| Quem controla lote, falha e nova tentativa? | o seu programa | a plataforma, em boa parte |
| Quanto tempo dá para esperar? | segundos | sem prazo prometido |
| E se a rede cair no meio? | você sabe até onde foi | o arquivo já está lá |

Nem todo pacote sai barato. No recurso parecido chamado *batch*, cada pedido de dentro **conta** no limite [@apirest68, p. 378]. Dois recursos com nomes próximos, na mesma página do índice, com regra de cobrança oposta. O ponto em que o guia sugere a Bulk API, acima de 2.000 registros [@limites2026, p. 6], é uma recomendação do fornecedor, e não uma medida publicada com método.

# imagine
## O folhetim engana em dois lugares
O folhetim acerta no sinal de fim: a frase "continua no número 2" vale mais do que a espessura. O número de assinante também acerta, porque é o assinante, e não o carteiro, quem diz de quem é a ficha.

**O folhetim já está impresso.** Os fascículos não mudam enquanto você lê. Na leitura de um sistema vivo, alguém pode cadastrar, alterar ou apagar uma pessoa entre a primeira e a terceira página. A documentação garante o caminho até o fim da lista. Procuramos no guia uma promessa de que a lista é uma fotografia do instante inicial e não encontramos nesta leitura. Por isso o programa prudente compara totais, descarta identificador repetido e trata a leitura como **quase** simultânea.

**A banca não tem fila.** Na história, comprar mais um fascículo não atrapalha ninguém. Na organização, cada chamada sua é uma a menos para o site, a loja e a bilheteria. Uma imagem melhor para a cota é a caixa-d'água de um prédio: todos abrem a própria torneira, ninguém vê o nível, e o último andar é quem descobre que acabou.

# preveja
## A mesma carga, em outro horário, estoura uma cota que "sobrava"
Antes de ler o programa, faça a sua previsão. Os sistemas do museu gastam 90.000 chamadas por dia, espalhadas por igual. Uma carga de 25.000 roda toda noite às 22h. São 115.000 por dia, com cota de 120.000. No terceiro dia, para liberar a equipe mais cedo, alguém antecipa a carga para as 8h. O total daquele dia continua 115.000. Cabe?

```python rodar
COTA = 120_000


def gasto_por_hora(hora_da_carga):
    horas = []
    for inicio in hora_da_carga:
        dia = [3_750] * 24
        dia[inicio] += 25_000
        horas += dia
    return horas


def pior_janela(horas):
    somas = []
    for fim in range(24, len(horas) + 1):
        somas.append((sum(horas[fim - 24 : fim]), fim))
    return max(somas)


for nome, cargas in {
    "sempre às 22h": [22, 22, 22],
    "no terceiro dia, às 8h": [22, 22, 8],
}.items():
    horas = gasto_por_hora(cargas)
    dias = [sum(horas[d * 24 : d * 24 + 24]) for d in range(3)]
    pior, fim = pior_janela(horas)
    print(nome)
    print("   por dia do calendário:", dias)
    print("   pior janela de 24 h:", pior, "| cabe:", pior <= COTA)
```

Não cabe. Entre 8h do segundo dia e 8h do terceiro entraram **duas** cargas: a das 22h e a das 8h. A pior janela tem 140.000. Os três totais do calendário são idênticos, e qualquer relatório por dia diria que nada aconteceu. A primeira vítima nem é a carga: é quem chama logo depois, talvez o site.

```svg alt="Três dias com 115.000 chamadas cada; a janela de 24 horas entre o segundo e o terceiro dia contém duas cargas e soma 140.000" legenda="Cada caixa cinza é um dia do calendário. A moldura tracejada é uma janela de 24 horas: conte as barras amarelas dentro dela."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="16" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Três dias iguais, uma janela cheia</text><rect x="20" y="64" width="118" height="60" rx="3" fill="#17202c" stroke="#a9b7c6"/><text x="79" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">dia 1</text><text x="79" y="146" fill="#a9b7c6" font-size="15" text-anchor="middle">115.000</text><rect x="140" y="64" width="118" height="60" rx="3" fill="#17202c" stroke="#a9b7c6"/><text x="199" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">dia 2</text><text x="199" y="146" fill="#a9b7c6" font-size="15" text-anchor="middle">115.000</text><rect x="260" y="64" width="118" height="60" rx="3" fill="#17202c" stroke="#a9b7c6"/><text x="319" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">dia 3</text><text x="319" y="146" fill="#a9b7c6" font-size="15" text-anchor="middle">115.000</text><rect x="185" y="58" width="122" height="72" rx="3" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><rect x="130" y="68" width="8" height="52" rx="3" fill="#facc15" stroke="none"/><text x="126" y="100" fill="#facc15" font-size="15" text-anchor="end">22h</text><rect x="250" y="68" width="8" height="52" rx="3" fill="#facc15" stroke="none"/><text x="246" y="100" fill="#facc15" font-size="15" text-anchor="end">22h</text><rect x="300" y="68" width="8" height="52" rx="3" fill="#facc15" stroke="none"/><text x="296" y="100" fill="#facc15" font-size="15" text-anchor="end">8h</text><text x="246" y="176" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">24 horas: 140.000</text><text x="16" y="204" fill="#e6edf3" font-size="15" text-anchor="start">Em amarelo, as cargas de 25.000.</text><text x="16" y="224" fill="#a9b7c6" font-size="15" text-anchor="start">A janela pega duas; o calendário, uma.</text></svg>
```

A intuição falha porque pensa em dias como caixas separadas. Três regras saem do exemplo. Antecipar uma carga conta em dobro até a de ontem sair da janela. Refazer uma carga que falhou também. E a folga que importa é a da **pior janela**, que só aparece com medida por hora.

## O código do erro diz menos do que parece
Outra previsão que costuma falhar: ao passar da cota, que resposta chega? Quem já trabalhou com outras APIs responde 429, o código criado para "pedidos demais", que pode vir com um aviso de quanto esperar [@rfc6585, seção 4]. A Salesforce responde **403**, com o texto `REQUEST_LIMIT_EXCEEDED` no corpo [@apirest68, p. 16].

A troca de um número tem consequência no programa. Em HTTP, 403 quer dizer que o servidor entendeu e se recusa, e a norma recomenda que o cliente **não** repita automaticamente com as mesmas credenciais [@rfc9110, seção 15.5.4]. Uma biblioteca genérica pode fazer uma de duas coisas erradas: tratar como falta de permissão e acordar a pessoa que cuida de acessos, ou não reconhecer o limite e nunca abrir o disjuntor. O remédio é ler o corpo e dar a esse erro um nome próprio dentro do seu programa.

# rodar
## De quanto em quanto tempo perguntar "já acabou?"
A Bulk API trabalha em segundo plano, e o seu programa precisa saber quando buscar o resultado. Perguntar a cada minuto acha o fim na hora e gasta uma chamada por minuto. Perguntar de hora em hora economiza e atrasa. Dá para fazer melhor sem saber quanto a carga vai durar: **dobrar a espera** a cada pergunta.

::: teorema O preço de dobrar
Comece esperando $w$ e dobre a cada pergunta. Se a carga dura $T$, então o número de perguntas é $\lceil \log_2(T/w + 1) \rceil$, e o atraso entre o fim e a descoberta é menor que $T + w$.
:::
::: demonstracao
A pergunta de número $k$ acontece no instante $S_k = w + 2w + \cdots + 2^{k-1}w = w(2^k - 1)$. A descoberta ocorre no primeiro $k$ com $S_k \ge T$, isto é, $2^k \ge T/w + 1$, o que dá $k = \lceil \log_2(T/w+1) \rceil$.

Para o atraso, a pergunta anterior aconteceu antes do fim: $S_{k-1} < T$. Como $S_k = 2S_{k-1} + w$, temos $S_k < 2T + w$, e o atraso $S_k - T$ é menor que $T + w$.
:::

O pior caso é desagradável: uma carga de 90 minutos pode ser descoberta mais de meia hora depois. Um **teto** na espera corrige isso. Com teto $m$, o atraso nunca passa de $m$, e o número de perguntas volta a crescer com $T$, bem mais devagar.

```python rodar
def vigiar(duracao, espera, proxima):
    agora, perguntas = 0, 0
    while agora < duracao:
        agora += espera
        perguntas += 1
        espera = proxima(espera)
    return perguntas, agora - duracao


ritmos = {
    "a cada minuto": lambda e: e,
    "dobrando": lambda e: 2 * e,
    "dobrando até 15": lambda e: min(2 * e, 15),
}
for duracao in (3, 20, 90, 240):
    print(f"a carga leva {duracao} minutos")
    for nome, proxima in ritmos.items():
        perguntas, atraso = vigiar(duracao, 1, proxima)
        print(f"   {nome:16} {perguntas:>3} vezes, atraso {atraso}")
```

Para 240 minutos, são 240 perguntas no ritmo fixo, 8 dobrando e 19 com teto de 15 minutos. O prazo do museu é 7h, e a carga começa às 22h: um atraso de até 15 minutos não muda nada, e as 19 cabem em qualquer cota. A escolha do teto é uma conta de negócio. Quanto vale saber um minuto antes?

Este é um limite de quanto o **seu** programa espera, e não uma previsão de quanto a plataforma demora. O guia não promete prazo, e a duração depende do que mais está na fila [@bulk68, p. 92].

## A resposta 200 pode trazer metade de um fracasso
Em uma gravação em grupo, o código HTTP fala do **pedido**, e não dos registros. Se o pedido está bem formado, a resposta é 200, e cada item traz o próprio sinal de sucesso ou a lista de erros. O padrão é seguir com os que dão certo; para desfazer tudo quando um falha, é preciso pedir, com `allOrNone` [@apirest68, p. 388].

```python rodar
TRANSITORIO = {"UNABLE_TO_LOCK_ROW"}
status = 200
respostas = [
    {"success": True, "errors": []},
    {"success": False, "errors": ["UNABLE_TO_LOCK_ROW"]},
    {"success": True, "errors": []},
    {"success": False, "errors": ["REQUIRED_FIELD_MISSING"]},
]
enviados = ["SITE-1", "SITE-2", "SITE-3", "SITE-4"]

if status == 200:
    print("o programa apressado: 4 gravados")

destino = {"gravados": [], "tentar": [], "corrigir": []}
for codigo, item in zip(enviados, respostas, strict=True):
    if item["success"]:
        destino["gravados"].append(codigo)
    elif set(item["errors"]) <= TRANSITORIO:
        destino["tentar"].append(codigo)
    else:
        destino["corrigir"].append(codigo)
print("o programa que lê:", destino)
assert sum(map(len, destino.values())) == len(enviados)
```

O programa apressado contou quatro gravações e errou duas. O que lê separa três destinos. Um conflito de trava é passageiro, e o mesmo envio pode dar certo daqui a pouco. Um campo obrigatório vazio vai falhar hoje e amanhã: repetir só gasta cota. A última linha é a mais importante. Ela confere que **todo** enviado foi para algum lugar.

A lista de erros passageiros é uma decisão sua. O exemplo trata como passageiro só o conflito de trava. Comece com uma lista curta, e deixe o desconhecido cair em "corrigir", onde uma pessoa vai olhar. [aula:dlq] trata do que fazer com esse monte.

# linhas
## Por que seguir o endereço lê tudo, e contar páginas não
O laço da primeira passada tem uma condição só, `while endereco`. Vale provar que ela é suficiente, para saber exatamente o que se está supondo.

::: teorema Leitura completa
Suponha que o servidor cumpra três promessas:
1. cada registro da consulta está em exatamente uma página;
2. cada página, menos a última, traz o endereço da seguinte;
3. o número de páginas é finito, e a última não traz endereço.

Então o laço termina, e lê cada registro exatamente uma vez.
:::
::: demonstracao
Chame as páginas de $P_1, \dots, P_m$. *Invariante:* no começo da volta $i$, foram lidas exatamente $P_1, \dots, P_{i-1}$, e o endereço aponta para $P_i$. Vale na primeira volta, porque a consulta inicial devolve $P_1$. Se vale na volta $i$ com $i < m$, a volta lê $P_i$ e, pela promessa 2, recebe o endereço de $P_{i+1}$. Vale então na volta $i+1$. Na volta $m$, pela promessa 3, não há endereço, e o laço para. Foram lidas $P_1, \dots, P_m$, uma vez cada. Pela promessa 1, cada registro apareceu uma vez.
:::

Agora o atalho. Ele decide pelo tamanho da página. Imagine dois servidores que respondem à primeira chamada com 1.200 registros. No primeiro, a consulta acabou. No segundo, o servidor preferiu mandar menos, e há mais 1.300. Quem olha só o **tamanho** recebe a mesma informação nos dois casos e toma a mesma decisão. Em um deles, ela está errada. Nenhuma esperteza com o número conserta isso, porque a informação que falta não está nele. Está no endereço.

A prova também mostra onde a leitura correta ainda pode falhar: na promessa 1. Se registros entram e saem durante a leitura, "a consulta" muda de tamanho, e as fontes que lemos não dizem o que acontece em cada caso. A defesa é barata: guarde os identificadores em um conjunto, compare a contagem com `totalSize` e, se não bater, registre a diferença antes de decidir se refaz.

## Dois documentos da mesma casa discordam, e só um tem a data certa
Enquanto preparávamos esta aula, encontramos uma contradição que ensina mais do que a regra. Por quantas leituras abertas um mesmo usuário pode ter ao mesmo tempo?

- O guia de padrões de integração, atualizado em 22/7/2026, diz **dez**. A décima primeira derruba a mais antiga, e recomenda usuários separados por integração [@sfpadroes68, p. 45].
- O resumo de limites, atualizado em 18/12/2026, diz que **não há limite**. Os dez valeram até a versão 56.0; a retirada vale para todas as versões, e o resultado de uma consulta fica disponível por dois dias [@limites2026, p. 10].

O segundo é mais novo, conta a história da mudança e diz explicitamente que a regra antiga existiu. É nele que a aula confia. O primeiro também é oficial, traz a mesma versão 68.0 na capa e está errado nesse ponto.

Quantos usuários de integração foram criados, e pagos, por causa de um limite que não existe mais? A recomendação de separar continua boa por outro motivo: com um usuário por sistema, dá para saber quem gastou o quê e desligar um sem derrubar os outros. A conclusão sobreviveu, e a justificativa morreu. Quando a justificativa morre, alguém precisa decidir de novo.

::: exemplo Ficha de um limite
**Limite:** leituras abertas por usuário. **Valor:** sem limite. **Fonte:** resumo de limites, p. 10, atualizado em 18/12/2026. **Lido em:** 30/12/2026. **Contradição conhecida:** guia de padrões, p. 45, diz dez. **Quem depende disso:** a leitura do boletim. **Reler em:** a cada lançamento.
:::

## A repetição que chega atrasada
A chave externa resolve a duplicata. O que ela não resolve é a **ordem**. O site manda o plano "família" e não recebe resposta. A associada muda para "individual", e o novo envio passa na frente. Só então a repetição do primeiro chega.

```python rodar
def entregar(envios, com_versao):
    ficha = {}
    for versao, plano in envios:
        if com_versao and versao <= ficha.get("versao", 0):
            continue
        ficha = {"versao": versao, "plano": plano}
    return ficha["plano"]


na_ordem = [(1, "família"), (1, "família"), (2, "individual")]
atrasado = [(1, "família"), (2, "individual"), (1, "família")]
casos = {"na ordem": na_ordem, "atrasado": atrasado}
for nome, envios in casos.items():
    print(nome)
    print("   só com a chave:", entregar(envios, False))
    print("   chave e versão:", entregar(envios, True))
```

```svg alt="O site envia o plano família, depois individual; a repetição do primeiro envio, tracejada, chega por último ao CRM e apaga a mudança" legenda="O tempo desce. A seta tracejada saiu antes da verde e chegou depois dela. Só com a chave, vale quem chega por último."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="16" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">A repetição chega depois da correção</text><text x="70" y="56" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">Site</text><text x="330" y="56" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">CRM</text><path d="M70 64V248M330 64V248" stroke="#a9b7c6"/><path d="M70 84L322 96" stroke="#6aaeff" stroke-width="3"/><path d="M314 90L326 96L314 101" fill="none" stroke="#6aaeff" stroke-width="3"/><text x="196" y="80" fill="#6aaeff" font-size="15" text-anchor="middle">1: família</text><path d="M70 124L322 226" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><path d="M314 220L326 226L314 231" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="84" y="212" fill="#fb8b8b" font-size="15" text-anchor="start">1 de novo: família</text><path d="M70 150L322 150" stroke="#34d399" stroke-width="3"/><path d="M314 144L326 150L314 155" fill="none" stroke="#34d399" stroke-width="3"/><text x="226" y="142" fill="#34d399" font-size="15" text-anchor="middle">2: individual</text><text x="16" y="276" fill="#e6edf3" font-size="15" text-anchor="start">A última a chegar venceu, e era a mais velha.</text></svg>
```

Com a chave, há uma ficha só, e ela diz "família". Todas as gravações foram aceitas, nenhuma duplicou nada, e o cadastro está errado. A repetição era idempotente, e trouxe de volta um valor velho.

A segunda versão guarda, junto da ficha, a **versão** do dado que a escreveu, e recusa o que não é mais novo. A versão precisa nascer em quem é dono do dado: um contador ou a hora da alteração no site, e não a hora do envio. Na repetição, a hora do envio seria a mais recente, e a proteção premiaria justamente o atrasado.

Na Salesforce, a gravação por chave não compara versões sozinha: pelo guia, a chave encontrada uma vez leva à atualização [@apirest68, p. 52]. A comparação pode morar em três lugares, cada um com o seu preço:

| Onde comparar | Ganha | Custa |
|---|---|---|
| No programa que envia | não mexe no CRM | uma leitura a mais, e um intervalo entre ler e gravar |
| Em um gatilho no CRM | vale para qualquer origem | código na plataforma, que gasta dos tetos de [aula:sflimites] |
| Em uma fila com ordem por associado | nada chega fora de ordem | uma peça nova, e a fila de um associado pode travar |

Há também um caminho padrão no HTTP. O cliente diz "só altere se ninguém mexeu desde tal data", com `If-Unmodified-Since`, e recebe 412 se alguém mexeu [@apirest68, p. 11, 17]. A norma do PATCH recomenda esse tipo de pedido condicional quando a mudança depende do estado anterior [@rfc5789, seção 2]. O guia lista o cabeçalho para a leitura e gravação de registros um a um; não vimos nele o uso na gravação em grupo.

[aula:mamensageiro] mostra por que duplicata e atraso são inseparáveis em qualquer rede.

## Reconciliar um arquivo é uma conta de três parcelas
Terminada a carga em segundo plano, há **três** listas para buscar: os que deram certo, os que falharam e os que **não foram processados**. A terceira é a esquecida. Ela aparece quando a tarefa falha ou é cancelada no meio. O guia pede que o arquivo original não seja apagado até a conferência das três [@bulk68, p. 34].

$$ \text{enviados} = \text{gravados} + \text{com erro} + \text{não processados} $$

A ordem das linhas na resposta **não** é garantida [@bulk68, p. 40]. Quem casa resultado e envio pela posição troca os erros de dono: a mensagem "falta o sobrenome" vai para a pessoa errada. A chave externa volta a servir, agora para ligar cada resposta ao seu envio. É a mesma peça fazendo dois trabalhos, e uma boa razão para que todo registro enviado leve a sua.

# quebre
## Quando a cota aperta, todo mundo precisa de mais
Na segunda semana de novembro, o Museu do Boto passou de 115.000 chamadas em três tardes. Cecília, que cuida das integrações, recebeu a tarefa de repartir a cota de 120.000 e fez o que parecia justo: pediu a cada área o número de que precisava. Chegaram quatro respostas. Site, 34.000. Loja, 45.000. Bilheteria, 6.000. Painel da diretoria, 43.200. Somam 128.200.

A primeira ideia foi cortar todos na mesma proporção. Antes de responder, ela testou o que aconteceria se alguém pedisse mais do que precisa.

```python rodar
COTA = 120_000


def proporcional(pedidos):
    fator = min(1, COTA / sum(pedidos.values()))
    return {n: round(p * fator) for n, p in pedidos.items()}


def nivel_comum(pedidos):
    sobra, partes = COTA, {}
    fila = sorted(pedidos, key=pedidos.get)
    for posicao, nome in enumerate(fila):
        igual = sobra // (len(fila) - posicao)
        partes[nome] = min(pedidos[nome], igual)
        sobra -= partes[nome]
    return {nome: partes[nome] for nome in pedidos}


verdade = {
    "site": 34_000,
    "loja": 45_000,
    "bilheteria": 6_000,
    "painel": 43_200,
}
inflado = verdade | {"loja": 70_000}
for regra in (proporcional, nivel_comum):
    print(regra.__name__)
    print("   todos sinceros:", regra(verdade))
    print("   loja pede 70 mil:", regra(inflado))
```

```svg alt="No corte proporcional a loja recebe 42.122 se for sincera e 54.830 se inflar; no nível comum recebe 40.000 nos dois casos" legenda="Compare as duas barras de cada par. A diferença entre elas é o prêmio por pedir mais do que precisa."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="16" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">O que a loja recebe</text><rect x="16" y="40" width="12" height="12" rx="3" fill="#6aaeff" stroke="none"/><text x="34" y="52" fill="#6aaeff" font-size="15" text-anchor="start">pede 45 mil</text><rect x="190" y="40" width="12" height="12" rx="3" fill="#fb8b8b" stroke="none"/><text x="208" y="52" fill="#fb8b8b" font-size="15" text-anchor="start">pede 70 mil</text><text x="16" y="84" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Corte na mesma proporção</text><rect x="16" y="94" width="230" height="26" rx="3" fill="#6aaeff" stroke="none"/><text x="26" y="112" fill="#0f1419" font-size="15" text-anchor="start">42.122</text><rect x="16" y="126" width="300" height="26" rx="3" fill="#fb8b8b" stroke="none"/><text x="26" y="144" fill="#0f1419" font-size="15" text-anchor="start">54.830</text><text x="16" y="182" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Nível comum</text><rect x="16" y="192" width="219" height="26" rx="3" fill="#6aaeff" stroke="none"/><text x="26" y="210" fill="#0f1419" font-size="15" text-anchor="start">40.000</text><rect x="16" y="224" width="219" height="26" rx="3" fill="#fb8b8b" stroke="none"/><text x="26" y="242" fill="#0f1419" font-size="15" text-anchor="start">40.000</text><text x="16" y="282" fill="#e6edf3" font-size="15" text-anchor="start">Em cima, inflar rende. Embaixo, não.</text></svg>
```

Na divisão **proporcional**, a loja que diz a verdade recebe 42.122. A que pede 70.000 recebe 54.830, mais do que precisava, e o excesso sai do site, da bilheteria e do painel. Quem foi sincero paga por quem inflou. Na segunda regra, todos sobem juntos até cada um chegar ao que pediu ou a água acabar. A loja recebe 40.000 pedindo 45 ou pedindo 70. Mentir não rende.

::: teorema Pedir a mais não ajuda na regra do nível comum
Na regra do nível comum, quem pede $d_i$ recebe $\min(d_i, \lambda)$, com o nível $\lambda$ escolhido para esgotar a cota $Q$ quando a soma dos pedidos passa dela. Se todos querem se aproximar da própria necessidade $d_i$, ninguém ganha declarando outro número, digam os demais o que disserem.
:::
::: demonstracao
Fixe os pedidos dos outros. *Caso 1:* sinceramente, $i$ recebe $d_i$. É a sua necessidade, e nada melhora. *Caso 2:* sinceramente, $i$ recebe $\lambda < d_i$. Se declarar $d' \ge \lambda$, o nível $\lambda$ continua esgotando a cota, porque $\min(d', \lambda) = \lambda$, e $i$ recebe o mesmo. Se declarar $d' < \lambda$, recebe no máximo $d'$, menos do que antes. Nenhuma declaração a aproxima mais de $d_i$.
:::

Em economia, a regra se chama **uniforme**, e a propriedade é conhecida desde um trabalho de Yves Sprumont, de 1991. Uma nota de 2024 resume a sua posição: ela divide o mais perto possível da igualdade sem dar a ninguém mais do que quer, e não recompensa quem mente sobre a preferência [@arribillaga2024, seção 1]. Em computação, chama-se **max-min**, e reparte processador e rede há décadas. Ali Ghodsi e colegas a estenderam para vários recursos e contam por que o cuidado importa. Em uma empresa, máquinas exclusivas eram dadas a quem provasse uso alto. As pessoas passaram a pôr laços infinitos no código [@ghodsi2011, seção 3]. O relato é de conversa com operadores, e os autores o apresentam assim.

### O que a regra não sabe
Cecília tinha uma conta elegante e um resultado ruim. O nível comum deu 40.000 ao painel e 40.000 à loja, em novembro, quando a loja sustenta o museu. A regra impede a mentira e ignora a **importância**. Dá para acrescentar pesos, e aí alguém precisa dizer que a loja vale o dobro da diretoria. Essa frase não é técnica, e ninguém a diria em reunião.

Ela trocou de pergunta. Em vez de "quanto cada área precisa?", foi olhar **o que** cada chamada pedia. O painel tinha 5 telas, cada uma perguntando a cada 10 segundos quantas pessoas estavam na fila. São $5 \times 8.640 = 43.200$ por dia, dia e noite, com o museu fechado inclusive. O número que as telas mostram muda a cada poucos minutos.

### Quem fez o painel, e para quem
Davi construiu o painel em duas noites, em agosto. A diretora, Lourdes, tinha sabido pela imprensa de uma fila de três horas na porta do próprio museu, e pediu para nunca mais ser a última a saber. Ele resolveu, foi elogiado diante de todos, e ninguém falou de cota, porque ninguém tinha contado que ela existia. O painel atende a uma necessidade séria, e o que está errado nele é o intervalo.

Na quinta haveria a reunião da cota. Cecília tinha a lista de consumo por sistema e três jeitos de usá-la.

Projetar a lista resolveria em cinco minutos. Todos veriam 43.200 ao lado do nome do painel, e com razão. Davi ouviria aquilo diante de quem o elogiou, e Lourdes descobriria em público que a ferramenta dela apertava a loja. Levar a proposta de cotas sem dizer nada também era possível, e guardaria um dado que as outras áreas tinham direito de saber. Ela escolheu falar antes com Davi, e dizer à reunião que falaria. Escreveu duas mensagens.

A Davi, na terça: "O painel resolveu um problema real, e quero que ele continue. Ele faz 43.200 chamadas por dia, porque cada tela pergunta sozinha a cada 10 segundos. Eu devia ter avisado que existe uma cota, e não avisei. Se uma consulta por minuto alimentar as cinco telas, são 1.440. Lourdes veria um número com até um minuto de idade. Isso serve? Se servir, faço com você na quarta. Na quinta preciso mostrar o consumo por sistema, e prefiro mostrar já com o conserto e com o seu nome nele."

Às áreas, no mesmo dia: "Um sistema de leitura usa mais de um terço da cota, e o motivo é um intervalo curto demais. Já estou com o responsável. Na quinta trago a lista completa, com nomes e com o que muda. Até lá, ninguém precisa cortar nada."

Com a mudança, o total cai para $34.000 + 45.000 + 6.000 + 1.440 = 86.440$. Sobra cota para todos os pedidos, e a regra de divisão que ela calculou ficou na gaveta, para o dia em que a falta for real.

O preço existe. Por dois dias, as áreas souberam que havia um nome e que ele estava sendo segurado. Omar, da loja, perguntou se era a diretoria e se por isso o segredo. Se Davi tivesse respondido "não posso mexer", a quinta seria pior do que se a lista tivesse saído na terça. E a proposta depende de Lourdes aceitar um minuto de atraso, decisão que não é de Cecília nem de Davi.

A pesquisa ajuda pouco com a escolha e bastante com o hábito que a tornou possível. Tiago Espinha e colegas entrevistaram seis pessoas que mantêm programas ligados a APIs de terceiros e leram a política de quatro grandes fornecedores. Uma das recomendações é guardar os dados de uso, para saber quem usa o quê e **falar diretamente com quem é afetado** [@espinha2014, seção VI]. Seis entrevistas são um começo, e não uma prova. Do lado das filas, Behrooz Farkiani e colegas estudaram clientes independentes que dividem uma cota e não veem uns aos outros. Quando uma fração mínima de informação sobre o uso conjunto circula entre eles, os erros por excesso caem mais de 90% em relação à espera crescente comum [@farkiani2025, seção IV]. São programas, e não áreas de um museu. O paralelo é da aula: em ambos, o estrago vem de cada um decidir **sem ver o total**.

::: exercicio A área que pediu o dobro
Você cuida da cota de uma rede de bibliotecas. A equipe de eventos pediu 40.000 chamadas; pelo registro, usa 9.000. A coordenadora, que perdeu verba no ano passado por ter pedido o que gastava, diz em voz baixa: "se eu pedir 9, me dão 7".

Escreva o que você responde a ela, e uma mudança na regra de divisão que torne desnecessário o que ela fez. Até dez frases no total.
:::
::: solucao
Uma resposta possível: "Entendi por que você pediu 40. No ano passado, pedir o certo custou caro. O registro mostra 9.000, com pico de 14.000 em maio. Proponho escrevermos 9.000 com direito a 14.000 em maio, e eu levo o motivo junto. Se faltar em outra época, qual seria o sinal?"

Mudança na regra: partir do **uso medido**, e não do pedido; dividir pelo nível comum quando faltar; e garantir por escrito que quem devolve cota pode pegá-la de volta no trimestre seguinte sem novo processo.

**Correção, de 0 a 5.** Reconhece o motivo sem chamar de mentira (1). Põe o número medido e o pico na conversa (1). A regra nova tira a vantagem de inflar (2). Trata o medo de perder para sempre, que é a causa (1).
:::

**Um degrau acima.** Uma principal nota que o museu descobriu a cota no dia em que ela faltou, e pede que todo sistema novo nasça com um usuário próprio, um consumo previsto e um lugar onde os dois números aparecem lado a lado. Uma diretora repara em agosto. Ela elogiou a rapidez de duas noites e não perguntou o que o painel gastava. Quem recebe um elogio assim aprende o que contar da próxima vez, e o custo dificilmente entra na lista.

## Insistir contra uma cota diária não funciona em nenhum ritmo
A espera crescente com sorteio, de [aula:retry], serve para falhas que passam em segundos. Uma cota de 24 horas não passa em segundos. No estudo de Farkiani, com cem clientes e mais pedidos do que a cota aceitava, a espera crescente comum acumulou mais de dois mil erros por excesso, contra menos de duzentos do método que olha o estado conjunto [@farkiani2025, seção IV]. Lá a cota se refazia a cada minuto. Aqui, a folga só volta quando chamadas de ontem saem da janela.

O programa certo distingue dois tipos de recusa. Falha passageira: esperar e repetir, com número máximo. Cota esgotada: **parar**, avisar uma pessoa, guardar o trabalho e retomar pelo horário em que a janela libera. O cabeçalho `Sforce-Limit-Info` traz uso e limite em cada resposta [@apirest68, p. 12], e dá para frear antes. Uma trava simples, por exemplo suspender cargas adiáveis quando o uso passar de 80%, protege quem não pode esperar. O número é da aula; ajuste pelo seu pico.

A plataforma às vezes deixa passar um pouco do limite, em organizações pagas, até uma barreira fixa, e avisa para não contar com isso [@limites2026, p. 5]. É uma cortesia perigosa: um sistema que vive na tolerância não percebe que já passou.

## A versão da API tem data de morte marcada
Cada versão é mantida por pelo menos três anos, com um ano de aviso. As de número 31 a 40 perdem o suporte no Summer '27 e deixam de responder no Summer '28; pedidos a uma versão retirada recebem 410 [@apirest68, p. 18].

O fornecedor pode avisar com antecedência e mesmo assim a integração quebrar no último dia. Espinha e colegas contam que o Google anunciou um ano para sair de uma versão dos mapas, estendeu para três, e ainda havia gente pedindo mais algumas semanas. O Twitter fez diferente: desligava a versão antiga por uma hora, em dias anunciados, para que quem não leu o aviso descobrisse antes do fim [@espinha2014, seção IV]. A tese de Souhaila Serbout, sobre descrições públicas de APIs, encontrou mudanças que quebram o cliente 2,44 vezes mais frequentes do que as que não quebram [@serbout2025, p. 146]. São descrições em repositórios abertos, muitas de projetos jovens.

Faça o seu próprio apagão. No ambiente de ensaio, troque a versão antiga pela mais nova por um dia e veja quem reclama. O que ninguém percebeu quebrar em março não vira emergência em junho.

## A credencial que morre de quieta
A autenticação ganhou prazo. Desde 4/11/2026, em produção, o token de renovação vence após 30 dias sem uso. O próprio anúncio pede atenção às integrações que rodam pouco [@winter27]. Uma carga mensal que roda no dia 1º fica 31 dias parada depois de cada mês de 31 dias. Roda bem em 1º de maio, depois dos 30 dias de abril, e falha em 1º de junho, com um erro que não fala de calendário.

As saídas são ensaiar a renovação toda semana, sem carga, ou usar uma forma de autenticação que não dependa de token guardado. [aula:sfacesso] trata de quem essa credencial é e do que ela pode ver.

# agora
## Exercícios, da chamada à qualificação
::: exercicio 1. Conte antes de escolher
Uma livraria quer enviar 18.000 preços ao CRM toda noite. A edição é Enterprise, com 30 licenças de 1.000 chamadas, e os outros sistemas usam 96.000 por dia. Quantas chamadas sobram? Quantas a carga gasta por registro único, por grupo de 200 e por pedido composto com cinco grupos? Alguma opção não cabe?
:::
::: solucao
Cota: $100.000 + 30 \times 1.000 = 130.000$. Sobram 34.000. Um por chamada: 18.000, cabe. Grupos de 200: 90. Composto: 18. Todas cabem na conta do dia.

O registro único gasta mais da metade da sobra. Se a carga falhar no meio e recomeçar do início, pode chegar perto de 36.000 e estourar. Caber em um dia sem falha não é caber.
:::

::: exercicio 2. Quando volta a caber
A cota é 10. Houve 4 chamadas às 9h, 3 às 14h e 3 às 20h de segunda. Você precisa fazer 5 de uma vez. Qual é o primeiro horário possível? E se bastarem 4?
:::
::: solucao
Depois das 20h de segunda, a janela tem 10. Às 9h de terça saem 4, e ficam 6 usadas: cabem 4. Às 14h saem mais 3, e ficam 3 usadas: cabem 7. Para 5 de uma vez, **14h de terça**. Para 4, **9h de terça**.

Uma chamada a menos adianta cinco horas. Dividir o trabalho em pedaços menores não economiza cota, e pode economizar espera.
:::

::: exercicio 3. A versão que protege
No programa da repetição atrasada, alguém troca a condição `versao <= atual` por `versao < atual`. O que muda quando a **mesma** versão chega duas vezes? E se duas pessoas, em sistemas diferentes, criarem a versão 2 com conteúdos diferentes?
:::
::: solucao
Com `<`, a repetição da mesma versão é gravada de novo. Se o conteúdo é igual, o resultado não muda, mas a gravação acontece: gasta, dispara gatilhos e altera a data de modificação.

Com duas versões 2 diferentes, a regra `<=` mantém a que chegou primeiro, e `<` mantém a última. As duas perdem uma mudança sem avisar. O número só ordena quando **um** sistema é dono do dado. Com dois donos, é preciso decidir quem manda em cada campo, assunto de [aula:mestreerp].
:::

::: exercicio 4. O pior atraso com teto
Com espera que dobra a partir de $w$ e teto $m$, prove que o atraso nunca passa de $m$, e dê um limite para o número de perguntas em uma carga de duração $T$.
:::
::: solucao
A pergunta que descobre o fim veio depois de uma espera de no máximo $m$, e a anterior aconteceu antes do fim. Logo o fim está dentro dessa espera, e o atraso é menor que $m$, ou no máximo $w$ se a primeira pergunta já descobrir.

Para chegar ao teto são no máximo $\lceil \log_2(m/w) \rceil$ perguntas. Depois, cada uma cobre $m$. O total é no máximo $\lceil \log_2(m/w) \rceil + \lceil T/m \rceil$. Com $w = 1$, $m = 15$ e $T = 240$: $4 + 16 = 20$. O programa mediu 19.
:::

## Um caso com mais de uma resposta defensável
::: exercicio Qualificação: a bilheteria quer na hora
O museu aprovou a carga noturna da bilheteria por arquivo. Um mês depois, Teresa, da bilheteria, escreve: "preciso que cada visita apareça no CRM na hora". Os fatos:

- São 40.000 atualizações por dia, com pico de 9.000 entre 14h e 15h. Em um mês comum, as demais integrações usam 48.240: os 90.000 de antes, com o painel já consertado. A cota é 120.000.
- A equipe do CRM diz que ninguém abre a ficha de um visitante no mesmo dia, "que eu saiba".
- Teresa conta, em particular, que duas vezes a carga da noite falhou e ela só soube às 10h, por uma reclamação.
- Fazer registro a registro custa 1 dia. Fazer grupos a cada cinco minutos, 3 dias. Consertar a carga e o aviso de falha, 2 dias.

Escreva a recomendação em uma página, com o que você perguntaria a Teresa antes.
:::
::: solucao
**O pedido e a dor são diferentes.** "Na hora" é a solução que Teresa imaginou. O que aconteceu foi uma falha de que ela soube tarde, por outra pessoa. A pergunta é: "nas duas vezes, o que você precisava ter sabido, e a que horas?". Ela pode ter ainda uma necessidade que não contou; por exemplo, alguém na porta que consulta a ficha.

**Registro a registro.** $40.000 + 48.240 = 88.240$. **Cabe** na cota, e quem recusar por esse motivo errou a conta. Mas consome mais da metade do que sobrou, e uma repetição completa depois de uma falha já não caberia. Também espalha 9.000 gravações em uma hora, cada uma disparando as automações do objeto.

**Grupos a cada cinco minutos.** São no máximo 288 rodadas por dia. No pico, 750 registros por rodada cabem em 4 grupos, ou em um pedido composto. Com um composto por rodada, são no máximo 288 chamadas por dia. O dado tem até cinco minutos, e a falha aparece em cinco minutos, e não na manhã seguinte.

**Consertar a carga e o aviso.** Se a dor é só saber da falha, resolve em 2 dias. Um aviso às 22h30, com nome de quem age, e a conferência das três parcelas.

**Recomendação da aula:** o aviso já nesta semana, em qualquer cenário, porque os dois incidentes foram reais. Depois, os grupos de cinco minutos **se** a resposta de Teresa ou da porta mostrar alguém que usa o dado no mesmo dia. Defensável também: parar no aviso e rever em 60 dias, com a medida de quantas fichas são abertas no dia da visita. O "que eu saiba" do CRM é um palpite, e o registro de acesso pode trocá-lo por um número.

**O que faria mudar:** uma promoção na porta que dependa da ficha, ou uma cota menor.

**Critérios, de 0 a 10.** Pergunta pela necessidade antes de comparar técnicas (2). Refaz a conta e admite que registro a registro cabe (2). Dimensiona o pico, e não só o dia (1). Propõe o aviso de falha como item próprio (2). Dá condição e data para rever (1). Trata o relato em particular com cuidado: usa o fato e não expõe a pessoa (1). Diz o que mudaria (1).
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Quando um fornecedor muda um limite publicado, em quanto tempo os documentos do próprio fornecedor deixam de trazer o valor antigo?

**Método.** Escolher cinco plataformas com documentação datada e listar 50 limites. A cada lançamento, registrar o valor em todos os documentos oficiais da mesma casa. Medir quantos discordam e por quanto tempo. O caso dos dez cursores entra como o primeiro.

**Por que importa.** Equipes desenham sistemas em cima desses números, e uma contradição antiga custa licença, código e reunião.

**Ameaças.** Só se vê a versão atual de cada documento; sem uma cópia própria a cada lançamento, a história se perde. As cinco plataformas não representam as demais. E "discordar" exige regra: um valor antigo citado como história não conta.

**Cuidado.** Ler as páginas abertas uma a uma, respeitar as que recusam leitura automática e publicar a planilha com data e página.

# lembrar
## O que está firme, o que é razoável e o que é aposta
**Firme.** As regras de página, cota, gravação por chave e fim de versão, nos guias da versão 68.0 e no resumo de limites de 18/12/2026, lidos em 30/12/2026. As quatro provas da aula, dentro das hipóteses escritas. Que a janela corrida pode estourar com três dias de calendário idênticos.

**Razoável, com limite conhecido.** Que clientes que enxergam o uso conjunto erram menos: vem de uma emulação, com carga curta e sem cota diária. Que mudanças incompatíveis são comuns em APIs: vem de descrições públicas, e a Salesforce não foi estudada à parte. Que faz bem falar com quem usa: vem de seis entrevistas e da leitura de quatro políticas.

**Aposta da aula.** Que o conserto técnico feito antes da reunião preserva a confiança melhor do que a lista projetada. É julgamento, com um preço que a cena mostrou. Com alguém que já foi avisado três vezes, a escolha seria outra.

Até onde lemos. As obras desta aula foram lidas em parte, e cada nota em Fontes diz quais partes. Do trabalho de Sprumont, de 1991, não encontramos cópia aberta; o que dizemos dele vem da nota de 2024 que o resume, e a prova é da aula. Não executamos nenhuma chamada em uma organização real.

## Onde a discussão está aberta
**Cota em chamadas mede a coisa certa?** Um pedido composto com 1.000 registros e uma leitura de uma linha custam o mesmo, uma chamada. A conta incentiva a agrupar, e isso é bom. Também esconde o trabalho: quem agrupa bem pode sobrecarregar o banco sem aparecer no relatório. Outras plataformas cobram por peso do pedido. Não encontramos, nesta busca, estudo que compare o efeito das duas formas sobre o comportamento de quem programa. Seria possível com registros de uso antes e depois de uma mudança de regra, e a ameaça é que o fornecedor costuma mudar várias coisas de uma vez.

**Quem decide os pesos?** A regra do nível comum resiste a pedidos inflados quando todos valem o mesmo. Com pesos, a disputa muda de lugar: em vez de inflar o número, infla-se a importância. Na literatura que lemos, os pesos são dados de entrada [@ghodsi2011, seção 1]. Dentro de uma empresa, eles são o assunto.

**Programas que decidem sozinhos quanto chamar.** Com agentes de IA ligados ao CRM, o consumo deixa de seguir o relógio e passa a seguir a conversa. O desenho por horário, que sustentou esta aula inteira, fica menos seguro. Uma direção é dar a cada agente uma cota própria, com o corte do lado de cá, como em [aula:limiteagente].

## O que faria esta aula mudar de ideia
Se a Salesforce passar a responder 429 com tempo de espera, a seção sobre o código do erro perde a razão. Se a documentação disser que a leitura é uma fotografia do instante inicial, a conferência por identificador vira excesso de zelo. E uma medida em organização real que mostre a Bulk API demorando horas para 40.000 linhas mudaria a escolha da noite do museu.

## Para a segunda-feira
1. Liste os sistemas que chamam a sua organização, com usuário, versão da API e dono. Os que não têm dono são o primeiro achado.
2. Tire a maior janela de 24 horas do último mês. Compare com a cota, e não com a média.
3. Para cada carga, responda: se ela recomeçar do zero, ainda cabe?
4. Procure no código quem decide o fim da leitura pelo tamanho da página.
5. Ache uma gravação que possa chegar atrasada e pergunte de onde viria a versão.
6. Descubra o que o seu programa faz ao receber 403 com `REQUEST_LIMIT_EXCEEDED`.
7. Se um sistema gasta demais, fale com quem o fez antes de projetar a lista, e diga às outras áreas que está falando.

O item 6 cabe em uma tarde e costuma dar a resposta mais desconfortável: em muitos programas, ninguém sabe.
