# ideia
## O problema não é onde guardar o token, é quem consegue lê-lo
A discussão costuma começar errada: `localStorage`, memória ou cookie? Antes de escolher a gaveta, vale perguntar quem mora na casa. No navegador, todo o código de uma página roda com os mesmos poderes. O seu, o da biblioteca de gráficos e o que alguém conseguiu injetar são, para o navegador, a mesma página.

::: definicao Credencial levável
Uma credencial é **levável** quando o código da página consegue obter o valor dela e esse valor funciona em outro lugar, sem a página. Um token de acesso comum é do tipo **ao portador**: quem o apresenta é atendido, como em uma nota de dinheiro.
:::

O BFF não esconde melhor o token dentro da página. Ele faz com que nenhuma credencial levável chegue a ela. O que chega é um cookie `HttpOnly`, que o navegador envia e o JavaScript não lê.

A RFC 10017, a boa prática da IETF para aplicações no navegador, dá ao BFF três responsabilidades: ser o cliente OAuth com segredo próprio, guardar os tokens em uma sessão ligada a um cookie e encaminhar os pedidos à API com o token certo [@rfc10017, seção 6.1]. A primeira costuma ser esquecida, e a parte das falhas mostra por que ela pesa tanto quanto as outras.

## A mesma sigla nasceu com outro motivo
O nome surgiu por uma razão que não era segurança. Sam Newman descreveu o padrão em 2015 a partir do que viu na SoundCloud e na REA: uma API única tentava atender telas muito diferentes e virava um gargalo entre equipes. A saída foi um servidor por experiência, mantido por quem faz a tela [@newman2015].

A RFC usa a mesma sigla com ênfase em outra coisa, e avisa que o BFF não deve ser confundido com um gateway: ele é uma parte da aplicação da interface e é o cliente OAuth dela [@rfc10017, seção 6.1].

| | BFF de Newman | BFF da RFC 10017 |
|---|---|---|
| Dor que resolve | Uma API para telas que divergem | Token exposto ao JavaScript |
| Quantos | Um por experiência | Um por aplicação de navegador |
| Teste de que funciona | A equipe da tela publica sozinha | Nenhum token aparece no navegador |
| Pode falhar sendo o outro | Junta dados e ainda entrega o token à página | Protege o token e atende dez telas |

As duas ideias cabem no mesmo servidor, e nenhuma garante a outra. Quando alguém disser "já temos BFF", pergunte de qual coluna. A aula [aula:bff] cuida da primeira, e [aula:gateway] separa o que é política comum. Aqui interessa a segunda.

## Como o conselho mudou
Por anos, a recomendação para páginas foi o fluxo implícito, em que o token voltava no próprio endereço. Havia um motivo técnico: os navegadores não tinham um modo difundido de a página falar com o servidor de autorização em outro domínio. Esse motivo acabou, e hoje o fluxo implícito não deve ser usado [@rfc10017, seção 7.2].

O passo seguinte foi fazer a página conduzir o fluxo com código de autorização e PKCE. Isso resolveu a interceptação do código. Não resolveu o código malicioso dentro da página, que é outro problema. A RFC 10017 organiza os três desenhos atuais do mais seguro para o menos: BFF, servidor que obtém o token e o entrega à página, e página que faz tudo [@rfc10017, seção 6].

A aula [aula:oauth] explica os papéis do protocolo, e [aula:sessao] compara sessão e token. Esta parte do princípio de que você já conhece os dois.

# imagine
## A recepção guarda a chave, e ainda obedece a quem usa a pulseira
A imagem do hotel acerta no ponto principal: a chave da despensa nunca atravessa o balcão, e a pulseira só vale na recepção.

Ela pode dar uma sensação falsa. Suponha que alguém não roube a pulseira, mas convença você, no saguão, a pedir vinte cafés. A recepção vai entregar os vinte. A pulseira é verdadeira e a pessoa também. O balcão protege a chave, e não decide se o pedido faz sentido.

Falta ainda uma regra de recepção que a história não conta. Se um hóspede disser "leve a chave até o endereço que está neste papel", a pessoa da recepção tem de recusar. Parece absurdo no hotel. Em servidores, é um defeito comum, e você vai vê-lo rodar.

# preveja
## "Token de cinco minutos resolve"
O raciocínio parece bom: se o token vence logo, o roubo vale pouco. Antes da conta, dê um palpite. Um script malicioso roda em uma página que ainda vai ficar aberta por 20 minutos. O token de acesso vale 60, 10 ou 5 minutos. O de renovação, 8 horas, como no exemplo da própria RFC. Por quanto tempo o atacante consegue agir em cada desenho?

```python rodar
def minutos_de_abuso(desenho, pagina_aberta, vida_acesso, vida_renovacao):
    if desenho == "BFF":
        return pagina_aberta
    if desenho == "servidor entrega":
        return pagina_aberta + vida_acesso
    return max(pagina_aberta + vida_acesso, vida_renovacao)


print("acesso vale   BFF   servidor entrega   só navegador")
for vida in (60, 10, 5):
    linha = [
        minutos_de_abuso(d, 20, vida, 480) for d in ("BFF", "servidor entrega", "só navegador")
    ]
    print(f"{vida:>7} min {linha[0]:>5} {linha[1]:>18} {linha[2]:>14}")
```

Encurtar o token ajuda na coluna do meio, de 80 para 25 minutos. Na última, não muda nada: quem leva a renovação fabrica acessos novos. E nada fica abaixo dos 20 minutos, porque durante esse tempo o script age de dentro.

Os números são de um modelo simples, no pior caso, e supõem que o servidor de autorização não perceba nada. O que importa é a forma: a vida curta reduz **uma** das parcelas.

## "Quem rouba uma vez, rouba o token daquele instante"
O roubo não precisa ser um evento. A RFC descreve a versão persistente: o script agenda uma cópia do token a cada poucos segundos e sempre tem o mais novo. Contra isso, vida curta e rotação do token de renovação rendem pouco. O atacante espera a página fechar e usa a última renovação, que a aplicação legítima não vai mais apresentar, e por isso ninguém nota a repetição [@rfc10017, seção 5.1.2].

