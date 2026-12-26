from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.master("local[2]").appName("plan").getOrCreate()
rows = [("Leeds", 40), ("Cardiff", 15), ("Leeds", 100), ("Cardiff", 30)]
spark.createDataFrame(rows, "city string, amount int").write.mode("overwrite").parquet("sales")
sales = spark.read.parquet("sales")
total = sales.filter("amount > 20").groupBy("city").agg(F.sum("amount").alias("sum"))
total.explain()
print(sorted(tuple(row) for row in total.collect()))
total.explain()
spark.stop()
