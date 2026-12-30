# ideia
## Cifrar troca um segredo grande por um pequeno
O Arquivo Ipê tem milhões de páginas que precisam ficar em segredo. Depois de cifrar, tem uma chave de 32 bytes que precisa ficar em segredo. O problema encolheu muito e não acabou. Em 1979, Adi Shamir escreveu a frase que resume o assunto: para proteger dados podemos cifrá-los, e para proteger a chave da cifra precisamos de **outro** método, porque cifrar de novo muda o problema em vez de resolvê-lo [@shamir1979, p. 612].

É por isso que esta aula fala tão pouco de algoritmo. A matemática de cifrar está publicada, revisada e pronta em biblioteca. O que cada organização precisa inventar sozinha é o resto: onde a chave mora, quem a usa, quando muda, quem a recupera e quem tem poder de destruí-la.

::: definicao Envelope
Um par $(w, c)$ em que $c$ é o dado cifrado com uma **chave de dados** sorteada para ele, e $w$ é essa chave de dados cifrada com uma **chave de embrulho**, também chamada chave-mestra. Quem tem a chave de embrulho abre $w$, obtém a chave de dados e abre $c$. O par pode ser guardado em lugar comum. A chave de embrulho, não.
:::

O vocabulário muda de documento para documento, e vale ter a tabela à mão:

| Nesta aula | Em inglês, nas normas e na nuvem | O que faz |
|---|---|---|
| Chave de dados | *data-encryption key*, DEK | Cifra um arquivo, uma linha ou uma mensagem |
| Chave de embrulho, ou mestra | *key-wrapping key*, *key-encrypting key*, KEK | Cifra outras chaves [@barker2020, p. 41] |
| Serviço de chaves | *key management service*, KMS | Guarda as mestras, usa-as a pedido e registra |
| Cofre de chaves | *hardware security module*, HSM | Equipamento que usa a chave sem deixá-la sair |

## O segredo mora na chave, e não no método
Há uma tentação de esconder também o jeito de cifrar. Jerome Saltzer e Michael Schroeder já a recusavam em 1975, entre os oito princípios de proteção que publicaram. O mecanismo não deve depender de que os atacantes o ignorem, e sim da posse de chaves, que são mais fáceis de proteger. Quando método e chave estão separados, muita gente pode revisar o método sem pôr o segredo em risco [@saltzer1975].

A consequência administrativa é grande. Se o método é público, qualquer pessoa pode auditar o desenho do Arquivo, inclusive quem perdeu a licitação. O que não pode circular cabe em uma lista curta de valores, e cada um tem dono. Uma organização que responde "não podemos contar como ciframos" está dizendo, sem querer, que não sabe onde o segredo dela mora.

O mesmo princípio dá o critério para desconfiar de produto. "Algoritmo próprio, secreto, de nível militar" é uma frase com três defeitos. Prefira o nome de um padrão público e uma explicação de como a chave é guardada.

## A cifra em repouso protege contra quem leva o disco
"Os dados são cifrados em repouso" é uma frase que aparece em quase todo questionário de segurança. Ela é verdadeira e responde a uma pergunta estreita. Para saber do que ela protege, pergunte onde o dado volta a ficar legível.

```svg alt="Tabela de quatro lugares onde se cifra contra três ataques: disco e banco só param quem leva o disco; a aplicação também para quem entra no servidor do banco; só a cifra na ponta de quem lê para também quem tem a senha" legenda="Leia cada linha. As duas primeiras protegem do mesmo ataque. A terceira supõe que a chave não esteja no servidor invadido."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="160" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">leva</text><text x="160" y="43" font-size="15" text-anchor="middle" fill="#a9b7c6">o disco</text><text x="254" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">entra</text><text x="254" y="43" font-size="15" text-anchor="middle" fill="#a9b7c6">no servidor</text><text x="348" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">tem</text><text x="348" y="43" font-size="15" text-anchor="middle" fill="#a9b7c6">a senha</text><text x="12" y="86" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Disco</text><rect x="116" y="58" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="160" y="85" font-size="15" text-anchor="middle" fill="#34d399">não lê</text><rect x="210" y="58" width="88" height="44" rx="8" fill="#4a2529" stroke="#fb8b8b" stroke-width="2"/><text x="254" y="85" font-size="15" text-anchor="middle" fill="#fb8b8b">lê</text><rect x="304" y="58" width="88" height="44" rx="8" fill="#4a2529" stroke="#fb8b8b" stroke-width="2"/><text x="348" y="85" font-size="15" text-anchor="middle" fill="#fb8b8b">lê</text><text x="12" y="140" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Banco</text><rect x="116" y="112" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="160" y="139" font-size="15" text-anchor="middle" fill="#34d399">não lê</text><rect x="210" y="112" width="88" height="44" rx="8" fill="#4a2529" stroke="#fb8b8b" stroke-width="2"/><text x="254" y="139" font-size="15" text-anchor="middle" fill="#fb8b8b">lê</text><rect x="304" y="112" width="88" height="44" rx="8" fill="#4a2529" stroke="#fb8b8b" stroke-width="2"/><text x="348" y="139" font-size="15" text-anchor="middle" fill="#fb8b8b">lê</text><text x="12" y="194" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Aplicação</text><rect x="116" y="166" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="160" y="193" font-size="15" text-anchor="middle" fill="#34d399">não lê</text><rect x="210" y="166" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="254" y="193" font-size="15" text-anchor="middle" fill="#34d399">não lê</text><rect x="304" y="166" width="88" height="44" rx="8" fill="#4a2529" stroke="#fb8b8b" stroke-width="2"/><text x="348" y="193" font-size="15" text-anchor="middle" fill="#fb8b8b">lê</text><text x="12" y="248" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Só quem lê</text><rect x="116" y="220" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="160" y="247" font-size="15" text-anchor="middle" fill="#34d399">não lê</text><rect x="210" y="220" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="254" y="247" font-size="15" text-anchor="middle" fill="#34d399">não lê</text><rect x="304" y="220" width="88" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="348" y="247" font-size="15" text-anchor="middle" fill="#34d399">não lê</text><text x="200" y="296" font-size="15" text-anchor="middle" fill="#a9b7c6">onde se cifra, e quem ainda lê</text></svg>
```

Quando a cifra está no disco, o sistema operacional abre tudo ao ligar. Quem rouba o disco desligado não lê nada. Quem entra no servidor em funcionamento lê o mesmo que o servidor lê. Com a cifra no banco de dados acontece algo parecido: o banco decifra para quem consulta. Subir a cifra para a aplicação muda o quadro, desde que a chave **não** esteja no servidor invadido. E nenhuma das três primeiras linhas para quem entrou com a senha de uma pessoa autorizada, porque para essa pessoa o sistema decifra de propósito.

A última linha, em que só quem lê tem a chave, protege do próprio provedor e cobra caro. A busca por palavra deixa de funcionar no servidor, a recuperação de senha vira perda de dado, e ninguém consegue ajudar quem esqueceu.

Repare que as três primeiras linhas são todas "cifradas em repouso". Uma resposta útil ao questionário diz **em que camada**, **quem consegue decifrar** e **contra qual ataque**. O disco cifrado também tem um segundo mérito, que os questionários esquecem: ele torna o descarte possível, e isso é assunto da próxima seção.

## Duas perdas opostas puxam a chave para lados contrários
Uma chave pode dar errado de dois jeitos. Alguém que não devia **fica com ela**, e o segredo acabou. Ou ninguém mais a tem, e o dado acabou. O remédio de uma é o veneno da outra. Mais cópias protegem da perda e aumentam a chance de roubo. Uma cópia só reduz o roubo e deixa tudo por um fio.

Shamir descreve os dois extremos quase com essas palavras: a chave em um lugar só, bem guardada, some com um acidente; várias cópias em vários lugares multiplicam as brechas [@shamir1979, p. 612]. O esquema dele, que esta aula prova mais adiante, é uma saída para o impasse.

Existe uma terceira situação, em que perder a chave é o **objetivo**. Em 1996, Dan Boneh e Richard Lipton propuseram usar a cifra para que um sistema *esqueça*. O problema deles era apagar um arquivo que já estava em várias fitas de segurança, sem reescrever as fitas. A ideia é gravar tudo cifrado e, na hora de esquecer, destruir a chave. O dado continua na fita e não diz mais nada a ninguém [@boneh1996].

As duas leituras da mesma propriedade andam juntas no Arquivo Ipê. Para a planta do teatro, perder a chave é o pior desastre. Para a ficha de uma pessoa que pediu eliminação, é o jeito de cumprir o pedido também nas cópias. Um sistema de chaves precisa saber qual é qual **antes** do dia difícil.

## O que fica com as aulas vizinhas
Trocar o valor por uma ficha, mascarar ou anonimizar é de [aula:protecao], que vem depois. Guardar senha de pessoa pede outra família de funções, em [aula:senha]. O segredo que foi parar no repositório está em [aula:segredovazado], e os serviços de um provedor, em [aula:awsseg]. A decisão sobre quem pode pedir para abrir é de [aula:zerotrust]. O que o regulador brasileiro cobra de bancos está em [aula:cmn5274].

Uma confusão de nome merece aviso. O **quórum** desta aula é um número mínimo de pessoas para recuperar uma chave. O de [aula:quorum] é um número mínimo de cópias de um dado que precisam responder. A aritmética se parece, e o problema é outro.

# imagine
## O condomínio acerta na troca e esconde três coisas
**Onde acerta.** Duzentos armários, duzentas chaves, um cofre. Trocar o segredo do cofre é rápido porque o segredo não toca nos armários. É a economia do envelope: o que muda com frequência é pequeno, e o que é grande não muda.

**Onde engana: a chave de metal não se copia por engano.** Uma chave digital se copia ao ser lida. Está na memória do programa, no registro que alguém ligou para investigar um defeito, na cópia de segurança do servidor. Quando a síndica pega a chave 12 para abrir o armário 12, no mundo digital a chave 12 passa a existir também na mão dela, e pode continuar lá.

**O que esconde: quem guarda o segredo do cofre.** Se é só a síndica, ela tirar férias tranca o prédio. Se são todos os porteiros, o segredo já não é um. A história para na porta do cofre, e é ali que o trabalho começa.

**O que esconde: a chave que ninguém devolveu.** Uma moradora saiu em maio e levou uma cópia da chave do armário 40. Trocar o segredo do cofre em junho dá sensação de limpeza. O armário 40 continua abrindo com a cópia dela. Só trocar a **fechadura** do 40 resolve, e isso obriga a esvaziar o armário e guardar tudo de novo. Esse é o nome correto de recifrar: mudar a fechadura.

# preveja
## Cinco previsões que costumam falhar
**"Se eu trocar a chave, o que vazou deixa de valer."** Quem prevê isso está pensando em senha. Trocar a senha fecha a porta porque a porta consulta a senha atual. O texto cifrado não consulta ninguém. Ele foi fechado com uma chave e abre com ela para sempre, em qualquer computador. A troca só protege o que for cifrado **depois**, ou o que for recifrado.

**"O risco é alguém quebrar a cifra."** David Lazar e colegas leram 269 falhas de criptografia publicadas entre 2011 e 2014. Só 17% estavam nas bibliotecas de criptografia. As outras 83% estavam em programas que usavam mal uma biblioteca boa [@lazar2014, p. 1-2]. Trinta e duas eram dado guardado sem cifra nenhuma, e vinte e seis eram chave escrita dentro do programa [@lazar2014, p. 2]. O invasor não abre o cofre. Ele encontra a chave no tapete.

**"Biblioteca simples de usar resolve."** Yasemin Acar e colegas deram tarefas de criptografia a 256 pessoas que programam em Python, com cinco bibliotecas diferentes. As de interface enxuta reduziram escolhas ruins. Mesmo assim, documentação fraca, falta de exemplo e falta de recursos em volta, **como um jeito seguro de guardar a chave**, fizeram as pessoas tropeçar em função e em segurança [@acar2017]. A última lacuna é exatamente o assunto desta aula.

