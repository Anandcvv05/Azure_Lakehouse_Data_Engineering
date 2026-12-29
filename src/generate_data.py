
import pandas as pd
import numpy as np
from faker import Faker
from pathlib import Path

fake = Faker()
np.random.seed(42)

Path("data/raw").mkdir(parents=True, exist_ok=True)

# 1. Clinics
clinics = pd.DataFrame([
    {
        "clinic_id": f"C{i:03}",
        "clinic_name": f"CareBridge Clinic {i}",
        "city": fake.city(),
        "region": fake.state(),
        "active_flag": True
    }
    for i in range(1, 21)
])

clinics.to_csv("data/raw/clinics.csv", index=False)

# 2. Patients
patients = pd.DataFrame([
    {
        "patient_id": f"P{i:05}",
        "full_name": fake.name(),
        "date_of_birth": fake.date_of_birth(
            minimum_age=1, maximum_age=90
        ),
        "city": fake.city(),
        "registration_date": fake.date_between(
            start_date="-3y", end_date="today"
        ),
        "source_system": np.random.choice(["SYSTEM_A", "SYSTEM_B"]),
        "updated_at": fake.date_time_between(
            start_date="-1y", end_date="now"
        )
    }
    for i in range(1, 5001)
])

patients.to_csv("data/raw/patients.csv", index=False)

# 3. Appointments
appointments = pd.DataFrame([
    {
        "appointment_id": f"A{i:06}",
        "patient_id": f"P{np.random.randint(1,5001):05}",
        "clinic_id": np.random.choice(clinics["clinic_id"]),
        "appointment_datetime": fake.date_time_between(
            start_date="-1y", end_date="now"
        ),
        "appointment_status": np.random.choice(
            ["COMPLETED", "CANCELLED", "NO_SHOW", "SCHEDULED"]
        ),
        "booking_channel": np.random.choice(
            ["ONLINE", "PHONE", "WALK_IN"]
        ),
        "updated_at": fake.date_time_between(
            start_date="-1y", end_date="now"
        )
    }
    for i in range(1, 15001)
])

appointments.to_csv("data/raw/appointments.csv", index=False)

# 4. Visits
visits = pd.DataFrame([
    {
        "visit_id": f"V{i:06}",
        "appointment_id": f"A{i:06}",
        "patient_id": appointments.iloc[i-1]["patient_id"],
        "clinic_id": appointments.iloc[i-1]["clinic_id"],
        "visit_datetime": appointments.iloc[i-1]["appointment_datetime"],
        "visit_type": np.random.choice(["CONSULTATION", "FOLLOW_UP"]),
        "visit_status": np.random.choice(["COMPLETED", "IN_PROGRESS"])
    }
    for i in range(1, 10001)
])

visits.to_csv("data/raw/visits.csv", index=False)

# 5. Billing
billing = pd.DataFrame([
    {
        "bill_id": f"B{i:06}",
        "visit_id": f"V{i:06}",
        "bill_date": fake.date_between(
            start_date="-1y", end_date="today"
        ),
        "gross_amount": (gross := int(np.random.randint(500, 10000))),
        "discount_amount": (discount := int(gross * 0.05)),
        "net_amount": gross - discount,
        "bill_status": np.random.choice(
            ["PAID", "PARTIALLY_PAID", "UNPAID"]
        ),
        "updated_at": fake.date_time_between(
            start_date="-1y", end_date="now"
        )
    }
    for i in range(1, 5001)
])

billing.to_csv("data/raw/billing.csv", index=False)

# 6. Payments
payments = pd.DataFrame([
    {
        "payment_id": f"PAY{i:06}",
        "bill_id": f"B{i:06}",
        "payment_datetime": fake.date_time_between(
            start_date="-1y", end_date="now"
        ),
        "payment_amount": int(np.random.randint(100, 10000)),
        "payment_status": np.random.choice(
            ["SUCCESS", "FAILED", "PENDING"]
        ),
        "payment_reference": f"REF{i:06}"
    }
    for i in range(1, 5001)
])

payments.to_csv("data/raw/payments.csv", index=False)

print("All six synthetic datasets generated successfully!")
