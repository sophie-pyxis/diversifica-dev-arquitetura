plano = """
HashAggregate(keys=[cidade], functions=[sum(valor)])
+- Exchange hashpartitioning(cidade, 200)
   +- HashAggregate(keys=[cidade], functions=[partial_sum(valor)])
      +- Filter (valor > 20)
         +- FileScan parquet [cidade,valor] PushedFilters: [GreaterThan(valor,20)]
"""
passos = [linha.strip(" +-") for linha in plano.strip().splitlines()]
for ordem, passo in enumerate(reversed(passos), 1):
    print(ordem, passo.split("(")[0].split()[0])
trocas = sum(passo.startswith("Exchange") for passo in passos)
print(f"trocas: {trocas}, estágios: {trocas + 1}")
