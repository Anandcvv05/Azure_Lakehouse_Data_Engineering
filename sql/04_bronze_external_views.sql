CREATE OR ALTER VIEW bronze.clinics AS
SELECT *
FROM OPENROWSET(
    BULK 'bronze/clinics/*.parquet',
    DATA_SOURCE = 'HealthcareLake',
    FORMAT = 'PARQUET'
) AS rows;
GO

CREATE OR ALTER VIEW bronze.patients AS
SELECT *
FROM OPENROWSET(
    BULK 'bronze/patients/*.parquet',
    DATA_SOURCE = 'HealthcareLake',
    FORMAT = 'PARQUET'
) AS rows;
GO

CREATE OR ALTER VIEW bronze.appointments AS
SELECT *
FROM OPENROWSET(
    BULK 'bronze/appointments/*.parquet',
    DATA_SOURCE = 'HealthcareLake',
    FORMAT = 'PARQUET'
) AS rows;
GO

CREATE OR ALTER VIEW bronze.visits AS
SELECT *
FROM OPENROWSET(
    BULK 'bronze/visits/*.parquet',
    DATA_SOURCE = 'HealthcareLake',
    FORMAT = 'PARQUET'
) AS rows;
GO

CREATE OR ALTER VIEW bronze.billing AS
SELECT *
FROM OPENROWSET(
    BULK 'bronze/billing/*.parquet',
    DATA_SOURCE = 'HealthcareLake',
    FORMAT = 'PARQUET'
) AS rows;
GO

CREATE OR ALTER VIEW bronze.payments AS
SELECT *
FROM OPENROWSET(
    BULK 'bronze/payments/*.parquet',
    DATA_SOURCE = 'HealthcareLake',
    FORMAT = 'PARQUET'
) AS rows;
GO