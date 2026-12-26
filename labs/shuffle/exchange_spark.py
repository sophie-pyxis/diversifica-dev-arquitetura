from pyspark.sql import SparkSession
from pyspark.sql import functions as F

maps = [["Leeds", "Leeds", "York", "Leeds"], ["York", "Leeds", "York", "York"]]
spark = (
    SparkSession.builder.master("local[2]")
    .config("spark.sql.shuffle.partitions", "2")
    .config("spark.sql.adaptive.enabled", "false")
    .getOrCreate()
)
cities = F.array(*[F.lit(city) for rows in maps for city in rows])
source = spark.range(0, 8, 1, 2).select(cities[F.col("id")].alias("city"))
counts = source.groupBy("city").count()
counts.explain()
counts.withColumn("target", F.spark_partition_id()).orderBy("city").show()
spark.stop()
