# ideia
## Da frase ao critério
A ideia da aula diz que quem usa não pode precisar saber da troca. Falta decidir o que conta como "precisar saber". Se contasse qualquer diferença, nada poderia substituir nada: um programa que imprime o nome da classe distingue as duas na primeira linha.

Barbara Liskov e Jeannette Wing resolveram isso em 1994 com uma palavra. Elas não falam de tudo o que é verdade sobre um objeto, e sim do que se pode **provar** a partir da especificação do tipo. O que se prova sobre objetos do tipo geral deve valer para os objetos do subtipo [@liskov1994, p. 1812]. O nome da classe, a velocidade e a forma de guardar não estão na especificação, então ninguém tem direito de contar com eles.

::: definicao Especificação e troca segura
A **especificação** de uma operação é um par $(\mathrm{pre}, \mathrm{pos})$. A pré-condição diz em que situações se pode chamar. A pós-condição diz o que vale depois, em função do estado anterior e do resultado. Um programa **cumpre** a especificação quando, chamado em uma situação permitida, termina e deixa a pós-condição verdadeira. Fora das situações permitidas, ele pode fazer qualquer coisa.

Uma especificação $E_2$ **refina** $E_1$ quando todo programa que cumpre $E_2$ também cumpre $E_1$. A troca é **segura** quando a especificação de quem entra refina a de quem sai, em todas as operações que o cliente conhece.
:::

A definição tem uma consequência que muda o tom de muitas revisões de código. **Não existe violação sem especificação.** Dizer "esta classe quebra Liskov" sem dizer qual promessa ela quebra é uma frase incompleta. Na aula, `DePares` só é culpada porque alguém escreveu "tira exatamente `quantos` lugares".

## Seis perguntas, e não uma
A regra de 1994 é mais detalhada do que o resumo que circula. Para um tipo ser subtipo do outro, ela pede [@liskov1994, p. 1823]:

| Condição | Em palavras | O que a bilheteria responderia |
|---|---|---|
| parâmetros | aceita pelo menos os tipos que o original aceita | `vender` continua recebendo um inteiro |
| retorno | devolve um tipo igual ou mais específico | continua devolvendo um inteiro |
| exceções | não sinaliza nenhuma que o original não sinalize | nada de `ValueError` novo |
| pré-condição | exige o mesmo ou menos | não recusa número ímpar |
| pós-condição | garante o mesmo ou mais | tira exatamente o que foi pedido |
| invariante e história | o que sempre valia continua valendo, inclusive entre dois momentos | lugares nunca aumentam sozinhos |

```svg alt="À esquerda, o conjunto do que a versão reserva aceita contém o da original. À direita, o conjunto do que ela devolve está dentro do da original" legenda="Azul contínuo é a versão original; verde tracejado é a que substitui. Nas entradas, a reserva fica por fora. Nas saídas, por dentro. A bolinha é um caso real: precisa estar nas duas áreas."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="100" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">O que aceita</text><text x="300" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">O que devolve</text><ellipse cx="100" cy="118" rx="88" ry="76" fill="#173a30" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><ellipse cx="100" cy="130" rx="54" ry="38" fill="#16283d" stroke="#6aaeff" stroke-width="3"/><text x="100" y="70" font-size="15" fill="#34d399" text-anchor="middle">reserva</text><text x="100" y="135" font-size="15" fill="#6aaeff" text-anchor="middle">original</text><ellipse cx="300" cy="118" rx="88" ry="76" fill="#16283d" stroke="#6aaeff" stroke-width="3"/><ellipse cx="300" cy="130" rx="54" ry="38" fill="#173a30" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><text x="300" y="70" font-size="15" fill="#6aaeff" text-anchor="middle">original</text><text x="300" y="135" font-size="15" fill="#34d399" text-anchor="middle">reserva</text><text x="100" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">pode crescer</text><text x="300" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">pode encolher</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M64 146H136"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M264 146H336"/></circle></svg>
```

O verificador de tipos cuida das duas primeiras. Em linguagens com exceções declaradas, cuida de parte da terceira. As outras três são comportamento. As autoras usam um exemplo curto para mostrar o tamanho do buraco: pilha e fila podem ter os mesmos métodos `put` e `get`, com os mesmos tipos, e um programa escrito para uma dificilmente funciona com a outra [@liskov1994, p. 1812].

A última linha é a contribuição que elas mais defendem e a que mais desaparece nos resumos. Voltaremos a ela.

## Quem disse o quê
**Meyer, 1992: subcontratação.** Bertrand Meyer chegou perto pela via dos contratos. Uma classe que redefine uma operação é como uma empresa subcontratada. O cliente fechou negócio com a contratante e nem sabe da outra. Há duas formas de enganá-lo: exigir mais do que a contratante exigia ou entregar menos do que ela prometeu [@meyer1992, p. 47-48]. É a frase do resumo desta aula.

**Cook, Hill e Canning, 1990: herdar é outra coisa.** Eles mostraram, em um modelo formal, que um objeto obtido por herança tem um tipo herdado que nem sempre é subtipo do original [@cook1990, p. 125]. O caso típico é o método que compara dois objetos da mesma classe. A versão herdeira quer comparar também o campo novo, e para isso precisa receber um objeto que tenha esse campo. Passou a exigir mais.

**Liskov e Wing, 1994: provar.** Juntaram as regras de tipos, as de comportamento e as de história em um critério que se confere caso a caso.

**Findler, Latendresse e Felleisen, 2001: de quem é a culpa.** Quando um contrato falha durante a execução, há três suspeitos: quem chamou, quem implementou e quem escreveu a herança. As ferramentas que eles examinaram erravam o terceiro [@findler2001, p. 2-3].

**Leavens e Naumann, 2015: necessário e suficiente.** Demonstraram, para uma linguagem sequencial parecida com Java, que as especificações têm essa propriedade se, e somente se, é válido raciocinar sobre uma chamada olhando só o tipo declarado [@leavens2015, p. 8]. A palavra "somente" é a novidade: abrir mão da substituição é abrir mão de entender o código sem abrir todas as subclasses.

**Martin, 1996: a versão que ficou famosa.** O artigo que popularizou a sigla parafraseia o princípio em termos de funções que usam referências para classes-base e trouxe o quadrado e o retângulo para a conversa [@martin1996, p. 2-4]. A paráfrase é ótima para memorizar e perde a especificação pelo caminho. Boa parte das discussões sobre o quadrado nasce dessa perda.

## Quatro vizinhos
**Herança.** É um mecanismo para reaproveitar código. Substituição é uma relação entre promessas. Dá para ter uma sem a outra: a documentação do Java diz, sobre `java.sql.Timestamp`, que a relação com `java.util.Date` é herança de implementação, e não de tipo, e recomenda não tratar um como o outro [@timestamp].

**Contrato em execução.** Verificar pré e pós durante a execução acusa a violação quando ela acontece. A substituição quer saber antes, comparando as duas especificações.

**Compatibilidade de versão.** A versão 2 de uma biblioteca também ocupa o lugar da versão 1. As mesmas regras valem, com o tempo no lugar da herança. Dietrich e colegas estudaram as duas perguntas com a mesma ferramenta, tratando-as como dois tipos de substituição [@dietrich2017, p. 9:1]. Como mudar uma promessa com gente usando é o tema da aula [aula:paralela].

**Inversão de dependência.** A aula [aula:inverter] decide quem escreve o contrato. Esta decide se quem se apresenta para cumpri-lo cumpre mesmo.

# imagine
O ônibus reserva acerta em cheio na separação entre o que foi prometido e o resto. Ele acerta também em um ponto discreto: quem descobre o problema é a pessoa que ia ao hospital, e não quem estava na feira. Uma troca ruim pode passar meses sem reclamação porque o caso que ela quebra é raro.

A analogia engana quando sugere que o combinado está escrito na placa. Em geral não está. O número 12 diz "linha 12", e cada passageiro completou o resto pela experiência. Com código é igual. A especificação que o teste confere é a que alguém escreveu, e a que os clientes usam é a que eles observaram funcionar.

Falta ainda um detalhe que a versão de 1994 não deixaria passar. Imagine um reserva que para em todos os pontos, mas aceita que o motorista mude o trajeto no meio da viagem. Em cada parada, tudo certo. Quem olhou o mapa no embarque e contou os pontos, porém, vai descer no lugar errado. Isso é uma violação da história, e nenhuma parada, olhada sozinha, a mostra.

# preveja
## Três atalhos que levam ao erro
Em uma pesquisa com 71 pessoas que desenvolvem software, este foi o princípio SOLID apontado como o mais difícil [@mendes2026, p. 5]. É percepção, colhida pela rede de contatos dos autores, e não medida de desempenho. Ainda assim, combina com os três atalhos abaixo.

**"Se é um tipo de, pode herdar."** Um quadrado é um retângulo na geometria. Um avestruz é uma ave na zoologia. Essas frases falam de *coisas*, e a substituição fala de *promessas de objetos que mudam*. Liskov e Wing dão exemplos que contrariam o ouvido: um arranjo que pode ser alterado não é subtipo de uma sequência que não muda, e um inteiro de 32 bits não é subtipo de um de 64, porque há contas que o segundo faz e o primeiro não [@liskov1994, p. 1813]. O contrário também falha: quem esperava o estouro de 32 bits não o recebe [@liskov1994, p. 1836].

