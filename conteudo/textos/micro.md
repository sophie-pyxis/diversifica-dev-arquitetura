# ideia
## O que se compra é o direito de publicar sozinho
A descrição que popularizou o nome fala em uma aplicação feita de serviços pequenos, cada um no próprio processo, organizados em torno de capacidades do negócio e publicados de forma independente, com um mínimo de gestão central [@lewis2014]. O adjetivo "pequeno" é o que mais se repete e o que menos ajuda. Fowler conta ter visto um time de 60 pessoas com 20 serviços e um de 4 pessoas com 200 [@fowler2015premium]. Os dois diziam fazer microsserviços.

::: definicao Microsserviço, como esta aula usa o termo
Um programa que cumpre quatro condições:

1. **Publicação própria.** Uma versão nova vai ao ar sem republicar os outros.
2. **Dado próprio.** Só ele lê e escreve o que guarda. Os outros pedem.
3. **Assunto do negócio.** Ele responde por algo que uma pessoa de fora da tecnologia reconhece.
4. **Dono.** Uma equipe o constrói e o atende quando ele falha.
:::

As condições se sustentam umas às outras. Sem a segunda, a primeira é ilusão: mudar uma coluna que cinco serviços leem exige avisar os cinco. Sem a quarta, a primeira vira risco: todo mundo publica e ninguém responde.

Cada condição tem um custo que não depende de quanto o serviço é usado. Fowler chamou esse custo de **prêmio**, como o de um seguro: um valor que se paga sempre, para o caso de precisar. A orientação dele é dura. Nem considere microsserviços se o sistema não for complexo demais para ser cuidado como uma peça só [@fowler2015premium]. O prêmio não tem número no texto. Esta aula tenta pôr um.

## Quem deu o nome avisou que não era uma definição
A palavra foi discutida em um encontro de arquitetos perto de Veneza, em maio de 2011, para nomear algo que vários deles já faziam. Um ano depois, o grupo a adotou. Na Netflix, a mesma prática era descrita como SOA de grão fino [@lewis2014]. O texto que espalhou o termo diz, com clareza, que **não existe definição formal**: ele lista características comuns, e nem todo sistema terá todas [@lewis2014].

Isso tem três consequências para quem lê estudos e propostas.

- **Cada pesquisa escolhe o seu corte.** Um estudo que você verá adiante só aceitou projetos com três serviços ou mais, contados pelos arquivos de configuração [@saarimaki2025, p. 12]. Outro aceitou a partir de dois [@amoroso2023, p. 5]. Os números de um não valem automaticamente para o outro.
- **A regra "um serviço por pessoa" é conselho, e não prática.** Amoroso d'Aragona e outros a procuraram em 38 projetos abertos, com 379 serviços. Em **dois** ela foi respeitada do começo ao fim. Nos demais, havia gente trabalhando em vários serviços [@amoroso2023, p. 5, 8]. São projetos abertos, com muito trabalho voluntário, e uma empresa pode ser diferente.
- **A palavra "autônomo" precisa de um verbo.** Autônomo para publicar? Para escolher a linguagem? Para mudar o contrato? As quatro condições desta aula tentam dizer qual.

Por isso, em uma reunião, "vamos para microsserviços" ainda não é uma proposta. Vira uma quando diz quais serviços, de quem e com qual dado.

## O preço tem cinco parcelas, e só uma aparece na fatura
Quando alguém pergunta quanto custa separar, a resposta costuma vir em máquinas. É a menor parte da história.

| Parcela | O que se paga | Quem percebe primeiro |
|---|---|---|
| **rede** | chamadas que eram instantâneas passam a viajar, e o dado é empacotado e aberto a cada salto | quem usa a tela |
| **falha parcial** | uma parte responde, e outra não | quem atende no balcão |
| **dado** | o que era uma transação vira uma sequência com meio do caminho | quem fecha o caixa |
| **folga** | cada serviço precisa da própria sobra de capacidade | quem paga a nuvem |
| **gente** | esteira, alerta, atualização e plantão, por serviço | quem dorme com o celular ligado |

As três primeiras vêm da distribuição em si. Fowler lista desempenho, confiabilidade e consistência eventual como os custos de ter jogado essa carta [@fowler2015trade]. A quarta é da teoria das filas e quase nunca entra na proposta. A quinta é a que a folha de Helena mede, com 14 horas por serviço.

O outro lado da balança também existe. Separar pode encurtar a espera entre equipes, deixar uma parte crescer sozinha e conter um defeito. A seção "Quebre de propósito" mostra o que se mediu de cada lado. O que esta aula recusa é a proposta que traz os benefícios em frases e os custos em "a gente vê depois".

## Três motivos bons, e o que tentar antes de cada um
| Motivo | Sinal de que ele é real | Tentativa mais barata |
|---|---|---|
| equipes esperam umas pelas outras para publicar | dias de espera anotados, em várias entregas | esteira mais rápida, publicação mais frequente, módulos com dono |
| uma parte precisa de muito mais capacidade | essa parte consome recurso de um tipo que as outras não usam | mais cópias do programa inteiro; máquina maior |
| uma parte precisa de outro nível de proteção | dado de cartão ou de saúde, com auditoria própria | processo separado para **essa** parte, e o resto junto |

Repare que a terceira linha já é uma separação, de uma peça só. **A escolha raramente é entre uma e doze.** É quase sempre sobre qual peça sai primeiro e por quê. A decisão da rede de clínicas, com avisos separados e o resto junto, tem essa forma.

Fowler observa que muitos problemas atribuídos à peça única não são dela. Entrega contínua, por exemplo, funciona com um programa só, e empresas grandes já fizeram assim [@fowler2015premium]. Quando uma peça só é a melhor escolha, e a história de quem voltou, são assuntos de [aula:monolito]. O que faz a fronteira interna existir de verdade está em [aula:modular]. O serviço grande, com barramento e governança central, está em [aula:soa].

## A pergunta é antiga: fazer dentro de casa ou combinar com outro
Economistas discutem desde os anos 1930 por que uma empresa faz algumas coisas por dentro e contrata outras. A resposta clássica compara dois custos: o de coordenar por dentro e o de combinar por fora, com contrato, conferência e risco de desacordo. [aula:custotransacao] conta essa história e o que os dados dizem.

A analogia com serviços é desta aula e vai até certo ponto. Dentro de um programa, a coordenação é barata e a disputa é cara: todos mexem na mesma coisa. Entre serviços, a disputa some e o contrato aparece: formato do pedido, versão, prazo, o que fazer quando o outro não responde. **Separar troca disputa por contrato.** Quando as partes mudam juntas toda semana, o contrato é reescrito toda semana, e a troca é ruim. Quando a relação é estável, o contrato dorme na gaveta, e a troca é boa.

A analogia para em um lugar importante. Duas empresas podem trocar de parceiro. O serviço de cobrança das clínicas não tem concorrente do outro lado do corredor.

## A escala de quem inventou não é a sua
Duas empresas abriram os números. Na Meta, em 21 de dezembro de 2022, havia 18.500 serviços ativos e mais de 12 milhões de cópias em execução [@huye2023, p. 423]. Winchester e outros, ao comparar um conjunto de dados da Alibaba com o da Meta, encontraram semelhanças e diferenças, e alertam que muitas suposições de pesquisa não valem para sistemas desse porte [@winchester2025, p. 1].

No outro extremo, em um levantamento com 51 profissionais experientes, o caso mais comum foi de 20 a 100 serviços [@xiang2021, p. 5]. E a rede de clínicas tem seis pessoas.

O tamanho muda a conta por um motivo mecânico. O custo de montar uma plataforma, com esteiras, painéis e modelos prontos, é pago uma vez. Dividido por 18.500 serviços, some. Dividido por doze, é quase tudo. Quem copia o desenho sem copiar a plataforma leva a parte cara.

# imagine
## A família acerta nas contas fixas e esconde o corredor
A imagem acerta no centro da aula: cada apartamento tem a própria conta mínima, usada ou não. Acerta também no motivo da mudança, que é a disputa, e não o gosto por apartamentos.

**Ela esconde o corredor.** Na casa, pedir o sal leva dois segundos. Entre apartamentos, alguém calça o sapato, desce e pode não encontrar ninguém. Toda conversa que era de graça passa a ter viagem e chance de falhar.

**Ela esconde a caixa-d'água.** Uma casa com seis pessoas precisa de uma caixa com alguma sobra. Seis apartamentos precisam de seis caixas, cada uma com a sua sobra, e a soma é maior. A seção "Linha a linha" prova isso.

**E ela sugere que mudar de volta custa pouco.** Seis pessoas voltam para uma casa em um fim de semana. Seis serviços com dados próprios, criados em anos diferentes, não.

# preveja
## O palpite baixo vem de contar programas e esquecer rotinas
Quem marca 2% ou 12% costuma imaginar que um serviço pronto fica parado. Ele fica parado e continua pedindo: o certificado vence, a biblioteca recebe correção de segurança, o alerta dispara. A conta de 14 horas é inventada, e a forma dela não é: um valor por serviço, todo mês, haja ou não função nova.

Há outros palpites comuns, e para estes existe medida.

**"Se cada um vai bem, o conjunto vai bem."** A segunda metade da resposta já mostrou que não. Com doze obrigatórios, 99,9% vira 98,8%. A seção "Linha a linha" mostra que essa conta depende menos do que parece de as falhas serem independentes.

**"Com microsserviços, o sistema cresce sozinho na hora do pico."** No levantamento de Xiang e outros, 4 dos 51 sistemas aumentavam o número de cópias de forma automática, e 25 faziam isso à mão [@xiang2021, p. 7]. A capacidade de crescer por partes existe. O automatismo é outro projeto.

**"Cada serviço tem o seu banco."** Na mesma pesquisa, 7 sistemas tinham banco central, 30 tinham banco dividido entre serviços e 14 não dividiam nenhum [@xiang2021, p. 6]. Quase três em cada quatro não cumpriam a segunda condição desta aula. São pessoas que se dispuseram a responder sobre o tema, e a amostra não representa o mercado. Ainda assim, desconfie quando a palavra aparece em uma apresentação sem dizer de quem é o dado.

**"O que ficou mais simples foi achar o defeito."** Os participantes estavam satisfeitos com o isolamento de falhas e apontaram a investigação de defeitos como um dos aspectos mais difíceis [@xiang2021, p. 4]. As duas respostas convivem: a falha fica contida, e descobrir onde ela começou dá mais trabalho.

# rodar
## A rede cobra por viagem, e o desenho decide quantas são
Dentro de um programa, a agenda pede a ficha de Anselmo e recebe na mesma hora. Entre dois serviços, o pedido é transformado em texto ou bytes, atravessa a rede, é aberto do outro lado, e a volta repete tudo. Um modelo de duas parcelas já explica quase todos os casos:

$$ T = v \cdot r + d / b. $$

Aqui $v$ é o número de viagens, $r$ é o tempo de cada ida e volta, $d$ é o total de dados e $b$ é a velocidade. Suponha 1,5 milissegundo por viagem, um número inventado e plausível para máquinas vizinhas. A recepção abre a lista do dia, com 80 consultas.

