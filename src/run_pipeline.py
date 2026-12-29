import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = BASE_DIR / "src"

PIPELINE_STEPS = [
    "bronze_ingestion.py",
    "silver_transformation.py",
    "gold_transformation.py",
    "data_validation.py"
]


def run_pipeline():
    print("\nHEALTHCARE DATA LAKEHOUSE PIPELINE")
    print("=" * 45)

    for step in PIPELINE_STEPS:
        script_path = SRC_DIR / step

        print(f"\nStarting: {step}")
        print("-" * 45)

        result = subprocess.run(
            [sys.executable, str(script_path)],
            cwd=str(BASE_DIR)
        )

        if result.returncode != 0:
            print(f"\nPipeline failed at: {step}")
            sys.exit(result.returncode)

        print(f"Completed: {step}")

    print("\n" + "=" * 45)
    print("ALL PIPELINE STEPS COMPLETED SUCCESSFULLY!")
    print("=" * 45)


if __name__ == "__main__":
    run_pipeline()