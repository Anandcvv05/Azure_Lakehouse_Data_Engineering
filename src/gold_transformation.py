from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import count, sum as spark_sum

BASE_DIR = Path(__file__).resolve().parents[1]
SILVER_DIR = BASE_DIR / "data" / "silver"
GOLD_DIR = BASE_DIR / "data" / "gold"

spark = (
    SparkSession.builder
    .appName("Healthcare_Gold_Transformation")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")


def save_gold(df, filename):
    output_path = GOLD_DIR / filename

    (
        df.write
        .mode("overwrite")
        .option("header", True)
        .csv(str(output_path))
    )

    print(f"Created Gold dataset: {filename}")


def create_gold_data():
    GOLD_DIR.mkdir(parents=True, exist_ok=True)

    appointments = spark.read.parquet(
        str(SILVER_DIR / "appointments")
    )

    clinics = spark.read.parquet(
        str(SILVER_DIR / "clinics")
    )

    patients = spark.read.parquet(
        str(SILVER_DIR / "patients")
    )

    visits = spark.read.parquet(
        str(SILVER_DIR / "visits")
    )

    billing = spark.read.parquet(
        str(SILVER_DIR / "billing")
    )

    payments = spark.read.parquet(
        str(SILVER_DIR / "payments")
    )

    # 1. Appointments by status
    appointment_status = (
        appointments
        .groupBy("appointment_status")
        .agg(count("*").alias("appointment_count"))
    )

    save_gold(
        appointment_status,
        "appointments_by_status"
    )

    # 2. Appointments by clinic
    clinic_summary = (
        appointments
        .join(clinics, "clinic_id", "left")
        .groupBy("clinic_id", "clinic_name", "city")
        .agg(count("*").alias("appointment_count"))
    )

    save_gold(
        clinic_summary,
        "appointments_by_clinic"
    )

    # 3. Revenue by billing status
    revenue_summary = (
        billing
        .groupBy("bill_status")
        .agg(
            count("*").alias("bill_count"),
            spark_sum("gross_amount").alias("gross_revenue"),
            spark_sum("net_amount").alias("net_revenue")
        )
    )

    save_gold(
        revenue_summary,
        "revenue_by_bill_status"
    )

    # 4. Payment status summary
    payment_summary = (
        payments
        .groupBy("payment_status")
        .agg(
            count("*").alias("payment_count"),
            spark_sum("payment_amount").alias(
                "total_payment_amount"
            )
        )
    )

    save_gold(
        payment_summary,
        "payment_status_summary"
    )

    # 5. Patients by city
    patient_summary = (
        patients
        .groupBy("city")
        .agg(count("*").alias("patient_count"))
    )

    save_gold(
        patient_summary,
        "patient_city_summary"
    )

    # 6. Visits by type and status
    visit_summary = (
        visits
        .groupBy("visit_type", "visit_status")
        .agg(count("*").alias("visit_count"))
    )

    save_gold(
        visit_summary,
        "visit_type_summary"
    )

    print("Gold transformation completed!")


if __name__ == "__main__":
    try:
        create_gold_data()
    finally:
        spark.stop()