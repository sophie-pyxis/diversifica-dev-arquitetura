# ideia
## Um acesso mora em cinco lugares, e o contrato só fecha um
Na primeira passada, a conta do Rui saiu na mesma tarde. Amparo registrou a hora e passou à Lia. Faltou uma pergunta: **o acesso** do Rui acabou naquela hora?

A conta era uma das coisas que o deixavam entrar. Para consertar o telhado e o alarme, Rui recebeu também um endereço liberado na rede, uma senha no sistema do fabricante do alarme, uma sessão aberta no computador da portaria e um certificado que o equipamento da obra usa para falar com a cooperativa. Cinco portas. O contrato fechava uma.

::: definicao Acesso, nesta aula
Tudo o que faz um pedido ser aceito hoje: a **conta**, a **sessão** já aberta, a **credencial** que uma máquina guarda (chave ou certificado), o **caminho** liberado na rede e as **contas de fora**, em sistemas que a casa não administra. Um acesso termina quando o último deles para de funcionar.
:::

A definição é nossa, e a última frase é a que muda o trabalho. Quem retira pensa no primeiro que se fecha. Quem ataca procura o último que ficou.

::: teorema O acesso dura o quanto durar a porta mais lenta
Uma pessoa pode entrar por $n$ meios independentes. O meio $i$ deixa de funcionar $t_i$ dias depois do fim do contrato. O tempo em que ainda é possível entrar é $\max_i t_i$. Reduzir qualquer $t_i$ que não seja o maior não muda esse tempo.
:::

::: demonstracao
No dia $d$ ainda se entra se algum meio funciona, isto é, se existe $i$ com $t_i > d$. Isso vale exatamente enquanto $d < \max_i t_i$. Se o meio $j$ não é o maior, trocar $t_j$ por um valor menor deixa o máximo igual.
:::

```svg alt="Cinco barras de dias depois do fim do contrato: conta, zero dias; sessão, meio dia; endereço na rede, 26; senha no sistema do fabricante, 26; certificado, 304" legenda="Cada barra é uma porta do Rui, em dias depois de 30 de novembro de 2026. A barra de cima é a que o relatório mostra. A de baixo é a que decide. Números inventados."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="200" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">dias até fechar cada porta</text><text x="20" y="58" font-size="15" fill="#e6edf3" text-anchor="start">conta</text><rect x="20" y="65" width="4" height="18" rx="4" fill="#34d399"/><text x="32" y="80" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">0</text><text x="20" y="110" font-size="15" fill="#e6edf3" text-anchor="start">sessão aberta</text><rect x="20" y="117" width="4" height="18" rx="4" fill="#34d399"/><text x="32" y="132" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">½</text><text x="20" y="162" font-size="15" fill="#e6edf3" text-anchor="start">endereço na rede</text><rect x="20" y="169" width="25" height="18" rx="4" fill="#facc15"/><text x="53.480000000000004" y="184" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">26</text><text x="20" y="214" font-size="15" fill="#e6edf3" text-anchor="start">senha no fabricante</text><rect x="20" y="221" width="25" height="18" rx="4" fill="#facc15"/><text x="53.480000000000004" y="236" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">26</text><text x="20" y="266" font-size="15" fill="#e6edf3" text-anchor="start">certificado</text><rect x="20" y="273" width="298" height="18" rx="4" fill="#fb8b8b"/><text x="325.92" y="288" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">304</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M20 282H318"/></circle></svg>
```

A automação da Girassol desliga a conta à meia-noite. É um bom controle, e a barra dele tem comprimento zero. O certificado do equipamento vence em 30 de setembro de 2027, 304 dias depois. **O painel que mede "tempo até desligar a conta" ficaria verde com o Rui ainda conectado.**

## A norma usa verbos diferentes, e cada verbo pede uma prova
Três parágrafos do mesmo artigo tratam do assunto da aula [@cmn4893, art. 3º, §§ 9º, 11 e 12]. Lidos depressa, dizem "tenha controles". Lidos pelos verbos, dizem coisas distintas.

| Verbo do texto | Sobre o quê | O que prova |
|---|---|---|
| **Limitar** o acesso à rede | Pessoas credenciadas e aparelhos autorizados | Uma tentativa com aparelho estranho, recusada |
| **Revisar** permissões, de modo periódico e tempestivo | Em especial, terceirizados | O que saiu, e quantos dias depois do motivo |
| **Implementar** múltiplos fatores | Entrada na rede a partir de fora | Uma tentativa só com senha, recusada, por **cada** caminho |
| **Segmentar** a rede | Produção e processos críticos | Uma conexão que devia falhar, falhando |
| **Identificar, analisar, tratar** eventos atípicos | Produção, sobretudo à noite e em dia não útil | Um caso real, do aviso ao desfecho |
| **Validar** certificados revogados, de modo tempestivo | Junto às autoridades certificadoras | Um certificado revogado de teste, recusado |

Repare na coluna da direita. Quase todas as provas são **tentativas que falham**. Um arquivo de configuração mostra a intenção. Uma recusa mostra o efeito.

::: definicao Prova por efeito, nesta aula
O registro de uma tentativa combinada, feita por quem pode fazê-la, em que o controle deveria dizer não. Traz a hora, a origem, o destino, o que se esperava e o que aconteceu.
:::

"Combinada" é parte da definição. Testar a porta de alguém sem autorização é invasão, mesmo com boa intenção. O pedido vai por escrito a quem responde pela segurança, com data, alcance e telefone de quem interrompe.

## "Terceirizado" cobre pessoas que ninguém chama assim
A norma pede atenção em especial aos **colaboradores terceirizados com acesso aos recursos computacionais** [@cmn4893, art. 3º, § 9º, II]. Na Girassol, a palavra trouxe à cabeça o Rui e a Lia. Amparo fez outra lista, a de quem entra e **não aparece na folha de pagamento**:

- a auditora externa, que vem dois meses por ano e tem leitura de quase tudo;
- a técnica do fabricante do alarme, que entra de longe, com uma conta que a cooperativa não criou;
- o estagiário, que sai pela escola;
- o fornecedor do fornecedor, que Jonas nunca viu;
- a pessoa aposentada que continua ajudando no fechamento do ano.

Cada caso tem um evento que encerra o vínculo, e nenhum passa pelo mesmo setor. Para uns, é uma data. Para outros, o fim de um projeto ou uma conversa no corredor. **A revisão falha onde o fim do vínculo não gera papel.** O critério útil não é o tipo de contrato. É a pergunta "quando esta pessoa for embora, que setor fica sabendo?". Se a resposta for "nenhum", a conta precisa nascer com data.

## Quem participa do Pix tem um texto mais apertado
A resolução fala em revisão periódica e tempestiva, sem número. O Manual de Segurança do SFN, na versão de 9 de novembro de 2026, fala em revisão **trimestral de todos os acessos** do ambiente do Pix, em segundo fator para credenciais privilegiadas e em mais de uma aprovação para conceder um acesso privilegiado, com prazo até 7 de fevereiro de 2027 [@manualseg2026, p. 10-11]. [aula:regula60] põe os dois textos lado a lado, e [aula:pixstr] trata do ambiente.

A revisão a cada três meses da Girassol, que na primeira passada era escolha da casa, pode ser obrigação para uma parte dela. Pergunte à conformidade **que parte**.

## O que fica com as vizinhas
Quanto cada pessoa pode fazer depois que entra, e por que a revisão que aprova tudo acontece, em [aula:menorpriv]. Papéis e atributos, em [aula:rbac]. A ideia de não confiar no lugar de onde o pedido vem, em [aula:zerotrust]. Se a lista de quem saiu está completa, em [aula:controleevidencia]. Onde guardar chaves, em [aula:cripto]. Os certificados do Pix e do STR, em [aula:pixstr].

Aqui ficam: a porta que ninguém listou, a regra de rede que não decide nada, a lista de revogados que chega velha, os avisos da madrugada e a pessoa que descobre pela porta que perdeu o trabalho.

# imagine
## O crachá acerta no esquecimento e esconde as outras chaves
**Onde acerta.** Ninguém fez nada de errado em dezembro. A porta aberta é resultado de um **não acontecimento**, e não acontecimentos não aparecem em relatório de incidente. Só uma lista os mostra.

**Onde engana.** O crachá é um objeto só, e devolvê-lo resolve. No sistema, a pessoa sai com cópias que nem sabe que tem. Rui ficou surpreso com a conta. Ficaria mais surpreso com o certificado, que está no equipamento e nunca passou pela mão dele.

**O que esconde.** Alguém contou ao Rui que a obra tinha acabado. Houve um aperto de mão, talvez um café. A porta não faz isso. Quando a única mensagem que a pessoa recebe é uma luz vermelha, o controle funcionou, e outra coisa quebrou. A parte "Quebre de propósito" conta essa história.