**"Se compila, serve."** A previsão da aula já mostrou que não. A parte "Linha a linha" mostra exatamente até onde a verificação vai.

**"Se está na biblioteca padrão, está certo."** Preveja a saída.

```python rodar
from collections import OrderedDict
from datetime import date, datetime

print("datetime é um date?", issubclass(datetime, date))
agenda = [date(2026, 3, 2), datetime(2026, 3, 1, 9, 0)]
try:
    print(sorted(agenda))
except TypeError as erro:
    print("ordenar:", erro)

ida = OrderedDict([("escola", 1), ("feira", 2)])
volta = OrderedDict([("feira", 2), ("escola", 1)])
comum = {"escola": 1, "feira": 2}
print("ida == comum:", ida == comum)
print("comum == volta:", comum == volta)
print("ida == volta:", ida == volta)
```

O primeiro caso: `datetime` herda de `date`, e a documentação avisa que comparar a ordem de um com o outro levanta `TypeError` [@pydatetime]. Uma função que ordena datas deixou de funcionar quando recebeu um "tipo de data".

O segundo é mais sutil. `OrderedDict` compara com um dicionário comum sem olhar a ordem, e com outro `OrderedDict` olhando a ordem. A documentação explica que a primeira regra existe para que ele possa ocupar o lugar de um dicionário em qualquer parte [@pycollections]. A escolha protege quem usa o tipo geral e cobra em outro lugar: `ida` é igual a `comum`, `comum` é igual a `volta`, e `ida` não é igual a `volta`. A igualdade perdeu a transitividade, que muita gente supõe sem escrever.

Liskov e Wing trataram desse dilema com pares e triplas. Duas triplas que só diferem no terceiro campo devem ser iguais para quem as vê como pares e diferentes para quem as vê como triplas. A saída delas foi ter **duas operações com nomes diferentes** [@liskov1994, p. 1832]. Um operador só, como `==`, não consegue cumprir as duas promessas.

## Como prever
Antes de aceitar uma troca, escreva a promessa em uma frase e procure uma chamada que respeite o original e fracasse na reserva. Três lugares rendem mais:

1. **A borda da entrada.** Zero, vazio, ímpar, o maior valor permitido, o nulo.
2. **A segunda chamada.** Muitas diferenças só aparecem depois de alterar o objeto uma vez.
3. **Outra referência ao mesmo objeto.** Alguém muda, alguém mais observa.

# rodar
## A regra como busca
A regra tem quantificadores: "para toda situação", "para todo resultado". Quando as situações são poucas, não é preciso prová-la. Dá para percorrer todas. O programa compara quatro versões da bilheteria com a comum, para até 6 lugares. A resposta $-1$ representa "não vendi, fique na fila".

```python rodar
from itertools import product

LUGARES, PEDIDO, NOVO = range(7), range(7), range(7)
RESPOSTA = range(-1, 7)


def pre_comum(l, q):
    return 1 <= q <= l


def pos_comum(l, q, novo, r):
    return novo == l - q and r == novo


def pre_pares(l, q):
    return pre_comum(l, q) and q % 2 == 0


def pos_espera(l, q, novo, r):
    if q <= l:
        return pos_comum(l, q, novo, r)
    return novo == l and r == -1


def pos_sobra(l, q, novo, r):
    return novo == l - q and r >= novo - 1


versoes = {
    "ComRegistro": (pre_comum, pos_comum),
    "DePares": (pre_pares, pos_comum),
    "ComEspera": (lambda l, q: q >= 1, pos_espera),
    "ComSobra": (pre_comum, pos_sobra),
}


def confere(pre, pos):
    entradas = list(product(LUGARES, PEDIDO))
    casos = [(l, q, n, r) for l, q in entradas for n in NOVO for r in RESPOSTA if pos(l, q, n, r)]
    aceita = all(pre(*e) for e in entradas if pre_comum(*e))
    forte = all(pos_comum(*c) for c in casos)
    justa = all(pos_comum(*c) for c in casos if pre_comum(*c[:2]))
    return aceita, forte, justa


print("versão       pré    pós forte  pós justa")
for nome, (pre, pos) in versoes.items():
    aceita, forte, justa = confere(pre, pos)
    print(f"{nome:12} {aceita!s:6} {forte!s:10} {justa}")
```

Leia por linha. `ComRegistro` passa em tudo. `DePares` falha na entrada: há pedidos que a comum atende e ela não. `ComSobra` falha na saída: às vezes responde um lugar a menos do que o verdadeiro.

`ComEspera` é o caso interessante. Ela aceita pedidos maiores do que os lugares e responde $-1$. A coluna do meio usa a condição como foi publicada em 1994, em que a pós-condição da nova precisa implicar a da antiga *sempre*. Por ela, `ComEspera` está reprovada, já que $-1$ nunca foi resposta da bilheteria comum. Só que nenhum cliente antigo verá esse $-1$: ele só aparece em pedidos que o contrato antigo proibia.

Leavens e Naumann apontam exatamente essa folga. A condição publicada é correta e exige mais do que o necessário [@leavens2015, p. 8]. O exemplo deles é um programa de dieta que lança uma exceção justamente onde o contrato original não dizia nada [@leavens2015, p. 9-10]. A condição ajustada só cobra a pós-condição antiga nas situações que a pré-condição antiga permitia:

$$ \mathrm{pre}_1 \Rightarrow \mathrm{pre}_2 \qquad\text{e}\qquad \mathrm{pre}_1 \wedge \mathrm{pos}_2 \Rightarrow \mathrm{pos}_1 $$

A segunda parte se lê: "se a chamada era permitida pelo contrato antigo, o que a nova garante precisa garantir o que o antigo prometia". A parte "Linha a linha" prova que isso é o bastante e que não dá para pedir menos.

## Achar o menor contraexemplo
A busca acima compara especificações. Na vida real, muitas vezes há dois *programas* e nenhuma especificação escrita. Resta usar o original como referência e procurar um roteiro de chamadas em que os dois discordem.

O programa faz isso com a pilha do desafio, que descarta o mais antigo quando passa do limite. `G` guarda um valor novo, `P` pega. Ele tenta todos os roteiros, do menor para o maior.

```python rodar
from itertools import product


class PilhaCurta:
    def __init__(self, limite):
        self.itens, self.limite = [], limite

    def guardar(self, valor):
        self.itens.append(valor)
        self.itens = self.itens[-self.limite :]

    def pegar(self):
        return self.itens.pop() if self.itens else None


def discorda(limite, roteiro):
    modelo, versao = [], PilhaCurta(limite)
    for i, passo in enumerate(roteiro):
        if passo == "G":
            modelo.append(i)
            versao.guardar(i)
        else:
            certo = modelo.pop() if modelo else None
            if certo != versao.pegar():
                return True
    return False


def menor_contraexemplo(limite):
    tentados = 0
    for tamanho in range(1, 20):
        for roteiro in product("GP", repeat=tamanho):
            tentados += 1
            if discorda(limite, roteiro):
                return "".join(roteiro), tentados


for limite in [1, 2, 3, 4, 5]:
    roteiro, tentados = menor_contraexemplo(limite)
    print(f"limite {limite}: {roteiro}, após {tentados} roteiros")
```

O roteiro encontrado é sempre o mesmo desenho: encher uma vez além do limite e esvaziar. Para um limite $k$, ele tem $2(k+1)$ passos. O número de tentativas cresce perto de quatro vezes a cada unidade a mais no limite, porque existem $2^n$ roteiros de $n$ passos. Com limite 50, a busca completa precisaria passar por mais de $2^{101}$ roteiros. O defeito é o mesmo; só ficou mais fundo.

Isso explica por que a parte "Agora você" pede três itens, e não dois. Quem escreve o teste sabe onde mora o limite. Quem recebe a classe pronta, não.

## E se os roteiros forem sorteados?
Testes gerados ao acaso são a alternativa à busca completa. A chance de um roteiro sorteado achar o defeito pode ser calculada sem sortear nada, acompanhando a probabilidade de cada estado.

```python rodar
from collections import defaultdict


def chance(limite, guardar):
    estados, achou = {(0, 0): 1.0}, 0.0
    for g in guardar:
        novos = defaultdict(float)
        for (certa, curta), p in estados.items():
            novos[certa + 1, min(curta + 1, limite)] += p * g
            if certa and not curta:
                achou += p * (1 - g)
            else:
                fim = max(certa - 1, 0), max(curta - 1, 0)
                novos[fim] += p * (1 - g)
        estados = novos
    return achou


sorteios = {
    "10 passos, meio a meio": [0.5] * 10,
    "50 passos, meio a meio": [0.5] * 50,
    "200 passos, meio a meio": [0.5] * 200,
    "200 passos, 80% guardar": [0.8] * 200,
    "100 enchendo, 100 tirando": [0.8] * 100 + [0.2] * 100,
}
limites = [2, 5, 10, 50]
print("limite da pilha".ljust(27), *(f"{k:>6}" for k in limites))
for nome, guardar in sorteios.items():
    linha = [f"{chance(k, guardar):6.3f}" for k in limites]
    print(nome.ljust(27), *linha)
```