**"Apaguei o arquivo, então ele sumiu."** Joel Reardon, David Basin e Srdjan Capkun revisaram o tema e começam pelo contrário: no mundo digital, dado **não** é apagado de verdade por padrão, e cada camada, do programa ao controlador do disco, apaga de um jeito diferente [@reardon2013]. Discos de memória flash guardam cópias em áreas que o próprio computador não alcança [@chandramouli2025, p. 9]. É um dos motivos para cifrar desde o primeiro dia.

**"O computador quântico vai quebrar tudo."** Vai atingir uma parte com muito mais força. A família que troca chaves e assina, RSA e curvas elípticas, cai por inteiro diante de uma máquina grande o bastante. A família que cifra arquivos, como o AES, é bem menos vulnerável, e o NIST não espera precisar trocá-la [@moody2026, p. 3-5]. Os arquivos do Ipê, cifrados com chave simétrica, estão do lado calmo. O caminho por onde as chaves deles viajam talvez não esteja.

## Uma previsão sobre pessoas
Pergunte em uma reunião: "se a mestra sumir hoje à noite, quem consegue recuperar, e em quanto tempo?". A previsão da equipe costuma ser "o serviço cuida disso". É uma resposta sobre a **durabilidade** do serviço. Ela não cobre a pessoa que agenda a exclusão da chave errada, a conta encerrada por falta de pagamento nem o funcionário que saiu brigado e ainda tem permissão.

A documentação de um dos grandes provedores é clara sobre isso. A exclusão de uma chave é irreversível. A espera mínima é de 7 dias e a padrão é de 30. E o serviço **não sabe dizer** quantos textos cifrados dependem daquela chave [@awsdel2026]. Quem sabe é você, ou ninguém.

# rodar
Os programas desta parte usam a mesma biblioteca da aula. Todas as chaves são sorteadas na sua máquina, vivem na memória e somem quando o programa termina; nenhuma aparece na tela. Se um dia você precisar guardar uma chave de teste em arquivo, o nome desse arquivo entra no `.gitignore` **antes** de ele existir. São experimentos para entender, e não peças para levar à produção.

## Um envelope trocado abre sem reclamar
A cifra autenticada detecta alteração. Se alguém muda um byte da planta de 1950, a abertura falha. E se alguém não altera nada, e só põe o envelope **inteiro** da planta de 1987 no lugar do de 1950?

```python rodar
import os
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def fechar(chave, claro, contexto):
    vez = os.urandom(12)
    return vez + AESGCM(chave).encrypt(vez, claro, contexto)


def abrir(chave, pacote, contexto):
    return AESGCM(chave).decrypt(pacote[:12], pacote[12:], contexto)


def envelope(mestra, nome, texto, amarrar):
    dados = AESGCM.generate_key(256)
    contexto = nome.encode() if amarrar else None
    return (
        fechar(mestra, dados, contexto),
        fechar(dados, texto.encode(), contexto),
    )


def ler(mestra, nome, pacote, amarrar):
    contexto = nome.encode() if amarrar else None
    dados = abrir(mestra, pacote[0], contexto)
    return abrir(dados, pacote[1], contexto).decode()


def ensaio(amarrar):
    mestra = AESGCM.generate_key(256)
    estante = {
        "planta-1950": envelope(mestra, "planta-1950", "teatro, 3 andares", amarrar),
        "planta-1987": envelope(mestra, "planta-1987", "teatro, 5 andares", amarrar),
    }
    estante["planta-1950"] = estante["planta-1987"]
    try:
        return ler(mestra, "planta-1950", estante["planta-1950"], amarrar)
    except InvalidTag:
        return "recusado"


print("Sem contexto, planta-1950 diz:", ensaio(False))
print("Com contexto, planta-1950 diz:", ensaio(True))
```

Na primeira linha, o Arquivo entrega a planta errada com toda a confiança: a cifra está intacta, a mestra é a certa, e o conteúdo é de outro documento. Nada foi quebrado. A pergunta "este pacote foi alterado?" teve resposta correta, e a pergunta "este pacote é o **deste** documento?" nunca foi feita.

A segunda linha faz a pergunta. O nome do documento entra como **dado associado**: não é cifrado, não é segredo, e participa da verificação. Abrir com outro nome falha. Serviços de chaves oferecem isso com o nome de *contexto*. O que pôr nele: o identificador do registro, a versão do formato e o nome do sistema. O que não pôr: dado pessoal, porque o contexto costuma aparecer no registro de uso.

O `Fernet` da primeira passada não tem esse campo. Para a maioria dos usos iniciais ele continua uma boa escolha, porque deixa menos coisa para errar. Quando a troca entre registros importa, ele obriga a conferir o vínculo por fora, por exemplo gravando o identificador dentro do conteúdo cifrado e comparando depois de abrir.

## Quantas vezes uma chave pode ser usada
Cada vez que o programa acima cifra, sorteia 12 bytes, o **número de uso único**. Se duas cifras com a mesma chave sorteiam o mesmo número, o modo GCM perde a garantia: o NIST trata evitar essa repetição como quase tão importante quanto manter a chave em segredo [@dworkin2007, p. 18]. O sorteio nunca se repete?

::: teorema O limite do aniversário
Sorteando $q$ números ao acaso entre $2^{96}$, a chance de haver alguma repetição é no máximo $\dfrac{q(q-1)}{2 \cdot 2^{96}}$.
:::

::: demonstracao
Há $q(q-1)/2$ pares de sorteios. Em cada par, fixado o primeiro número, o segundo coincide com ele com chance $1/2^{96}$. A chance de acontecer **algum** dos eventos de uma lista é no máximo a soma das chances de cada um. Somando sobre os pares, chega-se ao limite. $\blacksquare$
:::

```python rodar
from fractions import Fraction
from math import log2

for expoente in (20, 32, 40, 48):
    q = 2**expoente
    limite = Fraction(q * (q - 1), 2 * 2**96)
    print(f"2^{expoente} mensagens: chance de repetir até 2^{log2(limite):.0f}")
```

Com $2^{32}$ mensagens, pouco mais de 4 bilhões, a chance fica perto de uma em 8,6 bilhões. É esse o teto que a norma fixa para números sorteados: a mesma chave não cifra mais que $2^{32}$ vezes, somando todas as máquinas que a usam [@dworkin2007, p. 21]. Com $2^{48}$, o limite chega a um meio.

O envelope resolve isso sem que ninguém precise contar. Cada arquivo tem a própria chave de dados, usada uma ou poucas vezes. A mestra cifra só chaves, e o total de chaves embrulhadas cresce devagar. A documentação de um grande provedor diz isso com franqueza: chaves de embrulho são usadas tão pouco que quase nunca chegam perto do esgotamento, e o motivo comum para trocá-las é regra de negócio, contrato ou lei [@awsrot2026].

Guarde a consequência, porque ela contraria o que se ouve. A troca anual da mestra **não** acontece porque a cifra se gasta em um ano. Os motivos de verdade estão na próxima parte.

## Esquecer de propósito, e o que atrapalha
Uma pessoa pede que a ficha dela seja eliminada. A ficha está no banco e em sessenta cópias de segurança. O Arquivo destrói a chave.

```python rodar
from cryptography.fernet import Fernet, InvalidToken


def abre(chaves, embrulho, cifrado):
    for chave in chaves:
        try:
            dados = Fernet(chave).decrypt(embrulho)
            return Fernet(dados).decrypt(cifrado) is not None
        except InvalidToken:
            continue
    return False


def ensaio():
    mestra, dados = Fernet.generate_key(), Fernet.generate_key()
    cifrado = Fernet(dados).encrypt(b"ficha de uma pessoa")
    embrulho = Fernet(mestra).encrypt(dados)
    cofre, copia_do_cofre = [mestra], [mestra]
    antes = abre(cofre, embrulho, cifrado)
    cofre.clear()
    depois = abre(cofre, embrulho, cifrado)
    com_copia = abre(copia_do_cofre, embrulho, cifrado)
    return antes, depois, com_copia


antes, depois, com_copia = ensaio()
print("Antes de apagar a mestra, abre?", antes)
print("Depois de apagar no cofre, abre?", depois)
print("Com a cópia de segurança do cofre, abre?", com_copia)
```

A terceira linha é a mais importante da aula. O cofre foi esvaziado, e a **cópia de segurança do cofre** ainda abre tudo. Apagar a chave só apaga o dado se todas as cópias da chave forem junto.

::: teorema Sem chave, quem está dentro vira quem está fora
Suponha que todas as cópias da chave de dados e das chaves que a embrulham tenham sido destruídas, junto com qualquer cópia do conteúdo em claro. Então tudo o que o Arquivo consegue descobrir sobre o conteúdo também seria descoberto por uma pessoa de fora que recebesse os textos cifrados e nunca tivesse tido a chave.
:::

::: demonstracao
Depois da destruição, o Arquivo tem os textos cifrados, o embrulho e informação que não depende da chave, como datas e tamanhos. É a mesma coleção que a pessoa de fora recebe. Um método que o Arquivo use para extrair algo do conteúdo é um procedimento sobre essa coleção, e a pessoa de fora pode executar o mesmo procedimento, com o mesmo resultado. Logo, se o Arquivo ainda conseguisse ler, a cifra não protegeria de ninguém. $\blacksquare$
:::

O teorema mostra ao mesmo tempo a força e o limite da técnica. A força: a segurança do esquecimento é igual à da cifra, nem mais nem menos. O limite: o tamanho e a data continuam visíveis, e a promessa vale enquanto a cifra valer. O NIST aceita esse método, com o nome de *cryptographic erase*, e lista condições que se leem como a prova acima do avesso [@chandramouli2025, p. 11-14]:

- o dado sensível nunca foi gravado em claro naquele meio;
- **todas** as cópias da chave alvo podem ser destruídas;
- chave que foi copiada para fora ou entregue em custódia só serve se a organização sabe, com muita confiança, onde essas cópias foram parar;
- dado que precisa ficar secreto por décadas pode pedir outra técnica, porque o texto cifrado continua lá à espera de um avanço futuro.

Para o Arquivo, isso vira desenho. Se dez mil fichas dividirem uma chave de dados, só dá para esquecer as dez mil. Para esquecer **uma** pessoa, ela precisa de uma chave de dados própria. É necessário, e ainda não é suficiente, como mostra a seção seguinte.

Há um segundo detalhe no programa. `cofre.clear()` tira a chave da lista e não garante que os bytes sumam da memória do computador. O Python não promete isso, e o `del antiga` da primeira passada também não. Um serviço ou um cofre de chaves existe, em parte, para que essa promessa seja feita por quem pode cumpri-la.

## O embrulho também foi copiado
Imagine que cada pessoa tem a própria chave de dados, embrulhada pela mestra, e que os embrulhos ficam no banco. Chega um pedido, e o Arquivo apaga o embrulho daquela pessoa. Parece resolvido. As sessenta cópias de segurança, porém, têm o embrulho e a ficha, e a mestra continua viva. Restaurar uma cópia traz a pessoa de volta.

Há três saídas:

1. **Guardar as chaves de dados fora das cópias longas**, em um lugar com retenção curta. É a mais usada pela clareza. O preço é que perder esse lugar perde tudo.
2. **Trocar a mestra a cada esquecimento**: criar outra, reembrulhar todas as pessoas menos uma e destruir a antiga. Com 640 mil pessoas e 140 bytes por embrulho, são cerca de 90 megabytes reescritos para esquecer alguém. Dá para fazer uma vez por mês, juntando pedidos.
3. **Organizar as chaves em árvore.** A raiz fica no cofre. Cada chave embrulha as duas de baixo, e as folhas são as pessoas.