| Desenho | Viagens | Tempo só de viagem |
|---|---|---|
| tudo em um programa | 0 | 0 |
| a agenda pede as 80 fichas de uma vez | 1 | 1,5 ms |
| a agenda pede ficha por ficha | 80 | 120 ms |
| ficha por ficha, e cada ficha pede o convênio | 160 | 240 ms |

A segunda linha quase não se nota. A quarta se sente. **O problema não é haver rede. É haver rede dentro de um laço.** Quem separa um programa sem redesenhar as conversas transforma cada volta do laço em viagem.

Medidas publicadas mostram o tamanho possível. Em uma rede social de demonstração feita de microsserviços, o processamento de rede chegou a 36,3% do tempo total de execução, contra uma parte pequena nos serviços de uma camada só [@gan2019, p. 3]. Em outro teste, com um sistema de passagens aéreas, a versão em serviços rendeu até 79,2% menos do que a única na mesma máquina [@ueda2016]. São valores de laboratório, de 2016 e 2019, e o segundo é o pior caso relatado. Servem para mostrar a direção, e não para a sua planilha.

## A disponibilidade cai com quem é obrigatório, e não com quem existe
Jussara seguiu Anselmo pelas doze caixas. O programa repete a caminhada para outros tamanhos de fila.

```python rodar
HORAS_NO_MES = 720


def no_ar(obrigatorios, por_servico=0.999):
    return por_servico**obrigatorios


def pior_caso(obrigatorios, por_servico=0.999):
    return 1 - obrigatorios * (1 - por_servico)


for obrigatorios in (1, 2, 4, 12):
    a = no_ar(obrigatorios)
    print(
        f"{obrigatorios:>2} em fila: {a:.2%} no ar,",
        f"{(1 - a) * HORAS_NO_MES:.1f} h fora por mês,",
        f"pior caso {pior_caso(obrigatorios):.2%}",
    )
```

Doze serviços em fila ficam 8,6 horas por mês fora do ar, contra 0,7 de um só. Repare na última coluna, "pior caso". Ela quase coincide com a conta feita como se as falhas fossem independentes. A explicação está na próxima parte.

A pergunta de Fabrício, "qual dessas a consulta não precisa esperar?", ataca o único número que importa: o de **obrigatórios**. Tirar avisos da fila não melhora avisos. Melhora a consulta. Há quatro jeitos de tirar alguém da fila, do mais limpo ao mais trabalhoso.

1. **Avisar em vez de chamar.** O pedido fica guardado, e ninguém espera. É o caso dos lembretes.
2. **Guardar uma cópia do que se lê.** A agenda mantém nome e telefone do paciente, e aceita que estejam alguns minutos atrasados.
3. **Seguir sem a resposta.** Sem o serviço de convênio, a recepção marca e confere depois.
4. **Juntar de novo.** Se duas partes não vivem uma sem a outra, elas são uma peça.

O que fazer quando uma chamada fica sem resposta é assunto de [aula:falhaparcial]. Impedir que uma queda se espalhe está em [aula:cascata] e [aula:breaker]. Por que esperar por muitos piora o tempo de quase todo mundo está em [aula:cauda].

## Doze partes pequenas precisam de mais máquinas do que uma grande
Esta parcela costuma ficar de fora da proposta. Um serviço não pode operar no limite: precisa de folga para o pico e de pelo menos duas cópias, para que a queda de uma não o derrube. Uma regra usada em filas diz que a folga cresce com a **raiz quadrada** da carga. O programa aplica essa regra a uma carga total de seis máquinas cheias, dividida de quatro jeitos.

```python rodar
from math import ceil, sqrt


def maquinas(carga, folga=2, minimo=2):
    return max(minimo, ceil(carga + folga * sqrt(carga)))


carga_total = 6
for servicos in (1, 2, 4, 12):
    por_servico = maquinas(carga_total / servicos)
    print(
        f"{servicos:>2} serviço(s): {por_servico} em cada,",
        f"{servicos * por_servico} máquinas no total",
    )
```

```svg alt="Quatro linhas de máquinas para a mesma carga: um serviço, 11; dois, 14; quatro, 16; doze, 24" legenda="Cada quadrado é uma máquina, e os riscos separam os serviços. A carga total é de seis máquinas cheias. O que cresce de uma linha para a outra é só a sobra que cada serviço guarda para si."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="16" y="30" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">1 serviço</text><text x="384" y="30" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">11 máquinas</text><rect x="16.0" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="30.5" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="45.0" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="59.5" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="74.0" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="88.5" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="103.0" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="117.5" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="132.0" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="146.5" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="161.0" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><text x="16" y="96" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2 serviços</text><text x="384" y="96" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">14 máquinas</text><rect x="16.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="30.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="45.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="59.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="74.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="88.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="103.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><path d="M120.5 102V132" stroke="#94a3b8" stroke-width="1.5"/><rect x="125.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="140.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="154.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="169.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="183.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="198.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="212.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><text x="16" y="162" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">4 serviços</text><text x="384" y="162" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">16 máquinas</text><rect x="16.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="30.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="45.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="59.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><path d="M77.0 168V198" stroke="#94a3b8" stroke-width="1.5"/><rect x="82.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="96.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="111.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="125.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><path d="M143.0 168V198" stroke="#94a3b8" stroke-width="1.5"/><rect x="148.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="162.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="177.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="191.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><path d="M209.0 168V198" stroke="#94a3b8" stroke-width="1.5"/><rect x="214.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="228.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="243.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="257.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><text x="16" y="228" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">12 serviços</text><text x="384" y="228" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">24 máquinas</text><rect x="16.0" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="28.6" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M43.2 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="47.2" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="59.8" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M74.3 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="78.3" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="90.9" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M105.5 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="109.5" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="122.1" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M136.7 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="140.7" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="153.2" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M167.8 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="171.8" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="184.4" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M199.0 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="203.0" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="215.6" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M230.2 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="234.2" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="246.8" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M261.3 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="265.3" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="277.9" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M292.5 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="296.5" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="309.1" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M323.7 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="327.7" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="340.2" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M354.8 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="358.8" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="371.4" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><text x="200" y="288" font-size="15" text-anchor="middle" fill="#a9b7c6">mesmo trabalho nas quatro linhas</text></svg>
```

O trabalho é o mesmo nas quatro linhas. Com doze serviços, são 24 máquinas, mais do que o dobro. Quase todo o aumento vem da raiz: sem arredondar, a regra já pediria 23. O resto vem de não existir meia máquina. O mínimo de duas cópias não chega a pesar neste exemplo, e pesa muito quando a carga é pequena, como a das clínicas.

Isso explica um paradoxo. "Cada parte cresce na sua medida" é um argumento a favor da separação, e é verdadeiro quando as partes pedem recursos **diferentes**: uma usa muito processador, outra, muita memória. Quando elas são parecidas e pequenas, separar desperdiça. A empresa Segment descreve o ganho no sentido contrário: com tudo em um serviço, a mistura de destinos pesados em processador e em memória ficou boa, e o conjunto absorve os picos [@segment2018].

A nuvem que cobra por uso, assunto de [aula:serverless], reduz essa parcela, porque a cópia parada não é cobrada. Ela não mexe nas outras quatro.

## O dado deixa de ter um agora
Agenda, ficha e cobrança de Anselmo gravavam juntas. Se a terceira falhasse, as duas primeiras voltavam atrás sozinhas. Com três serviços, são três gravações em momentos diferentes, e entre elas existem **estados que antes não existiam**: consulta marcada sem ficha; consulta e ficha sem cobrança.

Com $k$ gravações em sequência, há $k-1$ meios do caminho que alguém pode ver ou onde algo pode parar. Cada um precisa de uma resposta escrita. Quem repara? Em quanto tempo? O que a recepcionista enxerga enquanto isso? [aula:saga] trata das compensações, e [aula:duplaescrita], do caso em que se grava em um lugar e se avisa outro.

Laigner e outros ouviram mais de 120 profissionais e examinaram projetos abertos e a literatura. A conclusão incomoda: as equipes usam mecanismos improvisados para manter os dados coerentes [@laigner2021, p. 2], e 78% das 32 pessoas que descreveram uma operação que atravessa serviços contaram coordená-la no código da aplicação, com validações feitas ali mesmo [@laigner2021, p. 5]. Uma garantia que o banco dava de graça passa a ser código de alguém, com teste de alguém.

Isso dá um critério de corte. **Liste as regras que não podem ser violadas nem por um minuto.** No caso das clínicas, "não marcar duas pessoas na mesma cadeira". As partes que essa regra junta ficam juntas. As outras são candidatas a sair.

# linhas
## A conta da fila quase não depende de as falhas serem independentes
Multiplicar 99,9% por ele mesmo doze vezes supõe que a queda de um serviço não tem relação com a de outro. Na prática, eles dividem rede, provedor e a mesma sexta-feira. Alguém na reunião vai dizer que, por isso, a conta não vale. Ela vale quase igual, e dá para provar.

::: teorema Limites sem independência
Cada um de $n$ serviços obrigatórios fica fora do ar uma fração $u$ do tempo. Sem supor nada sobre a relação entre as falhas, a fração $A$ do tempo com todos no ar satisfaz

$$ 1 - nu \le A \le 1 - u. $$

Se as falhas forem independentes, $A = (1-u)^n$, e a distância até o limite de baixo é no máximo $\frac{n(n-1)}{2}u^2$.
:::

::: demonstracao
*Limite de cima.* Ter todos no ar exige ter o primeiro no ar, o que ocorre na fração $1-u$.

*Limite de baixo.* O tempo com alguém fora é, no máximo, a soma dos tempos de cada um fora, porque a soma conta duas vezes os momentos em que dois caem juntos. Essa soma é $nu$. O tempo restante é pelo menos $1 - nu$.

*Distância.* Seja $f(n) = (1-u)^n - (1 - nu)$. Temos $f(1) = 0$. A diferença entre passos seguidos é $f(n+1) - f(n) = u - u(1-u)^n = u\,[1 - (1-u)^n]$. Pelo limite de baixo, $1 - (1-u)^n \le nu$, então cada passo soma no máximo $nu^2$. Somando de 1 até $n-1$, o total é no máximo $u^2 \cdot \frac{n(n-1)}{2}$. $\blacksquare$
:::

Com $n = 12$ e $u = 0{,}001$, a distância é menor do que 0,007 ponto percentual. Por isso as duas colunas do programa quase coincidem: **a conta independente já é quase o pior caso possível.**

A correlação ajuda em vez de atrapalhar. Se os doze caem sempre juntos, por exemplo porque estão na mesma máquina, o conjunto fica 99,9% do tempo no ar, como um só. O que a separação deveria trazer, falhas em momentos diferentes, é exatamente o que derruba uma fila de obrigatórios. Só vira vantagem quando alguém pode faltar sem parar o resto.

