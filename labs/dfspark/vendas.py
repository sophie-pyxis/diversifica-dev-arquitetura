from pathlib import Path

import duckdb

Path("vendas.csv").write_text("cidade,valor\nBelém,40\nNatal,15\nBelém,100\nNatal,30\n")
vendas = duckdb.read_csv("vendas.csv")
print(vendas.columns, vendas.types)
grandes = vendas.filter("valor >= 20")
resumo = grandes.aggregate("cidade, sum(valor)::BIGINT AS total", "cidade")
resumo.order("cidade").write_parquet("resumo.parquet")
print(duckdb.read_parquet("resumo.parquet").fetchall())