A terceira parece rebuscada e é barata. O programa planta uma árvore para oito pessoas, guarda uma cópia antiga de **todos** os embrulhos, esquece a pessoa 5 e tenta abrir cada uma usando a raiz nova com os embrulhos atuais e os antigos misturados.

```python rodar
from cryptography.fernet import Fernet, InvalidToken

FOLHAS = 8


def plantar():
    chaves = {no: Fernet.generate_key() for no in range(1, 2 * FOLHAS)}
    embrulhos = {no: Fernet(chaves[no // 2]).encrypt(chaves[no]) for no in range(2, 2 * FOLHAS)}
    return chaves, embrulhos


def descer(raiz, copias, pessoa):
    caminho, no = [], FOLHAS + pessoa
    while no > 1:
        caminho.append(no)
        no //= 2
    abertas = [raiz]
    for no in reversed(caminho):
        achadas = []
        for chave in abertas:
            for embrulhos in copias:
                try:
                    achadas.append(Fernet(chave).decrypt(embrulhos[no]))
                except (InvalidToken, KeyError):
                    pass
        abertas = achadas
    return len(abertas) > 0


def esquecer(chaves, embrulhos, pessoa):
    feitos, no = 0, FOLHAS + pessoa
    del chaves[no], embrulhos[no]
    while no > 1:
        no //= 2
        chaves[no] = Fernet.generate_key()
        for filho in (2 * no, 2 * no + 1):
            if filho in chaves:
                embrulhos[filho] = Fernet(chaves[no]).encrypt(chaves[filho])
                feitos += 1
    return feitos


def ensaio():
    chaves, embrulhos = plantar()
    copia_antiga = dict(embrulhos)
    feitos = esquecer(chaves, embrulhos, 5)
    copias = [embrulhos, copia_antiga]
    abrem = [p for p in range(FOLHAS) if descer(chaves[1], copias, p)]
    return feitos, abrem


feitos, abrem = ensaio()
print("Embrulhos refeitos:", feitos)
print("Pessoas que ainda abrem:", abrem)
```

Cinco embrulhos refeitos, e só a pessoa 5 sumiu, apesar da cópia antiga.

::: teorema Esquecer uma folha
Em uma árvore binária completa de altura $h$, com $2^h$ pessoas, esquecer uma pessoa pede $2h - 1$ embrulhos novos e a destruição das chaves velhas do caminho, inclusive a raiz. Depois disso, quem tem a raiz nova, os embrulhos novos e todos os antigos não chega à chave daquela pessoa.
:::

::: demonstracao
**Contagem.** Do pai da folha até a raiz há $h$ chaves, e todas são sorteadas de novo. O pai da folha tem agora um só filho para embrulhar, o irmão dela. Cada uma das outras $h-1$ embrulha dois: o filho novo que está no caminho e o irmão dele, que não mudou. Total: $1 + 2(h-1) = 2h - 1$.

**Alcance.** A chave da folha só aparece dentro de um embrulho antigo, feito com a chave velha do pai. Essa chave velha só aparece dentro de um embrulho feito com a velha do avô, e assim por diante até a raiz velha, que foi destruída e nunca foi embrulhada. As chaves que a raiz nova alcança são as novas do caminho e as dos ramos vizinhos. As novas foram sorteadas agora e não fecharam nenhum embrulho antigo. As dos ramos vizinhos só embrulham chaves dos próprios ramos, e a folha não está neles. Logo, nenhum embrulho que contém a chave da folha pode ser aberto, enquanto a cifra resistir. $\blacksquare$
:::

Com um milhão de pessoas, a altura é 20 e são 39 embrulhos por pedido, em vez de um milhão. A ideia de organizar chaves para esquecer é antiga: Giovanni Di Crescenzo e colegas trataram do tema em 1999 [@dicrescenzo1999], obra que localizamos só pela ficha. A prova e o programa são desta aula.

O ganho traz um risco proporcional. Agora existe uma raiz que muda muitas vezes, e uma falha no meio da troca pode deixar um ramo inteiro sem caminho. Escreva os embrulhos novos, prove que as outras pessoas abrem e só então destrua a raiz velha. É a ordem da primeira passada, repetida a cada pedido.

## Cinco partes, três abrem
A mestra das mestras do Ipê precisa sobreviver a férias, demissão, incêndio e briga. A ideia de Shamir divide a chave em cinco partes de modo que três quaisquer a recuperem.

```python rodar
import secrets
from itertools import combinations

P = 2**521 - 1


def repartir(segredo, k, n):
    c = [segredo] + [secrets.randbelow(P) for _ in range(k - 1)]
    return [(x, sum(a * pow(x, i, P) for i, a in enumerate(c)) % P) for x in range(1, n + 1)]


def juntar(partes):
    total = 0
    for x, y in partes:
        peso = 1
        for outro, _ in partes:
            if outro != x:
                peso = peso * outro * pow(outro - x, -1, P) % P
        total = (total + y * peso) % P
    return total


def ensaio():
    chave = secrets.randbits(256)
    partes = repartir(chave, 3, 5)
    trios = [juntar(t) == chave for t in combinations(partes, 3)]
    pares = [juntar(d) == chave for d in combinations(partes, 2)]
    return sum(trios), len(trios), sum(pares), len(pares)


a, b, c, d = ensaio()
print(f"Trios que recuperam a chave: {a} de {b}")
print(f"Pares que recuperam a chave: {c} de {d}")
```

Os dez trios possíveis recuperam a chave. Os dez pares falham. O programa mostra que falham em recuperar, o que é menos do que se quer: será que um par não **ajuda** um pouco, por exemplo descartando metade das chaves possíveis? Em um exemplo minúsculo dá para olhar todas as possibilidades. O próximo programa usa números de 0 a 10, fixa duas partes e testa cada curva possível.

```python rodar
from collections import Counter

P = 11


def compativeis(duas_partes):
    (x1, y1), (x2, y2) = duas_partes
    conta = Counter()
    for a in range(P):
        for b in range(P):
            for c in range(P):
                if (a + b * x1 + c * x1 * x1) % P == y1 and (a + b * x2 + c * x2 * x2) % P == y2:
                    conta[a] += 1
    return conta


conta = compativeis([(1, 7), (2, 3)])
print("Segredos ainda possíveis:", len(conta), "de", P)
print("Curvas para cada segredo:", set(conta.values()))
```

Com duas partes na mão, os onze segredos continuam possíveis, e cada um com exatamente uma curva. O par não eliminou nada, nem mudou as chances. A próxima parte prova que é sempre assim.

Este código serve para aprender. Uma implementação de verdade cuida de coisas que ele ignora: verificar se uma parte foi adulterada, não deixar rastro na memória, sortear dentro de um equipamento confiável. Em produção, use a função de recuperação que o seu cofre de chaves já traz.

## Um embrulho para o computador que ainda não existe
Quando a chave de dados precisa viajar até outra organização, ela costuma ser embrulhada com uma chave pública. É a parte que um computador quântico grande quebraria. A biblioteca instalada já traz o ML-KEM, o mecanismo padronizado pelo NIST em 2024 para esse papel. O programa junta o mecanismo novo com um clássico, de modo que os dois precisem cair para o embrulho abrir.

```python rodar
import secrets
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import (
    mlkem,
    x25519,
)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.keywrap import (
    aes_key_unwrap,
    aes_key_wrap,
)


def misturar(novo, classico, contexto):
    return HKDF(hashes.SHA256(), 32, None, contexto).derive(novo + classico)


def ensaio():
    dados = secrets.token_bytes(32)
    casa_n = mlkem.MLKEM768PrivateKey.generate()
    casa_c = x25519.X25519PrivateKey.generate()
    efemera = x25519.X25519PrivateKey.generate()
    segredo_n, capsula = casa_n.public_key().encapsulate()
    segredo_c = efemera.exchange(casa_c.public_key())
    aviso = efemera.public_key().public_bytes_raw()
    contexto = b"arquivo-ipe" + capsula + aviso
    chave = misturar(segredo_n, segredo_c, contexto)
    embrulho = aes_key_wrap(chave, dados)
    volta = misturar(
        casa_n.decapsulate(capsula),
        casa_c.exchange(efemera.public_key()),
        contexto,
    )
    abriu = aes_key_unwrap(volta, embrulho) == dados
    return len(embrulho), len(aviso), len(capsula), abriu


embrulho, aviso, capsula, abriu = ensaio()
print("Chave embrulhada:", embrulho, "bytes")
print("Parte clássica:", aviso, "bytes")
print("Parte pós-quântica:", capsula, "bytes")
print("Abriu com as duas partes?", abriu)
```

A chave embrulhada tem 40 bytes nos dois mundos. O que cresceu foi a parte que transporta o segredo: de 32 para 1.088 bytes, o tamanho que a norma fixa para o ML-KEM-768 [@nist2024, p. 39]. Trinta e quatro vezes mais, por mensagem. Para um arquivo de plantas, não se nota. Para um sensor que manda vinte bytes por minuto, muda o projeto.

Juntar dois mecanismos tem nome, **híbrido**, e regras. O NIST aceita a combinação de um mecanismo aprovado com outro, desde que os dois segredos passem por uma função que os misture, e descreve combinadores aprovados [@moody2026, p. 11; @alagic2025, p. 26-27]. Também avisa do preço: mais código, mais chance de erro, e uma segunda migração quando a parte clássica sair [@moody2026, p. 10]. O contexto do programa, com o nome do sistema e as duas mensagens, amarra o segredo à conversa, pelo mesmo motivo do primeiro exemplo.

# linhas
## Linha 1: o que vem dentro do Fernet
A importação traz uma receita pronta. O `Fernet` cifra com AES em modo CBC e chave de 128 bits, e autentica com HMAC e SHA-256. O número inicial é sorteado por um gerador apropriado, e a chave de 32 bytes se divide entre as duas funções [@pyca2026].

Quem lê "128 bits" em 2026 pergunta se é pouco, por causa do computador quântico. O NIST responde pelo lado prático: primitivas simétricas com pelo menos 128 bits de segurança clássica atendem à categoria 1 da escala pós-quântica, e a transição não exige abandoná-las [@moody2026, p. 18]. Escolher 256 bits para um acervo que vai durar cinquenta anos é uma margem barata. Trocar às pressas um sistema de 128 bits por causa disso é gastar a atenção no lugar errado.

## "Seguro" tem definição, e ela obriga a sortear
Dizer que uma cifra é segura parece opinião. A teoria transformou a frase em um jogo. Alguém escolhe duas mensagens do mesmo tamanho. A cifra fecha **uma** delas, sorteada em segredo, e devolve o resultado. Antes e depois, essa pessoa pode pedir que outras mensagens à escolha dela sejam cifradas com a mesma chave. Ela ganha se adivinhar qual das duas foi fechada.

::: definicao Indistinguível sob mensagem escolhida
Uma cifra resiste a esse jogo se nenhum procedimento de custo realista acerta com chance notavelmente maior que $1/2$. É o mínimo que se espera de uma cifra moderna. As normas pedem mais: também não se deve conseguir fabricar um texto cifrado que a abertura aceite.
:::

::: teorema Cifrar sempre igual perde o jogo
Se a mesma chave e a mesma mensagem produzem sempre o mesmo texto cifrado, existe um procedimento que ganha o jogo com chance 1.
:::

::: demonstracao
Escolha mensagens $m_0 \ne m_1$. Peça antes a cifra de $m_0$ e guarde o resultado $c_0$. Entregue o par e receba $c$. Se $c = c_0$, responda "a primeira"; senão, responda "a segunda". Como a cifra é sempre igual, $c = c_0$ quando $m_0$ foi fechada. E $c \ne c_0$ quando foi $m_1$, porque duas mensagens diferentes não podem ter a mesma cifra, ou não haveria como abrir. A resposta está sempre certa. $\blacksquare$
:::