Duas cópias de cada serviço mudam o $u$, e não a fórmula. Se as cópias falhassem de forma independente, $u$ iria de um em mil para um em um milhão. Elas não falham assim: uma versão com defeito derruba as duas. Use o $u$ que você mediu para o serviço inteiro, com as cópias que ele já tem.

## Quem é obrigatório às vezes pesa só às vezes
A lista de obrigatórios raramente é igual para todo pedido. O serviço de convênio só entra quando o paciente tem convênio. O de estoque, só quando há material a separar. Contar todos como sempre obrigatórios exagera, e ignorá-los engana. Há uma conta no meio.

::: teorema Limite com participação parcial
Cada pedido precisa do serviço $i$ com probabilidade $\varphi_i$, e o serviço $i$ está fora com probabilidade $u_i$ no momento em que o pedido precisa dele. A probabilidade de um pedido falhar por algum serviço fora é no máximo

$$ \sum_i \varphi_i u_i. $$
:::

::: demonstracao
O pedido falha por causa do serviço $i$ quando precisa dele **e** ele está fora. A probabilidade disso é $\varphi_i u_i$, por definição de $u_i$. O pedido falha se ao menos um desses eventos ocorrer. A chance de ao menos um evento ocorrer nunca passa da soma das chances, com ou sem independência. $\blacksquare$
:::

Com $\varphi_i = 1$ para todos, é o limite de baixo do teorema anterior. O cuidado está na frase "no momento em que o pedido precisa dele". Um serviço que cai na hora do pico tem $u_i$ maior para os pedidos do que para o relógio. Meça por pedido, e não por minuto.

Nas clínicas, suponha que agenda e fichas sejam sempre necessárias e que o convênio entre em 30% das consultas, os três com 0,1% de falha. O limite é $0{,}1 + 0{,}1 + 0{,}03 = 0{,}23\%$. Se o convênio passar a ser conferido depois, cai para 0,2%. O ganho existe e é pequeno. **A conta diz onde mexer primeiro:** o maior produto $\varphi_i u_i$, e não o serviço de que mais se reclama.

## Por que dividir a folga custa máquinas
::: teorema Preço de separar capacidade
Uma carga $R$ é atendida com $R + \beta\sqrt{R}$ máquinas, com $\beta > 0$. Se ela for dividida em $n$ partes $r_1 + \dots + r_n = R$, cada uma com a própria folga, o total aumenta em

$$ \beta\left(\sum_i \sqrt{r_i} - \sqrt{R}\right) \ge 0, $$

e, com partes iguais, o aumento é $\beta\sqrt{R}\,(\sqrt{n} - 1)$.
:::

::: demonstracao
O total separado é $\sum (r_i + \beta\sqrt{r_i}) = R + \beta \sum \sqrt{r_i}$. Subtraia o total junto. Falta ver que $\sum \sqrt{r_i} \ge \sqrt{\sum r_i}$. Eleve o lado esquerdo ao quadrado: aparecem $\sum r_i$ e mais os produtos $2\sqrt{r_i r_j}$, que não são negativos. Logo o quadrado do lado esquerdo é maior ou igual a $R$.

Com $r_i = R/n$, a soma das raízes é $n\sqrt{R/n} = \sqrt{nR}$. $\blacksquare$
:::

A regra da raiz é uma aproximação, boa para cargas grandes e com chegadas irregulares. O assunto de fundo, por que alguma sobra é inevitável, está em [aula:little]. A prova diz uma coisa e cala outra. Ela diz que a folga dividida nunca é menor. Ela supõe que as partes são parecidas o bastante para dividir a mesma máquina. Se uma delas derruba as outras no pico, o preço da folga compra proteção, e pode ser barato.

## Plantão tem tamanho mínimo, e ele é maior do que muitas equipes
A quinta parcela é a mais fácil de esconder, porque quem a paga raramente reclama na reunião. O livro de confiabilidade do Google faz a conta em público. Se ninguém deve passar mais de 25% do tempo de plantão, com duas pessoas de cada vez e turnos de uma semana, uma equipe em um só lugar precisa de **oito pessoas**. Com duas equipes em fusos diferentes, seis em cada [@sreplantao].

Compare com as clínicas. São seis pessoas ao todo, para tudo. Mesmo um serviço só já não cabe na regra. Isso não obriga a empresa a contratar. Obriga a dizer a verdade: ou o atendimento fora do horário tem limite escrito, ou seis pessoas estão pagando com o sono uma conta que a proposta não mostrou.

Doze serviços não multiplicam o número de pessoas de plantão, porque a mesma pessoa cobre todos. Multiplicam o número de motivos para acordá-la e o que ela precisa saber às três da manhã. A Segment descreve o ponto a que isso chega: três pessoas em tempo integral dedicadas a manter o sistema vivo, e a de plantão acordada com frequência por picos de carga em serviços pequenos [@segment2018].

No Brasil, sobreaviso e hora extra têm regra trabalhista, e uma pessoa habilitada deve olhar o seu caso. O efeito do plantão sobre quem o faz está em [aula:burnout] e [aula:sustentavel].

## Onde as duas curvas se cruzam, com letra no lugar de número
O desafio da parte curta achou o cruzamento entre seis e oito equipes. Com letras, dá para ver do que ele depende.

Sejam $n$ equipes. Cada par perde $c$ horas por mês em uma entrega única. Separadas, cada equipe cuida de $s$ serviços, a $h$ horas cada. E seja $x$ a parte da combinação que **continua existindo** depois da separação, porque há mudanças que atravessam serviços. A separação compensa quando o que ela economiza supera o que ela cobra:

$$ (1-x)\,c\,\frac{n(n-1)}{2} > s\,h\,n \quad\Longleftrightarrow\quad n > 1 + \frac{2sh}{c\,(1-x)}. $$

```python rodar
def equipes_para_empatar(horas, espera, atravessa):
    separadas = 1 - atravessa
    return 1 + 2 * 2 * horas / (espera * separadas)


casos = [
    ("caso da aula", 14, 10, 0.0),
    ("plataforma madura", 3, 10, 0.0),
    ("metade atravessa", 14, 10, 0.5),
    ("4 de 5 atravessam", 14, 10, 0.8),
    ("pouca espera", 14, 5, 0.0),
]
for nome, horas, espera, atravessa in casos:
    n = equipes_para_empatar(horas, espera, atravessa)
    print(f"{nome}: {n:.1f} equipes")
```

```svg alt="Barras do ponto de empate: plataforma madura, 2,2 equipes; caso da aula, 6,6; metade das mudanças atravessa, 12,2; quatro de cinco atravessam, 29" legenda="À direita da barra, separar custa menos do que esperar. A mesma empresa muda de lado conforme a plataforma que tem e a qualidade do corte que faz. Números inventados."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><text x="16" y="28" font-size="15" text-anchor="start" fill="#e6edf3">plataforma madura</text><rect x="16" y="36" width="23.5" height="20" rx="4" fill="#34d399" opacity=".85"/><text x="47.46666666666667" y="52" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">2,2</text><text x="16" y="86" font-size="15" text-anchor="start" fill="#e6edf3">caso da aula</text><rect x="16" y="94" width="70.4" height="20" rx="4" fill="#6aaeff" opacity=".85"/><text x="94.4" y="110" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">6,6</text><text x="16" y="144" font-size="15" text-anchor="start" fill="#e6edf3">metade das mudanças atravessa</text><rect x="16" y="152" width="130.1" height="20" rx="4" fill="#facc15" opacity=".85"/><text x="154.13333333333333" y="168" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">12,2</text><text x="16" y="202" font-size="15" text-anchor="start" fill="#e6edf3">4 de 5 mudanças atravessam</text><rect x="16" y="210" width="309.3" height="20" rx="4" fill="#fb8b8b" opacity=".85"/><text x="333.3333333333333" y="226" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">29</text><path d="M16 246H384" stroke="#94a3b8" stroke-width="1.5"/><text x="200" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">equipes a partir das quais separar compensa</text></svg>
```

Leia as linhas como três conselhos.

**A plataforma muda a fronteira.** Se manter um serviço custar 3 horas em vez de 14, a divisão compensa a partir de três equipes. É por isso que duas empresas do mesmo tamanho podem ter razão em escolhas opostas.

**O corte ruim é pior do que nenhum corte.** Na equipe do slide "4 serviços, 5 entregas", quatro de cinco mudanças atravessavam serviços. Com $x = 0{,}8$, o empate vai para 29 equipes. Os serviços existem, e a espera também.

**O modelo exagera a favor da separação.** Ele supõe que todo par de equipes se atrapalha. Em uma empresa com áreas distintas, muitas nunca se cruzam, e o custo cresce mais devagar do que os pares. Se a espera crescer na proporção das equipes, e não dos pares, as curvas podem não se cruzar nunca.

Trocar $c$, $h$ e $x$ por números medidos é trabalho de uma tarde. $h$ sai das horas anotadas em manutenção. $c$ sai dos dias em que algo pronto esperou. $x$ sai da lista de mudanças. Como medir o acoplamento entre partes pelo histórico está em [aula:coesao].

## O empate honesto é uma faixa, e ela diz o que medir
O programa anterior devolve 6,6 equipes, com uma casa decimal. É uma precisão falsa. Cada entrada é um palpite até alguém medir. Troque cada número por um intervalo e veja o que acontece com a resposta.

```python rodar
from itertools import product

faixas = {
    "horas por serviço": (3, 8, 20),
    "espera por par": (5, 10, 15),
    "parte que atravessa": (0.2, 0.4, 0.6),
}


def empate(horas, espera, atravessa, servicos=2):
    ganho = espera * (1 - atravessa)
    return 1 + 2 * servicos * horas / ganho


meio = [valores[1] for valores in faixas.values()]
print(f"valores do meio: {empate(*meio):.1f} equipes")
for i, (nome, valores) in enumerate(faixas.items()):
    pontas = []
    for valor in (valores[0], valores[2]):
        caso = meio.copy()
        caso[i] = valor
        pontas.append(empate(*caso))
    menor, maior = sorted(pontas)
    print(f"{nome}: de {menor:.1f} a {maior:.1f}")
todos = [empate(*caso) for caso in product(*faixas.values())]
print(f"tudo junto: de {min(todos):.1f} a {max(todos):.1f}")
```