# preveja
## Cinco apostas sobre portas
Escreva os seus números antes de ler.

**De cada cem instituições supervisionadas pelo Banco Central, quantas declaram revogar acessos? E quantas declaram revisar as permissões de modo periódico, em especial as de terceirizados?** 87 e 75, no levantamento com 1.365 instituições publicado em outubro de 2026 [@ref2026, p. 87]. A distância entre os dois números é a história do Rui: doze em cada cem sabem retirar e não declaram uma rotina para descobrir **de quem**.

**E segundo fator para entrar na rede a partir de fora?** 72 [@ref2026, p. 87]. A resolução o exige desde dezembro de 2025, e o prazo de adaptação acabou em 1º de março de 2026 [@cmn5274, art. 2º]. O levantamento foi feito no primeiro semestre, e o relatório não diz em que semana cada uma respondeu.

**Um defeito grave permitiu copiar a chave secreta de muitos sites, em abril de 2014. Três semanas depois, quantos dos certificados atingidos tinham sido revogados?** Menos de 13 em cada cem. Mais de 87% continuavam valendo, e 73% nem tinham sido trocados [@zhang2014]. O caso recebeu enorme atenção.

**Entre 84 conjuntos de regras de firewall de empresas, quantos tinham uma regra do tipo "daqui para qualquer lugar, qualquer serviço"?** Mais de 60% [@wool2009, p. 9]. São dados de 2003 a 2005, de clientes de uma ferramenta de análise, e o autor avisa que a amostra pode pender para os casos mais complicados [@wool2009, p. 4].

**Quantas horas da semana ficam fora do expediente da Girassol?** Ela abre das 7h às 20h, de segunda a sexta. São 65 horas abertas, em 168. Sobram 103, ou **61%**. "À noite e em dias não úteis" soa como exceção e é a maior parte do tempo.

```svg alt="Sete colunas, uma por dia, com 24 horas cada. O expediente ocupa das 7h às 20h de segunda a sexta; todo o resto é fora do expediente" legenda="Azul: a cooperativa aberta. Roxo: noite e fim de semana, 61% do tempo. É essa área que a norma pede para vigiar com mais atenção."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">as 168 horas de uma semana</text><text x="82" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">seg</text><rect x="64" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><rect x="64" y="109" width="38" height="91" fill="#6aaeff"/><text x="128" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">ter</text><rect x="110" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><rect x="110" y="109" width="38" height="91" fill="#6aaeff"/><text x="174" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">qua</text><rect x="156" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><rect x="156" y="109" width="38" height="91" fill="#6aaeff"/><text x="220" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">qui</text><rect x="202" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><rect x="202" y="109" width="38" height="91" fill="#6aaeff"/><text x="266" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">sex</text><rect x="248" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><rect x="248" y="109" width="38" height="91" fill="#6aaeff"/><text x="312" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">sáb</text><rect x="294" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><text x="358" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">dom</text><rect x="340" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><text x="56" y="72" font-size="15" fill="#a9b7c6" text-anchor="end">0h</text><text x="56" y="114" font-size="15" fill="#a9b7c6" text-anchor="end">7h</text><text x="56" y="204" font-size="15" fill="#a9b7c6" text-anchor="end">20h</text><text x="56" y="232" font-size="15" fill="#a9b7c6" text-anchor="end">24h</text><rect x="64" y="246" width="16" height="16" rx="3" fill="#6aaeff"/><text x="88" y="259" font-size="15" fill="#6aaeff" text-anchor="start">aberta: 65 h</text><rect x="206" y="246" width="16" height="16" rx="3" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><text x="230" y="259" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">fora: 103 h</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="7s" repeatCount="indefinite" path="M83 62V226M129 62V226M175 62V226M221 62V226M267 62V226M313 62V226M359 62V226"/></circle></svg>
```

## Por que erramos para o mesmo lado
Em quase todas, a aposta comum é otimista, e pelo mesmo motivo. Imaginamos o momento em que alguém **faz** alguma coisa: revoga, troca, escreve a regra. A porta aberta mora no intervalo em que ninguém fez nada, e o intervalo não tem cena para lembrar.

São porcentagens do que cada instituição declara sobre si mesma, e o próprio relatório avisa que elas não substituem uma avaliação da efetividade [@ref2026, p. 86]. Se houver erro, o palpite mais prudente é que o retrato esteja melhor do que a casa.

# rodar
## Procurar as portas do Rui levou uma tarde e achou cinco
Amparo refez o caminho com uma pergunta só, feita a cinco pessoas: "como o Rui entrava aqui?". Não perguntou "que acessos ele tem", porque essa pergunta recebe a lista do sistema de contas.

| Quem respondeu | O que contou | Estava na revisão? |
|---|---|---|
| Sistema de contas | Uma conta, já desligada | Sim |
| Portaria | "O computador daqui fica ligado com a senha dele" | Não |
| Redes | Um endereço liberado para a obra, sem data | Não |
| Noa, que acompanhou o serviço | Uma senha no sistema do fabricante do alarme | Não |
| O próprio Rui | "O aparelho do alarme manda dados para vocês, não manda?" | Não |

A última resposta é a mais útil, e quase ninguém a pede. **Quem sai sabe por onde entrava.** Uma conversa de dez minutos no último dia vale mais que uma varredura, e é também um jeito decente de se despedir.

Daí sai a primeira medida que recomendamos trocar. No lugar de "tempo até desligar a conta", conte o **tempo até a última porta**, com a lista de portas ao lado. No caso do Rui, a primeira medida dava 26 dias. A segunda, no dia da revisão, ainda não tinha terminado.

## A regra que nega terceiros pode não negar ninguém
Um firewall lê as regras em ordem e para na primeira que serve. Uma regra correta, no lugar errado, vira enfeite. A Girassol tem quatro, de cima para baixo. A segunda foi escrita durante a obra, quando equipe e terceirizados estavam no mesmo grupo.

O programa faz o que uma pessoa não faz por cansaço: experimenta **todas** as combinações de origem e porta, pergunta se terceiros alcançam a produção e conta quantas vezes cada regra decide.

```python rodar
from itertools import product

ORIGENS = ["terceiros", "escritório", "aplicativo"]
PORTAS = ["web", "banco", "admin"]
# (nome, origens, portas para a produção, ação)
regras = [
    ("1 app usa o banco", {"aplicativo"}, {"banco"}, "deixa"),
    ("2 equipe interna", {"escritório", "terceiros"}, {"web", "admin"}, "deixa"),
    ("3 nega terceiros", {"terceiros"}, set(PORTAS), "nega"),
    ("4 nega o resto", set(ORIGENS), set(PORTAS), "nega"),
]


def decide(lista, origem, porta):
    for nome, de, para, acao in lista:
        if origem in de and porta in para:
            return acao, nome


def conferir(lista):
    ruins = []
    for porta in PORTAS:
        acao, nome = decide(lista, "terceiros", porta)
        if acao == "deixa":
            ruins.append((porta, nome))
    pares = product(ORIGENS, PORTAS)
    usos = [decide(lista, o, p)[1] for o, p in pares]
    print("terceiros entram por:", ruins or "nenhuma")
    for nome, *_ in lista:
        print(f"  {nome:<18} decide {usos.count(nome)} de 9")


conferir(regras)
print("subindo a regra 3:")
conferir([regras[2], regras[0], regras[1], regras[3]])
```

Na primeira lista, terceiros entram por duas portas, e a regra que os nega decide **uma** combinação de nove. Quem abre o arquivo vê "nega terceiros" e fica tranquilo. Subir a regra uma posição acima resolve, sem escrever nada novo.

::: teorema Quando uma regra não faz nada
Em uma lista lida de cima para baixo, em que vale a primeira regra que serve, uma regra nunca decide se, e somente se, todos os pedidos que ela cobre já são cobertos pelas anteriores. Trocar de lugar duas regras vizinhas só muda o resultado se elas cobrem algum pedido em comum e mandam coisas diferentes.
:::

::: demonstracao
A regra $k$ decide um pedido quando ela o cobre e nenhuma anterior o cobre. Ela nunca decide exatamente quando não sobra pedido assim: tudo o que ela cobre está na união das anteriores.

Agora, duas regras vizinhas. Se um pedido não é coberto pelas duas, a que o cobre (se alguma) decide, na ordem que for. Se é coberto pelas duas, decide a que vier primeiro; a troca só aparece no resultado quando as ações diferem.
:::

A segunda metade do teorema tem uso diário. Diz quando uma arrumação é inofensiva, e quando "só organizei a lista" mudou a segurança da casa.