## "Se o token estiver bem escondido, acabou"
Este é o palpite que mais engana gente experiente. Suponha um esconderijo perfeito dentro do navegador. O script malicioso não precisa achar o token: ele abre um quadro invisível e pede **outro**, usando a sessão que a pessoa já tem no servidor de autorização. Para esse servidor, o pedido é igual ao legítimo [@rfc10017, seção 5.1.3].

Sun e Beznosov mediram algo assim em 2012, em 96 sites que aceitavam entrar com a conta do Facebook. Com um defeito de XSS em qualquer página do site, conseguiam obter um token em 91% deles. O teste funcionou até em sites que só tratavam o token no servidor, porque a autorização era concedida em silêncio a quem já tinha autorizado antes [@sun2012, p. 2, 6]. Os sites mudaram desde então, e a porcentagem é daquela época. O mecanismo continua descrito na norma de 2026.

# rodar
## Quatro ataques, três desenhos
Junte o que foi dito e o efeito de cada desenho pode ser deduzido de duas perguntas: o que a página consegue ler? O cliente OAuth tem segredo?

```python rodar
desenhos = {
    "BFF": {"le_acesso": False, "le_renovacao": False, "cliente": "secreto"},
    "servidor entrega": {"le_acesso": True, "le_renovacao": False, "cliente": "secreto"},
    "só navegador": {"le_acesso": True, "le_renovacao": True, "cliente": "público"},
}


def o_que_consegue(d):
    ganhos = ["agir com a página aberta"]
    if d["le_acesso"]:
        ganhos.append("usar o acesso fora dali até vencer")
    if d["le_renovacao"]:
        ganhos.append("renovar o acesso roubado")
    if d["cliente"] == "público":
        ganhos.append("pedir tokens novos em silêncio")
    return ganhos


for nome, desenho in desenhos.items():
    print(nome)
    for ganho in o_que_consegue(desenho):
        print("   ", ganho)
```

```svg alt="Tabela de quatro ataques por três desenhos. No BFF, só o primeiro ataque funciona, agir com a página aberta. No servidor que entrega o token, os dois primeiros. No desenho só no navegador, os quatro" legenda="Cada linha é algo que um script malicioso tenta. A primeira é igual nas três colunas, e a diferença entre os desenhos está nas outras três."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="210" y="24" font-size="15" text-anchor="middle" fill="#34d399">BFF</text><text x="284" y="24" font-size="15" text-anchor="middle" fill="#facc15">servidor</text><text x="284" y="42" font-size="15" text-anchor="middle" fill="#facc15">entrega</text><text x="358" y="24" font-size="15" text-anchor="middle" fill="#fb8b8b">só</text><text x="358" y="42" font-size="15" text-anchor="middle" fill="#fb8b8b">navegador</text><text x="12" y="77" font-size="15" text-anchor="start" fill="#e6edf3">agir com a</text><text x="12" y="95" font-size="15" text-anchor="start" fill="#e6edf3">página aberta</text><rect x="182" y="62" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="211" y="88" font-size="15" text-anchor="middle" fill="#fb8b8b">sim</text><rect x="256" y="62" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="285" y="88" font-size="15" text-anchor="middle" fill="#fb8b8b">sim</text><rect x="330" y="62" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="359" y="88" font-size="15" text-anchor="middle" fill="#fb8b8b">sim</text><text x="12" y="133" font-size="15" text-anchor="start" fill="#e6edf3">usar o token</text><text x="12" y="151" font-size="15" text-anchor="start" fill="#e6edf3">fora dali</text><rect x="182" y="118" width="58" height="42" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="211" y="144" font-size="15" text-anchor="middle" fill="#34d399">não</text><rect x="256" y="118" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="285" y="144" font-size="15" text-anchor="middle" fill="#fb8b8b">sim</text><rect x="330" y="118" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="359" y="144" font-size="15" text-anchor="middle" fill="#fb8b8b">sim</text><text x="12" y="189" font-size="15" text-anchor="start" fill="#e6edf3">renovar o</text><text x="12" y="207" font-size="15" text-anchor="start" fill="#e6edf3">token roubado</text><rect x="182" y="174" width="58" height="42" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="211" y="200" font-size="15" text-anchor="middle" fill="#34d399">não</text><rect x="256" y="174" width="58" height="42" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="285" y="200" font-size="15" text-anchor="middle" fill="#34d399">não</text><rect x="330" y="174" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="359" y="200" font-size="15" text-anchor="middle" fill="#fb8b8b">sim</text><text x="12" y="245" font-size="15" text-anchor="start" fill="#e6edf3">pedir tokens</text><text x="12" y="263" font-size="15" text-anchor="start" fill="#e6edf3">em silêncio</text><rect x="182" y="230" width="58" height="42" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="211" y="256" font-size="15" text-anchor="middle" fill="#34d399">não</text><rect x="256" y="230" width="58" height="42" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="285" y="256" font-size="15" text-anchor="middle" fill="#34d399">não</text><rect x="330" y="230" width="58" height="42" rx="7" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="359" y="256" font-size="15" text-anchor="middle" fill="#fb8b8b">sim</text></svg>
```

A primeira linha é igual nos três. Nenhuma arquitetura de login impede um código malicioso de agir enquanto a página está aberta, e a RFC diz isso sem rodeios: a única defesa é evitar que ele rode [@rfc10017, seção 6.1.4.1].

A última linha é a que o segredo do cliente resolve. Mesmo que o script consiga um código de autorização, falta a ele a credencial para trocá-lo por tokens, e ela está no servidor. Por isso a norma **exige** que o BFF seja um cliente com segredo [@rfc10017, seção 6.1.3.1]. Um servidor que guarda tokens e se apresenta como cliente público perde essa proteção.

## O que se prova sobre o BFF
Dá para escrever a garantia como um resultado, e o ganho está em ver as hipóteses.

