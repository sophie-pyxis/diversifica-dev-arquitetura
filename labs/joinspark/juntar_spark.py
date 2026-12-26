from pyspark.sql import SparkSession

spark = SparkSession.builder.master("local[2]").appName("juntar").getOrCreate()
vendas = spark.range(0, 6000, 1, 3).selectExpr("id % 2 + 1 AS loja", "id % 1440 AS minuto")
lojas = spark.createDataFrame([(1, "Centro"), (2, "Norte")], "loja long, nome string")
turnos = spark.range(24).selectExpr("id AS turno", "id * 60 AS inicio", "id * 60 + 60 AS fim")


def mostrar(titulo, juncao):
    print("==", titulo, juncao.count(), "linhas")
    juncao.explain()


mostrar("lado pequeno:", vendas.join(lojas, "loja"))
spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "-1")
mostrar("difusão desligada:", vendas.join(lojas, "loja"))
intervalo = (vendas.minuto >= turnos.inicio) & (vendas.minuto < turnos.fim)
spark.conf.set("spark.sql.autoBroadcastJoinThreshold", "10MB")
mostrar("intervalo:", vendas.join(turnos, intervalo))
por_hora = vendas.selectExpr("*", "minuto div 60 AS turno")
mostrar("intervalo com chave:", por_hora.join(turnos, "turno"))
spark.stop()
