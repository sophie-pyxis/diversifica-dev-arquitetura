[Ler em português](laboratorios.pt-BR.md)

# Labs on your own computer

No lesson asks for a cloud account, a card, a login or a real key. The emulators listen on `127.0.0.1` only and use fake credentials.

| Cloud or platform | What we use | What it does not show |
|---|---|---|
| AWS | [moto](https://docs.getmoto.org/en/latest/docs/server_mode.html), in server mode | Latency, cost, quotas and full IAM evaluation |
| Azure | [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), for Blob, queue and table | Full Entra ID, private networking and performance |
| Google Cloud | [gcp-storage-emulator](https://pypi.org/project/gcp-storage-emulator/), for Cloud Storage | IAM, BigQuery and replication |
| Databricks | [Apache Spark](https://spark.apache.org/docs/latest/) with [Delta Lake](https://docs.delta.io/), the open engines | Unity Catalog, Photon, Jobs and DBUs |
| Light lakehouse | `deltalake` and DuckDB | Distributed execution |

Spark needs a full Java installation. Version 21 of [Eclipse Temurin](https://adoptium.net/) was the one tested. On the first run, Spark downloads the Delta packages from the internet.

Tested on 26 December 2026 on macOS with moto 5.2.7, Azurite 3.38.0, gcp-storage-emulator 2026.7.19, PySpark 4.3.0, delta-spark 4.5.0 and Java 21.

## The safety lock

Lesson code runs with an empty home folder and no cloud profiles, and Python accepts connections to your own machine only. See [`ferramentas/isolar.py`](../ferramentas/isolar.py). A test refuses any real cloud address in a lesson or lab.
