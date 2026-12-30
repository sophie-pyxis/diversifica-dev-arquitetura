# ideia
::: limite Leia isto antes
Esta aula é sobre o desenho de um sistema. Não é orientação jurídica nem conselho para contratar crédito. O Banco Alameda é inventado, e os números dele também. As regras brasileiras foram lidas em **29/12/2026**, nas fontes indicadas, e mudaram várias vezes em 2026. Antes de usar qualquer uma, confira a norma do dia e fale com a pessoa habilitada.

Se você veio porque apareceu um desconto que não reconhece, vá para "Quebre de propósito": há uma tabela com os canais oficiais.
:::

## Três partes e um registro no meio
A primeira passada tratou o empréstimo como uma conversa entre a pessoa e o banco. No consignado existe uma terceira parte, e ela muda o desenho inteiro.

Este texto segue o caso de quem recebe aposentadoria ou pensão do INSS. São quatro papéis:

- a **pessoa**, que recebe o benefício e decide;
- o **banco**, que empresta. A norma o chama de instituição consignatária;
- o **INSS**, que paga o benefício e retém a parcela. A lei limita a responsabilidade dele a reter o que foi autorizado e repassar [@lei10820, art. 6º, § 2º];
- a **Dataprev**, empresa pública de tecnologia, que recebe os registros por uma API.

O ato que liga tudo tem nome próprio.

::: definicao Averbação
É a comunicação eletrônica em que o banco pede à Dataprev que inclua o contrato no sistema do INSS. Ela só entra se os requisitos da regra forem atendidos e se houver margem [@in138, art. 4º, X]. A partir dela, o desconto passa a ser possível.
:::

Em linguagem de arquitetura: **o dado mais importante da jornada não é seu.** A margem livre da pessoa mora em um sistema que o banco não controla, que outros bancos também usam, e que responde sim ou não. Todo o desenho desta aula sai dessa frase.

```svg alt="Três faixas: a pessoa, o banco e o registro do INSS. O pedido sai da pessoa, o banco analisa e propõe, a pessoa autoriza no Meu INSS, o banco averba no registro e só então deposita" legenda="Leia da esquerda para a direita. A pessoa aparece três vezes: pede, autoriza e recebe. O passo em amarelo é o único em que a margem é de fato reservada, e ele acontece fora do banco."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="8" y="8" width="384" height="88" rx="8" fill="#17202c"/><text x="18" y="29" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">pessoa</text><rect x="8" y="106" width="384" height="88" rx="8" fill="#17202c"/><text x="18" y="127" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">banco</text><rect x="8" y="204" width="384" height="88" rx="8" fill="#17202c"/><text x="18" y="225" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">registro do INSS</text><rect x="18" y="44" width="76" height="36" rx="7" fill="#3d2738" stroke="#f472b6" stroke-width="2.5"/><text x="56.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3">pede</text><rect x="140" y="44" width="92" height="36" rx="7" fill="#3d2738" stroke="#f472b6" stroke-width="2.5"/><text x="186.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3">autoriza</text><rect x="298" y="44" width="84" height="36" rx="7" fill="#3d2738" stroke="#f472b6" stroke-width="2.5"/><text x="340.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3">recebe</text><rect x="74" y="142" width="84" height="36" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2.5"/><text x="116.0" y="166" font-size="15" text-anchor="middle" fill="#e6edf3">analisa</text><rect x="270" y="142" width="92" height="36" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2.5"/><text x="316.0" y="166" font-size="15" text-anchor="middle" fill="#e6edf3">deposita</text><rect x="184" y="240" width="96" height="36" rx="7" fill="#3a3414" stroke="#facc15" stroke-width="2.5"/><text x="232.0" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">averba</text><path d="M56 80L89 132" stroke="#94a3b8" stroke-width="2.5"/><path d="M95 140L85 135L94 129Z" fill="#94a3b8"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M56 80L96 142"/></circle><path d="M130 142L162 90" stroke="#94a3b8" stroke-width="2.5"/><path d="M167 82L166 93L157 88Z" fill="#94a3b8"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M130 142L168 80"/></circle><path d="M196 80L216 228" stroke="#94a3b8" stroke-width="2.5"/><path d="M218 238L211 229L221 227Z" fill="#94a3b8"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M196 80L218 240"/></circle><path d="M248 240L292 190" stroke="#94a3b8" stroke-width="2.5"/><path d="M299 183L296 193L288 187Z" fill="#94a3b8"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M248 240L300 181"/></circle><path d="M322 142L337 92" stroke="#94a3b8" stroke-width="2.5"/><path d="M339 82L341 93L332 90Z" fill="#94a3b8"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M322 142L340 80"/></circle></svg>
```

## Um padrão se justifica por uma falha, um dano e uma pessoa
O resumo da aula diz que cada padrão entra com o nome da falha que trata. Dá para exigir mais.

::: definicao Justificativa de um padrão, nesta aula
É a lista: a **falha** que pode acontecer; o **dano** que ela causa; **quem** sofre o dano; o **padrão** que o evita ou diminui; a **prova** de que funciona; o **preço** de mantê-lo. Se um item estiver vazio, o padrão ainda não tem motivo para entrar.
:::

O item que costuma faltar é o terceiro. "Contrato duplicado" soa como problema do banco. Para quem recebe R\$ 2.000, uma parcela repetida de R\$ 180 são 9% do mês. A mesma falha, vista de dois lugares, pede urgências diferentes.

| Falha | Dano, e para quem | Padrão | Onde a aula completa está |
|---|---|---|---|
| A resposta se perde e o pedido repete | Dois contratos; a pessoa paga em dobro | Chave única | [aula:idem] |
| Birô fora do ar | Aprovar sem avaliar; a pessoa se endivida além do que pode | Disjuntor e estado de espera | [aula:breaker] |
| Dois canais leem a mesma margem | Desconto acima do limite | Reserva em um passo, no dono | [aula:transacao] |
| O contrato existe e o aviso não | A pessoa não sabe o que assinou | Outbox | [aula:outbox] |
| A pessoa desiste depois de pago | Desconto que continua | Compensação | [aula:saga] |
| Códigos do sistema central vazam | Regra nova espalhada por dez telas | Camada de tradução | [aula:acl] |
| Um parceiro dispara pedidos em massa | Oferta não pedida, assédio | Limite na entrada | [aula:gateway] |
| A regra muda no meio do mês | Contrato com o limite errado | Regra como dado, com vigência | Esta aula |

As sete primeiras linhas têm aula própria, e não as repito. O trabalho aqui é o que acontece **entre** elas: em que ordem entram, o que cada uma supõe da outra e o que nenhuma resolve.

## Por que esse crédito é mais barato, e quem carrega o resto do risco
Em um empréstimo comum, a pessoa recebe o salário e decide pagar. No consignado, a parcela sai antes. Christiano Coelho, João Manoel Pinho de Mello e Bruno Funchal estudaram a lei de 2003 como um experimento natural. Compararam o crédito pessoal com o de automóveis, que não mudou de regra, e encontraram queda dos juros e aumento do volume [@coelho2012, resumo]. A renda futura virou garantia.

A diferença continua grande. Com registros de mais de um milhão de pessoas entre 2013 e 2019, um grupo de pesquisadores encontrou taxa média de 146% ao ano no empréstimo pessoal e de 28% no consignado [@bonomo2025, p. 3]. O estudo saiu na série de trabalhos do Banco Central, com a ressalva de que as opiniões são dos autores.

::: debate Porta de entrada ou armadilha?
**Quem olha o acesso** vê uma linha barata para quem só teria a cara. Bonomo e colegas calculam ganhos de bem-estar com mais concorrência e observam que o consignado continua fora do alcance de quem trabalha sem registro [@bonomo2025, p. 3].

**Quem olha a proteção** vê outra coisa. Lúcio Evangelista, na Universidade Católica de Brasília, e Géssica dos Santos, na UFPB, tratam a pessoa idosa que contrata consignado como duplamente vulnerável e ligam a modalidade ao superendividamento [@evangelista, resumo; @santosufpb, resumo].

As duas leituras descrevem o mesmo mecanismo. O desconto antes do salário tira do banco o risco de não receber. E tira da pessoa a escolha de atrasar esta conta para comprar remédio.
:::

Há um terceiro resultado, menos óbvio. Karolina Andrade, na PUC-Rio, estimou que, entre 2013 e 2021, quem pegava consignado tendia a ser quem tinha **menos** risco. Ela avisa que o efeito pode vir da escolha das pessoas ou da habilidade dos bancos de selecionar, e que só teve dados por banco, não por contrato [@andrade2023, p. 14 e 41]. Para o arquiteto, a consequência é direta. A segurança do crédito faz a **inadimplência** parecer baixa, e um painel que só mostra inadimplência não vê quem ficou sem dinheiro para comer. Meça também reclamações, desistências e contratos refeitos.

## "Irrevogável" é uma palavra de engenharia
A lei diz que a pessoa pode autorizar o desconto "de forma irrevogável e irretratável" [@lei10820, art. 1º e 6º]. É essa palavra que faz o juro cair. Se a autorização pudesse ser retirada a qualquer momento, a garantia não valeria nada.

Ela convive com outras três regras que parecem dizer o contrário. A pessoa pode desistir em sete dias. Pode quitar antes, e o banco tem cinco dias úteis para entregar a conta do saldo [@in138, art. 10]. Pode levar a dívida a outro banco. Não há contradição. O que não se desfaz é a **autorização de descontar enquanto houver dívida**. O contrato pode terminar de vários jeitos.

Para o sistema, a leitura correta evita dois defeitos opostos. Um é o botão "cancelar desconto", que promete o que a lei não dá. O outro é a tela que diz "este contrato não pode ser cancelado" a quem está no terceiro dia. O texto da lei decide o verbo de cada botão: **desistir**, **quitar**, **transferir**, **contestar**. São quatro operações, com quatro efeitos sobre o dinheiro, e nenhuma se chama "cancelar".

## Em 2026 a regra mudou cinco vezes
A margem é o exemplo perfeito de número que não pode morar no código. Veja um ano só.

| Data | O que mudou |
|---|---|
| 7/1 | Publicada a Lei 15.327: benefício bloqueado por padrão, desbloqueio com biometria e outro fator, novo bloqueio após cada contrato, proibição de contratar por telefone ou procuração [@lei15327, art. 6º] |
| 29/4 e 8/5 | O TCU suspende novas operações e, nove dias depois, libera só o empréstimo pessoal [@agenciabrasil2026] |
| 19/5 | Entra em vigor o novo limite da Medida Provisória 1.355: 40% no total [@mp1355, art. 23 e 27]. No mesmo dia, o INSS passa a exigir autorização no aplicativo [@in138, art. 5º, IX] |
| 19/8 | A Instrução Normativa 213 ajusta portabilidade, comprovante de depósito e quem não tem biometria [@in213] |
| 31/8 | A medida provisória perde a validade sem ter virado lei [@ato89]. Volta o texto anterior: 45%, sendo 35% para empréstimos e 5% para cada cartão [@lei10820, art. 6º, § 5º] |

