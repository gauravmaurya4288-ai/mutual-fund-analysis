import pandas as pd

nav = pd.read_csv("data/raw/02_nav_history.csv")

nav["date"] = pd.to_datetime(nav["date"])

nav = nav.sort_values(
    ["amfi_code","date"]
)

nav["nav"] = nav.groupby(
    "amfi_code"
)["nav"].ffill()

nav = nav.drop_duplicates()

nav = nav[nav["nav"] > 0]

nav.to_csv(
    "data/processed/nav_history_clean.csv",
    index=False
)
import pandas as pd

txn = pd.read_csv(
    "data/raw/08_investor_transactions.csv"
)

# Standardize transaction types
txn["transaction_type"] = (
    txn["transaction_type"]
    .str.strip()
    .str.upper()
)

mapping = {
    "SIP": "SIP",
    "LUMPSUM": "LUMPSUM",
    "REDEMPTION": "REDEMPTION"
}

txn["transaction_type"] = (
    txn["transaction_type"]
    .replace(mapping)
)

# Validate positive transaction amount
txn = txn[
    txn["amount_inr"] > 0
]

# Convert dates
txn["transaction_date"] = pd.to_datetime(
    txn["transaction_date"]
)

# Standardize KYC values
txn["kyc_status"] = (
    txn["kyc_status"]
    .str.upper()
    .str.strip()
)

valid_kyc = [
    "VERIFIED",
    "PENDING",
    "REJECTED"
]

invalid_kyc = txn[
    ~txn["kyc_status"].isin(valid_kyc)
]

print("\nInvalid KYC Records:")
print(invalid_kyc)

# Save cleaned file
txn.to_csv(
    "data/processed/investor_transactions_clean.csv",
    index=False
)

print("\nInvestor Transactions Cleaned Successfully")
print("Rows:", len(txn))

import pandas as pd

import pandas as pd

perf = pd.read_csv(
    "data/raw/07_scheme_performance.csv"
)

# Convert return columns to numeric

return_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

for col in return_cols:

    perf[col] = pd.to_numeric(
        perf[col],
        errors="coerce"
    )

# Find invalid return values

anomalies = perf[
    perf[return_cols]
    .isnull()
    .any(axis=1)
]

print("\nReturn Anomalies:")
print(anomalies)

# Expense ratio validation
# Assignment range: 0.1% to 2.5%

expense_anomalies = perf[
    (perf["expense_ratio_pct"] < 0.1)
    |
    (perf["expense_ratio_pct"] > 2.5)
]

print("\nExpense Ratio Anomalies:")
print(expense_anomalies)

# Save cleaned dataset

perf.to_csv(
    "data/processed/scheme_performance_clean.csv",
    index=False
)

print("\nScheme Performance Cleaned Successfully")
print("Rows:", len(perf))