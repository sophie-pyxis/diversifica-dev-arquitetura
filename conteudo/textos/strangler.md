# ideia
## O texto que deu o nome diz três coisas que o resumo perdeu
Em 2001, Martin Fowler viu figueiras estranguladoras em uma viagem pelas florestas de Queensland, na Austrália [@fowler2024]. Em junho de 2004 publicou uma nota curta sobre elas. As plantas nascem no alto de uma árvore, descem até o chão e, com os anos, tomam o lugar da hospedeira. A comparação era com outro jeito de refazer um sistema importante: criar o novo pelas bordas do antigo e deixá-lo crescer devagar, por vários anos [@fowler2004].

Quem conhece o padrão só pelo resumo costuma perder três afirmações da nota.

**Parar no meio também contava como ganho.** Fowler cita um projeto de um colega que ainda não tinha substituído o antigo. Mesmo que parasse ali, escreveu, o retorno já era enorme, e maior que o de muitas trocas únicas [@fowler2004]. A parte "Quebre de propósito" examina quando isso é verdade.

**O custo maior era uma suspeita, e não um fato.** Muita gente recusava o caminho porque ele sairia mais caro. Fowler disse não estar convencido: com entregas curtas, evita-se construir o que ninguém usa [@fowler2004]. Não trouxe medida. A aula mostra o que se conseguiu medir desde então.

**O sistema novo deve nascer pronto para ser substituído.** O que se escreve hoje é o legado de amanhã, e o bom desenho facilita a próxima figueira [@fowler2004]. Hyrum Wright, do Google, compara com outra engenharia: uma usina nuclear já nasce com o desmonte previsto no desenho e com dinheiro reservado para ele. Programas quase nunca nascem assim [@wright2020].

A nota fala de sistemas inteiros e não menciona microsserviços. A documentação de um grande provedor de nuvem define o padrão como um modo de levar um monólito **a uma arquitetura de microsserviços** [@aws2026]. Outra fala em trocar funções de um sistema antigo por aplicações e serviços novos, sem fixar o destino [@azure2026]. A diferença importa. Você pode usar o padrão para ir de um sistema velho a um monólito novo e bem dividido. O caminho é uma escolha; o destino é outra.

## O nome mudou por causa de uma palavra
O título original era "Strangler Application", o aplicativo estrangulador. As pessoas passaram a dizer "o estrangulador", e a planta sumiu. Fowler se incomodou com o tom violento e, em 2019, acrescentou a figueira ao título, na esperança de que a mudança pequena pegasse [@fowler2004]. Cinco anos depois, brincou que o título novo tinha estrangulado o velho [@fowler2024].

A história é sobre vocabulário e serve de aviso. Em uma reunião com quem construiu o sistema antigo, "vamos estrangular o seu sistema" fecha portas. As pessoas que você mais precisa ouvir são as que cuidaram dele. "Vamos levar uma jornada por vez" diz a mesma coisa e deixa a porta aberta.

## O que a planta faz de verdade
A metáfora sugere um final certo: a figueira cresce, a hospedeira morre, o novo fica de pé. A botânica conta uma história menos garantida, e mais útil.

Um grupo do Jardim Botânico Tropical de Xishuangbanna, da Academia Chinesa de Ciências, examinou mais de 50 mil árvores em uma cidade e em uma floresta protegida próxima. Na cidade havia 1.205 figueiras, contra 191 na floresta. Começar era comum. Terminar, não: na cidade, 48% ainda viviam penduradas na hospedeira, 40% estavam em transição inicial e **0,2%** tinham ficado de pé sozinhas depois da morte dela. Na floresta, 6% [@cas2026].

```svg alt="Duas colunas. Na cidade, 1.205 figueiras: 48 por cento no alto da hospedeira, 40 em transição inicial, 12 adiante e 0,2 de pé sozinhas. Na floresta, 191: 63 por cento em transição avançada e 6 de pé sozinhas" legenda="Cada coluna soma 100% das figueiras encontradas. O verde é o fim que a metáfora promete: quase invisível na cidade, pequeno na floresta. Os 12% e os 31% são o que falta para 100, calculado nesta aula."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="112" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">cidade</text><text x="112" y="42" font-size="15" fill="#a9b7c6" text-anchor="middle">1.205</text><rect x="78" y="138.2" width="68" height="77.8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="112" y="182.12" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">48%</text><rect x="78" y="73.4" width="68" height="64.8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="112" y="110.84" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">40%</text><rect x="78" y="54.3" width="68" height="19.1" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="112" y="68.882" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">12%</text><rect x="78" y="51.8" width="68" height="2.5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="234" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">floresta</text><text x="234" y="42" font-size="15" fill="#a9b7c6" text-anchor="middle">191</text><rect x="200" y="165.8" width="68" height="50.2" fill="#232b36" stroke="#a9b7c6" stroke-width="2"/><text x="234" y="195.89000000000001" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">31%</text><rect x="200" y="63.7" width="68" height="102.1" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="234" y="119.75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">63%</text><rect x="200" y="54.0" width="68" height="9.7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="70" y="60" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">0,2%</text><text x="276" y="62" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">6%</text><text x="276" y="112" font-size="15" fill="#c084fc" text-anchor="start">transição</text><text x="276" y="130" font-size="15" fill="#c084fc" text-anchor="start">avançada</text><text x="276" y="186" font-size="15" fill="#a9b7c6" text-anchor="start">antes disso</text><text x="70" y="182" font-size="15" fill="#6aaeff" text-anchor="end">no alto</text><text x="70" y="110" font-size="15" fill="#facc15" text-anchor="end">início</text><text x="200" y="240" font-size="15" fill="#34d399" text-anchor="middle">verde: de pé sozinhas</text></svg>
```

O que parava as figueiras da cidade? Entre as explicações da equipe estão a poda de rotina, a pouca idade das árvores e o clima duro para as raízes [@cas2026]. A comparação com sistemas é desta aula e tem limite, porque planta não tem projeto. Mesmo assim, ela serve de lembrete: muita gente começa, há sempre alguém podando, e o meio do caminho pode durar a vida toda.

Outro trabalho do mesmo jardim traz o detalhe que falta à metáfora. Quando as raízes da figueira chegam ao chão, o nitrogênio e o fósforo nas folhas da hospedeira diminuem [@mo2024]. O novo não cresce ao lado de graça. Ele se alimenta do que mantinha o antigo. Em um banco, são as mesmas pessoas, o mesmo orçamento e a mesma janela de mudança.

E há quem proteja a figueira. Em uma comunidade iban na parte indonésia de Bornéu, 30 das 32 pessoas entrevistadas associam as grandes figueiras a seres que é perigoso perturbar. Por isso elas são poupadas quando se abre roçado, e de 1% a 2% da área de cultivo fica preservada [@parikesit2025]. A mesma planta que o texto de tecnologia chama de estranguladora é, ali, o que ninguém corta.

## A ideia já tinha onze anos, e era bancária
Antes da planta, o método tinha nome de fábula. No começo dos anos 1990, Michael Brodie e Michael Stonebraker chamaram de *Chicken Little* a migração por passos pequenos, com peças intermediárias entre o antigo e o novo e um caminho de volta em cada passo [@brodie1993, p. 3 e 8-9].

Um dos casos era o sistema de gestão de caixa de um grande banco. Eram cerca de 8 milhões de linhas em 40 módulos, com 1 a 2 milhões de cheques por noite e 16 milhões de dólares por ano em máquinas e suporte. Umas 300 mil linhas já não serviam para nada [@brodie1993, p. 24 e 26].

O banco impôs três regras ao plano, e elas são o melhor critério de corte que encontramos naquela década [@brodie1993, p. 26-27]:

1. nenhum passo gasta mais que dez anos-pessoa;
2. nenhum passo dura mais que um ano;
3. cada passo devolve o que custou em até um ano.

O resultado foram sete passos. O sexto, mover o código que prepara os dados, não se pagava sozinho, e os autores admitem ter violado a regra. O sétimo, mover os saldos, era "trivial" de justificar, porque permitia aposentar o computador central [@brodie1993, p. 30]. Guarde essa forma. O valor maior mora no fim, atrás de um passo que ninguém quer pagar.

O epílogo do relatório é a parte mais honesta. Depois de cerca de um ano, as duas migrações descritas ainda estavam no planejamento detalhado do **primeiro** passo [@brodie1993, p. 52]. O método que nascia para evitar projetos sem fim já conhecia a lentidão.

## Há quem ache que o antigo não precisa morrer
A figueira traz embutida uma meta: a hospedeira sai de cena. Eric Evans, autor do desenho orientado a domínio, discorda da meta. Em um texto de 2013 sobre começar trabalho novo cercado de sistemas velhos, ele descreve estratégias em que se abre uma **bolha**, uma área pequena e limpa, protegida por um tradutor. Na forma mais comum, a bolha é temporária: a disciplina relaxa, o tradutor ganha furos e o código bom é reabsorvido pelo antigo [@evans2013, p. 2 e 8].

E ele vai além. Tratar a substituição completa como objetivo final seria uma esteira que não leva a lugar nenhum. Se o antigo está estável, não faz parte do que diferencia o negócio e dá acesso ao que guarda, por que não deixá-lo em paz [@evans2013, p. 17]?

::: debate Substituir ou conviver?
**Substituir.** Cartwright e colegas viram organizações presas em programas pela metade, que nunca desligaram nada e por isso nunca colheram a economia nem a redução de risco [@cartwright2024]. Para eles, a retirada é a prova.

**Conviver.** Para Evans, a energia de reescrever o que funciona falta onde o negócio precisa inovar [@evans2013, p. 17].

**Onde cada um tem razão.** Olhe três coisas do antigo: quanto custa parado, se alguém ainda pode consertá-lo e com que frequência o negócio precisa mudá-lo. Barato, com suporte e quieto, Evans ganha. Caro, sem gente ou mudado toda semana, Cartwright ganha. Um mesmo banco pode ter os dois casos em andares diferentes.
:::