Repare no que aconteceu com o empréstimo, que é o produto desta aula. Durante a medida provisória, o total caiu para 40%, e o empréstimo podia usar **todo** esse limite [@mp1355, art. 23]. O teto do empréstimo, portanto, foi de 35% para 40% e voltou a 35%. Uma reportagem de agência, publicada em dois jornais que consultamos, dizia que ele ficou em 35% o tempo todo. Quando a notícia e a norma divergem, vale a norma, e o sistema precisa guardar **qual texto** sustenta cada número.

```svg alt="Linha do tempo de 2026 com o teto do empréstimo: 35% até 18 de maio, 40% de 19 de maio a 31 de agosto e 35% depois. Um degrau de 38% previsto para janeiro de 2027 aparece riscado, porque a norma que o criava perdeu a validade" legenda="A altura é o teto para parcelas de empréstimo. O trecho tracejado é uma regra futura que chegou a ser publicada e foi cancelada antes de valer."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M40 210H390" stroke="#94a3b8" stroke-width="2"/><path d="M44 145H150" stroke="#6aaeff" stroke-width="5"/><path d="M150 80H252" stroke="#facc15" stroke-width="5"/><path d="M252 145H386" stroke="#6aaeff" stroke-width="5"/><path d="M150 145V80M252 80V145" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><path d="M322 106H386" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="7 5"/><path d="M338 93L370 119M370 93L338 119" stroke="#fb8b8b" stroke-width="3"/><text x="97" y="131" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">35%</text><text x="201" y="66" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">40%</text><text x="290" y="131" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">35%</text><text x="354" y="84" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">38%</text><text x="97" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">lei</text><text x="201" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">medida prov.</text><text x="300" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">lei</text><text x="354" y="38" font-size="15" text-anchor="middle" fill="#fb8b8b">cancelada</text><path d="M58 206V214" stroke="#e6edf3" stroke-width="2"/><text x="58" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">jan</text><path d="M150 206V214" stroke="#e6edf3" stroke-width="2"/><text x="150" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">19/5</text><path d="M252 206V214" stroke="#e6edf3" stroke-width="2"/><text x="252" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">1º/9</text><path d="M330 206V214" stroke="#e6edf3" stroke-width="2"/><text x="330" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">1/2027</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M44 145H150V80H252V145H386"/></circle></svg>
```

O trecho tracejado é o detalhe que derruba sistemas. A medida provisória já trazia a agenda dos cortes: dois pontos a menos em cada 1º de janeiro, a partir de 2027 [@mp1355, art. 23]. Uma equipe cuidadosa teria cadastrado a regra futura em maio. Se ninguém a cancelou em setembro, ela acorda sozinha em 1º de janeiro de 2027.

## O que esta aula não cobre
**O consignado de quem tem carteira assinada** segue outra parte da lei, com outra operação e o FGTS como garantia possível. **O de servidores públicos** tem gestão própria. **Os cartões consignados** ficam de fora por decisão do caso, e por prudência: novas contratações foram suspensas pelo TCU em abril. Uma apresentação do tribunal ao Senado, de 15/12/2026, ainda lista a suspensão das versões com cartão, junto com um recurso acolhido [@tcu2026senado, p. 6]. Não conseguimos ler o acórdão.

# imagine
## O que o barco ensina e o que ele esconde
A lista do barco funciona porque cada item responde a uma pergunta. Ela também mostra o que falta: uma tripulação leva o colete **para quem está a bordo**, e não para proteger o casco.

Três diferenças importam.

**No barco, todos correm o mesmo risco.** No empréstimo, não. Se o sistema falha por uma hora, o banco perde vendas. A pessoa pode perder o dinheiro do mês. Um projeto que chama os dois casos de "indisponibilidade" já escolheu um lado sem perceber.

**O barco volta ao porto.** A travessia tem fim. Aqui o contrato pode durar 108 parcelas, nove anos. O sistema que assina hoje terá de explicar o que assinou em 2035, com outra equipe e outra lei.

**O mar não tem intenção.** A tempestade não estuda o barco. O golpe estuda. Ele procura a pergunta que a tripulação não fez, e muda de lugar quando ela é respondida. Colete contra queda não protege de alguém que convence o passageiro a pular.

A âncora da história também merece uma segunda leitura. Ela não é ruim. Ela é de outro barco. Quando este módulo tiver três equipes e milhões de contratos, parte do que hoje ficou de fora entra. O que se escreve na recusa é a condição que muda a resposta.

# preveja
## Quatro previsões que costumam falhar nesta jornada
**"Se deu erro, não aconteceu."** É a que a primeira passada testou. A resposta perdida é diferente da operação perdida. O programa vê silêncio nos dois casos, e só um deles criou um contrato.

**"Com biometria, a fraude acaba."** A biometria responde a uma pergunta: este rosto é o do cadastro? Ela não pergunta se a pessoa entendeu, se está sendo pressionada ou se alguém ao lado segura o telefone. A parte "Linha a linha" faz a conta.

**"Sete dias a partir da assinatura."** O Código de Defesa do Consumidor conta o prazo da assinatura **ou** do recebimento, quando a contratação é fora do estabelecimento [@cdc, art. 49]. A norma do INSS conta do **recebimento do crédito** [@in138, art. 9º]. Um sistema que dispara o relógio na assinatura pode negar um direito que ainda existe. Na dúvida entre duas datas, use a que dá mais prazo à pessoa e pergunte ao jurídico.

**"Pessoa idosa cai mais em golpe."** Muita gente responde sem piscar. A melhor evidência que lemos mede quantas pessoas idosas são atingidas, e não compara com as mais novas. Uma metanálise com 12 estudos e 41.711 pessoas, nos Estados Unidos, estimou que **5,4%** das pessoas idosas que vivem em casa sofrem fraude ou golpe financeiro por ano, com intervalo de 3,2% a 7,6%. Os autores acham que o número verdadeiro é maior [@burnes2017, resumo].

Dá uma pessoa em cada 18. É muito para um problema de saúde pública, como eles o tratam, e pouco para tratar cada cliente de 70 anos como alguém incapaz de decidir. O mesmo estudo traz um aviso sobre medir. Quem fez perguntas específicas sobre tipos de golpe encontrou o dobro de casos de quem fez uma pergunta geral, 7,1% contra 3,6% [@burnes2017, resumo]. Se a sua central pergunta "o senhor foi vítima de fraude?", ela vai contar a menos. Pergunte: "alguém pediu sua senha?", "o dinheiro caiu na sua conta?", "você pediu este empréstimo?".

::: exemplo Antes de continuar, escreva
Imagine que a averbação foi aceita e o depósito falhou. Quem está pior neste minuto: o banco ou a pessoa? E daqui a um mês? Guarde a resposta para comparar com a parte "Linha a linha".
:::

# rodar
## O caminho inteiro, com quem espera em cada ponto
O exemplo curto tinha três situações. A jornada pela norma atual tem mais, e cada uma existe porque alguém está esperando alguém.

1. **Pedido.** A pessoa simula e pede. O banco lê a margem com autorização dela para acessar os dados [@in138, art. 4º, VII] e consulta o birô.
2. **Em análise.** O birô não respondeu. Ninguém decidiu nada.
3. **Proposto.** O banco envia o contrato e um resumo à Dataprev, e a proposta aparece no aplicativo Meu INSS. A pessoa tem **cinco dias** para autorizar, desistir ou contestar. Se não fizer nada, a proposta é cancelada [@in138, art. 5º, §§ 17 a 19].
4. **Averbando.** O banco mandou registrar e ainda não sabe o resultado.
5. **Averbado.** A margem está reservada. O dinheiro ainda não saiu.
6. **Ativo.** O dinheiro está na conta. O desconto começa no mês seguinte ao do envio, se o registro chegar até o segundo dia útil [@in138, art. 17].

O silêncio da pessoa, no passo 3, **cancela**. Essa escolha da norma é uma lição de desenho. Em muitos produtos, quem não responde é tratado como quem aceitou.

Todo mapa de situações deve passar por duas perguntas que um programa responde. Existe situação sem prazo? Existe situação de onde não se sai?

```python rodar
FIM = {"encerrado", "recusado", "cancelado", "desfeito"}
rascunho = {
    "pedido": {
        "birô e política ok": "proposto",
        "sem margem": "recusado",
        "birô não responde": "em análise",
    },
    "em análise": {"birô volta": "pedido"},
    "proposto": {"pessoa autoriza": "averbando", "pessoa contesta": "cancelado"},
    "averbando": {"registro aceita": "averbado", "registro nega": "recusado"},
    "averbado": {"dinheiro na conta": "ativo"},
    "ativo": {"última parcela": "encerrado", "pessoa desiste": "desfeito"},
}
consertos = {
    "pedido": {"prazo: 1 hora": "em análise"},
    "em análise": {"prazo: 2 dias": "cancelado"},
    "proposto": {"prazo: 5 dias": "cancelado"},
    "averbando": {"prazo: consultar pelo número": "averbando"},
    "averbado": {"prazo: depósito não saiu": "desfeito"},
    "ativo": {"fraude confirmada": "desfeito"},
}


def revisar(mapa):
    sem_prazo = [e for e, saidas in mapa.items() if "prazo" not in " ".join(saidas)]
    chegam = set(FIM)
    while True:
        novos = {e for e, saidas in mapa.items() if chegam & set(saidas.values())} - chegam
        if not novos:
            break
        chegam |= novos
    return sem_prazo, sorted(set(mapa) - chegam)


completo = {e: rascunho[e] | consertos[e] for e in rascunho}
for nome, mapa in [("rascunho", rascunho), ("completo", completo)]:
    sem_prazo, presos = revisar(mapa)
    print(nome, "| sem prazo:", ", ".join(sem_prazo))
    print(nome, "| sem saída:", ", ".join(presos) or "nenhum")
```

O rascunho não tem beco sem saída, e isso engana. Existe um caminho para fora de "em análise": o birô voltar. Se ele não voltar, a pessoa espera para sempre, com o pedido vivo e a tela dizendo "aguarde". **Ter saída não é o mesmo que ter prazo.** Na versão completa, a única situação sem prazo próprio é `ativo`, que termina na última parcela.

Os prazos de 1 hora e 2 dias são inventados. O de 5 dias é da norma. Escreva essa diferença no próprio código: um prazo você pode negociar na reunião, o outro não.

## A regra como dado, com começo, fim e cancelamento
A tabela abaixo guarda o teto do empréstimo com a data em que começa, a data em que termina, a fonte e uma coluna que quase todo mundo esquece: quando a regra foi **cancelada antes de valer**. A pessoa do exemplo recebe R\$ 2.000 e não tem outros descontos.