Pessoas se confundem com isso à medida que a lista cresce. Avishai Wool, da Universidade de Tel Aviv, examinou 84 conjuntos de regras de empresas e achou que os mais complexos traziam mais erros, nos dois fabricantes estudados [@wool2009, p. 3-4, 9-10]. Os dados vieram de clientes de uma ferramenta de análise, o que pode puxar a amostra para os casos difíceis. No Brasil, André Favero já tratava em 2007, em dissertação na Universidade Federal do Rio Grande do Sul, da diferença entre conferir as regras **contra a política** e conferir as regras **entre si** [@favero2007]. A primeira exige uma política escrita, e o resumo dele observa que a maioria das organizações não a tem.

::: limite O que o programa não vê
Ele confere uma lista. Uma rede de verdade tem várias, em aparelhos diferentes, e mais as regras do provedor de nuvem. Ari Fogel e colegas construíram uma ferramenta que calcula o efeito do conjunto e a usaram em duas redes de universidades que funcionavam bem, em que ninguém conhecia defeito [@fogel2015, p. 10]. Somando a tabela do artigo, foram 191 violações; quem operava as redes confirmou 119 como comportamento indesejado, e 33 tinham sido corrigidas quando o texto foi escrito [@fogel2015, p. 11]. **Funcionar não é sinal de estar certo.** É sinal de que ninguém reclamou.
:::

## Seis redes têm trinta direções, e o desenho mostra cinco
A Girassol separou a rede em seis partes: escritório, terceiros, agências, produção, cópias de segurança e administração. O desenho tem cinco linhas, as conexões que alguém planejou. O que precisa ser conferido é o resto.

Cada par tem duas direções, porque "A alcança B" e "B alcança A" são regras diferentes. São $6 \times 5 = 30$. Cinco devem funcionar, e elas já têm quem reclame se falharem. **As outras 25 devem falhar, e ninguém reclama quando funcionam.** Em uma casa com dez partes, seriam 90 direções.

Trinta tentativas cabem em uma manhã, com um programa pequeno e uma autorização assinada. Se não couberem, comece pelas que chegam à produção e às cópias de segurança: dez direções. Vale repetir quando alguém mexe nas regras, e não por calendário.

| Resultado | Leitura |
|---|---|
| Devia funcionar e funciona | Nada a fazer |
| Devia falhar e falha | A prova que o § 11, I, pede |
| Devia falhar e **funciona** | O achado. Descubra desde quando antes de fechar |
| Devia funcionar e falha | Alguém contornou por outro caminho. Procure qual |

A quarta linha ensina mais do que parece. Se uma conexão planejada está fechada há meses e o trabalho continua saindo, os dados passam por algum lugar que não está no desenho.

Duas recusas seguidas também não provam isolamento. O escritório não alcança a produção, e o servidor de impressão alcança os dois. Seguir caminhos com paradas no meio é assunto de [aula:zerotrust].

## A lista de revogados chega sempre um pouco velha
Um parceiro avisa: a chave vazou. A autoridade certificadora cancela o certificado. Quanto tempo a cooperativa ainda o aceita?

Três relógios andam. A autoridade demora $a$ horas para registrar. Ela publica a lista a cada $T$ horas. A cooperativa busca a lista a cada $D$ horas.

::: teorema A idade da lista
Se o registro cai em um momento qualquer entre duas publicações, e a publicação cai em um momento qualquer entre duas buscas, o certificado cancelado continua aceito, em média, por
$$ a + \frac{T}{2} + \frac{D}{2} $$
horas, e no pior caso por quase $a + T + D$.
:::

::: demonstracao
Do registro até a próxima publicação passa um tempo uniforme entre $0$ e $T$, com média $T/2$. Dessa publicação até a próxima busca, um tempo uniforme entre $0$ e $D$, com média $D/2$. As médias se somam, com ou sem relação entre os tempos. O pior caso toma os dois máximos.
:::

| Registro | Publicação | Busca | Média | Pior caso |
|---|---|---|---|---|
| 4 h | A cada 24 h | A cada 24 h | 28 h | 52 h |
| 4 h | A cada 24 h | A cada hora | 16,5 h | 29 h |
| 4 h | A cada hora | A cada hora | 5 h | 6 h |

```svg alt="Linha do tempo: a chave vaza, 4 horas até o registro, 12 até a lista sair, 12 até a busca; 28 horas em média. Com um telefonema, menos de 1 hora" legenda="Siga o ponto: é o certificado cancelado, ainda aceito. A barra vermelha é a média da primeira linha da tabela. A verde é o bloqueio feito em casa, na hora do aviso."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="200" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">do vazamento à recusa</text><path d="M34 92H372" stroke="#a9b7c6" stroke-width="3"/><circle cx="34" cy="92" r="9" fill="#fb8b8b"/><circle cx="82" cy="92" r="9" fill="#c084fc"/><circle cx="226" cy="92" r="9" fill="#6aaeff"/><circle cx="370" cy="92" r="9" fill="#34d399"/><text x="34" y="70" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">vaza</text><text x="96" y="122" font-size="15" fill="#c084fc" text-anchor="middle">registro</text><text x="226" y="70" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">lista sai</text><text x="384" y="122" font-size="15" fill="#34d399" text-anchor="end">nós buscamos</text><text x="58" y="150" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">4 h</text><text x="154" y="150" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">12 h</text><text x="298" y="150" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">12 h</text><rect x="34" y="170" width="336" height="34" rx="8" fill="#331c20" stroke="#fb8b8b" stroke-width="2.5"/><text x="202" y="192" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">28 h aceitando, em média</text><rect x="34" y="222" width="24" height="34" rx="8" fill="#10281f" stroke="#34d399" stroke-width="2.5"/><text x="70" y="244" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">com um telefonema: menos de 1 h</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M34 92H370"/></circle></svg>
```

Compare as duas primeiras linhas. Buscar 24 vezes mais encurta menos da metade, porque a lista **de lá** continua velha. Buscar de hora em hora uma lista diária é, quase sempre, baixar o mesmo arquivo. Antes de apertar o seu relógio, descubra o do outro. Nos dados de 2014, mais de 95% das listas tinham sido atualizadas nas últimas 24 horas [@zhang2014].

A tabela também diz o que fazer em um vazamento de verdade. Vinte e oito horas é tempo demais. **Bloqueie o número do certificado em casa, à mão, na hora do telefonema**, e deixe a lista confirmar depois.

## E se a lista não responder? O regulador deu duas respostas
A primeira passada recusou a conexão quando a consulta caiu, e avisou que em serviço que não pode parar a escolha é outra. O Manual de Segurança do SFN, no volume do Pix, mostra as duas escolhas na mesma página [@manualseg2026, p. 37-38].

| Situação | O que o manual manda | O que está em jogo |
|---|---|---|
| Certificado de um participante aparece como revogado | O Banco Central deixa de aceitar transações dele | Alguém se passar por um banco |
| Não dá para saber se o certificado **do Banco Central** foi revogado | Avisar, e continuar aceitando por enquanto | Parar o Pix por um problema de fora |
| Não dá para saber se o certificado de um site de **QR Code** foi revogado | Recusar a transação | Uma compra |

O manual explica por que não se consulta a cada mensagem: os sistemas do Pix não têm saída para a internet, e a consulta tomaria tempo de cada pagamento. A verificação corre **à parte** e com frequência [@manualseg2026, p. 37-38].

Por que respostas opostas para a mesma dúvida? Porque a dúvida é a mesma e o preço, não. Chame de $q$ a chance de a conexão estar comprometida naquela janela, de $L$ a perda se estiver, e de $B$ o custo de parar. Recusar vale quando $qL > B$. Em um QR Code, $B$ é uma venda perdida, e a pessoa tenta de outro jeito. No canal com o Banco Central, $B$ é o Pix inteiro daquela instituição.

::: limite Quem ataca escolhe a hora da queda
O $q$ não é fixo. Yabing Liu e colegas lembram que alguém que controle a rede da vítima pode **derrubar a consulta** de propósito, e então aceitar na dúvida equivale a não conferir [@liu2015, p. 3]. Por isso a palavra "temporariamente" do manual precisa de um número na sua casa. Aceitar por quantas horas? Quem é acordado na primeira? E quem decide parar?
:::

Escreva a sua resposta antes, uma linha por conexão. A decisão tomada às 3h, com o pagamento parado, será sempre "aceita".

## Vencer também derruba, e vai acontecer mais vezes
O certificado cancelado deixa entrar quem não devia. O vencido deixa de fora quem devia. É o defeito mais comum e o mais bobo, porque a data estava escrita desde o primeiro dia.

Para os certificados públicos de sites, o prazo máximo está encolhendo. O fórum que reúne autoridades certificadoras e navegadores aprovou, em abril de 2025, a queda de 398 para **47 dias**, em etapas, de março de 2026 a março de 2029 [@cabforum2025]. Faça a conta de uma casa com 120 certificados, em que cada troca feita à mão é esquecida uma vez em duzentas.

