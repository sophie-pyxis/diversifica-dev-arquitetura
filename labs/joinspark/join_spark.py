from pyspark.sql import SparkSession

spark = SparkSession.builder.master("local[2]").appName("join").getOrCreate()
sales = spark.range(0, 6000, 1, 3).selectExpr("id % 2 + 1 AS shop", "id % 1440 AS minute")
shops = spark.createDataFrame([(1, "Centre"), (2, "North")], "shop long, name string")
shifts = spark.range(24).selectExpr("id AS shift", "id * 60 AS start", "id * 60 + 60 AS finish")


def show(title, joined):
    print("==", title, joined.count(), "rows")
    joined.explain()


show("small side:", sales.join(shops, "shop"))
spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "-1")
show("broadcast off:", sales.join(shops, "shop"))
in_range = (sales.minute >= shifts.start) & (sales.minute < shifts.finish)
spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "10MB")
show("range:", sales.join(shifts, in_range))
by_hour = sales.selectExpr("*", "minute div 60 AS shift")
show("range with key:", by_hour.join(shifts, "shift"))
spark.stop()