```sql rodar
create table regra (
  limite text, teto decimal(4,2), desde date, ate date,
  cancelada_em date, fonte text);
insert into regra values
  ('total',    .45, '2023-06-19', '2026-05-19', null, 'Lei'),
  ('parcelas', .35, '2023-06-19', '2026-05-19', null, 'Lei'),
  ('total',    .40, '2026-05-19', '2026-09-01', null, 'MP'),
  ('parcelas', .40, '2026-05-19', '2026-09-01', null, 'MP'),
  ('total',    .45, '2026-09-01', null, null, 'Lei'),
  ('parcelas', .35, '2026-09-01', null, null, 'Lei'),
  ('parcelas', .38, '2027-01-01', '2028-01-01',
    '2026-09-01', 'MP');
with pedidos(dia) as (values
  (date '2026-04-10'), (date '2026-07-10'),
  (date '2026-10-10'), (date '2027-01-10'))
select dia, fonte, (2000 * teto)::int as parcela_maxima,
  cancelada_em is not null as cancelada
from pedidos join regra
  on dia >= desde and (ate is null or dia < ate)
where limite = 'parcelas'
order by dia, cancelada;
```

Os quatro pedidos têm a mesma pessoa, a mesma renda e respostas diferentes: 700, 800, 700 e 700. A última linha é o fantasma: sem a coluna `cancelada_em`, janeiro de 2027 teria **duas** regras, e o sistema escolheria uma por acaso ou cairia.

Quatro decisões estão escondidas nessa tabela:

- **O fim não pertence ao período.** `ate` é o primeiro dia em que a regra não vale mais. Assim, um dia nunca fica com duas regras nem com nenhuma.
- **Vale a data do contrato, e não a de hoje.** A própria medida provisória protegia os contratos assinados antes de cada corte [@mp1355, art. 23]. Quem recalcula contratos antigos com o teto novo cria um problema que não existia.
- **A fonte mora na linha.** Quando alguém perguntar "por que 800?", a resposta é uma consulta.
- **Duas pessoas cadastram.** Uma digita, outra confere na norma. É o dado mais caro de errar do módulo: o banco que retém acima do limite perde as garantias que a lei lhe dá [@lei10820, art. 6º, § 6º].

O percentual também não incide sobre o valor cheio. Antes dele saem os descontos obrigatórios, como pensão alimentícia e imposto de renda [@in138, art. 7º]. Se a pessoa do exemplo paga R\$ 400 de pensão alimentícia, a base cai para 1.600, e o teto de 700 vira 560.

## Quanto custa dizer "a parcela cabe"
A regra limita a **parcela**. Isso empurra a conversa de venda para uma pergunta só: cabe no mês? Veja o que a pergunta esconde, para R\$ 10.000. O teto de juros para esse empréstimo era de 1,85% ao mês, segundo reportagem de outubro [@jb2026]. A conta não inclui imposto nem tarifa.

```python rodar
def parcela(valor, juros, meses):
    return valor * juros / (1 - (1 + juros) ** -meses)


for juros, meses in [(0.0185, 48), (0.0185, 84), (0.0185, 108), (0.0160, 84)]:
    mensal = parcela(10_000, juros, meses)
    total = mensal * meses
    print(
        f"{juros:.2%} em {meses:3} meses:",
        f"parcela {mensal:6.2f},",
        f"total {total:9,.2f}, juros {total - 10_000:9,.2f}",
    )
```

De 84 para 108 meses, a parcela cai R\$ 20,86, e os juros sobem R\$ 3.399,81. Quem vê a parcela acha que ganhou. Um quarto de ponto a menos na taxa, com o mesmo prazo, economiza mais de R\$ 1.500.

O Código do Consumidor manda informar, antes da contratação, o custo efetivo total, a taxa mensal e o número de prestações, e proíbe esconder ou dificultar a compreensão dos riscos [@cdc, art. 54-B e 54-C]. Para o arquiteto, isso é requisito, e não texto de rodapé. A tela que oferece prazo maior mostra, com o mesmo tamanho de letra, quanto a mais será pago. E o serviço que calcula entrega os três números juntos, para nenhum canal poder mostrar um só.

## A fila que o birô deixa para trás
O pedido em análise resolve a hora ruim. Falta saber o que acontece depois. Suponha 40 pedidos por hora e um birô fora do ar por 8 horas. Na volta, há 320 esperando, e os novos continuam chegando. Se o módulo reprocessa 60 por hora, sobram 20 por hora para o acúmulo, e a fila leva **16 horas** para zerar. A conta geral está em [aula:outbox].

O prazo de 2 dias do nosso mapa aguenta essa parada. Uma de dois dias inteiros, não: seriam 1.920 pedidos e quatro dias de fila. Aí a escolha honesta é avisar cedo. "Não conseguimos avaliar o seu pedido. Ele foi cancelado, e nada foi contratado. Você pode refazer quando quiser." A frase tem o que a pessoa precisa saber: não há dívida.

Aprovar todo mundo para limpar a fila não é uma opção. Quem oferece crédito deve avaliar de forma responsável as condições de quem pede [@cdc, art. 54-D]. O estado de espera é o jeito de cumprir isso com uma dependência fora do ar.

# linhas
## Conferir a margem do seu lado nunca é suficiente
No conserto da primeira passada, a margem ganhou um dono dentro do banco. Isso resolve o app contra o parceiro. Não resolve o Alameda contra outro banco, que também vende consignado para a mesma pessoa, no mesmo minuto.

::: teorema Só o dono da margem consegue garantir o limite
Sejam vários bancos que podem comprometer a margem $L$ de uma pessoa. Se cada um decide com base em uma leitura feita antes, e a decisão não passa por uma operação única que compare e reserve, existe uma ordem de acontecimentos em que a soma passa de $L$. Se toda reserva passa por uma operação indivisível no dono, que só aceita $p$ quando $S + p \le L$, sendo $S$ a soma já aceita, a soma nunca passa de $L$.
:::

::: demonstracao
*Primeira parte.* Tome dois bancos e parcelas $p_1, p_2 \le L$ com $p_1 + p_2 > L$. Ordem: o primeiro lê margem $L$; o segundo lê margem $L$; o primeiro aceita, porque $p_1 \le L$; o segundo aceita, porque $p_2 \le L$. A soma é $p_1 + p_2 > L$. Nenhum dos dois errou com o que sabia.

*Segunda parte.* Por indução no número de operações aceitas. No começo, $S = 0 \le L$. Se $S \le L$ e chega $p$, ou a operação recusa, e $S$ não muda, ou aceita, e o novo valor é $S + p \le L$. Como as operações são indivisíveis, acontecem uma depois da outra, e a condição vale sempre.
:::

A consequência organiza a tela. A margem que o aplicativo mostra é uma **estimativa com hora**. A que vale é a que a averbação encontrar. Escreva "margem consultada às 14h02" e trate a recusa por falta de margem, no fim, como coisa normal, com uma mensagem que não culpe a pessoa.

A reserva interna continua útil. Ela evita que o próprio banco dispute com ele mesmo e poupa chamadas. Ela só não é prova.

## O silêncio do registro tem uma pergunta certa
O banco mandou averbar e a resposta não veio. O exemplo compara dois comportamentos. O `Registro` é uma imitação pequena, feita para a aula, e não o sistema da Dataprev.

```python rodar
class Registro:
    """Imita o sistema que averba. Aceita número único."""

    def __init__(self, livre):
        self.livre, self.contratos = livre, {}

    def averbar(self, numero, parcela):
        if numero in self.contratos:
            return "já existe"
        if parcela > self.livre:
            return "sem margem"
        self.livre -= parcela
        self.contratos[numero] = parcela
        return "averbado"


def pedir(registro, numero, perde_resposta):
    resposta = registro.averbar(numero, 180)
    return None if perde_resposta else resposta


for nome, numeros in [("número novo", ["A-1", "A-2"]), ("mesmo número", ["A-1", "A-1"])]:
    registro = Registro(livre=500)
    primeira = pedir(registro, numeros[0], perde_resposta=True)
    segunda = pedir(registro, numeros[1], perde_resposta=False)
    print(
        f"{nome}: {primeira}, depois {segunda!r};",
        f"contratos {len(registro.contratos)},",
        f"margem livre {registro.livre}",
    )
```

Com número novo a cada tentativa, a pessoa ficou com dois contratos e a margem comida em dobro. Com o mesmo número, a segunda tentativa descobriu que a primeira tinha dado certo.

A norma ajuda sem querer. O número do contrato deve ser **único e específico** para cada contratação, refinanciamento ou portabilidade [@in138, art. 18, II]. Quem gera esse número antes da primeira tentativa e o guarda ganhou uma chave de idempotência que o outro lado já reconhece. Se o seu sistema gera o número dentro do código que envia, cada nova tentativa é um contrato novo com cara de repetição.

Por isso a situação `averbando` tem o prazo "consultar pelo número". Ela não volta para "pedido" nem vai para "recusado". **Não saber é uma situação, com tela, prazo e responsável.**

## Averbar ou depositar primeiro? As duas ordens têm um buraco
Registrar o desconto e entregar o dinheiro acontecem em dois sistemas que não dividem transação. Se o processo parar no meio, uma coisa foi feita e a outra não.

```python rodar
def quem_perde(feitos):
    desconto = "averbar" in feitos
    dinheiro = "depositar" in feitos
    if desconto and not dinheiro:
        return "a pessoa: desconto marcado, sem o dinheiro"
    if dinheiro and not desconto:
        return "os dois: dinheiro na conta, sem desconto"
    return "ninguém"


for ordem in [["averbar", "depositar"], ["depositar", "averbar"]]:
    print(" -> ".join(ordem))
    for parada in range(3):
        feitos = ordem[:parada]
        print(f"  parou após {parada}:", quem_perde(feitos))
```

::: teorema Nenhuma ordem elimina o meio
Se dois efeitos acontecem em sistemas sem transação comum e o processo pode parar entre eles, toda ordem tem um instante em que só um dos dois existe.
:::

::: demonstracao
Em qualquer ordem, há um primeiro efeito e um segundo. Uma parada depois do primeiro e antes do segundo deixa só o primeiro. Para que isso não pudesse ocorrer, os dois teriam de se tornar visíveis em um único passo, o que é a transação comum que a hipótese nega.
:::

Se o buraco é inevitável, a escolha é **de quem é o dano, e por quanto tempo**. Aqui entra um fato do calendário. O desconto não sai no segundo seguinte. Ele sai na folha do mês seguinte. Então:

- **Averbar antes de depositar** deixa, por algumas horas ou dias, a margem ocupada e nenhum dinheiro. Se a falha for resolvida antes da folha, a pessoa não perde um centavo.
- **Depositar antes de averbar** deixa dinheiro na conta de alguém. Se a averbação for recusada, a pessoa tem uma dívida em condições que não combinou. Se ela nem pediu, recebeu um empréstimo empurrado, que é uma das fraudes conhecidas.

O caso escolhe a primeira ordem, com três travas. Depósito em até um dia útil. Alarme em qualquer averbado sem depósito. E exclusão automática do contrato antes do fechamento da folha, se o depósito não sair. A norma também aperta esse ponto: o banco deve enviar os dados do depósito em até sete dias úteis, e a falta de documento ou informação interrompe os descontos [@in213, art. 23-A e 34].