```svg alt="Quatro curvas de probabilidade contra o número de passos, de 0 a 200. A do limite 2 chega perto de 100% em 50 passos; a do limite 5, em 200; a do limite 10 para em 41%; a do limite 50 fica no zero" legenda="Suba por uma curva: roteiros mais longos acham mais. Compare as curvas: cada aumento do limite empurra a descoberta para longe. A linha do 50 está no zero, e o defeito existe."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><text x="12" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">chance de achar o defeito</text><path d="M52 34V200H384" stroke="#a9b7c6" stroke-width="1.5" fill="none"/><text x="46" y="205" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="46" y="125.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="46" y="45" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="52.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="134.5" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">50</text><text x="217.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><text x="299.5" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">150</text><text x="382.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">200</text><path d="M52.0 200.0L58.6 200.0L65.2 190.6L71.8 169.3L78.4 145.0L85.0 122.2L91.6 102.7L98.2 87.0L104.8 74.7L111.4 65.3L118.0 58.3L124.6 53.1L131.2 49.3L137.8 46.6L144.4 44.7L151.0 43.3L157.6 42.3L164.2 41.6L170.8 41.1L177.4 40.8L184.0 40.5L190.6 40.4L197.2 40.3L203.8 40.2L210.4 40.1L217.0 40.1L223.6 40.1L230.2 40.0L236.8 40.0L243.4 40.0L250.0 40.0L256.6 40.0L263.2 40.0L269.8 40.0L276.4 40.0L283.0 40.0L289.6 40.0L296.2 40.0L302.8 40.0L309.4 40.0L316.0 40.0L322.6 40.0L329.2 40.0L335.8 40.0L342.4 40.0L349.0 40.0L355.6 40.0L362.2 40.0L368.8 40.0L375.4 40.0L382.0 40.0" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray=""/><text x="96" y="56" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">2</text><path d="M52.0 200.0L58.6 200.0L65.2 200.0L71.8 200.0L78.4 199.4L85.0 197.8L91.6 194.9L98.2 190.8L104.8 185.8L111.4 180.1L118.0 173.8L124.6 167.2L131.2 160.4L137.8 153.5L144.4 146.7L151.0 140.0L157.6 133.5L164.2 127.1L170.8 121.1L177.4 115.3L184.0 109.8L190.6 104.5L197.2 99.6L203.8 95.0L210.4 90.7L217.0 86.6L223.6 82.8L230.2 79.3L236.8 76.1L243.4 73.0L250.0 70.3L256.6 67.7L263.2 65.3L269.8 63.1L276.4 61.1L283.0 59.2L289.6 57.5L296.2 55.9L302.8 54.5L309.4 53.2L316.0 52.0L322.6 50.9L329.2 49.9L335.8 49.0L342.4 48.2L349.0 47.4L355.6 46.7L362.2 46.1L368.8 45.5L375.4 45.0L382.0 44.5" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="9 5"/><text x="150" y="110" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">5</text><path d="M52.0 200.0L58.6 200.0L65.2 200.0L71.8 200.0L78.4 200.0L85.0 200.0L91.6 200.0L98.2 200.0L104.8 200.0L111.4 199.9L118.0 199.9L124.6 199.7L131.2 199.5L137.8 199.1L144.4 198.7L151.0 198.1L157.6 197.5L164.2 196.6L170.8 195.7L177.4 194.7L184.0 193.5L190.6 192.2L197.2 190.8L203.8 189.4L210.4 187.8L217.0 186.2L223.6 184.4L230.2 182.6L236.8 180.8L243.4 178.9L250.0 176.9L256.6 174.9L263.2 172.9L269.8 170.8L276.4 168.7L283.0 166.6L289.6 164.5L296.2 162.3L302.8 160.2L309.4 158.0L316.0 155.8L322.6 153.7L329.2 151.5L335.8 149.3L342.4 147.2L349.0 145.0L355.6 142.9L362.2 140.8L368.8 138.7L375.4 136.6L382.0 134.6" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="3 4"/><text x="268" y="150" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">10</text><path d="M52.0 200.0L58.6 200.0L65.2 200.0L71.8 200.0L78.4 200.0L85.0 200.0L91.6 200.0L98.2 200.0L104.8 200.0L111.4 200.0L118.0 200.0L124.6 200.0L131.2 200.0L137.8 200.0L144.4 200.0L151.0 200.0L157.6 200.0L164.2 200.0L170.8 200.0L177.4 200.0L184.0 200.0L190.6 200.0L197.2 200.0L203.8 200.0L210.4 200.0L217.0 200.0L223.6 200.0L230.2 200.0L236.8 200.0L243.4 200.0L250.0 200.0L256.6 200.0L263.2 200.0L269.8 200.0L276.4 200.0L283.0 200.0L289.6 200.0L296.2 200.0L302.8 200.0L309.4 200.0L316.0 200.0L322.6 200.0L329.2 200.0L335.8 200.0L342.4 200.0L349.0 200.0L355.6 200.0L362.2 200.0L368.8 200.0L375.4 200.0L382.0 200.0" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="12 4 3 4"/><text x="330" y="190" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">50</text><text x="218" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">passos no roteiro sorteado</text><text x="200" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">número na linha = limite da pilha</text></svg>
```

Olhe primeiro as linhas do sorteio equilibrado, que são as do desenho. Com limite 2, cinquenta passos acham o defeito em 95% das vezes. Com limite 10, duzentos passos acham em 41%. Com limite 50, a chance some da tabela: seria preciso guardar 51 a mais do que se pega e depois esvaziar tudo, e um sorteio equilibrado quase nunca se afasta tanto.

O palpite natural é guardar mais. A quarta linha mostra que isso **piora** o teste: com 80% de chance de guardar, a pilha passa do limite logo e nunca mais esvazia, e é ao esvaziar que o defeito aparece. A última linha resolve. O mesmo número de passos, dividido em uma fase de encher e outra de tirar, acha o defeito praticamente sempre com limite até 10, e em 81% das vezes com limite 50.

A lição não é que sorteio funciona ou deixa de funcionar. É que **a distribuição do sorteio faz parte do teste**, e escolhê-la exige pensar no contrato. A frase "rodamos dez mil casos aleatórios e passou" não informa nada até alguém dizer casos de quê. Em entrevistas com 30 pessoas experientes nesse tipo de teste, 17 falaram da necessidade de gerar valores que respeitem a pré-condição, e 11 admitiram não pensar tanto quanto deveriam em quão eficazes são os testes que passam [@goldstein2024, p. 6-7].

Um dado real dá a escala de casos comuns. Em mais de 29 mil linhas de Java com contratos escritos, Alysson Milanez, em seu mestrado na Universidade Federal de Campina Grande, detectou 84 desacordos entre código e contrato com testes gerados ao acaso. Em média, cada um apareceu depois de 2,54 chamadas no roteiro [@milanez2014, p. i]. É uma média do que foi *encontrado*. Os defeitos fundos, por construção, não entram nela, e o autor descarta qualquer generalização sobre os tipos de desacordo [@milanez2014, p. 61].

# linhas
## Por que a condição ajustada é a certa
A função `cumpre`, nas linhas 18 e 19 da previsão, testa dois pedidos. O teorema abaixo diz o que ela está tentando aproximar. Ele é um caso particular do resultado de Leavens e Naumann, que tratam uma linguagem inteira [@leavens2015, p. 27]; a prova é da aula. "Satisfazível" quer dizer que, em toda situação permitida, existe ao menos um resultado que atende à pós-condição.

::: teorema Quando a troca é segura
Sejam $E_1 = (\mathrm{pre}_1, \mathrm{pos}_1)$ e $E_2 = (\mathrm{pre}_2, \mathrm{pos}_2)$, com $E_2$ satisfazível. Então $E_2$ refina $E_1$ se, e somente se, para todo estado inicial $s$ e final $t$:

(a) $\mathrm{pre}_1(s) \Rightarrow \mathrm{pre}_2(s)$;

(b) $\mathrm{pre}_1(s) \wedge \mathrm{pos}_2(s, t) \Rightarrow \mathrm{pos}_1(s, t)$.
:::

::: demonstracao
**As condições bastam.** Seja $P$ um programa que cumpre $E_2$, e $s$ um estado com $\mathrm{pre}_1(s)$. Por (a), vale $\mathrm{pre}_2(s)$. Então $P$ termina em algum $t$ com $\mathrm{pos}_2(s, t)$. Por (b), vale $\mathrm{pos}_1(s, t)$. Como $s$ era qualquer um, $P$ cumpre $E_1$.

**As condições são necessárias.** Mostramos que, se uma falha, existe um programa que cumpre $E_2$ e não cumpre $E_1$.

Se (a) falha, há $s_0$ com $\mathrm{pre}_1(s_0)$ e sem $\mathrm{pre}_2(s_0)$. Seja $P$ o programa que, onde $\mathrm{pre}_2$ vale, escolhe um resultado permitido, o que é possível porque $E_2$ é satisfazível, e que nos outros estados nunca termina. $P$ cumpre $E_2$. Em $s_0$ ele não termina, e $E_1$ exigia que terminasse.