```svg alt="Três barras do ponto de empate: horas por serviço, de 3 a 14,3 equipes; espera por par, de 4,6 a 11,7; parte que atravessa, de 5 a 9; um risco em cada barra marca o valor do meio, 6,3" legenda="Cada barra varia uma entrada e mantém as outras no valor do meio. A barra mais comprida é a que mais vale medir. Faixas inventadas."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="34" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">horas por serviço</text><rect x="63.8" y="44" width="247.2" height="20" rx="4" fill="#fb8b8b" opacity=".85"/><text x="56.75" y="60" font-size="15" text-anchor="end" fill="#fb8b8b">3,0</text><text x="317.9375" y="60" font-size="15" text-anchor="start" fill="#fb8b8b">14,3</text><path d="M135.9 40V68" stroke="#e6edf3" stroke-width="3"/><text x="20" y="96" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">espera por par</text><rect x="98.7" y="106" width="155.3" height="20" rx="4" fill="#facc15" opacity=".85"/><text x="91.74999999999999" y="122" font-size="15" text-anchor="end" fill="#facc15">4,6</text><text x="261.0625" y="122" font-size="15" text-anchor="start" fill="#facc15">11,7</text><path d="M135.9 102V130" stroke="#e6edf3" stroke-width="3"/><text x="20" y="158" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">parte que atravessa</text><rect x="107.5" y="168" width="87.5" height="20" rx="4" fill="#6aaeff" opacity=".85"/><text x="100.5" y="184" font-size="15" text-anchor="end" fill="#6aaeff">5,0</text><text x="202.0" y="184" font-size="15" text-anchor="start" fill="#6aaeff">9,0</text><path d="M135.9 164V192" stroke="#e6edf3" stroke-width="3"/><text x="135.9375" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">risco: 6,3 equipes</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">ponto de empate, em equipes</text></svg>
```

Com tudo incerto ao mesmo tempo, a resposta vai de duas a 41 equipes. Quem apresenta "o ponto de equilíbrio é sete" com entradas desse tipo está apresentando um palpite com roupa de cálculo.

A faixa serve para outra coisa: escolher **o que medir**. Neste exemplo, as horas por serviço movem a resposta de 3 a 14,3, mais do que qualquer outra entrada. É também a mais fácil de anotar. Uma quinzena de registro encolhe mais a dúvida do que um mês de discussão sobre a parte que atravessa.

A fórmula explica o motivo. A distância acima de um, $n - 1$, é proporcional a $h$ e inversa a $c$ e a $1 - x$. Dobrar as horas por serviço dobra essa distância. Passar $x$ de 0,2 para 0,6 também a dobra, porque $1 - x$ cai pela metade. Quando $x$ se aproxima de 1, ela dispara: um corte que separa quase nada não se paga com tamanho nenhum.

Se a decisão for a mesma na faixa inteira, pare de medir e decida. Com duas equipes, por exemplo, nenhuma combinação da tabela faz a separação ganhar. Com 45, nenhuma a faz perder.

## Separar agora ou esperar: uma conta de poucos números
Fabrício pode aceitar tudo até aqui e responder: "daqui a um ano vamos precisar, então façamos já". O argumento é bom e tem conta.

Seja $F$ o custo mensal de manter a peça a mais, $T$ os meses até ela fazer falta, $M$ o trabalho de separar depois, já com mais código, e $W$ o de consertar uma divisa errada, que acontece com chance $p$ se a decisão for tomada hoje. Separar agora custa menos quando

$$ FT + pW < M - M_0, $$

em que $M_0$ é o trabalho de separar hoje. À esquerda está o preço de antecipar. À direita, o que se economiza por não esperar.

Com números inventados: $F = 14$ h, $T = 12$ meses, $p = 0{,}3$, $W = 300$ h, $M = 260$ h e $M_0 = 120$ h. À esquerda, $168 + 90 = 258$ horas. À direita, 140. Espere.

O que faria a conta virar? Se a necessidade estivesse a três meses, a esquerda cairia para $42 + 90 = 132$, e separar agora ganharia por pouco. Já conhecer a divisa, sozinho, não resolve: com $p = 0$, a esquerda ainda seria 168, acima de 140. Seria preciso também que a necessidade chegasse em menos de dez meses. Os dois números que decidem são **quando** e **quão certo**, e nenhum deles é técnico.

Esperar só é barato se a peça continuar divisível. Módulos com dono e tabela com dono mantêm $M$ baixo, e esse é o seguro que [aula:modular] ensina a comprar. O valor de deixar uma decisão em aberto tem teoria própria, em [aula:opcoes].

## A folha completa, preenchida para as clínicas
Junte as parcelas. A coluna do meio é a decisão que a rede tomou.

| Parcela | Uma peça | Atendimento + avisos | Doze serviços |
|---|---|---|---|
| horas de operação por mês | 14 | 28 | 168 |
| parte da equipe | 2% | 4% | 23% |
| obrigatórios para uma consulta | 1 | 1 | 12 |
| consulta fora do ar por mês | 0,7 h | 0,7 h | 8,6 h |
| máquinas, na regra da raiz | 11 | 11 + 2 | 24 |
| meios do caminho ao marcar | 0 | 1, o aviso atrasado | até 11 |
| publicações que não esperam ninguém | nenhuma | avisos | quase todas, se o corte for bom |

As máquinas supõem a carga de seis máquinas cheias do exemplo, grande demais para seis pessoas e uma rede de clínicas. Com a carga real, o número mais provável é duas cópias por serviço: 2, 4 e 24.

A última linha é o benefício. Escreva-a sempre com a condição ao lado. E note o que a coluna do meio faz: paga duas vezes o custo fixo e **nenhuma** vez o da fila, porque a peça que saiu não é obrigatória. É o melhor negócio que a separação oferece, e por isso é uma boa primeira saída.

## O acordo da primeira peça cabe em uma página
Uma separação que não escreve como será julgada nunca é julgada. A folha abaixo é um modelo, preenchido para o serviço de avisos. Os números são inventados.

| Item | O que ficou combinado |
|---|---|
| dor que resolve | mexer no texto do aviso obriga a publicar a agenda; aconteceu 9 vezes em seis meses |
| o que já se tentou | publicar mais vezes por semana; ajudou pouco, porque a recepção para a cada troca |
| dona | Jussara, com Fabrício de reserva; nas férias de um, o outro responde |
| dado que é só dele | mensagens, horário de envio, resposta do paciente |
| dado que ele copia | primeiro nome e telefone, apagados sete dias depois da consulta |
| como é avisado | recebe "consulta marcada" e "consulta cancelada"; ninguém espera a resposta |
| se ele cair | a agenda segue; a lista do dia seguinte pode ser impressa na recepção |
| atendimento | das 7h às 20h; fora disso, espera a manhã |
| teto de custo | 14 horas por mês; acima de 20 por dois meses, a decisão é revista |
| sinal de que deu certo | em três meses, ao menos seis publicações sem tocar na agenda |
| sinal de que deu errado | metade das mudanças do aviso exige mudar também a agenda |
| caminho de volta | o módulo antigo fica pronto por três meses |

Três linhas fazem a maior parte do trabalho. **O atendimento com horário** transforma o plantão em escolha declarada, e não em herança. **O teto de custo** dá à direção um número para acompanhar sem entender de servidores. **O sinal de que deu errado** precisa ser escrito antes, enquanto ninguém tem uma decisão para defender.

Repare no que a folha não traz: linguagem, banco e ferramenta. Essas escolhas importam para quem constrói. Para quem decide separar, elas chegam depois.

# quebre
## Sete medidas, e o que cada uma mudou além da arquitetura
"Microsserviços são mais lentos" e "microsserviços escalam melhor" aparecem com gráficos ao lado. Os gráficos existem. O que falta na legenda é quem mediu, o quê, e o que mais mudou junto.

| Estudo | O que foi comparado | Resultado | O que limita a leitura |
|---|---|---|---|
| Ueda e outros, 2016 | sistema de passagens de demonstração, mesma máquina | serviços com até 79,2% menos rendimento [@ueda2016] | tecnologia de 2016; é o pior caso |
| Gan e outros, 2019 | rede social de demonstração | rede chega a 36,3% do tempo; recuperação mais lenta após sobrecarga [@gan2019, p. 3, 11] | os autores construíram o conjunto de testes |
| Blinowski e outros, 2022 | a mesma aplicação em quatro versões, local e em nuvem | com custo parecido, a peça única rende mais [@blinowski2022, p. 20368] | dois serviços, que não conversam; só rendimento |
| Faustino e outros, 2022 | arquivo digital real, em três etapas | listar fontes, com 720 trechos no banco: 61 ms, depois 629, depois 4.317 [@faustino2022, p. 7] | uma aplicação, muito conversadora |
| Ghemawat e outros, 2023 | onze componentes separados ou juntos | ao juntar, de 28 para 9 núcleos e de 2,66 para 0,38 ms [@ghemawat2023, p. 114-115] | protótipo dos próprios autores |
| Katole, 2026 | loja com três serviços | com 100 pessoas, serviços 25% mais rápidos na média [@katole2026, p. 3] | mesmo banco, sem atraso de rede, sem conversa descrita entre serviços |
| Rowley e Elhabbash, 2026 | quatro modelos ambientais, em energia | dois pequenos gastam mais em serviços; um grande gasta menos, com coordenação por eventos [@rowley2026, p. 3-5] | energia estimada, trabalho de ciência |

```svg alt="Quatro razões entre serviços e versão junta: tempo da loja 0,75; núcleos 3,1; tempo de ordenar trechos 3,0; tempo do protótipo 7" legenda="Quanto os serviços gastaram dividido pelo que a versão junta gastou. À esquerda da linha, os serviços foram melhores. São medidas de coisas diferentes, em sistemas diferentes: compare o lado, e não o tamanho."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="230" y="24" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">junto ganha</text><text x="170" y="24" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">serviços ganham</text><path d="M200 34V252" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><text x="16" y="56" font-size="15" text-anchor="start" fill="#e6edf3">tempo da loja, Katole</text><path d="M200 70H184.2" stroke="#facc15" stroke-width="6"/><circle cx="184.2" cy="70" r="8" fill="#facc15"/><text x="170.22857502740393" y="75" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">0,75×</text><text x="16" y="106" font-size="15" text-anchor="start" fill="#e6edf3">núcleos, Ghemawat</text><path d="M200 120H262.2" stroke="#34d399" stroke-width="6"/><circle cx="262.2" cy="120" r="8" fill="#34d399"/><text x="278.22233698338107" y="125" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">3,1×</text><text x="16" y="156" font-size="15" text-anchor="start" fill="#e6edf3">trechos, Faustino</text><path d="M200 170H260.4" stroke="#34d399" stroke-width="6"/><circle cx="260.4" cy="170" r="8" fill="#34d399"/><text x="276.42533795352625" y="175" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">3,0×</text><text x="16" y="206" font-size="15" text-anchor="start" fill="#e6edf3">tempo, Ghemawat</text><path d="M200 220H306.7" stroke="#34d399" stroke-width="6"/><circle cx="306.7" cy="220" r="8" fill="#34d399"/><text x="322.67948703818894" y="225" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">7,0×</text><text x="200" y="272" font-size="15" text-anchor="middle" fill="#a9b7c6">serviços ÷ junto; 1 é empate</text></svg>
```

[aula:modular] discute Faustino, Ghemawat e Katole em detalhe. Aqui interessa o conjunto. Cinco medidas de desempenho apontam para um custo, e uma, para um ganho. As exceções têm explicação, e a explicação serve de regra.

