import duckdb
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

caminho = "lago/pedidos"
primeiros = pa.table({"id": [1, 2], "valor": [50, 30]})
write_deltalake(caminho, primeiros)
novos = pa.table({"id": [3], "valor": [20]})
write_deltalake(caminho, novos, mode="append")
tabela = DeltaTable(caminho)
tabela.delete("id = 2")
atuais = tabela.to_pyarrow_table(engine="datafusion").sort_by("id")
soma = duckdb.sql("SELECT sum(valor) FROM atuais").fetchall()[0][0]
print(f"Versão {tabela.version()}: {soma} reais")
passado = DeltaTable(caminho, version=1)
antiga = passado.to_pyarrow_table(engine="datafusion").sort_by("id")
print(f"Versão 1: {antiga.num_rows} pedidos")