Se (a) vale e (b) falha, há $s_0$ e $t_0$ com $\mathrm{pre}_1(s_0)$, $\mathrm{pos}_2(s_0, t_0)$ e sem $\mathrm{pos}_1(s_0, t_0)$. Por (a), $\mathrm{pre}_2(s_0)$ vale, então levar $s_0$ a $t_0$ é permitido por $E_2$. O programa que faz isso em $s_0$, e nos demais estados se comporta como o anterior, cumpre $E_2$ e viola $E_1$.
:::

Repare no que a segunda metade faz: ela **constrói o traidor**. Toda vez que a especificação nova deixa uma folga que a antiga não deixava, existe um programa honesto com a nova que usa essa folga. Não adianta alegar que "a nossa implementação não faz isso". O contrato permite, e a próxima versão pode fazer.

O teorema fala de uma chamada. Para um cliente com muitas, o argumento se repete: quem demonstrou que o cliente funciona usou, em cada chamada, só "se a pré vale antes, a pós vale depois". Se cada operação nova oferece a mesma frase, a demonstração continua valendo sem mudar uma linha. Parece evidente demais para conferir, e vale contar o que aconteceu. Leavens e Naumann relatam que versões anteriores do próprio trabalho tinham um erro fatal na prova desse passo, justamente no caso de um comando seguido de outro, que lhes parecera óbvio demais para verificar em detalhe [@leavens2015, p. 13].

O programa confere o teorema em um mundo minúsculo: duas entradas, duas respostas possíveis e todos os 64 pares de pré e pós. Para cada dupla de especificações ele compara a condição com a definição, isto é, com o conjunto de programas que cumprem cada uma.

```python rodar
from itertools import product

ENTRADAS, SAIDAS = (0, 1), ("a", "b", "erro")


def todas():
    pares = list(product(ENTRADAS, "ab"))
    for pre in product([0, 1], repeat=2):
        for vale in product([0, 1], repeat=4):
            yield pre, {p for p, v in zip(pares, vale) if v}


def cumpre(programa, espec):
    pre, pos = espec
    return all((x, programa[x]) in pos for x in ENTRADAS if pre[x])


def contar():
    programas = list(product(SAIDAS, repeat=2))
    lista = [(e, {p for p in programas if cumpre(p, e)}) for e in todas()]
    pares = segura = forte = 0
    for (pre1, pos1), certos1 in lista:
        for (pre2, pos2), certos2 in lista:
            if not certos2:
                continue
            aceita = all(pre2[x] for x in ENTRADAS if pre1[x])
            regra5 = aceita and all(p in pos1 for p in pos2 if pre1[p[0]])
            assert regra5 == (certos2 <= certos1)
            pares += 1
            segura += regra5
            forte += aceita and pos2 <= pos1
    return pares, segura, forte


pares, segura, forte = contar()
print("pares de especificações:", pares)
print("trocas seguras:", segura)
print("seguras que a regra forte reconhece:", forte)
```

A verificação interna, o `assert`, não falhou nenhuma vez: a condição ajustada acerta sempre. A condição de 1994 nunca aprovou uma troca insegura e reconheceu 361 das 1.089 seguras, um terço. A fração não diz nada sobre projetos reais, em que quase ninguém escreve pós-condições malucas para casos proibidos. Ela mostra que a folga existe e não é um caso de canto.

## De onde vem a regra dos tipos
Quem decora "parâmetros são contravariantes, retornos são covariantes" costuma trocar os dois na hora da prova. A regra sai do teorema em duas linhas.

Um tipo de parâmetro é uma pré-condição: "o argumento está no conjunto $A$". A condição (a), $\mathrm{pre}_1 \Rightarrow \mathrm{pre}_2$, vira $A_1 \subseteq A_2$. O conjunto do que se aceita só pode **crescer**. Um tipo de retorno é uma pós-condição: "o resultado está em $B$". A condição (b) vira $B_2 \subseteq B_1$. O conjunto do que se devolve só pode **encolher**. O desenho da ideia já mostrava isso.

```python rodar
from pathlib import Path
from mypy import api

Path("venda.py").write_text("""
class Bilheteria:
    def vender(self, quantos: int) -> int:
        return 10 - quantos

class AceitaMais(Bilheteria):
    def vender(self, quantos: float) -> bool:
        return True

class AceitaMenos(Bilheteria):
    def vender(self, quantos: bool) -> int:
        return 0

class DevolveMais(Bilheteria):
    def vender(self, quantos: int) -> float:
        return 0.5

class Mentirosa(Bilheteria):
    def vender(self, quantos: int) -> int:
        return 10 + quantos

def acrescentar(filas: list[Bilheteria]) -> None:
    filas.append(Bilheteria())

guiches: list[Mentirosa] = []
acrescentar(guiches)
""")
opcoes = ["--no-error-summary", "--hide-error-context"]
texto, _, _ = api.run([*opcoes, "venda.py"])
for linha in texto.splitlines():
    if "error" in linha:
        print(linha)
```

Três erros, e um silêncio. `AceitaMais` passou: `float` é mais amplo que `int` para o verificador, e `bool` é mais específico. `AceitaMenos` e `DevolveMais` foram recusadas, uma para cada metade da regra, que a documentação do mypy atribui ao princípio de Liskov [@mypydocs]. O terceiro erro é sobre listas. Uma `list[Mentirosa]` não serve onde se pede `list[Bilheteria]`, porque a função poderia *acrescentar* uma bilheteria comum. Quem lê e escreve precisa das duas metades ao mesmo tempo, e só a igualdade atende às duas. Por isso coleções que mudam são **invariantes**.

O silêncio é `Mentirosa`, que soma em vez de subtrair. A assinatura está perfeita.

## Quando por dentro é tudo diferente
Até aqui as duas versões falavam dos mesmos lugares. Em geral não é assim. Uma pilha guarda uma sequência, e um saco guarda itens sem ordem nenhuma. Como comparar as promessas de uma com as da outra?

A resposta de Liskov e Wing é a **função de abstração**: uma função $A$ que leva cada estado interno de quem substitui ao estado que o cliente do tipo geral enxerga. A pilha $[a, b, a]$ vira o saco com dois $a$ e um $b$. As condições continuam as mesmas, lidas através de $A$ [@liskov1994, p. 1823]:

$$ \mathrm{pre}_1(A(s)) \Rightarrow \mathrm{pre}_2(s) \qquad\text{e}\qquad \mathrm{pre}_1(A(s)) \wedge \mathrm{pos}_2(s, t) \Rightarrow \mathrm{pos}_1(A(s), A(t)) $$

A demonstração do teorema se repete passo a passo, trocando $s$ e $t$ por $A(s)$ e $A(t)$ onde se fala do tipo geral. Em figura: agir e depois olhar através de $A$ precisa dar em algo que o tipo geral permitiria a quem olhou antes de agir.

Isso também pode ser percorrido. O programa toma sequências de até três itens, aplica uma operação e confere, através de `saco`, se o resultado é um dos que o saco permite.

```python rodar
from collections import Counter
from itertools import product


def saco(guardados):
    return Counter(guardados)


def cumpre_saco(antes, passo, valor, depois, saiu):
    if passo == "guardar":
        return saco(depois) == saco(antes) + Counter([valor])
    return saco(depois) + Counter([saiu]) == saco(antes)


def pilha(guardados, passo, valor):
    if passo == "guardar":
        return guardados + (valor,), None
    return guardados[:-1], guardados[-1]


def fila(guardados, passo, valor):
    if passo == "guardar":
        return guardados + (valor,), None
    return guardados[1:], guardados[0]


def sem_repetir(guardados, passo, valor):
    if passo == "guardar" and valor in guardados:
        return guardados, None
    return pilha(guardados, passo, valor)


def primeira_falha(versao):
    for n in range(4):
        for antes in product("ab", repeat=n):
            for passo, valor in [("guardar", "a"), ("tirar", None)]:
                if passo == "tirar" and not antes:
                    continue
                depois, saiu = versao(antes, passo, valor)
                if not cumpre_saco(antes, passo, valor, depois, saiu):
                    return f"falha em {antes} ao {passo} {valor}"
    return "cumpre o saco em todos os casos"


for versao in [pilha, fila, sem_repetir]:
    print(f"{versao.__name__}: {primeira_falha(versao)}")
```

Pilha e fila cumprem o saco, embora discordem entre si em quase tudo. O contrato do saco só diz que sai *algum* item dos que estavam lá. A terceira versão descarta repetidos, e o contraexemplo é o menor possível: já havia um `a`, guardou-se outro, e o saco esperava dois.

A função de abstração tem um uso que dispensa matemática. **Se você não consegue dizer como o estado da subclasse aparece para quem conhece só a classe geral, a relação de herança ainda não foi pensada.** Leavens e Naumann observam que ela não faz parte da essência da substituição: some quando se olha apenas o comportamento observável [@leavens2015, p. 5]. Como instrumento para conferir um caso concreto, continua sendo o mais direto.

