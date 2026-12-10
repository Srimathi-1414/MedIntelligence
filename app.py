import streamlit as st
import pandas as pd
import plotly.express as px

from modules.stockout_prediction import calculate_stockout_risk
from modules.expiry_intelligence import calculate_expiry_risk
from modules.redistribution import recommend_redistribution
from modules.procurement import calculate_procurement_needs
from modules.decision_intelligence import generate_decision_insights


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="MedIntelligence | Healthcare Intelligence",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded"
)

ANALYSIS_DATE = "2026-12-09"

# --------------------------------------------------
# FUTURISTIC DESIGN SYSTEM
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

.stApp {
    background: linear-gradient(135deg, #081321 0%, #0B1929 55%, #101F32 100%);
    color: #E8F1F8;
    font-family: 'Inter', sans-serif;
}

[data-testid="stSidebar"] {
    background: #0A1726;
    border-right: 1px solid #1D344A;
}

[data-testid="stSidebar"] .stRadio label {
    color: #C1D1DF;
    font-family: 'Inter', sans-serif;
    font-size: 13px;
    font-weight: 500;
    line-height: 1.6;
    letter-spacing: 0.1px;
}

h1, h2, h3 {
    color: #F1F7FC !important;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 600; 
}

p, label {
    color: #B6C7D6;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg, #142B42, #102238);
    border: 1px solid #24445D;
    padding: 20px;
    border-radius: 14px;
}

[data-testid="stMetricLabel"] {
    color: #AFC5D8 !important;
}

[data-testid="stMetricValue"] {
    color: #48D8D0 !important;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #24445D;
    border-radius: 12px;
    overflow: hidden;
}

.stTabs [data-baseweb="tab"] {
    color: #B6C7D6;
}

hr {
    border-color: #24445D;
}

.mi-card {
    background: linear-gradient(145deg, #142B42, #102238);
    border: 1px solid #25465F;
    border-radius: 15px;
    padding: 20px;
    min-height: 125px;
}

.mi-card-title {
    color: #AFC5D8;
    font-family: 'Inter', sans-serif;
    font-size: 13px;
    font-weight: 500;
    margin-bottom: 12px;
}

.mi-card-value {
    color: #48D8D0;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 32px;
    font-weight: 700;
    letter-spacing: -0.5px;
}

.mi-card-icon {
    font-size: 21px;
    margin-bottom: 10px;
}

.mi-subtitle {
    color: #8DA7BC;
    font-size: 13px;
}

.mi-alert {
    background: #172C40;
    border-left: 4px solid #E5A044;
    padding: 14px;
    border-radius: 8px;
    margin-bottom: 10px;
}

.mi-success {
    background: #122F30;
    border-left: 4px solid #37C99A;
    padding: 14px;
    border-radius: 8px;
    margin-bottom: 10px;
}

.mi-brand {
    color: #48D8D0;
    font-size: 21px;
    font-weight: 800;
    letter-spacing: 1px;
}

.mi-footer {
    color: #71899E;
    text-align: center;
    font-size: 12px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LOAD DATA AND RUN EXISTING BACKEND
# --------------------------------------------------

@st.cache_data
def load_inventory():
    return pd.read_csv("data/sample_inventory.csv")


df = load_inventory()

stockout_df = calculate_stockout_risk(df)

expiry_df = calculate_expiry_risk(
    df,
    warning_days=180,
    as_of_date=ANALYSIS_DATE
)

redistribution_df = recommend_redistribution(
    df,
    safety_buffer_days=7,
    as_of_date=ANALYSIS_DATE
)

procurement_df = calculate_procurement_needs(
    df,
    safety_buffer_days=7
)

insights = generate_decision_insights(
    stockout_df,
    expiry_df,
    redistribution_df,
    procurement_df
)


# --------------------------------------------------
# CALCULATE DASHBOARD METRICS
# --------------------------------------------------

facility_count = df["facility"].nunique()
medicine_count = df["medicine"].nunique()

stockout_count = int(
    (stockout_df["inventory_status"] == "Replenishment Attention").sum()
)

expiry_count = int(
    expiry_df["expiry_status"].isin(
        ["Expired", "Expiring Soon"]
    ).sum()
)

redistribution_count = len(redistribution_df)

total_stock = int(df["current_stock"].sum())

total_purchase = procurement_df["suggested_purchase"].sum()


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        '<div class="mi-brand">✦ MEDINTELLIGENCE</div>',
        unsafe_allow_html=True
    )

    st.caption("HEALTHCARE SUPPLY INTELLIGENCE")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Navigation",
        [
            "Overview",
            "Medicine Inventory",
            "Stockout Intelligence",
            "Expiry Intelligence",
            "Smart Redistribution",
            "Procurement Planning",
            "Decision Intelligence"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### System Status")

    st.markdown(
        '<div class="mi-success">● Prototype Active</div>',
        unsafe_allow_html=True
    )

    st.caption("Data source: Simulated inventory CSV")
    st.caption("Analysis date: 09 Dec 2026")

    st.divider()

    st.caption("MEDINTELLIGENCE")
    st.caption("Hackathon Prototype | Version 2.0")


# --------------------------------------------------
# REUSABLE COMPONENTS
# --------------------------------------------------

def metric_card(title, value, icon, subtitle=""):
    st.markdown(
        f"""
        <div class="mi-card">
            <div class="mi-card-icon">{icon}</div>
            <div class="mi-card-title">{title}</div>
            <div class="mi-card-value">{value}</div>
            <div class="mi-subtitle">{subtitle}</div>
        </div>
        """,
        unsafe_allow_html=True
    )



def chart_layout(fig):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",

        font=dict(
            family="Inter, sans-serif",
            size=12,
            color="#C7D8E6"
        ),

        title=dict(
            font=dict(
                family="Space Grotesk, sans-serif",
                size=18,
                color="#F1F7FC"
            )
        ),

        margin=dict(l=15, r=15, t=45, b=15),

        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(
                family="Inter, sans-serif",
                size=11,
                color="#C7D8E6"
            )
        ),

        xaxis=dict(
            tickfont=dict(
                family="Inter, sans-serif",
                size=11,
                color="#AFC5D8"
            ),
            title_font=dict(
                family="Inter, sans-serif",
                size=12
            )
        ),

        yaxis=dict(
            tickfont=dict(
                family="Inter, sans-serif",
                size=11,
                color="#AFC5D8"
            ),
            title_font=dict(
                family="Inter, sans-serif",
                size=12
            )
        )
    )

    return fig




def show_table(data):

    import html

    # Create a separate display copy
    display_data = data.copy()

    # Friendly column names
    column_labels = {
        "facility": "Healthcare Facility",
        "medicine": "Medicine",
        "current_stock": "Available Stock",
        "daily_consumption": "Daily Consumption",
        "incoming_stock": "Incoming Stock",
        "expiry_date": "Expiry Date",
        "lead_time_days": "Lead Time (Days)",
        "days_of_stock": "Stock Coverage (Days)",
        "inventory_status": "Inventory Status",
        "days_to_expiry": "Days to Expiry",
        "expiry_status": "Expiry Status",
        "donor_facility": "Source Facility",
        "recipient_facility": "Destination Facility",
        "suggested_quantity": "Transfer Quantity",
        "target_stock": "Target Stock",
        "suggested_purchase": "Suggested Purchase",
        "procurement_status": "Procurement Status",
        "status": "Recommendation Status"
    }

    display_data = display_data.rename(
        columns=column_labels
    )

    # Generate HTML table safely
    table_html = display_data.to_html(
        index=False,
        escape=True,
        border=0,
        classes="med-table"
    )

    # Custom futuristic styling
    custom_html = """
    <style>
    .med-table-container {
        width: 100%;
        overflow-x: auto;
        border: 1px solid #29445C;
        border-radius: 12px;
        margin: 12px 0 20px 0;
    }

    table.med-table {
        width: 100%;
        border-collapse: collapse;
        background-color: #102238;
        font-family: sans-serif;
        font-size: 14px;
    }

    table.med-table thead th {
        background-color: #173650;
        color: #50DDD2;
        font-weight: 700;
        padding: 16px 14px;
        text-align: left;
        white-space: nowrap;
        border-bottom: 2px solid #36CFC5;
    }

    table.med-table tbody td {
        color: #E4EDF5;
        padding: 14px;
        border-bottom: 1px solid #29445C;
        white-space: nowrap;
    }

    table.med-table tbody tr:nth-child(odd) {
        background-color: #102238;
    }

    table.med-table tbody tr:nth-child(even) {
        background-color: #172D43;
    }

    table.med-table tbody tr:hover {
        background-color: #24445C;
        transition: background-color 0.2s ease;
    }

    table.med-table tbody tr:last-child td {
        border-bottom: none;
    }
    </style>

    <div class="med-table-container">
    """

    custom_html += table_html
    custom_html += "</div>"

    st.html(custom_html)


# --------------------------------------------------
# PAGE 1: OVERVIEW DASHBOARD
# --------------------------------------------------

if page == "Overview":

    st.markdown("# Healthcare Intelligence Dashboard")

    st.markdown(
        '<p class="mi-subtitle">Monitor medicine availability, '
        'identify supply risks and support informed decisions.</p>',
        unsafe_allow_html=True
    )

    st.caption("SIMULATED DATA | ANALYSIS DATE: 09 DECEMBER 2026")

    st.divider()

    st.markdown("### System Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card(
            "Healthcare Facilities",
            facility_count,
            "🏥",
            "Facilities monitored"
        )

    with c2:
        metric_card(
            "Medicines Tracked",
            medicine_count,
            "💊",
            "Medicine categories"
        )

    with c3:
        metric_card(
            "Stockout Risk Records",
            stockout_count,
            "⚠️",
            "Require replenishment review"
        )

    with c4:
        metric_card(
            "Expiry Alerts",
            expiry_count,
            "⌛",
            "Expired or expiring soon"
        )

    st.write("")

    left, right = st.columns([1.4, 1])

    # MEDICINE STOCK DISTRIBUTION
    with left:

        st.markdown("### Medicine Stock Distribution")

        medicine_stock = (
            df.groupby("medicine")["current_stock"]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            medicine_stock,
            x="medicine",
            y="current_stock",
            color="medicine",
            text="current_stock",
            title="Available Stock by Medicine"
        )

        fig.update_traces(
            textposition="outside",
            marker_line_width=0
        )

        fig.update_layout(
            showlegend=False,
            xaxis_title="Medicine",
            yaxis_title="Available Units"
        )

        st.plotly_chart(
            chart_layout(fig),
            use_container_width=True,
            config={"displayModeBar": False}
        )

    # INVENTORY RISK DISTRIBUTION
    with right:

        st.markdown("### Inventory Risk Distribution")

        risk_counts = pd.DataFrame({
            "Status": [
                "Replenishment Attention",
                "Sufficient for Lead Time"
            ],
            "Records": [
                stockout_count,
                len(stockout_df) - stockout_count
            ]
        })

        fig = px.pie(
            risk_counts,
            names="Status",
            values="Records",
            hole=0.65,
            title="Stockout Screening"
        )

        fig.update_traces(
            textinfo="percent",
            textposition="inside",
            textfont=dict(
                family="Inter, sans-serif",
                size=12,
                color="#FFFFFF"
            ),
            hovertemplate=(
                "%{label}<br>"
                "Records: %{value}<br>"
                "Share: %{percent}"
                "<extra></extra>"
            )
        )

        st.plotly_chart(
            chart_layout(fig),
            use_container_width=True,
            config={"displayModeBar": False}
        )

    # PRIORITY ALERTS
    st.divider()

    st.markdown("### Priority Alerts")

    alerts = []

    for _, row in stockout_df.iterrows():

        if row["inventory_status"] == "Replenishment Attention":

            alerts.append(
                f"STOCKOUT RISK: {row['medicine']} at "
                f"{row['facility']} has {row['days_of_stock']} "
                f"days of stock coverage."
            )

    for _, row in expiry_df.iterrows():

        if row["expiry_status"] in ["Expired", "Expiring Soon"]:

            alerts.append(
                f"EXPIRY ALERT: {row['medicine']} at "
                f"{row['facility']} - {row['expiry_status']}."
            )

    if alerts:

        for alert in alerts:

            st.markdown(
                f'<div class="mi-alert">⚠️ {alert}</div>',
                unsafe_allow_html=True
            )

    else:

        st.success("No immediate inventory alerts detected.")

    # INVENTORY SNAPSHOT
    st.divider()

    st.markdown("### Inventory Snapshot")

    show_table(
        df[[
            "facility",
            "medicine",
            "current_stock",
            "daily_consumption",
            "incoming_stock",
            "expiry_date"
        ]]
    )


# --------------------------------------------------
# PAGE 2: MEDICINE INVENTORY
# --------------------------------------------------

elif page == "Medicine Inventory":

    st.title("Medicine Inventory")

    st.caption(
        "Centralised view of medicine availability across facilities."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Available Units", total_stock)

    with col2:
        st.metric("Inventory Records", len(df))

    st.divider()

    facility_filter = st.selectbox(
        "Filter by Healthcare Facility",
        ["All Facilities"] + sorted(
            df["facility"].unique().tolist()
        )
    )

    filtered_df = df.copy()

    if facility_filter != "All Facilities":

        filtered_df = filtered_df[
            filtered_df["facility"] == facility_filter
        ]

    st.markdown("### Inventory Records")

    show_table(filtered_df)


# --------------------------------------------------
# PAGE 3: STOCKOUT INTELLIGENCE
# --------------------------------------------------

elif page == "Stockout Intelligence":

    st.title("Predictive Stockout Intelligence")

    st.caption(
        "Preliminary stock coverage and replenishment risk screening."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Risk Records", stockout_count)

    with col2:
        st.metric(
            "Facilities Monitored",
            stockout_df["facility"].nunique()
        )

    st.divider()

    st.markdown("### Stock Coverage Analysis")

    fig = px.bar(
        stockout_df,
        x="medicine",
        y="days_of_stock",
        color="facility",
        barmode="group",
        title="Days of Stock Available by Facility"
    )

    fig.update_layout(
        xaxis_title="Medicine",
        yaxis_title="Days of Coverage"
    )

    st.plotly_chart(
        chart_layout(fig),
        use_container_width=True
    )

    st.markdown("### Replenishment Risk Records")

    show_table(stockout_df)


# --------------------------------------------------
# PAGE 4: EXPIRY INTELLIGENCE
# --------------------------------------------------

elif page == "Expiry Intelligence":

    st.title("Medicine Expiry Intelligence")

    st.caption(
        "Monitor expiry dates and identify medicines requiring review."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Expiry Alerts", expiry_count)

    with col2:
        st.metric(
            "Within Shelf Life",
            int(
                (expiry_df["expiry_status"] == "Within Shelf Life").sum()
            )
        )

    st.divider()

    st.markdown("### Remaining Shelf Life")

    fig = px.bar(
        expiry_df,
        x="medicine",
        y="days_to_expiry",
        color="expiry_status",
        barmode="group",
        title="Days Remaining Before Expiry"
    )

    st.plotly_chart(
        chart_layout(fig),
        use_container_width=True
    )

    st.markdown("### Expiry Monitoring Records")

    show_table(expiry_df)


# --------------------------------------------------
# PAGE 5: SMART REDISTRIBUTION
# --------------------------------------------------

elif page == "Smart Redistribution":

    st.title("Smart Resource Redistribution")

    st.caption(
        "Identify potential medicine transfers between healthcare facilities."
    )

    st.metric(
        "Potential Transfer Opportunities",
        redistribution_count
    )

    st.divider()

    if redistribution_df.empty:

        st.success(
            "No potential redistribution opportunities identified."
        )

    else:

        total_transfer = redistribution_df[
            "suggested_quantity"
        ].sum()

        st.metric(
            "Total Suggested Transfer Units",
            f"{total_transfer:.1f}"
        )

        st.markdown("### Facility Transfer Recommendations")

        fig = px.bar(
            redistribution_df,
            x="medicine",
            y="suggested_quantity",
            color="donor_facility",
            barmode="group",
            title="Suggested Redistribution Quantities"
        )

        st.plotly_chart(
            chart_layout(fig),
            use_container_width=True
        )

        show_table(redistribution_df)

    st.warning(
        "All transfers are proposals only. Verify expiry, availability, "
        "transportation and authorisation before execution."
    )


# --------------------------------------------------
# PAGE 6: PROCUREMENT PLANNING
# --------------------------------------------------

elif page == "Procurement Planning":

    st.title("Intelligent Procurement Planning")

    st.caption(
        "Preliminary purchase estimates based on inventory and consumption."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Suggested Purchase",
            f"{total_purchase:.1f} units"
        )

    with col2:
        st.metric(
            "Purchase Recommendations",
            int(
                (procurement_df["suggested_purchase"] > 0).sum()
            )
        )

    st.divider()

    st.markdown("### Purchase Quantity Analysis")

    fig = px.bar(
        procurement_df,
        x="medicine",
        y="suggested_purchase",
        color="facility",
        barmode="group",
        title="Suggested Procurement by Facility"
    )

    st.plotly_chart(
        chart_layout(fig),
        use_container_width=True
    )

    st.markdown("### Procurement Records")

    show_table(procurement_df)

    st.info(
        "Procurement quantities are preliminary estimates. "
        "Review proposed redistribution before finalising purchases."
    )


# --------------------------------------------------
# PAGE 7: DECISION INTELLIGENCE
# --------------------------------------------------

elif page == "Decision Intelligence":

    st.title("Decision Intelligence")

    st.caption(
        "Consolidated rule-based insights from all intelligence modules."
    )

    st.markdown("### System-Generated Insights")

    for index, insight in enumerate(insights, start=1):

        if insight.startswith("IMPORTANT:"):

            st.warning(insight)

        elif insight.startswith("STOCKOUT RISK"):

            st.error(f"**{index}.** {insight}")

        elif insight.startswith("EXPIRY ALERT"):

            st.warning(f"**{index}.** {insight}")

        elif insight.startswith("REDISTRIBUTION"):

            st.info(f"**{index}.** {insight}")

        else:

            st.success(f"**{index}.** {insight}")

    st.divider()

    st.markdown("### Decision Summary")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Stockout Risks", stockout_count)

    with col2:
        st.metric("Expiry Alerts", expiry_count)

    with col3:
        st.metric("Potential Transfers", redistribution_count)

    st.caption(
        "These insights are generated using predefined decision rules "
        "and simulated inventory data. They are not autonomous AI approvals."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown(
    """
    <div class="mi-footer">
        ✦ MEDINTELLIGENCE |
        Healthcare Supply Intelligence Platform<br>
        Hackathon Prototype | Simulated Data |
        Human Review Required
    </div>
    """,
    unsafe_allow_html=True
)
