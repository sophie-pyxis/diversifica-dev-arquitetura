vendas = [[(1, 40), (2, 15)] * 20 for _ in range(3)]
lojas = {1: "Centro", 2: "Norte"}

copiadas = 0
juntas = []
for no_executor in vendas:
    copia = dict(lojas)
    copiadas += len(copia)
    juntas += [(copia[loja], valor) for loja, valor in no_executor]
trocadas = sum(map(len, vendas)) + len(lojas)
print(len(juntas), "vendas com nome, por exemplo", juntas[:2])
print(f"copiar a pequena: {copiadas} linhas na rede")
print(f"repartir as duas: até {trocadas} linhas na rede")
