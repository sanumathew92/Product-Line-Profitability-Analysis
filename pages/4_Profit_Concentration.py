import streamlit as st
import pandas as pd

from utils.data_loader import load_data
from utils.filters import sidebar_filters
from utils.metrics import calculate_kpis
from utils.helpers import format_currency
from utils.business_summary import product_summary

from utils.charts import (
    top_revenue_chart,
    top_profit_chart,
    abc_distribution
)

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Profit Concentration",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Profit Concentration Analysis")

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

c1.metric("Revenue", format_currency(kpi["Revenue"]))
c2.metric("Profit", format_currency(kpi["Profit"]))
c3.metric("Products", f"{kpi['Products']:,}")
c4.metric("Margin", f"{kpi['Margin']:.2f}%")

# ==========================================================
# Product Summary
# ==========================================================

summary = product_summary(filtered_df)

# Expected Columns:
# Product_Name
# Revenue
# Cost
# Profit
# Margin
# ABC_Class

# ==========================================================
# Revenue Pareto
# ==========================================================

st.markdown("---")
st.subheader("Top Revenue Products")

fig = top_revenue_chart(
    summary,
    "Product_Name",
    top_n=10
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Profit Pareto
# ==========================================================

st.markdown("---")
st.subheader("Top Profit Products")

fig = top_profit_chart(
    summary,
    "Product_Name",
    top_n=10
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# ABC Distribution
# ==========================================================

st.markdown("---")
st.subheader("ABC Product Distribution")

fig = abc_distribution(filtered_df)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# ABC Summary Table
# ==========================================================

st.markdown("---")
st.subheader("ABC Product Summary")

abc_summary = (

    summary

    .groupby("ABC_Class", as_index=False)

    .agg(

        Products=("Product_Name", "count"),

        Revenue=("Revenue", "sum"),

        Profit=("Profit", "sum")

    )

)

abc_summary["Revenue %"] = (

    abc_summary["Revenue"]

    /

    abc_summary["Revenue"].sum()

    *100

).round(2)

abc_summary["Profit %"] = (

    abc_summary["Profit"]

    /

    abc_summary["Profit"].sum()

    *100

).round(2)

st.dataframe(
    abc_summary,
    use_container_width=True,
    hide_index=True
)

# ==========================================================
# Top Revenue Products Table
# ==========================================================

st.markdown("---")
st.subheader("Top 10 Products")

top10 = (

    summary

    .sort_values("Revenue", ascending=False)

    .head(10)

)

st.dataframe(
    top10,
    use_container_width=True,
    hide_index=True
)

# ==========================================================
# Business Insights
# ==========================================================

best_product = summary.iloc[0]

a_products = (
    summary["ABC_Class"] == "A"
).sum()

b_products = (
    summary["ABC_Class"] == "B"
).sum()

c_products = (
    summary["ABC_Class"] == "C"
).sum()

st.markdown("---")
st.subheader("📌 Business Insights")

st.success(f"""

### Key Findings

• 🥇 Highest Revenue Product:
**{best_product['Product_Name']}**

• 💰 Revenue:
**{format_currency(best_product['Revenue'])}**

• 📈 Profit:
**{format_currency(best_product['Profit'])}**

• 🟢 Category A Products:
**{a_products}**

• 🟡 Category B Products:
**{b_products}**

• 🔴 Category C Products:
**{c_products}**

• Overall Business Margin:
**{kpi['Margin']:.2f}%**

""")