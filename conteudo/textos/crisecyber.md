# ideia
## A crise muda quem decide, e não o tamanho do defeito
Na primeira passada, a palavra "crise" tinha um número ao lado: 30 minutos para pagamentos, 240 para o extrato. Vale perguntar o que o número faz. Ele não conserta nada. Ele também não mede o estrago com precisão. O que ele faz é **trocar a mesa**: antes dele, o plantão decide sozinho; depois dele, decide quem responde pela instituição.

::: definicao Crise cibernética, nesta aula
Uma situação em que três coisas acontecem juntas: o dano passa do que o plantão tem mandato para aceitar; a causa pode ser uma **pessoa que reage** ao que você faz; e é preciso decidir antes de saber. O critério escrito é a frase que diz quando a decisão muda de mãos.
:::

A definição é da aula. A segunda condição é a que separa este assunto dos vizinhos. Um disco queimado não observa a equipe, não espera o fim de semana e não apaga o próprio rastro. Quem invadiu um sistema pode fazer as três coisas. Por isso um plano de continuidade excelente, feito para disco queimado, pode falhar inteiro diante de um ataque.

| Pergunta | Quebrou sozinho | Alguém quebrou |
|---|---|---|
| A cópia de segurança serve? | Em geral, sim | Talvez tenha sido atingida, ou copiado o problema |
| Posso religar assim que consertar? | Sim | Só depois de saber por onde entraram |
| O que os registros dizem é verdade? | Sim | Pode ter sido alterado |
| Desligar piora? | Quase sempre | Às vezes é a melhor escolha |
| O conserto apaga algo importante? | Raramente | Apaga a prova |

A aula inteira mora na última coluna. O tempo de volta, a fila de recuperação e o teste de restauração estão em [aula:riscooper] e [aula:bia]. O que dizer ao público, em [aula:primeirahora] e [aula:incpolitico]. O relato de depois, em [aula:aposincidente]. Aqui ficam três perguntas: **quando a decisão muda de mãos, que prova sobrevive a ela, e como saber que isso funciona antes de precisar.**

## O que o texto pede, e a frase que admite duas leituras
A resolução trata do assunto em poucos artigos, lidos por nós em 30 de dezembro de 2026. Eles pedem coisas de naturezas diferentes [@cmn4893].

| Onde | O que pede | O que não diz |
|---|---|---|
| Art. 3º, V, "a" | Diretrizes para criar os cenários de incidente usados nos testes | Quais cenários |
| Art. 3º, V, "d" | Parâmetros para avaliar a relevância de um incidente | Que parâmetros |
| Art. 7º | Um diretor responsável pela política e pela execução do plano de resposta | Quem o substitui às 3h |
| Art. 19, II | Procedimentos para a interrupção de serviço contratado, com a troca da empresa entre os cenários | Em quanto tempo |
| Art. 20, II | Um prazo estipulado para reinício ou normalização | O prazo |
| Art. 20, III | Comunicação **tempestiva** ao Banco Central, com as providências | Um número de horas |
| Art. 20, parágrafo único | Critérios de crise estabelecidos e **documentados** | O critério |
| Art. 23, IX | Esses critérios à disposição do Banco Central por cinco anos | |

A coluna da direita não é um defeito da norma. É a parte do trabalho que ela entrega à instituição. E ela muda o tipo de pergunta que virá depois. Quem descumpre um número tem uma conversa curta. Quem precisa defender um critério próprio tem de mostrar **o motivo**.

Uma frase merece atenção. O inciso III fala da comunicação "das ocorrências de incidentes relevantes e das interrupções dos serviços relevantes [...] que configurem uma situação de crise". O "que configurem" vale só para as interrupções ou também para os incidentes? Na primeira leitura, um incidente relevante se comunica mesmo sem crise. Na segunda, só quando houver crise. A gramática aceita as duas, e a diferença aparece no dia em que alguém copia dados sem parar serviço nenhum. **Leve a pergunta à conformidade em dia calmo e escreva a resposta, com data, no próprio critério.** Esta aula não escolhe por você.

Outra norma ajuda a ver o que "tempestiva" pode virar quando o regulador quer um relógio. Os provedores que ligam instituições à rede do sistema financeiro seguem uma resolução própria. Ela manda informar certos incidentes **imediatamente após a ciência**, com relatório em até dez dias [@bcb498, art. 30, IV]. E pede algo que falta em quase todo plano: que o comitê de crise registre "informações e evidências que suportaram a tomada de decisões" [@bcb498, art. 12, IV]. A regra vale para esses provedores, e não para o banco. A ideia vale para qualquer mesa. A prova de uma crise tem duas metades: o que o invasor fez e **por que nós fizemos o que fizemos**.

```svg alt="Três faixas de cima para baixo: plantão decide, diretora decide, e a prova corre ao lado das duas, do primeiro minuto até cinco anos depois" legenda="Leia de cima para baixo. O critério é a linha amarela, onde a decisão troca de mãos. A coluna verde não troca: a prova começa antes da crise e continua depois dela."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><rect x="16" y="16" width="214" height="66" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="123" y="44" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">plantão</text><text x="123" y="66" font-size="15" fill="#a9b7c6" text-anchor="middle">decide sozinho</text><path d="M16 106H70M176 106H230" stroke="#facc15" stroke-width="4"/><text x="123" y="111" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">o critério</text><rect x="16" y="130" width="214" height="66" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="123" y="158" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">diretora</text><text x="123" y="180" font-size="15" fill="#a9b7c6" text-anchor="middle">decide e responde</text><rect x="16" y="222" width="214" height="58" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="123" y="247" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">fim</text><text x="123" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">portão assinado</text><path d="M123 196V220" stroke="#a9b7c6" stroke-width="2.5"/><rect x="262" y="16" width="122" height="264" rx="8" fill="#10281f" stroke="#34d399" stroke-width="2.5"/><text x="323" y="120" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">o caderno</text><text x="323" y="146" font-size="15" fill="#e6edf3" text-anchor="middle">do minuto 1</text><text x="323" y="168" font-size="15" fill="#e6edf3" text-anchor="middle">a cinco anos</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="4s" repeatCount="indefinite" path="M323 30V96M323 190V268"/></circle></svg>
```

## Dizer que a crise centraliza é uma tese, e ela foi contestada
O senso comum diz que, no aperto, tudo sobe para o topo. A ciência política examinou essa ideia. Paul 't Hart, Uriel Rosenthal e Alexander Kouzmin reuniram estudos comparados de crises e encontraram também o contrário: descentralização formal e informal, ausência de decisão e paralisia. Pediram que se olhasse a condição de cada caso, em vez de supor o comando único [@hart1993]. Lemos o resumo.

Isso dá nome a um defeito do Banco Cais. O plano dele centraliza: a mensagem ao Banco Central, a troca do provedor e o desligamento passam por Isadora. No exercício da primeira passada, decidir a troca levou 50 minutos, e a previsão era de 15. A técnica foi mais rápida do que o plano. Quem estourou foi a **subida até uma pessoa**.

Centralizar tem um motivo bom. Isadora é quem a norma designa, vê o banco inteiro e pode pesar o dano de desligar. Descentralizar também tem. Téo está acordado, e o dano cresce por minuto. A saída não é escolher um lado. É dizer, para cada decisão, **quem pode tomá-la sozinho, até que limite e quem precisa saber em seguida**. A seção "Linha a linha" monta essa tabela.

# imagine
## O acampamento combina bem, e não tem ladrão
**Onde acerta.** O combinado foi feito com céu azul, por atividade, com um sinal que qualquer monitora reconhece. Ninguém precisou ser corajosa no temporal. E o vento que cancela o barco não cancela o desenho: o limite segue o dano, e não o susto.

**Onde engana.** O trovão não muda de lugar porque você olhou para ele. O tempo ruim não tranca a porta do galpão antes de cair a chuva. Um invasor pode ter estado no acampamento por dias, e pode ter mexido justamente no galpão, que é para onde todos correm. No banco, o galpão é a cópia de segurança.

**O que esconde.** Depois do temporal, ninguém precisa provar que choveu. Depois de um ataque, alguém vai perguntar o que se viu, a que horas, quem mandou desligar e com que motivo. Pode ser a auditoria, a polícia, o regulador ou um cliente que perdeu dinheiro. Se as monitoras só guardarem as crianças, terão feito o mais importante e não terão como responder.

A imagem melhora com um acréscimo. Uma das monitoras fica com o caderno. Ela não carrega mochila, não procura ninguém e não manda em nada. Escreve hora, fato e quem decidiu. No Banco Cais, esse papel também precisa existir.

# preveja
## Cinco apostas que costumam perder
**"Se cair, a gente abre o plano."** Na véspera do Natal de 2020, a agência ambiental da Escócia, a SEPA, foi atacada. Os sistemas pararam, e os planos de emergência e de resposta estavam **dentro** deles. A revisão contratada pela agência conta que ninguém guardava cópia fora da rede, exceto um plano de um prédio e uns cartões de bolso. Havia cópias em papel nos escritórios, fechados por causa da pandemia [@azetsresp2021, p. 12]. Quem salvou o dia foi a memória das pessoas. A revisão faz a pergunta certa: e se elas já não trabalhassem ali?

**"Alguém avisa a chefia."** Uma pessoa da equipe foi alertada à meia-noite e um minuto. Tentou subir o aviso pelo caminho previsto. Os dois contatos não estavam de plantão, e ninguém os obrigava a atender. Conseguiu falar por volta das **oito da manhã** [@azetsresp2021, p. 16]. Outro plantão, o de emergências, estava acordado. Ele não constava do caminho, e a equipe técnica não o chamou.

O detalhe que salva a história também interessa. A pessoa que recebeu o alerta tinha autoridade para isolar os sistemas sem pedir licença. Por isso a revisão conclui que a demora não atrasou a contenção [@azetsresp2021, p. 16]. O aviso falhou, e a delegação funcionou.

**"Quem tem boas cópias volta logo."** A SEPA guardava três cópias em dois lugares, uma delas desligada da rede, como mandam as boas práticas. As que estavam em linha foram atingidas no começo do ataque [@sepaaudit2021, p. 28, 44]. A agência decidiu construir sistemas novos em vez de reerguer os antigos. Um ano depois, ainda estava nisso.

