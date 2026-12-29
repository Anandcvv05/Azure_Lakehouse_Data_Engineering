from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, trim

BASE_DIR = Path(__file__).resolve().parents[1]
BRONZE_DIR = BASE_DIR / "data" / "bronze"
SILVER_DIR = BASE_DIR / "data" / "silver"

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
    .appName("Healthcare_Silver_Transformation")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")


def clean_dataframe(df):
    # Remove duplicate records
    df = df.dropDuplicates()

    # Remove leading and trailing spaces from text columns
    for column_name, data_type in df.dtypes:
        if data_type == "string":
            df = df.withColumn(
                column_name,
                trim(col(column_name))
            )

    return df


def transform_data():
    SILVER_DIR.mkdir(parents=True, exist_ok=True)

    data = {}

    # Read and clean all Bronze datasets
    for dataset in DATASETS:
        input_path = BRONZE_DIR / dataset

        if not input_path.exists():
            raise FileNotFoundError(
                f"Bronze dataset missing: {input_path}"
            )

        df = spark.read.parquet(str(input_path))
        data[dataset] = clean_dataframe(df)

    # Required-field validation
    data["clinics"] = data["clinics"].filter(
        col("clinic_id").isNotNull()
    )

    data["patients"] = data["patients"].filter(
        col("patient_id").isNotNull() &
        col("full_name").isNotNull() &
        (col("full_name") != "")
    )

    data["appointments"] = data["appointments"].filter(
        col("appointment_id").isNotNull() &
        col("patient_id").isNotNull() &
        col("clinic_id").isNotNull()
    )

    data["visits"] = data["visits"].filter(
        col("visit_id").isNotNull() &
        col("appointment_id").isNotNull()
    )

    data["billing"] = data["billing"].filter(
        col("bill_id").isNotNull() &
        col("net_amount").isNotNull() &
        (col("net_amount") >= 0)
    )

    data["payments"] = data["payments"].filter(
        col("payment_id").isNotNull() &
        col("payment_amount").isNotNull() &
        (col("payment_amount") >= 0)
    )

    # Referential integrity: remove appointments with unknown patients/clinics
    valid_patients = data["patients"].select("patient_id").distinct()
    valid_clinics = data["clinics"].select("clinic_id").distinct()

    data["appointments"] = (
        data["appointments"]
        .join(valid_patients, "patient_id", "inner")
        .join(valid_clinics, "clinic_id", "inner")
    )

    # Validate visits against patients and clinics
    data["visits"] = (
        data["visits"]
        .join(valid_patients, "patient_id", "inner")
        .join(valid_clinics, "clinic_id", "inner")
    )

    # Save cleaned datasets
    for dataset, df in data.items():
        output_path = SILVER_DIR / dataset

        (
            df.write
            .mode("overwrite")
            .parquet(str(output_path))
        )

        print(
            f"{dataset}: {df.count()} clean records saved"
        )

    print("Silver transformation completed!")


if __name__ == "__main__":
    try:
        transform_data()
    finally:
        spark.stop()