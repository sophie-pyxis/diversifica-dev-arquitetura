from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

Path("vendas.csv").write_text("cidade,valor\nBelém,40\nNatal,15\nBelém,100\nNatal,30\n")
spark = SparkSession.builder.master("local[2]").appName("vendas").getOrCreate()
vendas = spark.read.csv("vendas.csv", header=True, inferSchema=True)
vendas.printSchema()
grandes = vendas.filter("valor >= 20")
resumo = grandes.groupBy("cidade").agg(F.sum("valor").alias("total")).orderBy("cidade")
resumo.write.mode("overwrite").parquet("resumo")
spark.read.parquet("resumo").show()
spark.stop()