A definição a seguir vale para quem escolheu substituir. Quem escolheu conviver precisa de outra coisa: um contrato estável com o antigo, e a honestidade de não chamar isso de migração.

::: definicao Substituição por jornadas, nesta aula
Um processo em que (1) existe um ponto onde os pedidos podem ser **desviados**; (2) cada jornada passa do antigo ao novo por um **critério combinado antes**, com volta; e (3) o código, os dados e o custo que atendiam àquela jornada são **retirados** do antigo. Sem o terceiro item, o que se tem é uma camada a mais.
:::

A AWS resume as fases em transformar, coexistir e eliminar [@awsfases2026]. A definição acima põe o peso na terceira, por um motivo que a parte "Veja rodar" demonstra.

## O que fica com as aulas vizinhas
A comparação com a troca única está em [aula:bigbang]. Por onde começar é o assunto de [aula:primeirajornada]. A peça que desvia, com seus riscos, está em [aula:fachada]. Comparar respostas sem afetar ninguém é [aula:sombra]. Dividir por domínio, grupo ou percentual é [aula:coorte]. Uma jornada inteira, do desvio ao desligamento, é contada em [aula:extrato]. O custo geral de manter dois mundos está em [aula:dualrun]. Aqui ficam quatro perguntas: de onde veio a ideia, como se decide que **uma jornada** pode avançar, o que acontece quando tudo para no meio e quanto custam os dois lados enquanto isso.

# imagine
## O que o viaduto mostra e o que ele esconde
**Onde acerta.** A cidade continua andando. Cada faixa desviada é uma prova com carros de verdade, e o viaduto velho espera, inteiro, enquanto a dúvida existe.

**Onde engana.** Os carros não se lembram. Quem passou ontem pelo viaduto velho pode passar hoje pelo novo, e nada precisa ser levado de um para o outro. Um cliente deixa rastro: a transferência feita de manhã em um sistema precisa aparecer à tarde no outro. No viaduto não existe sincronização.

**O que esconde.** Ninguém deixa um viaduto velho de pé porque "ainda passa um caminhão por mês". Ele ocupa o terreno, estraga a vista e assusta. O sistema antigo é invisível para quem não paga a fatura dele. A demolição, que na cidade é o momento da fotografia, no software é a tarefa que fica para o próximo trimestre.

# preveja
## 0,5% de quantos pedidos?
O programa compara um número com outro: erro medido contra limite. Falta uma pergunta que ele não faz. **Medido em quantos pedidos?**

O extrato do Alameda recebe um milhão por dia, e 5% são 50 mil. Outra jornada do banco, a de segunda via de contrato, recebe 200. Suponha que as duas usem a mesma regra: avançar se o erro medido não passar de 0,5%. O programa calcula a chance de avançar quando o erro **verdadeiro** é bom (0,2%), ruim (0,8%) ou péssimo (1,4%).

```python rodar
LIMITE = 0.005


def chance_de_avancar(pedidos, taxa):
    cabem = int(pedidos * LIMITE)
    parcela, soma = (1 - taxa) ** pedidos, 0
    for k in range(cabem + 1):
        soma += parcela
        parcela *= (pedidos - k) / (k + 1) * taxa / (1 - taxa)
    return soma


print("pedidos   real 0,2%   real 0,8%   real 1,4%")
for pedidos in [200, 1000, 5000, 50000]:
    p = [chance_de_avancar(pedidos, t) for t in (0.002, 0.008, 0.014)]
    print(f"{pedidos:7}" + "".join(f"{x:12.0%}" for x in p))
```

Com 50 mil pedidos, a regra acerta sempre. Com 200, ela deixa passar metade dos sistemas ruins e quase um em cada quatro dos péssimos. A conta é da aula e supõe que um erro não puxa outro.

O limite de 0,5% parecia ser o critério. Ele é metade do critério. A outra metade é a quantidade de prova. A aula [aula:primeirajornada] mostra a regra do três: para sustentar, com 95% de confiança, que o erro é menor que 0,5%, são precisos 600 pedidos **sem nenhum erro**.

A consequência é boa notícia para jornadas pequenas. Elas não precisam de mais dias com 5% do tráfego. Precisam de outro tipo de prova: repetir pedidos antigos, comparar respostas, conferir à mão. A onda percentual é uma ferramenta para quem tem volume.

## A média esconde quem sofre
Um erro de 0,2% parece ótimo. São 100 falhas em 50 mil. Se as cem forem de quem usa leitor de tela, ou de contas conjuntas, o sistema está quebrado para essas pessoas e o painel está verde. Peça o erro **por tipo de cliente e por tipo de pedido** antes de olhar o total. Quando os grupos são pequenos, volte à seção anterior: a média do grupo também precisa de prova.

## O último passo carrega quase tudo
Há uma previsão que quase toda equipe erra: a de que as primeiras ondas já mostraram como o sistema se comporta com carga.

A Secretaria de Tributação do Rio Grande do Norte trocou seu portal de serviços em 2017. Yan Justino, em dissertação na Universidade Federal do Rio Grande do Norte, registrou cada mês. O piloto abriu em junho com 939 pessoas. Em julho foram 4.079, em agosto 5.162. Em setembro o portal antigo foi desligado, e o novo atendeu 11.156 pessoas [@justino2018, p. 73-74].

Olhe os pedidos, e não as pessoas. Em agosto foram 652 mil. Em setembro, **3,9 milhões** [@justino2018, p. 74]. Três meses de ondas tinham exercitado, no máximo, 17% da carga do mês seguinte.

```svg alt="Sete barras de pedidos por mês, em milhões: 0,2 em junho, 0,5 em julho, 0,7 em agosto; depois do desligamento, 3,9 em setembro, 4,0, 4,3 e 4,4 em dezembro" legenda="À esquerda da linha tracejada, três meses de ondas. À direita, o mês em que todo mundo entrou. O degrau é a carga que nenhuma onda tinha mostrado. Dados de Justino, 2018."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M22 206H386" stroke="#a9b7c6" stroke-width="2"/><rect x="28" y="199.3" width="38" height="6.7" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="47" y="192.302" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0,2</text><text x="47" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">jun</text><rect x="79" y="189.5" width="38" height="16.5" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="98" y="182.51" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0,5</text><text x="98" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">jul</text><rect x="130" y="183.8" width="38" height="22.2" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="149" y="176.832" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0,7</text><text x="149" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">ago</text><rect x="181" y="73.7" width="38" height="132.3" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="66.74000000000001" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">3,9</text><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">set</text><rect x="232" y="68.6" width="38" height="137.4" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="251" y="61.639999999999986" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">4,0</text><text x="251" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">out</text><rect x="283" y="60.3" width="38" height="145.7" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="302" y="53.27600000000001" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">4,3</text><text x="302" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">nov</text><rect x="334" y="54.8" width="38" height="151.2" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="353" y="47.76799999999997" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">4,4</text><text x="353" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">dez</text><path d="M176 40V206" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="168" y="56" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">antigo desligado</text><text x="168" y="84" font-size="15" fill="#a9b7c6" text-anchor="end">milhões de pedidos</text><text x="168" y="102" font-size="15" fill="#a9b7c6" text-anchor="end">por mês</text></svg>
```

O autor chama aquele momento de apreensão para a equipe. O tempo de resposta médio continuou perto de 200 milissegundos, e o portal aguentou [@justino2018, p. 74]. Entre junho e dezembro, a operação acompanhou tudo de perto e aumentou recursos antes de precisar [@justino2018, p. 74]. É um caso brasileiro que terminou bem, com data de desligamento e prazo curto. E ensina a desconfiar da curva: as pessoas que entram primeiro são poucas **e usam menos**. A carga chega no fim, de uma vez, mesmo em um plano gradual.

# rodar
## O tamanho total só cai quando alguém apaga
O desenho da primeira passada mostra dois números que somam 100. Eles são pedidos. O que a equipe mantém é outra coisa: código, dados, telas, regras, plantões. Esses **não** somam 100.

::: teorema Enquanto nada é retirado, tudo cresce
Seja $A$ o tamanho do antigo, $N(t)$ o do novo até o momento $t$, $R(t)$ o que já foi retirado do antigo e $P(t)$ as peças provisórias. O que a equipe mantém é
$$ M(t) = A - R(t) + N(t) + P(t) $$
Se $R(t) = 0$, então $M(t) > A$ para todo $t$ em que algo novo entrou. A manutenção só fica abaixo da inicial quando $R(t) > N(t) + P(t)$.
:::

::: demonstracao
A definição de $M$ é uma soma de estoques. Com $R=0$, $M(t) - A = N(t)+P(t) > 0$. No caso geral, $M(t) < A$ equivale a $R(t) > N(t)+P(t)$.
:::

É aritmética, e mesmo assim surpreende quem acompanha o projeto pelo percentual desviado. Com 90% dos pedidos no novo e nada apagado, o painel diz 90 e a equipe cuida de quase o dobro.

Um caso brasileiro mediu isso. Caio Loureiro, em dissertação na Universidade de São Paulo, acompanhou por três anos a troca do sistema de cobrança de uma grande empresa de internet, com esta mesma estratégia [@loureiro2018, p. 33]. Em cada marco, contou o código de todos os sistemas envolvidos.