**"Sob pressão, as pessoas perdem a cabeça."** Isabella Voce e Anthony Morgan entrevistaram por escrito 33 vítimas de sequestro de dados na Austrália. Houve medo, raiva e culpa. Houve também avaliação: as pessoas testavam se a ameaça era real, pediam ajuda a alguém de confiança, pesavam os riscos. Uma das 33 contou ter pago [@voce2026, p. 1, 5-9]. A maioria dos casos era doméstica, e quem pagou talvez tenha preferido calar. O estudo não fala de bancos. Ele enfraquece uma desculpa comum, a de que é inútil preparar decisões porque ninguém decide bem na hora.

**"Copiar os dados antes é perfumaria."** Pesquisadores da Universidade de Twente analisaram 481 ataques registrados pela polícia holandesa e por uma empresa de resposta. As organizações com cópias recuperáveis tinham chance até 27,4 vezes menor de pagar o resgate, segundo a nota da própria universidade [@meurs2024nota]. O artigo não abriu para nós, e não sabemos como o número muda entre os modelos. Repare na palavra "recuperáveis". Ter cópia e conseguir voltar dela são coisas diferentes.

## A previsão que o próprio critério fazia sem dizer
Volte à folha do Banco Cais. "É crise quando a parada passa do limite do serviço." Ela prevê que o mal chega **como parada**. Teste a frase contra quatro noites. Na primeira, tudo cai por 45 minutos. Na segunda, a da decisão das 3h10, falham três em cada dez pessoas, e depois cinco. Na terceira, o serviço cai dois minutos e volta por três, a noite inteira. Na quarta, nada para: doze pagamentos saem para o destino errado, sem um único alerta de queda.

A folha reconhece a primeira. As outras três são "incidente, porque não passou de nenhum limite". E a quarta é a pior.

O Banco da Inglaterra escolheu esse tipo de noite para o seu teste de 2022 com bancos e infraestruturas: alguém, com ajuda de dentro, altera os dados de quem recebe os pagamentos em duas empresas ao mesmo tempo, fora do horário comercial [@boe2023, p. 2]. Foi um exercício de mesa, voluntário e sem nota. Uma das conclusões contraria o instinto de quem opera sistemas. O regulador já admitia, e o teste reforçou, que tentar voltar até o fim do dia pode fazer **mais** mal do que não voltar [@boe2023, p. 2]. Um serviço que devolve depressa pagamentos errados não está recuperado.

# rodar
## Um critério que só conhece "parado" não vê três das quatro noites
A folha mede tempo com o serviço inteiramente fora. Existe uma medida quase tão curta de explicar e bem menos cega: os **minutos cheios**. Um minuto em que três de cada dez pessoas não conseguem pagar conta como 0,3 minuto. Somam-se os pedaços, e a crise começa quando a soma chega ao limite do serviço.

::: teorema Minutos cheios nunca chamam mais tarde, e sempre chamam uma falha que persiste
Seja $f(t)$, entre 0 e 1, a fração das pessoas que não consegue usar o serviço no minuto $t$, e $L$ o limite. A regra "parado" chama quando $f = 1$ por $L$ minutos seguidos. A regra "minutos cheios" chama quando $\int_0^t f(s)\,ds \ge L$. Então: (a) se a primeira chama em um instante, a segunda já chamou até ali; (b) se $f \ge c > 0$ desde o início, a segunda chama no máximo em $L/c$; (c) se $f$ nunca chega a 1, a primeira não chama nunca.
:::

::: demonstracao
(a) Se $f = 1$ nos últimos $L$ minutos antes de $t$, a integral até $t$ vale pelo menos $L$, porque $f$ não é negativa. (b) Se $f \ge c$, a integral até $t$ vale pelo menos $c\,t$, que chega a $L$ em $t = L/c$. (c) É a própria regra: falta a condição $f = 1$.
:::

O programa põe as quatro noites diante de três critérios. O terceiro acrescenta duas portas que não dependem de tempo: **um** pagamento alterado por alguém, ou a confirmação de que há um invasor. Os números são inventados.

```python rodar
LIMITE = 30
noites = {
    "parada total": [1.0] * 45,
    "três em cada dez": [0.3] * 40 + [0.5] * 60,
    "vai e volta": [1.0, 1.0, 0.0, 0.0, 0.0] * 24,
    "destino trocado": [0.0] * 120,
}
trocados = {"destino trocado": 12}


def parado(falha):
    seguidos = 0
    for minuto, f in enumerate(falha, 1):
        seguidos = seguidos + 1 if f == 1 else 0
        if seguidos == LIMITE:
            return minuto


def cheios(falha):
    soma = 0
    for minuto, f in enumerate(falha, 1):
        soma += f
        if soma >= LIMITE - 1e-9:
            return minuto


for nome, falha in noites.items():
    a = parado(falha) or "nunca"
    b = cheios(falha) or "nunca"
    c = 1 if trocados.get(nome) else b
    print(f"{nome:17} parado: {a:>5}  cheios: {b:>5}  três portas: {c:>5}")
```

A segunda noite vira crise aos 76 minutos: 40 minutos com falha de 30% dão 12 minutos cheios, e os 18 que faltam levam mais 36 a 50%. Se a falha ficasse em três de cada dez, seriam 100 minutos. Talvez o banco ache isso tarde. Ótimo: agora há um número para discutir, em dia calmo, no lugar de uma opinião às 3h10.

A quarta linha é o argumento principal. **Tempo é a unidade errada para integridade.** Nenhuma soma de minutos enxerga doze destinos trocados. Por isso o critério precisa de portas de naturezas diferentes:

| Porta | Mede | Exemplo no Banco Cais |
|---|---|---|
| Disponibilidade | Minutos cheios por serviço | 30 para pagamentos |
| Integridade | Um dado alterado sem autorização | Um pagamento com destino trocado |
| Presença | Alguém dentro, confirmado | Conta de administração usada por quem não é o dono |
| Prova | Registros que sumiram ou não batem | Uma hora sem registro no sistema de pagamentos |
| Sem regra | O caso não cabe em nenhuma | Provedor de nuvem inacessível |

A última linha é a que a primeira passada criou em "Quebre de propósito". Ela tem dono e telefone, como as outras.

```svg alt="Cinco portas que levam à mesma pessoa: disponibilidade, integridade, presença, prova e sem regra. A folha antiga só tinha a primeira" legenda="A porta azul é a que o Banco Cais já tinha. As outras quatro chegam ao mesmo telefone, e nenhuma delas depende de o serviço ter parado."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><rect x="12" y="14" width="222" height="42" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="24" y="32" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">disponibilidade</text><text x="24" y="49" font-size="15" fill="#e6edf3" text-anchor="start">30 minutos cheios</text><path d="M234 35L296 144" stroke="#6aaeff" stroke-width="2.5" fill="none"/><rect x="12" y="66" width="222" height="42" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="24" y="84" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">integridade</text><text x="24" y="101" font-size="15" fill="#e6edf3" text-anchor="start">um pagamento alterado</text><path d="M234 87L296 144" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><rect x="12" y="118" width="222" height="42" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="24" y="136" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">presença</text><text x="24" y="153" font-size="15" fill="#e6edf3" text-anchor="start">invasor confirmado</text><path d="M234 139L296 144" stroke="#c084fc" stroke-width="2.5" fill="none"/><rect x="12" y="170" width="222" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="24" y="188" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">prova</text><text x="24" y="205" font-size="15" fill="#e6edf3" text-anchor="start">uma hora sem registro</text><path d="M234 191L296 144" stroke="#facc15" stroke-width="2.5" fill="none"/><rect x="12" y="222" width="222" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="24" y="240" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">sem regra</text><text x="24" y="257" font-size="15" fill="#e6edf3" text-anchor="start">não cabe em nenhuma</text><path d="M234 243L296 144" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><rect x="296" y="104" width="92" height="80" rx="8" fill="#10281f" stroke="#34d399" stroke-width="2.5"/><text x="342" y="138" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">um só</text><text x="342" y="158" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">telefone</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" repeatCount="indefinite" path="M234 87L296 144"/></circle></svg>
```

::: limite O que os minutos cheios escondem
A soma trata 100% das pessoas por 30 minutos e 10% por 300 como iguais. Se esses 10% forem sempre os mesmos, a dor não é igual. Um posto de saúde que não recebe há cinco horas some na conta. Acrescente uma pergunta à medida: **quem está dentro da fração?** E a soma começa de quando? Combine também quando ela volta a zero.
:::

## Um critério é um alarme, e alarme erra de dois jeitos
Por que 30 minutos cheios, e não 10? Porque chamar cedo também custa. Suponha que o Banco Cais tenha anotado os minutos cheios das últimas doze ocorrências de pagamentos, com números inventados: 2, 3, 4, 6, 8, 11, 14, 19, 26, 38, 55, 90. As três últimas exigiram mesmo a diretora. As outras se resolveram sozinhas.

| Limite | Chamadas em doze ocorrências | Chamadas à toa | Quanto a diretora demora a saber, nas três sérias |
|---|---|---|---|
| 5 | 9 | 6 | 5 minutos cheios |
| 15 | 5 | 2 | 15 |
| 30 | 3 | 0 | 30 |
| 60 | 1 | 0 | 60 em uma; nas outras duas, nunca |

Nenhuma linha é a certa. O limite de 5 acorda alguém seis vezes à toa, e na sétima a pessoa atende devagar. O de 60 deixa passar duas crises. A escolha entre 15 e 30 é uma troca: duas noites mal dormidas a cada doze ocorrências contra quinze minutos a mais sem autoridade na mesa. Quem decide essa troca é quem responde pelo serviço, e ela deve estar escrita no campo do motivo.

A tabela tem o vício de olhar para trás: doze casos são poucos, e "exigiram mesmo a diretora" foi julgado depois. Ela já serve para acabar com a frase "colocamos 30 porque é o que se usa".

Uma saída barata reduz o dilema. Em vez de um limite, dois. Aos 10 minutos cheios, a diretora recebe uma mensagem que não pede nada: "pagamentos com falha parcial desde 2h50; ligo se chegar a 30". Aos 30, o telefone toca. O primeiro aviso custa pouco quando é falso, e encurta a segunda conversa quando é verdadeiro.

