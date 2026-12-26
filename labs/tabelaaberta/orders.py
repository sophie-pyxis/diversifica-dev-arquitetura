import duckdb
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

path = "lake/orders"
first = pa.table({"id": [1, 2], "amount": [50, 30]})
write_deltalake(path, first)
new = pa.table({"id": [3], "amount": [20]})
write_deltalake(path, new, mode="append")
table = DeltaTable(path)
table.delete("id = 2")
current = table.to_pyarrow_table(engine="datafusion").sort_by("id")
total = duckdb.sql("SELECT sum(amount) FROM current").fetchall()[0][0]
print(f"Version {table.version()}: {total} pounds")
past = DeltaTable(path, version=1)
old = past.to_pyarrow_table(engine="datafusion").sort_by("id")
print(f"Version 1: {old.num_rows} orders")
