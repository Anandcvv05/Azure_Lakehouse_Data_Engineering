<<<<<<< HEAD
# Azure Healthcare Data Lakehouse

## 1. Project Overview

The **Azure Healthcare Data Lakehouse** is a data engineering project designed to process synthetic healthcare data using the Medallion Architecture (Bronze, Silver, and Gold).

The project processes healthcare datasets such as patients, clinics, appointments, visits, billing, and payments. It focuses on data ingestion, data cleaning, transformation, validation, storage, and analytics.

The architecture follows a layered approach to transform raw healthcare data into structured, analytics-ready information.

## 2. Project Objectives

- Build a healthcare data processing pipeline.
- Implement the Bronze, Silver, and Gold Medallion Architecture.
- Perform data ingestion and transformation using Python and PySpark.
- Store structured data in Parquet format.
- Implement data quality checks and validation.
- Use SQL for healthcare analytics and reporting.
- Prepare datasets for dashboard development and business insights.
- Integrate the pipeline with Azure Data Lake Storage Gen2.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Pipeline development |
| PySpark | Distributed data processing |
| Pandas | Dataset generation and exploration |
| NumPy | Data generation and numerical operations |
| Faker | Synthetic healthcare data generation |
| Parquet | Optimized data storage |
| SQL | Data querying and analytics |
| Azure Data Lake Storage Gen2 | Cloud data storage |
| Azure Synapse Analytics | SQL-based analytics |
| Power BI | Dashboard development |
| Git and GitHub | Version control and collaboration |
| VS Code | Development environment |

*Note: Azure Synapse and Power BI are intended downstream components; list them as implemented only after actual configuration and testing.*

## 4. Dataset Description

The project uses six synthetic healthcare datasets.

| Dataset | Description |
|---|---|
| clinics.csv | Healthcare clinic information |
| patients.csv | Patient information |
| appointments.csv | Appointment records |
| visits.csv | Patient visit records |
| billing.csv | Billing and invoice information |
| payments.csv | Payment transactions |

### Dataset Record Counts

| Dataset | Records |
|---|---:|
| Clinics | 20 |
| Patients | 5,000 |
| Appointments | 15,000 |
| Visits | 10,000 |
| Billing | 5,000 |
| Payments | 5,000 |
| **Total** | **40,020** |

All records are synthetically generated and do not represent real patients.

## 5. System Architecture

The project follows the Medallion Architecture.

### Bronze Layer
- Ingests the original healthcare CSV datasets.
- Preserves source records.
- Converts the datasets into Parquet format.
- Stores ingested data for downstream processing.

### Silver Layer
- Removes duplicate records.
- Trims unnecessary spaces.
- Validates mandatory fields.
- Checks patient and clinic relationships.
- Stores cleaned and standardized datasets.

### Gold Layer
- Generates business-ready analytical datasets.
- Calculates appointment statistics.
- Summarizes clinic performance.
- Analyzes billing revenue and payment status.
- Generates patient distribution and visit summaries.

## 6. Team Members and Responsibilities

### Member 1 – Data Generation and Source Data Engineer

**Responsibilities:**
- Generated synthetic healthcare datasets using Python.
- Used Faker, Pandas, and NumPy.
- Created six datasets: patients, clinics, appointments, visits, billing, and payments.
- Defined dataset columns and relationships.
- Maintained the raw data directory.
- Performed initial dataset exploration.

**Deliverables:**
- `generate_data.py`
- Six raw CSV datasets.
- Dataset structure and documentation.

**Technologies:** Python, Pandas, NumPy, Faker.

### Member 2 – PySpark and Data Processing Engineer

**Responsibilities:**
- Developed the Bronze ingestion pipeline.
- Read raw CSV files using PySpark.
- Converted source datasets into Parquet format.
- Implemented Silver data cleaning and transformation.
- Removed duplicate records and validated data.
- Maintained the Bronze and Silver layers.

**Deliverables:**
- `bronze_ingestion.py`
- `silver_transformation.py`
- Bronze Parquet datasets.
- Silver cleaned datasets.

**Technologies:** Python, PySpark, Parquet.

### Member 3 – SQL and Analytics Engineer

**Responsibilities:**
- Designed the SQL database and schema structure.
- Prepared SQL scripts for Bronze and Silver data access.
- Developed analytical queries and views.
- Created revenue, appointment, clinic, and payment summaries.
- Prepared data quality validation queries.
- Supported SQL-based analytics using Azure Synapse.

**Deliverables:**
- `01_create_database.sql`
- `02_create_schema.sql`
- `03_create_data_source.sql`
- `04_bronze_external_views.sql`
- `05_silver_views.sql`
- `06_gold_analytics.sql`
- `07_data_quality_checks.sql`

**Technologies:** SQL, Azure Synapse Analytics.

