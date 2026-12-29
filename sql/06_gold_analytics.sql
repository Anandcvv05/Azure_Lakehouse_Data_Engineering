-- 1. Appointment summary by status
CREATE OR ALTER VIEW gold.appointments_by_status AS
SELECT
    appointment_status,
    COUNT(*) AS appointment_count
FROM silver.appointments
GROUP BY appointment_status;
GO

-- 2. Appointment summary by clinic
CREATE OR ALTER VIEW gold.appointments_by_clinic AS
SELECT
    c.clinic_id,
    c.clinic_name,
    c.city,
    COUNT(a.appointment_id) AS appointment_count
FROM silver.appointments a
LEFT JOIN silver.clinics c
    ON a.clinic_id = c.clinic_id
GROUP BY
    c.clinic_id,
    c.clinic_name,
    c.city;
GO

-- 3. Revenue by billing status
CREATE OR ALTER VIEW gold.revenue_by_bill_status AS
SELECT
    bill_status,
    COUNT(*) AS bill_count,
    SUM(gross_amount) AS gross_revenue,
    SUM(discount_amount) AS total_discount,
    SUM(net_amount) AS net_revenue
FROM silver.billing
GROUP BY bill_status;
GO

-- 4. Payment status summary
CREATE OR ALTER VIEW gold.payment_status_summary AS
SELECT
    payment_status,
    COUNT(*) AS payment_count,
    SUM(payment_amount) AS total_payment_amount
FROM silver.payments
GROUP BY payment_status;
GO

-- 5. Patient distribution by city
CREATE OR ALTER VIEW gold.patient_city_summary AS
SELECT
    city,
    COUNT(*) AS patient_count
FROM silver.patients
GROUP BY city;
GO

-- 6. Visit summary
CREATE OR ALTER VIEW gold.visit_type_summary AS
SELECT
    visit_type,
    visit_status,
    COUNT(*) AS visit_count
FROM silver.visits
GROUP BY
    visit_type,
    visit_status;
GO