```python rodar
CERTIFICADOS = 120
ESQUECE = 0.005

print("validade  trocas/ano  algum vence sem aviso")
for dias in (398, 200, 100, 47):
    trocas = CERTIFICADOS * 365 / dias
    algum = 1 - (1 - ESQUECE) ** trocas
    print(f"{dias:>5} d {trocas:>11.0f} {algum:>13.0%}")
robo = 1 - (1 - 0.00005) ** (CERTIFICADOS * 365 / 47)
print(f"47 dias, com troca automática: {robo:.0%}")
```

Os degraus de 200 e 100 dias servem de exemplo, e a chance de esquecer é inventada. O formato da conta é que importa. Com um certificado por ano, dá para viver com uma planilha e uma pessoa cuidadosa. Com trocas a cada sete semanas, **o cuidado perde para a quantidade**, e o acidente vira quase certo. A última linha troca a pessoa por um programa que falha cem vezes menos.

::: limite A que certificados isso se aplica
A decisão do fórum vale para sites acessíveis pela internet. Os certificados usados na rede do sistema financeiro brasileiro seguem regras próprias. Neles, o detalhe a decorar é outro: o Banco Central desativa todos **24 horas antes** da data de validade [@manualseg2026, p. 37]. Quem marca a troca para o último dia chega um dia atrasado.
:::

E por que encurtar, se dá tanto trabalho? Zane Ma e colegas procuraram certificados que continuavam válidos depois que o mundo mudou: a chave vazou, o endereço foi vendido, o site trocou de fornecedor. Estimaram que baixar o limite de 398 para 90 dias reduziria em 75% o acesso indevido a chaves válidas [@ma2023]. É a barra mais longa do Rui, vista na internet inteira. **O prazo curto é o plano para quando ninguém avisa.**

# linhas
## Quatro linhas na revisão, e a que não tem rosto
As três contas da primeira passada pertencem a pessoas. A revisão de verdade tem um quarto tipo, que costuma ser o maior, e que ninguém reconhece pelo nome.

| Tipo | Quem responde | O que faz terminar | A pergunta da revisão |
|---|---|---|---|
| Pessoa da equipe (Noa) | A gestora dela | Mudança de área ou saída | Ainda precisa de tudo isto? |
| Pessoa de fora (Rui, Lia) | Quem assinou o contrato | A data do contrato | O contrato vale hoje? |
| Conta de emergência | A diretora de segurança | O fim da emergência | Quem abriu, quando, e o que foi feito? |
| Conta de máquina | **Uma pessoa**, com substituta | A saída do sistema que a usa | Que programa quebra se eu desligar? |

A quarta linha é a que faz revisões pararem. Ninguém sabe para que serve a conta `alarme_integra`, e o medo de quebrar algo a mantém viva. O Banco Central cita as contas técnicas usadas na integração entre sistemas entre as credenciais que apareceram em incidentes de 2026 [@ref2026, p. 87].

O caminho para uma conta sem dono tem quatro passos. Procure no registro de quem ela fala com quem. Anuncie que será desligada, com data, em um lugar que todos leem. **Desligue sem apagar**, em horário comercial, com alguém pronto para religar. Espere um ciclo completo, com a virada do mês dentro, e só então apague. Quem aparecer reclamando acaba de virar o dono.

## O que cada inciso aceita como prova, e o que só parece
Esta é a folha que Amparo usa, item por item [@cmn4893, art. 3º, §§ 9º, 11 e 12]. A coluna do meio é a proposta desta aula. A conformidade confirma.

| Item | Prova por efeito | Parece prova e não é |
|---|---|---|
| § 9º, I: rede só para credenciados e aparelhos autorizados | Aparelho de teste plugado em uma sala, e a hora em que foi barrado | O contrato da ferramenta que controla a rede |
| § 9º, II: revisão periódica e tempestiva | Lista de origem, quantas saíram, dias entre o motivo e a saída | Planilha com "de acordo" em todas as linhas |
| § 9º, III: vários fatores a partir de fora | Tentativa só com senha, por cada entrada que existe | Tela de configuração da entrada principal |
| § 11, I: segmentação | Conexão da rede do escritório ao banco de dados da produção, recusada | O desenho da rede |
| § 11, III e V: conexões e eventos atípicos | Um aviso real da madrugada, do toque ao desfecho | O total de avisos do mês |
| § 11, IV: conexões indevidas **de dentro para fora** | Um servidor de teste tenta falar com um endereço qualquer na internet, e não consegue | A regra que protege a entrada |
| § 12, I: uso dos certificados | "Este certificado assinou estas mensagens, de tal hora a tal hora" | A lista de certificados comprados |
| § 12, II e III: guarda da chave | Quem pode usar, quem usou, e a tentativa de copiá-la, negada | "Está no cofre" |
| § 12, IV: revogados | Um certificado de teste, revogado de propósito, recusado | A data de validade |

O § 11, IV, merece uma pausa. A maior parte do esforço vai para quem quer entrar. Esse inciso fala do contrário: a máquina de dentro que tenta **falar com fora** quando não devia. É por aí que os dados saem e que um programa invasor recebe ordens. Um servidor de banco de dados quase nunca tem motivo para abrir uma página na internet. Se consegue, a regra de saída não existe.

::: exemplo Uma linha de prova que se sustenta
"**28/12/2026, 10h14.** Item: § 11, I. Amparo, autorizada por escrito em 21/12, tentou a partir do computador 0417, rede do escritório, alcançar o banco de dados de contas, porta 5432. **Esperado:** recusa. **Resultado:** recusa em 3 s, regra 4. Repetido a partir da rede de terceiros: **aceito**, regra 2. Aberto o item 61, dono Téo, prazo 30/12. Registro do firewall anexado."
:::

Essa linha traz o achado ruim dentro dela, e por isso convence. Uma folha em que tudo foi recusado, sem uma única surpresa, pede uma pergunta sobre como as tentativas foram escolhidas.

## O segundo fator foi medido, e a medida tem dono
A primeira passada citou uma redução de mais de 98%. Vale abrir o número. Lucas Meyer e colegas, da Microsoft, examinaram contas de empresas com atividade suspeita, entre abril e setembro de 2022. Nas que tinham a senha vazada, o segundo fator reduziu o risco em 98,56% [@meyer2023, p. 1]. Sobra 1,44%, ou uma em cada setenta.

O tipo de fator importa. O aplicativo falhou em cerca de 1% dos casos, e a mensagem de texto, em 1,66% [@meyer2023, p. 4]. São números de quem vende o serviço, em um texto que não passou por revisão de pares, e só alcançam ataques que a empresa conseguiu ver.

A pergunta da auditora, então, não é "vocês têm segundo fator?". São três.

- **Em que portas?** Um fator forte na porta da frente e uma entrada antiga só com senha valem uma entrada só com senha.
- **Quem pode trocar o fator?** O Banco Central relata, em 2026, casos de redefinição indevida dos mecanismos de autenticação [@ref2026, p. 87]. Se um telefonema convincente ao suporte cadastra um aparelho novo, o segundo fator é o suporte.
- **Quem não consegue usá-lo?** Quem trabalha sem celular, em local onde o aparelho é proibido, ou não quer instalar um programa da empresa no telefone pessoal. Sem um caminho decente para essas pessoas, nasce uma lista de exceções, e ninguém a revisa. Uma chave física fornecida pela casa resolve a maior parte.

## O que o certificado diz, e onde ele se cala
Um certificado é uma frase assinada: "esta chave pública pertence a este nome, de tal dia a tal dia, para estes usos". A especificação que descreve o formato prevê também a lista de cancelados, com a data da próxima lista e, se quem emite quiser, o **motivo** de cada cancelamento [@rfc5280, seções 4.1, 5.1 e 5.3.1].

O motivo muda o que você faz.

| Motivo na lista | O que aconteceu | O que fazer na sua casa |
|---|---|---|
| Chave comprometida | Outra pessoa pode ter a chave | Bloquear já, e **olhar para trás**: que mensagens esse certificado assinou? |
| Substituído | Trocaram por um novo | Conferir se o novo já está em uso |
| Fim da operação | O serviço acabou | Desligar a conexão e as contas ligadas a ela |
| Sem motivo | Não disseram | Telefonar |

A primeira linha tem um trabalho que quase todo roteiro esquece. Cancelar vale daqui para a frente. A pergunta sobre ontem só se responde com a trilha que liga cada certificado ao que ele assinou, e é por isso que o § 12, I, manda juntar as duas coisas. [aula:rastrear5274] mostra como.

