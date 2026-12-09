import pandas as pd
from modules.redistribution import recommend_redistribution

# Load simulated inventory
df = pd.read_csv("data/sample_inventory.csv")

# Run redistribution analysis
result = recommend_redistribution(
    df,
    safety_buffer_days=7,
    as_of_date="2026-12-09"
)

print("\nSMART RESOURCE REDISTRIBUTION")
print("-----------------------------")

if result.empty:
    print("No potential redistribution opportunities found.")
else:
    print(result.to_string(index=False))

print("\nTotal potential transfers:", len(result))

if not result.empty:
    print(
        "Total suggested units:",
        result["suggested_quantity"].sum()
    )
