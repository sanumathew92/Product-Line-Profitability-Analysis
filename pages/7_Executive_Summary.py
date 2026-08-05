import streamlit as st

from utils.data_loader import load_data
from utils.filters import sidebar_filters
from utils.metrics import calculate_kpis

from utils.business_summary import (
    executive_summary,
    product_summary,
    division_summary,
    region_summary,
    factory_summary
)

from utils.helpers import format_currency

from utils.charts import (
    executive_bar,
    revenue_share_pie,
    top_revenue_chart,
    top_profit_chart
)

# ==========================================================
# Page Config
# ==========================================================

st.set_page_config(
    page_title="Executive Dashboard",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Executive Business Dashboard")

# ==========================================================
# Load Data
# ==========================================================

df = load_data()

filtered_df = sidebar_filters(df)

# ==========================================================
# KPIs
# ==========================================================

kpi = calculate_kpis(filtered_df)

c1,c2,c3,c4 = st.columns(4)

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
# Executive KPI Chart
# ==========================================================

st.markdown("---")

st.subheader("Executive KPI Overview")

fig = executive_bar(filtered_df)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Revenue Contribution
# ==========================================================

division = division_summary(filtered_df)

st.markdown("---")

st.subheader("Revenue Contribution by Division")

fig = revenue_share_pie(
    division,
    "Division"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Top Revenue Products
# ==========================================================

product = product_summary(filtered_df)

left,right = st.columns(2)

with left:

    st.subheader("Top Revenue Products")

    fig = top_revenue_chart(
        product,
        "Product_Name"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader("Top Profit Products")

    fig = top_profit_chart(
        product,
        "Product_Name"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================================
# Executive Summary Table
# ==========================================================

summary = executive_summary(filtered_df)

st.markdown("---")

st.subheader("Executive Business Summary")

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)

# ==========================================================
# Key Business Insights
# ==========================================================

region = region_summary(filtered_df)
factory = factory_summary(filtered_df)

best_product = product.loc[
    product["Profit"].idxmax(),
    "Product_Name"
]

best_factory = factory.loc[
    factory["Profit"].idxmax(),
    "Factory"
]

best_region = region.loc[
    region["Profit"].idxmax(),
    "Region"
]

best_division = division.loc[
    division["Profit"].idxmax(),
    "Division"
]

highest_margin_factory = factory.loc[
    factory["Margin"].idxmax(),
    "Factory"
]

st.markdown("---")

st.subheader("📌 Executive Insights")

st.success(f"""

### Overall Business Performance

🏆 Best Revenue Product:
**{product.loc[product['Revenue'].idxmax(),'Product_Name']}**

💰 Best Profit Product:
**{best_product}**

🏭 Best Factory:
**{best_factory}**

🌎 Best Region:
**{best_region}**

🏢 Best Division:
**{best_division}**

📈 Highest Margin Factory:
**{highest_margin_factory}**

💵 Total Revenue:
**{format_currency(kpi['Revenue'])}**

💰 Total Profit:
**{format_currency(kpi['Profit'])}**

📊 Overall Margin:
**{kpi['Margin']:.2f}%**

""")

# ==========================================================
# Recommendations
# ==========================================================

st.markdown("---")

st.subheader("📋 Strategic Recommendations")

st.info("""

### Recommendations

• Increase inventory allocation for the highest revenue products.

• Expand production capacity in the best-performing factory.

• Focus marketing investments on high-performing divisions.

• Improve profitability of low-margin products.

• Monitor high-cost products for cost optimization.

• Reassess production strategy for the lowest-performing factory.

• Increase sales efforts in underperforming regions and cities.

• Prioritize Category A products for revenue growth.

""")