```svg alt="Linha do total de código: 200 mil no início, 259 e 262 mil nos dois primeiros marcos, 258 mil no terceiro, 153 mil no quarto e 154 mil no fim" legenda="Acima da linha pontilhada, a equipe cuidava de mais código do que no primeiro dia. A queda acontece no marco dedicado a apagar, sem migrar nada. Dados de Loureiro, 2018."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M36 214H388" stroke="#a9b7c6" stroke-width="2"/><path d="M36 94H388" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="3 6"/><path d="M50 94.1L115 58.9L180 57.0L245 59.0L310 122.3L375 121.8" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-linejoin="round"/><circle cx="50" cy="94.1" r="5.5" fill="#6aaeff"/><text x="50" y="81.12" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">200</text><text x="50" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">início</text><circle cx="115" cy="58.9" r="5.5" fill="#facc15"/><text x="115" y="45.900000000000006" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">259</text><text x="115" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">1º</text><circle cx="180" cy="57.0" r="5.5" fill="#facc15"/><text x="180" y="44.03999999999999" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">262</text><text x="180" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2º</text><circle cx="245" cy="59.0" r="5.5" fill="#facc15"/><text x="245" y="45.96000000000001" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">258</text><text x="245" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">3º</text><circle cx="310" cy="122.3" r="5.5" fill="#34d399"/><text x="310" y="146.26" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">153</text><text x="310" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">4º</text><circle cx="375" cy="121.8" r="5.5" fill="#34d399"/><text x="375" y="145.78000000000003" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">154</text><text x="375" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">fim</text><text x="368" y="65.20000000000002" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">só apagar</text><text x="200" y="22" font-size="15" fill="#a9b7c6" text-anchor="middle">mil linhas, antigo e novos somados</text><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">marcos do projeto, em três anos</text></svg>
```

O antigo e os serviços novos somavam 199.761 linhas no começo. Seis meses de entregas depois, 258.546. No segundo marco, 261.589: **31% a mais** [@loureiro2018, p. 69 e 82]. A complexidade medida pela ferramenta tinha subido 37% [@loureiro2018, p. 69 e 82]. Dois anos depois do início, o autor escreve que linhas, classes e dívida acumulada só tinham aumentado, e que a equipe se confundia sobre qual sistema fazia o quê, porque o código migrado continuava no antigo [@loureiro2018, p. 94].

A queda veio em um marco em que **nada foi migrado**. A equipe parou para apagar. O total caiu para 152.881 linhas, e a dívida estimada, de 1.656 para 660 dias [@loureiro2018, p. 98]. A rotina de cobrança recorrente, migrada no primeiro marco, só foi removida nessa hora, dois anos depois [@loureiro2018, p. 95].

O autor é cuidadoso, e convém imitá-lo. Parte da queda é código morto e testes abandonados que nada tinham a ver com a migração, e isso mistura o resultado [@loureiro2018, p. 97]. É uma empresa só, e quem mediu trabalhava nela [@loureiro2018, p. 2]. O desenho da curva, porém, é o do teorema: subiu enquanto se criava e caiu quando se retirou.

## A corrida contra quem ainda constrói no antigo
O antigo não fica parado. Lei muda, produto nasce, defeito aparece, e tudo isso entra no lugar que já funciona.

::: teorema O prazo depende da diferença, e não da velocidade
Restam $L$ unidades de trabalho no antigo. A equipe migra $m$ por mês, e o negócio acrescenta $g$ por mês ao antigo. Se $m > g$, o fim chega em $L/(m-g)$ meses. Se $m \le g$, não chega.
:::

::: demonstracao
O que resta muda $g - m$ por mês. Partindo de $L$, chega a zero depois de $L/(m-g)$ meses se $m-g>0$. Caso contrário, nunca diminui.
:::

| Migra por mês | Entra no antigo por mês | Meses até o fim, com $L=100$ |
|---|---|---|
| 5 | 0 | 20 |
| 5 | 2 | 33 |
| 5 | 4 | 100 |
| 5 | 5 | nunca |

Leia a segunda coluna. Baixar $g$ de 4 para 2 corta 67 meses, sem contratar ninguém. Will Larson, que dirigiu migrações grandes, põe esse passo antes de todos os outros da fase final: garantir que tudo o que é novo já nasça no lugar novo, para que o tempo passe a trabalhar a favor [@larson2018].

A regra tem um custo que precisa ser dito em voz alta. "Nada novo no antigo" quer dizer que alguém vai ouvir "não" ou "espere". Na empresa do estudo brasileiro, o antigo estava congelado e mesmo assim recebeu mudança em **todos** os marcos, sempre por urgência do negócio [@loureiro2018, p. 105]. Um congelamento sem exceção não existe. O que existe é uma lista curta de exceções, com quem autoriza.

## Uma jornada por vez termina antes, e não só parece mais arrumado
Com várias equipes, a tentação é abrir todas as jornadas juntas. O painel fica cheio de barras avançando.

::: teorema Abrir tudo junto não adianta ninguém e atrasa quase todos
Uma equipe tem $n$ jornadas iguais, cada uma com $c$ meses de trabalho. Em fila, a jornada $i$ termina no mês $ic$, e o término médio é $c(n+1)/2$. Com todas abertas e o esforço dividido por igual, todas terminam no mês $nc$. A soma dos meses em que alguma jornada convive nos dois lados é $nc$ na fila e $n^2c$ em paralelo.
:::

::: demonstracao
Na fila, a jornada $i$ ocupa os meses de $(i-1)c$ a $ic$. A média de $ic$ para $i$ de 1 a $n$ é $c(n+1)/2$, e a convivência soma $n$ períodos de $c$. Em paralelo, cada jornada recebe $1/n$ do esforço e precisa de $nc$ meses; as $n$ convivem durante todo esse tempo, o que soma $n \times nc$.
:::

Com seis jornadas de quatro meses, a fila entrega a primeira no mês 4 e acumula 24 meses de convivência. O paralelo entrega tudo no mês 24 e acumula **144**. A última jornada termina no mesmo dia nos dois casos. Mudam o que se aprende no caminho, quantas peças provisórias ficam de pé e o que sobra se o dinheiro acabar no mês 12: três jornadas prontas, ou seis pela metade.

O modelo supõe uma equipe só e jornadas sem ligação entre si. Com duas equipes independentes, duas filas. Quando duas jornadas gravam o mesmo dado, talvez precisem ir juntas, e aí formam uma jornada maior. A regra prática: conte as abertas e explique cada uma além da primeira.

## Por que o meio parece um bom lugar para parar
Agora o ponto central da aula. Uma diretoria aprova a primeira jornada, vê resultado, aprova a segunda. Em algum momento, olha a próxima e pergunta: "essa se paga?". O programa abaixo simula o Alameda com seis jornadas, quatro meses cada, em um horizonte de quatro anos. Os números são inventados, em milhares.

A coluna do meio soma o que cada jornada economiza e o que custou. A da direita inclui o que nenhuma jornada "tem": a ponte entre os dois sistemas, 40 por mês, e o custo fixo do antigo, 120 por mês, que só some no fim.

```python rodar
MESES, DURA = 48, 4  # horizonte e meses por jornada
FIXO, PONTE = 120, 40  # antigo e peças provisórias, por mês
jornadas = [
    ("extrato", 500, 30),
    ("saldo", 450, 25),
    ("cadastro", 400, 20),
    ("boletos", 600, 8),
    ("tarifas", 700, 5),
    ("arquivo", 650, 2),
]


def resultado(quantas):
    soma = 0
    for i, (_, custo, economia) in enumerate(jornadas[:quantas]):
        soma += economia * (MESES - DURA * (i + 1)) - custo
    fim = DURA * quantas
    completa = quantas == len(jornadas)
    ponte = PONTE * (fim if completa else MESES)
    antigo = FIXO * (MESES - fim) if completa else 0
    return soma, soma - (ponte if quantas else 0) + antigo


print("para depois de   só jornadas   com ponte e antigo")
for q in range(len(jornadas) + 1):
    so, tudo = resultado(q)
    print(f"{q:14} {so:13} {tudo:20}")
```

A coluna do meio aconselha parar depois da terceira: dali em diante, cada jornada custa mais do que rende. A da direita diz que **qualquer parada no meio é pior do que não ter começado**, e que ir até o fim é a única opção boa.

::: teorema A última jornada paga por todas
Sejam $b_i$ a economia mensal da jornada $i$, $k$ o custo mensal da ponte e $F$ o custo fixo do antigo, que só acaba quando nada mais depende dele. Com todas as outras concluídas, terminar a jornada $n$ vale por mês
$$ b_n + k + F $$
e qualquer jornada anterior vale só $b_i$.
:::

::: demonstracao
Antes da última, a empresa paga $k$ e $F$ e recebe a economia das jornadas concluídas. Ao concluir uma jornada que não é a última, $k$ e $F$ continuam, e a diferença é $b_i$. Ao concluir a última, nada depende do antigo nem da ponte: somem $k$ e $F$, além de entrar $b_n$.
:::

No Alameda, a jornada "arquivo" economiza 2 por mês. É a mais fraca da lista. Terminada por último, vale 162. O erro da diretoria é avaliar **uma jornada de cada vez** em um projeto cujo prêmio não pertence a nenhuma.

Dois conselhos saem do teorema. Na aprovação, peça a decisão do conjunto, com o prêmio do fim escrito, e o direito de rever. No meio, ao discutir a próxima, compare o que **falta gastar** com tudo o que o fim libera. O que já se gastou não entra; [aula:dualrun] mostra por quê.

### Quanto mais perto do fim, mais vale terminar, e menos gente quer
Use a mesma tabela para olhar do mês 12, com três jornadas prontas. Parar ali deixa o resultado em −230. Terminar leva a 2.104. A decisão de continuar vale, portanto, **2.334**, mais do que valia começar o projeto inteiro.

Isso é geral. A cada jornada concluída, o custo dela sai da lista do que falta, e o prêmio do fim continua lá. O valor de continuar sobe justamente quando o entusiasmo cai: as funções visíveis já foram entregues, a pessoa que patrocinou mudou de cargo e o que resta é o arquivo e as tarifas.

Uma organização que decide etapa por etapa, com gente diferente em cada etapa, tende a errar sempre para o mesmo lado. Três proteções ajudam, e todas precisam existir **antes** do começo. Reservar no orçamento inicial a verba da retirada, em linha separada, que não se transfere para função nova. Escrever na aprovação que interromper exige uma proposta com preço, e não um silêncio. E dar a decisão de encerrar a quem paga o antigo, porque é quem continua sentindo depois que todos os outros foram embora.

