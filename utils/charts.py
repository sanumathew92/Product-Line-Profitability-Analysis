"""
===========================================================
Charts Utility
===========================================================

Reusable Plotly Charts

Product Line Profitability Analysis Dashboard

Author : Sanu Mathew
===========================================================
"""

import pandas as pd
import plotly.express as px

from utils.constants import *


# ==========================================================
# Default Plotly Layout
# ==========================================================

def apply_layout(fig):

    fig.update_layout(
        template="plotly_white",
        height=450,
        title_x=0.5,
        legend_title_text="",
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )

    return fig


# ==========================================================
# Executive KPI Comparison
# ==========================================================

def executive_bar(df):

    summary = pd.DataFrame({

        "Metric":[
            "Revenue",
            "Cost",
            "Profit"
        ],

        "Value":[
            df[SALES].sum(),
            df[COST].sum(),
            df[PROFIT].sum()
        ]

    })

    fig = px.bar(

        summary,

        x="Metric",

        y="Value",

        color="Metric",

        text_auto=".2s",

        title="Executive Business KPIs"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Generic Revenue vs Profit
# ==========================================================

def revenue_profit_bar(
        summary_df,
        category
):

    """
    summary_df must contain

    category
    Revenue
    Profit
    """

    fig = px.bar(

        summary_df,

        x=category,

        y=["Revenue","Profit"],

        barmode="group",

        text_auto=".2s",

        title=f"Revenue vs Profit by {category}"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Generic Margin Chart
# ==========================================================

def margin_bar(
        summary_df,
        category
):

    """
    summary_df must contain

    category
    Margin
    """

    fig = px.bar(

        summary_df,

        x=category,

        y="Margin",

        color="Margin",

        text_auto=".2f",

        title=f"Profit Margin by {category}"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Revenue Share Pie
# ==========================================================

def revenue_share_pie(
        summary_df,
        category
):

    fig = px.pie(

        summary_df,

        names=category,

        values="Revenue",

        hole=0.55,

        title=f"Revenue Contribution by {category}"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Profit Share Pie
# ==========================================================

def profit_share_pie(
        summary_df,
        category
):

    fig = px.pie(

        summary_df,

        names=category,

        values="Profit",

        hole=0.55,

        title=f"Profit Contribution by {category}"

    )

    apply_layout(fig)

    return fig

# ==========================================================
# Top Revenue Chart
# ==========================================================

def top_revenue_chart(
        summary_df,
        category,
        top_n=10
):

    chart = (
        summary_df
        .sort_values("Revenue", ascending=False)
        .head(top_n)
    )

    fig = px.bar(

        chart,

        x="Revenue",

        y=category,

        orientation="h",

        color="Revenue",

        text_auto=".2s",

        title=f"Top {top_n} {category} by Revenue"

    )

    fig.update_layout(
        yaxis=dict(categoryorder="total ascending")
    )

    apply_layout(fig)

    return fig


# ==========================================================
# Top Profit Chart
# ==========================================================

def top_profit_chart(
        summary_df,
        category,
        top_n=10
):

    chart = (
        summary_df
        .sort_values("Profit", ascending=False)
        .head(top_n)
    )

    fig = px.bar(

        chart,

        x="Profit",

        y=category,

        orientation="h",

        color="Profit",

        text_auto=".2s",

        title=f"Top {top_n} {category} by Profit"

    )

    fig.update_layout(
        yaxis=dict(categoryorder="total ascending")
    )

    apply_layout(fig)

    return fig


# ==========================================================
# Generic Ranking Chart
# ==========================================================

def ranking_chart(
        summary_df,
        category,
        metric,
        title
):

    chart = (
        summary_df
        .sort_values(metric, ascending=False)
    )

    fig = px.bar(

        chart,

        x=metric,

        y=category,

        orientation="h",

        color=metric,

        text_auto=".2s",

        title=title

    )

    fig.update_layout(
        yaxis=dict(categoryorder="total ascending")
    )

    apply_layout(fig)

    return fig


# ==========================================================
# Cost Distribution
# ==========================================================

def cost_distribution(df):

    fig = px.histogram(

        df,

        x=COST,

        nbins=30,

        title="Cost Distribution"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Cost vs Sales Scatter
# ==========================================================

def cost_vs_sales_scatter(df):

    fig = px.scatter(

        df,

        x=COST,

        y=SALES,

        size=SALES,

        color=PROFIT,

        hover_name=PRODUCT,

        title="Cost vs Sales"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Monthly Revenue Trend
# ==========================================================

def monthly_sales(
        df,
        category
):

    monthly = (

        df.groupby(
            ["Month_Name", category],
            as_index=False
        )

        .agg(
            Revenue=(SALES, "sum")
        )

    )

    month_order = [

        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"

    ]

    monthly["Month_Name"] = pd.Categorical(

        monthly["Month_Name"],

        categories=month_order,

        ordered=True

    )

    monthly = monthly.sort_values("Month_Name")

    fig = px.line(

        monthly,

        x="Month_Name",

        y="Revenue",

        color=category,

        markers=True,

        title=f"Monthly Revenue Trend by {category}"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# ABC Distribution
# ==========================================================

def abc_distribution(df):

    chart = (

        df[ABC]
        .value_counts()

        .reset_index()

    )

    chart.columns = [

        ABC,

        "Count"

    ]

    chart = chart.sort_values(ABC)

    fig = px.bar(

        chart,

        x=ABC,

        y="Count",

        color=ABC,

        text_auto=True,

        title="ABC Product Distribution"

    )

    apply_layout(fig)

    return fig

# ==========================================================
# Margin Distribution
# ==========================================================

def margin_distribution(df):

    fig = px.histogram(

        df,

        x=MARGIN,

        nbins=30,

        color_discrete_sequence=["steelblue"],

        title="Profit Margin Distribution"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Cost Boxplot
# ==========================================================

def cost_boxplot(df):

    fig = px.box(

        df,

        y=COST,

        points="outliers",

        title="Cost Distribution (Box Plot)"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Profit Boxplot
# ==========================================================

def profit_boxplot(df):

    fig = px.box(

        df,

        y=PROFIT,

        points="outliers",

        title="Profit Distribution"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Revenue vs Cost Scatter
# ==========================================================

def revenue_cost_scatter(df):

    fig = px.scatter(

        df,

        x=SALES,

        y=COST,

        size=UNITS,

        color=PROFIT,

        hover_name=PRODUCT,

        title="Revenue vs Cost"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Geographic Bubble Map
# ==========================================================

def geographic_scatter(

        df,

        lat="Latitude",

        lon="Longitude"

):

    if lat not in df.columns or lon not in df.columns:

        return None

    fig = px.scatter_mapbox(

        df,

        lat=lat,

        lon=lon,

        size=SALES,

        color=PROFIT,

        hover_name=CITY,

        zoom=3,

        height=600

    )

    fig.update_layout(

        mapbox_style="carto-positron",

        margin=dict(

            l=0,

            r=0,

            t=40,

            b=0

        )

    )

    return fig


# ==========================================================
# Factory Efficiency
# ==========================================================

def factory_efficiency_chart(df):

    fig = px.bar(

        df,

        x=FACTORY,

        y="Efficiency",

        color="Efficiency",

        text_auto=".2f",

        title="Factory Efficiency"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Pareto Chart
# ==========================================================

def pareto_chart(df):

    fig = px.bar(

        df,

        x=PRODUCT,

        y="Revenue",

        color="Revenue",

        text_auto=".2s",

        title="Pareto Analysis"

    )

    fig.update_layout(

        xaxis_tickangle=-45

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Revenue Waterfall
# ==========================================================

def revenue_waterfall(df):

    fig = px.bar(

        df,

        x=PRODUCT,

        y="Revenue",

        color="Revenue",

        title="Revenue Contribution"

    )

    fig.update_layout(

        xaxis_tickangle=-45

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Executive KPI Strip
# ==========================================================

def executive_kpi_strip(df):

    summary = pd.DataFrame({

        "Metric":[

            "Revenue",

            "Cost",

            "Profit",

            "Margin"

        ],

        "Value":[

            df[SALES].sum(),

            df[COST].sum(),

            df[PROFIT].sum(),

            round(

                df[PROFIT].sum()

                /

                df[SALES].sum()

                *100,

                2

            )

        ]

    })

    fig = px.bar(

        summary,

        x="Metric",

        y="Value",

        color="Metric",

        text_auto=True,

        title="Executive KPI Overview"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Top vs Bottom Products
# ==========================================================

def top_bottom_products(df):

    top = (

        df

        .sort_values(

            "Profit",

            ascending=False

        )

        .head(5)

    )

    bottom = (

        df

        .sort_values(

            "Profit"

        )

        .head(5)

    )

    top["Category"] = "Top"

    bottom["Category"] = "Bottom"

    chart = pd.concat(

        [

            top,

            bottom

        ]

    )

    fig = px.bar(

        chart,

        x="Profit",

        y=PRODUCT,

        color="Category",

        orientation="h",

        title="Top vs Bottom Products"

    )

    apply_layout(fig)

    return fig


# ==========================================================
# Business Health Gauge
# ==========================================================

def business_health_gauge(df):

    margin = (

        df[PROFIT].sum()

        /

        df[SALES].sum()

        *100

    )

    fig = px.bar(

        x=["Business Health"],

        y=[margin],

        text=[f"{margin:.2f}%"]

    )

    fig.update_layout(

        title="Overall Business Margin"

    )

    return fig