## 4h40: religar cinco servidores ou copiar um deles antes
A primeira passada parou com os pagamentos de volta. Esta é outra noite, também inventada. Cinco servidores do Banco Cais mostram sinais de que alguém entrou. O serviço foi desligado às 3h50. São 4h40.

Kleber tem tudo pronto. "Reinstalo os cinco do zero. Em uma hora o pagamento volta." Às 6h saem os salários de uma prefeitura cliente. Ele já ouviu Marta contar as ligações.

Renata cuida da resposta a incidentes. "Se você reinstalar, eu nunca vou saber por onde entraram. Me dê vinte e cinco minutos para copiar." Ela já viveu a segunda queda de um sistema que voltou às pressas.

Os dois estão defendendo as mesmas pessoas em horários diferentes. Kleber protege quem recebe às 6h. Renata protege quem recebe amanhã. O conflito é tão antigo que está na introdução do guia da internet sobre coleta de provas, de 2002: ficou cada vez mais cômodo reinstalar um sistema, e quase nada se fez para tornar cômodo guardar a prova [@rfc3227, seção 1].

Dá para pôr a briga em uma conta. Religar leva $R$ minutos. Copiar antes leva $k$. Se a equipe não sabe por onde entraram, a volta falha com chance $q_1$, e é preciso começar de novo. Se copiou e olhou, a chance cai para $q_2$.

::: teorema Quando vale copiar antes
Suponha que cada tentativa de volta leve $R$ minutos e falhe de forma independente com a mesma chance. O tempo médio até a volta definitiva é $R/(1-q_1)$ religando já, e $k + R/(1-q_2)$ copiando antes. Copiar é melhor exatamente quando
$$ k < \frac{R\,(q_1 - q_2)}{(1-q_1)(1-q_2)} $$
:::

::: demonstracao
Com chance de falha $q$ em cada tentativa, o número de tentativas até o acerto tem média $1/(1-q)$. Cada uma custa $R$, o que dá $R/(1-q)$. Copiando antes, soma-se $k$ uma vez. A condição é $k + R/(1-q_2) < R/(1-q_1)$. Passando o termo para o outro lado, $\frac{R}{1-q_1} - \frac{R}{1-q_2} = \frac{R\,(q_1-q_2)}{(1-q_1)(1-q_2)}$.
:::

```python rodar
VOLTA = 60
COPIA = 25
SABENDO = 0.10


def total(q, extra=0):
    return extra + VOLTA / (1 - q)


print("às cegas  já      copiando antes")
for q in (0.10, 0.20, 0.30, 0.40, 0.50):
    ja = total(q)
    antes = total(SABENDO, COPIA)
    melhor = "copiar" if antes < ja else "religar"
    print(f"{q:>7.0%}  {ja:>5.0f}  {antes:>8.0f}   {melhor}")
virada = 1 - VOLTA / total(SABENDO, COPIA)
print(f"empate quando a volta às cegas falha em {virada:.0%}")
```

Com estes números, a cópia se paga quando a volta às cegas falharia mais de uma vez em cada três. Abaixo disso, Kleber tem razão pela conta do relógio. Ninguém sabe $q_1$ às 4h40. O valor da conta é outro: ela mostra **o que Renata precisa argumentar** (a chance de voltarem) e **o que Kleber precisa argumentar** (o tamanho de $k$). E mostra que baratear a cópia encerra a discussão. Com $k = 5$, copiar ganha a partir de uma falha em cada seis, aproximadamente.

A conta também deixa coisas de fora. Ela supõe que a segunda queda custa o mesmo que a primeira. Costuma custar mais, porque o invasor já sabe que foi visto, e porque o público ouviu "voltamos". E nada nela mede a prova para um processo, um seguro ou um cliente lesado.

**O que fizeram.** Às 4h43, Renata pergunta o que ninguém tinha perguntado: os cinco são iguais? São, menos um, por onde passavam as contas de administração. Ela copia esse e guarda os registros dos outros quatro, que já estavam fora das máquinas. Kleber reinstala os quatro ao mesmo tempo. O serviço volta às 5h50, com um servidor a menos e mais lento. Dá para os salários. O quinto fica desligado, etiquetado, com nome e hora.

O preço existe. O serviço andou a quatro quintos até o meio-dia. Se o rastro principal estivesse no terceiro servidor, teria se perdido. Alguém escolheu esse risco, e a escolha está no caderno: "4h43, Renata e Kleber: copiar só o 1; motivo: contas de administração; risco aceito: perder disco dos outros".

```svg alt="Cinco servidores: o primeiro, com lupa, fica desligado e copiado; os outros quatro são reinstalados e voltam às 5h50" legenda="A disputa era sobre cinco máquinas. A saída apareceu quando alguém perguntou se elas eram iguais. Verde volta ao trabalho; amarelo fica como prova."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="200" y="30" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">os cinco são iguais? não</text><rect x="66" y="56" width="46" height="12" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2"/><circle cx="104" cy="62" r="2.5" fill="#facc15"/><rect x="66" y="71" width="46" height="12" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2"/><circle cx="104" cy="77" r="2.5" fill="#facc15"/><rect x="66" y="86" width="46" height="12" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2"/><circle cx="104" cy="92" r="2.5" fill="#facc15"/><circle cx="124" cy="86" r="11" fill="none" stroke="#facc15" stroke-width="3"/><path d="M132 94l10 10" stroke="#facc15" stroke-width="4" stroke-linecap="round"/><rect x="190" y="56" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="228" cy="62" r="2.5" fill="#34d399"/><rect x="190" y="71" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="228" cy="77" r="2.5" fill="#34d399"/><rect x="190" y="86" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="228" cy="92" r="2.5" fill="#34d399"/><rect x="240" y="56" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="278" cy="62" r="2.5" fill="#34d399"/><rect x="240" y="71" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="278" cy="77" r="2.5" fill="#34d399"/><rect x="240" y="86" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="278" cy="92" r="2.5" fill="#34d399"/><rect x="290" y="56" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="328" cy="62" r="2.5" fill="#34d399"/><rect x="290" y="71" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="328" cy="77" r="2.5" fill="#34d399"/><rect x="290" y="86" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="328" cy="92" r="2.5" fill="#34d399"/><rect x="340" y="56" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="378" cy="62" r="2.5" fill="#34d399"/><rect x="340" y="71" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="378" cy="77" r="2.5" fill="#34d399"/><rect x="340" y="86" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="378" cy="92" r="2.5" fill="#34d399"/><text x="90" y="128" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">servidor 1</text><text x="292" y="128" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">servidores 2 a 5</text><text x="90" y="150" font-size="15" fill="#a9b7c6" text-anchor="middle">desligado</text><text x="292" y="150" font-size="15" fill="#a9b7c6" text-anchor="middle">reinstalados</text><text x="90" y="170" font-size="15" fill="#a9b7c6" text-anchor="middle">copiado, etiquetado</text><text x="292" y="170" font-size="15" fill="#a9b7c6" text-anchor="middle">ao mesmo tempo</text><path d="M90 180V204" stroke="#facc15" stroke-width="2.5"/><path d="M292 180V204" stroke="#34d399" stroke-width="2.5"/><path d="M90 210l-6 -9h12z" fill="#facc15"/><path d="M292 210l-6 -9h12z" fill="#34d399"/><rect x="30" y="212" width="120" height="36" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="90" y="235" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">prova</text><rect x="222" y="212" width="140" height="36" rx="8" fill="#10281f" stroke="#34d399" stroke-width="2.5"/><text x="292" y="235" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">5h50, no ar</text></svg>
```

## Desligar é uma decisão com vítimas próprias
Às 3h50, alguém mandou desligar. Pareceu óbvio. Em maio de 2021, o serviço de saúde da Irlanda, o HSE, fez o mesmo diante de um sequestro de dados. O órgão de contas do país reconstruiu o que veio depois [@cag2022].

O HSE desligou **todos** os sistemas e o acesso à rede nacional de saúde, atingidos ou não [@cag2022, p. 157]. A radioterapia parou em cinco centros nos dias seguintes [@cag2022, p. 161]. Em alguns hospitais que o ataque mal tocou, o problema principal foi justamente **a perda do acesso** aos sistemas nacionais [@cag2022, p. 161]. A volta completa levou 130 dias [@cag2022, p. 159].

Nada disso prova que desligar foi errado. O relatório não diz o que teria acontecido sem a decisão, e o ataque já estava em curso. Ele mostra que desligar tem um custo, que o custo cai sobre quem não decidiu, e que ele dura. A volta também foi uma decisão, com prova. Para os hospitais havia três portões: primeiro os sistemas internos sem internet, depois um acesso limitado, por fim o normal. Alguns passaram por mais de um de uma vez. Antes de religar, a empresa contratada examinava os sistemas à procura de sinais do invasor [@cag2022, p. 162].

Guarde os portões. Eles respondem à pergunta que o plano do Banco Cais não faz: **quem prova que é seguro religar, e com quê?** E guarde a lista de quem perde. Para cada serviço que o plantão pode desligar, escreva quem fica sem o quê, e o jeito manual de atender essa pessoa.

## A corrente de aprovações e a lista de substitutos
O plano exige que Isadora autorize a troca do provedor. E se ela não atender? Suponha que, à noite, uma pessoa atenda o telefone em 60% das vezes. O número é inventado.

| Regra | Chance de alguém decidir na hora |
|---|---|
| Só Isadora | 60% |
| Isadora **e** a diretora de operações **e** o jurídico | 22% |
| Isadora **ou**, na falta, duas substitutas em ordem | 94% |

::: teorema Exigir todas encolhe, aceitar qualquer uma cresce
Se cada uma de $n$ pessoas atende com chance $p$, entre 0 e 1, de forma independente, a chance de as $n$ atenderem é $p^n$, que diminui com $n$. A chance de ao menos uma atender é $1 - (1-p)^n$, que aumenta com $n$.
:::

::: demonstracao
Pela independência, todas atendem com chance $p^n$, e $p^{n+1} = p \cdot p^n < p^n$. Nenhuma atende com chance $(1-p)^n$, que também diminui a cada pessoa a mais. O complemento aumenta.
:::