O que o certificado não diz: quem, dentro da empresa parceira, tem acesso à chave; se a chave é a mesma do certificado anterior; e se o contrato que justificou a conexão ainda existe. Depois do defeito de 2014, 4,1% dos certificados trocados às pressas **reaproveitaram a mesma chave** [@zhang2014]. O papel era novo, e o segredo, o que tinha vazado.

## A chave que duas máquinas conhecem
A norma pede meios para **evitar o compartilhamento indevido** das chaves privadas [@cmn4893, art. 3º, § 12, III]. Quase nunca é má-fé. Alguém montou o servidor reserva e copiou o arquivo da chave junto com o resto. Agora há duas cópias, e a assinatura de uma é idêntica à da outra. Se uma mensagem falsa aparecer, nenhuma perícia dirá de onde veio.

Quatro sinais aparecem sem abrir cofre nenhum.

- **O mesmo certificado em uso a partir de dois endereços.** O registro das conexões mostra.
- **Dois certificados com a mesma chave pública.** A chave pública não é segredo, e comparar a lista leva minutos. É o jeito de achar os trocados com a chave antiga.
- **A chave em uma pasta de instalação ou em uma cópia de segurança comum.** Quem restaura a cópia ganha a chave.
- **Um fornecedor que resolve sozinho um problema de assinatura.** Para isso, ele precisa da chave. Nas mensagens da rede do sistema financeiro, o acesso de prestadores às chaves privadas de assinatura é vedado [@cmn4893, art. 3º-A, I, "f"].

O conserto estrutural é a chave que nasce dentro de um equipamento e não sai dele. O programa pede uma assinatura e nunca vê a chave. O Manual do Pix a exige, por esse meio ou por um equivalente, até 8 de março de 2027 [@manualseg2026, p. 10-11]. O que um cofre desses garante, e o que não garante, está em [aula:cripto].

## Gente credenciada em aparelho desconhecido
O § 9º, I, junta duas exigências que as casas costumam cumprir pela metade: **pessoas** credenciadas **e aparelhos** autorizados. No levantamento do Banco Central, 78% declararam restringir a rede pelos dois critérios. Uma forma específica de fazer isso, o controle em cada tomada de rede, foi declarada por 57% [@ref2026, p. 87].

A diferença aparece na sala de reunião. Lia, credenciada, chega com o computador da empresa dela e pluga o cabo. A pessoa está em ordem. A máquina, ninguém conhece. Se ela traz um programa invasor sem saber, a senha certa abriu a porta para ele.

A saída não é proibir a Lia. É dar a ela uma rede de visitantes que leve à internet e a mais nada, e um caminho separado para o que ela precisa alcançar. Quem planeja só a proibição descobre, um mês depois, que alguém emprestou um computador da casa, com a própria senha, "só para ela conseguir trabalhar".

## O calendário de um certificado corre de trás para a frente
A data de validade parece o prazo. No Pix, ela é o fim de uma fila. O manual traz as peças: o Banco Central tem até 7 dias para ativar um certificado recebido, só dá suporte ao envio em horário comercial e desativa todo certificado 24 horas antes do vencimento [@manualseg2026, p. 34, 37]. Monte de trás para a frente, para um que vence na quinta-feira, 30 de setembro de 2027.

| Passo | Até quando | Por quê |
|---|---|---|
| Vencimento escrito | 30/9 | Está no certificado |
| Deixa de valer no Pix | 29/9 | Desativado 24 horas antes |
| Novo certificado ativo | 28/9 | Um dia inteiro com os dois valendo |
| Arquivo enviado | 21/9, em horário comercial | Até 7 dias para ativar |
| Primeira tentativa de envio | 14/9 | Uma semana para o caso de recusa |
| Pedido à autoridade certificadora | 31/8 | Duas semanas para a emissão, prazo nosso |

O alarme que toca "trinta dias antes" toca em 31 de agosto, no último dia confortável. Para certificados de sites de QR Code, some mais uma semana: o manual recomenda esperar 7 dias depois do cadastro para usá-los, até que os outros participantes os conheçam [@manualseg2026, p. 35].

O período em que o velho e o novo valem juntos é a parte que se corta quando há pressa. É também a única que permite voltar atrás. O manual admite vários certificados ativos ao mesmo tempo justamente para evitar parada na troca [@manualseg2026, p. 36].

## Três perguntas ao parceiro, por escrito, antes do telefonema das três da manhã
1. Se a chave de vocês vazar, **quem liga para quem**, em que número, em quantos minutos?
2. O que vocês fazem primeiro: cancelam na autoridade ou nos avisam? (Avisem primeiro. O bloqueio em casa é mais rápido.)
3. Quando trocarmos o jeito de conectar, quem confirma que o certificado antigo foi desativado?

A terceira vem de um caso real e recente, contado em [aula:cmn4893].

# quebre
## A porta que não aparecia nem para quem foi pago para procurá-la
Em maio de 2021, um ataque parou um oleoduto que levava 45% do combustível da costa leste dos Estados Unidos. Um mês depois, o presidente da empresa falou ao Senado, em sessão pública [@senado2021]. A investigação ainda corria, e ele disse o que se acreditava: a entrada tinha sido um acesso remoto antigo, **que não era para estar em uso** [@senado2021].

Três frases do depoimento valem uma aula cada uma.

**"Só tinha um fator."** A empresa usava um segundo fator no acesso remoto normal. Aquele, legado, tinha só a senha. Ele fez questão de dizer que era uma senha complicada.

**"Não podíamos vê-lo, e ele não apareceu em nenhum teste de intrusão."** Leia de novo com a folha de provas na mão. Houve testes. Eles procuraram nas portas da lista.

**"Nosso conselho nunca nos negou verba para segurança."** A resposta parece defesa, e é um dado. O que faltou não se comprava com mais dinheiro na mesma linha. Faltava saber que a porta existia.

O que fazer com isso em uma cooperativa? Uma vez por ano, peça a busca ao contrário. Em vez de "teste estes acessos", peça "**ache os acessos que não estão nesta lista**": endereços da casa vistos da internet, contas criadas antes de tal ano, regras de rede sem dono, sistemas de fornecedor onde alguém daqui tem senha. Pague por achado novo, e não por item conferido.

::: limite O que este caso sustenta
É o depoimento de quem dirigia a empresa, um mês depois, com a apuração em curso. Não se soube ali como a senha foi obtida. O caso mostra que uma porta esquecida pode ser a entrada. Não mede com que frequência é.
:::

## Todo mundo trocou o certificado, e a maioria deixou o antigo valendo
Em abril de 2014, descobriu-se um defeito em uma biblioteca usada por boa parte da internet. Ele permitia ler a memória do servidor e, com sorte, a chave secreta. O conserto tinha três passos: corrigir o programa, **trocar** o certificado com chave nova e **cancelar** o antigo. Liang Zhang e colegas acompanharam o milhão de sites mais visitados.

Entre os que trocaram por causa do defeito, **60% não cancelaram** o anterior [@zhang2014]. O site ficou seguro aos olhos do dono. Quem tivesse copiado a chave continuava com um certificado válido, capaz de se passar por ele.

O segundo achado responde ao § 11 da norma por um caminho inesperado. O ritmo dos cancelamentos **caía nos fins de semana**, inclusive nas semanas do susto [@zhang2014]. A equipe supõe, com cautela, que a razão é haver gente no processo, e não sabe dizer se a pausa era dos sites ou das autoridades certificadoras. A norma pede atenção à noite e aos dias não úteis porque é quando se ataca. O estudo mostra o outro lado: é também **quando não se defende**.

Esses são sites públicos, há mais de dez anos. O mecanismo é o mesmo do Rui. Trocar é um projeto, com começo, comemoração e fim. Cancelar é a parte sem plateia.

## Quarenta avisos por madrugada ensinam a não olhar
Animada, a Girassol liga um aviso para todo acesso privilegiado fora do expediente. Lembre os 61% das horas. Na primeira semana chegam 280 avisos: cópias de segurança, atualizações, o plantão, o robô que fecha o dia.

Bushra Alahmadi, Louise Axon e Ivan Martinovic ouviram quem vive disso: um questionário com 20 profissionais e entrevistas com 21. Um deles resumiu que 99% dos avisos eram falsos e que era preciso olhar todos mesmo assim. O achado mais útil do estudo é uma distinção. A maior parte dos "falsos" era **verdadeira e inofensiva**: o aviso tinha razão, e havia um motivo legítimo que ele não conhecia [@alahmadi2022]. São poucas pessoas, em sete centros de operação, e a porcentagem é uma fala, e não uma medida.

A distinção muda o conserto. Um aviso falso pede um detector melhor. Um aviso verdadeiro e inofensivo pede que **o motivo chegue ao detector**.

