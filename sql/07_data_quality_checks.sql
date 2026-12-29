-- 1. Total record counts
SELECT 'Clinics' AS dataset, COUNT(*) AS total_records
FROM silver.clinics

UNION ALL

SELECT 'Patients', COUNT(*)
FROM silver.patients

UNION ALL

SELECT 'Appointments', COUNT(*)
FROM silver.appointments

UNION ALL

SELECT 'Visits', COUNT(*)
FROM silver.visits

UNION ALL

SELECT 'Billing', COUNT(*)
FROM silver.billing

UNION ALL

SELECT 'Payments', COUNT(*)
FROM silver.payments;
GO

-- 2. Check duplicate patient IDs
SELECT
    patient_id,
    COUNT(*) AS duplicate_count
FROM silver.patients
GROUP BY patient_id
HAVING COUNT(*) > 1;
GO

-- 3. Check missing patient IDs
SELECT COUNT(*) AS missing_patient_ids
FROM silver.patients
WHERE patient_id IS NULL;
GO

-- 4. Check invalid billing amounts
SELECT *
FROM silver.billing
WHERE gross_amount < 0
   OR discount_amount < 0
   OR net_amount < 0;
GO

-- 5. Check unsuccessful payments
SELECT
    payment_status,
    COUNT(*) AS payment_count
FROM silver.payments
GROUP BY payment_status;
GO

-- 6. Check appointments with unknown patients
SELECT COUNT(*) AS unmatched_appointments
FROM silver.appointments a
LEFT JOIN silver.patients p
    ON a.patient_id = p.patient_id
WHERE p.patient_id IS NULL;
GO