import streamlit as st

from utils.data_loader import load_data
from utils.filters import sidebar_filters
from utils.metrics import calculate_kpis

from utils.business_summary import (
    factory_summary,
    factory_product_summary
)

from utils.helpers import format_currency

from utils.charts import (
    revenue_profit_bar,
    margin_bar,
    revenue_share_pie,
    profit_share_pie,
    ranking_chart,
    factory_efficiency_chart
)

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Factory Analysis",
    page_icon="🏭",
    layout="wide"
)

st.title("🏭 Factory Performance Dashboard")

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
    "Profit",
    format_currency(kpi["Profit"])
)

c3.metric(
    "Factories",
    filtered_df["Factory"].nunique()
)

c4.metric(
    "Margin",
    f"{kpi['Margin']:.2f}%"
)

# ==========================================================
# Factory Summary
# ==========================================================

factory = factory_summary(filtered_df)

# Expected Columns
#
# Factory
# Revenue
# Cost
# Profit
# Margin
# Efficiency

# ==========================================================
# Revenue vs Profit
# ==========================================================

st.markdown("---")

st.subheader("Revenue vs Profit")

fig = revenue_profit_bar(
    factory,
    "Factory"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Margin Comparison
# ==========================================================

st.markdown("---")

st.subheader("Factory Margin")

fig = margin_bar(
    factory,
    "Factory"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Revenue / Profit Contribution
# ==========================================================

st.markdown("---")

left,right = st.columns(2)

with left:

    st.subheader("Revenue Contribution")

    fig = revenue_share_pie(
        factory,
        "Factory"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader("Profit Contribution")

    fig = profit_share_pie(
        factory,
        "Factory"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================================
# Factory Efficiency
# ==========================================================

st.markdown("---")

st.subheader("Factory Efficiency")

fig = factory_efficiency_chart(factory)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Factory Ranking
# ==========================================================

st.markdown("---")

st.subheader("Factory Profit Ranking")

fig = ranking_chart(

    factory,

    "Factory",

    "Profit",

    "Factory Profit Ranking"

)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Factory Products
# ==========================================================

st.markdown("---")

st.subheader("Products Manufactured by Factory")

products = factory_product_summary(filtered_df)

st.dataframe(
    products,
    use_container_width=True,
    hide_index=True
)

# ==========================================================
# Factory Summary Table
# ==========================================================

st.markdown("---")

st.subheader("Factory Summary")

st.dataframe(
    factory,
    use_container_width=True,
    hide_index=True
)

# ==========================================================
# Business Insights
# ==========================================================

best_factory = factory.loc[
    factory["Profit"].idxmax()
]

highest_margin = factory.loc[
    factory["Margin"].idxmax()
]

highest_efficiency = factory.loc[
    factory["Efficiency"].idxmax()
]

lowest_factory = factory.loc[
    factory["Profit"].idxmin()
]

st.markdown("---")

st.subheader("📌 Business Insights")

st.success(f"""

### Factory Performance Summary

🏆 Highest Revenue Factory

**{factory.loc[factory['Revenue'].idxmax(),'Factory']}**

Revenue:
**{format_currency(factory['Revenue'].max())}**

---

💰 Highest Profit Factory

**{best_factory['Factory']}**

Profit:
**{format_currency(best_factory['Profit'])}**

---

📈 Highest Margin Factory

**{highest_margin['Factory']}**

Margin:
**{highest_margin['Margin']:.2f}%**

---

⚙️ Most Efficient Factory

**{highest_efficiency['Factory']}**

Efficiency:
**{highest_efficiency['Efficiency']:.2f}**

---

⚠️ Lowest Performing Factory

**{lowest_factory['Factory']}**

Profit:
**{format_currency(lowest_factory['Profit'])}**

""")