### Member 4 – Azure Storage, Pipeline Integration and Reporting Engineer

**Responsibilities:**
- Designed the Azure Data Lake Storage Gen2 folder structure.
- Worked on organizing Raw, Bronze, Silver, and Gold storage layers.
- Integrated processed datasets with Azure storage.
- Coordinated pipeline execution and validation.
- Prepared project reports and execution evidence.
- Supported analytics and dashboard integration.

**Deliverables:**
- Azure Data Lake Storage structure.
- `gold_transformation.py`
- `data_validation.py`
- `run_pipeline.py`
- Validation reports and screenshots.
- Project documentation.

**Technologies:** Azure Data Lake Storage Gen2, Python, PySpark, SQL, Power BI.

*Team responsibilities should be updated to reflect the actual work performed by each member.*

## 7. Project Folder Structure

```text
Day08_Azure_Lakehouse/
│
├── config/
│
├── data/
│   ├── raw/
│   ├── bronze/
│   ├── silver/
│   ├── gold/
│   ├── cdc/
│   └── incremental/
│
├── src/
│   ├── generate_data.py
│   ├── bronze_ingestion.py
│   ├── silver_transformation.py
│   ├── gold_transformation.py
│   ├── data_validation.py
│   └── run_pipeline.py
│
├── sql/
│   ├── 01_create_database.sql
│   ├── 02_create_schema.sql
│   ├── 03_create_data_source.sql
│   ├── 04_bronze_external_views.sql
│   ├── 05_silver_views.sql
│   ├── 06_gold_analytics.sql
│   └── 07_data_quality_checks.sql
│
├── reports/
├── screenshots/
├── requirements.txt
└── README.md
```

## 8. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Day08_Azure_Lakehouse
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Generate Healthcare Data

```bash
python src/generate_data.py
```

### Step 5: Execute the Complete Pipeline

```bash
python src/run_pipeline.py
```

The pipeline executes the following stages:

1. Bronze ingestion.
2. Silver transformation.
3. Gold transformation.
4. Data validation.

### Step 6: Verify the Outputs

Check the generated folders:

```text
data/bronze/
data/silver/
data/gold/
reports/
```

## 9. Data Quality and Validation

The project includes data quality checks such as:

- Duplicate record detection.
- Missing primary key validation.
- Required field validation.
- Invalid billing amount detection.
- Patient and clinic relationship validation.
- Record count comparison.
- Gold output verification.

The validation results are stored in the reports directory.

## 10. Challenges and Solutions

| Challenge | Solution |
|---|---|
| Generating realistic healthcare data | Used Faker, Pandas, and NumPy |
| Processing multiple datasets | Created reusable PySpark scripts |
| Windows Hadoop configuration | Configured compatible Hadoop utilities for local Parquet writing |
| Duplicate records | Implemented PySpark duplicate removal |
| Invalid relationships | Added referential integrity checks |
| Organizing multiple processing stages | Implemented the Bronze, Silver, and Gold architecture |
| Analytics preparation | Developed SQL aggregation queries |

## 11. Expected Project Outcomes

- Automated healthcare data ingestion and transformation scripts.
- Structured Bronze, Silver, and Gold data layers.
- Parquet-based storage for processed datasets.
- SQL-based healthcare analytics.
- Data validation reports.
- A foundation for healthcare dashboards and reporting.

## 12. Future Enhancements

- Automate ingestion using Azure Data Factory.
- Implement incremental data processing and CDC.
- Add Azure Key Vault for credential management.
- Integrate Azure Synapse Analytics.
- Build interactive Power BI dashboards.
- Implement monitoring and pipeline failure alerts.
- Add automated scheduling and orchestration.

## 13. Team Information

| Member | Role | Name |
|---|---|---|
| Member 1 | Data Generation and Source Data Engineer | [Jabi] |
| Member 2 | PySpark and Data Processing Engineer | [Tanya] |
| Member 3 | SQL and Analytics Engineer | [Anand] |
| Member 4 | Azure Storage, Integration and Reporting Engineer | [Lokeshwar] |

## 14. Conclusion

The Azure Healthcare Data Lakehouse project demonstrates an end-to-end approach to healthcare data engineering using Python, PySpark, SQL, and Azure technologies.

By implementing the Medallion Architecture, the project organizes raw data, transforms it into clean datasets, and prepares business-ready analytical outputs.

The project provides practical experience in data engineering, distributed processing, cloud storage, SQL analytics, data quality, and collaborative development.

---

**Project:** Azure Healthcare Data Lakehouse  
**Domain:** Healthcare Data Engineering  
**Architecture:** Medallion Architecture (Bronze, Silver, Gold)  
**Team Size:** 4 Members
=======
# Azure_Lakehouse_Data_Engineering
>>>>>>> 7303a870a8c3d25aa6cddfb3a98d2e6eef9693f5