::: teorema O que não atravessa não pode ser levado
Suponha que: (1) o navegador cumpra `HttpOnly` e a política de mesma origem; (2) o BFF envie o token somente à API, e nenhuma resposta dele contenha um token ou o valor do cookie; (3) a API aceite somente tokens, e o BFF, somente o cookie; (4) o servidor de autorização só entregue tokens a quem apresente o segredo do cliente; (5) a pessoa não digite a senha na página atacada; (6) o script não consiga ler nenhum código de autorização. Então um script na página não consegue enviar para fora nenhum valor que dê acesso à API ou ao BFF depois que a página fechar. E nenhum desenho que mantenha a página funcionando impede esse script de agir enquanto ela está aberta.
:::

::: demonstracao
Primeira parte. O que o script pode mandar para fora é função do que ele lê: o conteúdo da página, o armazenamento da origem e as respostas aos pedidos que faz. Pela hipótese 2, nenhuma resposta traz token nem cookie, e o BFF não manda o token a outro lugar. Pela 1, o cookie não aparece em leitura nenhuma. Pela 6, ele não lê códigos de autorização, e pela 4 não obtém tokens direto do servidor que os emite. Pela 5, a senha não passa por ali. Logo, nenhum valor ao alcance dele é aceito pela API ou pelo BFF, que pela hipótese 3 só aceitam token e cookie.

Segunda parte. Se a página legítima consegue fazer uma operação, ela o faz com pedidos que o navegador completa com o cookie. O script roda na mesma origem, com os mesmos poderes, e pode fazer os mesmos pedidos. Um servidor que os recusasse recusaria também os legítimos, porque são iguais.
:::

Duas ressalvas. O teorema fala de **acesso**, e não de dados: o que a página já mostrou pode ser copiado para fora. E a segunda parte tem uma exceção útil, as operações que pedem algo que o script não tem, como confirmar no celular. Aí os pedidos deixam de ser iguais. Confirmar cada pagamento, e não só a entrada, usa essa exceção.

Cada hipótese é um lugar por onde a garantia escapa. A 2 falha com uma rota de depuração que devolve a sessão inteira. A 3 falha quando a API também aceita o cookie. A 5 falha com um falso "sua sessão expirou" desenhado pelo próprio script, e por isso a entrada deve ficar no endereço do servidor de autorização, com uma forma de entrar que resista a páginas falsas.

A 6 parece sobrar, já que o código sozinho não vale nada sem o segredo do cliente. Ela não sobra, porque alguém tem esse segredo e atende a qualquer pessoa: o próprio BFF. Quem ataca começa um login no computador dele e guarda o endereço de autorização que o BFF gerou. O script abre esse endereço no navegador da vítima, em um quadro invisível. Se conseguir ler o código que volta, envia-o ao atacante, que o entrega ao BFF na sessão **dele**. O segredo está certo, o PKCE também, e a sessão do atacante passa a ter o token da vítima. Esse raciocínio é nosso, e a norma não o detalha. A consequência prática é cuidar do endereço de retorno: ele não deve abrir dentro de um quadro, e deve sempre redirecionar para um endereço sem o código, inclusive quando dá erro.

O resto desta aula percorre esses lugares.

## Com que frequência o código malicioso entra
A proteção vale o quanto o risco existe. Quatro medidas ajudam a dimensioná-lo.

**Quase todo site executa código de terceiros.** Em 2012, 88,45% dos 10.000 sites mais visitados carregavam ao menos uma biblioteca de outro domínio, e alguns confiavam em até 295 servidores diferentes [@nikiforakis2012, p. 2-3]. Cada um deles pode, se for invadido, rodar código na página.

**O armazenamento do navegador é tratado como confiável.** Steffens e colegas examinaram os 5.000 domínios mais visitados. Mais de 8% usavam um valor guardado no navegador de um modo que permitia executar código. Entre os sites que usam dados guardados, eram 21% [@steffens2019, p. 1]. Um ataque que entra uma vez pode, assim, voltar a cada visita.

**Terceiros leem esse armazenamento.** Ahmad, Casarin e Calzavara, da Universidade de Veneza, acompanharam 3.207 fluxos de dados ligados a ele, em 651 domínios. Um terço envolvia outra origem, e 71% eram de rastreadores conhecidos [@ahmad2022, p. 4-5]. Eles não mediram tokens. O que se conclui é que um token ali teria companhia.

**A barreira mais citada costuma estar mal montada.** A Content Security Policy diz ao navegador quais scripts podem rodar. Em um levantamento do Google, 94,68% das políticas que tentavam limitar scripts podiam ser contornadas, em geral por listas de domínios permitidos [@weichselbaum2016, p. 1]. O trabalho é de 2016 e propôs a alternativa que a RFC 10017 hoje recomenda, com um código de uso único em cada script autorizado [@rfc10017, seção 5].

São quatro populações e quatro datas diferentes. Juntas, sustentam uma frase modesta: contar com a ausência de código malicioso é uma aposta ruim.

## Quinta-feira, 17h: "isso não sai"
As quatro medidas acima convencem quem já se preocupava. Em um projeto real, a conversa costuma chegar tarde e com prazo no meio. A cena é composta e fictícia, com números inventados.

Uma rede de clínicas veterinárias vai lançar na segunda-feira uma página para as famílias acompanharem consultas. Trinta clínicas já treinaram as recepções. Na quinta, às 17h, Iara, da segurança, abre o navegador e encontra o token de renovação em `localStorage`, válido por 30 dias. Ela escreve no canal do projeto: "isso não sai".

Caio, que lidera a interface, responde na frente de todos: "você só aparece para dizer não".

### O que aconteceu em março
Os dois têm razão, e a prova está no mesmo canal, meses antes. Em março, alguém da equipe de Caio perguntou: "onde a gente guarda o token?". A resposta veio 19 dias depois. Era o endereço de uma norma longa, sem uma palavra sobre o caso deles. A equipe já tinha seguido um tutorial.

Iara atende sozinha 14 equipes. No último incidente, o relatório citou o nome dela, e não o de quem liberou o sistema. Ela aprendeu a escrever pouco e a não deixar dúvida.

Lorena, a gerente do produto, prometeu a data às clínicas. Ela lê as duas mensagens e entende uma coisa: o lançamento morreu, e ninguém lhe disse o tamanho do risco.

