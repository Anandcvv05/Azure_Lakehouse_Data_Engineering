CREATE OR ALTER VIEW silver.clinics AS
SELECT *
FROM OPENROWSET(
    BULK 'silver/clinics/*.parquet',
    DATA_SOURCE = 'HealthcareLake',
    FORMAT = 'PARQUET'
) AS rows;
GO

CREATE OR ALTER VIEW silver.patients AS
SELECT *
FROM OPENROWSET(
    BULK 'silver/patients/*.parquet',
    DATA_SOURCE = 'HealthcareLake',
    FORMAT = 'PARQUET'
) AS rows;
GO

CREATE OR ALTER VIEW silver.appointments AS
SELECT *
FROM OPENROWSET(
    BULK 'silver/appointments/*.parquet',
    DATA_SOURCE = 'HealthcareLake',
    FORMAT = 'PARQUET'
) AS rows;
GO

CREATE OR ALTER VIEW silver.visits AS
SELECT *
FROM OPENROWSET(
    BULK 'silver/visits/*.parquet',
    DATA_SOURCE = 'HealthcareLake',
    FORMAT = 'PARQUET'
) AS rows;
GO

CREATE OR ALTER VIEW silver.billing AS
SELECT *
FROM OPENROWSET(
    BULK 'silver/billing/*.parquet',
    DATA_SOURCE = 'HealthcareLake',
    FORMAT = 'PARQUET'
) AS rows;
GO

CREATE OR ALTER VIEW silver.payments AS
SELECT *
FROM OPENROWSET(
    BULK 'silver/payments/*.parquet',
    DATA_SOURCE = 'HealthcareLake',
    FORMAT = 'PARQUET'
) AS rows;
GO