import pandas as pd
from modules.procurement import calculate_procurement_needs

# Load simulated inventory
df = pd.read_csv("data/sample_inventory.csv")

# Run procurement analysis
result = calculate_procurement_needs(
    df,
    safety_buffer_days=7
)

print("\nINTELLIGENT PROCUREMENT ANALYSIS")
print("--------------------------------")

print(
    result[
        [
            "facility",
            "medicine",
            "target_stock",
            "current_stock",
            "incoming_stock",
            "suggested_purchase",
            "procurement_status"
        ]
    ].to_string(index=False)
)

purchase_records = result[
    result["suggested_purchase"] > 0
]

print("\nRecords requiring purchases:", len(purchase_records))
print(
    "Total suggested purchase units:",
    result["suggested_purchase"].sum()
)
