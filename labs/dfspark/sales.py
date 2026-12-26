from pathlib import Path

import duckdb

Path("sales.csv").write_text("city,amount\nLeeds,40\nCardiff,15\nLeeds,100\nCardiff,30\n")
sales = duckdb.read_csv("sales.csv")
print(sales.columns, sales.types)
large = sales.filter("amount >= 20")
summary = large.aggregate("city, sum(amount)::BIGINT AS total", "city")
summary.order("city").write_parquet("summary.parquet")
print(duckdb.read_parquet("summary.parquet").fetchall())
