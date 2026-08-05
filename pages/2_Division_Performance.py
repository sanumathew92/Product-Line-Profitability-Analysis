import streamlit as st

from utils.data_loader import load_data
from utils.filters import sidebar_filters
from utils.metrics import calculate_kpis
from utils.business_summary import division_summary
from utils.helpers import format_currency

from utils.charts import (
    revenue_profit_bar,
    margin_bar,
    revenue_share_pie,
    profit_share_pie,
    monthly_sales
)

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Division Performance",
    page_icon="🏢",
    layout="wide"
)

st.title("🏢 Division Performance Dashboard")

# ==========================================================
# Load Data
# ==========================================================

df = load_data()

# ==========================================================
# Sidebar Filters
# ==========================================================

filtered_df = sidebar_filters(df)

# ==========================================================
# KPI Cards
# ==========================================================

kpi = calculate_kpis(filtered_df)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Revenue",
    format_currency(kpi["Revenue"])
)

c2.metric(
    "Profit",
    format_currency(kpi["Profit"])
)

c3.metric(
    "Margin",
    f"{kpi['Margin']:.2f}%"
)

c4.metric(
    "Orders",
    f"{kpi['Orders']:,}"
)

# ==========================================================
# Division Summary
# ==========================================================

division = division_summary(filtered_df)

# Expected Columns:
# Division
# Revenue
# Cost
# Profit
# Margin

# ==========================================================
# Revenue vs Profit
# ==========================================================

st.markdown("---")

st.subheader("Revenue vs Profit")

fig = revenue_profit_bar(
    division,
    "Division"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Margin Analysis
# ==========================================================

st.markdown("---")

st.subheader("Division Profit Margin")

fig = margin_bar(
    division,
    "Division"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Revenue & Profit Share
# ==========================================================

st.markdown("---")

left, right = st.columns(2)

with left:

    st.subheader("Revenue Contribution")

    fig = revenue_share_pie(
        division,
        "Division"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader("Profit Contribution")

    fig = profit_share_pie(
        division,
        "Division"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================================
# Monthly Trend
# ==========================================================

st.markdown("---")

st.subheader("Monthly Revenue Trend")

fig = monthly_sales(
    filtered_df,
    "Division"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Division Performance Table
# ==========================================================

st.markdown("---")

st.subheader("Division Summary Table")

st.dataframe(
    division,
    use_container_width=True,
    hide_index=True
)

# ==========================================================
# Business Insights
# ==========================================================

best_revenue = division.loc[
    division["Revenue"].idxmax(),
    "Division"
]

best_profit = division.loc[
    division["Profit"].idxmax(),
    "Division"
]

best_margin = division.loc[
    division["Margin"].idxmax(),
    "Division"
]

st.markdown("---")

st.subheader("📌 Business Insights")

st.success(f"""
### Key Findings

• 🏆 **Highest Revenue Division:** {best_revenue}

• 💰 **Highest Profit Division:** {best_profit}

• 📈 **Highest Margin Division:** {best_margin}

• 💵 Total Revenue: {format_currency(kpi["Revenue"])}

• 💹 Total Profit: {format_currency(kpi["Profit"])}

• 📊 Overall Margin: {kpi["Margin"]:.2f}%
""")