| Origem dos 280 avisos | Quantos | O que fazer |
|---|---|---|
| Rotina programada | 210 | Conta própria, horário e origem fixos; avisar só quando sair do trilho |
| Mudança aprovada | 40 | Ligar o aviso ao número da mudança |
| Plantão | 22 | A pessoa registra o motivo **ao entrar**, em uma frase |
| Sem explicação | 8 | Uma pessoa pergunta, no mesmo dia |

Os números são inventados. Oito perguntas por semana cabem em uma equipe de duas pessoas. Duzentas e oitenta não cabem, e o que não cabe é ignorado por igual, inclusive os oito.

Cuidado com o passo seguinte, que tenta toda equipe cansada: calar o aviso da rotina. Quem entra com a conta da cópia de segurança fica invisível. Não cale a conta. Descreva o trilho, com origem, horário e destino, e avise na **saída** dele.

E há o preço humano. Cobrir as 168 horas da semana com uma pessoa acordada pede mais de quatro, mesmo sem contar férias. Duas pessoas "de sobreaviso permanente" não são um centro de operações. Se a casa não pode pagar a cobertura, contrate-a ou una-se a outras cooperativas, e escreva o que fica descoberto. Para o ambiente do Pix, o manual pede monitoramento em regime de 24 horas por 7 dias, próprio ou equivalente, até 8 de março de 2027 [@manualseg2026, p. 10-11].

## Lia soube pela porta
A regra da Girassol funciona. A conta de terceiro nasce com a data do contrato e morre com ele. Três meses depois da revisão, em uma quinta-feira, 1º de abril, Lia tenta entrar às 7h40. A tela diz: acesso encerrado. Ela liga para o suporte, que lê a ficha em voz alta: "fim de contrato, dia 31".

Ninguém tinha contado. Ela trabalhou na véspera até as 18h. Tinha combinado com Noa uma conversa para segunda.

No painel de Amparo, a linha da Lia está perfeita. Contrato encerrado à meia-noite, conta fechada à meia-noite. Zero minuto de exposição.

### Cada um tinha um motivo
**Jonas** sabia desde o dia 10. O orçamento encolheu, e o contrato não seria renovado. Achava que ainda dava para reverter e não quis assustar Lia à toa. Depois ficou tarde. "Eu ia falar na quarta."

**Sônia**, do jurídico, tinha recomendado silêncio até a decisão assinada. Lia é contratada de outra empresa, e a notícia do fim do trabalho cabe ao empregador dela. Dar a notícia por cima dele cria um problema real.

**Amparo** ouviu, em um curso, que se corta o acesso **antes** de avisar, porque a pessoa magoada pode apagar o que construiu. Nunca pensou nisso como uma escolha. Era a ordem dos passos no formulário.

**A empresa da Lia** recebeu a carta no dia 29 e supôs que a cooperativa falaria com ela.

Quatro pessoas razoáveis produziram uma manhã indigna. E o controle automático, que acertou tudo, foi quem deu a notícia.

### Três ordens possíveis, e o que cada uma cobra
**Cortar e depois avisar.** Fecha a janela de dano. Trata toda pessoa que sai como suspeita, e quem fica assiste. Faz sentido quando há um motivo concreto: ameaça, apuração em curso, acesso capaz de um estrago sem volta. Aí a decisão é da segurança com o jurídico, e registrada.

**Avisar e manter tudo até o fim.** Respeita. Deixa por dias alguém com más notícias e chaves boas. Quase sempre dá certo, e o "quase" pode custar caro se a pessoa administra o sistema de pagamentos.

**Avisar e estreitar na mesma hora.** A pessoa sabe pela voz de alguém. Os acessos que podem causar um dano sem volta saem durante a conversa, com explicação: "isto sai hoje, para todo mundo que está encerrando; o resto fica até o dia 31, para você passar o trabalho". Exige que as três áreas combinem antes, e que alguém tenha a lista do que é irreversível.

A Girassol ficou com a terceira. O formulário ganhou dois campos acima da data de corte: **avisada por** e **avisada em**. Sem eles, a regra automática não corta na data: ela avisa Jonas, a empresa contratante e Amparo, e dá um dia útil. A exceção é o corte por risco, assinado por duas pessoas.

O preço aparece no painel. O tempo de exposição deixou de ser zero. Na média, são quatro horas, e em um caso foram 26, porque ninguém achou a pessoa que devia avisar. Amparo teve de explicar o número na auditoria. Levou o motivo escrito, a lista do que sai na conversa e as duas assinaturas. A auditora pediu uma coisa a mais: que o atraso tivesse um teto.

### O que a pesquisa sustenta, e onde ela para
Manuela Richter e colegas, na Alemanha, fizeram dois experimentos com 344 pessoas que imaginaram ser dispensadas. Mudaram uma coisa por vez. Ser tratada com **respeito** aumentou a sensação de justiça e diminuiu a raiva contra a empresa. Ouvir a notícia da própria chefia, e não de um consultor de fora, também [@richter2016]. Uma explicação melhor das razões foi bem recebida e, sozinha, não reduziu a raiva [@richter2016, p. 30 do manuscrito].

É cenário, e não vida: ninguém perdeu o emprego, e boa parte das pessoas era estudante. O estudo mede atitude, e não ação.

Sobre a ação, há um argumento e pouca medida. Robert Willison e Merrill Warkentin propõem que a pesquisa sobre abuso de computadores por funcionários olhe para o que vem **antes** da intenção, e apontam o descontentamento nascido da percepção de injustiça como uma das três áreas a estudar [@willison2013]. Lemos o resumo. É uma agenda, e não uma prova.

Juntando com franqueza: não achamos, nesta busca, um estudo que compare as três ordens e conte os danos. Quem diz "cortar primeiro é mais seguro" e quem diz "avisar primeiro é mais seguro" falam por experiência. O que dá para afirmar é menor, e ajuda a decidir: a primeira ordem **tem um custo certo** em respeito, pago por todos os que saem, para evitar um dano raro causado por poucos. A terceira evita quase todo o custo e quase todo o dano. A conta é nossa.

::: debate Um degrau acima
**Como principal**, Amparo vê que a sua regra tinha uma suposição escondida: a de que alguém já falou com a pessoa. Toda automação que afeta gente tem um passo humano antes dela. O desenho precisa mostrá-lo, com nome e prazo, ou ele será pulado com perfeição, todas as vezes. Ela também leva a Jonas uma frase pronta para o dia 10: "ainda não está decidido, e eu quero que você saiba por mim".

**Quem dirige** olha para o corte de orçamento. A decisão que tirou Lia foi tomada em uma planilha, sem uma linha para "quem conta, e quando". A diretora que assina cortes pode assinar essa linha junto. E pode reparar no que premia: o painel elogiava zero minuto de exposição, e ninguém era medido pela manhã de quinta-feira.
:::

## Um telefonema simpático trocou o segundo fator
São 18h50. Alguém liga para o suporte: é o Jonas, trocou de celular, está no aeroporto e precisa aprovar um pagamento em dez minutos. Sabe o nome da gestora, o andar e o projeto do telhado. O atendente quer ajudar, porque ajudar é o trabalho dele. Cadastra o aparelho novo.

Não era o Jonas. A senha tinha vazado meses antes, e o segundo fator era o que ainda segurava a porta. O caso é fictício. O padrão está no relatório do Banco Central: em 2026 houve redefinição indevida de mecanismos de autenticação, com engenharia social, dando acesso a contas de privilégio alto [@ref2026, p. 87].

Treinar o atendente para desconfiar põe o peso na pessoa com menos poder da história. O desenho pode fazer melhor:

- **A troca de fator nunca se completa na mesma ligação.** O suporte retorna para um número já cadastrado, ou a gestora confirma por outro canal.
- **Fator recém-trocado entra com acesso reduzido** por 24 horas: lê, e não aprova pagamento.
- **A pessoa recebe um aviso no aparelho antigo e no correio**, com um botão de "não fui eu".
- **Quem disser não ao "Jonas" está protegido por escrito**, mesmo que fosse o Jonas de verdade, furioso, perdendo o prazo.

A última linha decide as outras três. Se na semana seguinte um diretor reclamar da demora e o atendente for repreendido, a casa ensinou a todos qual é a regra de verdade.

## Rui volta, e volta com tudo o que tinha
Em janeiro, o vazamento no telhado traz Rui de volta por três dias. A primeira passada discutiu se ele devia voltar. Falta ver **o que** volta.

Religar a conta antiga é um clique, e é a armadilha. Ela retorna com as permissões da obra inteira, a caixa de mensagens e a participação em sete grupos. Para trocar uma vedação, Rui precisa do sistema do alarme e de mais nada. A conta de novembro foi medida para outro trabalho.

