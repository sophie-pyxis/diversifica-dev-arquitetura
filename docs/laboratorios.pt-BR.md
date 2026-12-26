[Read in English](labs.md)

# Laboratórios na sua máquina

Nenhuma aula pede conta em nuvem, cartão, login ou chave real. Os emuladores escutam só em `127.0.0.1` e usam credenciais falsas.

| Nuvem ou plataforma | O que usamos | O que ele não mostra |
|---|---|---|
| AWS | [moto](https://docs.getmoto.org/en/latest/docs/server_mode.html), em modo servidor | Latência, custo, quota e a avaliação completa do IAM |
| Azure | [Azurite](https://learn.microsoft.com/azure/storage/common/storage-use-azurite), para Blob, fila e tabela | Entra ID completo, rede privada e desempenho |
| Google Cloud | [gcp-storage-emulator](https://pypi.org/project/gcp-storage-emulator/), para o Cloud Storage | IAM, BigQuery e replicação |
| Databricks | [Apache Spark](https://spark.apache.org/docs/latest/) com [Delta Lake](https://docs.delta.io/), os motores abertos | Unity Catalog, Photon, Jobs e DBU |
| Lakehouse leve | `deltalake` e DuckDB | Execução distribuída |

O Spark precisa de um Java completo. A versão 21 do [Eclipse Temurin](https://adoptium.net/) foi a testada. Na primeira vez, ele baixa os pacotes do Delta pela internet.

Testado em 26/12/2026 no macOS com moto 5.2.7, Azurite 3.38.0, gcp-storage-emulator 2026.7.19, PySpark 4.3.0, delta-spark 4.5.0 e Java 21.

## A trava

O código das aulas roda com uma pasta pessoal vazia, sem perfis de nuvem, e o Python só aceita conexões com a própria máquina. Veja [`ferramentas/isolar.py`](../ferramentas/isolar.py). Um teste recusa endereço de nuvem real em aula ou laboratório.