::: limite Quando o conselho muda
Se $k + F$ for pequeno, o prêmio do fim some, e parar pode ser a melhor decisão. No exemplo, isso acontece quando o antigo é barato e fica atrás de uma fachada estável. O modelo também supõe que o custo do antigo é quase todo fixo e que as economias prometidas aparecem. A aula [aula:dualrun] mostra casos em que não apareceram. Por fim, ele não vê o risco: um antigo barato e sem suporte pode ser o item mais caro da empresa no dia em que falha.
:::

# linhas
## Linhas 1 e 6: a onda e a jornada são eixos diferentes
O programa tem uma lista de ondas e nenhuma lista de jornadas. É uma simplificação que confunde projetos reais. A **onda** diz quantas pessoas. A **jornada** diz qual tarefa inteira.

"Consultar o extrato" é uma jornada: começa com uma pergunta de quem usa e termina com a resposta. "O módulo de datas" não é. Cartwright, Horn e Lewis contam o que acontece quando a divisão segue a construção do sistema: a equipe entrega 80% dos passos e ainda não consegue completar um processo de ponta a ponta no novo. O relatório diz oitenta, e não há o que usar. Eles preferem medir por processo concluído **inteiramente** no lugar novo [@cartwright2021b].

Um teste rápido separa os dois casos. Complete a frase "a partir de terça-feira, quem quiser ___ não toca mais no sistema antigo". Se a lacuna só aceita um nome de tabela ou de componente, ainda não há jornada.

### O tamanho da peça quem decide é o acoplamento
Uma jornada por vez pressupõe que elas se soltem. Nem sempre soltam. No aeroporto que Strobl acompanhou, o plano inicial distribuía as funções em entregas. Só ao construir um protótipo a equipe viu o tamanho das ligações, e precisou repensar a estratégia. As peças que dava para mover de uma vez eram grandes, pequenas trocas únicas dentro do plano gradual [@strobl2019, p. 57].

A saída deles foi cortar por outro eixo. Primeiro, o novo passou a distribuir os dados para os vizinhos, com o antigo ainda calculando. Depois, passou a receber e validar as entradas. Por último, assumiu o cálculo e virou a fonte, escrevendo de volta no antigo [@strobl2019, p. 57-59]. Saída, entrada, miolo: três passos em que o usuário final quase não aparece.

O corte por jornada é o melhor ponto de partida, porque dá valor visível e um fim claro. Quando as jornadas dividem um núcleo que não se parte, o corte por **papel do sistema** é a alternativa. Decida depois de um protótipo, e não antes.

## Linhas 2 e 3: um critério tem seis perguntas
O erro é a medida mais visível. Sozinho, ele aprova sistemas que deveriam esperar. Uma jornada que lê e uma que move dinheiro precisam das mesmas perguntas e de respostas diferentes. Os valores são exemplos da aula.

| Pergunta | Extrato (só lê) | Transferência (move dinheiro) |
|---|---|---|
| O resultado está **certo**? | 99,99% das respostas iguais às do antigo, diferenças explicadas | 100% dos saldos conferidos no fim do dia, diferença zero |
| O serviço **responde**? | Erro até 0,5% e lentidão até a do antigo | Erro até 0,1%; nenhuma operação sem resposta definida |
| Há **prova** suficiente? | Um dia a 5% | Um fechamento de mês e um dia de pagamento |
| Aguenta a **carga do fim**? | Teste com 150% do pico do mês | O mesmo, com a fila cheia |
| Dá para **voltar**, e até quando? | A qualquer momento | Até a primeira operação que só o novo conhece |
| O que será **retirado**, e em que dia? | Telas, consultas e rotina noturna, 30 dias depois | Regras, tabelas e acessos, depois do fechamento |

As quatro primeiras autorizam **entrar**. A quinta autoriza **arriscar**. A sexta autoriza **contar como feito**, e é a que costuma faltar. Uma jornada sem data de retirada passou de fase, e não acabou.

A resposta "certo" merece cuidado. O antigo também erra, e "igual ao antigo" pode copiar um defeito. As aulas [aula:sombra] e [aula:dualrun] tratam de como classificar as diferenças.

### Comparado a quê?
O limite de 0,5% é absoluto. Se o antigo erra 0,1%, o novo pode ser quatro vezes pior e passar. Se o antigo erra 0,7%, um novo melhor que ele é reprovado. O critério mais justo compara os dois **no mesmo período**, com pessoas parecidas, porque uma segunda-feira de pagamento é difícil para qualquer sistema.

A equipe da Meta levou isso adiante no aplicativo que reescreveu. Além das ondas, manteve um grupo que nunca recebeu a versão nova, para saber se uma mudança vinha dela ou da época do ano. E usou como sinal a parcela de pessoas que **escolhiam voltar** à versão antiga: se ela caía a cada entrega, o novo melhorava aos olhos de quem usa [@nijhara2026, p. 5].

O grupo de comparação tem um custo ético e um prazo. Quem fica de fora de uma correção de segurança, ou preso em uma tela pior, paga pela sua certeza. Em banco e em saúde, use o menor grupo que responde à pergunta, por tempo curto, e nunca para medir algo que você já sabe.

### Quem assina o critério
Um critério escrito por quem será julgado por ele tende a ficar confortável. Divida em três assinaturas: quem usa define **certo**; quem opera define **responde** e **carga**; quem paga a conta do antigo define **retirado**. A equipe que constrói propõe e mede. Se uma das três assinaturas não aparece, o projeto descobriu cedo que falta um dono, e isso já valeu a folha.

## Linha 8: a volta que o programa supõe
`ultima_boa` é o número que salva a noite. Ele tem um buraco. Troque o primeiro erro para 0,9 e rode.

```python rodar falha
ondas = [5, 25, 50, 100]
erros = [0.9, 0.2, 0.3, 0.1]
limite = 0.5
for onda, erro in zip(ondas, erros):
    if erro > limite:
        print(f"Volta para {ultima_boa}%.")
        break
    ultima_boa = onda
```

A variável só nasce quando uma onda dá certo. Se a **primeira** falha, o programa não sabe para onde voltar e quebra no meio da emergência. O conserto cabe em uma linha: começar com `ultima_boa = 0`.

É um erro de iniciante e também um erro de plano. "Voltamos para a última onda boa" soa completo, e ninguém percebe que a primeira onda não tem uma. Zero por cento no novo parece igual ao dia anterior, e não é: a fachada está instalada, os dados já começaram a ser copiados e algumas pessoas viram a tela nova. **Ensaie a volta ao zero antes de sair dele.**

Há um segundo pressuposto na mesma linha. A volta por configuração só funciona se o antigo recebeu o que o novo gravou. Numa jornada de leitura, isso é de graça. Numa de escrita, é o trabalho mais difícil do projeto, e pertence a [aula:fonteverdade] e [aula:corte].

## Linha 10: parar é uma decisão com prazo
`break` encerra o laço, e o programa termina com 25% no novo. No banco, a manhã seguinte existe. Os dois sistemas estão ligados, a fachada divide pedidos, e a causa do 1,4% ainda não foi achada.

A linha 9 registra o motivo. Faltam três campos: quem investiga, até que dia, e o que acontece se a data chegar sem resposta. Há três finais aceitáveis: corrigir e tentar de novo, recuar para zero e desmontar, ou mudar o critério com a assinatura de quem sofre o erro. Ficar em 25% por falta de decisão é o quarto final, e é o que acontece sozinho.

## O que não está no programa: a sincronização
Os dois números da linha 6 somam 100, e a primeira passada diz que nenhum pedido fica sem destino. É verdade para pedidos. Para dados, falta uma peça inteira.

Enquanto as duas partes convivem, uma função migrada pode precisar de dados que moram no antigo, e uma função antiga pode precisar do que o novo gravou. A orientação da AWS sugere uma fila e um agente que atualiza o banco antigo, com um aviso: os dois lados ficam iguais só depois de algum tempo, e isso deve ser tratado como solução tática [@aws2026]. A da Microsoft lembra que os dois sistemas podem precisar chamar um ao outro, e recomenda um tradutor para o novo não herdar as manias do velho [@azure2026]; é o tema de [aula:acl].

Cada uma dessas peças é código que nasce para morrer. Conte-as no plano. Se a lista de peças provisórias não existe, ela também não tem data de saída.

# quebre
## Quando a migração para no meio, o que fica?
Pular as ondas é o erro barulhento. O silencioso é parar entre elas. Quatro coisas permanecem, e nenhuma aparece como incidente.

**Os dois custos.** O antigo continua cobrando quase tudo, e o novo cobra a parte dele.

**A ponte.** Fachada, sincronização e tradutores foram feitos para meses e passam a ser infraestrutura permanente, sem dono.

**A dúvida.** Quem chega à equipe precisa aprender os dois, mais a regra que diz qual vale. A resposta costuma morar em uma pessoa.

**A desconfiança.** Larson observa que uma migração deixada pela metade torna as equipes muito mais resistentes a entrar na próxima, porque cada equipe que adere está apostando que você vai terminar [@larson2018].

Cartwright, Horn e Lewis descrevem o ciclo inteiro. Uma organização passou por vários programas de modernização, de três a cinco anos cada. Em todos, em algum ponto, o negócio mudou mais depressa que o plano, e começou-se de novo. Nos que usavam entrega gradual, cada tentativa deixou **mais uma camada** de tecnologia um pouco mais nova sobre as antigas. Nenhum desligou nada [@cartwright2024].

O gradual, portanto, não protege do fracasso. Ele muda a forma do fracasso: em vez de uma queda, um depósito.