- **Quanto se conversa.** Onde os serviços trocam muitas mensagens pequenas, perdem. Onde quase não conversam, a diferença encolhe.
- **O que disputa recurso.** Em Katole, três serviços tinham três conjuntos de conexões com o banco no lugar de um. O ganho pode ter vindo daí.
- **Quanto trabalho há por mensagem.** No conjunto de Gan, a loja e o banco sofrem menos com a rede, porque os serviços deles calculam mais [@gan2019, p. 9].
- **O que se deixa de refazer.** No modelo grande de Rowley, guardar resultados intermediários e refazer só o fim poupou 41% da energia depois de vinte repetições, levando cerca de seis vezes mais tempo [@rowley2026, p. 4-5].

::: debate O estudo mais citado favorece quem?
**Blinowski e colegas** são citados como prova de que a peça única ganha. Leia as ameaças que eles mesmos escreveram: a aplicação tem **dois** serviços independentes, que não falam entre si, e fica longe de um caso real, em que dezenas conversam o tempo todo [@blinowski2022, p. 20372].

Isso enfraquece a conclusão? Enfraquece a precisão, e a direção sai reforçada. O maior custo da separação, a conversa entre serviços, ficou de fora, e a peça única ganhou mesmo assim.

**O que o estudo não mostra.** Que ela ganhe sempre. O maior rendimento absoluto veio dos serviços, com máquinas grandes e várias cópias [@blinowski2022, p. 20369-20370]. Se a sua carga passa do que a maior máquina aguenta, a conclusão muda de lado.
:::

Um oitavo estudo mostra como a pergunta muda a resposta. Al-Debagy e Martinek compararam as duas formas da mesma aplicação de dois jeitos. No teste de carga, não viram diferença importante. No de muitos pedidos ao mesmo tempo, a peça única rendeu 6% mais [@aldebagy2018, p. 1]. Um defensor de cada lado pode citar o mesmo artigo sem mentir.

Nenhum dos oito mediu o que mais se promete, que é equipes mais rápidas. Todos medem máquinas. Para a promessa principal, é preciso outro tipo de estudo.

## A velocidade foi comparada uma vez, e o próprio artigo discorda de si
Saarimäki e outros compararam projetos abertos que adotaram microsserviços no primeiro ano de vida e projetos parecidos em peça única. Acompanharam cada um dos 12 aos 24 meses e usaram como velocidade o tempo médio, em dias, para fechar um pedido registrado [@saarimaki2025, p. 9, 12]. O método é o de um estudo de coorte, comum na medicina: escolher os grupos por uma exposição, seguir os dois e descontar as diferenças conhecidas.

O resultado: **não encontraram diferença estatisticamente significativa** entre os 58 projetos com microsserviços e os 207 sem [@saarimaki2025, p. 1, 21].

Antes de levar a frase para a reunião, leia o que ela não diz. Os autores calcularam o **poder** do teste, que é a chance de perceber um efeito quando ele existe, e obtiveram 0,055 [@saarimaki2025, p. 22]. Um teste que ignorasse os dados e acusasse efeito por sorteio, em 5% das vezes, teria quase esse poder. O plano, publicado antes, pedia 394 projetos de cada lado, ou 246 com microsserviços e 983 sem, para enxergar um efeito pequeno [@saarimakiplano2023, p. 5]. Os filtros de qualidade derrubaram a amostra.

Dá para refazer uma versão simples da conta, com a aproximação da curva normal.

```python rodar
from math import sqrt
from statistics import NormalDist

normal = NormalDist()
Z = normal.inv_cdf(0.975)


def poder(efeito, casos, controles):
    erro = sqrt(1 / casos + 1 / controles)
    z = efeito / erro
    return normal.cdf(z - Z) + normal.cdf(-z - Z)


def menor_visivel(casos, controles, alvo=0.80):
    erro = sqrt(1 / casos + 1 / controles)
    return (Z + normal.inv_cdf(alvo)) * erro


print(f"58 contra 207: {poder(0.20, 58, 207):.0%} de chance")
print(f"394 contra 394: {poder(0.20, 394, 394):.0%} de chance")
print(f"menor efeito visível: {menor_visivel(58, 207):.2f}")
```

Nossa conta é mais generosa do que a dos autores, que simularam com os dados reais, muito assimétricos. Mesmo assim, a chance de perceber um efeito pequeno era de cerca de uma em quatro. Com essa amostra, só um efeito de 0,42 desvio, mais que o dobro do planejado, apareceria quatro vezes em cinco.

::: debate O que esse estudo autoriza dizer?
**"Microsserviços não aceleram."** Não autoriza. Ausência de prova com poder baixo não é prova de ausência.

**"Microsserviços aceleram."** Também não. E aqui há uma surpresa: a discussão do próprio artigo afirma que os resultados **confirmam** velocidade maior nos projetos com microsserviços [@saarimaki2025, p. 30], e a conclusão repete que eles dão apoio à crença comum [@saarimaki2025, p. 32]. Isso contradiz o resumo e as tabelas. Quem ler só a seção de implicações sairá com a conclusão oposta à dos dados.

**"Se o ganho existe, não é enorme nesse tipo de projeto."** É o que sobra, com cautela. Um efeito grande teria boa chance de aparecer.

**Para quem vale.** Projetos abertos, jovens e ativos. O argumento da espera entre equipes, que é o motivo desta aula, supõe muitas equipes pagas em uma empresa. Esse caso continua sem comparação publicada que tenhamos encontrado nesta busca.
:::

## Medir duas vezes pode dar dois números
Há um motivo a mais para desconfiar de comparações. Eismann e outros tentaram estabelecer uma linha de base de desempenho para uma loja de teste feita de serviços, daquelas que servem para saber se a versão nova piorou. Mostraram que obter resultados confiáveis dá trabalho nesse tipo de aplicação [@eismann2020]. Blinowski e colegas viram a mesma coisa pelo outro lado: na nuvem, rodadas iguais chegaram a dar rendimento pior em máquina mais forte, por razão desconhecida [@blinowski2022, p. 20372].

Três cuidados tornam uma medida interna defensável. Repita em horários diferentes e mostre todas as rodadas, e não a melhor. Compare arranjos de **mesmo custo**, como Blinowski fez, e não de mesma máquina. E meça o que a pessoa sente, que é o tempo da tela inteira, no pior décimo dos casos, além da média.

## Depois do tombo, muitas peças demoram mais a se levantar
Isolar falha é a promessa que melhor soa, e o experimento de Gan e outros mostra uma face dela que surpreende. A mesma rede social, em peça única e em serviços, foi levada a violar a meta de tempo. As duas violações foram notadas no mesmo instante. A peça única se recuperou com cópias novas e carga redistribuída. A versão em serviços levou mais tempo, mesmo com aumento automático [@gan2019, p. 11].

O motivo ensina. O lugar mais **ocupado** não era o culpado. Um serviço lento no fundo segura quem o chama, e este parece sobrecarregado. O mecanismo automático aumenta quem parece sobrecarregado, que não resolve nada, enquanto as filas crescem.

É a sétima caixa de Jussara vista por dentro. Se você separar, o rastro de um pedido através dos serviços, assunto de [aula:otel], deixa de ser um luxo. Zhou e outros recriaram 22 falhas reais de empresas em um sistema de teste e concluíram que a investigação comum melhora com rastreamento e visualização adequados [@zhou2021]. Sem isso, a primeira hora de cada incidente é gasta em decidir de quem é a culpa.

## Segment: 140 serviços, e a volta contada por quem voltou
A Segment recebia eventos e os repassava a mais de cem destinos. Com uma fila só, um destino fora do ar atrasava todos. A empresa criou um serviço e uma fila por destino, e o problema foi resolvido: a falha de um deixou de atingir os outros [@segment2018].

Depois vieram os custos. Cada destino ganhou repositório próprio. Bibliotecas comuns foram criadas para evitar repetição, e atualizá-las exigia testar e publicar dezenas de serviços. Com pressa, as pessoas atualizavam um só. As versões divergiram, até cada serviço usar uma. Quando a empresa começou a reunir o código, outro problema apareceu: testes que falhavam por motivos alheios. Uma mudança de uma ou duas horas podia levar de dias a uma semana. Eram, em média, três destinos novos por mês, e a operação crescia junto.

A empresa juntou mais de 140 serviços em um. O texto mede o ganho em melhorias nas bibliotecas comuns: 32 enquanto havia serviços separados, 46 um ano depois [@segment2018].

::: debate Quanto da melhora veio de juntar?
**O que apoia a leitura simples.** A dor era de coordenação, e ela sumiu com uma publicação só.

**O que mudou junto.** A empresa trocou as filas por um sistema novo, feito para isso. Fixou uma versão de cada dependência. E gravou o tráfego dos testes, que antes dependiam de servidores de fora: a bateria inteira passou de até uma hora para milissegundos. Uma equipe que faça só essa terceira mudança, com os 140 serviços no lugar, também melhoraria muito.

**O que se perdeu, dito por ela.** Um defeito em um destino agora pode derrubar todos, e a memória rápida ficou menos eficiente.

**O número 46 contra 32.** Conta melhorias, e não valor. Não há descrição do tamanho de cada uma nem do time em cada período.
:::

O caso serve melhor como aula de **corte** do que de estilo. Cento e quarenta serviços faziam a mesma coisa para clientes diferentes. Não eram 140 assuntos do negócio. Era um assunto, repetido 140 vezes. Pela terceira condição desta aula, a separação original já falhava, embora tivesse resolvido um problema real de fila.

## Quatro cortes que nascem errados
O caso da Segment é um de quatro erros de corte que se repetem. Os exemplos são da rede de clínicas, e a classificação é desta aula.

**Um serviço por substantivo.** Paciente, consulta, dentista, sala. Parece organizado, e quase nenhuma ação cabe em um só. Marcar uma consulta passa pelos quatro. O sinal é a palavra "buscar" em todos os contratos.

**Um serviço por camada.** Um para a tela, um para as regras, um para os dados. Toda mudança atravessa os três, em fila. É a peça única com viagem no meio.

**Um serviço por cópia.** Um por clínica, um por convênio, um por destino. O código é o mesmo, e a configuração muda. Isso pede uma lista de configurações, e não uma lista de programas.

**Um serviço por entusiasmo.** Alguém queria aprender uma linguagem nova. Dois anos depois, essa pessoa mudou de emprego, e o serviço ficou. Ele falha pouco, e ninguém sabe atualizá-lo.

O teste para os quatro é o mesmo da equipe do slide: pegue as mudanças do último mês e veja quantas cabem em uma peça. Achar a divisa pelo negócio é assunto de [aula:contexto2].

## De quem é a voz em cada história
Su, Li e Taibi procuraram relatos de volta à peça única e acharam 29 textos sobre **quatro** casos: Istio, uma ferramenta do Prime Video, Segment e InVision. Só um dos textos era acadêmico. O caso do Prime Video sozinho rendeu nove [@su2023, p. 2].

O caso do Istio ensina algo que os outros não ensinam. As partes do sistema de controle eram separadas, com linguagens e equipes próprias, e saíam **sempre na mesma versão, no mesmo dia** [@su2023, p. 3]. A primeira condição desta aula não valia. Pagava-se o prêmio inteiro, e a única coisa que ele compra não era usada. O teste para o seu sistema cabe em uma pergunta: **quando foi a última vez que um serviço seu foi ao ar sozinho?**