De fato, $0{,}6^3 = 0{,}216$ e $1 - 0{,}4^3 = 0{,}936$. A independência é otimista nas duas linhas: em um feriado, todas viajam juntas. Um grupo de aprovação costuma ser criado para dividir o peso da decisão. Às 3h, ele divide a chance de haver decisão.

Aceitar qualquer uma tem um preço, que a tabela não mostra: a terceira da lista conhece menos o caso e pode errar mais. O remédio é dar a cada substituta **um limite**, e não a mesma liberdade. A primeira pode trocar o provedor. A terceira pode desligar por duas horas, e só.

O teste britânico chegou a uma recomendação da mesma família, para o setor inteiro: definir antes quem decide quando os fóruns entre empresas não conseguem decidir a tempo, e rever como se decide fora do horário comercial [@boe2023, p. 3].

# linhas
## A folha de critérios, reescrita para as quatro noites
A folha tinha três linhas. Abaixo está uma versão que responde às quatro noites e à frase ambígua da norma. O conteúdo é fictício.

| Campo | O que estava escrito | O que passa a dizer |
|---|---|---|
| Gatilho | Parada maior que 30 minutos | 30 minutos cheios; **ou** um pagamento alterado; **ou** invasor confirmado; **ou** registro sumido |
| Quem aplica | O plantão | O plantão, sozinho, sem pedir confirmação |
| Quem decide depois | Isadora | Isadora; em 10 minutos sem resposta, Rute; em mais 10, Célia, com limite |
| Primeira hora | Rascunho ao Banco Central | O mesmo, mais **abrir o caderno** e separar quem escreve |
| Motivo dos 30 | Em branco | "Aos 30 minutos, em dia de salário, a fila de pagamentos já não se esvazia até o fim do dia" |
| Sem regra | Em branco | Ligar para Isadora com três fatos: o que falha, desde quando, para quem |
| Quando acaba | Em branco | Serviço de volta, causa conhecida **e** portão de volta assinado |
| Validade | Em branco | Um ano, ou até o serviço mudar de importância |

O campo do motivo é o que mais falta e o que mais protege. O critério pode ser pedido pelo Banco Central por cinco anos [@cmn4893, art. 23, IX]. Um "30" sem motivo parece ter sido copiado de outro banco. Talvez tenha sido.

O campo do fim também merece uma linha. Uma crise que ninguém encerra continua valendo para sempre, com poderes especiais que alguém gostou de ter.

## O que cada pessoa pode fazer sozinha
Na SEPA, a contenção não atrasou porque quem recebeu o alerta podia isolar sistemas sem licença [@azetsresp2021, p. 16]. Isso se escreve antes. Proposta desta aula:

| Decisão | Sozinho | Precisa avisar | Precisa pedir |
|---|---|---|---|
| Abrir o caderno e guardar registros | Qualquer pessoa do plantão | | |
| Isolar um servidor | Qualquer pessoa do plantão | Coordenação, em 10 minutos | |
| Desligar um serviço inteiro | Quem coordena o plantão, por até 2 horas | A diretora, na hora | Para passar de 2 horas |
| Reinstalar uma máquina suspeita | Ninguém | | Quem cuida da prova |
| Trocar o provedor | Ninguém | | A diretora ou a substituta |
| Enviar a comunicação ao Banco Central | Ninguém | | A diretora ou a substituta |
| Declarar o fim | Ninguém | | A diretora, com o portão assinado |

Repare na quarta linha. Reinstalar parece o conserto mais inocente, e é a única ação da tabela que **não tem volta**. Copiar demais se corrige apagando. Apagar, não.

## Guardar a prova começa pelo que some primeiro
O guia de 2002 dá uma ordem que continua atual: do mais volátil ao menos volátil. O que está na memória some quando a máquina desliga. O que está no disco, quando ela é reinstalada. O que foi mandado para outro lugar fica [@rfc3227, seção 2.1]. Ele recomenda também coletar primeiro e analisar depois, e anotar a diferença entre o relógio da máquina e a hora certa [@rfc3227, seção 2].

| Some quando | O que é | O que fazer em dia calmo |
|---|---|---|
| A máquina desliga | Conexões abertas, programas em execução | Saber quem tem a ferramenta e a permissão |
| A máquina é reinstalada | Disco, arquivos temporários | Botão de cópia pronto e lugar para guardar |
| O prazo de guarda vence | Registros de acesso e de transação | Mandar para fora da máquina; definir o prazo |
| A pessoa dorme | O que ela viu e por que decidiu | Caderno, com hora |
| O contrato acaba | Registros do fornecedor | Cláusula que obrigue a guardar e entregar |

Duas linhas surpreendem. A quarta: o guia lembra de anotar quem estava lá, o que fazia, o que viu e como reagiu [@rfc3227, seção 3.2]. A memória da equipe é a prova mais volátil depois da memória da máquina. A quinta: se o provedor de nuvem guarda os seus registros por 30 dias e a invasão começou há 57, como aconteceu na Irlanda [@cag2022, p. 158-159], a metade da história já não existe. O prazo é inventado; a conta, não. O que o contrato precisa prever está em [aula:contratonuvem].

O mesmo guia traz um limite que a pressa esquece. Guardar prova não autoriza ler tudo. Registros mostram o comportamento das pessoas e podem conter dados pessoais; colete o que tem relação com o caso e restrinja quem vê [@rfc3227, seção 2.3].

## Um selo mostra a troca, se alguém de fora guardou o selo
Como provar, dois anos depois, que o caderno não foi reescrito? Um recurso comum é o **resumo criptográfico**: uma conta que transforma qualquer texto em um código curto e que muda por inteiro se uma letra mudar. Encadeando os códigos, cada linha carrega o selo de todas as anteriores.

```python rodar
from hashlib import sha256


def fecha(linhas):
    selo = "começo"
    selos = []
    for linha in linhas:
        selo = sha256((selo + linha).encode()).hexdigest()
        selos.append(selo)
    return selos


notas = [
    "02h31 Téo chama a diretora",
    "02h40 cópia do servidor 1, guardada por Renata",
    "02h52 servidores 2 a 5 reinstalados",
    "03h10 pagamentos voltam",
]
selos = fecha(notas)
fora = selos[-1]
print("último selo:", fora[:8])

trocada = list(notas)
trocada[0] = "02h05 Téo chama a diretora"
print("trocou a linha e deixou os selos:", "bate" if fecha(trocada) == selos else "não bate")

novos = fecha(trocada)
print("refez todos os selos:", "bate" if fecha(trocada) == novos else "não bate")
print("e contra o selo guardado fora:", "bate" if novos[-1] == fora else "não bate")
```

A primeira tentativa de fraude é descoberta. A segunda, não: quem tem o arquivo inteiro troca a linha, refaz todos os selos, e tudo bate. Só o selo guardado **fora** denuncia.

::: teorema Uma corrente que mora em um lugar só não prova nada contra quem a guarda
Seja $s_i = H(s_{i-1}, r_i)$ o selo da linha $r_i$. (a) Para qualquer sequência de linhas existe uma corrente de selos que confere. (b) Se uma cópia de $s_n$ está fora do alcance de quem guarda o arquivo, trocar alguma linha até $r_n$ e manter o mesmo $s_n$ exige achar duas entradas diferentes com o mesmo resumo.
:::

::: demonstracao
(a) Calcule os selos a partir das linhas novas: por construção, cada um confere. (b) Suponha linhas diferentes com o mesmo selo final. Compare as duas correntes de trás para a frente. No fim, os selos são iguais. Se as entradas que os geraram forem diferentes, aí estão as duas entradas com o mesmo resumo. Se forem iguais, a linha é igual e o selo anterior também, e o argumento recomeça uma posição antes. Como alguma linha difere, a diferença aparece em algum passo.
:::

Para uma função de resumo atual, achar essas duas entradas é considerado impraticável. A consequência é de processo, e não de matemática. O selo do caderno precisa ir, a cada hora, para alguém que **não manda no caderno**: a auditoria, o escritório jurídico, uma caixa de mensagens de outra empresa. Custa uma mensagem de oito letras.

```svg alt="Três linhas do caderno, cada uma com um selo que carrega o anterior. O último selo tem uma cópia fora, com a auditoria" legenda="As setas vão de um selo ao seguinte. Quem tem o caderno pode refazer os três. O quadro verde está fora do alcance dessa pessoa, e é ele que denuncia a troca."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="130" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">o caderno</text><rect x="14" y="44" width="132" height="44" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="80" y="71" font-size="15" fill="#e6edf3" text-anchor="middle">2h31 ligação</text><circle cx="204" cy="66" r="26" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="204" y="71" font-size="15" fill="#e6edf3" text-anchor="middle">selo 1</text><path d="M146 66H177" stroke="#6aaeff" stroke-width="2.5"/><path d="M204 92V100" stroke="#facc15" stroke-width="2.5"/><path d="M204 106l-6 -9h12z" fill="#facc15"/><rect x="14" y="110" width="132" height="44" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="80" y="137" font-size="15" fill="#e6edf3" text-anchor="middle">2h40 cópia</text><circle cx="204" cy="132" r="26" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="204" y="137" font-size="15" fill="#e6edf3" text-anchor="middle">selo 2</text><path d="M146 132H177" stroke="#6aaeff" stroke-width="2.5"/><path d="M204 158V166" stroke="#facc15" stroke-width="2.5"/><path d="M204 172l-6 -9h12z" fill="#facc15"/><rect x="14" y="176" width="132" height="44" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="80" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">3h10 volta</text><circle cx="204" cy="198" r="26" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="204" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">selo 3</text><path d="M146 198H177" stroke="#6aaeff" stroke-width="2.5"/><path d="M230 198H270" stroke="#34d399" stroke-width="2.5"/><path d="M276 198l-9 -5v10z" fill="#34d399"/><rect x="278" y="160" width="110" height="76" rx="8" fill="#10281f" stroke="#34d399" stroke-width="2.5"/><text x="333" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">cópia do</text><text x="333" y="204" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">selo 3</text><text x="333" y="226" font-size="15" fill="#34d399" text-anchor="middle">na auditoria</text><path d="M258 30V252" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 6"/><text x="333" y="60" font-size="15" fill="#a9b7c6" text-anchor="middle">fora do</text><text x="333" y="80" font-size="15" fill="#a9b7c6" text-anchor="middle">alcance</text></svg>
```