## Seis hospitais de 170, durante três anos
O departamento de veteranos dos Estados Unidos tenta trocar seu prontuário desde 2001. Três tentativas foram abandonadas. A quarta começou em 2017, com um plano em etapas por região [@gao2026, p. 5-6]. O antigo tem mais de 40 anos e cerca de 130 variações espalhadas pelos centros médicos [@gao2026, p. 5].

O novo entrou no primeiro centro em outubro de 2020 e em mais quatro em 2022. Em abril de 2023, com queixas de quem atendia e de quem era atendido, o departamento suspendeu novas entradas. Um sexto centro entrou em 2024 [@gao2026, p. 2 e 7]. A pausa durou cerca de três anos.

Parar foi certo? Os motivos eram sérios: 14 correções de segurança do paciente precisavam vir antes de qualquer expansão [@gao2026, p. 9]. Em setembro de 2024, 69% das pessoas que responderam à pesquisa ainda discordavam de que estivessem satisfeitas [@gao2025, p. 25]. Seguir teria espalhado o dano. A pausa é o critério de corte funcionando, em escala nacional.

E ela teve preço. Em março de 2025, a auditoria projetava que, oito anos depois do contrato, 94% dos centros ainda estariam no sistema antigo [@gao2025, p. 22]. As estimativas do custo total mudaram assim [@gao2026, p. 11]:

| Data da estimativa | Custo do ciclo de vida, em bilhões de dólares | O que cobre |
|---|---|---|
| Janeiro de 2019 | 16,1 | 10 anos, contrato, infraestrutura e gestão |
| Outubro de 2022 | 49,8 | 13 anos de implantação e 15 de operação, em valores de 2022 |
| Fevereiro de 2026 | 56,5 | Implantação até 2031, mais operação |

As três linhas não medem a mesma coisa, e a coluna da direita existe para impedir a divisão de uma pela outra. O aumento também não é "o custo da pausa". A lição que sobrevive é mais modesta: a primeira estimativa não trazia a operação de longo prazo, e uma parada de três anos no meio obriga a refazer todas.

A migração recomeçou em 2026, com treze centros em seis meses, e a previsão é terminar em 2031 [@gao2026, p. 9]. **Uma parada com motivo, lista do que corrigir e critério para voltar é diferente de um abandono.** As duas têm a mesma aparência no gráfico de progresso.

## Quanto tempo dura "pela metade"?
Ninguém publica uma estatística de migrações paradas em empresas. Na nossa busca apareceu um número redondo e assustador, a porcentagem de projetos deste tipo que travam nos primeiros noventa dias. Ele vinha sem amostra, sem método e sem fonte. Não o repetimos aqui; se ele chegar à sua mesa, pergunte de onde saiu.

Existe um lugar onde dá para contar: o código aberto. Bruno Góis Mateus e Matias Martinez olharam 244 aplicativos Android que tinham código em Kotlin, a linguagem mais nova, quase sempre ao lado de Java, a mais antiga. Classificaram a história de cada um [@mateus2019, p. 24 do PDF].

| O que aconteceu com o código antigo | Aplicativos | Parte |
|---|---|---|
| Chegou a zero | 63 | 26% |
| Diminui, e ainda existe | 52 | 21% |
| Sem tendência de queda, ou voltou a crescer | 103 | 42% |
| Nunca existiu: nasceu na linguagem nova | 19 | 8% |
| Outros casos | 7 | 3% |

A soma das linhas é desta aula, a partir da tabela dos autores. Um em cada quatro tinha terminado. Quatro em cada dez conviviam com as duas sem uma tendência clara de saída.

Cuidado com o verbo. O estudo não pergunta se alguém **queria** terminar. As duas linguagens funcionam juntas no mesmo aplicativo, e conviver pode ser uma escolha sensata. É também um retrato de 2017 e 2018, pouco depois da adoção, e aplicativo pequeno não é banco. O que a tabela mostra é o que acontece quando a convivência é barata: ela fica.

Entrevistas com profissionais dizem algo parecido. Hamdy Michael Ayas, Philipp Leitner e Regina Hebig ouviram 19 pessoas de migrações para microsserviços. Muitas organizações consideram a migração concluída **mesmo com partes na forma antiga** [@ayas2023, p. 14 do PDF]. E as equipes tratavam a migração como atividade lateral, ao lado das funções novas [@ayas2023, p. 44 do PDF].

Terminar, então, tem duas definições em uso. Para quem paga, é a última fatura. Para quem constrói, é quando o que incomodava deixou de incomodar. Um projeto que não escolhe uma das duas no começo descobre a diferença no fim, quando o orçamento acaba.

## Por que a retirada não acontece sozinha
Loureiro perguntou exatamente isso na empresa que estudou, e achou quatro razões [@loureiro2018, p. 96]:

1. **A chave ficou.** O mecanismo que permitia voltar ao caminho antigo foi mantido depois da validação. Enquanto ele existe, o código antigo precisa existir.
2. **As peças estavam coladas.** Classes do fluxo antigo eram usadas, por engano, também no novo.
3. **Havia medo.** Sem testes e sem certeza de quem usava o quê, a cautela mandava não mexer.
4. **Ninguém era o dono.** Várias equipes trabalhavam no mesmo assunto, e o conhecimento não circulava.

A primeira merece destaque, porque é uma virtude que venceu o prazo. A chave que dá a volta segura **é** a mesma que prende o antigo. No terceiro marco, a equipe retirou a chave e o código logo depois da validação, e o total de código caiu pela primeira vez [@loureiro2018, p. 91 e 93]. A diferença entre os marcos foi uma tarefa a mais na lista.

A economia política tem um nome para o fenômeno mais amplo. Kevin Murphy, Andrei Shleifer e Robert Vishny modelaram reformas em que parte da economia segue regra nova e parte segue regra velha; os recursos correm para onde a regra é mais vantajosa, e o conjunto pode produzir menos [@murphy1992]. A analogia com sistemas é da aula. Quando dois caminhos estão abertos, cada área usa o que lhe convém, e a convivência ganha defensores que não existiam no começo.

## Esperança não é plano de retirada
O texto mais franco que encontramos sobre desligar sistemas é de quem faz isso em escala enorme. Hyrum Wright, em um capítulo de livro sobre a engenharia do Google, começa admitindo que a empresa ainda está aprendendo, e que um sistema mal aposentado pode custar **mais** do que um deixado em paz [@wright2020].

Ele separa dois tipos de aposentadoria. A **consultiva** avisa que existe algo melhor e torce para que as pessoas mudem. Serve para anunciar o novo e reduz um pouco o uso novo do antigo. Quase nunca faz alguém sair. A **compulsória** tem data, e depois dela quem ficou para trás para de funcionar. Para dar certo, precisa de três coisas [@wright2020]:

1. **Uma equipe própria**, que ajuda cada área a sair. Ordem sem ajuda vira tarefa imposta sem verba, e gera raiva.
2. **Autoridade para cumprir a data**, depois de avisos suficientes. Se a última área pode vetar, não era compulsória.
3. **Dono explícito.** Sem ele, nenhum aviso move o trabalho.

Duas práticas do capítulo servem a qualquer tamanho de empresa. Desligar o antigo por períodos curtos e anunciados, cada vez mais longos, revela dependências que ninguém conhecia. E comemorar cada peça apagada como se comemora uma função entregue dá à equipe um progresso que se vê [@wright2020].

O relato tem o viés do lugar. O Google guarda quase todo o código em um repositório só e enxerga quem usa o quê. Em um banco com fornecedores, pacotes e planilhas, descobrir a última dependência é bem mais difícil. A direção do conselho sobrevive: **quem não consegue obrigar precisa, ao menos, ajudar; quem não faz nenhuma das duas coisas está esperando**.

### Um país que pôs validade nos sistemas
A Estônia tentou resolver o problema por regra. O governo decretou que soluções de tecnologia de importância material nunca devem ter mais de 13 anos, conta Robert Charette em uma revista de engenharia [@charette2020]. A ideia é elegante: a pergunta deixa de ser "por que trocar?" e vira "por que ainda não?".

O contexto pede cuidado. O país refez sua infraestrutura quase do zero nos anos 1990, depois da independência, e por isso começou com pouco sistema antigo [@charette2020]. Não encontramos avaliação de quantos sistemas cumprem o prazo nem de quanto a regra custa, e não lemos o decreto, só o relato. Uma validade fixa também pode mandar trocar o que funciona bem. Como provocação para a sua empresa, vale o exercício: que idade tem o sistema mais velho, e quem decidiu que ele fica?

## Duas que chegaram ao fim
Sem casos completos, a aula viraria uma coleção de avisos.

**O portal do Rio Grande do Norte** foi do piloto ao desligamento em três meses, de junho a setembro de 2017 [@justino2018, p. 73-74]. O código novo ficou com cerca de 247 mil linhas, contra 282 mil do antigo, repartidas em nove conjuntos com manutenção separada [@justino2018, p. 73]. O sistema não encolheu quase nada; ficou divisível. O período curto de convivência contou a favor: não houve tempo para o antigo ganhar defensores.

**A seguradora de Cartwright, Horn e Lewis** começou pelo seguro residencial, escolhido por equilibrar risco e receita. Construiu o conjunto inteiro de perguntas antes de trocar, abriu uma fase de teste para quem quisesse, decidiu com reunião de ir ou não ir, e redirecionou clientes ao longo de semanas: 1%, 5%, 10%, até 100%. Só depois passou para o seguro de veículos, e repetiu até desligar o antigo [@cartwright2021]. É um relato de consultoria, sem datas nem custos.

As duas têm em comum o que falta às paradas: um pedaço **inteiro** por vez, uma decisão marcada e um desligamento que fazia parte do plano. Diferem em quase tudo o mais. Duas histórias bem contadas não medem a chance de terminar. Servem para desenhar a sua.

O contraste está em dois casos públicos britânicos contados em [aula:dualrun]: um sistema policial que ficou com um dos dois antigos e viu a economia prevista cair de 46% para 12%, e um programa de fronteira em que manter os antigos custou mais do que construir os novos.