```svg alt="Duas linhas do tempo. Na primeira, averbar e depois depositar: o intervalo de risco termina antes da folha do mês, e a pessoa não perde nada. Na segunda, depositar e depois averbar: se a averbação é recusada, a pessoa fica com uma dívida que não combinou" legenda="O trecho listrado é o tempo em que só metade aconteceu. Na linha de cima, ele tem uma data para acabar: a folha do mês seguinte."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M330 34V246" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="330" y="24" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">folha</text><path d="M14 76H386" stroke="#94a3b8" stroke-width="2"/><rect x="90" y="66" width="170" height="20" fill="#34d399" opacity=".35"/><path d="M98 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M116 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M134 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M152 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M170 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M188 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M206 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M224 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M242 86l12 -20" stroke="#34d399" stroke-width="3"/><rect x="14" y="58" width="84" height="36" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2.5"/><text x="56.0" y="82" font-size="15" text-anchor="middle" fill="#e6edf3">averba</text><rect x="222" y="58" width="84" height="36" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="264.0" y="82" font-size="15" text-anchor="middle" fill="#e6edf3">deposita</text><text x="200" y="120" font-size="15" text-anchor="middle" fill="#34d399">acaba antes da folha</text><path d="M14 182H386" stroke="#94a3b8" stroke-width="2"/><rect x="90" y="172" width="290" height="20" fill="#fb8b8b" opacity=".35"/><path d="M98 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M116 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M134 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M152 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M170 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M188 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M206 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M224 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M242 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M260 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M278 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M296 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M314 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M332 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M350 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><rect x="14" y="164" width="84" height="36" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2.5"/><text x="56.0" y="188" font-size="15" text-anchor="middle" fill="#e6edf3">deposita</text><rect x="222" y="164" width="84" height="36" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="264.0" y="188" font-size="15" text-anchor="middle" fill="#e6edf3">averba</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#fb8b8b">recusada: dívida sem acordo</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3.6s" repeatCount="indefinite" path="M98 76H222"/></circle></svg>
```

Volte à sua resposta da parte "Preveja". No minuto da falha, quem está pior é o banco, com um contrato pela metade. Daqui a um mês, se ninguém notar, é a pessoa. **A gravidade de uma falha tem relógio.** Ordene os alarmes pela data em que alguém começa a perder dinheiro, e não pela data em que o erro apareceu.

## A tradução guarda diferenças que custam dinheiro
O registro do INSS tem vocabulário próprio, e duas palavras dele parecem iguais. **Suspender** um contrato interrompe os descontos por um tempo e **não libera a margem**. **Excluir** interrompe de vez e **libera** [@in138, art. 4º, XIII e XIV]. Se o seu módulo tem um campo `ativo: não` para os dois casos, ele perdeu a diferença, e com ela a resposta a "posso contratar outro?".

A camada de tradução do Alameda existe para essa tabela.

| O registro diz | O módulo entende | A pessoa lê |
|---|---|---|
| Averbação aceita | `averbado` | "Contrato registrado. O dinheiro deve chegar até amanhã." |
| Sem margem | `recusado`, motivo margem | "Outro contrato usou parte da sua margem. Nada foi contratado." |
| Benefício bloqueado | `recusado`, motivo bloqueio | "Seu benefício está bloqueado para empréstimo. Isso é uma proteção." |
| Suspenso | `pausado`, margem ocupada | "Os descontos pararam por enquanto. A dívida continua." |
| Excluído | `desfeito` ou `encerrado` | "Os descontos terminaram." |
| Código desconhecido | `averbando`, com alarme | "Estamos conferindo com o INSS." |

A terceira linha merece cuidado. Bloqueio não é erro. O benefício nasce bloqueado e volta a ficar bloqueado depois de cada contrato [@lei15327, art. 6º]. Uma tela que trate isso como obstáculo, com um atalho "desbloquear agora", trabalha contra a regra.

A última linha evita o defeito mais perigoso das traduções. Um código novo aparece, o programa não o conhece e cai no ramo "deu errado, tente de novo". Se o código novo queria dizer "aceito, com ressalva", nasce um contrato repetido. **O que a tradução não conhece vira dúvida, e não erro.**

A mesma camada separa o módulo do sistema central do banco, que tem outros códigos. São duas traduções, com um só modelo no meio. O erro comum é usar os nomes do sistema central como se fossem o modelo.

## O que a biometria consegue provar
A norma exige que a pessoa autorize no Meu INSS, com prova de que há alguém vivo diante da câmera e comparação com os registros oficiais [@in138, art. 5º, IX]. É uma barreira forte. Quanto ela barra?

Os números do programa são inventados. Suponha um milhão de pedidos. O sistema recusa por engano 2% das pessoas certas e aceita 1 em cada 1.000 impostores. E, em um de cada cinco golpes, o criminoso convence a **própria vítima** a olhar para a câmera.

```python rodar
pedidos = 1_000_000
rejeita_pessoa = 0.02
aceita_impostor = 0.001
vitima_guiada = 0.20
for fraude in [0.001, 0.01]:
    golpes = pedidos * fraude
    guiados = golpes * vitima_guiada
    passam = (golpes - guiados) * aceita_impostor
    barrados = (pedidos - golpes) * rejeita_pessoa
    print(
        f"golpes {golpes:6,.0f}: impostor passa {passam:2.0f},",
        f"vítima guiada passa {guiados:5,.0f},",
        f"pessoas certas barradas {barrados:6,.0f}",
    )
```

Leia as três colunas. O impostor quase some. A vítima guiada passa inteira, porque o rosto é o dela. E quase 20 mil pessoas certas são barradas.

A primeira coluna explica por que a biometria vale a pena. A segunda, por que ela não encerra o assunto: **quando o golpe usa a vítima, o fator que falta não é identidade, é vontade livre e informada**. Contra isso funcionam outras coisas. Tempo entre a proposta e o contrato. Texto que diga em uma frase o que vai acontecer. A pergunta "alguém está pedindo para você fazer isto agora?". E um canal para desfazer.

A terceira coluna é a que os projetos esquecem. Os erros não caem por igual. O instituto de padrões dos Estados Unidos avaliou algoritmos de reconhecimento facial em 2019 e encontrou mais **falsas aceitações** entre pessoas idosas e crianças, com efeito maior nos mais velhos [@nist2019, p. 2 e 8]. Em fotos de baixa qualidade, as falsas recusas também cresciam em alguns grupos, mais nos mais velhos [@nist2019, p. 3]. O relatório é antigo para essa tecnologia, e os algoritmos variam muito. Ele não mediu o sistema brasileiro. Serve para fazer a pergunta certa ao fornecedor: qual é o seu erro **por faixa de idade**, no aparelho que o nosso público usa?

A norma já prevê parte da saída. Quem não tem biometria nas bases do governo pode autorizar com a conta gov.br e os dados bancários [@in213, art. 5º, § 21]. Todo caminho alternativo também é uma porta para o golpe. Desenhe-o com o mesmo cuidado do principal, e meça quantas pessoas passam por ele.

## A prova precisa durar mais do que o sistema
Um contrato de 108 meses, com documentos guardados por cinco anos depois do fim [@in138, art. 5º, VI, e art. 34, IV], pede prova legível por até **14 anos**. Pense no que existia há 14 anos no seu trabalho. O formato do arquivo, a biblioteca que confere a assinatura, a pessoa que sabia ler o código de retorno: quase tudo mudou.

Guardar "autorizado: sim" não prova nada a quem não acredita no banco. Um pacote de prova útil responde a cinco perguntas sem depender do programa que o criou:

1. **O que foi mostrado?** O texto e os números exatos da proposta, e não o modelo que os gerava.
2. **Quem autorizou, e como?** O identificador da autorização, o fator usado e a hora, sem o rosto.
3. **Por qual caminho?** O canal, o parceiro e o agente.
4. **Com qual regra?** A versão do teto, da taxa e da política.
5. **O que aconteceu depois?** Averbação, depósito com conta e valor, avisos enviados.

Grave o pacote uma vez e nunca o altere. Uma correção é um registro novo, que aponta para o antigo. Um resumo criptográfico do conteúdo, guardado em outro lugar, mostra se alguém mexeu. A chave que protege tudo isso também precisa durar, e a troca dela está em [aula:cripto].

Ensaie a leitura. Uma vez por ano, sorteie dez contratos antigos e peça a alguém de fora da equipe para responder às cinco perguntas. Se a pessoa precisar chamar você, a prova ainda mora na sua cabeça.

## Quando os padrões brigam entre si
Cada aula ensina um padrão funcionando sozinho. Nesta jornada eles se encontram, e alguns encontros têm resultado ruim. Procure estes quatro na sua revisão.

**Chave única e regra com vigência.** Um pedido entrou em 31 de agosto e a resposta se perdeu. A nova tentativa chega em 1º de setembro. A chave existe, então o módulo devolve a resposta guardada, calculada com o teto antigo. Está certo ou errado? Depende do que ficou guardado. Se foi um **contrato**, está certo: ele nasceu na regra anterior. Se foi só uma **simulação**, a resposta venceu. Decida por tipo de operação, e guarde com a resposta a versão da regra usada.

**Disjuntor e prazo da pessoa.** O disjuntor protege o banco, e o relógio dele é de segundos. O prazo da proposta é da pessoa, e é de dias. Se o disjuntor abre bem na hora de averbar uma proposta autorizada no quinto dia, o programa não pode deixar o prazo vencer por culpa dele. O relógio da pessoa para quando ela fez a parte dela.

**Outbox e desistência.** O aviso "seu empréstimo foi contratado" está na fila. A pessoa desiste. O aviso sai depois e chega a alguém que acabou de desistir. Não está errado como história, e assusta como mensagem. Duas saídas: o aviso leva a data do fato no texto, ou quem envia confere a situação na hora. A ordem entre mensagens do mesmo contrato é assunto de [aula:outbox].

**Limite na entrada e repetição.** O gateway recusa o parceiro que passou do limite. O parceiro tenta de novo, com outra chave, porque o código dele trata recusa como falha. Agora há pedidos novos onde havia um. A resposta de recusa precisa dizer duas coisas: que nada foi feito e quando tentar. Sem isso, a proteção fabrica o problema que deveria conter.

| Encontro | Pergunta de revisão |
|---|---|
| Chave e vigência | A resposta guardada diz com qual regra foi feita? |
| Disjuntor e prazo | O relógio da pessoa para quando a espera é nossa? |
| Outbox e desistência | O aviso ainda é verdade quando chega? |
| Limite e repetição | A recusa diz que nada aconteceu? |

A regra por trás das quatro é uma só. Cada padrão tem um **relógio** e uma **memória**. Quando dois deles se encontram, confira qual relógio manda e qual memória está velha.

## Três listas precisam contar a mesma história
O contrato mora no banco, o desconto mora no INSS e o depósito mora no sistema de pagamentos. Nenhum padrão anterior garante que os três concordem **hoje**. Só comparar garante, e comparar é a segunda metade do que faltou em abril: saber se o desconto corresponde ao combinado.