## Quem precisa cumprir, e quem escapa
Em 1994, a relação era exigida entre cada tipo e o tipo imediatamente acima. Leavens e Naumann mostram que, para o raciocínio do cliente, o que importa são as classes das quais se criam objetos. Uma interface intermediária pode ter uma especificação que não combina com a de cima, desde que a classe concreta cumpra as duas [@leavens2015, p. 10-11]. Eles próprios lembram um bom motivo para exigir de todos: quem lê só a interface do meio tira conclusões incompletas [@leavens2015, p. 11-12].

Há também uma forma de escapar da regra pela letra. Uma especificação pode dizer "se este objeto for exatamente da classe `Celula`, então...". A subclasse nunca é exatamente aquela classe, logo nada é exigido dela, e a condição fica satisfeita por falta de casos. O exemplo dos autores faz uma célula herdeira guardar o dobro do que recebeu [@leavens2015, p. 38-39]. Está formalmente correto e avisa quem usa: esta promessa não vale para subclasses. É mais honesto do que o silêncio, e deixa claro que ali a herança serve para reaproveitar código.

## A linha que os resumos perdem: a história
As condições sobre pré e pós olham uma chamada por vez. Falta o que se prova olhando dois momentos. Se um tipo não tem nenhuma operação que altere o percurso, o cliente pode ler o total agora e confiar nele daqui a pouco.

```python rodar
class Percurso:
    def __init__(self, pontos):
        self._pontos = list(pontos)

    def ponto(self, i):
        return self._pontos[i]

    def quantos(self):
        return len(self._pontos)


class PercursoEditavel(Percurso):
    def pular(self, nome):
        self._pontos.remove(nome)


def imprimir_placa(percurso, no_meio=lambda: None):
    total = percurso.quantos()
    no_meio()
    return [percurso.ponto(i) for i in range(total)]


linha = PercursoEditavel(["escola", "hospital", "feira"])
print("sozinho:", imprimir_placa(linha))
try:
    imprimir_placa(linha, no_meio=lambda: linha.pular("hospital"))
except IndexError as erro:
    print("com outra pessoa editando:", erro)
```

```svg alt="Em cima, um percurso com três pontos que nunca muda. Embaixo, o mesmo percurso perde o hospital depois da chamada pular e fica com dois pontos" legenda="Cada método herdado continua certo, visto sozinho. O que se perdeu foi uma promessa sobre dois momentos: o total lido antes ainda vale depois."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Percurso: o que se vê uma vez vale sempre</text><path d="M30 56H270" stroke="#6aaeff" stroke-width="3"/><circle cx="40" cy="56" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="34" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">escola</text><circle cx="160" cy="56" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="160" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">hospital</text><circle cx="280" cy="56" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="280" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">feira</text><text x="330" y="60" font-size="15" fill="#a9b7c6" text-anchor="middle">3 pontos</text><path d="M8 104H392" stroke="#a9b7c6" stroke-width="1.5"/><text x="12" y="130" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">PercursoEditavel: um método a mais</text><path d="M30 162H270" stroke="#c084fc" stroke-width="3"/><circle cx="40" cy="162" r="9" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="34" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">escola</text><circle cx="160" cy="162" r="9" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="160" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">hospital</text><circle cx="280" cy="162" r="9" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="280" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">feira</text><text x="330" y="166" font-size="15" fill="#a9b7c6" text-anchor="middle">3 pontos</text><path d="M160.0 196.0L160.0 217.0" stroke="#fb8b8b" stroke-width="2.5" fill="none" /><path d="M0 -5.5L10 0L0 5.5z" fill="#fb8b8b" transform="translate(160.0 217.0) rotate(90.0)"/><text x="172" y="217" font-size="15" fill="#fb8b8b" text-anchor="start">pular</text><path d="M30 246H150" stroke="#c084fc" stroke-width="3"/><circle cx="40" cy="246" r="9" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="34" y="274" font-size="15" fill="#e6edf3" text-anchor="middle">escola</text><circle cx="160" cy="246" r="9" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="160" y="274" font-size="15" fill="#e6edf3" text-anchor="middle">feira</text><text x="330" y="250" font-size="15" fill="#fb8b8b" text-anchor="middle">2 pontos</text></svg>
```

`PercursoEditavel` não alterou nenhum método herdado. `ponto` e `quantos` são os mesmos, e um teste que percorra os contratos deles passa. O que quebrou a placa foi um método *a mais*, chamado por alguém que tinha outra referência ao mesmo objeto.

Liskov e Wing chamam de propriedade histórica aquela que vale entre dois estados quaisquer da vida do objeto, e pedem que o tipo a declare em uma cláusula própria. A do nosso percurso seria: "em quaisquer dois momentos, os pontos são os mesmos". O subtipo precisa manter essa cláusula, inclusive com seus métodos novos [@liskov1994, p. 1823]. Com essa ferramenta, elas recusam relações que os trabalhos anteriores aceitavam [@liskov1994, p. 1838].

Há outro exemplo delas que surpreende. Uma janela na tela só se move para cima e para a direita, porque a operação exige deslocamento positivo. Uma subclasse aceita qualquer direção. Ela **exige menos**, o que a regra da pré-condição permite. Mas o cliente podia deduzir que janelas nunca descem, e isso deixou de ser verdade [@liskov1994, p. 1829]. Exigir menos é seguro para a chamada e pode não ser para a história. O resumo da aula, "não pode exigir mais nem entregar menos", precisa desta nota: *entregar* inclui o que se promete sobre o tempo.

Nem todos concordam com o rigor. Liskov e Wing contam que Dhara e Leavens aceitavam que um par mutável fosse subtipo de um par imutável, desde que nenhum objeto fosse visto ao mesmo tempo pelos dois tipos [@liskov1994, p. 1838]. Sem outra referência, ninguém percebe a mudança. É uma condição real em programas que não compartilham objetos, e difícil de garantir nos que compartilham.

## Deixar a porta aberta de propósito
Se a especificação manda na troca, dá para escrevê-la pensando em quem virá. O tipo mais geral deve dizer menos. Liskov e Wing usam uma sacola com a operação "tirar um elemento", sem dizer qual. Essa indecisão permite que pilha e fila sejam subtipos dela, cada uma decidindo do seu jeito [@liskov1994, p. 1833]. Quando não existe um tipo comum honesto, elas criam um que ninguém implementa, só com o que todos cumprem [@liskov1994, p. 1835].

Para a bilheteria, a frase mais aberta seria: "vender tira *pelo menos* `quantos` lugares, e devolve quantos restam". Com ela, `DePares` passa. O preço cai sobre quem usa: ninguém mais pode calcular os lugares restantes por conta própria, só perguntar. **Toda liberdade dada a quem substitui é uma certeza retirada de quem usa.** Escolher o ponto é projeto, e nenhum teste escolhe por você.

# quebre
## O que se encontra em código real
```svg alt="Barras: exige mais, 1.242; sem classificação, 556; igual, 351; mudança pequena, 193; exige menos, 40" legenda="Dados de Dietrich e colegas, tabela 7. A barra vermelha é a única que quebra a troca. Os números contam só métodos em que algum contrato foi detectado."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Contratos em métodos sobrescritos</text><text x="12" y="54" font-size="15" fill="#e6edf3" text-anchor="start">exige mais do que o original</text><rect x="12" y="60" width="310" height="14" rx="3" fill="#fb8b8b"/><text x="330.0" y="73" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">1.242</text><text x="12" y="98" font-size="15" fill="#e6edf3" text-anchor="start">sem classificação</text><rect x="12" y="104" width="139" height="14" rx="3" fill="#a9b7c6"/><text x="158.77616747181963" y="117" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">556</text><text x="12" y="142" font-size="15" fill="#e6edf3" text-anchor="start">igual</text><rect x="12" y="148" width="88" height="14" rx="3" fill="#6aaeff"/><text x="107.6086956521739" y="161" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">351</text><text x="12" y="186" font-size="15" fill="#e6edf3" text-anchor="start">mudança pequena</text><rect x="12" y="192" width="48" height="14" rx="3" fill="#6aaeff"/><text x="68.17230273752013" y="205" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">193</text><text x="12" y="230" font-size="15" fill="#e6edf3" text-anchor="start">exige menos do que o original</text><rect x="12" y="236" width="10" height="14" rx="3" fill="#34d399"/><text x="29.98389694041868" y="249" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">40</text></svg>
```

| Estudo | Material | Achado |
|---|---|---|
| Pradel e Gross, 2013 | classes Java muito usadas | cerca de 30% das testadas travavam no lugar da superclasse |
| Dietrich e outros, 2017 | 200 projetos do Maven Central | 1.242 casos de exigência maior em método sobrescrito |
| Maddox e outros, 2018 | mais de 20 milhões de classes Java | só 8% a 24% dos pares com efeitos tinham os mesmos efeitos |
| Ferreira e outros, 2024 | 2.390 aplicativos Android | 232 de 610 registros com exigência maior |

Os números impressionam e medem coisas diferentes. Leia cada um pelo que conta.

**Pradel e Gross** geraram testes automáticos que usam a superclasse e a subclasse do mesmo modo e avisam quando a subclasse faz algo que a outra nunca faz. O número de 30% é de classes que travam [@pradel2013]. Só tivemos acesso ao resumo.

