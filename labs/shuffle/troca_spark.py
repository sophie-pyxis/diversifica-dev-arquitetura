from pyspark.sql import SparkSession
from pyspark.sql import functions as F

mapas = [["Belém", "Belém", "Cuiabá", "Belém"], ["Cuiabá", "Belém", "Cuiabá", "Cuiabá"]]
spark = (
    SparkSession.builder.master("local[2]")
    .config("spark.sql.shuffle.partitions", "2")
    .config("spark.sql.adaptive.enabled", "false")
    .getOrCreate()
)
cidades = F.array(*[F.lit(cidade) for linhas in mapas for cidade in linhas])
origem = spark.range(0, 8, 1, 2).select(cidades[F.col("id")].alias("cidade"))
contagem = origem.groupBy("cidade").count()
contagem.explain()
contagem.withColumn("destino", F.spark_partition_id()).orderBy("cidade").show()
spark.stop()
