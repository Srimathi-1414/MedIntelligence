import streamlit as st
import pandas as pd

from modules.stockout_prediction import calculate_stockout_risk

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

# Run stockout risk analysis using our separate module
df = calculate_stockout_risk(df)

# Dashboard metrics
st.info("Inventory data loaded and stockout analysis completed.")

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
