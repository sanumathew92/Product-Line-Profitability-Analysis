import streamlit as st

from utils.data_loader import load_data
from utils.filters import sidebar_filters
from utils.metrics import calculate_kpis
from utils.helpers import format_currency

from utils.charts import (
    cost_distribution,
    cost_boxplot,
    cost_vs_sales_scatter,
    margin_distribution,
    revenue_cost_scatter
)

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Cost Diagnostics",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Cost vs Margin Diagnostics")

# ==========================================================
# Load Data
# ==========================================================

df = load_data()

# ==========================================================
# Sidebar Filters
# ==========================================================

filtered_df = sidebar_filters(df)

# ==========================================================
# Executive KPIs
# ==========================================================

kpi = calculate_kpis(filtered_df)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Revenue",
    format_currency(kpi["Revenue"])
)

c2.metric(
    "Cost",
    format_currency(kpi["Cost"])
)

c3.metric(
    "Profit",
    format_currency(kpi["Profit"])
)

c4.metric(
    "Margin",
    f"{kpi['Margin']:.2f}%"
)

# ==========================================================
# Cost Distribution
# ==========================================================

st.markdown("---")

st.subheader("Cost Distribution")

fig = cost_distribution(filtered_df)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Cost Boxplot
# ==========================================================

st.markdown("---")

st.subheader("Cost Box Plot")

fig = cost_boxplot(filtered_df)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Margin Distribution
# ==========================================================

st.markdown("---")

st.subheader("Profit Margin Distribution")

fig = margin_distribution(filtered_df)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Cost vs Sales
# ==========================================================

st.markdown("---")

st.subheader("Cost vs Sales")

fig = cost_vs_sales_scatter(filtered_df)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Revenue vs Cost
# ==========================================================

st.markdown("---")

st.subheader("Revenue vs Cost")

fig = revenue_cost_scatter(filtered_df)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# High Cost Products
# ==========================================================

st.markdown("---")

st.subheader("Top 10 Highest Cost Products")

high_cost = (

    filtered_df

    .groupby("Product_Name", as_index=False)

    .agg(

        Revenue=("Sales", "sum"),

        Cost=("Cost", "sum"),

        Profit=("Gross_Profit", "sum")

    )

)

high_cost["Margin"] = (

    high_cost["Profit"]

    /

    high_cost["Revenue"]

    *100

).round(2)

high_cost = (

    high_cost

    .sort_values("Cost", ascending=False)

    .head(10)

)

st.dataframe(

    high_cost,

    hide_index=True,

    use_container_width=True

)

# ==========================================================
# Low Margin Products
# ==========================================================

st.markdown("---")

st.subheader("Lowest Margin Products")

low_margin = (

    filtered_df

    .groupby("Product_Name", as_index=False)

    .agg(

        Revenue=("Sales", "sum"),

        Cost=("Cost", "sum"),

        Profit=("Gross_Profit", "sum")

    )

)

low_margin["Margin"] = (

    low_margin["Profit"]

    /

    low_margin["Revenue"]

    *100

).round(2)

low_margin = (

    low_margin

    .sort_values("Margin")

    .head(10)

)

st.dataframe(

    low_margin,

    hide_index=True,

    use_container_width=True

)

# ==========================================================
# Business Insights
# ==========================================================

highest_cost = high_cost.iloc[0]

lowest_margin = low_margin.iloc[0]

st.markdown("---")

st.subheader("📌 Business Insights")

st.success(f"""

### Key Findings

• 💸 Highest Cost Product:
**{highest_cost['Product_Name']}**

• Total Cost:
**{format_currency(highest_cost['Cost'])}**

• 📉 Lowest Margin Product:
**{lowest_margin['Product_Name']}**

• Margin:
**{lowest_margin['Margin']:.2f}%**

• Overall Business Margin:
**{kpi['Margin']:.2f}%**

• Total Operating Cost:
**{format_currency(kpi['Cost'])}**

""")