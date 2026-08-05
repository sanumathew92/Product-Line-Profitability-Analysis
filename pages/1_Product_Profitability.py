import streamlit as st
import pandas as pd

from utils.data_loader import load_data
from utils.filters import sidebar_filters

from utils.metrics import (
    calculate_kpis,
    top_product_kpis
)

from utils.business_summary import (
    product_summary,
    division_summary,
    factory_summary
)

from utils.charts import (
    executive_bar,
    top_revenue_chart,
    top_profit_chart,
    revenue_share_pie,
    monthly_sales
)

from utils.helpers import format_currency

st.set_page_config(
    page_title="Product Profitability",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Product Profitability Dashboard")

# =====================================================
# Load Data
# =====================================================

df = load_data()

# =====================================================
# Sidebar Filters
# =====================================================

filtered_df = sidebar_filters(df)

# =====================================================
# Executive KPIs
# =====================================================

kpi = calculate_kpis(filtered_df)

c1,c2,c3,c4,c5,c6 = st.columns(6)

c1.metric("Revenue",format_currency(kpi["Revenue"]))
c2.metric("Cost",format_currency(kpi["Cost"]))
c3.metric("Profit",format_currency(kpi["Profit"]))
c4.metric("Margin",f'{kpi["Margin"]:.2f}%')
c5.metric("Orders",f'{kpi["Orders"]:,}')
c6.metric("Products",f'{kpi["Products"]:,}')

# =====================================================
# Top Product KPI Strip
# =====================================================

top = top_product_kpis(filtered_df)

st.markdown("---")

k1,k2,k3,k4,k5 = st.columns(5)

k1.success(f"🥇 Revenue\n\n{top['Best Revenue Product']}")

k2.success(f"💰 Profit\n\n{top['Best Profit Product']}")

k3.success(f"📈 Margin\n\n{top['Highest Margin Product']}")

k4.success(f"📦 Units\n\n{top['Highest Selling Product']}")

k5.success(f"🏭 Factory\n\n{top['Factory']}")

# =====================================================
# Executive Chart
# =====================================================

st.markdown("---")

fig = executive_bar(filtered_df)

st.plotly_chart(fig,use_container_width=True)

# =====================================================
# Product Charts
# =====================================================

summary = product_summary(filtered_df)

left,right = st.columns(2)

with left:

    fig = top_revenue_chart(
        summary,
        "Product_Name"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    fig = top_profit_chart(
        summary,
        "Product_Name"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# Revenue Contribution
# =====================================================

division = division_summary(filtered_df)

factory = factory_summary(filtered_df)

left,right = st.columns(2)

with left:

    fig = revenue_share_pie(
        division,
        "Division"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    fig = revenue_share_pie(
        factory,
        "Factory"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================================================
# Product Leaderboard
# =====================================================

st.markdown("---")

st.subheader("🏆 Product Leaderboard")

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)

# =====================================================
# Monthly Trend
# =====================================================

st.markdown("---")

st.subheader("📅 Monthly Revenue Trend")

fig = monthly_sales(
    filtered_df,
    "Division"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================================================
# Business Insights
# =====================================================

st.markdown("---")

st.subheader("📌 Business Insights")

best = summary.iloc[0]

st.success(f"""

• Highest Revenue Product : **{best['Product_Name']}**

• Revenue : **{format_currency(best['Revenue'])}**

• Profit : **{format_currency(best['Profit'])}**

• Margin : **{best['Margin']:.2f}%**

• Overall Business Margin : **{kpi['Margin']:.2f}%**

• Products Analysed : **{kpi['Products']}**

""")