Três regras curtas evitam a volta por inércia. **Religar não devolve permissões**: a conta volta vazia e recebe o que o trabalho de agora pede. **O motivo é o novo**, escrito com data de fim. **As outras portas não reabrem sozinhas**: o endereço de rede e a senha no fabricante precisam de pedido próprio, ainda que isso irrite.

O mesmo vale para quem muda de área dentro da casa, com um agravante: ninguém percebe a chegada. A pessoa soma as chaves do lugar novo às do antigo. Ela mesma costuma avisar, se alguém perguntar sem tom de cobrança.

## Quem paga pela porta bem fechada
**O terceirizado passa pela revisão que o diretor não passa.** A norma pede atenção especial aos terceirizados, e tem bons motivos. Não dispensa os outros. Comece a próxima revisão pelas contas mais poderosas, inclusive a de quem revisa.

**O plantonista vira suspeito.** Um aviso às 2h cai sobre quem estava trabalhando. A primeira pergunta decide o clima: "este acesso foi seu? O que você precisava fazer?". Quem pergunta assim recebe resposta. Quem chega com um formulário de infração recebe silêncio, e da próxima vez a pessoa acha um caminho sem aviso.

**A pequena paga por cabeça.** Uma cooperativa com duas pessoas de segurança e 60 fornecedores não fará tudo no mesmo ano. Diga o que fica para depois, com o motivo.

## Quando não seguir esta receita
- **Se há um invasor dentro agora.** Desligar contas uma a uma avisa quem está lá. Siga [aula:crisecyber].
- **Se há suspeita sobre uma pessoa.** Isso é apuração, com jurídico e gestão de pessoas. Não use a revisão periódica como disfarce.
- **Se a conta sem dono sustenta algo que atende gente doente, em trânsito ou sem dinheiro.** Procure o dono antes de desligar para ver quem reclama.

# agora
## Uma hora e meia para achar a porta mais lenta
Escolha **uma** pessoa de fora cujo trabalho terminou nos últimos seis meses. Só uma.

1. **Pergunte a cinco lugares como ela entrava**, e não que acessos ela tinha: contas, portaria, redes, quem trabalhou com ela, e ela mesma.
2. **Escreva a data em que cada porta fechou.** Deixe em branco as que ainda estão abertas.
3. **Feche as abertas** e anote a hora. Se uma delas for conta de máquina, pare e procure o dono antes.
4. **Calcule os dias até a última porta.** Compare com o número que o painel mostra.
5. **Peça uma prova por efeito**, combinada por escrito: uma tentativa de entrar pela porta mais lenta, recusada.
6. **Escolha uma porta para nunca mais depender de memória.** A que mais demorou.
7. **Pergunte quem contou à pessoa** que o trabalho tinha acabado, e quando.

O resultado cabe em duas linhas e costuma valer mais que a revisão inteira, porque mostra um tipo de porta que a revisão não conhece.

::: exemplo A ficha de saída da Girassol, uma página
"**Pessoa:** (nome). **Contrato até:** 31/3. **Avisada por:** chefia da empresa contratante, com Jonas presente. **Avisada em:** 24/3, 15h. **Saiu na conversa:** administração do alarme, acesso remoto. **Fica até a data:** correio, pasta do projeto. **Portas:** conta, sessão na portaria, endereço de rede, senha no sistema do fabricante, certificado do equipamento. **Última porta fechada em:** 31/3, 18h20. **Prova:** tentativa de 1/4, 9h, recusada nas cinco. **O que ela sabia e ninguém mais sabe:** anotado por Noa."
:::

## Quatro objeções que vão aparecer
**"Se eu desligar, alguma coisa para."** Pode ser. Por isso se desliga sem apagar, em horário comercial, com alguém pronto para religar. Descobrir às 10h de uma terça, com a equipe na sala, é bem melhor que descobrir em um incidente.

**"Esse fornecedor está com a gente há quinze anos."** É um motivo para confiar na pessoa, e a conta não é a pessoa. Quem usa uma senha vazada não tem quinze anos de casa.

**"A auditoria nunca pediu isso."** A norma pede [@cmn4893, art. 3º]. E a auditoria pede o que sabe pedir. Levar a ela uma prova por efeito costuma mudar o que ela passa a pedir aos outros.

**"Tentar entrar onde não devo pega mal."** Pega, se for sem combinar. Mostre a autorização antes, avise a equipe que cuida da porta e convide alguém dela para assistir. Um teste que humilha quem opera acontece uma vez só.

## Exercícios
::: exercicio 1. Qual barra você encurta?
Uma saída tem quatro portas, com estes tempos até fechar: conta, 1 dia; rede, 9 dias; sistema do fornecedor, 40 dias; chave de um robô, 40 dias. Você pode zerar **duas**. Quais? O que acontece se só puder zerar uma?
:::
::: solucao
As duas de 40. O acesso passa a durar 9 dias. Zerar só uma das duas de 40 não muda nada: o máximo continua 40. É um bom argumento para quem pede verba. Metade do conserto custa metade e entrega zero. Se só couber uma, escolha pela gravidade do que a porta alcança, e registre que o tempo não caiu.
:::

::: exercicio 2. A regra morta
Uma lista tem três regras, lidas de cima para baixo: (1) deixa o escritório acessar a produção na porta web; (2) nega qualquer origem na porta web; (3) deixa o parceiro acessar a produção na porta web. O parceiro reclama que não entra. (a) Qual regra nunca decide? (b) Alguém propõe trocar a 2 com a 3. O que muda? (c) E se trocar a 1 com a 3?
:::
::: solucao
(a) A 3. Tudo o que ela cobre já está coberto pela 2. (b) O parceiro passa a entrar, e nada mais muda: a troca só afeta os pedidos em comum, que são os do parceiro. (c) Depois da troca, a ordem é 3, 2, 1. O parceiro entra e o **escritório** deixa de entrar, porque a regra dele ficou abaixo da negação. Quem respondeu "tanto faz" para (c) deve refazer com a lista na mão.
:::

::: exercicio 3. A lista velha
A autoridade publica a lista de cancelados a cada 12 horas e leva 2 horas para registrar um cancelamento. Sua casa busca a cada 6. (a) Por quanto tempo, em média e no pior caso, um certificado cancelado ainda é aceito? (b) Vale mais buscar a cada hora ou combinar um telefonema do parceiro, que chega em 20 minutos?
:::
::: solucao
(a) Média: $2 + 6 + 3 = 11$ horas. Pior caso: $2 + 12 + 6 = 20$. (b) Buscar a cada hora baixa a média para $2 + 6 + 0{,}5 = 8{,}5$ horas. O telefonema, com bloqueio em casa, baixa para menos de uma hora, quando o parceiro percebe o vazamento e liga. Os dois se somam: o telefonema cobre os casos conhecidos, e a lista, o parceiro que esqueceu de ligar.
:::

::: exercicio 4. Aceitar ou recusar na dúvida?
Para cada conexão, escolha o que fazer quando não dá para verificar a revogação, e por quanto tempo: (a) envio de salários ao banco parceiro, em dia de pagamento; (b) consulta de cotação do dólar para a página inicial; (c) acesso remoto do fornecedor do alarme.
:::
::: solucao
(a) Aceitar por um prazo curto e escrito, com aviso na primeira hora, valor máximo e uma confirmação por telefone com o parceiro. O custo de parar cai sobre quem espera o salário. (b) Recusar e mostrar a última cotação, com a hora. Ninguém se machuca. (c) Recusar. O serviço pode esperar, e o acesso é poderoso. Uma resposta diferente em (a) é defensável se disser quem decide parar e o que acontece com os salários.
:::

::: exercicio 5. Conte à Lia
É dia 10. O contrato provavelmente não será renovado, e a decisão ainda não foi assinada. Escreva o que Jonas pode dizer, em até cinco frases, e o que ele precisa combinar antes com o jurídico. Corrija de 0 a 5.
:::
::: solucao
Um ponto para cada item: (1) combina antes quem fala, já que Lia tem outro empregador; (2) diz o que se sabe e o que não se sabe, sem prometer; (3) dá uma data para a próxima notícia; (4) não pede segredo que a prejudique; (5) reconhece o trabalho com um fato.

Uma resposta de 5: "Lia, combinei com a sua empresa de falarmos juntos. O orçamento caiu, e há uma chance grande de o contrato não ser renovado no dia 31. Ainda não está assinado, e eu volto a falar com você na quarta, dia 17, com o que houver. Você pode procurar outro trabalho sem se preocupar com o que vamos achar. O inventário do alarme que você fez evitou duas noites de plantão, e eu vou dizer isso a quem me perguntar."

Perde ponto quem diz "fique tranquila" e quem avisa por mensagem.
:::

