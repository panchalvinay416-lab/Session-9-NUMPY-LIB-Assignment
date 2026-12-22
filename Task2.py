import numpy as np

Visits_float = Visits.astype(float)


Visits_float[Visits_float == -1] = np.nan

bad_Visits = np.sum(np.isnan(Visits_float))
bad_fees = np.sum(np.isnan(monthly_fee))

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

print("Visits Repaired:", bad_Visits)
print("Fees Repaired:", bad_fees)

assert not np.isnan(Visits_clean).any()
assert not np.isnan(fee_clean).any()

print("Data Cleaning Successful!")

print("Visits Clean Shape:", Visits_clean.shape)
print("Fee Clean Shape:", fee_clean.shape)