**Dietrich e colegas** compararam os contratos detectáveis nos métodos sobrescritos. Entre os 2.382 registros, 1.242 exigem mais do que o original, e 40 exigem menos [@dietrich2017, p. 9:18]. São 52% do total, ou 68% dos que a ferramenta conseguiu classificar. Só que o universo é o dos métodos com algum contrato reconhecível, quase sempre uma exceção lançada quando o argumento não serve. Um método sem contrato escrito não aparece. Os autores avisam que a análise é mecânica e não avalia o impacto [@dietrich2017, p. 9:20]. Mesmo assim, os exemplos são concretos: no Hibernate, a classe base aceita qualquer deslocamento, e a subclasse para um banco específico recusa os negativos, sem que a documentação da base avise [@dietrich2017, p. 9:18-19].

**Maddox, Long e Rajan** compararam efeitos: exceções, travas, entrada e saída, chamadas. A maioria dos pares difere [@maddox2018, p. 1]. Efeito diferente ainda não é violação. Por isso eles leram amostras à mão. Em 20 pares nos quais a subclasse lançava `UnsupportedOperationException`, os 20 quebravam a substituição [@maddox2018, p. 5]. Em 50 pares com mais entrada e saída na subclasse, 37 tinham alguma violação [@maddox2018, p. 8]. As amostras foram sorteadas dentro de categorias suspeitas, então nenhuma dessas proporções vale para o conjunto.

**Ferreira, Mendes e Ferreira** repetiram o desenho de Dietrich em aplicativos Android, com Java e Kotlin. Exigir mais voltou a ser o tipo de violação mais comum, com 232 de 610 registros, 38% [@ferreira2024, p. 10]. É a confirmação mais próxima de uma replicação que encontramos.

O padrão comum entre os estudos é útil para quem revisa: **a violação típica é uma recusa a mais na entrada.** Ela pode nascer de boa intenção, como a `DePares` que levanta `ValueError`. Quando a recusa é porque a subclasse não tem o que fazer com aquela operação, o defeito costuma estar no tamanho do contrato, que é o tema da aula [aula:interfacepequena].

## A mesma regra, com o tempo no lugar da herança
A versão nova de uma biblioteca ocupa o lugar da antiga na vida de quem a usa. Dietrich e colegas aplicaram a mesma classificação a versões vizinhas. O retrato muda: 652.395 contratos ficaram iguais, 12.675 passaram a exigir menos, 2.777 passaram a exigir mais e 7 passaram a garantir menos [@dietrich2017, p. 9:18]. A direção segura é mais de quatro vezes mais comum do que a perigosa, o inverso do que se viu na herança.

A comparação entre as duas tabelas é da aula e pede cuidado, porque os universos são diferentes. Uma explicação plausível é que quem publica uma versão nova sabe que tem clientes, e quem escreve uma subclasse muitas vezes só pensa no caso dela. A exceção ensina: uma biblioteca de registro muito usada retirou, em uma versão de correção, a garantia de nunca devolver nulo [@dietrich2017, p. 9:18]. O número da versão dizia "nada mudou", e o contrato tinha mudado.

## Por que tanta violação e tão pouca queda
Se há tantas, por que os sistemas não caem todo dia? Os estudos sugerem três respostas.

A primeira: muita herança não é usada para substituir. Tempero, Yang e Noble analisaram 93 sistemas Java e concluíram que pelo menos dois terços das relações de herança são, em algum lugar, usadas como subtipo [@tempero2013, p. 15]. O outro terço, aproximadamente, não chega a trocar nada. Brekelmans repetiu o estudo em uma dissertação de mestrado, com 86 sistemas Java e 83 em C#. Em Java, os resultados foram parecidos; em C#, os padrões de herança foram menos usados [@brekelmans2014, p. 1].

A segunda: a violação está lá e ainda não foi chamada. Na amostra de Maddox, só em um caso o cliente verificava a classe antes de chamar, para se proteger. Os autores leem isso como sinal de defeitos adormecidos [@maddox2018, p. 5].

A terceira: ninguém escreveu a promessa. Os mesmos autores não encontraram, nos pares que leram, documentação alguma sobre uso seguro por várias linhas de execução, embora em 15 de 50 a subclasse tivesse perdido a proteção que a superclasse tinha [@maddox2018, p. 6-7]. Sem a frase escrita, cada lado tem razão.

## O monitor que esconde o erro
Uma equipe decide verificar contratos durante a execução. Para respeitar a substituição, ela junta as pré-condições da base e da filha com "ou". Parece a tradução correta da regra, porque a combinação sempre exige menos do que cada uma.

```python rodar
def base_pre(a):
    return a > 0


def filha_pre(a):
    return a > 10


def junta(a):
    if base_pre(a) or filha_pre(a):
        return "passou"
    return "culpa de quem chamou"


def compara(a):
    if not base_pre(a):
        return "culpa de quem chamou"
    if not filha_pre(a):
        return "culpa de quem escreveu a herança"
    return "passou"


for a in [-1, 5, 20]:
    print(f"{a}: junta diz {junta(a)!r}; compara diz {compara(a)!r}")
```

Com o valor 5, a chamada é legítima pelo contrato da base e proibida pelo da filha. O monitor que junta deixa passar: o erro de quem escreveu a herança sumiu, e o valor 5 segue para dentro de um código que contava com mais de 10. Vai explodir adiante, com a culpa apontando para outra pessoa. O exemplo é de Findler, Latendresse e Felleisen, que examinaram quatro ferramentas da época e mostraram o problema nelas [@findler2001, p. 2-3]. A saída deles é tratar o caso como um terceiro tipo de falha, o de hierarquia, e nomear quem declarou a relação [@findler2001, p. 4].

A discussão continua atual em qualquer linguagem que verifique dados na fronteira. Juntar regras de modo que tudo passe é diferente de conferir que elas combinam.

## Até onde vai a ajuda dos tipos
Khan e colegas pegaram os defeitos públicos já corrigidos de 210 projetos Python, voltaram à versão anterior ao conserto, acrescentaram anotações e rodaram o mypy. Ele teria evitado 15% dos que eram correções, ou 11% de todos [@khan2022, p. 2]. O estudo não separa violações de substituição, então o número serve só como ordem de grandeza do que a verificação de tipos alcança em Python. Os autores o consideram um piso, já que defeitos pegos antes de publicar não entram na conta.

E mesmo a metade que os tipos prometem cobrir pode ter buracos. Amin e Tate mostraram programas curtos que, em Java e em Scala, transformam um valor de um tipo em outro sem conversão explícita, por uma interação entre tipos genéricos e o valor nulo. A falha estava lá havia 12 anos, em linguagens estudadas formalmente muitas vezes [@amin2016, p. 1 e 10]. É raro topar com ela por acaso. A lição para esta aula é modesta: "o compilador garante" é uma frase sobre a teoria do compilador.

## Testes de contrato, na prática
A ferramenta do dia a dia continua sendo a da aula: a mesma bateria contra cada versão. Entrevistas com 30 pessoas experientes em testes de propriedades, em uma única empresa financeira, mostram que comparar com uma implementação de referência foi o tipo de propriedade mais usado, por 17 delas [@goldstein2024, p. 6]. A razão é a dificuldade que esta aula repete: escrever a especificação dá trabalho, e o original já é uma. O custo é que os defeitos do original viram parte do combinado.

Quando uma das versões é um serviço de fora, a bateria não precisa rodar a cada alteração do seu código. Fowler sugere seguir o ritmo das mudanças do serviço, muitas vezes uma vez por dia, e tratar a falha como um aviso para conversar, sem parar a entrega [@fowler2011]. É assim que o dublê da aula [aula:inverter] deixa de concordar com tudo.

## Quem conhece a promessa é quem vai ser substituído
O original serve de referência para testar a versão nova. Quase sempre há uma pessoa que é o original: ela sabe o que ninguém escreveu. E a ela se pede que ajude a tornar o próprio trabalho dispensável. O instituto de meteorologia desta cena, com pessoas e números, é fictício.

Rufino mantém há onze anos o serviço que lê 180 medidores de chuva. A equipe de Anaí escreveu outro, mais rápido, para entrar em junho. Clóvis, o diretor, escreve a Rufino: "preciso que você documente o comportamento atual até sexta". Rufino manda quatro linhas.

O serviço novo passa em todos os testes feitos com as quatro linhas. Os dois rodam juntos por precaução. Na primeira semana de chuva, nove medidores ficam sem sinal. O antigo responde `-1`, que quer dizer "não sei". O novo responde `0`, que quer dizer "não choveu". Se só o novo estivesse no ar, três bairros sob temporal apareceriam secos no mapa de alerta.

"Você escondeu isso", diz Anaí. "Todo mundo sabe que é menos um", diz Rufino.

### Má vontade é a primeira hipótese, e talvez a pior
As duas frases podem ser sinceras. Para Rufino, o `-1` deixou de ser um detalhe há dez anos. Ele não o omitiu; nem lhe ocorreu que alguém não soubesse. Para Anaí, quatro linhas em resposta a um pedido oficial são um recado.

Há ainda o que Rufino não disse, porque ninguém perguntou: o que acontece com ele em julho? Clóvis não sabe. Pensou no assunto e resolveu falar quando tivesse a resposta. Rufino soube, pelo silêncio, que não havia resposta.

