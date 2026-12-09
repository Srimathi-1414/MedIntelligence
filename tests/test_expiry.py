import pandas as pd
from modules.expiry_intelligence import calculate_expiry_risk

# Load simulated inventory
df = pd.read_csv("data/sample_inventory.csv")

# Run expiry analysis using a fixed demonstration date
result = calculate_expiry_risk(
    df,
    warning_days=180,
    as_of_date="2026-12-09"
)

print("\nMEDICINE EXPIRY ANALYSIS")
print("-----------------------")

print(
    result[
        [
            "facility",
            "medicine",
            "expiry_date",
            "days_to_expiry",
            "expiry_status"
        ]
    ].to_string(index=False)
)

print("\nTotal records:", len(result))
print(
    "Expired medicines:",
    (result["expiry_status"] == "Expired").sum()
)
print(
    "Expiring soon:",
    (result["expiry_status"] == "Expiring Soon").sum()
)
