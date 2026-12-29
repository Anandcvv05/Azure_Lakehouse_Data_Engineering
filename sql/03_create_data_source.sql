-- Configure Managed Identity authentication
CREATE DATABASE SCOPED CREDENTIAL ManagedIdentityCredential
WITH IDENTITY = 'Managed Identity';
GO

-- Create external data source
CREATE EXTERNAL DATA SOURCE HealthcareLake
WITH
(
    LOCATION = 'https://<STORAGE_ACCOUNT>.dfs.core.windows.net/<CONTAINER_NAME>',
    CREDENTIAL = ManagedIdentityCredential
);
GO

-- Create Parquet file format
CREATE EXTERNAL FILE FORMAT HealthcareParquetFormat
WITH
(
    FORMAT_TYPE = PARQUET
);
GO