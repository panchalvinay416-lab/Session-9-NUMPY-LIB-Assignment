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
print(f"Active Members: {active_percentage:.1f}%")

unique_plans = np.unique(plan_months)
plan_summary = np.zeros((4, 4))

for i, plan in enumerate(unique_plans):
    mask = plan_months == plan

    plan_summary[i, 0] = plan
    plan_summary[i, 1] = np.sum(mask)
    plan_summary[i, 2] = np.round(
        np.mean(Visits_clean[mask]), 1
    )
    plan_summary[i, 3] = np.sum(plan_total[mask])

print("\nGYM PLAN SUMMARY")
print("-" * 55)

print(f"{'Plan':<10}{'Members':<12}{'Avg Visits':<15}{'Revenue':<15}")
print("-" * 55)

for row in plan_summary:
    print(f"{row[0]:<10.0f}{row[1]:<12.0f}{row[2]:<15.1f}{row[3]:<15.1f}")

print("-" * 55)
print("Summary Shape:", plan_summary.shape)

print("25th Percentile:", np.percentile(Visits_clean, 25))
print("50th Percentile:", np.percentile(Visits_clean, 50))
print("75th Percentile:", np.percentile(Visits_clean, 75))

top_5_index = np.argsort(Visits_clean)[-5:][::-1]
top_5_ids = member_id[top_5_index]

print("Top 5 Member IDs:", top_5_ids)
print("Top 5 Visits:", Visits_clean[top_5_index])