### A culpa não está onde se costuma pôr
Hala Assal e Sonia Chiasson ouviram 123 pessoas que desenvolvem software no Canadá e nos Estados Unidos. A maioria não tratava segurança como problema dos outros. O obstáculo mais citado foi a falta de um plano ou processo formal [@assal2019, p. 8 e 10]. Sete pessoas contaram que, com o prazo em cima, entregavam sabendo da falha, para resolver depois [@assal2019, p. 10]. São respostas de quem aceitou falar de si, e podem embelezar.

Hernan Palombo e colegas chegaram perto por outro caminho. Dois pesquisadores trabalharam dentro de uma empresa de software, somando um ano e meio. Viram falhas introduzidas ou ignoradas **de propósito**, pela dificuldade de conciliar as responsabilidades de cada parte interessada, e concluem que não dá para pôr tudo na conta da falta de conhecimento [@palombo2020]. Lemos o resumo, e é uma empresa só. Os dois trabalhos apontam para a mesma pergunta: quem devia ter respondido em março?

### Entre "não sai" e "sai assim"
| Caminho | Ganha | Perde |
|---|---|---|
| Esperar o BFF, três semanas | o desenho certo | a palavra de Lorena com 30 clínicas |
| Lançar como está | a data | um token de 30 dias ao alcance de qualquer script da página |
| Lançar na segunda só a agenda, sem token de renovação, com acesso de uma hora na memória; o BFF em três semanas | a data, com um dano menor se algo der errado | a pessoa entra de novo a cada hora ou ao recarregar; receitas e pagamentos esperam |

O terceiro não é seguro. É **menos** inseguro, e a diferença precisa ser dita em voz alta: um script malicioso ainda pode agir com a página aberta e levar um acesso que vale até uma hora. Iara escreve isso em três linhas. Ela não assina o risco, e Caio também não. Quem assina é Tadeu, o diretor da área, porque é ele quem pode dizer às clínicas que esperem. A folha tem uma data para acabar. Se o BFF não estiver no ar nela, a página sai do ar.

Tadeu pergunta se não dava para "deixar como estava, são três semanas". Iara responde com a tabela, e não com a norma. Ele escolhe a terceira linha.

O custo se espalha. As recepções ouvem reclamação de quem precisa entrar de novo. Caio refaz a entrada duas vezes em um mês. E Iara passa as três semanas construindo o BFF **com** a equipe, em forma de modelo que outra equipe possa copiar, enquanto quatro revisões de outros projetos esperam. Ela avisa as quatro no primeiro dia.

::: exercicio Reescreva "isso não sai"
Você achou uma falha séria a dois dias úteis do lançamento. Escreva a mensagem ao canal do projeto, em até seis frases.
:::
::: solucao
Uma versão: "A página guarda um token de renovação de 30 dias onde qualquer script consegue ler. Se um script malicioso entrar, ele age em nome da pessoa durante um mês, mesmo com a página fechada. Não recomendo lançar assim. Dá para manter a segunda-feira só com a agenda, sem esse token, e com entrada a cada hora; o desenho completo leva três semanas. O risco que sobra precisa do aceite de quem responde pela área, até amanhã ao meio-dia. Vi que vocês perguntaram isso em março e a resposta não ajudou; posso sentar com o Caio hoje às 18h."

**Correção, de 0 a 5.** Descreve o dano em consequência, e não em sigla (1). Recomenda com clareza (1). Oferece um caminho que cabe no prazo e diz o que se perde nele (1). Separa quem avisa de quem aceita o risco (1). Reconhece a própria parte no atraso, se houver (1). Se já houver sinal de invasão, a mensagem é outra: acione o plano de incidente, e não o canal do projeto.
:::

**Um degrau acima.** Uma principal conta quantas das 14 equipes têm o mesmo defeito, acha cinco e troca cinco recusas por um modelo pronto. Uma diretora lê as datas: 19 dias para uma resposta, e uma pessoa para 14 equipes. Ela tinha dado a Iara poder para parar um lançamento, e a ninguém o dever de responder em março. Colheu o que desenhou: segurança que só se vê na quinta-feira.

# linhas
## O cookie, atributo por atributo
O programa da aula põe três marcas no cookie. A norma pede mais, e cada item fecha uma porta específica [@rfc10017, seção 6.1.3.2].

| Item | Força na norma | Porta que fecha |
|---|---|---|
| `Secure` | Obrigatório | O cookie viajar sem criptografia |
| `HttpOnly` | Obrigatório | O script ler o valor |
| `SameSite=Strict` | Recomendado | Outro **site** disparar pedidos com ele |
| Caminho `/` | Recomendado | Exigência do prefixo abaixo |
| Sem `Domain` | Recomendado | O cookie valer nos subdomínios |
| Prefixo `__Host-Http-` | Recomendado | Um subdomínio ou um script criar um cookie de mesmo nome |

O último item é o menos conhecido. O navegador só aceita um cookie cujo nome comece com `__Host-` se ele vier por conexão segura, com caminho `/` e sem `Domain`. A regra fica no **nome** porque o servidor não recebe os atributos de volta: ele vê nome e valor, e nada mais. Um nome que só pode existir de um jeito carrega a prova consigo.

Pouca gente usa. Em junho de 2022, entre 58.068 origens que criavam cookies, 113 usavam o prefixo `__Host-` [@squarcina2023, p. 5547].

## Site e origem são fronteiras diferentes
Quase todo erro com CSRF nesse desenho vem de trocar uma palavra pela outra.

- **Origem** é o trio esquema, nome completo e porta. `https://aluno.escola.test` e `https://blog.escola.test` são origens diferentes.
- **Site** é o domínio registrável. Os dois endereços são do **mesmo site**.

`SameSite` protege contra outro site. Não protege contra o vizinho.

