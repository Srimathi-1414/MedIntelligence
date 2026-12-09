import streamlit as st
import pandas as pd

from modules.stockout_prediction import calculate_stockout_risk
from modules.expiry_intelligence import calculate_expiry_risk
from modules.redistribution import recommend_redistribution
from modules.procurement import calculate_procurement_needs
from modules.decision_intelligence import generate_decision_insights


# Page configuration
st.set_page_config(
    page_title="MedIntelligence",
    page_icon="M",
    layout="wide"
)

# Dashboard heading
st.title("MedIntelligence")
st.subheader("AI-Powered Medicine Supply Intelligence")

st.write(
    "Predicting medicine shortages, identifying expiry risks, "
    "and improving healthcare inventory management."
)

st.caption(
    "Demonstration using simulated inventory data. "
    "All recommendations require authorised human review."
)


# Load data
df = pd.read_csv("data/sample_inventory.csv")

# Run intelligence modules
analysis_date = "2026-12-09"

stockout_df = calculate_stockout_risk(df)

expiry_df = calculate_expiry_risk(
    df,
    warning_days=180,
    as_of_date=analysis_date
)

redistribution_df = recommend_redistribution(
    df,
    safety_buffer_days=7,
    as_of_date=analysis_date
)

procurement_df = calculate_procurement_needs(
    df,
    safety_buffer_days=7
)

# Generate decision insights
insights = generate_decision_insights(
    stockout_df,
    expiry_df,
    redistribution_df,
    procurement_df
)


# Overview metrics
st.divider()
st.header("Inventory Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Healthcare Facilities", df["facility"].nunique())
col2.metric("Medicines Tracked", df["medicine"].nunique())

col3.metric(
    "Stockout Risk Records",
    int(
        (stockout_df["inventory_status"] == "Replenishment Attention").sum()
    )
)

col4.metric(
    "Expiry Alerts",
    int(
        expiry_df["expiry_status"].isin(
            ["Expired", "Expiring Soon"]
        ).sum()
    )
)


# Dashboard tabs
tabs = st.tabs([
    "Overview",
    "Stockout Intelligence",
    "Expiry Intelligence",
    "Redistribution",
    "Procurement",
    "Decision Insights"
])


# Tab 1: Overview
with tabs[0]:
    st.header("Medicine Inventory Overview")
    st.dataframe(df, use_container_width=True, hide_index=True)


# Tab 2: Stockout Intelligence
with tabs[1]:
    st.header("Predictive Stockout Intelligence")
    st.info(
        "Preliminary stock coverage and replenishment screening."
    )

    st.dataframe(
        stockout_df,
        use_container_width=True,
        hide_index=True
    )


# Tab 3: Expiry Intelligence
with tabs[2]:
    st.header("Medicine Expiry Intelligence")
    st.info(
        "Identifies expired medicines and stock approaching expiry."
    )

    st.dataframe(
        expiry_df,
        use_container_width=True,
        hide_index=True
    )


# Tab 4: Redistribution
with tabs[3]:
    st.header("Smart Resource Redistribution")
    st.info(
        "Potential transfers based on simulated surplus and shortage."
    )

    if redistribution_df.empty:
        st.success("No potential transfers identified.")
    else:
        st.dataframe(
            redistribution_df,
            use_container_width=True,
            hide_index=True
        )


# Tab 5: Procurement
with tabs[4]:
    st.header("Intelligent Procurement Planning")
    st.info(
        "Preliminary purchase estimates based on stock, "
        "consumption, incoming supply and lead time."
    )

    st.dataframe(
        procurement_df,
        use_container_width=True,
        hide_index=True
    )

    total_purchase = procurement_df["suggested_purchase"].sum()

    st.metric(
        "Total Suggested Purchase Units",
        f"{total_purchase:.1f}"
    )


# Tab 6: Decision Insights
with tabs[5]:
    st.header("AI Decision Intelligence")

    st.info(
        "Rule-based insights combining the four inventory "
        "intelligence modules."
    )

    for index, insight in enumerate(insights, start=1):
        st.write(f"**{index}.** {insight}")

    st.warning(
        "These are simulated decision-support recommendations. "
        "They are not automatic transfer or purchasing approvals."
    )


# Footer
st.divider()

st.caption(
    "MedIntelligence | Hackathon Prototype | "
    "Simulated Data | Human Review Required"
)