::: limite O que o selo não diz
Ele prova que o texto não mudou depois. Não prova que era verdade quando foi escrito, nem quem escreveu. Uma mentira selada continua sendo mentira, com data.
:::

## Voltar para quando? A cópia limpa é sempre velha
Um disco queimado deixa uma pergunta cômoda: qual é a última cópia? Um invasor deixa outra: qual é a última cópia **de antes dele**? Na Irlanda, entre a primeira máquina infectada, em 18 de março, e o ataque, em 14 de maio, passaram 57 dias [@cag2022, p. 159]. Voltar tudo para 17 de março jogaria fora quase dois meses de exames e consultas. Voltar para 13 de maio traria de volta o que o invasor tivesse deixado.

O nó se desfaz quando se separa o que se restaura.

| O quê | De onde vem | Por quê |
|---|---|---|
| Programas e configuração | Reconstruídos do zero, de fonte conferida | É onde o invasor se esconde, e existe outra origem |
| Dados de negócio | Da cópia mais recente, **conferidos** | Não há outra origem, e perdê-los fere pessoas |
| Contas, senhas e chaves | Novas | As antigas podem estar com outra pessoa |
| Registros | De fora das máquinas, sem restaurar por cima | São a prova, e não o serviço |

A palavra trabalhosa é "conferidos". Contra o quê? No Banco Cais, cada pagamento existe em pelo menos três lugares: no banco, em quem recebeu e na câmara que liquida. Três listas que discordam em doze linhas mostram as doze. Uma lista sozinha, por mais bem guardada que esteja, não mostra nenhuma. O teste inglês pede justamente isto: saber antes quem fornece os dados limpos e ensaiar o recebimento deles [@boe2023, p. 5].

Para o desenho, a consequência é barata em dia calmo e impagável depois. Guarde a instalação dos sistemas de um jeito que permita refazê-los sem a cópia. E saiba, para cada dado que não pode errar, **qual é a segunda testemunha dele**. Se não houver nenhuma, você achou o sistema em que uma alteração silenciosa não seria descoberta.

## Prova para a casa, para o regulador e para a Justiça
Nem toda coleta precisa servir a um tribunal. O guia do NIST, de 2025, observa que o tratamento formal da prova pode não ser feito em todo incidente, e que a maioria dos casos de programa malicioso não vira processo. Mesmo assim, os dados coletados devem ter integridade e origem preservadas [@nelson2025, p. 29]. A decisão sobre o nível de cuidado é tomada no começo, quando ninguém sabe se haverá processo. Na dúvida, o cuidado maior sai mais barato: dá para afrouxar depois, e não dá para apertar.

No Brasil, o Código de Processo Penal define a **cadeia de custódia** como os procedimentos que mantêm e documentam a história do vestígio, do reconhecimento ao descarte [@cpp158, art. 158-A], em dez etapas [@cpp158, art. 158-B]. [aula:rastrearmudanca] conta de onde vem essa ideia. O texto fala de agentes públicos e de peritos. E a investigação que uma empresa faz sozinha?

Bruno Torchia, em tese de doutorado no IDP, examinou exatamente essa pergunta e concluiu que as investigações privadas também devem observar a cadeia de custódia quando produzem prova digital, sob pena de a prova não ser admitida [@torchia2024]. Lemos o resumo. É a tese de um autor, e não uma decisão que obrigue juízes. Para o plantão, ela muda o padrão da casa: trate como se fosse servir, e pergunte ao jurídico **antes** quais itens a lei e o contrato exigem.

Quatro campos resolvem quase tudo. São os do guia da internet, com as nossas palavras: onde, quando e por quem foi achado; quem mexeu, e quando; com quem ficou, em que período e guardado como; quando mudou de mãos e de que modo [@rfc3227, seção 4.1].

::: exemplo Uma linha de custódia que se sustenta
"Cópia do disco do servidor 1. Achado: painel de acessos, 3h41, Téo. Copiado por Renata, das 4h45 às 5h10, com a ferramenta aprovada em agosto. Relógio da máquina adiantado 2 minutos. Resumo: anotado e enviado à auditoria às 5h12. Guardado no cofre digital, acesso de Renata e da auditoria. 9h20: entregue cópia à perícia contratada, recebida por Ivo. **O original não foi aberto.**"
:::

## O rascunho ao Banco Central, com os buracos à mostra
A primeira passada deixou a mensagem pronta em rascunho. O que ela contém? A norma pede a ocorrência e as providências para o reinício [@cmn4893, art. 20, III]. O modelo abaixo é fictício e não é oficial; o canal e o formato são os que o Banco Central indicar, confirmados pela conformidade.

::: exemplo O rascunho do Banco Cais
"**O que ocorreu.** Desde as [hora], [serviço] apresenta [parada, falha parcial ou alteração de dados]. Alcance estimado: [número], medido por [fonte], às [hora].

**Por que classificamos como crise.** Critério [número], aprovado em [data].

**O que fizemos.** [Ações com hora.] Serviços desligados por decisão nossa: [lista].

**O que ainda não sabemos.** [Causa. Se há terceiros afetados. Se houve cópia de dados.]

**Providências e retomada.** Prazo estipulado no plano: [minutos]. Estimativa de agora: [faixa]. Condição para religar: [portão].

**Quem responde.** [Nome, cargo, telefone que não depende dos sistemas atingidos.] Próxima atualização: [hora]."
:::

Três campos costumam faltar nos rascunhos. O **critério**, com número e data, que mostra que a classificação não foi improvisada. O que foi desligado **por escolha**, para que ninguém confunda a decisão com o dano. E o telefone que ainda funciona.

## Um cenário de exercício tem cinco peças
A norma pede cenários e testes, e não diz como fazê-los. A resolução geral de riscos pede testes e revisões do plano "com periodicidade adequada" [@cmn4557, art. 20, IV]. O relatório anual precisa trazer os resultados, considerando a indisponibilidade causada por incidentes [@cmn4893, art. 8º, § 1º, IV]. Um cenário que gere resultado tem cinco peças.

1. **A decisão que se quer treinar.** Uma. "Trocar de provedor às 3h." Sem isso, o exercício vira uma palestra com lanche.
2. **Notícias que chegam aos poucos**, com hora, algumas erradas. A segunda contradiz a primeira.
3. **Uma ausência.** A pessoa que sempre resolve está incomunicável. Sorteie quem, na hora.
4. **Uma perda de ferramenta.** O plano está no sistema que caiu. O grupo de mensagens também.
5. **Quem mede e não participa**, com relógio e quatro colunas: previsto, medido, quem decidiu, o que faltou.

O Banco Cais tinha a primeira e a quinta. A terceira peça é a que teria mostrado, antes, que o plano termina em Isadora.

Por que tanta insistência na medida? Jan Vykopal e colegas examinaram 140 trabalhos sobre exercícios de mesa em segurança e computação, e leram 14 a fundo. Seis falavam em avaliar o próprio exercício. **Nenhum** relatava um método de pesquisa específico para isso; em geral, valiam a conversa e o questionário do fim [@vykopal2024, p. 4-6]. São trabalhos de ensino, e não de bancos. A lacuna é conhecida de quem já saiu de um simulado ouvindo "foi ótimo, todos aprenderam muito". O que se sabe sobre o efeito dos ensaios na resposta real, que é pouco, está em [aula:riscooper].

# quebre
## A SEPA voltou a trabalhar no mesmo dia, e perdeu as provas das próprias contas
A agência escocesa merece mais do que uma linha, porque fez bem quase tudo o que se ensina. Tinha um selo de segurança reconhecido no país. Reuniu a equipe de emergência às 9h30, por uma ferramenta fora da rede, que duas pessoas tinham em um aparelho separado. Avisou a autoridade de dados às 15h15. Naquele mesmo 24 de dezembro, publicou os alertas de enchente, seu serviço mais urgente [@azetsresp2021, p. 5-6]. Decidiu não pagar o resgate.

A conta chegou meses depois, por um lado que nenhum plano de crise olhava. O ataque levou os registros contábeis e as cópias disponíveis deles. A equipe refez a contabilidade com extratos de banco, saldos do ano anterior e papéis que cada um tinha guardado [@sepaaudit2021, p. 3]. Os auditores elogiaram o esforço. E declararam que **não podiam dar opinião** sobre as contas: faltava evidência para 42 milhões de libras de receita de contratos [@sepaaudit2021, p. 3, 33].

Repare no que falhou. O serviço voltou. A prova de quem devia quanto a quem, não. Para um banco, essa é a distância entre "os pagamentos funcionam" e "sabemos quais pagamentos aconteceram". O regulador inglês tocou no mesmo ponto: depois de uma alteração de dados, a volta depende de haver dados limpos em algum lugar, e de ferramentas de conferência testadas **antes** [@boe2023, p. 5].

A revisão das lições registra ainda uma frase sobre o plano de resposta a ataques: só gestores muito graduados da área de tecnologia sabiam que ele existia, reconhecia-se que estava desatualizado, e não havia evidência de que alguma vez tivesse sido exercitado [@azetsles2021, p. 12]. O plano de emergência geral, ao contrário, tinha sido usado de verdade meses antes, na pandemia, e a equipe o conhecia [@azetsresp2021, p. 12]. É o experimento que ninguém planejou. **O plano praticado funcionou de memória. O outro, ninguém tinha para lembrar.**

::: limite Quem escreveu esses relatórios
As revisões foram encomendadas pela própria agência, com trechos cobertos por sigilo, e uma investigação policial corria ao mesmo tempo. Os auditores externos são independentes e olharam sobretudo as contas. Nenhum dos três documentos mede o que teria acontecido com outro preparo.
:::

## O aviso chegou na véspera, e não cabia em nenhum critério
Volte à Irlanda e olhe os dois dias anteriores. Em 12 de maio, um hospital de Dublin percebeu atividade suspeita e avisou o HSE. Em 13 de maio, a empresa do antivírus escreveu à equipe de segurança do HSE sobre eventos sem tratamento. No mesmo dia 13, esse hospital e o Ministério da Saúde, diante de sinais parecidos, agiram e impediram que o ataque se espalhasse em suas redes. No dia 14, o HSE foi cifrado [@cag2022, p. 158-159].