## Quando parar no meio foi a decisão certa
A nota original de Fowler abria essa porta, e há casos que passam por ela.

Diogo Faustino e colegas, em Lisboa e Coimbra, dividiram um sistema acadêmico em dois tempos: primeiro em módulos bem separados dentro do **mesmo** programa, depois em microsserviços. O primeiro passo exigiu mexer em mais da metade das entidades do domínio. O segundo foi, em grande parte, mapeamento repetitivo de chamadas, e piorou o desempenho de funções que trocavam muita informação. Eles recomendam o programa único e bem dividido como etapa intermediária, e tratam como uma escolha a pesar se vale ir além dele [@faustino2022, p. 4-6, 9 e 10]. É um caso só, com um tipo de código.

Há quem tenha ido até o fim e voltado. Ruoyu Su, Xiaozhou Li e Davide Taibi procuraram relatos de volta de microsserviços para um programa único e acharam quatro, com cinco razões principais: custo, complexidade, escala, desempenho e organização [@su2024]. Quatro relatos não medem frequência. Mostram que o destino também se revê.

O que separa parar bem de parar mal? Os casos sugerem três sinais. O meio é um **lugar**, com nome e desenho, e não uma interrupção. As peças provisórias foram retiradas ou promovidas, com dono e orçamento. E alguém escreveu que acabou. O programa em módulos de Faustino cumpre ao menos o primeiro. O depósito de camadas de Cartwright não cumpre nenhum.

::: exemplo Uma parada em ordem, em cinco linhas
"Em 30 de junho encerramos a migração do cadastro com três de seis jornadas no sistema novo. As outras ficam no antigo por tempo indeterminado, porque ele tem suporte até 2031 e custa 9 por mês. A fachada passa a ser um serviço da equipe de canais. A sincronização de endereços foi removida: o novo é o dono. Reabrimos a decisão se o suporte mudar ou se o custo passar de 20."
:::

## Quanto custa manter os dois lados
A aula [aula:dualrun] faz a conta do mês e do contrato. Aqui interessam os custos que nascem **por ser um padrão de substituição por partes**. Poucos foram medidos. Reunimos os que encontramos, com o contexto ao lado.

| O que custa | Medida | Onde |
|---|---|---|
| Código a mais no meio do caminho | +31% de linhas e +37% de complexidade no segundo marco | Cobrança em empresa brasileira, um caso [@loureiro2018, p. 69 e 82] |
| Peso do programa com as duas versões | cerca de 1,2 vez o original, e volta a 1 depois da retirada | Aplicativo de celular da Meta, relato da própria empresa [@nijhara2026, p. 9] |
| Tempo da equipe em conferir e apoiar | 308 pessoas no escritório central e 156 voluntárias só no primeiro grupo de 2026 | Prontuário dos veteranos [@gao2026, p. 15-16] |
| Prazo para dois sistemas de folha | encurtado em cerca de 3 anos, em parte pelo custo e pela complexidade de operar ambos | Governo do Canadá [@oag2026, p. iii] |
| Mudança repetida à mão em uma base enorme | cerca de 2 anos para trocar um tipo de identificador | Google, relato da própria empresa [@ziftci2025, p. 3 do PDF] |

Nenhuma linha se soma com outra. Elas dizem onde olhar.

A segunda linha é a mais interessante, porque o custo ficou **baixo**. A equipe compilou as duas versões do aplicativo como partes isoladas, que não se enxergam, e compartilhou o que era comum. Retirar a antiga virou apagar uma peça da montagem, sem auditoria [@nijhara2026, p. 8]. Migraram em ondas de 1%, 10%, 50% e 100%, com um grupo permanente fora do novo, para comparar [@nijhara2026, p. 5]. O preço da convivência depende do **desenho do corte**: quanto menos as duas partes se misturam, menos custa mantê-las e menos custa separá-las.

O relato pede desconto. São os autores avaliando o próprio sistema, em uma plataforma, com expressões como "quase zero" no lugar de contagens [@nijhara2026, p. 9-10].

### A folha do meio, preenchida
O Alameda paga 40 por mês pela ponte. De onde vem o número? A tabela abre a conta, em milhares, com valores inventados. A coluna que importa é a segunda.

| Linha | Depende de quantas jornadas estão abertas? | Com 1 aberta | Com 3 | Com 6 |
|---|---|---|---|---|
| Operar a fachada | Não | 10 | 10 | 10 |
| Plantão que conhece os dois lados | Não | 7 | 7 | 7 |
| Sincronizar dados | Sim, 9 cada | 9 | 27 | 54 |
| Conferir e explicar diferenças | Sim, 5 cada | 5 | 15 | 30 |
| Testar duas vezes | Sim, 5 cada | 5 | 15 | 30 |
| Fazer a mesma mudança nos dois | Sim, 4 cada | 4 | 12 | 24 |
| **Total por mês** | | **40** | **86** | **155** |

Quase toda a conta varia com o que está **aberto**, e não com o tamanho do sistema. O plano de quatro meses por jornada, em fila, custa $24 \times 40 = 960$. O mesmo trabalho com as seis abertas custa $24 \times 155 = 3.720$, quase quatro vezes mais, para acabar no mesmo mês.

A tabela dá também a pergunta certa quando alguém pedir para abrir mais uma: "quem paga os 23 por mês, e por quantos meses?". Sem resposta, a jornada nova espera a anterior sair. Troque os números pelos seus. A linha que mais surpreende costuma ser a das diferenças, porque ela consome quem mais conhece o negócio, e essas pessoas já tinham trabalho.

### A mudança feita duas vezes
Há um custo que quase nunca entra na planilha. Enquanto a jornada convive, uma regra nova precisa valer nos dois lados. Se o banco recebe 12 mudanças obrigatórias por ano e 4 tocam jornadas em convivência, são 4 mudanças feitas, testadas e publicadas em dobro. Pior: elas precisam entrar **no mesmo momento**, ou o cliente recebe respostas diferentes conforme a rota.

A conta sugere uma tática. Deixe em convivência poucas jornadas por vez, por pouco tempo. Seis jornadas abertas ao mesmo tempo expõem cada mudança à chance de cair em seis lugares. Uma fila, com uma ou duas abertas, custa menos do que um painel com todas em 40%.

## A inteligência artificial encurta a cauda?
A última parte de uma migração é comprida e sem graça: centenas de lugares pequenos, cada um com sua exceção. Celal Ziftci e colegas, do Google, descrevem uma troca de identificadores que, feita à mão, tinha levado cerca de dois anos. Com um processo que localiza os pontos e usa um modelo de linguagem para propor a mudança, três pessoas fizeram 39 migrações em doze meses. O modelo gerou 74% das mudanças enviadas, e a equipe **estimou** metade do tempo [@ziftci2025, p. 1 do PDF].

É promissor, com três cuidados. O tempo poupado é estimativa de quem fez. As mudanças eram do mesmo tipo, o melhor caso para automação. E a parte que trava as migrações dos casos acima não era digitar código: era saber quem usa, decidir apagar e assinar embaixo.

## Quem cuida do antigo
Um projeto deste tipo costuma dividir as pessoas em dois grupos sem dizer. Um constrói o novo, aprende a tecnologia que o mercado pede e apresenta resultados. O outro mantém o antigo de pé, atende à noite e responde perguntas do primeiro. O prazo longo, que parece prudência na planilha, é para esse segundo grupo uma temporada em um lugar que todos dizem que vai acabar.

Trate isso no plano. Rodízio entre os dois lados, participação no desenho do novo, reconhecimento por jornada **retirada** e uma conversa franca sobre o que cada pessoa fará depois. Larson recomenda guardar a maior parte da comemoração e do reconhecimento para a conclusão, porque começar sem terminar costuma criar mais dívida [@larson2018]. Pode-se ir além: comemore com quem desligou a máquina, e chame quem a ligou pela primeira vez.

### O plantão que o painel não mostra
A cena é composta e fictícia, com números inventados. Uma editora de livros didáticos leva os pedidos das escolas para um sistema novo, uma jornada por vez. Murilo conduz nove pessoas no novo. Ismênia, com três colegas, mantém o antigo há doze anos. O painel do programa mostra jornadas concluídas. Na sexta-feira, ela pede a conversa de sempre com Cássia, a diretora, e leva duas folhas.

A primeira é o caderno do plantão. Em seis meses foram 31 chamadas de madrugada, todas atendidas pelo time dela. Em 22 delas o antigo estava bem: a falha era na cópia de dados entre os dois lados, uma peça que nasceu com o projeto novo. A segunda folha é uma proposta de emprego.

"Não estou pedindo aumento", diz Ismênia. "Estou avisando. Nos últimos dois anos, três pessoas foram promovidas no novo e nenhuma no meu lado. Eu acordo pela ponte que eles construíram."

Murilo, chamado depois, fica surpreso, e a surpresa é sincera. Ele avisou em março que a cópia era frágil. Recebeu como resposta um prazo. Como as falhas são consertadas antes das oito da manhã, ele concluiu que tinham parado.

### Três contas, e nenhuma é grátis
Cássia usa a conta do prazo, de "Veja rodar". Restam 60 unidades de trabalho no antigo. O time migra 6 por mês, e 2 novas entram.

| Caminho | O que acontece | Meses até o fim |
|---|---|---|
| Deixar como está, se Ismênia ficar | $60/(6-2)$ | 15 |
| Deixar como está, se ela sair e o ritmo cair para 3 | $60/(3-2)$ | 60 |
| Rodízio: três meses a 4 por mês, e depois o ritmo volta | $3 + 54/(6-2)$ | 16,5 |

O rodízio põe duas pessoas do novo no plantão, com Ismênia ao lado, e duas do antigo no desenho das próximas jornadas. Custa um mês e meio e a data que Cássia tinha anunciado. O ritmo de 3 sem Ismênia é um palpite, e o de volta a 6 também. A conta não prova o rodízio. Ela mostra que o cenário que ninguém tinha escrito é o mais caro.

