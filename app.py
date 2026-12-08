import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="MedIntelligence",
    page_icon="M",
    layout="wide"
)

st.title("MedIntelligence")
st.subheader("AI-Powered Medicine Supply Intelligence")

st.write(
    "Predicting medicine shortages and improving "
    "healthcare inventory management."
)

# Load inventory data
df = pd.read_csv("data/sample_inventory.csv")

# Convert numerical columns
numeric_columns = [
    "current_stock",
    "daily_consumption",
    "incoming_stock",
    "lead_time_days"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column])

# Calculate stock coverage
df["days_of_stock"] = (
    df["current_stock"] / df["daily_consumption"]
).round(1)

# Preliminary replenishment screening
df["inventory_status"] = df.apply(
    lambda row: "Replenishment Attention"
    if row["days_of_stock"] <= row["lead_time_days"]
    else "Sufficient for Lead Time",
    axis=1
)

# Dashboard metrics
st.info("Inventory data loaded successfully.")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Healthcare Facilities",
    df["facility"].nunique()
)

col2.metric(
    "Medicines Tracked",
    df["medicine"].nunique()
)

attention_count = (
    df["inventory_status"] == "Replenishment Attention"
).sum()

col3.metric(
    "Records Needing Attention",
    int(attention_count)
)

st.divider()

# Inventory table
st.header("Medicine Inventory Overview")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "All records are simulated. Inventory status is "
    "a preliminary screening indicator for demonstration."
)