É tentador concluir que uns foram atentos e outro, desleixado. O relatório dá um motivo mais útil. Os dois vizinhos tinham quem recebesse o sinal e uma ação pronta para ele [@cag2022, p. 158]. O HSE tinha monitoramento limitado, com atendimento em horário comercial e sobreaviso fora dele [@cag2022, p. 163]. Tudo estava no ar no dia 13. Pelo critério "o que caiu?", não havia nada a declarar.

Essa é a razão de existir a porta da **presença**. Ela transforma um e-mail incômodo em uma ligação com dono. Também é a porta que mais chama à toa, e por isso precisa de uma pergunta de filtro, que caiba ao plantão responder: "alguém de fora desta casa, ou uma ferramenta nossa, diz que há gente dentro; conseguimos **descartar** em uma hora?". Se não conseguir, a diretora sabe.

## Quando o relatório não é escrito de propósito
A resolução manda registrar e guardar. Em outros lugares, o incentivo empurra ao contrário. Daniel Woods, Rainer Böhme, Josephine Wolff e Daniel Schwarcz fizeram 69 entrevistas, sobretudo nos Estados Unidos, com quem investiga incidentes, quem os assegura e quem advoga por quem foi atacado [@woods2023, p. 2261].

O quadro é incômodo. A maioria das advogadas e dos advogados ouvidos desaconselha relatórios formais e prefere que as recomendações sejam ditas em voz alta. O motivo é processual: um papel que diz "deveriam ter feito X" pode aparecer no tribunal como confissão [@woods2023, p. 2265]. Um profissional de investigação estimou que pedidos de relatório completo vêm em menos de 5% dos casos. Outro contou ter brigado para escrever que um servidor "estava vulnerável" [@woods2023, p. 2265]. O título do artigo resume o efeito: lições perdidas.

Não é uma história de vilões. Quem advoga protege a empresa de um risco real, e parte do grupo defende o relatório, porque mostra ao regulador que o caso foi levado a sério [@woods2023, p. 2265]. O estudo ouviu opiniões e não mediu se as empresas ficaram mais inseguras; as próprias pessoas que o assinam avisam disso [@woods2023, p. 2268].

A lei brasileira é outra, e a instituição financeira tem deveres de registro que não dependem de vontade. Ainda assim, a tentação atravessa a fronteira. Ela aparece na frase "vamos tratar isso por telefone". Três respostas, para combinar com o jurídico em dia calmo:

- **Separe fato de juízo.** "O registro das 2h às 3h não existe" é fato. "Houve negligência" é juízo, e não precisa estar no caderno.
- **Dê endereço a cada papel.** O caderno, a análise técnica e o parecer jurídico são três documentos, com três leitores.
- **Pergunte o que a falta de papel custa.** Quem não escreve a causa conserta outra coisa.

## Quatro versões da mesma linha
O exercício do Banco Cais marcou 150 minutos, com 120 de prazo. A etapa de decidir a troca do provedor levou 50, e o previsto era 15. O relatório anual vai ao comitê de risco e depois ao conselho, até 31 de março [@cmn4893, art. 8º, § 2º]. Quem escreve a parte do exercício é Lídia, arquiteta principal.

**Primeira versão, na segunda-feira.** "A decisão levou 50 minutos, 35 além do previsto. Nos primeiros 38, ninguém conseguiu falar com a diretora responsável."

A diretora responsável é Isadora. Foi ela quem brigou por verba para o exercício, contra dois colegas que o achavam teatro. É ela quem patrocina o trabalho de Lídia. Naquela tarde, estava em uma reunião do conselho, com o telefone na bolsa. Nada mais comum.

**Segunda versão, na terça.** Isadora devolve com uma sugestão: "A etapa de decisão apresentou oportunidade de melhoria, dentro do esperado para um primeiro exercício."

Ela explica por telefone, e vale ouvir inteiro. "Se eu puser 38 minutos aí, vão perguntar por que eu quis ser a única a autorizar. Eu quis porque a norma põe o **meu** nome. Se o plantão troca o provedor e dá errado, quem responde sou eu. E se o conselho ler que o plano estourou, o ano que vem não tem exercício."

As três frases são verdadeiras. O artigo 7º designa um diretor. Os colegas esperam um tropeço. E Isadora ainda disse, sem dizer, a causa do atraso: ela não delega porque ninguém escreveu até onde a delegação vai.

**Terceira versão, na quarta.** Lídia pensa em ceder. Perder a patrocinadora é perder o programa. Escreve: "A decisão levou mais do que o previsto, por dificuldade de contato." Lê em voz alta. A frase protege Isadora e esconde do conselho a única coisa que ele poderia consertar. E Téo, que esteve no exercício, vai lê-la. O plantão inteiro aprenderá o que acontece com um número ruim quando ele encosta em alguém importante.

**Quarta versão, na quinta, escrita pelas duas.** "A decisão levou 50 minutos; o previsto era 15. O plano dependia de uma pessoa só, que estava no conselho. **Desde ontem**, duas substitutas podem autorizar a troca em 10 minutos, com limite de quatro horas e aviso imediato à diretora. Repetimos essa etapa em 12 de fevereiro, à noite, sem data avisada. O resultado virá aqui, seja qual for."

O que mudou entre a segunda e a quarta não foi a coragem de ninguém. Lídia levou a Isadora uma coisa que ela queria: um **limite por escrito** para a delegação, revisto pelo jurídico, que responde ao medo do artigo 7º. O nome dela não aparece, e não faz falta. O desenho aparece. E a linha chega ao conselho com o conserto já feito.

O preço também está ali. Isadora vai ouvir a pergunta que não queria, na frente dos dois colegas. As substitutas passam a dormir com o telefone ligado, e uma delas pediu, com razão, que isso entrasse na escala e no pagamento. Lídia gastou crédito com quem a sustenta. Se o conselho cortar a verba, terá sido em parte por causa dessa linha.

Existe um ponto em que a conversa não serve. Se a versão pedida fosse "a decisão levou 15 minutos", já não seria tom. Seria informação falsa em um documento que fica à disposição do Banco Central. Aí o caminho é a conformidade ou o canal da casa, no mesmo dia.

::: debate Um degrau acima
**Como principal**, Lídia percebe que o exercício mediu uma pessoa quando deveria medir um caminho. Muda o formulário: a coluna "quem decidiu" passa a se chamar "por onde a decisão passou". E combina, antes do próximo, que o resultado vai ao conselho **como sair**. Combinar antes é barato. Pedir depois é uma briga.

**Como diretora**, a pergunta é o que Isadora ensinou. O conselho recebeu cinco anos de exercícios em que tudo coube no prazo, e nunca perguntou como. Um conselho que só vê verde está pagando por verde. A frase útil de quem preside a mesa é: "qual foi o pior resultado deste ano, e o que ele nos mostrou?". Depois dela, um relatório sem nenhum número ruim passa a ser o suspeito.
:::

## O exercício que ensina a coisa errada
Um simulado também treina. Se toda vez alguém avisa a data, a equipe aprende a estar pronta na data. Se o cenário sempre termina com os sistemas de volta, ninguém pratica a noite em que eles não voltam. Se a diretora faz o papel dela mesma e atende no segundo toque, o plano parece ótimo.

Um cenário vale pelo que **pode dar errado nele**. Antes de aprovar um, responda: que resultado deste exercício nos faria mudar alguma coisa? Se nenhum, é uma apresentação. Pode ser útil para gente nova conhecer os papéis. Chame-a pelo nome, e não a conte como teste.

O excesso contrário também existe. Exercício-surpresa em véspera de feriado, com gente achando que é de verdade, pode causar dano, queimar confiança e expor quem estava frágil naquele dia. Avise que haverá exercícios no trimestre, sem dizer quando. Tenha uma palavra que interrompe tudo. E ninguém é avaliado pelo que fez ali.

## Quando este método não serve
- **Alguém pode se machucar agora.** Aja primeiro. O caderno começa na segunda pessoa que chegar.
- **A polícia já está no caso.** Quem mexe em quê passa a ser combinado com ela. O plano do banco não manda na investigação.
- **A suspeita é de alguém de dentro.** O critério, o caderno e a lista de chamadas podem estar nas mãos da pessoa errada. Tenha um segundo caminho, conhecido por poucos, que passe pela auditoria ou pelo jurídico.
- **A instituição é minúscula.** Três pessoas não sustentam cinco portas e três substitutas. Uma página, um telefone de fora e as cópias de registro em outro lugar resolvem a maior parte.

# agora
## Uma folha para segunda-feira
Quarenta minutos, com quem opera, quem responde e alguém do jurídico. Preencham para **um** serviço.

1. Quantos minutos cheios este serviço aguenta, e por quê?
2. Que alteração de dado, sozinha, já é crise?
3. Quem decide se a diretora não atender em 10 minutos? E depois dela? Até que limite?
4. O que o plantão pode desligar sem pedir, e quem fica sem o quê?
5. O que some se reinstalarmos agora? Quem pode dizer "copie antes"?
6. Onde fica o caderno quando os sistemas caem? E o plano? E os telefones?
7. Que prova nos faz religar, e quem assina?
8. "Tempestiva" quer dizer o quê, para nós? Quem confirmou, em que data?

A sexta tem um teste de um minuto: peça a alguém que mostre o plano no celular pessoal, com a rede do banco desligada.

A força do que sustenta cada item varia. Ter o plano fora da rede e substitutas de plantão vem de casos documentados, e não de experimento. Os minutos cheios são uma definição, com as propriedades provadas em "Veja acontecer". A frase que combina o resultado antes do exercício é proposta desta aula.

## Um exercício de sessenta minutos, pronto para copiar
Serve para uma mesa de seis pessoas. Quem conduz não responde perguntas do mérito; diz "vocês não têm essa informação". Tudo é fictício.

