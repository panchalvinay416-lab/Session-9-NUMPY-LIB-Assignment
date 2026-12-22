import numpy as np
np.random.seed(11)

member_id = np.arange(1, 151)
age = np.random.randint(18, 61, 150)

plan_months = np.random.choice(
    [1, 3, 6, 12],
    size=150,
    p=[0.4, 0.3, 0.2, 0.1]
)

monthly_fee = np.random.choice(
    [800, 1200, 1500], size=150
).astype(float)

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

assert not np.isnan(Visits_clean).any()
assert not np.isnan(fee_clean).any()

print("Visits Repaired:", Visits_repaired)
print("Fees Repaired:", fees_repaired)
print("Data Cleaning Successful!")


plan_total = np.where(
    plan_months == 12,
    fee_clean * plan_months * 0.90,
    np.where(
        plan_months == 6,
        fee_clean * plan_months * 0.95,
        fee_clean * plan_months
    )
)

cost_per_visit = fee_clean / np.clip(Visits_clean, 1, None)

active = Visits_clean >= 8

total_revenue = np.sum(plan_total)
active_percentage = np.mean(active) * 100

print(f"Total Revenue: {total_revenue:.1f}")
print("Active Members:", np.sum(active))
print(f"Active Members Percentage: {active_percentage:.1f}%")