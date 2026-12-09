import pandas as pd
from modules.stockout_prediction import calculate_stockout_risk

# Load simulated inventory data
df = pd.read_csv("data/sample_inventory.csv")

# Run stockout risk calculation
result = calculate_stockout_risk(df)

# Display important results
print("\nSTOCKOUT RISK ANALYSIS")
print("----------------------")

print(
    result[
        [
            "facility",
            "medicine",
            "days_of_stock",
            "lead_time_days",
            "inventory_status"
        ]
    ].to_string(index=False)
)

print("\nTotal records:", len(result))

print(
    "Records needing attention:",
    (result["inventory_status"] == "Replenishment Attention").sum()
)
