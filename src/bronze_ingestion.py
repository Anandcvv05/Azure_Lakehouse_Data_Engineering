from pyspark.sql import SparkSession
from pathlib import Path

spark = (
    SparkSession.builder
    .appName("Healthcare_Bronze_Ingestion")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

datasets = [
    "clinics",
    "patients",
    "appointments",
    "visits",
    "billing",
    "payments"
]

for dataset in datasets:
    input_path = f"data/raw/{dataset}.csv"
    output_path = f"data/bronze/{dataset}"

    df = (
        spark.read
        .option("header", "true")
        .option("inferSchema", "true")
        .csv(input_path)
    )

    record_count = df.count()

    (
        df.write
        .mode("overwrite")
        .parquet(output_path)
    )

    print(f"{dataset}: {record_count} records ingested")

spark.stop()

print("Bronze ingestion completed successfully!")