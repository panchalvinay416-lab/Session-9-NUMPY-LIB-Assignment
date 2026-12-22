import numpy as np

np.random.seed(11)

member_id = np.arange(1, 151)
age = np.random.randint(18, 61, 150)

plan_months = np.random.choice(
    [1, 3, 6, 12], size=150, p=[0.4, 0.3, 0.2, 0.1]
)

monthly_fee = np.random.choice([800, 1200, 1500], size=150).astype(float)
Visits = np.random.randint(0, 31, 150)

bad_Visits = np.random.choice(150, size=8, replace=False)
Visits[bad_Visits] = -1

bad_fees = np.random.choice(150, size=5, replace=False)
monthly_fee[bad_fees] = np.nan

Visits_float = Visits.astype(float)
Visits_float[Visits_float == -1] = np.nan

Visits_repaired = np.sum(np.isnan(Visits_float))
fees_repaired = np.sum(np.isnan(monthly_fee))

Visits_clean = np.where(
    np.isnan(Visits_float),
    np.nanmean(Visits_float),
    Visits_float
)
Visits_clean = np.round(Visits_clean)

fee_clean = np.where(
    np.isnan(monthly_fee),
    np.nanmean(monthly_fee),
    monthly_fee
)

print("Visits Repaired:", Visits_repaired)
print("Fees Repaired:", fees_repaired)

assert not np.isnan(Visits_clean).any()
assert not np.isnan(fee_clean).any()

print("Data Cleaning Successful!")
print("Visits Clean Shape:", Visits_clean.shape)
print("Fee Clean Shape:", fee_clean.shape)

