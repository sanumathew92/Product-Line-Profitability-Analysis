"""
===========================================================
Product Line Profitability Analysis Dashboard
===========================================================

Business Analytics Dashboard

Author : Sanu Mathew

===========================================================
"""

import streamlit as st

from utils.data_loader import load_data

# ==========================================================
# Page Configuration
# ==========================================================

st.set_page_config(
    page_title="Product Line Profitability Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# Load Dataset
# ==========================================================

df = load_data()

# ==========================================================
# Sidebar
# ==========================================================

st.sidebar.title("📊 Dashboard Navigation")

st.sidebar.success(
    """
Select a dashboard from the left navigation.

Available Modules

• Product Profitability

• Division Performance

• Cost Diagnostics

• Profit Concentration

• Geographic Analysis

• Factory Analysis

• Executive Summary
"""
)

st.sidebar.markdown("---")

st.sidebar.info(
    f"""
Dataset Records

Rows : **{len(df):,}**

Products : **{df['Product_Name'].nunique()}**

Factories : **{df['Factory'].nunique()}**

Regions : **{df['Region'].nunique()}**
"""
)

# ==========================================================
# Home Page
# ==========================================================

st.title("🍫 Product Line Profitability Analysis")

st.markdown(
"""
### Executive Business Intelligence Dashboard

This dashboard provides an end-to-end business analytics solution for evaluating product profitability, cost efficiency, geographic performance, factory contribution, and profit concentration.

---

### Dashboard Modules

✅ Product Profitability Overview

- Product KPI Cards
- Revenue Leaderboard
- Profit Leaderboard
- Margin Analysis

---

✅ Division Performance

- Revenue vs Profit
- Margin Distribution
- Revenue Share
- Monthly Trend

---

✅ Cost Diagnostics

- Cost Structure
- Cost vs Revenue
- Margin Risk
- Cost Efficiency

---

✅ Profit Concentration

- Pareto Analysis
- ABC Classification
- Revenue Dependency
- Profit Dependency

---

✅ Geographic Analysis

- Region Performance
- State Analysis
- City Analysis
- Geographic Rankings

---

✅ Factory Analysis

- Factory Revenue
- Factory Profit
- Factory Efficiency
- Factory Contribution

---

✅ Executive Summary

- Overall KPIs
- Business Health
- Key Recommendations
- Executive Insights
"""
)

st.markdown("---")

# ==========================================================
# Executive KPIs
# ==========================================================

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Revenue",
    f"${df['Sales'].sum():,.0f}"
)

c2.metric(
    "Profit",
    f"${df['Gross_Profit'].sum():,.0f}"
)

c3.metric(
    "Margin",
    f"{(df['Gross_Profit'].sum()/df['Sales'].sum()*100):.2f}%"
)

c4.metric(
    "Orders",
    f"{df['Order_ID'].nunique():,}"
)

st.markdown("---")

st.success(
"""
### 👈 Select any dashboard from the left sidebar to begin the analysis.
"""
)

st.caption(
"""
Business Analytics | Streamlit | Python | Plotly
"""
)