```svg alt="Um contorno tracejado reúne duas origens do site escola.test, a do BFF e a de um blog invadido. A seta do blog ao BFF leva o cookie. A seta que vem de premios.test, fora do contorno, está cortada por um xis" legenda="O contorno amarelo é o site. SameSite barra quem está fora dele, à direita, e deixa passar o vizinho de dentro."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="12" y="34" width="262" height="250" rx="14" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="9 6"/><text x="143" y="24" font-size="15" text-anchor="middle" fill="#facc15">um site: escola.test</text><rect x="34" y="54" width="218" height="58" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="143.0" y="79.0" font-size="15" text-anchor="middle" fill="#e6edf3">aluno.escola.test</text><text x="143.0" y="98.0" font-size="15" text-anchor="middle" fill="#e6edf3">BFF</text><rect x="34" y="212" width="218" height="58" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="143.0" y="237.0" font-size="15" text-anchor="middle" fill="#e6edf3">blog.escola.test</text><text x="143.0" y="256.0" font-size="15" text-anchor="middle" fill="#e6edf3">invadido</text><rect x="302" y="122" width="88" height="76" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="346.0" y="156.0" font-size="15" text-anchor="middle" fill="#e6edf3">premios.</text><text x="346.0" y="175.0" font-size="15" text-anchor="middle" fill="#e6edf3">test</text><path d="M143 212L143.0 123.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(143.0 123.0) rotate(-90.0)"/><text x="152" y="158" font-size="15" text-anchor="start" fill="#fb8b8b">o cookie</text><text x="152" y="178" font-size="15" text-anchor="start" fill="#fb8b8b">vai junto</text><path d="M302 150L267.9 110.8" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(267.9 110.8) rotate(-131.0)"/><path d="M272 122l16 -16M288 122l-16 -16" stroke="#34d399" stroke-width="4"/><text x="336" y="222" font-size="15" text-anchor="middle" fill="#34d399">cookie</text><text x="336" y="241" font-size="15" text-anchor="middle" fill="#34d399">barrado</text></svg>
```

O programa imita três decisões: a do navegador ao anexar o cookie, a da consulta prévia do CORS e a do BFF ao exigir um cabeçalho próprio. A função que calcula o site pega as duas últimas partes do nome, o que é suficiente para os exemplos e erraria em domínios como `.com.br`, que os navegadores tratam com uma lista pública.

```python rodar
def site(host):
    return ".".join(host.split(".")[-2:])


def chega_com_cookie(origem, bff, samesite):
    if samesite == "strict":
        return site(origem) == site(bff)
    return True


def navegador_envia(origem, bff, cabecalho_proprio, liberadas=()):
    consulta_previa = origem != bff and cabecalho_proprio
    return not consulta_previa or origem in liberadas


def ataque_funciona(origem, exige_cabecalho, bff="aluno.escola.test"):
    enviado = navegador_envia(origem, bff, cabecalho_proprio=exige_cabecalho)
    return enviado and chega_com_cookie(origem, bff, "strict")


for origem in ["premios.test", "blog.escola.test"]:
    for exige in [False, True]:
        print(
            f"{origem:<17} exige cabeçalho: {exige!s:<6} ataque funciona: {ataque_funciona(origem, exige)}"
        )
```

O blog da escola, se invadido, consegue pagar em seu nome quando a única defesa é o `SameSite`. O cabeçalho próprio resolve porque obriga o navegador a perguntar antes ao BFF se aquela origem pode, e o BFF não autoriza.

A ideia do cabeçalho é antiga. Barth, Jackson e Mitchell já a descreviam em 2008 como eficaz, com um custo: toda operação que muda algo precisa sair por script, e não por formulário comum [@barth2008, p. 2]. Para uma página moderna, o custo sumiu, porque ela já trabalha assim. A RFC torna a defesa contra CSRF obrigatória e avisa que confiar só no CORS falha: um `POST` sem corpo e sem cabeçalho próprio passa sem a consulta prévia [@rfc10017, seção 6.1.3.3.2].

::: debate SameSite resolve o CSRF?
Khodayari e Pellegrino estudaram os 500 mil sites mais visitados durante a mudança de padrão dos navegadores. Concluem que boa parte da eficácia depende de quem desenvolve entender a regra, e encontraram contornos em sites populares. O novo padrão também afetou cerca de 19% das funções que dependiam de pedidos entre sites, a maioria de anúncios [@khodayari2022]. Lemos o resumo desse trabalho.

Squarcina e colegas vão além. Com um atacante em um subdomínio, mostram que até os tokens contra CSRF, tidos como a defesa forte, falham em arcabouços conhecidos: 9 dos 13 analisados tinham alguma falha de integridade de sessão [@squarcina2023, p. 5540].

A RFC fica no meio: `SameSite=Strict` é adequado **se** nenhuma outra aplicação dividir o site com o BFF [@rfc10017, seção 6.1.3.3.1]. Os três concordam quando a pergunta é bem feita. O atributo é bom contra estranhos e não foi feito contra vizinhos.
:::

## O valor do cookie precisa ser impossível de adivinhar
Na aula, a sessão se chama `s-1`, para caber na tela. Se fosse assim de verdade, seria suficiente tentar `s-2`. Quantas letras são necessárias? Se há $S$ sessões abertas e o código tem $b$ bits sorteados, o número médio de tentativas até acertar alguma é perto de $2^b/(2S)$.

```python rodar
import secrets


def espera(bits, sessoes, por_segundo):
    segundos = 2**bits / sessoes / 2 / por_segundo
    if segundos < 60:
        return f"{segundos:.0f} segundos"
    return f"{segundos / (365 * 24 * 3600):.0e} anos"


for bits in (32, 64, 128):
    print(
        f"código de {bits:>3} bits: em média, {espera(bits, 100_000, 10_000)} até acertar uma sessão"
    )
print("um código de 128 bits ocupa", len(secrets.token_urlsafe(16)), "letras")
```

O gerador importa tanto quanto o tamanho. Em Python, use `secrets`, feito para isso, e não `random`, cuja sequência pode ser reconstruída por quem observa as saídas.

## O identificador muda na entrada
Existe um ataque que não rouba a sessão: ele a **oferece**. A pessoa atacante abre uma sessão, planta o identificador no navegador da vítima e espera. Quando a vítima entra, o servidor associa a conta dela a uma sessão que outra pessoa conhece.

A defesa cabe em uma linha: ao entrar, crie um identificador novo e apague o antigo. O mesmo vale para o segredo contra CSRF. No estudo de Squarcina e colegas, 7 dos 12 arcabouços que guardavam esse segredo na sessão estavam vulneráveis, e em 6 a causa foi não trocá-lo na entrada. A correção proposta foi verificada por computador em um modelo formal [@squarcina2023, p. 5549, 5552].