Há outra saída razoável: um bônus para Ismênia ficar até o fim. É mais rápida, não atrasa nada e reconhece o trabalho dela. Só que mantém uma pessoa acordando por uma peça alheia, e compra tempo em vez de espalhar o que ela sabe.

### O que se sabe sobre trocar as pessoas de lugar
Uma equipe da Universidade Federal de Pernambuco ouviu 48 pessoas de uma grande organização de software que usava rodízio. A variedade e o aprendizado melhoravam. Subiam também a carga mental e o risco para o desempenho, e quem mudava muito recebia menos retorno sobre o próprio trabalho. A conclusão pede equilíbrio [@santos2016]. Depois, um questionário com 126 profissionais de 40 empresas trouxe um resultado mais duro: quanto mais intenso o rodízio, **menor** a satisfação e **maior** o esgotamento [@santos2019, p. 142 e 143]. É uma associação, e não prova de causa. Os autores lembram que muitos outros estudos acharam o contrário, e que a amostra não foi sorteada [@santos2019, p. 143 e 144].

Do primeiro trabalho lemos o resumo, e do segundo, os resultados e os limites. Os dois tratam de troca entre projetos, e não entre o velho e o novo de um mesmo sistema. A lição para Cássia é de dose: um rodízio de três meses, com começo e fim, por escolha de quem vai, e com alguém que diga a cada pessoa como ela está indo.

**Um degrau acima.** Uma principal põe no quadro do programa um quinto número: chamadas fora de hora, por peça e por quem atendeu. Com ele, Murilo teria sabido em abril. Cássia olha para a sua própria assinatura nas três promoções. Ela premiou jornada concluída, e quem segurava as jornadas concluídas de madrugada não aparecia no critério. A editora não esqueceu o time de Ismênia. Ela disse a ele, duas vezes por ano, quanto valia.

::: exercicio A resposta de segunda-feira
Escreva o que Cássia diz a Ismênia na segunda-feira, em até oito frases. Ela não pode prometer uma promoção, porque o comitê só se reúne em maio.
:::
::: solucao
Uma versão: "Li o caderno. Das 31 chamadas, 22 eram da cópia de dados, e o seu time atendeu todas. Eu premiei as jornadas e não olhei para isso; o erro é meu. A partir do dia 1º, duas pessoas do time do Murilo entram no plantão, e a cópia passa a ser dele. Quero você no desenho das três próximas jornadas, se for do seu interesse. Em maio levo o seu nome ao comitê, com o caderno, e não posso garantir o resultado. Se a proposta que você recebeu for melhor para você, eu entendo, e peço que combinemos a passagem. O que ficou faltando aqui?"

**Correção, de 0 a 5.** Usa os números dela, e não um elogio (1). Reconhece a decisão que causou o problema (1). Muda o plantão com data e com dono, sem depender de ela ficar (2). Separa o que está decidido do que não está (1). Perde um ponto quem oferece dinheiro e deixa as chamadas onde estavam.
:::

# agora
## O contrato de uma jornada, em uma página
Preencha uma folha destas **antes** de desviar o primeiro pedido. Está preenchida para o extrato do Alameda, com valores inventados.

| Campo | Resposta |
|---|---|
| A jornada, em uma frase | A partir da data final, quem consulta o extrato não toca no sistema antigo |
| Onde o pedido é desviado | Fachada dos canais, por conta |
| Dados que cruzam a fronteira | Lançamentos do dia, do antigo para o novo; nada volta |
| Critério para entrar | Seis perguntas respondidas, com nome ao lado de cada uma |
| Ondas | 5%, 25%, 50%, 100%; ao menos 3 dias e 50 mil pedidos em cada |
| Se falhar | Volta à onda anterior; na primeira, volta a zero; causa em até 10 dias |
| Peças provisórias criadas | Fachada, cópia de lançamentos, chave por conta |
| O que será retirado do antigo | 14 telas, 9 consultas, 1 rotina noturna |
| Data da retirada | 30 dias depois de 100% |
| O que libera a chave de volta | Um fechamento de mês sem diferença acima de 1 centavo |
| Quem assina "acabou" | Quem paga a conta do antigo |

Dois campos fazem o trabalho difícil. "O que será retirado" impede que a jornada termine em 100% e pare ali. "O que libera a chave de volta" resolve a virtude que venceu o prazo: a chave tem um dia para morrer.

### O quadro do programa cabe em quatro números
Percentual de pedidos desviados é o número que todo mundo pede, e é o que menos diz. Acompanhe estes quatro por mês:

1. **Jornadas concluídas**, com retirada feita, sobre o total.
2. **O que saiu do antigo**: linhas, tabelas, rotinas, contratos. Escolha um e não troque.
3. **O que entrou no antigo** no mesmo mês, com quem autorizou.
4. **Peças provisórias vivas**, com a idade da mais velha.

Se o segundo ficar em zero por três meses, a reunião muda de assunto. A aula [aula:medirmig] trata do painel completo.

### Antes de apagar, quatro cuidados
Retirar é a parte que dá medo, e o medo tem razão. Um roteiro curto:

1. **Meça o silêncio.** Registre quem ainda chama a parte antiga por um ciclo completo do negócio, o que inclui o fechamento do mês e, se existir, o do ano.
2. **Desligue antes de apagar.** Bloqueie o acesso por uma hora, depois por um dia, depois por duas semanas, com aviso e um caminho rápido para religar. Quem precisava aparece [@wright2020].
3. **Separe código de registro.** O programa pode sair; os dados podem ter prazo legal de guarda. Quem responde por isso é a área jurídica, e a pergunta vai por escrito.
4. **Apague de verdade.** Código desligado e guardado "por via das dúvidas" continua confundindo quem chega. O histórico de versões já guarda a cópia.

### Quando não usar o padrão
- **O sistema é pequeno.** A AWS e a Microsoft dizem o mesmo: reescrever de uma vez pode ser mais eficiente [@aws2026; @azure2026].
- **Não há onde desviar.** Sem um ponto comum de passagem, o primeiro projeto é criar esse ponto, dentro do antigo.
- **O prazo é curto e o antigo precisa sair inteiro.** A orientação da Microsoft também lista esse caso [@azure2026].
- **Os dois não podem ter verdades diferentes.** Um livro de saldos de banco central é o exemplo de [aula:bigbang].
- **Ninguém aceita congelar o antigo.** Pela conta do prazo, o fim não chega.

## Na segunda-feira, em quarenta minutos
1. Escolha uma migração em andamento. Escreva quantos por cento dos pedidos já foram desviados.
2. Pergunte o que foi **apagado** do antigo desde o começo. Peça um número.
3. Liste as chaves de volta que continuam ligadas e há quanto tempo.
4. Marque a retirada de **uma** delas para as próximas duas semanas, com nome.
5. Conte as mudanças que entraram no antigo no último mês.

## Uma conversa sobre parar
Personagens fictícias. Três das seis jornadas do Alameda estão prontas, e Otávio, do orçamento, quer encerrar.

**Otávio:** "As próximas três custam 1.950 e economizam 15 por mês. Não fecha."

**Lúcia:** "Sozinhas, não fecham mesmo. Posso mostrar o que elas liberam juntas?"

**Otávio:** "Pode."

**Lúcia:** "Quando a última sair, param 120 do antigo e 40 das peças do meio. São 160 por mês que não aparecem em nenhuma jornada."

**Otávio:** "E se a gente parar agora e deixar como está?"

**Lúcia:** "Continuamos pagando os 160, mais o que o novo custa. Se a decisão for parar, eu respeito, e quero parar direito: tirar a sincronização, dar dono à fachada e escrever por quanto tempo o antigo tem suporte. Isso custa 180 e eu trouxe a lista."

Ela fez duas coisas. Trocou a comparação de "próxima jornada" para "o que falta contra o que libera". E ofereceu a alternativa **com preço**, para que parar deixasse de ser a opção gratuita.

## Exercícios
::: exercicio 1. Conserte o começo
No programa da primeira passada, a primeira onda tem erro de 0,9. O que acontece? Mude uma linha para que o resultado seja correto e diga o que ele deve mostrar.
:::
::: solucao
O programa para com `NameError`, porque `ultima_boa` ainda não existe. Escreva `ultima_boa = 0` antes do laço. O resultado passa a ser: onda de 5% com erro de 0,9%, volta para 0%. No plano real, a mesma linha se chama "ensaio da volta ao zero".
:::

::: exercicio 2. Prova para quem é pequeno
A jornada de segunda via recebe 200 pedidos por dia. O limite é 0,5%. Quantos dias a 100% do tráfego são necessários para ter 600 pedidos sem erro? E a 5%? Proponha outra prova.
:::
::: solucao
A 100%, três dias, se não aparecer nenhum erro. A 5% são 10 pedidos por dia, e 600 levam 60 dias. A onda não serve aqui. Reprocesse os pedidos dos últimos seis meses, cerca de 36 mil, nos dois sistemas, e compare. Depois ligue para todos, com conferência manual dos primeiros dias e volta pronta.
:::

::: exercicio 3. A corrida
Restam 240 funções no antigo. A equipe migra 12 por mês e entram 7. Quando acaba? A diretoria oferece contratar gente para migrar 15 por mês ou apoiar um congelamento que baixa as entradas para 2. Qual encurta mais?
:::
::: solucao
Hoje: $240/(12-7) = 48$ meses. Com mais gente: $240/(15-7) = 30$. Com o congelamento: $240/(12-2) = 24$. O congelamento ganha e costuma custar menos, mas a conta não mostra o preço de dizer "espere" a cinco pedidos por mês. Leve os dois números e a lista dos pedidos adiados.
:::

