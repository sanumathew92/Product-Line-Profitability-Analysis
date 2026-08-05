import streamlit as st

from utils.data_loader import load_data
from utils.filters import sidebar_filters
from utils.metrics import calculate_kpis
from utils.business_summary import (
    region_summary,
    state_summary,
    city_summary
)

from utils.helpers import format_currency

from utils.charts import (
    revenue_profit_bar,
    margin_bar,
    revenue_share_pie,
    profit_share_pie,
    top_profit_chart,
    ranking_chart
)

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Geographic Analysis",
    page_icon="🌎",
    layout="wide"
)

st.title("🌎 Geographic Performance Dashboard")

# ==========================================================
# Load Data
# ==========================================================

df = load_data()

filtered_df = sidebar_filters(df)

# ==========================================================
# Executive KPIs
# ==========================================================

kpi = calculate_kpis(filtered_df)

c1, c2, c3, c4 = st.columns(4)

c1.metric("Revenue", format_currency(kpi["Revenue"]))
c2.metric("Profit", format_currency(kpi["Profit"]))
c3.metric("Regions", filtered_df["Region"].nunique())
c4.metric("Cities", filtered_df["City"].nunique())

# ==========================================================
# Region Summary
# ==========================================================

region = region_summary(filtered_df)

# Expected Columns
# Region
# Revenue
# Cost
# Profit
# Margin

# ==========================================================
# Region Revenue vs Profit
# ==========================================================

st.markdown("---")
st.subheader("Revenue vs Profit by Region")

fig = revenue_profit_bar(
    region,
    "Region"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Region Margin
# ==========================================================

st.markdown("---")
st.subheader("Region Margin Comparison")

fig = margin_bar(
    region,
    "Region"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# Region Revenue & Profit Contribution
# ==========================================================

st.markdown("---")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Revenue Contribution")

    fig = revenue_share_pie(
        region,
        "Region"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    st.subheader("Profit Contribution")

    fig = profit_share_pie(
        region,
        "Region"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================================
# State Performance
# ==========================================================

state = state_summary(filtered_df)

st.markdown("---")

st.subheader("Top 10 States by Profit")

fig = top_profit_chart(
    state,
    "State_Province"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================================
# City Performance
# ==========================================================

city = city_summary(filtered_df)

left, right = st.columns(2)

with left:

    st.subheader("Top 10 Cities")

    fig = ranking_chart(

        city.sort_values(
            "Profit",
            ascending=False
        ).head(10),

        "City",

        "Profit",

        "Top Cities by Profit"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader("Bottom 10 Cities")

    fig = ranking_chart(

        city.sort_values(
            "Profit"
        ).head(10),

        "City",

        "Profit",

        "Bottom Cities by Profit"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# ==========================================================
# Region Summary Table
# ==========================================================

st.markdown("---")

st.subheader("Region Performance Summary")

st.dataframe(
    region,
    use_container_width=True,
    hide_index=True
)

# ==========================================================
# State Summary
# ==========================================================

st.markdown("---")

st.subheader("Top Performing States")

st.dataframe(

    state.sort_values(
        "Profit",
        ascending=False
    ).head(10),

    use_container_width=True,

    hide_index=True

)

# ==========================================================
# Business Insights
# ==========================================================

best_region = region.loc[
    region["Profit"].idxmax()
]

best_state = state.loc[
    state["Profit"].idxmax()
]

best_city = city.loc[
    city["Profit"].idxmax()
]

st.markdown("---")

st.subheader("📌 Business Insights")

st.success(f"""

### Geographic Highlights

🏆 Best Performing Region:
**{best_region['Region']}**

Revenue:
**{format_currency(best_region['Revenue'])}**

Profit:
**{format_currency(best_region['Profit'])}**

---

🏆 Best State:
**{best_state['State_Province']}**

Profit:
**{format_currency(best_state['Profit'])}**

---

🏆 Best City:
**{best_city['City']}**

Profit:
**{format_currency(best_city['Profit'])}**

---

Overall Business Margin:
**{kpi['Margin']:.2f}%**

""")