A revisão também mostra por que se deve ir à fonte. Ela diz que, na Segment, foi a arquitetura de microsserviços que causou o atraso de todos os destinos por um só [@su2023, p. 4]. A empresa conta o contrário: esse atraso existia com a fila única, e separar o resolveu [@segment2018]. Os motivos da volta foram outros. Um erro assim, copiado, vira "fato conhecido".

Quatro casos não formam tendência. Formam uma conversa muito repetida. E o mais repetido pede cuidado redobrado: a redução de mais de 90% no custo de infraestrutura vale para **uma** ferramenta de monitoramento, e parte do custo antigo vinha de passar imagens por um depósito entre componentes, com um orquestrador que chegou ao limite em cerca de 5% da carga esperada [@su2023, p. 3]. O texto original da empresa não estava mais no endereço citado quando preparamos esta aula, em 29 de dezembro de 2026. O endereço abre uma página institucional. Por isso contamos o caso pela revisão, e não por ele.

Antes de usar uma história em uma decisão, pergunte quem ganha com ela.

| Quem conta | O que tende a aparecer | O que tende a sumir |
|---|---|---|
| empresa que adotou | velocidade, autonomia, contratação | o custo da plataforma e os anos de transição |
| empresa que voltou | alívio, simplicidade, economia | o que a separação resolveu antes |
| fornecedor de nuvem ou de ferramenta | escala, automação | a conta do mês e a saída |
| consultoria | método, maturidade | os projetos que pararam no meio |
| pesquisa em laboratório | tempo e máquina | gente, plantão e anos de uso |

Há também quem não conta. A empresa que tentou, sofreu e seguiu com 80 serviços por falta de fôlego para voltar raramente publica um texto. As duas pontas falam, e o meio cala.

## A dívida diminuiu, na medida que se sabia medir
Uma empresa italiana de 50 desenvolvedores tirou cinco processos de um sistema de contabilidade com 280 mil linhas. Lenarduzzi e outros acompanharam mais de quatro anos do código. Cada serviço novo fez a dívida técnica subir por um tempo. Depois, ela passou a crescer 90% mais devagar do que antes [@lenarduzzi2020, p. 39-40].

É um dos poucos estudos longos, e o resultado é favorável à separação. Três ressalvas o mantêm no lugar. É um caso só. As equipes **reorganizaram** partes do código ao extraí-lo e reaproveitaram a maior parte, sem reescrever tudo [@lenarduzzi2020, p. 30]. Uma arrumação dessas reduz dívida, junto ou separado, e o estudo não separa os dois efeitos. E a ferramenta usada conta problemas dentro de cada programa. A dívida que mora **entre** serviços, como contratos sem dono, dados repetidos e ordem de publicação, não aparece para ela.

Quem trabalha nesses sistemas percebe o ponto cego. Bogner e outros entrevistaram 17 profissionais de dez empresas na Alemanha sobre como mantêm os serviços abertos a mudanças. Quatorze citaram a mesma ferramenta de análise de código como central [@bogner2019, p. 7]. E oito disseram que ficou bem mais difícil avaliar o conjunto. Um deles resumiu: vai bem com cada serviço e está atrasado em tudo o que cruza a fronteira entre eles [@bogner2019, p. 9]. A medida acompanha o que a ferramenta alcança, e o risco mudou de lugar.

## O que as pessoas dizem ter ganhado
Os defensores do estilo têm um argumento que os testes de máquina não respondem. No levantamento de Xiang e outros, 88,24% das pessoas estavam satisfeitas com o desenvolvimento em paralelo, o maior índice entre seis benefícios. O menor foi o de crescimento flexível e automático, com cerca de 49% [@xiang2021, p. 5-6].

Leve o primeiro número a sério. Quem trabalha nesses sistemas sente que as equipes se atrapalham menos, e isso é o motivo da separação. Leve a sério também o que ele não é: opinião de 51 pessoas que escolheram responder, sobre o sistema que elas mesmas ajudaram a construir. O único estudo com comparação que encontramos, o de Saarimäki, não achou diferença e tinha pouca chance de achar.

O segundo número é um aviso para propostas. **Escala é o benefício mais anunciado e o menos satisfeito.** Quem separa para escalar precisa pôr o automatismo no orçamento.

Dezenove arquitetos entrevistados por Baškarada e colegas discordavam até sobre **quando** adotar o estilo [@baskarada2018]. Se especialistas com experiência discordam, uma certeza rápida na sua reunião é um sinal ruim.

## No Brasil, uma coluna vazia e uma lista de motivos para não ir
Uma dissertação da Universidade de Brasília propôs um método de migração e o testou com o sistema de seleção de pessoal de uma organização militar. Os serviços novos passaram por carga: 149 pedidos por segundo, latência média de 99 ms, nenhum erro. Na tabela, ao lado desses números, a coluna do sistema antigo está **vazia**. A organização não autorizou o teste nele [@lopes2021, p. 77].

O autor diz isso com todas as letras, o que é um mérito. Mas o texto em volta conclui que o desempenho foi satisfatório e que os serviços são uma possível estratégia para melhorá-lo. Pode ser. A tabela não diz. **Toda vez que alguém mostrar o número do novo, peça o do velho, medido do mesmo jeito.**

A mesma dissertação traz a lista mais útil que encontramos para a segunda-feira. Não adote pela popularidade; nem porque deu certo na Netflix; nem se o sistema atual atende; nem se isso não resolve o seu problema; nem sem equipe capacitada; nem sem o apoio da direção [@lopes2021, p. 82].

Do lado favorável, Justino relatou a migração de sistemas da Secretaria de Tributação do Rio Grande do Norte. Em setembro de 2017, os pedidos ao sistema novo saltaram de 652 mil para 3,9 milhões por mês, e o tempo médio de resposta ficou em torno de 200 ms [@justino2018, p. 73-74]. É um bom resultado, medido em uso real. A tabela traz pedidos, tempo e pessoas usuárias do sistema novo, mês a mês. Ela não traz o tempo do sistema antigo nem o custo.

Há sinais positivos de quem viveu a mudança. Luz e outros relatam um processo de dois anos em três instituições do governo e ouviram 13 profissionais delas. Relatam menos tempo de desenvolvimento e menos risco na publicação, e também mais necessidade de automatizar publicação e acompanhamento [@luz2018]. Becker, na Universidade Federal de São Carlos, comparou os dois cenários em um sistema de gestão de uma empresa gaúcha, vendido em versões por cliente. O ganho apareceu sobretudo nas mudanças de adaptação [@becker2019]. Dos dois trabalhos, lemos só o resumo.

Esses relatos, juntos, mostram o que pedir a um relato nacional: antes e depois, na mesma medida, com a conta. Medeiros, em 2025, partiu de outra falta, a de uma orientação clara sobre quais atividades e registros são essenciais para migrar, e propôs um processo que cada organização adapta [@medeiros2025]. Um processo desses é um bom lugar para exigir a medida do velho antes de começar.

## Cada cópia de um dado é mais um lugar para corrigir, proteger e apagar
Esta aula recomendou guardar cópia do que se lê, para tirar um serviço da fila. O conselho tem um custo que não aparece no desempenho. O telefone de Anselmo, que morava em uma tabela, passa a morar na agenda, na cobrança e nos avisos.

A lei brasileira dá à pessoa o direito de pedir a correção de dados errados e, em condições definidas, a eliminação [@lgpd, art. 18]. Dado de saúde é sensível, com regras mais estritas [@lgpd, art. 5º e 11]. Quem trata os dados deve protegê-los contra acesso indevido [@lgpd, art. 46]. Para a lei, não importa em quantas caixas o sistema foi dividido. Para quem cumpre a lei, importa muito.

A conta tem a forma da fila. Suponha que apagar um dado em cada lugar falhe em silêncio em 1% das vezes, sem ligação entre os lugares. Com uma cópia, sobra resto em 1% dos pedidos. Com cinco, em $1 - 0{,}99^5 = 4{,}9\%$. E esse defeito não derruba nada, então ninguém é acordado por ele.

Três hábitos seguram o problema. Copie **só os campos** de que precisa: avisos não precisa do motivo da consulta. Dê a cada cópia um **prazo de validade** escrito, para que ela suma sozinha. E mantenha uma **lista de onde cada dado mora**, conferida quando um serviço nasce. Se ninguém consegue escrever essa lista hoje, com uma peça só, separar vai piorá-la. O que a lei exige do seu caso é pergunta para quem cuida da proteção de dados na organização.

## Por que tanta gente foi na mesma direção
Se a evidência é tão desigual, por que o estilo se espalhou? Parte da resposta é que ele resolve um problema real de empresas grandes. Outra parte vem da sociologia.

DiMaggio e Powell descreveram, em 1983, três forças que tornam parecidas as organizações de um mesmo campo: a pressão de quem tem poder sobre elas, a imitação quando há incerteza e a formação comum dos profissionais [@dimaggio1983]. As três cabem aqui, em uma leitura que é desta aula.

- **Pressão.** Um contrato ou um edital pede "arquitetura de microsserviços", sem dizer para quê.
- **Imitação.** Ninguém sabe medir de antemão o que vai funcionar. Copiar uma empresa admirada parece mais seguro do que defender uma escolha própria. Se der errado, muita gente terá errado junto.
- **Formação.** Quem se candidata a uma vaga leu os mesmos livros, e o currículo valoriza a palavra. A pessoa que propõe manter uma peça bem arrumada pode parecer desatualizada.

Blinowski e colegas abrem o próprio artigo com essa desconfiança: esperar, em uma empresa menor, os benefícios contados por Netflix, Amazon e Uber pode ser uma ilusão [@blinowski2022, p. 20357]. E a mesma força age no sentido oposto. Depois de 2023, "voltar ao monólito" também virou moda, apoiada em quatro casos. Imitar a volta é tão pouco argumento quanto imitar a ida.

O antídoto é barato: peça que a proposta seja escrita **sem citar nenhuma outra empresa**. Se sobrar um motivo, ele é seu.

## Quando a separação é a decisão certa
Uma aula sobre quando não usar deve ao leitor o outro lado. A conta muda quando algumas destas condições se juntam.

- **Muitas equipes que já se esperam.** O empate do modelo fica perto de sete, com os números da aula. Com quarenta equipes, ficar junto é o caro.
- **Plataforma pronta.** Criar um serviço leva horas, com esteira, alerta e modelo. Fowler põe isso como pré-requisito: máquina nova em horas, monitoramento básico e publicação rápida. Sem isso, não comece [@fowler2014prereq].
- **Partes de natureza diferente.** Uma transforma vídeo; outra guarda cadastro. Juntas, a primeira tira o ar da segunda.
- **Risco que precisa de parede.** Dado de cartão ou de saúde em um serviço pequeno reduz o que a auditoria precisa olhar.
- **Falha que não pode se espalhar**, em uma parte que ninguém precisa esperar.