A Dataprev manda aos bancos, todo mês, um arquivo com as parcelas descontadas, não descontadas e devolvidas [@in138, art. 20]. O programa cruza as três listas, com dados inventados.

```sql rodar
create table contratos (numero text, parcela integer);
insert into contratos values
  ('A-1', 180), ('A-2', 300), ('A-3', 150), ('A-4', 220);
create table depositos (numero text, valor integer);
insert into depositos values
  ('A-1', 8000), ('A-3', 6000), ('A-4', 9000);
create table descontos (numero text, valor integer);
insert into descontos values
  ('A-1', 180), ('A-2', 300), ('A-4', 260), ('Z-9', 90);
select coalesce(c.numero, d.numero) as numero,
  case
    when c.numero is null then 'desconto sem contrato'
    when d.numero is null then 'contrato sem desconto'
    when p.numero is null then 'desconto sem depósito'
    when d.valor <> c.parcela then 'desconto diferente'
    else 'certo' end as situacao,
  coalesce(d.valor, 0) as descontado,
  coalesce(c.parcela, 0) as combinado
from contratos c
full join descontos d on d.numero = c.numero
left join depositos p on p.numero = c.numero
order by numero;
```

Cinco contratos, quatro histórias diferentes e um certo. Ordene pelo dano:

- `Z-9` é um desconto sem contrato. Alguém está pagando por algo que o banco não reconhece. Primeira ligação do dia.
- `A-2` está sendo descontado e não há depósito. É o buraco da ordem, visto um mês depois.
- `A-4` desconta R\$ 260 e o combinado era 220. Quarenta reais que a pessoa talvez não perceba. O sistema tem de perceber por ela. Quem é cobrado a mais tem direito a receber em dobro o que pagou em excesso, salvo engano justificável [@cdc, art. 42]. Quanto mais meses o erro durar, mais difícil será chamá-lo de engano.
- `A-3` tem contrato e dinheiro, sem desconto. O prejuízo é do banco, e pode esperar a tarde. Antes de cobrar a pessoa, a norma manda esclarecer com a Dataprev o motivo da falta [@in138, art. 35, IV].

Uma conciliação que só mostra a diferença **total** diria que o banco descontou R\$ 830 para R\$ 850 combinados, quase nada. Os erros se cancelam na soma e não se cancelam na vida de ninguém. Compare contrato por contrato. Como fazer disso um hábito diário está em [aula:reconciliar].

## Por dentro do módulo, para poder sair um dia
A decisão escolheu um módulo só. Isso não quer dizer um bloco só. Quatro partes, com portas entre elas:

1. **Regras**: a tabela com vigência. Responde "qual o teto nesta data?". Não conhece pessoas.
2. **Jornada**: o mapa de situações e os prazos. É a única que muda a situação de um contrato.
3. **Fronteiras**: birô, registro do INSS, sistema central e pagamentos. Uma tradução para cada.
4. **Prova**: contratos, autorizações, versões da política e motivos. Só acrescenta.

Três regras seguram essa divisão, e um teste automático pode cobrar cada uma, como em [aula:fitness]. Nenhum canal calcula margem. Só a jornada escreve a situação. Nenhuma fronteira devolve código do sistema de fora.

Se um dia o módulo precisar se partir, a primeira candidata é a de **fronteiras**. Ela muda por motivo alheio, sofre com a lentidão dos outros e não guarda a verdade de ninguém. A última é a jornada, porque ali moram a reserva e a situação, que precisam mudar juntas. Cortar por ali criaria, dentro de casa, o mesmo buraco que a averbação já nos obriga a ter do lado de fora.

## Desistir é uma operação de primeira classe
Quem contratou fora do estabelecimento pode desistir em até sete dias do recebimento do crédito, devolvendo o valor recebido, corrigido. O contrato precisa dizer isso, sob pena de nulidade [@in138, art. 9º]. O banco tem até cinco dias úteis para mandar excluir o contrato [@in138, art. 34, VI].

Em termos de saga, é uma compensação que a **lei** escreveu. As consequências para o desenho:

- **Ela precisa existir no primeiro dia.** Um módulo que sabe contratar e não sabe desfazer está incompleto, por mais que a meta seja vender.
- **O caminho de volta tem o mesmo número de passos do de ida.** Se contratar leva quatro toques e desistir exige ligar em horário comercial, o desenho está dizendo algo sobre a empresa.
- **Ela pode chegar em qualquer situação.** Inclusive antes do depósito, e inclusive duas vezes.
- **O desconto pode já ter saído.** A exclusão corre contra o calendário da folha. Se perder, há uma parcela a devolver, e o sistema deve abrir essa devolução sozinho, sem esperar reclamação.
- **Voltar não é apagar.** O contrato desfeito continua existindo, com data e motivo. É a prova de que o direito foi respeitado.

Fraude é outra porta, com outra regra. A irregularidade constatada manda excluir **na mesma data** [@in138, art. 34, VI], e a lei de janeiro obriga a devolver o valor integral e atualizado em até 30 dias [@lei15327, art. 3º]. Não junte as duas em um botão chamado "cancelar". Quem desiste devolve o dinheiro. Quem foi enganado talvez nunca o tenha visto.

## Trocar de banco: uma jornada em que o concorrente é parceiro
Portabilidade é levar a dívida para outro banco, a pedido de quem deve. É o momento em que dois concorrentes precisam cooperar, com prazo do regulador.

| Passo | Quem | Prazo |
|---|---|---|
| Pedido formal da pessoa ao banco novo | Pessoa | Quando quiser |
| Autorização no Meu INSS, com termo próprio | Pessoa | O banco novo confirma em até 20 dias [@in213, art. 5º, § 20] |
| Banco antigo informa o saldo e pede os recursos | Banco antigo | 5 dias úteis; 3 se for pelo Open Finance [@cmn5057, art. 8º] |
| Transferência do dinheiro | Banco novo | No dia em que recebe a informação [@cmn5057, art. 9º] |
| Confirmação e documento de quitação | Banco antigo | 2 dias úteis, e mais 2 [@cmn5057, art. 10 e 11] |

Três limites da mesma resolução viram testes. O valor e o prazo no banco novo não podem passar do saldo e do prazo que faltavam. Se a parcela subir, é preciso concordância formal e específica. E os custos da troca não podem ser repassados à pessoa [@cmn5057, art. 6º e 15].

O desenho tem uma armadilha. Durante a troca, existem dois contratos e uma margem. Se o banco novo averbar antes de o antigo excluir, a margem não comporta os dois. Se o antigo excluir antes, há um intervalo em que **outro** banco pode ocupar a margem livre. É o teorema do meio, de novo. A saída é o registro tratar a troca como uma operação própria, e não como uma exclusão seguida de uma inclusão. Pergunte isso à documentação técnica antes de desenhar a sua parte.

Vale a pena para as pessoas? Bonomo e colegas compararam cidades com mais de um banco e cidades com no máximo um, antes e depois da reforma que facilitou a troca. Os juros do consignado caíram cerca de 1 ponto percentual a mais nas primeiras; os do empréstimo pessoal, cerca de 11 [@bonomo2025, p. 7]. A troca funciona melhor onde há para quem trocar.

## Que dado passa por onde
A jornada toca dado pessoal em todos os passos e dado **sensível** em um deles: a biometria [@lgpd, art. 5º, II]. O desenho mais seguro é o que não recebe o que não precisa.

| Dado | Quem precisa | O que o Alameda guarda |
|---|---|---|
| Rosto | O aplicativo do governo | Nada. Guarda o resultado, a hora e o identificador da autorização |
| Valor do benefício e margem | O módulo, para calcular | O valor usado na decisão, com data |
| Histórico no birô | A política de crédito | A nota e os motivos, e não o relatório inteiro |
| Documentos do contrato | Prova | Por cinco anos após o fim do contrato [@in138, art. 34, IV] |
| Telefone | Avisar sobre este contrato | Separado de qualquer lista de venda |

A última linha tem peso próprio. A norma proíbe coletar, ceder e vender informação dos beneficiários [@in138, art. 35, VII]. Fernando Caetano, em dissertação na UFU, liga o compartilhamento de dados de aposentados com empresas de crédito à exposição a práticas abusivas e ao superendividamento [@caetano2023, resumo]. O telefone que vaza deste módulo é a matéria-prima do golpe seguinte.

E há a decisão automática. Quem tem o pedido recusado só por um programa pode pedir revisão e deve receber informação clara sobre os critérios [@lgpd, art. 20]. Isso obriga a guardar, junto da decisão, **a versão da política e os motivos**. "Recusado pela política 14, por comprometimento de renda acima do limite interno" pode ser explicado três meses depois. "Recusado, nota 412" não pode. O tema continua em [aula:lgpd].

# quebre
## Abril de 2026: quando o país parou para conferir a autorização
Em 29 de abril de 2026, o Tribunal de Contas da União mandou suspender os novos consignados do INSS. A lista de problemas noticiada parece um teste de aceitação que ninguém tinha rodado: contratos sem autorização, empréstimos em nome de pessoas falecidas, falhas na validação biométrica, dinheiro desviado, documentos ausentes [@agenciabrasil2026]. Em 8 de maio, depois de recurso do governo, o relator liberou o empréstimo pessoal e manteve os cartões suspensos.

O presidente do tribunal resumiu a falha em duas capacidades que faltavam: garantir que o segurado **de fato contratou** e que o valor descontado **corresponde ao contratado** [@tcu2026]. Leia de novo como arquiteto. A primeira é prova de vontade. A segunda é conciliação entre dois sistemas. Nenhuma das duas é um recurso raro.

Na reunião daquele dia, governo e Dataprev disseram que seis das oito medidas estavam prontas ou quase. As duas pendentes dependiam de **troca de dados com os bancos**: comprovar que o dinheiro caiu na conta certa e que não houve cobrança de produto fora do contrato [@tcu2026]. O elo fraco estava entre as organizações. É onde ele costuma estar, porque cada uma testa a sua metade.

A norma de agosto passou a exigir os dados estruturados do depósito [@in213, art. 34]. Em poucos meses, uma pergunta de auditoria virou campo obrigatório de API.

::: limite O que não sabemos deste caso
Lemos a notícia do tribunal, a da agência pública e uma apresentação ao Senado, e não o acórdão. O processo continua, com inspeção em planejamento [@tcu2026senado, p. 6]. Não há, no que lemos, uma estimativa de quantos contratos eram fraudulentos. O que existe é a constatação de que o sistema não conseguia dizer.
:::

A última frase vale guardar. **Um sistema que não consegue contar as próprias fraudes não tem poucas fraudes.** Tem um número desconhecido.

## Duas páginas oficiais e duas respostas
Este caso é nosso, encontrado ao preparar a aula. A lei atualizada diz 45% [@lei10820, art. 6º, § 5º]. A página do INSS que explica o assunto ao público, atualizada em 28/10/2026, dizia **40%**, com a redução a partir de 2027. É o texto da medida provisória, que tinha perdido a validade dois meses antes [@inssorienta; @ato89]. A mesma página atribui ao banco de **origem** o prazo de 20 dias da portabilidade. A norma o dá ao banco **proponente** [@in213, art. 5º, § 20].