O jogo parece de salão até você cifrar uma coluna do banco.

```python rodar
import os
from cryptography.hazmat.primitives.ciphers.aead import (
    AESGCM,
    AESSIV,
)


def ensaio():
    bairros = [b"Ipe", b"Lapa", b"Ipe", b"Ipe", b"Lapa"]
    fixa = AESSIV(AESSIV.generate_key(512))
    sorteada = AESGCM(AESGCM.generate_key(256))
    a = {fixa.encrypt(x, None) for x in bairros}
    b = {sorteada.encrypt(os.urandom(12), x, None) for x in bairros}
    return len(a), len(b)


sem_sorteio, com_sorteio = ensaio()
print("Cinco fichas, dois bairros.")
print("Sem sorteio:", sem_sorteio, "cifras diferentes")
print("Com sorteio:", com_sorteio, "cifras diferentes")
```

Sem sorteio, as fichas do mesmo bairro ficam com a mesma cifra. Quem copia o banco não lê "Ipê", e vê que três pessoas moram no mesmo lugar. Cruzando com a população de cada bairro, dá nome às cifras. Com uma coluna de diagnóstico, o estrago é pior.

A cifra sem sorteio existe por um motivo legítimo: permite procurar um valor igual sem abrir a coluna. É uma troca, e precisa ser escrita como troca: "ganhamos a busca por igualdade e revelamos quem é igual a quem". Aceite em coluna de valores quase todos diferentes, como um número de protocolo. Recuse em coluna de poucos valores. A escolha entre essa técnica e outras está em [aula:protecao].

## Linhas 4 e 5: por que uma chave por arquivo
A chave de dados nasce na linha 4 e morre no fim da função. Três ganhos vêm daí, e dois já apareceram: o limite de usos deixa de preocupar, e o esquecimento ganha granularidade fina. O terceiro é o **raio do estrago**: uma chave vazada abre um arquivo.

A linha 5 usa a mestra para cifrar a chave. Existe algoritmo feito só para isso. O *AES Key Wrap* foi desenhado para embrulhar chaves com verificação de integridade e sem número sorteado [@schaad2002]; é ele que produz os 40 bytes do último programa, 32 da chave e 8 de verificação. O `Fernet` faz o mesmo papel com 140 bytes, e a diferença só pesa quando há bilhões de embrulhos.

Em produção, a linha 5 não acontece no seu programa. Ele manda a chave de dados ao serviço, ou pede ao serviço que a crie, e recebe o embrulho. A mestra nunca passa pela memória da aplicação. É essa a diferença entre o exemplo e o desenho escolhido pelo Arquivo.

## Linha 13: três coisas diferentes se chamam rotação
O método `rotate` abre com a chave que servir e fecha com a primeira da lista. É uma de três operações que as pessoas chamam pelo mesmo nome.

```svg alt="Três trocas comparadas: nova versão da mestra não reescreve nada, reembrulhar reescreve a chave embrulhada, recifrar reescreve chave e arquivo" legenda="As três são chamadas de rotação. Veja o que fica amarelo em cada uma. Os tamanhos são os do exemplo desta aula, com um arquivo de 1 milhão de bytes."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="10" y="10" width="380" height="86" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="24" y="35" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Nova versão da mestra</text><text x="376" y="35" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">0 bytes</text><text x="24" y="82" font-size="15" text-anchor="start" fill="#a9b7c6">quase nada muda</text><rect x="176" y="44" width="66" height="22" rx="5" fill="#2a3139" stroke="#6b7a8c" stroke-width="1.5"/><text x="209" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">chave</text><rect x="252" y="44" width="120" height="22" rx="5" fill="#2a3139" stroke="#6b7a8c" stroke-width="1.5"/><text x="312" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">arquivo</text><rect x="10" y="106" width="380" height="86" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="24" y="131" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Reembrulhar</text><text x="376" y="131" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">140 bytes</text><text x="24" y="178" font-size="15" text-anchor="start" fill="#a9b7c6">corta o uso da mestra velha</text><rect x="176" y="140" width="66" height="22" rx="5" fill="#facc15" stroke="#facc15" stroke-width="1.5"/><text x="209" y="156" font-size="15" text-anchor="middle" fill="#0f1419">chave</text><rect x="252" y="140" width="120" height="22" rx="5" fill="#2a3139" stroke="#6b7a8c" stroke-width="1.5"/><text x="312" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">arquivo</text><rect x="10" y="202" width="380" height="86" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="24" y="227" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Recifrar</text><text x="376" y="227" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">1,3 milhão de bytes</text><text x="24" y="274" font-size="15" text-anchor="start" fill="#a9b7c6">corta a chave de dados velha</text><rect x="176" y="236" width="66" height="22" rx="5" fill="#facc15" stroke="#facc15" stroke-width="1.5"/><text x="209" y="252" font-size="15" text-anchor="middle" fill="#0f1419">chave</text><rect x="252" y="236" width="120" height="22" rx="5" fill="#facc15" stroke="#facc15" stroke-width="1.5"/><text x="312" y="252" font-size="15" text-anchor="middle" fill="#0f1419">arquivo</text><text x="200" y="316" font-size="15" text-anchor="middle" fill="#facc15">amarelo: o que é reescrito, por arquivo</text></svg>
```

| Operação | Depois dela, quem guardou a mestra velha | Depois dela, quem guardou a chave de dados | Quando usar |
|---|---|---|---|
| Nova versão da mestra | Abre tudo o que já existia | Abre o arquivo | Limitar o que cada versão alcança daqui em diante |
| Reembrulhar | Abre só os embrulhos antigos que tenha copiado | Abre o arquivo | Aposentar uma mestra, trocar de serviço |
| Recifrar | Abre só as cópias antigas | Abre só as cópias antigas | Chave de dados exposta, algoritmo aposentado |

O botão de rotação automática dos serviços costuma fazer a **primeira**. A documentação que lemos diz que o serviço guarda todas as versões anteriores do material e escolhe a certa na hora de abrir [@awsrot2026]. É útil e não corta o acesso de ninguém ao passado. Se um auditor pergunta "vocês rotacionam?", a resposta completa diz qual das três.

::: teorema Reembrulhar não alcança quem já abriu
Seja $k$ a chave de dados de um arquivo $c$. Se alguém guardou $k$, então, depois de qualquer número de reembrulhos que não alterem $c$, essa pessoa continua abrindo $c$.
:::

::: demonstracao
Abrir $c$ depende de $k$ e de $c$, e de mais nada. Reembrulhar troca $w$ por outro $w'$ que contém o mesmo $k$. Nem $k$ nem $c$ mudaram, logo o resultado da abertura é o mesmo. $\blacksquare$
:::

A prova é de uma linha, e a confusão custa caro. A pesquisa criou uma família de esquemas para o meio do caminho, a **cifra atualizável**: a cliente manda um símbolo pequeno, e o servidor converte os textos cifrados da chave velha para a nova sem conseguir lê-los. A ideia é de 2013. Desde então, vários grupos propuseram definições diferentes do que "seguro" significa ali, e um trabalho de 2022 ainda encontrou uma relação entre elas que se acreditava válida e não era [@levy2022, p. 1-2]. É área ativa. Para o Arquivo Ipê, recifrar aos poucos, em segundo plano, continua a resposta sensata.

## Cada leitura agora depende de mais um serviço
O Arquivo escreveu na decisão que passa a depender do serviço de chaves. Dá para pôr número, com valores inventados. São 200 leituras por segundo, e cada uma pede ao serviço que abra um embrulho.

**Disponibilidade.** Se a aplicação fica no ar 99,9% do tempo e o serviço de chaves 99,95%, e os dois falham de modo independente, a leitura funciona em $0{,}999 \times 0{,}9995$, ou 99,85%. São cerca de 65 minutos parados por mês, contra 43 da aplicação sozinha.

**Chamadas.** São 200 por segundo, ou 518 milhões em trinta dias. Guardar a chave de dados aberta na memória por cinco minutos reduz muito esse número quando os mesmos documentos são lidos várias vezes, e quase nada quando cada leitura é de um documento diferente.

**Exposição.** Guardar tem um preço que o painel de custo não mostra. Com leituras a uma taxa $\lambda$ de documentos distintos e prazo $T$ na memória, a quantidade média de chaves abertas é $\lambda T$. É uma lei conhecida das filas, a de [aula:little]. Com 40 documentos distintos por segundo e cinco minutos, são 12 mil chaves expostas a quem invadir a aplicação naquele instante. Com trinta segundos, são 1.200.

O prazo da memória é, então, um botão com três efeitos. Quem o ajusta pela conta do provedor está decidindo também quantos documentos vazam em um dia ruim. Ponha as duas pessoas na mesma conversa.

## De quanto em quanto tempo, e por quê
O NIST lista seis motivos para limitar o tempo de uma chave. Quase todos têm a mesma forma: diminuir o que se perde **se** algo der errado, seja uma quebra da cifra, um vazamento ou um acesso indevido [@barker2020, p. 34]. Para a chave que embrulha outras, a recomendação depende do volume: um dia ou uma semana se ela embrulha muitíssimas chaves em pouco tempo, e até dois anos se embrulha poucas [@barker2020, p. 42].

O mesmo documento tem um parágrafo que raramente é citado e deveria ficar na parede. Onde a troca envolve mãos humanas, trocar com mais frequência pode **aumentar** o risco de expor a chave. Pode ser mais prudente ter poucas trocas bem controladas do que muitas malfeitas [@barker2020, p. 35]. E prazos curtos são contraproducentes quando a perda de acesso é a maior preocupação e a troca tem boa chance de dar errado [@barker2020, p. 36].

O Arquivo escolheu um ano, com ensaio. É uma escolha defensável dentro da faixa. O ensaio vale mais que o ano: uma troca que nunca foi testada é uma troca que vai acontecer pela primeira vez no pior dia.

Existe um limite que o "guarde as mestras antigas" esconde. A norma separa dois prazos: o de **fechar** com a chave e o de **abrir** com ela. O segundo pode passar do primeiro, porque há embrulho antigo para abrir, e a recomendação geral é que não passe por mais de três anos [@barker2020, p. 42]. Um acervo de cinquenta anos não cabe nisso. A conclusão prática é que o Arquivo precisa **reembrulhar** de tempos em tempos, e não acumular cinquenta mestras.

## A vida de uma chave tem mais estados que "ligada" e "desligada"
A figura da primeira passada mostrou três estados. A norma descreve outros, e cada um responde a uma pergunta que alguém vai fazer às duas da manhã [@barker2020, p. 81-82, 86-88]:

| Estado | Fecha? | Abre? | Quem passa por ele |
|---|---|---|---|
| Antes de ativar | Não | Não | Chave criada, à espera da data |
| Ativa | Sim | Sim | A mestra deste ano |
| Desativada | Não | Sim | A mestra do ano passado, enquanto houver embrulho dela |
| Comprometida | Não | Só sob controle rígido | A que apareceu em um registro |
| Destruída | Não | Não | A que ninguém mais precisa |

O estado **comprometida** é o que falta em muitos sistemas. Uma chave exposta não pode fechar mais nada, e às vezes ainda precisa abrir, para que o arquivo seja recifrado. Quem só tem "ligada" e "desligada" fica entre parar o serviço e fingir que nada aconteceu.

A norma também pede que a informação **sobre** a chave sobreviva a ela: nome, tipo, datas, transições [@barker2020, p. 88]. Daqui a dez anos, a pergunta "quando destruímos a chave das fichas eliminadas?" precisa de resposta.

## A prova de que duas partes não dizem nada
O esquema de Shamir usa uma ideia de geometria. Dois pontos determinam uma reta, três pontos determinam uma parábola, $k$ pontos determinam uma curva de grau $k-1$. O segredo é a altura em que a curva corta o eixo.