Em todas, a fronteira precisa estar **estável**. Errar uma divisa dentro de um programa custa uma tarde. Errar entre serviços custa contrato, dado e publicação. Se a divisa mudou duas vezes no último semestre, ainda não é hora.

## Quem paga e não vota
A separação costuma ser proposta por quem desenha e aprovada por quem assina. Quem carrega a quinta parcela, a do plantão, raramente está na sala. A família que janta sem uma pessoa porque o serviço 9 acordou também não.

Há uma parcela mais silenciosa: a energia. No estudo dos modelos ambientais, o jeito mais comum de coordenar, em que cada parte pergunta sem parar se há trabalho, foi o que mais gastou em vários casos [@rowley2026, p. 5]. Doze serviços parados com duas cópias cada consomem o mês inteiro para esperar.

E há quem perde poder. Em uma peça única com um dono só, a pessoa que conhece tudo manda muito e não consegue tirar férias. Separar pode ser um gesto de justiça interna. Também pode ser usado para o contrário: dar a cada equipe um serviço e nenhuma decisão, e chamar isso de autonomia. Pergunte o que cada equipe poderá **recusar** depois da mudança.

## O plantão foi junto com o serviço, e ninguém assinou
Uma empresa de armários de encomenda, daqueles de prédio e de estação, separou a abertura das portas em um serviço próprio. A equipe de Saulo, com oito pessoas, fez o trabalho em quatro meses, bem feito, e recebeu elogio na reunião geral. Na segunda-feira seguinte, foi para outro projeto. O serviço ficou com a equipe de Quitéria, que cuida dos equipamentos e tem três pessoas. A empresa, as pessoas e os números desta cena são fictícios.

Compare as escalas.

| | Antes, na equipe de oito | Depois, na equipe de três |
|---|---|---|
| Semanas de plantão por pessoa, por ano | 6,5 | 17,3 |
| Chamados de noite, por mês | 9 | 14 |
| Chamados por pessoa, por mês | 1,1 | 4,7 |

O desenho da separação mostrava a seta entre dois sistemas. Não mostrava que uma pessoa sairia de uma semana de plantão em cada oito para uma em cada três. Quando Quitéria perguntou quem tinha decidido, a resposta foi "o serviço é de equipamento, então é de vocês". Era lógico, e ninguém tinha perguntado a ela.

### O que cada um está defendendo
Saulo ouviu "separem até junho" e cumpriu. O projeto novo tem data, e voltar a atender o antigo parece castigo por ter terminado. Quitéria não recusa o serviço. Recusa descobrir às três da manhã como ele funciona. Damião, da equipe dela, tem um filho pequeno e já pediu para sair da escala. Fausto, o gerente dos dois, contou o projeto como encerrado no dia da publicação, porque é assim que o quadro da empresa conta.

Norbert Semmer e colegas dão um nome útil ao que Quitéria sente. **Tarefas ilegítimas** são as que alguém acha que não deveriam lhe caber, por serem desnecessárias ou por fugirem do papel. Em três estudos suíços, elas se associaram a mais ressentimento contra a organização, mesmo descontando outros problemas do trabalho [@semmer2015]. Estudos maiores, publicados em 2025 com 1.734 e 1.037 pessoas, acharam a ligação mais forte nas tarefas fora do papel do que nas desnecessárias. A parte que acompanha cada pessoa ao longo dos meses confirmou só parte do esperado [@stein2025]. Deste último lemos o resumo.

Todos se apoiam no que as pessoas relatam, e nenhum trata de plantão de software. Usamos a ideia para fazer uma pergunta, e não um diagnóstico: o que tornaria **este** plantão legítimo para quem o recebe? Quitéria respondeu sem hesitar: ter sido consultada, ter autoridade para mudar o serviço e ter gente.

### A negociação
Quitéria chegou com um pedido: "devolvam". Saulo respondeu: "não dá". Fausto quase encerrou ali. O que abriu a conversa foi a lista dos 14 chamados, lida um por um. Em dez, nenhuma pessoa esperava: era um alarme de bateria que podia tocar de manhã. Em quatro, havia alguém diante de uma porta fechada.

O combinado teve quatro partes:

1. Os dez alarmes passam para as 8h, com o aceite escrito de Fausto. Se uma bateria acabar de madrugada por causa disso, a decisão foi dele.
2. Por 90 dias, a escala é das duas equipes juntas. Com onze pessoas, cada uma faz menos de duas semanas nesse período.
3. No fim, Quitéria recebe o serviço se os chamados com gente esperando ficarem em até quatro por mês e se ela tiver consertado sozinha ao menos dois.
4. Se não ficarem, o prazo não se prorroga: a empresa contrata, ou a abertura volta para a peça antiga.

O preço foi de Saulo. O projeto novo atrasou três semanas, e ele teve de explicar o atraso de algo que não era defeito seu. A alternativa, deixar com Quitéria, não atrasava projeto nenhum. Só gastava três pessoas em silêncio, até uma delas pedir demissão, e então o custo apareceria em outra folha.

Descanso, sobreaviso e pagamento de plantão têm regra própria, e quem responde por ela é a área de pessoas, com o jurídico. Um acordo entre equipes não substitui isso.

::: exercicio A linha que faltou na proposta
Sua equipe vai separar um serviço de cobrança que outra equipe passará a atender. Escreva a seção "quem atende depois" da proposta, em até sete linhas.
:::
::: solucao
Uma versão: "O serviço passa à equipe de cobrança, que tem quatro pessoas. Hoje, cada uma faz plantão a cada oito semanas, porque dividimos a escala com vocês; depois, seria a cada quatro. Perguntamos à equipe na terça, e a resposta foi: aceitam, se puderem mudar o serviço sem nos pedir e se os alarmes sem cliente esperando ficarem para a manhã. Durante 60 dias, a escala é conjunta. A passagem acontece quando eles tiverem resolvido três chamados sem nós. Isso custa à nossa equipe cerca de duas semanas de trabalho, que já estão no prazo. Se em 60 dias a condição não for cumprida, o serviço fica conosco."

**Correção, de 0 a 5.** Mostra o efeito por pessoa, e não o total de chamados (1). Traz a resposta da outra equipe, e não uma suposição sobre ela (1). Põe na conta de quem separa o custo da passagem (1). Condição de passagem que se verifica (1). Diz o que acontece se ela falhar (1).
:::

**Um degrau acima.** Uma principal não aprova desenho de separação sem a escala dos dois lados, antes e depois. Uma diretora olha para o elogio na reunião geral: ela aplaudiu a publicação, e a publicação era metade do trabalho. Enquanto "pronto" significar "no ar", toda equipe rápida deixará um plantão para uma equipe calada. Uma mudança pequena resolve mais que um discurso: o projeto só conta como entregue quando quem ficou com ele diz que ficou.

# agora
## Exercícios, da viagem de rede à decisão com dados que brigam
::: exercicio 1. O laço escondido
A tela de faturamento das clínicas mostra 50 cobranças. Para cada uma, o serviço de cobrança pede o nome do paciente ao de fichas e o do convênio a outro serviço. Cada ida e volta leva 2 ms, e as chamadas são feitas uma depois da outra. Quanto tempo é só viagem? Proponha duas mudanças e refaça a conta.
:::

::: solucao
São $50 \times 2 = 100$ viagens, ou 200 ms.

*Pedir em lote.* Uma chamada com os 50 pacientes e uma com os convênios: 2 viagens, 4 ms. Muda o contrato dos dois serviços, que passam a aceitar listas.

*Guardar cópia.* A cobrança guarda nome e convênio quando a cobrança nasce: 0 viagem. O nome pode ficar desatualizado, o que costuma ser aceitável, e até desejável, em um documento que registra um momento.

Fazer as chamadas ao mesmo tempo ajuda no tempo e não no número: são 100 viagens que ainda ocupam os outros serviços.
:::

::: exercicio 2. Quem é obrigatório?
Uma loja fictícia tem catálogo, preço, estoque, recomendação e avaliação. Cada serviço fica 99,8% do tempo no ar. Hoje a página do produto só abre com os cinco. Calcule a disponibilidade. Depois escolha quem pode faltar e refaça. Dê o pior caso sem supor independência.
:::

::: solucao
Com cinco: $0{,}998^5 = 99{,}0\%$. O pior caso é $1 - 5 \times 0{,}002 = 99{,}0\%$. Em um mês de 720 horas, são cerca de 7 horas fora.

Recomendação e avaliação podem faltar sem impedir a compra. O estoque pode ser mostrado com um aviso e conferido no pagamento. Restam catálogo e preço: $0{,}998^2 = 99{,}6\%$, cerca de 3 horas.

O preço merece discussão. Mostrar um preço guardado há uma hora mantém a página no ar e cria uma promessa. Quem decide se a loja honra o preço antigo é o negócio, e não a equipe de tecnologia.
:::

::: exercicio 3. A folga, demonstrada
Uma carga $R$ é dividida em $n$ partes iguais, com a regra $r + \beta\sqrt{r}$. Mostre que o custo **proporcional** da separação é maior para sistemas pequenos. Calcule para $\beta = 2$ e $n = 4$, com $R = 4$ e com $R = 400$.
:::

::: solucao
O aumento é $\beta\sqrt{R}(\sqrt{n}-1)$, e o total junto é $R + \beta\sqrt{R}$. A razão é

$$ \frac{\beta\sqrt{R}(\sqrt{n}-1)}{R + \beta\sqrt{R}} = \frac{\beta(\sqrt{n}-1)}{\sqrt{R} + \beta}. $$

O numerador não depende de $R$, e o denominador cresce com ele. Logo a razão cai quando $R$ aumenta. $\blacksquare$

Com $R = 4$: $2 \times 1 / (2 + 2) = 50\%$ a mais. Com $R = 400$: $2 / (20 + 2) = 9\%$ a mais.

É a versão em fórmula de "a escala de quem inventou não é a sua". A mesma decisão, em um sistema cem vezes maior, custa em proporção cinco vezes menos.
:::

::: exercicio 4. O ponto de empate com os seus números
Uma empresa tem 9 equipes. Medidas: 6 horas por mês perdidas por par de equipes; 2 serviços por equipe; 10 horas por serviço; 40% das mudanças continuariam atravessando. A separação compensa? O que você mediria melhor antes de responder?
:::

::: solucao
O empate é $1 + \frac{2 \times 2 \times 10}{6 \times 0{,}6} = 1 + 11{,}1 = 12{,}1$ equipes. Com 9, fique junto.

Confira pelos totais. São 36 pares, 216 horas de espera, das quais a separação tira 60%, ou 129,6. Operar 18 serviços custa 180. Faltam cerca de 50 horas para empatar.

O número mais frágil é o das 6 horas por par. Ele supõe que todos os pares se atrapalham igual. Se quase toda a espera estiver entre três equipes, separe **o que essas três dividem** e deixe o resto. O segundo número a conferir é o dos 40%, que depende do corte proposto e deveria vir do histórico de mudanças.
:::