Gabriel Szulanski estudou 122 transferências de boas práticas dentro de oito empresas. O costume é culpar a motivação. O que mais travava era outra coisa: quem recebia não tinha base para absorver, ninguém sabia dizer ao certo **por que** aquilo funcionava, e a relação entre os dois lados era penosa [@szulanski1996]. Lemos o resumo. Ali se transferia uma prática que continuaria existindo na origem. Aqui, a origem vai ser desligada, e a motivação pode pesar mais do que o estudo sugere. Mesmo assim, ele muda a ordem das perguntas. Antes de "por que ele não quer?", vem "que pergunta faria aparecer o que ele nem sabe que sabe?".

### Do interrogatório à lista
Pedir "documente o comportamento" não ajuda, porque o que falta é invisível para quem escreve. Anaí troca o pedido. Leva a Rufino os casos em que os dois serviços discordaram e pergunta, um por um: isto é promessa, defeito ou acaso?

Em duas semanas, são 23 diferenças:

| O que Rufino diz | Quantas | O que se faz |
|---|---|---|
| promessa, e alguém depende dela | 14 | vira teste de contrato |
| defeito antigo, que os usuários aprenderam a contornar | 6 | conserta e **avisa**, porque alguém conta com ele |
| "nunca entendi por quê" | 3 | pergunta a quem usa, antes de escolher |

As seis do meio são a armadilha desta aula. Copiar o original com os defeitos seria mais seguro para a data. Consertar sem avisar quebraria quem se adaptou.

Clóvis tem duas opções razoáveis. Manter junho e aceitar as 14 promessas já testadas, com três perguntas abertas na estação das chuvas. Ou rodar os dois serviços até agosto, com o custo das máquinas em dobro e uma equipe vigiando a comparação. Ele escolhe agosto. A equipe de Anaí perde a comemoração de junho e fica dois meses sem começar o projeto seguinte. E ele faz, tarde, o que devia ter vindo antes do pedido: diz a Rufino o que está decidido sobre o cargo dele, e o que não está.

::: exercicio Peça o que só ele sabe
Você precisa que uma pessoa ajude a escrever os testes do sistema que vai substituir o dela. O futuro dela não está decidido. Escreva o pedido, em até sete frases.
:::
::: solucao
Uma versão: "Rufino, o serviço novo discordou do seu em 23 casos, e eu não sei julgar nenhum sozinha. Queria passar um por um com você: é promessa, é defeito ou é acaso? São quatro encontros de uma hora, e a lista sai com os nossos dois nomes. Sei que estou pedindo ajuda para desligar o que você construiu. Perguntei ao Clóvis o que acontece com a sua função em julho, e ele ainda não decidiu; combinei que ele fala com você até quarta, mesmo que seja para dizer isso. Se preferir ouvir isso dele antes de começarmos, eu espero. O que você acha que eu ainda não perguntei?"

**Correção, de 0 a 5.** Traz casos concretos, em vez de pedir "a documentação" (1). Dá crédito e diz o tamanho do trabalho (1). Diz com franqueza o que o pedido significa para a pessoa (1). Não promete o que não pode: separa o decidido do que falta decidir, e diz quem responde (1). Deixa espaço para esperar e para o que você não viu (1). "Sua experiência é muito importante para nós", sem mais nada, vale zero.
:::

**Um degrau acima.** Uma principal põe no plano da troca uma linha para o que só existe na cabeça de alguém, com tempo e dono, como põe as máquinas. Clóvis precisa ver a sequência do que fez. Pediu a um homem que descrevesse o próprio substituto, até sexta, sem lhe dizer o que viria depois. As quatro linhas foram uma resposta proporcional ao pedido. Os três bairros secos no mapa quase foram o preço.

# agora
## Exercícios, do primeiro ao de qualificação
::: exercicio Pode ou não pode
O combinado de `buscar(codigo)` é: "recebe um código com 6 dígitos, devolve o livro ou `None`, em até 1 segundo". Diga se cada mudança permite a troca. (a) Aceita também códigos com 13 dígitos. (b) Levanta erro quando não acha. (c) Nunca devolve `None`, porque compra o livro na hora. (d) Devolve em até 3 segundos. (e) Anota cada busca em um arquivo. (f) Exige que `entrar()` tenha sido chamado antes.
:::
::: solucao
(a) Pode: exige menos. (b) Não pode: exceção que o original não tinha. (c) Pela letra, pode: "o livro ou `None`" inclui "sempre o livro". Se a compra gasta dinheiro, o combinado estava incompleto, e a discussão certa é sobre ele. (d) Não pode, porque o prazo foi prometido. Se não tivesse sido, poderia, e muita gente reclamaria com razão de uma promessa que ninguém escreveu. (e) Pode, com a mesma ressalva de (c). (f) Não pode: é uma pré-condição nova, disfarçada de ordem de chamada.

Os casos (c) e (e) mostram o limite da teoria. Ela compara o que está escrito. Achar o que falta escrever é trabalho de conversa.
:::

::: exercicio O quadrado, de uma vez
Escreva um retângulo com `mudar_largura` e um quadrado que herda dele e mantém os lados iguais. Escreva dois contratos: um que promete só que a largura fica como pedida, e outro que promete também que a altura não muda. Rode os dois contra as duas classes.
:::
::: solucao
```python rodar
class Retangulo:
    def __init__(self, largura, altura):
        self.largura, self.altura = largura, altura

    def mudar_largura(self, valor):
        self.largura = valor


class Quadrado(Retangulo):
    def __init__(self, lado):
        super().__init__(lado, lado)

    def mudar_largura(self, valor):
        self.largura = self.altura = valor


def largura_obedece(forma):
    forma.mudar_largura(7)
    return forma.largura == 7


def altura_nao_muda(forma):
    antes = forma.altura
    forma.mudar_largura(antes + 3)
    return forma.altura == antes


contratos = {
    "só a largura": [largura_obedece],
    "lados independentes": [largura_obedece, altura_nao_muda],
}
for nome, regras in contratos.items():
    for criar in [lambda: Retangulo(2, 5), lambda: Quadrado(5)]:
        falhas = [r.__name__ for r in regras if not r(criar())]
        tipo = type(criar()).__name__
        print(f"{nome} | {tipo}: {falhas or 'cumpre'}")
```

A mesma classe cumpre um contrato e viola o outro. A pergunta "quadrado é um retângulo?" não tem resposta; "o quadrado cumpre *este* contrato?" tem. No artigo de 1996, a função que quebra é a que ajusta a largura e a altura e confia no produto. Ela supõe os lados independentes [@martin1996, p. 4-5]. Se ninguém nunca vai alterar a forma, o contrato perde as duas regras de mudança, e a questão desaparece.
:::

::: exercicio Um cache pode ocupar o lugar de um armazém?
Escreva o contrato de um cache como "ler devolve `None` ou o último valor guardado, nunca um valor antigo" e o de um armazém como "ler devolve o último valor guardado". Teste três classes: um dicionário, uma que só lembra da última chave e uma que atualiza com atraso. Qual contrato refina qual?
:::
::: solucao
```python rodar
class Memoria:
    def __init__(self):
        self.dados = {}

    def guardar(self, chave, valor):
        self.dados[chave] = valor

    def ler(self, chave):
        return self.dados.get(chave)


class QueEsquece(Memoria):
    def guardar(self, chave, valor):
        self.dados = {chave: valor}


class Atrasada(Memoria):
    def __init__(self):
        super().__init__()
        self.espera = {}

    def guardar(self, chave, valor):
        if chave in self.espera:
            self.dados[chave] = self.espera[chave]
        self.espera[chave] = valor


def nunca_mostra_velho(cache):
    ultimo = {}
    for chave, valor in [("a", 1), ("b", 2), ("a", 3), ("b", 4)]:
        cache.guardar(chave, valor)
        ultimo[chave] = valor
        lidos = [(cache.ler(c), v) for c, v in ultimo.items()]
        if any(lido not in (None, v) for lido, v in lidos):
            return False
    return True


def guarda_tudo(cache):
    cache.guardar("a", 1)
    cache.guardar("b", 2)
    return (cache.ler("a"), cache.ler("b")) == (1, 2)


for tipo in [Memoria, QueEsquece, Atrasada]:
    velho, tudo = nunca_mostra_velho(tipo()), guarda_tudo(tipo())
    print(f"{tipo.__name__}: cache {velho}, armazém {tudo}")
```

O armazém refina o cache: "o último valor" é um caso de "`None` ou o último valor". Todo armazém serve de cache, e o contrário falha. `QueEsquece` é um cache honesto. `Atrasada` não serve para nada dos dois: devolve valor antigo, a única coisa que os dois proíbem.

Aqui a pós-condição mais fraca é uma vantagem. Escrever "ou `None`" no contrato obriga quem usa a tratar a ausência, e é isso que deixa a porta aberta para descartar itens quando a memória acaba.
:::