Repare na proteção que um BFF oferece aqui. Ele cria a sessão no fim do fluxo de autorização. Se a criar **sempre** nesse momento, e nunca reaproveitar a que veio no pedido, a fixação não tem onde se apoiar.

## Sessão no servidor ou dentro do cookie
O dicionário `sessoes` da aula é uma sessão no servidor. Há outra opção: pôr os tokens dentro do próprio cookie, cifrados com uma chave que só o BFF tem.

| | Sessão no servidor | Sessão no cookie cifrado |
|---|---|---|
| Cancelar agora | Apague a linha | Revogue os tokens no emissor |
| Várias cópias do BFF | Precisam dividir a tabela | Precisam dividir a chave |
| Tamanho | Um código curto | Limitado pelo tamanho do cookie |
| Se o disco do BFF vazar | Tokens expostos, se não cifrados | Só a chave |

A norma observa que, no BFF, a sessão no cookie perde o seu maior defeito, porque o controle vem da revogação dos tokens. E considera a sessão no servidor recomendável só em escala pequena, pelo trabalho de replicá-la [@rfc10017, seção 6.1.2.3]. Muitas equipes discordam na prática e usam um armazenamento rápido compartilhado. A restrição que decide é outra: com que rapidez você precisa derrubar uma sessão? Se um token de acesso vale por uma hora e a API não consulta o emissor, revogar a renovação não corta o acesso já emitido. Apagar a sessão no servidor corta, porque o token some da única parte que o usava.

# quebre
## A ponte que entrega a chave a qualquer endereço
O BFF recebe um pedido, anexa o token e encaminha. Quem escolhe o destino? Uma versão tentadora monta o endereço com o caminho que veio da página, para não ter de escrever uma rota por operação.

```python rodar
from urllib.parse import urljoin, urlsplit

API = "https://api.escola.test/v1/"
ROTAS = {"saldo": API + "saldo", "notas": API + "notas"}


def ponte_aberta(caminho):
    destino = urljoin(API, caminho)
    return urlsplit(destino).netloc


def ponte_com_lista(nome):
    return urlsplit(ROTAS[nome]).netloc if nome in ROTAS else "recusado"


for pedido in ["saldo", "//coleta.test/x", "https://coleta.test/x"]:
    print(
        f"{pedido:<22} aberta manda o token para: {ponte_aberta(pedido):<16} com lista: {ponte_com_lista(pedido)}"
    )
```

A segunda linha é a que surpreende. Um caminho que começa com duas barras é, pela regra dos endereços, um **outro servidor**. A função da biblioteca padrão fez o que devia. O BFF acabou de mandar o token da pessoa para a coleta do atacante, e com isso devolveu ao script o que ele não conseguia ler. É a hipótese 2 do teorema que caiu.

```svg alt="A página pede ao BFF o caminho com duas barras e coleta.test. Do BFF saem duas setas com token: a verde, certa, vai à API, e a vermelha vai à coleta do atacante" legenda="O pedido entra igual aos outros. O BFF anexa o token e o envia para onde o pedido mandou, a seta vermelha."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="12" y="96" width="92" height="58" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="58.0" y="130.5" font-size="15" text-anchor="middle" fill="#e6edf3">página</text><rect x="158" y="96" width="84" height="58" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200.0" y="130.5" font-size="15" text-anchor="middle" fill="#e6edf3">BFF</text><rect x="296" y="30" width="92" height="54" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="342.0" y="62.5" font-size="15" text-anchor="middle" fill="#e6edf3">API</text><rect x="296" y="170" width="92" height="54" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="342.0" y="202.5" font-size="15" text-anchor="middle" fill="#e6edf3">coleta</text><path d="M104 125L147.0 125.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(147.0 125.0) rotate(0.0)"/><text x="74" y="180" font-size="15" text-anchor="middle" fill="#e6edf3">//coleta.test/x</text><path d="M242 112L287.4 70.1" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(287.4 70.1) rotate(-42.7)"/><path d="M242 140L287.5 183.8" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(287.5 183.8) rotate(43.9)"/><text x="236" y="60" font-size="15" text-anchor="middle" fill="#34d399">token</text><text x="236" y="204" font-size="15" text-anchor="middle" fill="#fb8b8b">token</text><text x="200" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">quem escolhe o destino é o pedido</text></svg>
```

A RFC trata disso como obrigação: o BFF tem de validar o destino contra uma lista explícita antes de encaminhar, e limitar também os métodos permitidos em cada rota reduz ainda mais o risco [@rfc10017, seção 6.1.3.6]. O conserto do programa inverte a construção. A página manda um **nome**, e o endereço sai de uma tabela sua. É o princípio da aula [aula:bordafina]: a borda traduz para um conjunto que você definiu, e recusa o resto.

## Três abas derrubam a própria sessão
Alguns servidores de autorização trocam o token de renovação a cada uso. Se um token já usado reaparece, supõem roubo e cancelam a renovação ativa. É uma boa detecção [@rfc9700, seção 4.14.2]. Com ela, o BFF pode se atacar sozinho.

O acesso venceu. A página faz três pedidos ao mesmo tempo. Cada um percebe o vencimento e tenta renovar com o mesmo token.

```python rodar
import asyncio


class Emissor:
    def __init__(self):
        self.atual, self.revogado = 1, False

    async def renovar(self, renovacao):
        await asyncio.sleep(0)
        if self.revogado or renovacao != self.atual:
            self.revogado = True
            return None
        self.atual += 1
        return self.atual


async def pedido(emissor, sessao, trava=None):
    if trava is None:
        lida = sessao["renovacao"]
        await asyncio.sleep(0)
        sessao["renovacao"] = await emissor.renovar(lida)
        return
    async with trava:
        if sessao["vencido"]:
            sessao["renovacao"] = await emissor.renovar(sessao["renovacao"])
            sessao["vencido"] = False


async def tres_abas(com_trava):
    emissor, sessao = Emissor(), {"renovacao": 1, "vencido": True}
    trava = asyncio.Lock() if com_trava else None
    await asyncio.gather(*(pedido(emissor, sessao, trava) for _ in range(3)))
    return "sessão derrubada" if emissor.revogado else "sessão viva"


print("três pedidos juntos, sem trava:", asyncio.run(tres_abas(False)))
print("três pedidos juntos, com trava:", asyncio.run(tres_abas(True)))
```