::: exercicio 5. O estudo que não achou nada
Em uma reunião, alguém projeta: "Pesquisa com 60 projetos prova que microsserviços não mudam a velocidade". O estudo comparou 20 projetos com microsserviços e 40 sem, e não achou diferença significativa. Com a aproximação da aula, qual é o menor efeito que ele perceberia em 80% das vezes? Escreva a frase que deveria estar no slide.
:::

::: solucao
O erro padrão é $\sqrt{1/20 + 1/40} = 0{,}274$. O multiplicador é $1{,}96 + 0{,}84 = 2{,}80$. O menor efeito visível é $2{,}80 \times 0{,}274 = 0{,}77$ desvio, quase o que se costuma chamar de grande.

Uma frase honesta: "Um estudo pequeno não encontrou diferença. Ele só teria boa chance de perceber um efeito quase grande, então um ganho pequeno ou médio continua possível".

Falta perguntar o que foi chamado de velocidade, de onde vieram os projetos e se o plano do estudo foi publicado antes dos dados. A última pergunta importa porque um plano registrado impede escolher, depois, a medida que deu certo.
:::

::: exercicio 6. Prova de qualificação: a cooperativa de crédito
Uma cooperativa de crédito fictícia tem 4 equipes e um sistema único. A proposta é separar em 9 serviços em um ano. O dossiê traz:

- Em seis meses, 11 entregas ficaram prontas e esperaram, em média, 8 dias. Em 9 das 11, o que segurava era a bateria de testes, que leva 5 horas e falha por motivos alheios uma em cada três vezes.
- O módulo de simulação de empréstimo usa 70% do processador entre 11h e 14h.
- O fornecedor da nuvem apresentou um caso com "90% de economia".
- A auditoria pede que os dados de cartão, hoje no mesmo banco, tenham acesso separado até dezembro.
- O plantão é de três pessoas. Uma pediu para sair dele.
- A diretora de tecnologia assumiu há dois meses e veio de uma empresa com 300 serviços.

Escreva a recomendação em uma página: o que fazer, em que ordem, o que recusar, o que falta saber e o que faria você mudar de ideia.
:::

::: solucao
**Uma resposta defensável.**

*Primeiro, os testes.* Nove de onze esperas vêm deles, 82%. Separar em nove serviços não conserta testes que falham por motivos alheios, como a própria Segment descobriu. Consertar os testes custa semanas e devolve a maior parte dos 8 dias.

*Depois, uma separação com motivo próprio: cartões.* Há prazo, exigência externa e uma parede que faz sentido. É uma peça só, com dado próprio.

*Em seguida, medir a simulação.* Ela usa processador, e o resto, provavelmente, não. É candidata a sair. Antes, tente mais cópias do sistema inteiro entre 11h e 14h e compare a conta.

*O que recuso.* Nove serviços em um ano, com três pessoas de plantão e uma de saída. Recuso também os "90%", até ver o que foi medido, em que sistema e por quem.

*O que falta.* Quais mudanças atravessariam os nove serviços. O custo mensal por serviço nessa equipe. Quem atenderia de madrugada.

*O que me faria mudar.* Testes consertados e, três meses depois, a espera ainda acima de 3 dias, agora por disputa entre equipes. Aí a separação ataca a causa certa.

*Sobre a diretora.* A experiência dela é um dado valioso e vem de outro tamanho. Uma boa pergunta para ela, sem ironia: que plataforma aquela empresa tinha quando passou dos primeiros vinte serviços?

**Critérios de correção (10 pontos).**

| Critério | Pontos |
|---|---|
| identifica os testes como causa principal, com 9 de 11 | 3 |
| separa cartões pelo prazo e pela proteção, e não por estilo | 2 |
| propõe alternativa barata para a simulação e uma medida | 1 |
| trata o plantão como limite real | 2 |
| recusa o número do fornecedor com a pergunta certa | 1 |
| diz o que mudaria a decisão, com valor | 1 |

Uma resposta que mantenha tudo junto também pode ir bem, desde que resolva a exigência da auditoria. Uma que aceite os nove serviços precisa explicar quem faz plantão e por que os testes deixariam de falhar.
:::

## Uma pesquisa pequena: quanto custa, em horas, manter um serviço no ar?
**Pergunta.** Quantas horas por mês um serviço consome sem ganhar função nova, e o que faz esse número variar?

**Por que vale.** O número de 14 horas desta aula é inventado, e a decisão inteira gira em torno dele. Não encontramos nesta busca um estudo que o medisse em várias empresas.

**Dados.** Dois meses de registro em três a cinco equipes que concordem em participar, com permissão da empresa e das pessoas. Registre por serviço, nunca por pessoa.

**Método.** Classifique cada tarefa em cinco tipos: atualização, alerta, certificado e acesso, esteira, plantão. Some por serviço. Compare serviços novos e antigos, com e sem modelo padrão, muito e pouco usados.

**Piloto.** Uma equipe, duas semanas, duas pessoas classificando as mesmas tarefas para medir a concordância.

**Ameaças.** Anotar tempo muda o comportamento e cansa. Um mês com incidente grave distorce a média: mostre também a mediana. Equipes que aceitam participar podem ser as mais organizadas.

**O que mudaria a conclusão.** Se o custo quase não depender do número de serviços, porque a plataforma absorve tudo, a quinta parcela desta aula, a de gente, perde força, e a decisão passa a girar em torno de dado e falha.

# lembrar
## O que está firme e o que é palpite educado
| Afirmação | Tipo de apoio |
|---|---|
| obrigatórios em fila reduzem a disponibilidade, com ou sem independência | prova |
| dividir a folga nunca diminui o total de máquinas, em cargas parecidas | prova, sobre uma regra aproximada |
| conversa miúda entre serviços custa tempo | várias medidas, na mesma direção |
| com pouca carga e custo igual, a peça única rende mais | um estudo controlado, com dois serviços |
| equipes separadas trabalham melhor em paralelo | satisfação declarada, sem comparação |
| microsserviços encurtam o tempo para fechar um pedido | uma comparação, em projetos abertos: sem diferença, com poder muito baixo |
| voltar para uma peça economiza | quatro casos, contados por quem voltou |
| um serviço custa 14 horas por mês | número inventado para a aula |

## O debate de hoje: uma terceira saída
Por anos, a escolha foi apresentada como dupla. Ghemawat e outros propõem separar duas decisões que andavam coladas: escreve-se um programa só, dividido em componentes, e **na hora de publicar** se decide o que roda junto [@ghemawat2023, p. 110-111]. No protótipo, há dois ganhos que costumam ser contados como um. Trocar o formato dos dados e o transporte, ainda com tudo separado, levou a mediana de 5,47 para 2,66 milissegundos. Juntar os onze componentes no mesmo processo levou de 2,66 para 0,38 [@ghemawat2023, p. 114-115].

Uma pesquisa da Universidade de São Paulo testou uma versão modesta da ideia com ferramentas comuns: pôr vários serviços no mesmo contêiner. Buzato comparou uma loja de demonstração com um serviço por contêiner e com os oito em um só, na nuvem, com aumento automático de cópias. Com pouca gente, **separado** saiu mais barato: 171 dólares estimados por mês, contra 201. Com carga média ou alta, **junto** custou de 7% a 8% menos. Na carga alta, junto atendeu 99,5% dos pedidos, contra 91,8% [@buzato2025, p. 49, 52]. Sem o aumento automático, juntar demais trouxe disputa por recursos [@buzato2025, p. 66]. É uma aplicação de teste, com oito serviços. O recado é que o melhor agrupamento **muda com a carga**, e por isso vale a pena deixá-lo fácil de rever.

Se a ideia vingar, boa parte desta aula muda de lugar: rede e folga viram um ajuste de implantação. Gente e dado, não. A equipe continua precisando saber o que é seu, e duas partes com regras comuns continuam precisando de uma transação. O próprio grupo aponta o que segue em aberto, como conviver com dados gravados por versões diferentes [@ghemawat2023, p. 114]. O que há de novo nessa linha, e seus limites, está em [aula:modular].

## Problemas em aberto
::: aberto A velocidade das equipes, medida com comparação
É a promessa central, e a única comparação que encontramos teve poder de 0,055 [@saarimaki2025, p. 22]. **Método:** acompanhar, em uma mesma empresa, pares de áreas parecidas em que uma separa e a outra só arruma módulos e esteira, com o tempo entre pedido e uso como medida. **Ameaça:** a empresa separa primeiro onde dói mais, e o que dói mais tende a melhorar de qualquer jeito. **O que mudaria a conclusão:** ganho claro da separação mesmo quando a outra área recebeu o mesmo investimento.
:::

::: aberto A dívida que mora entre os serviços
Lenarduzzi e outros mediram a dívida dentro do código [@lenarduzzi2020]. Falta contar contratos sem dono, dados repetidos e versões antigas que ninguém desliga. **Método:** definir três contagens, aplicá-las por um ano a sistemas abertos e comparar com o esforço para mudar uma regra que atravessa serviços. **Ameaça:** projetos abertos raramente têm a operação completa. **O que mudaria a conclusão:** contagens que não preveem esforço nenhum.
:::

::: aberto Pesquisar com sistemas do tamanho certo
Winchester e outros mostram que suposições comuns em pesquisa divergem do que se vê em produção na Alibaba [@winchester2025, p. 1]. O problema tem um espelho: os números das gigantes também não descrevem a empresa com vinte serviços. **Método:** publicar rastros anônimos de sistemas médios, com a mesma forma de medir. **Ameaça:** poucas empresas médias aceitam. **O que mudaria a conclusão:** um retrato parecido nas duas escalas.
:::

## Uma folha para a próxima reunião
1. Qual dor a separação resolve? Quantas vezes ela aconteceu nos últimos seis meses?
2. O que já se tentou de mais barato?
3. Quantas horas por mês custa manter um serviço **aqui**? Quem anotou?
4. Quais partes precisam estar no ar para a operação principal? Quantas serão depois?
5. Que regra não pode ser violada nem por um minuto? Ela fica inteira de um lado?
6. Das últimas vinte mudanças, quantas caberiam em uma peça só do desenho proposto?
7. Quem atende às três da manhã? Essa pessoa está na sala?
8. Qual **uma** peça sai primeiro, e que número diria que deu errado?

Se as respostas 1, 3 e 6 não existirem, a reunião ainda não é sobre arquitetura. É sobre medir.

## O que faria esta aula mudar de opinião
Três coisas. Um estudo com comparação que mostrasse equipes pequenas entregando melhor com muitos serviços, sem plataforma pronta. Uma queda grande e medida no custo fixo por serviço, para empresas comuns. E ferramentas que devolvam a transação entre serviços com custo parecido ao de um banco só.

Por enquanto, a posição é esta: **comece com uma peça bem dividida, tire a primeira parte por um motivo medido, e prefira a que ninguém precisa esperar.** Se o próximo passo for avisar em vez de chamar, siga para [aula:eventos]. Se for comparar estilos com critérios e pesos, para [aula:matrizestilo].
