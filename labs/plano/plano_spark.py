from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.master("local[2]").appName("plano").getOrCreate()
linhas = [("Belém", 40), ("Natal", 15), ("Belém", 100), ("Natal", 30)]
spark.createDataFrame(linhas, "cidade string, valor int").write.mode("overwrite").parquet("vendas")
vendas = spark.read.parquet("vendas")
soma = vendas.filter("valor > 20").groupBy("cidade").agg(F.sum("valor").alias("total"))
soma.explain()
print(sorted(tuple(linha) for linha in soma.collect()))
soma.explain()
spark.stop()
