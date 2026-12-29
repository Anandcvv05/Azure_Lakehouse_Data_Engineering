import csv
from pathlib import Path
from pyspark.sql import SparkSession

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
REPORT_DIR = BASE_DIR / "reports"

DATASETS = [
    "clinics",
    "patients",
    "appointments",
    "visits",
    "billing",
    "payments"
]

spark = (
    SparkSession.builder
    .appName("Healthcare_Data_Validation")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")


def validate_data():
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    report_rows = []

    for layer in ["bronze", "silver"]:
        for dataset in DATASETS:
            path = DATA_DIR / layer / dataset

            if path.exists():
                df = spark.read.parquet(str(path))
                record_count = df.count()
                status = "PASSED"
            else:
                record_count = 0
                status = "MISSING"

            report_rows.append({
                "layer": layer,
                "dataset": dataset,
                "record_count": record_count,
                "status": status
            })

    gold_path = DATA_DIR / "gold"

    if gold_path.exists():
        for output in sorted(gold_path.iterdir()):
            if output.is_dir():
                df = (
                    spark.read
                    .option("header", True)
                    .option("inferSchema", True)
                    .csv(str(output))
                )

                report_rows.append({
                    "layer": "gold",
                    "dataset": output.name,
                    "record_count": df.count(),
                    "status": "PASSED"
                })

    report_file = REPORT_DIR / "data_validation_report.csv"

    with open(
        report_file,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "layer",
                "dataset",
                "record_count",
                "status"
            ]
        )

        writer.writeheader()
        writer.writerows(report_rows)

    for row in report_rows:
        print(
            row["layer"],
            row["dataset"],
            row["record_count"],
            row["status"]
        )

    print(f"Validation report saved: {report_file}")


if __name__ == "__main__":
    try:
        validate_data()
    finally:
        spark.stop()