## Um caso de qualificação: três provas e uma dúvida
A Financeira Pequi, fictícia, recebe a auditoria na sexta. Você tem dois dias. Este é o material.

- **Acessos.** Revisão de outubro: 212 contas, 212 aprovadas, nenhuma retirada. Assinada por 14 gestores no mesmo dia.
- **Segundo fator.** Tela do sistema mostrando "obrigatório" para o acesso remoto. Um técnico comenta: "tem também a entrada antiga da contabilidade, mas quase ninguém usa".
- **Rede.** Desenho com a produção separada. Uma tentativa a partir do escritório, recusada. Nenhuma a partir da rede dos fornecedores.
- **Certificados.** Planilha com 38, todos na validade. A consulta de revogação falha há 11 dias, e o sistema aceita na dúvida. Ninguém foi avisado.
- **Madrugada.** 1.900 avisos em novembro. Todos marcados como "verificado".

1. Ordene os cinco pelo que você atacaria primeiro, com o motivo.
2. Que duas tentativas você pede hoje, e a quem?
3. O que você escreve para a auditoria sobre a revisão de outubro?
4. Seu diretor sugere fazer uma nova revisão até quinta, "com algumas retiradas". O que você responde?
5. O que ficará aberto na sexta, e como você apresenta isso?

::: solucao
**(1)** Uma ordem defensável: a consulta de revogação, porque está falhando **agora** e o conserto pode levar minutos; a entrada antiga da contabilidade, porque é uma porta conhecida só com senha, se o técnico estiver certo; a rede dos fornecedores; os avisos; a revisão. Quem põe a contabilidade em primeiro também acerta, se disser que o acesso aberto vale mais que o certificado sem conferência.

**(2)** Entrar pela entrada da contabilidade só com senha, e alcançar a produção a partir da rede dos fornecedores. Autorizadas por escrito por quem responde pela segurança, com hora marcada.

**(3)** O que ela é: "Em outubro, 14 gestores aprovaram 212 contas no mesmo dia, sem retiradas. Não consideramos isso uma revisão efetiva. Refaremos por amostra das contas mais poderosas e de terceiros, com a data do contrato ao lado."

**(4)** Rever as contas de terceiros até quinta é bom, e as retiradas serão as que aparecerem. Combinar um número de retiradas para a auditoria ver é fabricar prova. Diga isso com essa clareza e ofereça o caminho honesto: "se fizermos até quinta e acharmos, mostramos; se não der tempo, mostramos o plano". Se ele insistir, o assunto vai à conformidade.

**(5)** Uma folha com cinco linhas: o que foi achado por nós, desde quando, o que já foi feito, dono, data. O dado dos 11 dias vai nela. Auditoria que descobre sozinha uma falha que a casa conhecia pergunta o que mais não foi contado.

**Critérios de correção.** Excelente: distingue o que está acontecendo do que está mal documentado, propõe tentativas com autorização, recusa a encenação sem romper com o diretor e põe o que falta à mostra. Bom: acha os cinco problemas e trata todos com o mesmo peso. Insuficiente: gasta os dois dias melhorando a planilha, ou apresenta a consulta como resolvida sem dizer que ficou 11 dias sem funcionar.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Perguntar à própria pessoa que sai por onde ela entrava acha portas que o processo formal não conhece?

**Desenho.** Em três ou quatro organizações, acompanhe de 40 a 60 saídas de terceirizados. Para cada uma, registre as portas do processo formal. Depois, uma conversa de dez minutos com a pessoa, com roteiro fixo.

**Dado.** Portas achadas só pelo processo, só pela conversa e pelos dois. Com as duas listas dá para estimar quantas escaparam de ambas, com o cuidado explicado em [aula:controleevidencia].

**Ameaças.** Quem aceita conversar pode ser quem saiu bem. A pessoa pode omitir uma porta por medo de ter feito algo errado. As duas listas não são independentes.

**Cuidado ético.** A conversa é voluntária, não serve para apurar conduta, e isso está escrito. Uma comissão de ética avalia antes. As portas achadas são fechadas no mesmo dia, sem o nome de quem contou no registro público.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Força | Por quê |
|---|---|---|
| O acesso dura até a porta mais lenta | Provado, dadas as portas | A lista de portas é a parte frágil |
| Uma regra coberta pelas anteriores nunca decide | Provado | Vale para lista lida em ordem, uma só |
| Buscar mais vezes uma lista que muda pouco ajuda pouco | Provado no modelo | O atraso da outra ponta é estimado |
| O texto exige segundo fator para entrar de fora e validação de revogados | Firme | Lido em 30 de dezembro de 2026 |
| Segundo fator reduz muito a invasão com senha vazada | Bem apoiado | Medido por quem vende, em ataques visíveis |
| Quem troca o certificado costuma esquecer de cancelar o antigo | Medido em 2014 | Sites públicos, um episódio |
| Respeito ao dar a má notícia reduz a raiva | Apoiado por experimentos com cenários | Atitude, e não ação |
| Avisar e estreitar é a melhor ordem | **Aposta da aula** | Não achamos comparação das três |

**Até onde lemos.** Entre os estudos, a dissertação de Favero e o artigo de Willison e Warkentin foram lidos no resumo. Os números sobre instituições brasileiras são declarações delas. Um relatório americano sobre sabotagem por funcionários, que ajudaria na discussão da ordem dos passos, não abriu em texto; não o usamos.

## O que está em disputa
::: debate Conferir a revogação ou encurtar a vida do certificado?
**Conferir.** É a única defesa entre o vazamento e o vencimento, e a norma brasileira a exige [@cmn4893, art. 3º, § 12, IV]. Sem ela, um certificado de um ano roubado em janeiro vale até dezembro.

**Encurtar.** Na internet aberta, a conferência falhou por anos. Em 2015, navegadores de celular não a faziam [@liu2015, p. 1]. A equipe de Ma trata a revogação como pouco eficaz e aposta no prazo menor [@ma2023]. Uma das maiores autoridades certificadoras gratuitas desligou em 2025 o serviço de consulta de situação na hora e ficou só com listas [@letsencrypt2025].

**Onde cada lado tem razão.** Na internet, com milhões de clientes que ninguém administra, o prazo curto vence. Em uma rede fechada, com poucos participantes conhecidos e regra obrigatória, conferir funciona, e o telefone funciona melhor ainda. A Girassol está nos dois mundos, com o site em um e o canal de pagamentos no outro. Precisa das duas respostas.
:::

::: debate Quem deve revisar: a gestora ou a máquina?
A gestora sabe quem trabalha com quem, e aprova quase tudo. A máquina compara contratos e datas sem se cansar, e não sabe que o Rui ainda precisa voltar por causa do vazamento. A posição desta aula: **a máquina retira o que tem data; a pessoa decide o que não tem; e a dona da exceção é sempre uma pessoa.** O estudo sobre revisões que aprovam demais está em [aula:menorpriv].
:::

## Perguntas abertas, e como investigar cada uma
**Quanto dura de verdade a última porta?** Achamos porcentagens de quem declara revogar, e nenhuma medida pública do tempo até o último meio de acesso. Método: a pesquisa desta aula, repetida em vários setores. Ameaça: quem aceita ser medido costuma ser quem já cuida.

**A ordem entre avisar e cortar muda o dano?** Não encontramos, nesta busca, uma comparação. Sortear pessoas seria difícil de defender. Dá para comparar organizações que mudaram de regra, antes e depois, contando incidentes e também ações trabalhistas e saídas voluntárias. Ameaça: o dano é raro, e a comparação precisa de muitos anos ou de muitas casas.

**Que avisos noturnos valem a pergunta?** Método: por três meses, registre o desfecho de cada aviso e o motivo que o detector não conhecia. Depois, simule o que teria acontecido se o motivo tivesse chegado antes. Ameaça: um ataque de verdade é tão raro que o estudo mede o cansaço, e não a proteção.

## O que faria esta aula mudar de conselho
Se o Banco Central detalhar a frequência de revisão ou o tipo de segundo fator, como o artigo 24 permite [@cmn4893, art. 24, V], os números da casa cedem lugar. Se aparecer um estudo com danos contados que favoreça cortar antes de avisar, a ficha de saída muda, e a conversa respeitosa continua. E se a verificação de rede por programa se tornar comum e barata, a tentativa manual passa a servir só para conferir o programa.

## Leve isto para segunda-feira
- Qual foi a última porta a fechar na última saída, e quantos dias depois?
- Que regra de rede não decide nada há um ano?
- Se a lista de revogados parar agora, quem fica sabendo, e em quanto tempo?
- Quem consegue trocar o segundo fator de uma pessoa por telefone?
- Que acesso existe aqui e não está em nenhuma lista? Quem foi pago para procurá-lo?
- A última pessoa que saiu soube por quem?
