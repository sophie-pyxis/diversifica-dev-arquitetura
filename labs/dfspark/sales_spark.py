from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

Path("sales.csv").write_text("city,amount\nLeeds,40\nCardiff,15\nLeeds,100\nCardiff,30\n")
spark = SparkSession.builder.master("local[2]").appName("sales").getOrCreate()
sales = spark.read.csv("sales.csv", header=True, inferSchema=True)
sales.printSchema()
large = sales.filter("amount >= 20")
summary = large.groupBy("city").agg(F.sum("amount").alias("total")).orderBy("city")
summary.write.mode("overwrite").parquet("summary")
spark.read.parquet("summary").show()
spark.stop()