::: exercicio Substituir duas vezes
Prove que, se $E_2$ refina $E_1$ e $E_3$ refina $E_2$, então $E_3$ refina $E_1$. Depois explique por que isso não garante que um objeto que passou nos testes de $E_2$ sirva no lugar de $E_1$.
:::
::: solucao
Pela definição, $E_2$ refina $E_1$ quando o conjunto dos programas que cumprem $E_2$ está contido no dos que cumprem $E_1$. Inclusão de conjuntos é transitiva, e acabou. Vale a pena fazer também pelas condições. Se $\mathrm{pre}_1 \Rightarrow \mathrm{pre}_2$ e $\mathrm{pre}_2 \Rightarrow \mathrm{pre}_3$, então $\mathrm{pre}_1 \Rightarrow \mathrm{pre}_3$. E, se valem $\mathrm{pre}_1$ e $\mathrm{pos}_3$, vale $\mathrm{pre}_2$, logo $\mathrm{pos}_2$, logo $\mathrm{pos}_1$.

A segunda parte: passar em testes não é cumprir. A transitividade é das especificações. Cada degrau de testes incompletos pode deixar passar um caso diferente, e em três degraus o último objeto pode falhar em algo que nenhum teste cobriu.
:::

::: exercicio Uma classe, dois contratos
Este caberia em uma prova de qualificação. Uma classe precisa cumprir $E_1$ e $E_2$ ao mesmo tempo. Defina
$E_\sqcup = (\mathrm{pre}_1 \vee \mathrm{pre}_2,\ (\mathrm{pre}_1 \Rightarrow \mathrm{pos}_1) \wedge (\mathrm{pre}_2 \Rightarrow \mathrm{pos}_2))$,
com as pré-condições avaliadas no estado inicial. (i) Prove que um programa cumpre $E_\sqcup$ se, e somente se, cumpre $E_1$ e $E_2$. (ii) Conclua que $E_\sqcup$ é a menos exigente das especificações que refinam as duas. (iii) Mostre que $E_\sqcup$ pode ser impossível de cumprir mesmo quando $E_1$ e $E_2$, sozinhas, são possíveis.
:::
::: solucao
**(i)** Suponha que $P$ cumpre $E_1$ e $E_2$, e que $\mathrm{pre}_1(s) \vee \mathrm{pre}_2(s)$. Alguma das duas vale, e então $P$ termina, em um certo $t$. Se vale $\mathrm{pre}_1(s)$, vale $\mathrm{pos}_1(s,t)$; o mesmo para 2. São as duas implicações, logo $P$ cumpre $E_\sqcup$. Na volta, suponha que $P$ cumpre $E_\sqcup$ e que $\mathrm{pre}_1(s)$. A disjunção vale, $P$ termina em $t$, e a primeira implicação dá $\mathrm{pos}_1(s,t)$. Logo $P$ cumpre $E_1$. Por simetria, cumpre $E_2$.

**(ii)** Por (i), os programas que cumprem $E_\sqcup$ são exatamente a interseção dos que cumprem $E_1$ com os que cumprem $E_2$. Uma especificação $E$ refina as duas quando os programas dela estão contidos em ambos os conjuntos, ou seja, na interseção, ou seja, quando refina $E_\sqcup$. Então $E_\sqcup$ refina as duas e é refinada por qualquer outra que o faça.

**(iii)** Sejam $E_1$ = "sempre se pode chamar, e o resultado é 0" e $E_2$ = "sempre se pode chamar, e o resultado é 1". Cada uma é possível. Juntas pedem $0 = 1$. O exemplo é de Leavens e Naumann [@leavens2015, p. 46], que também mostram que essa construção é o que linguagens como a JML fazem quando a subclasse herda a especificação da superclasse [@leavens2015, p. 12].

O item (iii) aparece na vida real quando uma classe implementa duas interfaces que se contradizem. Nenhum teste isolado de cada interface está errado. O que não existe é a classe.
:::

## Um roteiro de pesquisa pequeno
**Pergunta.** Quantas classes da biblioteca padrão do Python, registradas como `Mapping` ou `Sequence`, discordam de `dict` ou de `list` em alguma operação comum?

**Método.** Liste as classes que o módulo `collections.abc` reconhece. Para cada par, gere roteiros de operações permitidas pela documentação do tipo abstrato, em fases, como mostrou a simulação, com semente fixa. Compare resultados e exceções. Reduza cada desacordo ao menor roteiro e classifique à mão: violação do que está documentado, promessa que ninguém escreveu ou diferença anunciada.

**O que se mede.** Desacordos por classe, tamanho do menor roteiro e quantos já estão descritos na documentação.

**Ameaças à validade.** A referência é uma implementação e pode ter peculiaridades que ninguém prometeu. O gerador define o que pode ser achado. A classificação manual depende de quem lê; peça a uma segunda pessoa para classificar uma parte e relate a concordância. A biblioteca padrão é mais cuidada do que a média dos projetos.

**O que já seria um resultado.** Uma lista de promessas não escritas em que muitas classes divergem. Ela serve de proposta de melhoria para a documentação.

# lembrar
## Onde pessoas sérias discordam
::: debate A subclasse deve herdar o contrato ou responder por ele?
**Herdar.** Na JML, a especificação efetiva da subclasse é a combinação da sua com as herdadas, a construção do último exercício. Assim a substituição fica garantida por definição, e a implementação é que precisa dar conta [@leavens2015, p. 12].

**Responder.** Findler e colegas defendem que combinar em silêncio esconde o engano de quem escreveu uma condição mais dura. A ferramenta deve comparar as duas e acusar a hierarquia [@findler2001, p. 2-4].

**Quando cada lado tem razão.** Para *provar* um programa, a combinação é confortável: se a implementação não cumprir, a prova falha e ninguém é enganado. Para *monitorar* um programa em execução, só se vê o caso que aconteceu, e a combinação apaga justamente a pista. Os dois grupos resolvem problemas diferentes com a mesma fórmula.
:::

::: debate Uma relação tão exigente serve para alguma coisa?
As próprias autoras levantam a objeção: o requisito é forte e poderia descartar relações úteis. Depois de examinar exemplos, concluem que ele captura o que as pessoas querem de uma hierarquia, com algumas surpresas [@liskov1994, p. 1830]. Os dados dos anos seguintes mostram muito código real fora da regra. Há duas leituras. Uma diz que a regra é boa e a prática é ruim. A outra diz que os contratos que as pessoas têm na cabeça são mais frouxos do que os que os pesquisadores inferem do código da superclasse. Os estudos que lemos não separam as duas, porque nenhum perguntou aos autores do código qual era a promessa.
:::

## O que ainda está em aberto
| Pergunta | Como investigar | Dado | Ameaça principal |
|---|---|---|---|
| Como falar da história de uma interface sem conhecer o estado de quem a implementa? | métodos de prova baseados na sequência de chamadas | bibliotecas de coleções | esforço de especificar |
| Quantas violações detectadas viram defeito? | seguir cada caso até um relato ou correção | projetos com histórico de defeitos | muitos defeitos nunca são relatados |
| O que as pessoas prometem quando sobrescrevem um método? | entrevistar quem escreveu os pares que divergem | os pares publicados por Dietrich e por Maddox | memória de decisões antigas |
| Como avaliar se um gerador de casos cobre o contrato? | medir quais situações da pré-condição foram exercitadas | testes de propriedades existentes | cobrir situações não é cobrir erros |

A primeira linha está ativa. A tese de Jinting Bian, defendida em Leiden em 2024, parte da dificuldade de verificar métodos do Java que recebem uma interface como parâmetro, e propõe descrever um objeto pela história de chamadas e retornos [@bian2024]. O trabalho seguinte, de 2026, define a substituição como uma relação entre conjuntos de histórias e propõe um método de prova para ela [@bian2026]. Lemos os resumos dos dois. A ideia conversa com o percurso editável: se o tipo é o conjunto das histórias possíveis, um método a mais que altera o objeto cria histórias que o original não tinha.

A última linha vem das entrevistas sobre testes de propriedades, nas quais avaliar a eficácia dos testes e escrever geradores foram as fraquezas relatadas [@goldstein2024, p. 1].

O teorema desta aula também tem uma fronteira que convém lembrar. Leavens e Naumann deixaram a concorrência de fora do modelo [@leavens2015, p. 4]. Com várias linhas de execução, o estado pode mudar entre a verificação da pré-condição e a chamada, e "vale antes" deixa de ter um sentido único. A aula [aula:corrida] mostra esse intervalo aberto.

**O que mudaria a conclusão desta aula.** A parte lógica não depende de dados: ela muda só se mudar a definição de troca. A recomendação prática depende. Se um estudo seguisse milhares de violações e mostrasse que quase nenhuma vira defeito, faria sentido gastar menos com testes de contrato e mais com documentação. Se mostrasse que a maioria dos defeitos vem de promessas não escritas, a prioridade seria a mesma por outro motivo.

## O que levar para a próxima revisão
Diante de uma classe que vai ocupar o lugar de outra, quatro perguntas:

1. Qual é a frase do combinado, e onde ela está escrita?
2. Existe uma chamada que a original aceitava e esta recusa?
3. Existe uma resposta que esta dá e a original nunca daria?
4. O que se podia supor entre uma chamada e outra ainda vale?

As três últimas perguntas são o teorema em português. A primeira é a que mais falta.