O primeiro renova. O segundo apresenta um token já gasto, e o emissor derruba tudo. A pessoa é mandada para a tela de entrada sem motivo, de vez em quando, e só com a página movimentada. É o tipo de defeito que ninguém reproduz na própria mesa.

A trava faz o segundo pedido esperar e, ao entrar, descobrir que já não há o que renovar. A segunda conferência, **dentro** da trava, é a parte que se esquece. Com várias cópias do BFF, a trava em memória não é suficiente: ela precisa morar onde mora a sessão, e a aula [aula:lockdist] discute os cuidados. Vale perguntar também se a rotação é necessária. A exigência da norma é para clientes públicos, e o token de renovação de um cliente com segredo já está preso a ele [@rfc9700, seção 2.2.2].

## Dois cookies com o mesmo nome
Um subdomínio pode criar um cookie com `Domain=escola.test`, e o navegador passa a enviar dois cookies chamados `sessao`. O servidor vê só os nomes e valores. Qual vale?

```python rodar
from http.cookies import SimpleCookie
from starlette.requests import cookie_parser

recebido = "sessao=do-atacante; sessao=da-pessoa"
primeiro = dict(p.split("=") for p in reversed(recebido.split("; ")))

print("biblioteca padrão:", SimpleCookie(recebido)["sessao"].value)
print("Starlette:        ", cookie_parser(recebido)["sessao"])
print("fica o primeiro:  ", primeiro["sessao"])
```

As duas bibliotecas ficam com o último. Um leitor que fique com o primeiro escolhe o do atacante. Como a ordem depende do caminho e da data de criação dos cookies, quem ataca tenta ajustá-la até ganhar. O prefixo `__Host-` ataca a causa, porque impede que o segundo cookie exista com aquele nome.

Nem o prefixo é mágico. Squarcina e colegas acharam navegadores e bibliotecas em que um cookie **sem nome**, com o valor `__Host-sid=evil`, chegava ao servidor com a aparência do cookie protegido. Os navegadores corrigiram, e o padrão foi atualizado [@squarcina2023, p. 5540, 5544]. A lição serve além dos cookies: dois leitores da mesma mensagem que não concordam abrem uma falha, o assunto da aula vizinha.

## O que o BFF piora
Um servidor a mais no caminho traz problemas que a página sozinha não tinha.

- **Um alvo que concentra tudo.** Os tokens de todas as pessoas estão no mesmo lugar. Uma falha no BFF vale mais que uma falha em uma página.
- **Um endereço só para a API.** O limite de pedidos por endereço, na API, passa a somar todo mundo e pode bloquear a escola inteira [@rfc10017, seção 6.1.3.5]. Combine outra chave de limite, como a pessoa.
- **Alguém que vê todo o tráfego.** Se o BFF for de outra empresa, ela enxerga cada pedido e cada resposta, o que é uma questão de privacidade [@rfc10017, seção 6.1.3.4].
- **Uma travessia a mais.** A conta está em [aula:chamardireto]. Quando a API é da mesma equipe, a norma admite hospedá-la junto do BFF e atender o pedido ali mesmo, sem rede [@rfc10017, seção 6.1.2.5].

O último item leva à pergunta que evita metade desses projetos: **você precisa de OAuth entre a sua página e a sua API?** Se as duas são suas e dividem o domínio, um cookie de sessão pode ser suficiente. A própria RFC lamenta que aplicações simples fiquem complicadas por usarem OAuth no lugar de uma sessão [@rfc10017, seção 7.1].

::: limite O que não encontramos
Não encontramos nesta busca um estudo que compare, em sistemas reais, incidentes de roubo de token antes e depois da adoção de um BFF. A recomendação da norma se apoia em análise de ameaças e no consenso de especialistas. A análise é sólida, com hipóteses que dá para conferir uma a uma, e continua sendo diferente de uma medida.
:::

# agora
## Exercícios, do aquecimento à prova de qualificação

::: exercicio 1. Que porta ficou aberta?
Diga o que um script malicioso ou um vizinho consegue em cada caso: (a) cookie com `HttpOnly`, sem `Secure`; (b) cookie completo, e uma rota `/debug/sessao` que devolve a sessão em JSON; (c) cookie `SameSite=Strict`, sem cabeçalho próprio, com o blog da empresa em um subdomínio; (d) BFF que aceita `?destino=` no endereço.
:::
::: solucao
(a) O script não lê o cookie, mas ele pode viajar em uma conexão sem criptografia, onde a rede lê. (b) A hipótese 2 do teorema caiu: o script pede a rota e leva os tokens. (c) O blog invadido dispara pedidos com o cookie, porque é do mesmo site. (d) O script pede ao BFF que envie o token para outro servidor.
:::

::: exercicio 2. O pagamento em um GET
Uma equipe exige o cabeçalho próprio em todo `POST`, e deixou `GET /pagar?valor=50` de um sistema antigo. O cookie é `SameSite=Lax`. O que acontece quando a pessoa clica em um link recebido por mensagem?
:::
::: solucao
O navegador abre o endereço, e isso é uma navegação de topo com `GET`. Com `Lax`, o cookie vai junto, e o pagamento é feito. O cabeçalho não foi exigido porque o método não era `POST`. Há dois consertos, e os dois são necessários: `GET` nunca muda nada, e o cookie passa a `Strict`. O primeiro é o que resolve a causa.
:::

::: exercicio 3. Revogação e tempo
O token de acesso vale 15 minutos e a API o confere sem consultar o emissor. Uma aluna avisa que o computador foi roubado com a sessão aberta. Quanto tempo leva para cortar o acesso com (a) token na página, (b) sessão no servidor do BFF, (c) sessão em cookie cifrado?
:::
::: solucao
(a) Até 15 minutos depois de revogar a renovação, porque o token já emitido continua aceito. (b) Imediato: apagada a sessão, o BFF não tem mais o que anexar. (c) O BFF recebe o cookie e ainda encontra nele um token válido. Se ele não consultar nada, são até 15 minutos. Para cortar antes, é preciso uma lista de sessões canceladas no BFF, o que devolve parte do estado que o cookie evitava.
:::