```svg alt="Gráfico com três partes sobre uma reta azul que corta o eixo no segredo; duas retas tracejadas passam pela parte 2 e cortam o eixo em outros lugares" legenda="Com duas partes, só a reta azul serve, e ela mostra o segredo no eixo. Com uma parte só, há uma reta para cada segredo possível."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><path d="M60 20V210H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M60 183L372 57" stroke="#7c8b9c" stroke-width="2" fill="none" stroke-dasharray="5 6"/><circle cx="60" cy="183" r="5" fill="none" stroke="#7c8b9c" stroke-width="2"/><path d="M60 39L372 201" stroke="#7c8b9c" stroke-width="2" fill="none" stroke-dasharray="5 6"/><circle cx="60" cy="39" r="5" fill="none" stroke="#7c8b9c" stroke-width="2"/><path d="M60 84L372 156" stroke="#6aaeff" stroke-width="3.5"/><circle cx="60" cy="84" r="8" fill="#facc15"/><text x="70" y="128" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">segredo</text><circle cx="138" cy="102" r="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="138" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">parte 1</text><circle cx="216" cy="120" r="8" fill="#34d399" stroke="#34d399" stroke-width="3"/><text x="216" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">parte 2</text><circle cx="294" cy="138" r="8" fill="#34d399" stroke="#34d399" stroke-width="3"/><text x="294" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">parte 3</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#6aaeff">azul: duas partes fixam uma reta só</text><text x="200" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">tracejado: com a parte 2, qualquer uma serve</text></svg>
```

As contas são feitas com inteiros módulo um primo $p$, maior que o segredo e que o número de partes. Nesse mundo dá para somar, multiplicar e dividir por qualquer número diferente de zero, e todos os valores têm o mesmo jeito: é o que permite dizer "igualmente prováveis".

Para dividir $s$ entre $n$ pessoas com quórum $k$, sorteiam-se $a_1, \dots, a_{k-1}$ de modo uniforme e independente entre $0$ e $p-1$. A curva é $q(x) = s + a_1 x + \dots + a_{k-1}x^{k-1}$, e a pessoa $i$ recebe o ponto $(i, q(i))$, com $i$ de $1$ a $n$.

::: teorema Quórum de recuperação
(1) Quaisquer $k$ partes determinam $s$. (2) Dadas quaisquer $k-1$ partes, cada valor de $s$ entre $0$ e $p-1$ é compatível com **exatamente uma** escolha dos coeficientes. Por isso, conhecer $k-1$ partes não muda a probabilidade de nenhum segredo.
:::

::: demonstracao
**Fato usado.** Dados $k$ pontos com abscissas $x_1, \dots, x_k$ diferentes, existe um único polinômio de grau no máximo $k-1$ que passa por eles. *Existência:* o polinômio $L(x) = \sum_{j} y_j \prod_{m \ne j} \dfrac{x - x_m}{x_j - x_m}$ vale $y_j$ em cada $x_j$, porque o produto vale 1 em $x_j$ e 0 nos outros pontos. As divisões são possíveis porque as abscissas são diferentes módulo $p$. *Unicidade:* se dois polinômios passam pelos $k$ pontos, a diferença tem grau no máximo $k-1$ e se anula em $k$ valores. Módulo um primo, um polinômio não nulo de grau $d$ se anula em no máximo $d$ valores. Logo a diferença é nula.

**(1)** As $k$ partes têm abscissas diferentes. O polinômio que passa por elas é único, então é $q$, e $s = q(0)$. Pondo $x = 0$ na fórmula, $s = \sum_j y_j \prod_{m \ne j} \dfrac{x_m}{x_m - x_j}$. É a conta da função `juntar`.

**(2)** Tome $k-1$ partes e um candidato $s'$ qualquer. Junte o ponto $(0, s')$. São $k$ pontos com abscissas diferentes, já que as pessoas são numeradas a partir de $1$ e $p > n$. Pelo fato, existe exatamente um polinômio de grau no máximo $k-1$ que passa por todos, e ele corresponde a uma única escolha de $a_1, \dots, a_{k-1}$. Os coeficientes foram sorteados de modo uniforme entre $p^{k-1}$ possibilidades, sem olhar para o segredo. Então a chance de observar aquelas $k-1$ partes é a mesma, $1/p^{k-1}$, seja qual for o segredo. Uma observação igualmente provável sob todas as hipóteses não favorece nenhuma. Pela regra de Bayes, a probabilidade de cada segredo depois de ver as partes é a que ele tinha antes. $\blacksquare$
:::

O resultado é de Shamir, que o enuncia e o justifica em um parágrafo [@shamir1979, p. 613]; a demonstração detalhada é desta aula. Repare no que ela **não** usa: nenhuma hipótese sobre o poder de cálculo de quem ataca. Um computador quântico com duas das três partes continua sem saber nada. É raro em criptografia, e bonito.

Repare também no que ela supõe. Os coeficientes foram sorteados bem. Quem reparte é honesto e destrói o original. As partes entregues são verdadeiras. Uma pessoa que devolve um número inventado estraga a recuperação, e o esquema básico não diz quem foi.

## Como escolher três de cinco
Suponha que, em um ano, cada guardiã tenha 5% de chance de perder a parte dela e 2% de chance de tê-la roubada, sem combinação entre elas.

```python rodar
from math import comb


def ao_menos(k, n, p):
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))


perde, rouba = 0.05, 0.02
for k, n in ((1, 1), (1, 3), (3, 3), (2, 3), (3, 5)):
    sem_chave = 1 - ao_menos(k, n, 1 - perde)
    exposta = ao_menos(k, n, rouba)
    print(f"{k} de {n}: perder {sem_chave:7.3%}  expor {exposta:7.3%}")
```

A linha "1 de 3" é a chave copiada três vezes: quase impossível de perder, e a mais exposta de todas. A linha "3 de 3" é o contrário. É mais frágil contra perda do que ter uma chave só, porque **qualquer** falha mata. "2 de 3" e "3 de 5" melhoram nos dois eixos ao mesmo tempo.

Shamir sugere $n = 2k - 1$: metade das partes, arredondada para baixo, pode sumir, e a mesma quantidade pode vazar, sem desastre [@shamir1979, p. 612]. "2 de 3" e "3 de 5" seguem essa conta. Ele também abre o artigo com o motivo para não usar cadeados: onze cientistas que exigem seis presentes precisariam de 462 cadeados e 252 chaves para cada um.

A tabela depende de uma palavra: *sem combinação*. Três partes guardadas em três gavetas da mesma sala queimam juntas. Três partes entregues a três pessoas da mesma equipe são pedidas pela mesma chefia na mesma tarde. Escolha guardiãs que não dividam prédio, chefe nem provedor de e-mail. E olhe para a relação de forças: se duas das três guardiãs respondem à terceira, o quórum no papel é dois, e o quórum real é um.

## Um cofre de chaves feito no Brasil
Em Santa Catarina, um grupo de pesquisa construiu um cofre de chaves para a rede acadêmica brasileira. A dissertação de Túlio de Souza, de 2008, descreve o protocolo, e duas decisões dele ensinam mais que um folheto de fabricante.

A primeira: quem administra o cofre nunca é uma pessoa. É um **grupo**, com a chave do grupo dividida pelo esquema de Shamir entre cartões, e um mínimo definido na criação [@souza2008, p. 60-61]. O quórum não é um procedimento escrito ao lado do equipamento. Sem ele, o equipamento não tem com que decifrar.

A segunda: a cópia de segurança só pode ser restaurada em **outro cofre**, preparado antes, com um certificado importado sob autorização do grupo. A chave nunca sai em claro [@souza2008, p. 79-82]. Jeandré Sutil, na mesma universidade, seguiu a pergunta seguinte: se a mesma chave existe em vários cofres, como o grupo sabe quantas cópias há e onde? A proposta dele liga cada cópia à anterior por um rastro [@sutil2011]. É o problema da moradora que saiu em maio, resolvido na origem.

## O que o regulador bancário brasileiro escreve sobre chaves
O Arquivo não é um banco. A norma dos bancos serve de comparação, porque põe em palavras o que muita política deixa vago. A Resolução CMN 5.274, com adaptação exigida até 1º de março de 2026, pede para a gestão de certificados digitais, no mínimo [@cmn5274]:

- acompanhar o **uso** dos certificados e das assinaturas, com rastro;
- controlar o acesso físico e lógico às chaves privadas sob responsabilidade da instituição;
- ter procedimento e ferramenta contra o **compartilhamento indevido** dessas chaves;
- conferir a tempo se um certificado foi revogado.

Para as mensagens da rede do sistema financeiro há uma exigência mais dura: empresas prestadoras de serviço não podem ter acesso às chaves privadas que a instituição usa para assinar. É uma regra sobre **quem**, e não sobre algoritmo. Ela obriga a responder por escrito a uma pergunta que contratos de nuvem costumam contornar: o fornecedor consegue usar a nossa chave sem nós?

Um cofre operado por terceiro em que só a instituição autoriza o uso pode ou não atender ao texto. Isso é interpretação, e cabe ao jurídico e ao regulador. O que a arquitetura entrega é o desenho com nomes: quem pede, quem autoriza, quem administra o equipamento e o que fica no registro de cada um. Os controles vizinhos estão em [aula:acessorede].

# quebre
## Uma associação de criptógrafos perdeu a própria chave
Em novembro de 2025, a associação internacional de pesquisa em criptologia, a IACR, terminou a eleição da diretoria e não conseguiu contar os votos. O sistema dividia a chave de abertura entre três pessoas, e o regulamento exigia as **três**. Uma delas perdeu a parte dela de modo irrecuperável, o que o comunicado chama de erro humano honesto. O resultado ficou matematicamente inacessível, a eleição foi anulada e uma nova votação foi aberta. A associação anunciou que passaria a exigir **duas de três** e a distribuir um procedimento escrito às pessoas guardiãs [@sharwood2025].

Tentamos ler o comunicado no site da associação, que estava fora do ar em todas as tentativas. O relato acima vem de uma reportagem que o cita.

O caso merece um lugar na parede porque elimina as desculpas. Faltava conhecimento? Era a comunidade que inventou o esquema de quórum. Faltava motivo para as três? Não: três de três impede que duas pessoas combinem o resultado. O desenho protegeu com perfeição contra a fraude e deixou a perda por conta da sorte. Na tabela da seção anterior, é a linha dos 14%.

A primeira passada mostra a mesma história com um `del antiga` antes da hora. Uma cifra boa não distingue descuido de ataque.

## Hospitais cifraram, e os vazamentos divulgados não caíram
Amalia Miller e Catherine Tucker estudaram hospitais dos Estados Unidos para saber se adotar cifra diminuía os casos divulgados de perda de dados. Não encontraram queda. Encontraram **aumento** dos casos ligados a fraude interna e a perda de equipamento [@miller2011].

Lemos o resumo, e não o artigo inteiro. As autoras apontam duas razões: a cifra pede uma gestão cuidadosa para funcionar, e não segura quem está do lado de dentro. Uma terceira hipótese é desta aula: quem confia na cifra carrega mais dado em mais aparelhos.

O estudo é de 2011, trata de um setor de um país e mede casos **divulgados**, que dependem também da lei que obriga a divulgar. Não prova que a cifra faz mal. Derruba uma ideia comum em apresentações, a de que "ciframos tudo" encerra o assunto dos vazamentos.

## O disco estava cifrado, e a chave estava ligada
Em 2008, um grupo liderado por Alex Halderman mostrou um limite físico. O conteúdo da memória de um computador não some no instante em que a energia acaba. Dura segundos, e muito mais se os chips forem esfriados. Para abrir um disco cifrado, a chave precisa estar na memória enquanto o disco está em uso. O grupo recuperou chaves de vários sistemas de cifra de disco em computadores com a tela bloqueada ou em suspensão [@halderman2008, p. 1-2].