Não é motivo para zombar de ninguém. Manter dezenas de páginas em dia com uma regra que muda cinco vezes no ano é difícil, e o seu sistema de ajuda vai sofrer do mesmo mal. É motivo para três práticas:

1. A tabela de regras aponta para a **norma**, e não para a página de ajuda.
2. Quando duas fontes oficiais divergem, alguém com nome decide, por escrito, e registra as duas.
3. Até a decisão, usa-se o valor que protege a pessoa. Oferecer 35% onde caberiam 40% faz perder uma venda. O contrário faz descontar acima da lei.

## O pedido que atravessou a virada da regra
Volte a 28 de agosto de 2026. Uma pessoa com benefício de R\$ 2.000 recebe a proposta de uma parcela de R\$ 780. Cabe no teto de 800. Ela tem cinco dias para pensar e autoriza em 1º de setembro. O teto voltou a 700 naquele dia.

O que vale? A norma verifica o limite **no momento da averbação** [@in138, art. 5º, V], e a averbação é de setembro. Pela nossa leitura, a proposta não cabe mais. A pessoa fez tudo certo e recebe um não.

Um sistema que não previu isso tem dois finais ruins. Averba acima do limite, se o teto foi calculado na proposta e nunca mais. Ou mostra "erro 37", se a recusa vier de fora. O desenho melhor tem três partes. A proposta guarda a data e o teto usados. A jornada recalcula antes de averbar. E a mensagem explica: "A regra mudou enquanto você avaliava. Podemos refazer a proposta com parcela de até R\$ 700. Nada foi contratado."

Toda norma com data de fim conhecida produz esse grupo de pedidos **em voo**. Dá para contá-los na véspera. Uma semana antes de 31 de agosto, uma consulta diria quantas propostas passariam da virada com parcela acima de 700, e a equipe poderia avisar cada pessoa antes que ela perdesse tempo. É o mesmo cuidado de [aula:expandir], com uma lei no lugar do esquema do banco.

## O golpe que usa um contrato de verdade
O refinanciamento é um contrato novo que paga o antigo. Se o antigo era falso, o novo nasce com assinatura legítima, documentos corretos e margem reservada direito. Todos os controles passam. A norma viu isso: refinanciar um contrato falsificado **contamina** o novo [@in138, art. 34, § 5º].

O que isso pede do modelo de dados é modesto e quase sempre falta: cada contrato guarda **de qual contrato ele veio**. Com essa ligação, marcar um como fraude leva aos filhos dele em uma consulta. Sem ela, a pessoa ganha a disputa do primeiro contrato e continua pagando o segundo.

## Por que os cartões ficaram fora do barco
A decisão do Alameda diz que não vende cartão consignado. A suspensão do TCU já seria motivo. Há outro, de desenho.

A Controladoria-Geral da União entrevistou pessoas com cartão consignado. Segundo a notícia, 36% não reconheciam a contratação, 36% diziam não ter recebido o valor do saque e 78% não recebiam as faturas [@agenciabrasil2026]. A notícia não informa quantas pessoas foram ouvidas nem como foram escolhidas, então não dá para levar o percentual ao país inteiro. O padrão das respostas, porém, descreve um defeito que se reconhece: a pessoa assinou uma coisa e recebeu outra.

O cartão reserva uma parte da margem **mesmo sem compra**, e a dívida gira em uma fatura. O empréstimo tem valor, parcela e fim. Um cabe em uma frase, e o outro precisa de um parágrafo. Quando um produto não cabe na tela que o explica, a dificuldade é dele, e não de quem lê. Recusar um produto também é arquitetura, e a recusa vai para o registro da decisão, com a condição que a faria mudar.

## O parceiro vende, e o banco responde
O Alameda quer vender por parceiros. A regra do Conselho Monetário Nacional é clara: o correspondente atua sob as diretrizes do banco, e o banco assume **inteira responsabilidade** pelo atendimento [@cmn4935, art. 3º]. A do INSS diz que os bancos respondem solidariamente pelos atos deles [@in138, art. 34, § 4º].

O gateway limita a quantidade. Quem limita o **comportamento** é outra coisa. Um parceiro pago por contrato fechado tem motivo para insistir, para empurrar prazo longo e para chamar de "atualização cadastral" o que é um empréstimo. O contrato de comissão é parte da arquitetura.

Alguns controles que cabem no módulo:

- guardar em cada proposta o parceiro **e a pessoa** que atendeu. A norma já pede o CNPJ e o CPF do agente na averbação [@in138, art. 18, III];
- olhar, por parceiro, a taxa de desistência, de contestação e de contratos sem depósito. Um parceiro com muitas vendas e muitas desistências é um alarme, e não um campeão;
- pagar a comissão depois do prazo de desistência;
- nunca aceitar a chamada que diz "a pessoa autorizou" sem a autorização feita **por ela**, no canal dela.

É proibido assediar ou pressionar para contratar crédito, e o Código cita de forma expressa a pessoa idosa, a analfabeta e a doente [@cdc, art. 54-C, IV]. Antes de 180 dias da concessão do benefício, também é vedado fazer oferta ativa. A exceção que a norma abre é para o primeiro banco que paga o benefício [@in138, art. 35, II e § 2º].

## "Pagar depois do prazo de desistência", visto do balcão
O terceiro controle da lista acima cabe em uma linha. Antes de ler o que ele faz do outro lado, responda por escrito.

::: exercicio Quem paga pelo seu controle?
O banco vai pagar a comissão só depois que o prazo de desistência passar. Escolha um parceiro pequeno e honesto. Escreva: o que muda no mês dele, o que ele passará a temer, e uma mudança no plano que você aceitaria sem perder a proteção de quem contrata.
:::
::: solucao
A cena a seguir traz uma resposta possível.

**Correção, de 0 a 5.** Faz a conta do dinheiro que fica parado, com valores e dias (2). Diz o que o parceiro perde quando alguém desiste, e o que isso o convida a fazer (1). Mantém o prazo da pessoa intacto (1). A mudança proposta tem custo para o banco, e a resposta o declara (1). Quem escreve "o parceiro honesto não tem com que se preocupar" não fez a conta.
:::

A cena é composta e fictícia, e todos os valores são inventados. Dalva tem uma papelaria e atende como correspondente do Alameda. Fecha 40 contratos por mês, com comissão de R\$ 90. São R\$ 3.600, e o aluguel sai daí.

Yara desenha o módulo e quer a comissão paga nove dias depois de o dinheiro cair: sete para a pessoa desistir, dois para conferir. Nestor, que cuida dos parceiros, avisa que Dalva ligou. "Ela perguntou se está sendo punida pelo que os outros fazem."

Yara faz a conta que faltava. Nove dias de comissão são R\$ 1.080 parados. Não é dinheiro perdido. É dinheiro que chega mais tarde uma vez, no mês em que a regra muda, e o aluguel não muda de data. Há uma perda de verdade, e menor: dois contratos desfeitos por mês, R\$ 180.

Cada um olha para um risco real. Yara pensa na pessoa que assinou sem querer. Nestor sabe que uma rede de 60 parceiros parecidos com Dalva levou dois anos para se formar. Dalva não empurra crédito a ninguém, e ouve de um sistema que podia empurrar.

### O botão que custa R\$ 90 a quem o aperta
Faltava o ponto mais delicado, e quem o levantou foi Dalva. O plano dizia que a pessoa poderia desistir "no aplicativo ou no parceiro". "Então ela volta aqui, eu desfaço, e perco os noventa. Eu vou fazer. Agora, pense em quem está com a conta de luz atrasada."

Santosh Anagol, Shawn Cole e Shayak Sarkar fizeram experimentos de campo com agentes de seguro de vida na Índia. Na grande maioria das vezes, a recomendação foi um produto inadequado que pagava comissão alta. E, quando uma regra obrigou a revelar a comissão de um produto, os agentes passaram a recomendar **outros**, com comissão alta e sem essa obrigação [@anagol2017]. Lemos o resumo. É outro país e outro produto, e parte do mau conselho vinha de os próprios agentes conhecerem pouco o que vendiam. Serve de aviso contra duas ilusões: a de que o problema são as pessoas ruins, e a de que um controle encerra o assunto.

Adiar o pagamento também não é uma cura garantida. Florian Hoffmann, Roman Inderst e Marcus Opp modelaram regras que obrigam a adiar a remuneração de quem assume riscos em bancos. O adiamento moderado pode ajudar, conforme as alternativas da pessoa e o ritmo com que a informação aparece. O adiamento rigoroso sai pela culatra [@hoffmann2022]. É teoria, lida no resumo, sobre gestores de banco, e não sobre uma papelaria. O que ela tira da mesa é a frase "quanto mais tarde pagar, mais seguro".

### O que ficou decidido
1. A comissão sai nove dias depois do depósito, para todos os parceiros, com o motivo escrito.
2. No mês da mudança, cada parceiro pode pedir o adiantamento dos nove dias, descontado em seis parcelas. Para Dalva, R\$ 1.080 em seis vezes de R\$ 180.
3. **Desistir não passa por quem perde com a desistência.** A pessoa desfaz no aplicativo ou por telefone, direto com o banco. O parceiro mostra o caminho e recebe R\$ 15 pelo atendimento, com qualquer resultado.
4. Parceiro com desistência acima do dobro da média recebe uma visita antes de um bloqueio.

O banco paga por isso. Se os 60 parceiros pedirem o adiantamento, são R\$ 64.800, e quem fechar as portas leva a sua parte. Os R\$ 15 também podem ser fraudados, com atendimentos inventados. E Dalva continua com R\$ 180 a menos por mês, em média, por contratos que ela não tinha como adivinhar que seriam desfeitos. Yara disse isso a ela, em vez de prometer que ninguém perderia. Pode haver norma sobre o valor e o momento dessa comissão: o jurídico confere antes de publicar.

**Um degrau acima.** Quem é principal desenha a comissão junto com a tela, porque as duas dizem às pessoas o que fazer. A diretoria do Alameda tem uma frase própria para reler. Foi ela que pediu a Nestor "40% mais contratos no ano" e a Yara "metade das reclamações", em reuniões separadas. As duas metas se encontraram no balcão de Dalva, e ninguém da diretoria estava lá para escolher entre elas.

## Atrito bom e atrito ruim
Times de produto aprendem a tirar passos. Nesta jornada, alguns passos são a proteção.

| Atrito | Protege quem | Decisão |
|---|---|---|
| Cinco dias para avaliar a proposta | A pessoa pressionada | Manter e explicar por quê |
| Mostrar o total pago ao lado da parcela | Quem compara | Manter, com destaque |
| Segunda câmera porque a primeira falhou | Ninguém, se for repetida cinco vezes | Limitar a duas e oferecer outro caminho |
| Ligar para desistir | A meta de vendas | Tirar |
| Senha que expira no meio da leitura | Ninguém | Dar mais tempo |