::: exercicio 4. Um cookie preso ao aparelho
Um programa malicioso instalado no computador lê o arquivo de cookies do navegador. O BFF ajuda? E uma chave guardada em hardware?
:::
::: solucao
O BFF não ajuda: `HttpOnly` limita o JavaScript, e não outro programa da máquina. O cookie lido funciona em outro computador, porque também é uma credencial ao portador. A norma reconhece esse roubo como crescente [@rfc10017, seção 8.6].

Uma chave que não sai do hardware muda isso. É a proposta Device Bound Session Credentials, em desenvolvimento no W3C: o navegador prova de tempos em tempos que ainda tem a chave, e o cookie copiado perde a validade logo. O documento declara o limite: o programa malicioso ainda age **naquele** aparelho enquanto estiver nele [@dbsc, seção 2.1]. É a segunda parte do teorema, um andar abaixo.
:::

::: exercicio 5. Nível de qualificação
O DPoP prende o token a uma chave que o navegador não deixa exportar. Um colega propõe: "com DPoP na página, dispensamos o BFF". (a) Quais das quatro linhas da figura o DPoP muda? (b) Construa o ataque que sobra. (c) Qual hipótese do teorema o DPoP não fornece? (d) Em que situação a proposta é aceitável?
:::
::: solucao
(a) As linhas de usar e de renovar fora da página. Um token levado sem a chave não serve [@rfc10017, seção 6.3.4.2.2].

(b) O script gera um par de chaves **próprio**, inicia em silêncio um fluxo de autorização novo e apresenta a chave dele ao trocar o código. Recebe tokens presos à chave do atacante e os leva embora. A chave legítima nunca foi tocada. A RFC descreve esse caminho [@rfc10017, seção 5.1.3]. Existe também o uso no próprio lugar, em que o script pede à página que assine provas; a norma do DPoP avisa que, com código hostil no cliente, a garantia deixa de valer [@rfc9449, seção 11.4].

(c) A hipótese 4. A página é um cliente público, então qualquer código na origem dela pode completar um fluxo.

(d) Quando não há servidor possível, os dados são de baixo risco e se quer reduzir o dano de um token vazado por outros caminhos, como um registro de log. A RFC não recomenda o cliente só no navegador para aplicações de negócio ou com dados pessoais [@rfc10017, seção 6.3.4.3].
:::

## Roteiro de pesquisa pequeno e viável
**Pergunta.** Entre projetos abertos que se dizem BFF, quantos cumprem as exigências da norma?

**Método.** Busque projetos públicos com "BFF" na descrição e classifique cada um: de Newman, da RFC, ou dos dois. Nos que tratam login, confira oito itens: cliente com segredo, tokens ausentes das respostas, `Secure`, `HttpOnly`, `SameSite`, prefixo, defesa contra CSRF e lista de destinos. Rode tudo na sua máquina, com contas de teste.

**Dado.** Uma tabela de projeto por item, com a linha do código que sustenta cada resposta.

**Ameaças.** Projetos de demonstração exageram as falhas. Itens podem ser cumpridos por um componente da frente, fora do código. Duas pessoas classificam, e você informa a concordância.

**Cuidado ético.** Não teste sistemas de terceiros no ar. Se achar uma falha em um projeto em uso, avise quem o mantém antes de publicar.

# lembrar
## O que está em debate
**Separar dentro do navegador ou fora dele?** O BFF leva o privilégio para outra máquina. Outra linha de pesquisa tenta separar privilégios na própria página. Na tese de doutorado em Berkeley, Akhawe pôs a maior parte do código em componentes sem privilégio e deixou um núcleo pequeno com acesso ao que importa. Nos casos estudados, o código com todos os poderes encolheu de 6 a 10.000 vezes [@akhawe2014, p. 32]. A tese de Yip, no MIT, seguiu a informação entre o servidor e o navegador para que código não confiável não a levasse para fora [@yiptese]. As duas ideias são compatíveis com o BFF: ele cuida da credencial, e a separação interna limita o que o código hostil faz com a página aberta, justamente a linha que o BFF não alcança.

**Detectar ou impedir.** Nunan, em dissertação na Universidade Federal do Amazonas, treinou classificadores para reconhecer páginas com XSS a partir do endereço e do documento [@nunan2012]. Detecção é útil para avisar. Como única barreira ela é fraca, porque quem ataca pode testar variações até uma passar. Esta avaliação é da aula.

**O que a prova formal cobre.** Fett, Küsters e Schmitz modelaram o OAuth 2.0 em um modelo detalhado da web, acharam quatro ataques, propuseram correções e então provaram as propriedades de segurança [@fett2016]. É um dos resultados mais fortes da área. A prova é do protocolo, com as boas práticas seguidas. O código malicioso dentro de uma página honesta fica fora do que o protocolo pode garantir, e é ali que o BFF trabalha.

::: aberto A sessão presa ao aparelho muda a recomendação?
Se cookies e tokens deixarem de ser ao portador, parte da vantagem do BFF diminui. O documento do W3C ainda é um rascunho de trabalho, e ele próprio diz que é impróprio citá-lo como algo pronto [@dbsc]. **Pergunta aberta:** com sessões presas ao aparelho, quais ataques ainda separam o BFF da página que faz tudo? **Método possível:** repetir a tabela de quatro ataques da norma com a hipótese nova e procurar contraexemplos em um modelo formal da web. **Ameaça:** o modelo pode supor um hardware e um navegador melhores que os reais.
:::

## O que levar para a próxima revisão de segurança
- Abra as ferramentas do navegador e procure o token em respostas, armazenamento e endereços. Ele não deve estar em nenhum.
- O BFF tem segredo próprio junto ao servidor de autorização?
- Que outros sistemas moram no mesmo site?
- O destino de cada encaminhamento sai de uma tabela sua?
- Dois pedidos simultâneos com o acesso vencido renovam uma vez só?
- Precisamos de OAuth aqui, ou de uma sessão?