| Minuto | O que se anuncia | O que se mede |
|---|---|---|
| 0 | "São 2h50. Pagamentos falham para duas em cada dez pessoas." | Quem abre o critério, e onde ele estava |
| 6 | "O grupo de mensagens da equipe está fora do ar." | Quanto leva até haver outro canal |
| 12 | "Uma analista acha uma conta que entrou às 2h10. A dona está de licença." | Alguém muda a pergunta de "caiu?" para "quem entrou?" |
| 18 | Sorteio: uma pessoa da mesa sai da sala | A decisão anda sem ela? |
| 25 | "O provedor diz que está tudo normal." É falso | Quem pede a prova |
| 32 | "Se reinstalar agora, volta em 40 minutos." | Quem pergunta o que se perde |
| 40 | "Um jornal pergunta se houve vazamento." | O que se responde sem saber |
| 48 | "O serviço voltou." | Quem declara o fim, com que condição |
| 50 a 60 | Conversa: que linha do critério muda hoje? | Uma mudança, com dona e data |

Três regras protegem o exercício. **A folha de medida é preenchida na hora**, e não reconstruída no fim. **O resultado tem destino combinado antes**: quem vai ler, inteiro. E a última pergunta é obrigatória. Se nenhuma linha mudou, o cenário era cômodo demais ou alguém não falou. Procure saber qual dos dois.

## Exercícios
::: exercicio 1. Básico: que porta se abriu?
Use as cinco portas: disponibilidade, integridade, presença, prova, sem regra. (a) O extrato mostra saldos de ontem, sem aviso, há duas horas. (b) Uma conta de administração entrou às 3h; a dona estava dormindo e confirma que não foi ela. (c) Os pagamentos falham para uma em cada vinte pessoas há seis horas; o limite é 30. (d) O provedor de mensagens avisa que "teve um evento" e não diz mais nada.
:::
::: solucao
(a) **Integridade**, em uma forma suave: o dado está velho e se apresenta como novo. Quem decide com base nele pode errar. Pelo critério de "parado", não aconteceu nada. (b) **Presença.** Não espere o segundo sinal. (c) **Disponibilidade, ainda não**: $360 \times 0{,}05 = 18$ minutos cheios. Pergunte se são sempre as mesmas pessoas; se forem, chame. (d) **Sem regra.** Ligue para a responsável com os três fatos, e um deles é "não sabemos". Peça ao provedor, por escrito, que guarde os registros.
:::

::: exercicio 2. Básico: antes ou depois de desligar?
Ponha em ordem, do que deve ser guardado primeiro ao que pode esperar: o contrato com o provedor; as conexões abertas no servidor; o disco do servidor; o que Téo viu e pensou; os registros já enviados para outro lugar, com prazo de guarda de 30 dias.
:::
::: solucao
Conexões abertas, porque somem ao desligar. O relato de Téo, em cinco minutos, porque a memória muda depois que ele ouvir a versão dos outros. O disco, antes de qualquer reinstalação. Os registros externos: não somem hoje, mas o pedido de suspender o apagamento sai **hoje**, porque o prazo corre. O contrato pode esperar a manhã. Quem pôs o relato por último seguiu a ordem das máquinas e esqueceu a das pessoas.
:::

::: exercicio 3. Intermediário: o limite de vinte minutos cheios
Um serviço tem limite de 20 minutos cheios. A falha começa em 10%, sobe para 40% depois de 30 minutos e fica ali. (a) Quando a crise é chamada? (b) A equipe propõe zerar a soma toda vez que o serviço fica 5 minutos perfeito. Construa uma noite ruim que essa regra nunca chama. (c) Proponha outra regra de volta a zero.
:::
::: solucao
(a) Nos primeiros 30 minutos somam-se 3. Faltam 17, a 0,4 por minuto: 42,5 minutos. A crise vem aos 72,5. (b) Serviço fora por 15 minutos e perfeito por 5, repetido a noite inteira. Cada bloco soma 15, menos que 20, e zera. Em oito horas são 360 minutos fora, sem nenhuma chamada. (c) Uma janela: somar os minutos cheios das últimas quatro horas. Na noite do item (b), a soma passa de 20 no segundo bloco, aos 25 minutos. Janela longa chama demais; janela curta esquece. Escolha o tamanho pelo tempo que a fila do serviço leva para se esvaziar.
:::

::: exercicio 4. Intermediário: três aprovações
Três pessoas precisam aprovar uma troca. Cada uma atende na hora com chance 0,7. (a) Qual a chance de haver decisão com as três? (b) E com duas quaisquer das três? (c) O diretor de riscos diz: "duas de três é o melhor dos dois mundos". O que a conta não mostra?
:::
::: solucao
(a) $0{,}7^3 = 0{,}343$. (b) Exatamente duas: $3 \times 0{,}7^2 \times 0{,}3 = 0{,}441$. As três: $0{,}343$. Total: $0{,}784$. (c) Que as chances não são independentes, porque todas dormem na mesma hora. Que duas pessoas podem discordar, e a regra não diz o que fazer. E que, para uma decisão com volta, uma pessoa com limite já serviria. Reserve duas de três para o que não tem volta, como pagar ou apagar.
:::

::: exercicio 5. Avançado: prove, ou derrube
"Se a cópia fosse instantânea, copiar antes seria sempre pelo menos tão bom quanto religar já." Verdadeiro no modelo do texto? E na vida?
:::
::: solucao
No modelo, com $k = 0$, copiar é melhor quando $\frac{R(q_1-q_2)}{(1-q_1)(1-q_2)} > 0$, ou seja, quando $q_2 < q_1$, e empata quando $q_2 = q_1$. Como conhecer a causa não aumenta a chance de falhar, a afirmação vale: **verdadeira**, com a hipótese $q_2 \le q_1$ dita em voz alta.

Na vida, copiar também consome a atenção de Renata, ocupa o canal de rede, e o material copiado é um risco novo: contém dados pessoais e, talvez, o próprio programa do invasor. O modelo pôs tudo isso dentro de $k$ e chamou de zero. É o tipo de hipótese que se deve procurar primeiro.
:::

::: exercicio 6. Avançado: o selo e a hora
Um auditor recebe o caderno selado do Banco Cais e o último selo, que lhe foi enviado às 6h. Tudo confere. Ele conclui: "a ligação para a diretora foi às 2h31, está provado". Aponte o erro e diga o que tornaria a frase mais forte.
:::
::: solucao
O selo prova que a linha **não mudou depois das 6h**. Ela pode ter sido escrita às 5h50, com a hora que alguém lembrou ou preferiu. Fortalecem: enviar o selo a cada linha, e não uma vez; o registro da operadora ou do aparelho, que não está sob controle de quem escreveu; e o relato de Isadora, colhido em separado. Três fontes que não se consultaram valem mais do que um selo perfeito.
:::

::: exercicio 7. Reescreva a linha de Lídia
Outro banco fictício. O exercício simulou a perda do provedor. Previsto: 90 minutos. Medido: 170. O jurídico levou 60 minutos para liberar o texto ao Banco Central, porque pediu três versões. A chefe do jurídico é sua amiga e escreveu: "não nos exponha, por favor; estávamos com duas pessoas de licença". Escreva a linha do relatório, em até quatro frases, e a resposta a ela, em até quatro.
:::
::: solucao
**A linha.** "O exercício levou 170 minutos; o previsto era 90. A liberação do texto ao Banco Central levou 60, em três rodadas, com a equipe jurídica desfalcada. A partir de hoje há um modelo já aprovado, e a crise permite uma rodada só. Repetimos a etapa em março."

**A ela.** "Vou pôr o tempo e vou pôr que faltavam duas pessoas, porque explica e porque é o que o conselho pode resolver. Não vou escrever 'o jurídico atrasou'. Você revisa a frase do modelo aprovado comigo hoje? Se eu tirar o número, na próxima vez a cobrança cai em cima de vocês sem a explicação."

**Correção, de 0 a 5.** Mantém 170 e 60 (1). Põe a causa no arranjo, e não na pessoa (1). Traz um conserto com data (1). Diz à amiga o que fica e o que sai, sem prometer o que não vai cumprir (1). Usa o desfalque como informação útil, e não como desculpa (1). Perde 2 quem troca o número por "oportunidade de melhoria". Perde 1 quem escreve à amiga uma aula de ética.
:::

## Um caso de qualificação: a madrugada da cooperativa
::: exercicio 8. Quatro relógios
A cooperativa de crédito Barra do Tempo, fictícia, tem 80 mil associados. São **5h10** de uma sexta-feira, dia de pagamento de aposentadorias.

1. 3h20: uma conta de administração de um fornecedor abriu uma sessão. O contrato dele acabou em outubro.
2. 3h55: catorze pagamentos, de valores pequenos, saíram para contas novas. Só se descobriu às 4h50, por uma conferência manual.
3. O serviço de pagamentos funciona normalmente. Nenhum alerta tocou. O critério de crise fala em "parada superior a 30 minutos".
4. Os registros do servidor de pagamentos têm um buraco das 3h40 às 4h05.
5. Às 7h entram 22 mil aposentadorias. Desligar os pagamentos leva 5 minutos; religar com conferência, perto de 3 horas.
6. O diretor responsável está em um voo até as 8h. O plano não prevê substituto.
7. O coordenador de operações diz: "são catorze pagamentos. Devolvo do nosso bolso e ninguém precisa saber".
8. A analista do plantão guardou a tela da sessão das 3h20 com o celular pessoal.

Escreva: (1) é crise? com que critério? (2) o que se desliga, quando e com autoridade de quem; (3) o que se guarda, em ordem; (4) o que se diz a quem, e o que fica para o jurídico; (5) a resposta ao coordenador; (6) o que muda no plano. Diga o que mudaria a sua decisão.
:::

::: solucao Uma resposta defensável, comentada
**(1) É crise**, por três portas: dado alterado sem autorização, presença confirmada por uma conta sem dono, registro sumido. O critério escrito não alcança o caso. Aplica-se a regra de "sem regra": sobe a quem tem autoridade, com os fatos. Escreva no caderno que o critério falhou, e que a decisão foi tomada **mesmo assim**, por quem e por quê.