O teste é uma pergunta: **se tirarmos este passo, quem perde?** Se a resposta é "o golpista", o passo fica. Se é "a pessoa certa, com pressa ou com a vista cansada", ele sai ou muda.

Para quem recebe o BPC, a própria lei criou atrito: a proposta e o contrato precisam de um intervalo de cinco dias úteis [@lei10820, art. 6º, § 9º].

## Quem fica do lado de fora
Uma jornada segura pode deixar gente sem acesso. O Congresso tinha aprovado terminais de biometria nas agências, para quem encontra barreira tecnológica. O trecho foi vetado, pelo custo sem estimativa [@lei15327, razões do veto ao § 11]. A barreira continua existindo, e o banco pode reduzi-la do lado dele.

- Letra grande, frase curta e um botão por tela ajudam todo mundo.
- Quem prefere papel recebe papel. Quem não lê precisa ouvir o contrato, com alguém que não ganhe por vender.
- Um filho pode **ajudar a ler**. Ele não pode decidir. Desbloqueio e contratação por procuração são proibidos [@lei15327, art. 6º]. A tela pode perguntar "tem alguém ajudando você?" sem tratar a resposta como suspeita.
- Dificultar o acesso de alguém a operações bancárias **por causa da idade** é crime [@idosa, art. 96]. Um limite de idade escrito no código, "para proteger", pode ser exatamente isso.

Respeito, aqui, tem forma técnica. É tratar a pessoa idosa como quem decide, e desenhar para que ela consiga decidir de verdade.

## Onde reclamar e como bloquear
Se o seu sistema mostra um desconto não reconhecido, ele deve mostrar esta tabela junto. Leitura em 29/12/2026.

| O que fazer | Onde |
|---|---|
| Ver todos os empréstimos do benefício | Extrato de Empréstimo Consignado, no Meu INSS |
| Bloquear novos empréstimos | Meu INSS, com reconhecimento facial [@govbloqueio] |
| Tirar dúvida por telefone | Central 135, de segunda a sábado, das 7h às 22h [@govbloqueio] |
| Contestar um empréstimo que não contratou | Primeiro o banco, pelo SAC ou pela ouvidoria, e também o consumidor.gov.br, onde a empresa tem até 10 dias para responder [@govexclusao; @consumidorgov] |
| Se não resolver | Procon, Defensoria Pública ou Juizado Especial Cível [@inssorienta] |
| Golpe ou ameaça | Boletim de ocorrência na polícia [@inssgolpe] |
| Parar as ligações de oferta | Não Me Perturbe, que reúne bancos de consignado [@naoperturbe] |

O INSS não oferece empréstimo, não liga para vender e não manda motoboy. Ninguém precisa pagar para bloquear ou desbloquear [@inssgolpe; @inssorienta]. Guarde protocolos, mensagens e o comprovante de que o dinheiro caiu ou não caiu. Nunca passe a senha do gov.br nem o código que chega por mensagem, mesmo a quem diz estar ajudando.

A página de notícias do INSS diz que o bloqueio também pode ser pedido pelo 135. A do serviço fala só do Meu INSS. Ligue e pergunte, se o aplicativo for um obstáculo.

## O que este desenho não resolve
Dois meses de trabalho e oito padrões depois, sobram problemas que não são de software.

**Margem livre não é folga no orçamento.** Trinta e cinco por cento de um salário mínimo e trinta e cinco por cento de dez salários são a mesma conta e vidas diferentes. O sistema calcula o permitido. O que é prudente precisa de outra política.

**O golpe muda de lugar.** Cada barreira empurra a fraude para o passo seguinte. O desenho precisa de alguém que olhe os casos toda semana, e não de um controle definitivo.

**Um banco faz a parte dele.** A pessoa pode ter três empréstimos em três bancos corretos e estar afundando.

Não encontramos, nesta busca, estudo que meça o efeito das regras de 2026 sobre fraude ou endividamento. É cedo. Quem afirmar que "a biometria resolveu" ou que "nada mudou" está adivinhando.

# agora
## O registro da decisão, preenchido
A arquitetura do Alameda cabe em uma página. O formato é o de [aula:adr]. Os números são inventados, menos os que citam norma.

| Item | Conteúdo |
|---|---|
| Contexto | Uma equipe de cinco pessoas; app e parceiros; birô instável; margem em um registro externo |
| Decisão | Um módulo `contratação`, com seis situações de caminho, regra em tabela com vigência e número de contrato gerado antes do primeiro envio |
| Ordem dos efeitos | Autorizar, averbar, depositar, avisar |
| Consequência ruim | A pessoa pode ficar até um dia útil com margem ocupada e sem o dinheiro |
| O que protege | Alarme de averbado sem depósito; exclusão antes da folha |
| Recusado | Seis serviços: criaria cinco lugares novos onde o meio pode ficar pela metade |
| Recusado | Depositar antes de averbar: o dano cai na pessoa e não tem data para acabar |
| Recusado | Aprovar sem birô: a avaliação é dever |
| Rever quando | Três equipes; mais de 2% dos pedidos em análise por mais de um dia; qualquer norma nova |

A linha "consequência ruim" é a que dá credibilidade ao resto. Um registro que só lista ganhos não foi pensado até o fim.

## Em que ordem uma equipe de cinco constrói isto
O desenho completo assusta. Ele cabe em fatias, e cada uma pode ir ao ar sozinha se a ordem for boa. O critério é o mesmo da aula: primeiro o que evita dano à pessoa.

1. **Só leitura.** A pessoa vê os contratos, a margem com hora e os canais oficiais. Nada é vendido. A equipe aprende a falar com o registro e a tratar os códigos desconhecidos.
2. **Desfazer.** Desistir, contestar e quitar os contratos que já existem no banco. Parece fora de ordem. Constrói a exclusão, a devolução e a conciliação antes de haver volume.
3. **Contratar no app, para poucos.** Um limite diário baixo, um valor máximo e uma pessoa que confere cada caso no dia seguinte.
4. **Birô instável.** O disjuntor, a espera e a mensagem honesta. Até aqui, com poucos pedidos, a espera era resolvida à mão.
5. **Parceiros.** Um primeiro, com comissão paga após o prazo de desistência. Mais, só depois de um mês de números bons.

A segunda fatia é a que as empresas costumam deixar para "a próxima fase". Fazê-la cedo tem uma vantagem técnica: quem já sabe voltar pode avançar com menos medo. É a ideia de [aula:reversivel] aplicada a dinheiro. Tem também uma vantagem moral, que não precisa de justificativa técnica. As pessoas com contrato em aberto já estão esperando.

## A lista de testes que vem das pessoas
Os testes comuns verificam se o sistema faz o que deve. Estes verificam se ele faz mal a alguém.

1. Mandar averbar, perder a resposta e tentar de novo: há **um** contrato.
2. Averbar e derrubar o depósito: o alarme toca, e o contrato sai antes da folha.
3. Ficar em silêncio por cinco dias: nada foi contratado.
4. Desistir duas vezes, e desistir antes de o dinheiro cair.
5. Contratar em 31/8/2026 e em 1º/9/2026: tetos diferentes, cada um com a sua fonte.
6. Marcar um contrato como fraude: os refinanciamentos dele aparecem.
7. Falhar a biometria duas vezes: surge outro caminho, e não um beco.
8. Pedir a explicação de uma recusa de três meses atrás: a resposta cabe em uma frase que a pessoa entende.
9. Deixar o birô fora por um dia: ninguém foi aprovado sem avaliação, e todos foram avisados.

## As frases da tela fazem parte do desenho
Cada situação do mapa aparece para alguém. Escrever a frase junto com a situação revela defeitos que o diagrama esconde. Se você não consegue explicar o estado em duas linhas, talvez ele misture dois.

| Situação | O que a pessoa lê |
|---|---|
| Em análise | "Ainda não decidimos. Falta uma consulta externa. Respondemos até quinta, 18h. Você não tem dívida conosco por este pedido." |
| Proposto | "Leia com calma. Você tem até 4 de março. Se não fizer nada, nada será contratado." |
| Averbando | "Você autorizou. Estamos confirmando o registro no INSS. Não precisa pedir de novo." |
| Averbado | "Contrato registrado. O dinheiro chega até amanhã, na conta em que você recebe o benefício." |
| Ativo | "R\$ 8.000 depositados hoje. Primeira parcela em abril. Mudou de ideia? Você pode desistir até 12 de março." |
| Desfeito | "Contrato desfeito em 10 de março. Se algum desconto já saiu, devolvemos até o dia 14, sem você pedir." |

As seis seguem a mesma ordem: o que aconteceu, o que vem, até quando, e o que a pessoa pode fazer. Nenhuma pede senha nem traz link. Isso ensina, a cada mensagem, como é uma mensagem verdadeira. Quando chegar a falsa, com pressa e link, ela vai parecer estranha.

A frase "não precisa pedir de novo" diminui repetição melhor do que muito código. A chave única continua lá, para quando a frase falhar.

## Seis números para o painel, e um que engana
| Número | Alarme | Por que está aqui |
|---|---|---|
| Averbados sem depósito há mais de um dia útil | Qualquer um, a três dias da folha | Vira perda em data marcada |
| Descontos sem contrato na conciliação | Qualquer um | Alguém está pagando sem dever |
| Pedidos em análise além do prazo prometido | Acima de 2% | É promessa quebrada |
| Desistência por parceiro | O dobro da média | Sinal de venda empurrada |
| Biometria: recusas por faixa de idade | Diferença que cresce | Mostra quem está ficando de fora |
| Tempo para desfazer, do pedido à exclusão | Perto de 5 dias úteis | É o limite da norma |

Os limites são inventados, menos o último. O número que engana é a **inadimplência**. Neste produto ela é baixa por construção, porque a parcela sai antes. Um painel que a põe no topo dá boa nota a um contrato que a pessoa não queria e não consegue largar.

## Exercícios
::: exercicio 1. Quem sofre?
Para cada falha, diga quem sofre primeiro e em quanto tempo: (a) o aviso por e-mail do contrato não sai; (b) o relatório diário para a diretoria atrasa; (c) a exclusão pedida pela pessoa fica em uma fila parada.
:::

::: solucao
(a) A pessoa, no mesmo dia, se o contrato for fraude: o aviso é a chance de descobrir cedo. Sem fraude, quase ninguém. (b) A equipe interna, em horas, sem dano a quem está fora. (c) A pessoa, na data da próxima folha. Antes disso, parece inofensivo.

A ordem de atendimento é c, a, b. Muitas centrais atenderiam b primeiro, porque é quem reclama mais alto.
:::

::: exercicio 2. A margem com desconto obrigatório
Uma pensionista recebe R\$ 3.200 e tem R\$ 200 de imposto retido. Já paga R\$ 650 de parcela de empréstimo. Qual a maior parcela nova de empréstimo pela lei em vigor em dezembro de 2026?
:::