Os computadores de hoje usam outras memórias, e não lemos estudo que repita a medida neles. A lição de desenho não depende disso: chave em uso é chave exposta. A recomendação de defesa mais direta do artigo é desligar por completo o aparelho que sai do escritório, com senha exigida **antes** de o disco abrir [@halderman2008, p. 12, 14]. Para o Arquivo Ipê, isso vira uma linha na política de viagem.

A mesma lógica vale para servidores. Se a aplicação guarda a chave de dados em memória por uma hora para economizar chamadas ao serviço, quem invade a aplicação tem uma hora de chaves. Guardar tem ganho, e o prazo é uma decisão de risco, e não de desempenho.

## O banco cifrado conta coisas sem abrir nada
Existem bancos que permitem consultar dado cifrado sem decifrá-lo no servidor. A promessa costuma vir com um modelo de ataque: alguém rouba uma "fotografia" do banco, e nela só há texto cifrado. Paul Grubbs, Thomas Ristenpart e Vitaly Shmatikov mostraram que o modelo não bate com um banco de verdade. A fotografia traz também o que o sistema anota sobre consultas passadas, e isso derruba a garantia demonstrada no papel [@grubbs2017].

A frase para levar à reunião: "a prova vale para o modelo; o modelo vale para o nosso banco?". O padrão de acesso, o tamanho das respostas e a ordem dos registros também são informação.

## O mesmo pacote, duas verdades
A cifra autenticada promete que ninguém altera o conteúdo sem ser notado. Muita gente estende a promessa por conta própria: "e portanto um texto cifrado só tem um conteúdo". Ange Albertini e colegas mostraram que não. Com alguns modos comuns, inclusive o GCM, uma pessoa mal-intencionada que escolhe as chaves consegue fabricar **um** texto cifrado que abre como um documento com uma chave e como outro documento com outra [@albertini2022, p. 1-2].

Isso atinge envelopes com mais de um destinatário. Duas pessoas recebem o mesmo pacote, cada uma com a chave de dados embrulhada para si, e leem coisas diferentes. Uma ferramenta de um grande provedor era vulnerável e passou a oferecer um compromisso com a chave [@albertini2022, p. 4]. No Arquivo, o cenário seria um documento enviado a duas partes de um processo.

O conserto é acrescentar ao pacote um valor que só bata com uma chave. Procure por *key commitment* na documentação do que você usa. Se as chaves são sorteadas pelo seu próprio serviço e ninguém de fora as escolhe, o risco é bem menor.

## Apagar a chave não resolve quando ela viajou
O teorema do esquecimento tem uma hipótese em negrito: todas as cópias. Estes são os lugares onde elas se escondem, em uma lista desta aula que serve de roteiro:

- a cópia de segurança do cofre, feita na semana anterior;
- a réplica do serviço em outra região;
- o registro de um programa que imprimiu a variável para investigar um defeito;
- a memória de um servidor que ainda não foi reiniciado;
- a exportação que alguém fez para um teste;
- o dado **em claro** que saiu antes: um relatório, um índice de busca, uma tabela de análise.

O último item derruba mais projetos que os outros cinco. A ficha foi cifrada, a chave foi destruída, e o nome da pessoa continua no painel de atendimentos do mês. Antes de prometer eliminação por destruição de chave, siga o dado, e não a chave.

Sobre a lei: destruir a chave é uma técnica reconhecida por norma técnica, e o NIST a aceita com condições. Se ela satisfaz um pedido de eliminação feito com base na LGPD é uma pergunta jurídica, que depende do caso. Leve o desenho e as condições para quem responde pela proteção de dados. O que a lei pede está em [aula:titular].

## A troca para algoritmos pós-quânticos, pelas fontes oficiais
Um computador quântico grande o bastante quebraria RSA e curvas elípticas. Ele **não existe hoje**, diz o NIST [@moody2026, p. 8]. Por que mexer agora?

**Porque o segredo de hoje pode ser copiado hoje.** Quem grava uma conversa cifrada pode guardá-la e abri-la daqui a quinze anos. O nome em inglês é *harvest now, decrypt later*. Michele Mosca resumiu a decisão em três quantidades: por quanto tempo o dado precisa ficar secreto, quanto tempo leva a migração e quanto falta para a máquina existir [@mosca2018].

::: teorema A conta de Mosca
Seja $X$ o número de anos em que o dado precisa ficar secreto, $Y$ o tempo da migração e $Z$ o tempo até existir uma máquina capaz. Se a troca começa hoje e $X + Y > Z$, então algum dado protegido com o método antigo durante a migração será legível antes de perder a importância.
:::

::: demonstracao
Considere o dado transmitido no fim da migração, no instante $Y$, ainda com o método antigo. Ele precisa ficar secreto até $Y + X$. A máquina existe a partir de $Z$. Se $Z < X + Y$, há um intervalo, de $\max(Y, Z)$ até $X + Y$, em que a máquina existe, o dado está gravado por alguém e ainda importa. $\blacksquare$
:::

Ninguém sabe $Z$. O que existe são estimativas do tamanho da máquina. Em 2019, calculava-se que fatorar uma chave RSA de 2.048 bits pediria 20 milhões de qubits ruidosos. Em 2025, Craig Gidney, do Google, baixou a conta para menos de 1 milhão, em menos de uma semana de cálculo, com as mesmas hipóteses sobre o equipamento [@gidney2025, p. 1]. Vinte vezes menos em seis anos, só com ideias melhores. O autor é cuidadoso: não espera uma máquina dessas até 2030, não vê como baixar mais dez vezes sem mudar as hipóteses e prefere que a segurança não dependa de o progresso ser lento [@gidney2025, p. 21].

**Quem manda trocar, e quando.**

```svg alt="Linha do tempo de 2026 a 2035 com os marcos britânicos de 2028, 2031 e 2035 e os do NIST de 2030 e 2035" legenda="Em cima, a orientação britânica. Embaixo, o calendário do NIST, publicado em outubro de 2026. Os dois terminam em 2035 e pedem começo agora."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M40 120H372" stroke="#a9b7c6" stroke-width="3"/><circle cx="40" cy="120" r="7" fill="#6aaeff"/><circle cx="110" cy="120" r="7" fill="#6aaeff"/><circle cx="180" cy="120" r="7" fill="#facc15"/><circle cx="215" cy="120" r="7" fill="#6aaeff"/><circle cx="355" cy="120" r="7" fill="#facc15"/><text x="40" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">2026</text><text x="110" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">2028</text><text x="355" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">2035</text><text x="174" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">2030</text><text x="227" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">31</text><text x="16" y="26" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Reino Unido (orientação)</text><path d="M110 112V90" stroke="#6aaeff" stroke-width="2"/><text x="110" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">plano pronto</text><path d="M215 112V60" stroke="#6aaeff" stroke-width="2"/><text x="215" y="54" font-size="15" text-anchor="middle" fill="#e6edf3">primeiros feitos</text><path d="M355 112V90" stroke="#6aaeff" stroke-width="2"/><text x="392" y="84" font-size="15" text-anchor="end" fill="#e6edf3">tudo migrado</text><text x="16" y="182" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">NIST (padrões dos EUA)</text><circle cx="24" cy="203" r="5" fill="#facc15"/><text x="38" y="208" font-size="15" text-anchor="start" fill="#e6edf3">depois de 2030: RSA e curvas desaconselhados</text><circle cx="24" cy="229" r="5" fill="#facc15"/><text x="38" y="234" font-size="15" text-anchor="start" fill="#e6edf3">depois de 2035: RSA e curvas proibidos</text><circle cx="24" cy="255" r="5" fill="#facc15"/><text x="38" y="260" font-size="15" text-anchor="start" fill="#e6edf3">sistemas federais críticos: 2030 e 2031</text></svg>
```

O NIST publicou a versão final do calendário em outubro de 2026. RSA, Diffie-Hellman e curvas elípticas ficam desaconselhados depois de 2030 e proibidos nos padrões dele depois de 2035. Sistemas federais de alto valor ou alto impacto têm prazo mais curto, por ordem do governo: 31 de dezembro de 2030 para estabelecer chaves e um ano depois para assinaturas [@moody2026, p. 13, 15-17]. O Reino Unido orienta terminar o levantamento e o plano até 2028, as migrações prioritárias até 2031 e tudo até 2035, e avisa que empresas pequenas, com programas comuns, devem receber boa parte da troca pelas atualizações dos fornecedores [@ncsc2025].

São regras e orientações de outros países. No Brasil, o que encontramos foi na cadeia oficial de certificados: o ITI informa que a Instrução Normativa 35/2026 incorpora algoritmos pós-quânticos à ICP-Brasil [@iti2026, p. 5], e em abril de 2026 o comitê gestor anunciou um grupo de trabalho com governo, academia e sociedade civil [@icp2026, p. 2, 4]. Não achamos, nesta busca, prazo brasileiro para empresas em geral. A Resolução CMN 5.274 põe criptografia e gestão de certificados entre os controles mínimos de instituições financeiras, com regras para guardar chaves privadas, e não cita algoritmo pós-quântico no trecho que lemos [@cmn5274].

**O que trocar, em ordem.** Nem tudo tem a mesma pressa:

| O que você tem | O que acontece com a máquina quântica | Pressa |
|---|---|---|
| Troca de chaves em rede, com dado que dura | A conversa gravada hoje abre depois | Alta |
| Chave de dados embrulhada com chave pública e enviada para fora | O mesmo | Alta |
| Assinatura em equipamento que não se atualiza | Alguém poderá assinar no seu lugar | Alta, pela vida do equipamento |
| Assinatura e autenticação comuns | Vale enquanto a máquina não existe no momento do uso | Média |
| Arquivo cifrado com AES, embrulhado com chave simétrica | Margem menor, sem queda | Baixa |

A ordem segue o raciocínio do NIST para cada uso [@moody2026, p. 8-9, 18]. A palavra "pressa" é nossa.

Para o Arquivo Ipê, a surpresa é boa. O acervo em repouso, com envelope simétrico, está na última linha. O que pede atenção é o caminho: a conexão com o serviço de chaves, o envio para o arquivo estadual, a cópia para fora.

**O que se mediu.** Um estudo de 2026 examinou 32.011 domínios, quase todos de uma lista de sites muito visitados. Perto da metade, 49,3%, já trocava chaves de modo híbrido. Nenhum apresentou certificado pós-quântico [@dubey2026]. Nossa leitura: avançou a parte que poucos fornecedores de navegador e de nuvem conseguem trocar sozinhos, e parou a que pede muita gente trocando junto. Pesquisa da UFSC sobre uma cadeia nacional de certificados aponta o que pesa nessa segunda metade: armazenamento, tráfego, capacidade dos cofres de chaves, cartões, interoperabilidade e governança, além do algoritmo [@milanez2026].

**E se o algoritmo novo cair?** Acontece. O NIST escolheu uma segunda opção para troca de chaves, o HQC, justamente porque se apoia em outra base matemática, para que uma única descoberta não derrube tudo [@alagicb2025, p. 4-5]. O preparo que vale para qualquer cenário é a **agilidade**: saber onde cada algoritmo está e conseguir trocá-lo sem reescrever o sistema. O campo "versão do formato" no contexto do envelope é um pedaço barato disso.

## Quem ganha poder quando a chave muda de mão
A gestão de chaves distribui poder, e quase nunca se fala disso na reunião técnica.

Quem administra o serviço de chaves pode parar a organização inteira com uma exclusão. Quem depende de um provedor para abrir cada documento depende também do preço, do contrato e do país dele. A decisão do Arquivo aceitou essa dependência e escreveu o preço, o que é honesto. O assunto segue em [aula:lockin].