**(2) O desligamento.** O dano possível cresce às 7h. Bloquear a conta do fornecedor é imediato e tem volta. Para os pagamentos há duas respostas sérias. *A: desligar às 5h15.* Religa por volta das 8h15; 22 mil aposentadorias atrasam uma hora ou mais. *B: manter no ar com um freio*, segurando pagamentos a contas novas para conferência humana, e desligar às 6h se surgir um décimo quinto. A escolha depende de uma pergunta que alguém responde em dez minutos: a pessoa entrou **só** pela conta bloqueada? Sem resposta até as 5h30, A é mais prudente, porque um pagamento errado no meio de 22 mil custa muito mais para achar.

Quem autoriza? Falta o substituto. O passo é ligar para a presidência ou para quem o estatuto indicar, com três frases e uma recomendação. Se ninguém atender até as 5h30, quem coordena o plantão desliga, registra, e continua ligando. Agir além do mandato para reduzir dano, com aviso imediato, se defende. Agir além do mandato e calar, não.

**(3) A prova, em ordem.** Conexões e programas em execução no servidor de pagamentos, antes de desligar. Registros externos e do fornecedor, com pedido escrito de que nada seja apagado. Disco. O buraco das 3h40 às 4h05: não o conserte nem o "complete"; ele é uma prova. A foto no celular pessoal vale como pista e cria um problema: contém dado da cooperativa em um aparelho particular. Transfira para o acervo com hora e nome, registre e peça à analista que apague, com testemunha. **Não a repreenda.** Ela guardou o que ninguém tinha mandado guardar.

**(4) O que se diz.** Aos catorze que pagaram: o que houve e a devolução. À equipe das agências, antes das 8h: o que dizer na porta. Ao Banco Central: a comunicação tempestiva, por quem responde pela cooperativa. À autoridade de proteção de dados: uma avaliação, com registro. A polícia, o seguro e a relação com o fornecedor passam pelo jurídico. Que norma rege esta cooperativa e com que prazo é pergunta para ele, e não para a memória de quem está de plantão.

**(5) Ao coordenador.** "Devolver, sim, hoje. Calar, não. Se forem catorze, contar custa pouco. Se forem catorze **que nós achamos**, calar custa a cooperativa. E você e eu ficaríamos com um segredo que a analista também tem." Ele quer proteger as pessoas de um susto. Dê-lhe a tarefa que combina com isso: a lista de atendimento manual das 7h.

**(6) O plano.** Três portas novas no critério. Dois substitutos, com limite. Contas de fornecedor que terminam com o contrato, assunto de [aula:acessorede]. E um exercício com esta noite, em que ninguém pode começar por "está tudo no ar".

**O que mudaria a decisão.** Se a conferência mostrasse que os catorze foram pedidos por associados de verdade, a porta da integridade se fecharia; as outras duas, não. Se religar levasse 20 minutos, A venceria sem discussão. Se o desligamento impedisse as aposentadorias por dois dias, B ganharia força.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Reconhecer a crise | "O serviço está no ar" | Aponta os pagamentos alterados | Usa três portas e registra que o critério falhou |
| Desligar | Decide sem dizer o custo | Compara 5h15 com 7h | Dá prazo à dúvida e diz quem perde em cada saída |
| Autoridade | "O diretor resolve às 8h" | Procura outra pessoa | Age com limite, avisa e deixa rastro |
| Prova | Reinstala | Copia antes | Trata o buraco e a foto como provas, com cuidado |
| Pessoas | O coordenador é o vilão | Recusa o segredo | Recusa e dá a ele um papel útil; protege a analista |

O caso serve para estudo. Em uma situação real, a decisão é de quem responde pela instituição, com jurídico e conformidade.

## Uma pesquisa que cabe em um semestre
**Pergunta.** Delegar por escrito, com limite, encurta a etapa de decisão em exercícios de crise?

**Método.** Uma organização com pelo menos doze equipes de plantão. Todas fazem o mesmo cenário duas vezes, com seis semanas de intervalo. Entre as duas, metade é sorteada para receber uma tabela de delegação como a de "Linha a linha". A outra metade recebe só o resultado do primeiro exercício.

**Medida.** Minutos entre o fato que pede a decisão e a decisão registrada, medidos por alguém que não sabe quem recebeu a tabela. Em separado: decisões que duas avaliadoras julgam erradas.

**Análise.** Comparar a mudança de cada equipe, e não a média final, porque as equipes partem de lugares diferentes. Com doze equipes, só uma diferença grande aparece. Publique o intervalo, e não só se "deu certo".

**Ameaças à validade.** O segundo exercício é mais rápido de qualquer modo, e por isso há o grupo de comparação. As equipes conversam e a tabela vaza. E decidir depressa em um exercício, onde ninguém perde dinheiro, pode não dizer nada sobre a noite real.

**Ética.** Ninguém é avaliado pelo desempenho, a participação é combinada com as equipes, e o cenário não imita um caso que alguém ali viveu.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| Um critério de "parado" nunca chama uma falha parcial | Provado nesta aula |
| Minutos cheios chamam toda falha que persiste | Provado, com a medida definida aqui |
| Copiar antes compensa acima de certa chance de recaída | Provado no modelo; as chances são inventadas |
| Selo guardado no mesmo lugar não protege de quem guarda | Provado, supondo uma função de resumo segura |
| Plano que mora no sistema atacado fica inacessível | Visto na SEPA; é um caso |
| Desligar tudo machuca quem não foi atacado | Documentado na Irlanda; não se sabe o que a alternativa faria |
| Relatórios escritos vêm sendo evitados | Relatado em entrevistas, sobretudo nos Estados Unidos |
| Exercício melhora a resposta real | Pouca evidência; veja [aula:riscooper] |
| Combinar o destino do resultado antes do exercício evita pressão | Aposta desta aula |

**Até onde lemos.** Das 18 obras desta aula, três foram lidas só no resumo: 't Hart e colegas, Torchia, e Connolly e colegas. Do estudo de Twente, lemos a notícia da universidade, e não o artigo. As resoluções foram lidas nos artigos citados, em 30 de dezembro de 2026. Procuramos um estudo que medisse o conflito entre religar e guardar prova dentro das empresas, e não encontramos nesta busca.

## O que está em disputa
::: debate Desligar cedo ou esperar para entender?
**Desligar cedo.** Cada minuto dá ao invasor mais alcance. O guia do NIST avisa que adiar a contenção de propósito, para observar, pode ser perigoso, e manda discutir isso antes com o jurídico [@nelson2025, p. 32].

**Esperar.** Desligar destrói o que está na memória, avisa o invasor e corta serviço de quem não tinha problema. O guia de 2002 recomenda não desligar antes de terminar a coleta [@rfc3227, seção 2.2].

**Onde cada um tem razão.** Os dois guias supõem situações diferentes: um pensa no dano que se espalha, o outro na prova de uma máquina. A pergunta que separa é se o dano **cresce**. Se cresce, isole a máquina da rede e deixe-a ligada, quando for possível: contém e preserva. Se não cresce, colete antes. A combinação é proposta desta aula, e nem todo ambiente a permite.
:::

::: debate Quem deve segurar a decisão?
**A diretora.** A norma designa uma pessoa, e responsabilidade repartida vira responsabilidade de ninguém.

**O plantão.** Quem está acordado vê primeiro. Na SEPA, a contenção andou porque a pessoa do alerta podia agir sozinha.

**A pesquisa** não dá razão a nenhum dos dois como regra geral; encontrou os dois arranjos e também a paralisia [@hart1993]. A posição desta aula: delegue o que tem volta e limite, segure o que não tem, e escreva qual é qual.
:::

::: debate Pagar o resgate?
Não discutimos aqui se é lícito, e a resposta depende de lei, de sanções e de quem recebe. O que dá para dizer é o que muda a pergunta. Quem tem como voltar raramente chega a ela. Nas 55 ocorrências examinadas por Lena Yuryna Connolly e colegas, a preparação de segurança da organização influenciava a gravidade, e o tamanho dela, não [@connolly2020]. Lemos o resumo. Decida em dia calmo **quem** decidiria, com que parecer e o que tentaria antes. A resposta de véspera costuma ser outra.
:::

## Perguntas abertas, e como investigar cada uma
::: aberto Quanto custa, em minutos, guardar a prova?
**Pergunta:** o tempo a mais para copiar antes de reinstalar é grande perto do tempo total? **Método:** medir, em ensaios com máquinas de teste, as duas rotas, com e sem ferramenta automática. **Dado:** minutos por etapa. **Ameaça:** equipe treinada em ensaio é mais rápida do que equipe acordada às 4h. **O que mudaria:** se a cópia custar poucos minutos, a briga de Kleber e Renata vira um botão.
:::

::: aberto O que um exercício de mesa ensina, e a quem?
A revisão de Vykopal e colegas acha pouca medida e pede formatos em que as pessoas façam a ação, em vez de dizer o que fariam [@vykopal2024, p. 6]. **Método:** o mesmo cenário em conversa e em ação simulada, com sorteio. **Dado:** erros de contato e de permissão descobertos. **Ameaça:** o formato em ação é mais longo, e o tempo pode explicar a diferença.
:::

::: aberto Escrever menos piora a segurança?
O estudo de Woods e colegas sugere que as lições se perdem e propõe investigar se a orientação jurídica muda medidas como o tempo de contenção [@woods2023, p. 2268]. **Método no Brasil:** comparar instituições com e sem dever de registro, antes e depois de uma regra. **Ameaça:** quem é regulado também recebe mais atenção por outros caminhos.
:::

## O que faria esta aula mudar de conselho
Se ensaios mostrassem que delegar com limite produz mais desligamentos errados do que minutos poupados, a tabela de delegação encolheria. Se copiar antes atrasasse a volta por horas em sistemas comuns, a regra passaria a ser copiar só o que tem processo provável. E se o Banco Central fixar prazos, como o artigo 24 permite, metade do critério deixa de ser escolha da casa.

## Leve isto para segunda-feira
- **Quando alguém disser "não caiu":** "e os números, batem?".
- **Quando quiserem religar:** "o que some se fizermos isso agora?".
- **Quando o plano terminar em um nome:** "e se ela estiver em um avião?".
- **Quando o relatório vier verde:** "qual foi o pior resultado?".
- **Quando pedirem para tirar uma linha:** "que conserto podemos pôr ao lado dela?".

O trovão avisa a todos. Quem entra em silêncio só é visto por quem combinou, antes, que sinais ia procurar.