::: solucao
Base: $3200 - 200 = 3000$. Teto para empréstimos: $0{,}35 \times 3000 = 1050$. Livre: $1050 - 650 = 400$.

A resposta 470 vem de esquecer o imposto: $0{,}35 \times 3200 = 1120$, menos 650. A resposta 700 vem de usar 45%, que inclui a parte reservada aos cartões. As duas parecem certas em uma tela.
:::

::: exercicio 3. A ordem com três efeitos
Além de averbar e depositar, o banco quer registrar o contrato no sistema central. O registro central pode ser refeito a qualquer hora, sem custo. Onde ele entra, e por quê?
:::

::: solucao
O que é repetível e não fere ninguém pode ir por último, alimentado pelo outbox. Averbar primeiro, porque é o passo que pode ser **recusado** pelo dono da margem. Depositar em seguida, porque tem prazo de gente. Central depois.

Colocar o central no começo é defensável se ele gera o número do contrato. Nesse caso, separe as duas coisas: gerar o número primeiro, registrar o contrato no fim. É a forma compensável, pivô, repetível de [aula:saga]. A averbação é o pivô.
:::

::: exercicio 4. Prova: um prazo em cada espera é suficiente?
Um mapa de situações tem finitas situações. Toda situação não final tem uma saída por prazo, e as saídas por prazo nunca formam um círculo. Mostre que todo pedido termina, mesmo que nenhum outro sistema responda.
:::

::: solucao
Considere só as saídas por prazo. Partindo de qualquer situação não final, se nenhum outro evento acontece, o prazo vence e o pedido vai para a próxima. Como não há círculo, nenhuma situação se repete. Como elas são finitas, a sequência acaba, e só pode acabar em uma situação sem saída por prazo, que por hipótese é final. O tempo total é no máximo a soma dos prazos do caminho mais longo.

No nosso mapa a hipótese falha de propósito em um ponto. `averbando` tem prazo que volta para `averbando`: consultar de novo. É um círculo. Ele termina só se o registro responder um dia. A correção é contar as consultas e, depois de um número, entregar o caso a uma pessoa. Há esperas que um prazo não encerra, porque encerrar sem saber criaria o dano.
:::

::: exercicio 5. O alarme certo
O painel mostra: 0,4% de contratos averbados sem depósito há mais de um dia; 6% de propostas canceladas por silêncio; 1,1% de desistências, sendo 9% em um parceiro. Qual número você investiga hoje, e qual não é um problema?
:::

::: solucao
Hoje, o averbado sem depósito, se a folha estiver perto: tem data para virar dano. Logo depois, o parceiro com 9%, oito vezes a média. Peça a gravação do atendimento e os dados do agente, e suspenda a comissão enquanto apura.

As propostas canceladas por silêncio podem ser saúde. Gente que pensou e não quis. Só vira problema se o motivo for não ter encontrado o botão. A diferença aparece perguntando a vinte pessoas, e não no painel.
:::

::: exercicio 6. A troca de banco vale a pena?
Uma pessoa tomou R\$ 10.000 a 1,85% ao mês, em 84 parcelas de R\$ 235,50. Pagou 24. Faltam 60, e o saldo é de R\$ 8.491,62. Outro banco oferece 1,60% ao mês. Pela regra da portabilidade, qual o maior prazo permitido? Quanto ela economiza? O vendedor sugere "aproveitar e refazer em 84 meses, com parcela menor". O que muda?
:::

::: solucao
O prazo não pode passar do que faltava: 60 meses. A nova parcela é $8491{,}62 \times 0{,}016 / (1 - 1{,}016^{-60}) \approx 221{,}21$. São R\$ 14,28 a menos por mês e cerca de R\$ 857 no total.

Em 84 meses, a parcela cairia para R\$ 184,50, e o total a pagar subiria para R\$ 15.498, contra R\$ 14.130 do contrato atual. Ela pagaria **R\$ 1.368 a mais** com um juro menor. E já não é portabilidade: é um contrato novo, com outras regras. O sistema deve se recusar a chamar as duas coisas pelo mesmo nome.
:::

## Um caso de qualificação: a proposta de crescer rápido
A diretoria do Alameda quer dobrar as vendas em seis meses. O plano traz quatro medidas:

- contratar 40 correspondentes, com comissão paga na assinatura;
- oferecer 108 meses como opção já marcada;
- quando o birô estiver fora do ar, aprovar quem já é cliente há mais de dois anos;
- mandar mensagem a aposentados recentes, com uma lista comprada de um parceiro.

Dados disponíveis: a taxa atual de desistência é de 1%; metade dos pedidos parados pelo birô desiste antes da volta; clientes antigos têm metade da inadimplência média; 38% dos contratos usam o prazo máximo. Escreva a sua recomendação em uma página.

::: solucao
**Uma medida não passa, e não é questão de gosto.** Usar uma lista comprada de beneficiários esbarra na proibição de comercializar essas informações, e a oferta ativa a quem se aposentou há menos de 180 dias é vedada [@in138, art. 35, II e VII]. Leve ao jurídico com o artigo na mão, e ofereça outra forma de crescer.

**A dos clientes antigos é a mais interessante.** A favor: dois anos de histórico próprio são informação, e o dever é de avaliar com o que há disponível. Contra: a inadimplência baixa no consignado diz pouco sobre folga no orçamento, porque o desconto vem antes. Uma resposta boa propõe um meio: para clientes antigos, usar dados internos **recentes** de renda e parcelas, com limite de valor menor, e reavaliar quando o birô voltar. Quem recusar por completo também pode ter razão, se disser o que faz com a metade que desiste.

**Os 108 meses já marcados.** A lei permite o prazo. A marcação prévia decide pela pessoa. Alternativa: nenhuma opção marcada, e o total pago ao lado de cada uma. Meça a mudança dos 38%.

**A comissão na assinatura** paga a insistência. Proponha pagar após o prazo de desistência, com perda se houver contestação. É a medida de menor custo e maior efeito provável. "Provável" é a palavra certa: não há estudo citado aqui que o prove.

**Como corrigir.** Dois pontos por separar o que é proibido do que é escolha. Dois por usar os dados sem exagerar, em especial a inadimplência. Dois por oferecer um caminho de crescimento, e não só recusas. Dois por propor uma medida de resultado para as pessoas, e não só de venda. Um por perguntar o que acontece com quem desiste na espera. Um por escrever a recusa sem acusar quem propôs. Quem aprovar a lista comprada não passa.
:::

## Para usar na segunda-feira: oito perguntas
1. Qual dado decisivo desta jornada não é nosso?
2. Para cada situação de espera: qual o prazo, e o que a pessoa lê enquanto isso?
3. Se pararmos entre estes dois passos, quem perde, e a partir de que dia?
4. Que números do nosso código são, na verdade, uma norma com data?
5. Alguma regra futura cadastrada já foi cancelada?
6. Desfazer dá tantos toques quanto fazer?
7. Conseguimos contar as fraudes, ou só as reclamações?
8. Quem não passa na biometria vai para onde?

## Uma pesquisa pequena e viável
**Pergunta.** Mostrar o total pago ao lado da parcela, com o mesmo destaque, muda o prazo que as pessoas escolhem?

**Método.** Um simulador fictício, sem contratação. Pessoas voluntárias, de idades variadas, recebem por sorteio uma das duas telas e escolhem um prazo para o mesmo valor. Depois explicam a escolha com as próprias palavras.

**Dado.** Prazo escolhido, tempo na tela, e se a pessoa sabe dizer quanto pagaria no total. Nada de renda, documento ou benefício.

**Ameaças.** Escolher em um simulador não é escolher com a conta de luz vencida. Quem aceita participar pode ter mais prática com telas. Tamanho da amostra: calcule antes, com a menor diferença que faria você mudar o produto.

**Cuidado.** Explique no começo que não é oferta de crédito, e no fim entregue a tabela de canais oficiais. Se a pesquisa envolver uma instituição de ensino, passe pelo comitê de ética.

# lembrar
## O que está firme e o que ainda se discute
**Provado.** Conferir a margem fora do dono não garante o limite. Nenhuma ordem de dois efeitos em sistemas separados elimina o meio. Se toda espera tem prazo e os prazos não formam círculo, todo pedido termina.

**Na norma, em 29/12/2026.** Empréstimo até 35% e total até 45% do benefício, depois dos descontos obrigatórios [@lei10820, art. 6º; @in138, art. 7º]. Autorização da pessoa no Meu INSS, em cinco dias [@in138, art. 5º]. Desistência em até sete dias do recebimento do crédito [@in138, art. 9º]. São afirmações com prazo de validade. Confira antes de usar.

**Medido, com limite.** O desconto direto barateou o crédito [@coelho2012, resumo]. Facilitar a troca de banco baixou os juros onde há concorrência [@bonomo2025, p. 7]. Cerca de 5% das pessoas idosas sofrem golpe financeiro por ano, nos Estados Unidos [@burnes2017, resumo]. Não conhecemos número equivalente para o Brasil.

**Opinião e inferência da aula.** Que averbar antes de depositar é melhor para a pessoa. Que o dano deve ordenar os alarmes. Que comissão paga depois do prazo de desistência reduz abuso. São argumentos, e você pode discordar com outros.

## Três discussões abertas
::: aberto Crédito barato protege ou prende?
A economia mede ganho de acesso. O direito do consumidor descreve quem se afoga. Falta um estudo que siga as **mesmas pessoas** por anos e veja renda livre, saúde e novos empréstimos. Os registros existem, em bases do poder público. O obstáculo é juntar dados sem expor ninguém.
:::

::: aberto Quanto a prova de vontade pode provar?
A biometria melhora a cada ano e continua respondendo "quem". O golpe com a vítima guiada precisa de resposta para "por quê". Tempo de espera, linguagem e um contato de confiança são candidatos. Cada um tem custo para quem não está sendo enganado, e esse custo quase nunca é medido.
:::

::: aberto De quem é a margem?
Hoje ela mora em um registro central, consultado por bancos. Com o Open Finance, parte da informação passa a circular a pedido da própria pessoa [@cmn5057, art. 5º]. Se ela puder ver, bloquear e autorizar tudo de um lugar só, o desenho desta aula muda de dono.
:::

## O que faria esta aula mudar de conselho
- Uma norma que torne averbação e depósito um ato único. O teorema do meio deixaria de se aplicar aqui.
- Dados mostrando que averbar antes gera mais dano do que depositar antes. O argumento do calendário é bom, e não é medida.
- Uma equipe maior, com partes que precisem mudar em ritmos diferentes. Aí a conversa sobre separar serviços reabre, com as razões de [aula:micro].

## Se você guardar cinco frases
1. Todo padrão entra com o nome da falha, do dano e de quem sofre.
2. O dado decisivo pode não ser seu. Trate a sua cópia como estimativa com hora.
3. Não saber é uma situação, com prazo, tela e responsável.
4. Regra de lei é dado com começo, fim, fonte e cancelamento.
5. Desistir, contestar e bloquear fazem parte do produto, desde o primeiro dia.