::: exercicio 4. Prove o empate
No modelo das seis jornadas, ignore o tempo de execução e chame de $H$ o horizonte em meses. Depois de concluídas algumas jornadas, restam custos somados $C_r$ e economias mensais somadas $B_r$. Mostre a condição para que valha terminar tudo, e calcule o menor $k + F$ que justifica as três últimas do Alameda com $H = 36$.
:::
::: solucao
Terminar custa $C_r$ e rende $H(B_r + k + F)$. Vale quando
$$ k + F > \frac{C_r}{H} - B_r $$
As três últimas custam $600+700+650 = 1.950$ e economizam $8+5+2 = 15$. Então $k+F > 1.950/36 - 15 = 39{,}2$. O Alameda tem 160, quatro vezes o necessário. Com o antigo a 20 por mês e a ponte a 10, a soma seria 30, e parar seria a decisão certa. A resposta depende do preço do antigo, e não da beleza do novo.
:::

::: exercicio 5. Leia a curva
Use os dados de Loureiro: 199.761 linhas no começo, 261.589 no segundo marco, 152.881 no quarto. O antigo tinha 104.381 linhas no fim, de um total de 153.686. (a) Quanto o total subiu e quanto caiu em relação ao início? (b) Que parte do código final ainda está no antigo? (c) A frase "a migração reduziu o código em 23%" está certa?
:::
::: solucao
(a) $+31\%$ no segundo marco e $-23\%$ no quarto. (b) $104.381/153.686 = 68\%$: três anos depois, o antigo ainda era a maior parte. (c) O número está certo e a causa, não. Parte da queda veio de código morto e de testes abandonados que podiam ter saído sem migração nenhuma, como o próprio autor adverte. Uma frase melhor: "o total caiu 23%, por migração e limpeza somadas, e o antigo ainda guarda dois terços do código".
:::

::: exercicio 6. Quando a ponte é o melhor negócio
Uma peça provisória custa 90 para construir e 5 por mês. Ela permite migrar em ondas e evita, em média, uma falha que custaria 400, com chance de 30%. Por quantos meses a peça se paga? O que o resultado diz sobre a data de retirada?
:::
::: solucao
O ganho esperado é $0{,}3 \times 400 = 120$. Descontada a construção, sobram 30, que pagam 6 meses de operação. Depois disso, ela custa mais do que evita, a menos que haja outra jornada para usá-la. A data de retirada sai da conta, e não do costume: seis meses, ou uma nova justificativa.
:::

## Um caso com mais de uma resposta defensável
::: exercicio 7. Questão de qualificação: o meio do caminho da Cooperativa Vale do Ipê
A Vale do Ipê é uma cooperativa de crédito fictícia, com 310 mil pessoas associadas. Começou há 30 meses a substituir o sistema central por jornadas.

**Os fatos.** Das onze jornadas, cinco estão a 100% no novo: extrato, cadastro, cartões, avisos e atendimento. Nenhuma teve o código retirado do antigo. Outras duas, transferências e boletos, estão a 40% há sete meses. Quatro não começaram: contabilidade, crédito, tarifas e relatórios ao regulador. O antigo custa 380 mil por mês, com 85% fixos, e o fornecedor encerra o suporte em 26 meses. A ponte custa 95 mil por mês. A sincronização de saldos falhou quatro vezes no último trimestre, e em uma delas 1.900 pessoas viram saldo errado por três horas. Entram seis mudanças por mês no antigo; a equipe migra o equivalente a nove. Das oito pessoas que conhecem o antigo, duas se aposentam em um ano.

**As pessoas.** A presidência quer anunciar "85% dos acessos no sistema novo". A área de crédito não aceita mudar antes da safra, daqui a cinco meses. A auditoria interna pede o fim da sincronização de saldos nos dois sentidos.

Escreva a recomendação em até uma página: continuar, parar ou reordenar, com critério, ordem, custo e o que mudaria sua posição.
:::
::: solucao
**O que os dados dizem.** O número da presidência é verdadeiro e mede a coisa errada: acessos são consultas, e o que falta é onde o dinheiro mora. Nada foi retirado em 30 meses, então a cooperativa mantém onze jornadas antigas e sete novas. O estado mais perigoso é o das duas jornadas a 40%: escrevem dos dois lados e dependem da peça que já falhou quatro vezes. A corrida rende $9-6 = 3$ por mês. O prazo verdadeiro não é o do fornecedor, e sim a aposentadoria de quem conhece o antigo.

**Uma resposta defensável.** Não abrir jornada nova por quatro meses. Primeiro, decidir transferências e boletos: levar a 100% com dono único do saldo, ou recuar a zero em 60 dias se o critério falhar. Ao mesmo tempo, retirar as cinco concluídas, uma a cada três semanas. Congelar o antigo com exceção para lei e segurança, o que dobraria ou triplicaria o ritmo líquido. Depois, tarifas, contabilidade e relatórios; crédito após a safra. Contratar por dois anos uma das pessoas que se aposentam.

**Outra resposta defensável.** Parar em ordem no estado atual para as jornadas de consulta e tratar o núcleo como **uma** troca, com ensaio, em 18 meses, porque contabilidade, crédito, tarifas e saldos conversam demais entre si. Exige recuar transferências e boletos agora e aceitar a dureza de [aula:bigbang]. Tem a vantagem de acabar com a sincronização de saldos em semanas.

**Respostas que não passam.** Seguir como está e abrir crédito "para manter o ritmo". Parar tudo e ficar no antigo sem dizer o que acontece em 26 meses. Prometer 100% em um ano com ritmo líquido de três por mês. Anunciar os 85% sem dizer que nada foi desligado.

**Critérios de correção.** Separou acessos de jornadas concluídas? Tratou os 40% parados como o maior risco? Fez a conta da corrida? Pôs a retirada antes de jornada nova? Deu destino à sincronização? Considerou as pessoas que saem? Escreveu o que faria mudar de ideia? As duas primeiras respostas podem receber nota máxima se responderem às sete.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em substituições por partes, quanto tempo passa entre uma parte atender 100% no novo e o código equivalente sair do antigo, e o que está associado à demora?

**Método.** Mineração de repositórios. Escolha de 20 a 40 projetos abertos que documentem uma troca gradual de componente. Para cada parte, date três eventos: primeiro uso do novo, última chamada ao antigo e remoção do antigo. Use análise de sobrevivência, porque muitas partes ainda não terão saído. Entreviste mantenedoras e mantenedores de seis projetos.

**Dado.** Histórico de versões, textos de mudança e discussões públicas.

**Ameaças à validade.** Projeto aberto não tem fatura do antigo, e o incentivo para apagar é outro. "Última chamada" depende da ferramenta que a detecta. E quem documenta a troca talvez seja quem mais termina: o resultado subestimaria a demora.

# lembrar
## O que está firme e o que é aposta
**Demonstrado.** Sem retirada, o total só cresce. O prazo depende da diferença entre o que sai e o que entra. A última jornada libera o que nenhuma outra libera.

**Medido em poucos lugares.** Em uma empresa brasileira, o código subiu 31% no meio do caminho e caiu quando a equipe parou para apagar. Em 244 aplicativos, um quarto tinha chegado ao fim da linguagem antiga. Em um portal estadual, a última onda trouxe seis vezes a carga da anterior.

**Relatado por quem vende ou por quem fez.** Que o gradual custa menos no total. Que poucos param. Que muitos param. Não encontramos medida comparável para nenhuma das três frases.

**Aposta desta aula.** Exigir a retirada como parte da jornada muda o resultado mais do que qualquer ferramenta de desvio.

## O que ainda se discute
::: debate Funções novas ajudam ou atrapalham a migração?
**Ajudam.** Fowler descreve o começo com acréscimos pequenos, muitas vezes funções novas, construídos por cima do antigo e separados dele [@fowler2024]. Elas pagam o projeto e mantêm o apoio.

**Atrapalham.** Stefan Strobl, que acompanhou três trocas de porte, viu a mais tranquila proibir funções novas, com exceção do inevitável [@strobl2019, p. 101]. Função nova consome a equipe e adia a retirada.

**O que decide.** O estado do dinheiro e da confiança. Sem apoio, a função nova compra tempo. Com apoio, ela rouba o fim. Uma regra possível: função nova entra se vier **amarrada** a uma retirada na mesma jornada.
:::

::: debate O padrão ainda precisa existir quando a máquina reescreve o código?
**Menos.** Se traduzir ficar barato, cai o custo de fazer o novo inteiro, e a troca única volta a ser atraente.

**Mais.** O custo que cai é o de escrever. Provar que está certo, desviar pessoas e voltar atrás continuam custando o mesmo, e haverá mais código novo a provar.

**O que observar.** A parte do prazo gasta em escrever contra a parte gasta em decidir e conferir. O relato do Google mede a primeira. Falta medir a segunda.
:::

## Problemas em aberto
::: aberto Quanto custa o meio, comparado aos dois extremos?
Não encontramos estudo que acompanhasse o custo total de trocas graduais e únicas de tamanho parecido. **Como investigar:** pares de projetos em uma mesma organização, com registro de horas por sistema. **Ameaça:** os difíceis de dividir vão para um lado, e a comparação já nasce torta.
:::

::: aberto Como saber que uma migração parou?
Parar raramente tem data. **Como investigar:** definir um sinal observável, como três meses sem retirada, e medir com que antecedência ele prevê o abandono. **Ameaça:** pausas legítimas, como a dos hospitais de veteranos, dão o mesmo sinal.
:::

## O que faria esta aula mudar de conselho
Um conjunto de migrações em que manter o antigo indefinidamente, atrás de uma fachada, tivesse custado menos e falhado menos do que terminar. Ou a prova de que o código retirado cedo faz falta com frequência, o que daria razão a quem guarda a chave por mais tempo.

## Se você guardar quatro frases
1. A jornada acaba quando sai do antigo, e não quando chega a 100% no novo.
2. Critério é limite, quantidade de prova e data de retirada.
3. O prazo depende do que ainda entra no antigo.
4. Parar no meio pode ser certo. Precisa de nome, dono e preço.