Quem protege o dado só com a chave da própria pessoa transfere a ela um risco que era da organização. "Só você tem a chave" soa como respeito, e é. No dia em que ela perde o aparelho, soa como abandono. Quem tem um único celular, já velho, perde mais vezes que quem tem três aparelhos. Ofereça um caminho de recuperação com quórum, explique o que ele permite e deixe a pessoa escolher.

E quem guarda uma parte da chave assume um encargo. A guardiã é chamada de madrugada, sofre pressão, pode ser ameaçada. Isso é trabalho. Precisa de nome no papel, substituta, pagamento quando couber e o direito de dizer não a uma ordem sem o segundo voto.

## A parte que só Silvério tem
"Quando for preciso, eu recupero." Silvério disse isso em 2019, em 2022 e na terça-feira passada.

A cena é composta e fictícia, com números inventados. Uma companhia de água guarda cifrados os contratos e as plantas de 31 cidades. A mestra tem uma cópia de recuperação, e Silvério é a única pessoa que sabe onde ela está e como se usa. Em onze anos, atendeu 23 chamados fora de hora e voltou duas vezes das férias. Regiane chegou há quatro meses para cuidar da segurança. Ela propõe três guardiãs, com quórum de duas. Ele responde que o desenho dela é pior que o atual.

**Ele tem um motivo técnico, e está certo.** As outras duas guardiãs são da equipe de Regiane. Duas pessoas que obedecem à mesma chefia formam um quórum de uma.

**Talvez tenha outro, que não disse.** Há seis semanas corre o boato de que a área dele será entregue a uma empresa contratada. Se for verdade, a cópia é a única coisa que o torna difícil de dispensar. Regiane não sabe se é isso que pesa. Sabe que ela, no lugar dele, pensaria nisso.

Ela também tem o que proteger. A auditoria deu sessenta dias, e o relatório levará o nome dela. Se Silvério sofrer um acidente amanhã, 31 cidades ficam sem as próprias plantas, e ninguém vai perguntar há quantos meses ela chegou.

### Mandar entregar resolve o papel
O caminho mais curto é uma ordem da diretoria: entregue em 48 horas. Silvério entregaria o que foi pedido. Ficaria com ele o que ninguém soube pedir, e talvez nem ele percebesse que faltou. Esperar que ele se sinta pronto é gentil e deixa a companhia, por prazo indefinido, a uma doença de distância da perda.

Regiane escolhe um caminho do meio, em quatro semanas. No primeiro dia, uma segunda cópia vai para o cofre da diretora, em envelope lacrado e numerado. Silvério revê a lista de guardiãs. Na quarta semana há um ensaio em que ele olha e não toca em nada.

**O preço cabe na conta desta aula.** Use as chances de "Como escolher três de cinco": 5% de perda e 2% de roubo por cópia, em um ano, sem combinação entre elas. Em quatro semanas, uma cópia só tem 0,39% de chance de sumir. A chance de as duas sumirem no mesmo mês é o quadrado disso, perto de 0,0016%. A chance de roubo, porém, sobe de 0,15% para 0,30%. Regiane aceita dobrar um risco pequeno para quase apagar o outro, por um mês, e escreve isso. Um envelope que ficasse ali por anos seria o desenho "1 de 2", que ninguém escolheu.

### A conversa antes do envelope
"Ouvi o mesmo boato que você. Não sei se é verdade, e não posso prometer o seu emprego. Perguntei à diretora, e ela responde a você até sexta. O que eu peço não depende da resposta: que 31 cidades não dependam de você atender o telefone. E sobre as guardiãs, você tem razão. Quem você escolheria?"

Ele escolhe uma pessoa do jurídico, em outro prédio, e pede que os 23 chamados constem do registro. Constam.

O ensaio leva 3 horas e 10 minutos. Falha na primeira tentativa, porque o leitor de cartões só funciona com um cabo antigo, que estava na gaveta de Silvério. Ele não o escondeu. Usava aquele cabo havia tanto tempo que esqueceu que era especial. **Segredo guardado de propósito é raro perto do conhecimento que a pessoa nem sabe que só ela tem.** Essa última frase é experiência da aula, e não medida.

### O que se sabe sobre guardar o que se sabe
Alexander Serenko e Nick Bontis ouviram 691 pessoas de 15 cooperativas de crédito da América do Norte. A insegurança no emprego andava junto com esconder conhecimento. Ter sistemas e políticas de gestão do conhecimento não fez diferença; uma cultura que valoriza compartilhar, sim. E cada pessoa achava que escondia **menos** que as colegas [@serenko2016]. Lemos o resumo. É um questionário: mostra o que anda junto, e não o que causa o quê.

Dois usos honestos. Uma política nova sobre chaves, sozinha, talvez não mude Silvério. E Regiane deve se perguntar o que **ela** ainda não contou a ele.

::: exercicio Peça o ensaio sem pedir a cabeça
Uma colega é a única que sabe recuperar um sistema. Você precisa de um ensaio em que ela não toque em nada. Escreva a mensagem, em até seis frases.
:::
::: solucao
Uma versão: "Palmira, a recuperação da folha hoje depende de você atender o telefone, e isso é ruim para a empresa e para as suas férias. Queria um ensaio no dia 14, com duas pessoas seguindo o seu roteiro e você só olhando. O que falhar vai para a lista do roteiro, e não para a sua avaliação; combinei isso com a chefia. Quem você acha que deveria tentar? E o que nesse processo só funciona porque é você quem faz?"

**Correção, de 0 a 5.** Diz qual é o risco sem chamar a pessoa de risco (1). Pede algo com data e papel definidos (1). Dá a ela uma escolha de verdade (1). Pergunta pelo que não está escrito (1). Só promete o que quem escreve pode cumprir (1). Se a proteção na avaliação não foi combinada com a chefia, a frase vale zero e ainda tira um ponto.
:::

**Um degrau acima.** Quem é principal pergunta, para cada chave, "quem falta se eu ligar às 3h?", e leva a lista inteira, em vez de tratar um nome por vez. Uma diretora olha para o que premiou. Ela agradeceu a Silvério em público pelas duas férias interrompidas, e nunca perguntou por que foram interrompidas. Durante onze anos, a companhia elogiou a dependência que agora manda corrigir. E o boato só ocupou seis semanas porque ela sabia a resposta e não a deu.

## Quando não subir a cifra, ou não ter cofre próprio
- **O ataque que preocupa é o de quem tem permissão.** Cifrar de novo não muda nada para essa pessoa. Invista em acesso e registro.
- **A equipe não consegue ensaiar.** Um equipamento próprio de chaves sem cópia, sem plantão e sem ensaio troca um risco de vazamento por um risco quase certo de perda. Foi o motivo da recusa na primeira passada, e continua bom.
- **A busca no conteúdo é a razão de o sistema existir.** Cifrar na aplicação cega a busca. Talvez a resposta seja guardar menos, e não cifrar mais.
- **O dado já é público.** Cifrar diário oficial gasta chamada, dinheiro e atenção. Integridade, ali, importa mais que segredo, e uma assinatura resolve melhor.

# agora
## Uma folha de chaves para preencher na segunda-feira
Escolha **uma** chave que, se sumisse hoje, pararia alguma coisa. Preencha com quem cuida do sistema. A folha nunca leva o valor da chave.

| Pergunta | Resposta do Arquivo Ipê, para a mestra do acervo |
|---|---|
| Que chave é, e o que ela abre? | Mestra do acervo; abre as chaves de dados de 2,3 milhões de documentos |
| Onde ela mora, e quem pode **usá-la**? | Serviço de chaves; só a identidade da aplicação de leitura |
| Quem pode **excluí-la**? | Duas pessoas juntas; nenhuma das duas usa a aplicação |
| Se sumir hoje, quem recupera, e em quanto tempo? | Três de cinco guardiãs; ensaiado em 4 horas em outubro |
| Qual das três rotações fazemos, e quando? | Nova versão todo ano; reembrulho a cada três; recifragem só em incidente |
| Quando foi o último ensaio de abertura com um documento **antigo**? | Outubro, com um documento de 2019 |
| Que cópias dela existem? | Duas, em dois prédios, cada uma em um cofre |
| O que prova que algo foi esquecido? | Registro da destruição, sem o valor, guardado por dez anos |
| Que algoritmo protege o caminho até o serviço? | Preencher depois do levantamento |

A terceira linha costuma surpreender: em muitas instalações, quem usa a chave também pode apagá-la. Separe as duas permissões antes de qualquer outra melhoria.

## Roteiro de uma cerimônia de recuperação
Uma chave dividida e nunca reunida é uma esperança. Ensaie uma vez por ano, com uma **chave de teste** que protege um documento sem valor.

1. Convoque as guardiãs por um canal que não dependa do sistema em teste. Anote quem respondeu e em quanto tempo.
2. Reúna o quórum mínimo, e não o grupo inteiro. O ensaio precisa provar que o mínimo funciona.
3. Recupere em um equipamento separado e abra o documento de teste.
4. Troque uma guardiã de propósito: gere partes novas para o mesmo segredo e destrua as antigas.
5. Escreva em uma página o que falhou. Se nada falhou, desconfie e mude alguma coisa no próximo.

O passo 4 usa uma propriedade que Shamir descreveu em 1979: dá para trocar todas as partes sem trocar o segredo, sorteando outra curva com a mesma altura no eixo. Partes de edições diferentes não se combinam, o que inutiliza a que ficou com quem saiu [@shamir1979, p. 613]. Só funciona se um quórum das antigas não estiver nas mãos de alguém.

## Exercícios
::: exercicio 1. De qual ataque protege?
Para cada medida, diga que ataque ela para e que ataque passa: (a) disco do servidor cifrado; (b) coluna de CPF cifrada pela aplicação, com a chave em um arquivo no mesmo servidor; (c) cópia de segurança cifrada com chave guardada em outro prédio.
:::

::: solucao
(a) Para quem leva o disco ou o recebe no descarte. Passa quem entra no servidor ligado e quem tem permissão. (b) Para quem consegue só uma cópia do banco. Passa quem entra no servidor, porque encontra a chave ao lado; é a chave no tapete. (c) Para quem leva a cópia. Passa quem invade o sistema original. E cria uma pergunta nova: no dia do incêndio, o outro prédio está aberto e alguém sabe usar a chave?
:::

::: exercicio 2. Qual rotação resolve?
Três situações: (a) uma pessoa com acesso administrativo ao serviço de chaves saiu da empresa em bons termos; (b) uma chave de dados apareceu em um registro que cinco pessoas leram; (c) um contrato exige "troca anual da chave". Escolha entre nova versão da mestra, reembrulho e recifragem.
:::

::: solucao
(a) Retire o acesso, primeiro. Se a mestra nunca saiu do serviço, a pessoa não a levou, e a nova versão é uma boa higiene. Se houve exportação, reembrulhe e trate como suspeita. (b) Recifre os arquivos daquela chave, e investigue as cópias e os acessos, porque o que foi lido foi lido. Trocar a mestra não ajuda. (c) A nova versão costuma atender à letra. Confirme com quem escreveu o contrato qual das três ele imagina, e registre a resposta.
:::

::: exercicio 3. A mestra e os bilhões
Um sistema cifra direto com a mestra, sem envelope, 40 milhões de mensagens por dia, com números sorteados de 96 bits. Em quantos dias chega ao teto de $2^{32}$ usos? E se passar a usar uma chave de dados para cada lote de 10 mil mensagens, embrulhada pela mestra com o mesmo método?
:::

::: solucao
$2^{32}$ é 4.294.967.296. Dividido por 40 milhões, dá 107,4 dias. Antes de quatro meses, a chave precisa sair de uso.

Com envelope, a mestra embrulha $40.000.000 / 10.000 = 4.000$ chaves por dia. O teto chega em cerca de 1.073.742 dias, ou quase 2.940 anos. Cada chave de dados cifra 10 mil mensagens, muito abaixo do limite. O envelope transformou um prazo de meses em um prazo que não decide mais nada.
:::

::: exercicio 4. Prove a troca de guardiã
Duas edições do mesmo segredo $s$ usam curvas $q$ e $r$, sorteadas de modo independente, com $q(0) = r(0) = s$ e quórum $k = 2$. Alguém tem a parte 1 da edição antiga e a parte 2 da nova. O que consegue descobrir?
:::

::: solucao
Com $k = 2$, $q(x) = s + ax$ e $r(x) = s + bx$, com $a$ e $b$ uniformes e independentes entre $0$ e $p-1$. A pessoa conhece $u = s + a$ e $v = s + 2b$. Para cada candidato $s'$, existe exatamente um $a = u - s'$ e exatamente um $b = (v - s')/2$, e a divisão por 2 é possível porque $p$ é ímpar. Cada par $(a,b)$ tem a mesma chance, $1/p^2$. Logo, a observação é igualmente provável para qualquer segredo, e ela não descobre nada.

Se tentar interpolar as duas partes como se fossem da mesma edição, obtém $2u - v = s + 2a - 2b$, um número deslocado por um valor uniforme que ela não conhece. $\blacksquare$
:::

::: exercicio 5. O arquivo de 2050
O Ipê recebe em 2027 documentos que precisam ficar em segredo até 2052 e os envia ao arquivo estadual por uma conexão com troca de chaves clássica. A migração da conexão levaria 3 anos. Para que valores de $Z$ a conta de Mosca manda agir já? Que medida barata reduz o risco enquanto a migração não termina?
:::

::: solucao
$X = 25$ e $Y = 3$, logo a condição é $Z < 28$: há risco se uma máquina capaz existir antes de 2055. Como ninguém pode garantir o contrário, a prudência manda começar.

A medida barata: cifrar os documentos com um envelope simétrico **antes** de enviá-los, com uma chave combinada por outro caminho, por exemplo entregue em mãos com quórum. Quem gravar a conexão e abri-la no futuro encontra outro texto cifrado, protegido por uma família que o NIST considera bem menos vulnerável. Outra medida é não enviar o que não precisa ir.
:::

## Um caso de qualificação: a clínica, o cofre e o prazo
A **Rede Aroeira** é fictícia, e os números foram inventados. São onze clínicas e 640 mil prontuários. Você recebe estes fatos:

- O contrato com um hospital parceiro exige "criptografia em repouso, rotação anual e exclusão em 30 dias quando a pessoa pedir". O texto não define nenhum dos três termos.
- O banco usa cifra de disco. Uma única mestra protege tudo. Duas pessoas podem excluí-la, cada uma sozinha.
- O diretor de tecnologia diz que "rotacionam todo ano". O registro mostra novas versões da mestra e nenhum reembrulho em seis anos.
- Há cópias de segurança de sete anos, em outro provedor, cifradas com uma chave que "o Danilo sabe onde está". Danilo se aposenta em maio.
- A equipe jurídica diz que prontuário tem prazo mínimo de guarda. A de atendimento recebe quatro pedidos de eliminação por semana.
- Um fornecedor propõe um cofre próprio com proteção pós-quântica por um valor equivalente a duas pessoas contratadas. A equipe tem três.

**Sua tarefa.** Em duas páginas: (1) as três primeiras ações, em ordem, com prazo; (2) que desenho de chaves permitiria esquecer uma pessoa, e o que ainda ficaria; (3) a resposta ao fornecedor; (4) o que perguntar à equipe jurídica, sem responder por ela.

::: solucao Uma resposta comentada
**Primeiro, a perda.** O risco mais alto não é invasão. É a chave das cópias, que depende de uma pessoa. Antes de maio, e de preferência em duas semanas: localizar, provar que abre uma cópia antiga, dividir em partes com quórum e testar **sem** Danilo na sala. A segunda ação é tirar de cada pessoa o poder de excluir a mestra sozinha e ligar o aviso de exclusão. Custa quase nada.

**Terceira ação:** responder ao contrato com verdade. A cifra é de disco, protege do furto do equipamento, e não de quem tem acesso. A rotação feita é a de versão. Proponha definições por escrito e uma data para o que falta.

**Esquecer uma pessoa.** Uma chave de dados por paciente, com um cuidado que derruba muitas respostas: se o embrulho for junto nas cópias de segurança e a mestra continuar viva, apagá-lo do banco não esquece ninguém. Guarde os embrulhos fora das cópias longas, ou troque a mestra em lotes mensais, ou use a árvore. Feito isso, ficam ilegíveis os registros novos e as cópias feitas depois da mudança. Ficam de fora: as cópias dos sete anos anteriores, que não têm essa separação; relatórios e exames enviados a terceiros; o que a lei obriga a guardar. Migrar 640 mil prontuários pede um plano em segundo plano, com medida de avanço.

**O fornecedor.** Recusar por enquanto. A equipe não tem gente para operar um cofre próprio, e o acervo em repouso com chave simétrica não é o ponto mais exposto ao risco quântico. Peça a ele o levantamento de onde há troca de chaves clássica nas conexões com o hospital, que é útil com ou sem a compra.

**À equipe jurídica:** qual é o prazo de guarda por tipo de registro? Um pedido de eliminação durante esse prazo é atendido como? Tornar ilegível por destruição de chave é aceito, e com que prova? As três respostas mudam o desenho.

**Outra resposta defensável** põe a separação por paciente em primeiro lugar, por causa dos quatro pedidos semanais. Ela precisa explicar por que aceita o risco de maio.
:::

::: limite Como corrigir
Até 10 pontos. **3** por tratar a perda da chave das cópias antes de qualquer compra, com teste sem a pessoa que sabe. **2** por distinguir as três rotações e dizer qual existe. **2** por um desenho com chave por pessoa que trate dos embrulhos copiados **e** pela lista do que ele não alcança. **1** por separar quem usa de quem exclui. **1** por recusar ou adiar o cofre com argumento de operação. **1** por perguntar ao jurídico sem inventar a lei. Perde pontos quem promete que trocar a mestra atende ao contrato, quem afirma que destruir a chave cumpre a LGPD sem ressalva e quem deixa o Danilo para depois.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quando uma organização diz que recupera as próprias chaves, quantas conseguem de fato, e em quanto tempo?

**Método.** Convide de dez a quinze organizações pequenas. Cada uma declara, antes, quem recupera e em quanto tempo. Depois faz o ensaio com uma chave de teste, com a mesma ficha e o relógio ligado. Compare a declaração com o resultado. Entreviste as guardiãs sobre o que não estava escrito.

**Dado.** Tempo, sucesso, número de pessoas chamadas, motivo de cada falha. Nenhum valor de chave, nenhum nome de sistema.

**Ameaças.** Quem aceita participar cuida melhor que a média, e o resultado será otimista. O ensaio com aviso é mais fácil que o dia real. Quinze casos permitem descrever falhas, e não estimar uma taxa para o país.

**O que mudaria a conclusão.** Se quase todas recuperarem dentro do prazo declarado, a insistência desta aula no ensaio terá sido exagerada para esse grupo.

# lembrar
## O que está firme, o que foi medido e o que é aposta
**Firme por demonstração.** Reembrulhar não alcança quem já tem a chave de dados. Menos partes que o quórum não dizem nada sobre o segredo, contra qualquer computador. Sem nenhuma cópia da chave, quem está dentro sabe o mesmo que quem está fora.

**Firme enquanto a cifra durar.** O AES e o ML-KEM resistem aos ataques conhecidos. A segurança deles é uma crença muito testada, e não um teorema sem hipóteses. É por isso que o NIST mantém uma segunda opção [@alagicb2025, p. 4-5].

**Medido, com alcance limitado.** A maior parte das falhas publicadas está no uso, e não na biblioteca [@lazar2014]. Nos hospitais estudados, adotar cifra não veio com menos vazamentos divulgados [@miller2011]. Metade dos sites visitados em 2026 já troca chaves de modo híbrido [@dubey2026].

**Aposta.** Que uma máquina quântica capaz chegue antes ou depois de certo ano. Quem escreve uma data sem margem está vendendo alguma coisa.

## O debate: trocar com frequência ou trocar bem?
Uma tradição pede prazos curtos. Cada troca limita o que uma chave perdida revela, e a troca frequente mantém o processo vivo. A documentação da biblioteca da aula vai nessa linha e chama a troca de higiene [@pyca2026].

Outra tradição desconfia. O próprio NIST avisa que troca manual frequente pode expor mais do que protege [@barker2020, p. 35], e um grande provedor reconhece que suas chaves de embrulho quase nunca se esgotam e que a troca costuma atender a regra externa [@awsrot2026].

As duas têm razão em condições diferentes. Com troca automática, sem mãos e com ensaio, encurte. Com gente copiando valores entre telas, alongue e melhore o processo antes. A pergunta que decide é: "a última troca foi provada com um documento antigo?".

## Problemas em aberto
::: aberto Provar que uma chave foi destruída
**Pergunta:** como uma organização demonstra a outra que não sobrou cópia? Um equipamento pode atestar o que fez. Ninguém atesta o que uma pessoa copiou antes. A norma se apoia em confiança sobre como as cópias foram administradas [@chandramouli2025, p. 13]. **Método:** desenhos em que a chave nunca existe inteira fora do equipamento, com registro que terceiros verificam. **Ameaça:** a prova cobre o equipamento, e não o relatório impresso.
:::

::: aberto Trocar a chave de tudo sem ler nada
**Pergunta:** dá para recifrar um acervo enorme em um servidor em que não se confia, com custo baixo e garantia clara? As definições de segurança da cifra atualizável ainda mudam [@levy2022, p. 1-2]. **Método:** comparar esquemas publicados em um acervo real, medindo tempo e o que vaza sobre a idade dos registros. **Ameaça:** desempenho de laboratório com arquivos do mesmo tamanho.
:::

::: aberto Assinaturas pós-quânticas em larga escala
**Pergunta:** como trocar as assinaturas de uma cadeia nacional sem parar quem depende dela? Em 2026, nenhum dos domínios medidos tinha certificado pós-quântico [@dubey2026], e o estudo brasileiro sobre o assunto aponta cofres, cartões e norma como parte do problema [@milanez2026]. **Ameaça:** o que funciona com um navegador atualizado falha com um equipamento de dez anos.
:::

::: aberto Interfaces que cuidam da chave
**Pergunta:** que desenho de biblioteca leva alguém sem formação em segurança a guardar a chave direito? O experimento com 256 pessoas apontou a lacuna [@acar2017]. **Método:** repetir com tarefas que incluam guardar, trocar e recuperar, e não só cifrar. **Ameaça:** tarefa curta em laboratório não mostra o que acontece no mês seguinte.
:::

## O que faria esta aula mudar de opinião
- Uma quebra prática do AES ou do ML-KEM. O conselho de não mexer às pressas no acervo em repouso cairia no mesmo dia.
- Um estudo recente, com comparação, mostrando que cifrar em repouso reduz vazamentos de quem está dentro. Reescreveríamos a parte sobre hospitais.
- Uma revisão da norma de gestão de chaves com outros prazos. Lemos a revisão 5, de 2020. O próprio relatório de transição de 2026 já se afasta de uma data que ela previa [@moody2026, p. 15].
- Um prazo brasileiro para a migração pós-quântica. Não encontramos um em 29 de dezembro de 2026.

## Para levar, em cinco perguntas
1. Em que camada ciframos, e quem ainda lê?
2. Se a mestra sumir hoje, quem recupera, em quanto tempo, e quando isso foi provado?
3. Quando dizemos "rotacionamos", qual das três coisas fazemos?
4. Quem usa a chave também consegue apagá-la?
5. Que dado nosso, gravado hoje por alguém, ainda importaria em 2045?
