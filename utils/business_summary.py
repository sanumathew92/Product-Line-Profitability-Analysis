"""
=========================================================
Business Summary Utility
=========================================================

Reusable business summary functions for the
Product Line Profitability Analysis Dashboard.

=========================================================
"""

import pandas as pd

from utils.constants import *


# ==========================================================
# Executive Summary
# ==========================================================

def executive_summary(df):
    """
    Executive KPI Summary Table
    """

    revenue = df[SALES].sum()
    cost = df[COST].sum()
    profit = df[PROFIT].sum()

    margin = 0

    if revenue != 0:
        margin = round((profit / revenue) * 100, 2)

    summary = pd.DataFrame({

        "Metric": [

            "Revenue",
            "Cost",
            "Profit",
            "Margin %",
            "Orders",
            "Products",
            "Factories",
            "Regions",
            "Divisions"

        ],

        "Value": [

            revenue,
            cost,
            profit,
            margin,

            df[ORDER].nunique(),

            df[PRODUCT].nunique(),

            df[FACTORY].nunique(),

            df[REGION].nunique(),

            df[DIVISION].nunique()

        ]

    })

    return summary


# ==========================================================
# Product Summary
# ==========================================================

def product_summary(df):
    """
    Product-wise Business Summary
    """

    summary = (
        df.groupby(PRODUCT, as_index=False)
        .agg(
            Revenue=(SALES, "sum"),
            Cost=(COST, "sum"),
            Profit=(PROFIT, "sum"),
            Units=(UNITS, "sum"),
            ABC_Class=(ABC, "first")
        )
    )

    summary["Margin"] = (
        summary["Profit"]
        / summary["Revenue"] * 100
    ).round(2)

    summary = summary.sort_values(
        "Profit",
        ascending=False
    )

    return summary

# ==========================================================
# Division Summary
# ==========================================================

def division_summary(df):
    """
    Division-wise Business Summary
    """

    summary = (
        df.groupby(
            DIVISION,
            as_index=False
        )
        .agg(
            Revenue=(SALES, "sum"),
            Cost=(COST, "sum"),
            Profit=(PROFIT, "sum"),
            Units=(UNITS, "sum")
        )
    )

    summary["Margin"] = (
        summary["Profit"]
        /
        summary["Revenue"]
        * 100
    ).round(2)

    summary = summary.sort_values(
        "Profit",
        ascending=False
    )

    return summary


# ==========================================================
# Region Summary
# ==========================================================

def region_summary(df):
    """
    Region-wise Business Summary
    """

    summary = (
        df.groupby(
            REGION,
            as_index=False
        )
        .agg(
            Revenue=(SALES, "sum"),
            Cost=(COST, "sum"),
            Profit=(PROFIT, "sum"),
            Units=(UNITS, "sum")
        )
    )

    summary["Margin"] = (
        summary["Profit"]
        /
        summary["Revenue"]
        * 100
    ).round(2)

    summary = summary.sort_values(
        "Profit",
        ascending=False
    )

    return summary


# ==========================================================
# State Summary
# ==========================================================

def state_summary(df):
    """
    State-wise Business Summary
    """

    summary = (
        df.groupby(
            STATE,
            as_index=False
        )
        .agg(
            Revenue=(SALES, "sum"),
            Cost=(COST, "sum"),
            Profit=(PROFIT, "sum"),
            Units=(UNITS, "sum")
        )
    )

    summary["Margin"] = (
        summary["Profit"]
        /
        summary["Revenue"]
        * 100
    ).round(2)

    summary = summary.sort_values(
        "Profit",
        ascending=False
    )

    return summary


# ==========================================================
# City Summary
# ==========================================================

def city_summary(df):
    """
    City-wise Business Summary
    """

    summary = (
        df.groupby(
            CITY,
            as_index=False
        )
        .agg(
            Revenue=(SALES, "sum"),
            Cost=(COST, "sum"),
            Profit=(PROFIT, "sum"),
            Units=(UNITS, "sum")
        )
    )

    summary["Margin"] = (
        summary["Profit"]
        /
        summary["Revenue"]
        * 100
    ).round(2)

    summary = summary.sort_values(
        "Profit",
        ascending=False
    )

    return summary

# ==========================================================
# Factory Summary
# ==========================================================

def factory_summary(df):
    """
    Factory-wise Business Summary
    """

    summary = (
        df.groupby(
            FACTORY,
            as_index=False
        )
        .agg(
            Revenue=(SALES, "sum"),
            Cost=(COST, "sum"),
            Profit=(PROFIT, "sum"),
            Units=(UNITS, "sum"),
            Products=(PRODUCT, "nunique")
        )
    )

    # ------------------------------------------------------
    # Margin
    # ------------------------------------------------------

    summary["Margin"] = (
        summary["Profit"]
        /
        summary["Revenue"]
        * 100
    ).round(2)

    # ------------------------------------------------------
    # Efficiency
    # Profit generated per unit Cost
    # ------------------------------------------------------

    summary["Efficiency"] = (
        summary["Profit"]
        /
        summary["Cost"]
    ).round(2)

    summary = summary.sort_values(
        "Profit",
        ascending=False
    )

    return summary


# ==========================================================
# Factory Product Summary
# ==========================================================

def factory_product_summary(df):
    """
    Returns products manufactured by each factory.
    Useful for Factory Dashboard.
    """

    summary = (
        df.groupby(FACTORY)
        .agg(
            Products=(
                PRODUCT,
                lambda x: ", ".join(sorted(x.unique()))
            ),
            Product_Count=(
                PRODUCT,
                "nunique"
            ),
            Revenue=(
                SALES,
                "sum"
            ),
            Profit=(
                PROFIT,
                "sum"
            )
        )
        .reset_index()
    )

    return summary


# ==========================================================
# Factory Ranking
# ==========================================================

def factory_ranking(df):
    """
    Factory Ranking based on Profit
    """

    summary = factory_summary(df)

    summary["Profit_Rank"] = (
        summary["Profit"]
        .rank(
            ascending=False,
            method="dense"
        )
        .astype(int)
    )

    return summary


# ==========================================================
# Best Factory
# ==========================================================

def best_factory(df):
    """
    Returns highest profit factory.
    """

    summary = factory_summary(df)

    return summary.loc[
        summary["Profit"].idxmax(),
        FACTORY
    ]


# ==========================================================
# Highest Margin Factory
# ==========================================================

def highest_margin_factory(df):
    """
    Returns factory with highest margin.
    """

    summary = factory_summary(df)

    return summary.loc[
        summary["Margin"].idxmax(),
        FACTORY
    ]


# ==========================================================
# Most Efficient Factory
# ==========================================================

def most_efficient_factory(df):
    """
    Returns factory with highest efficiency.
    """

    summary = factory_summary(df)

    return summary.loc[
        summary["Efficiency"].idxmax(),
        FACTORY
    ]

# ==========================================================
# Best Revenue Product
# ==========================================================

def best_revenue_product(df):

    summary = product_summary(df)

    return summary.loc[
        summary["Revenue"].idxmax(),
        PRODUCT
    ]


# ==========================================================
# Best Profit Product
# ==========================================================

def best_profit_product(df):

    summary = product_summary(df)

    return summary.loc[
        summary["Profit"].idxmax(),
        PRODUCT
    ]


# ==========================================================
# Highest Margin Product
# ==========================================================

def highest_margin_product(df):

    summary = product_summary(df)

    return summary.loc[
        summary["Margin"].idxmax(),
        PRODUCT
    ]


# ==========================================================
# Highest Selling Product
# ==========================================================

def highest_selling_product(df):

    summary = product_summary(df)

    return summary.loc[
        summary["Units"].idxmax(),
        PRODUCT
    ]


# ==========================================================
# Factory of Best Product
# ==========================================================

def factory_of_best_product(df):

    product = best_profit_product(df)

    return (
        df.loc[
            df[PRODUCT] == product,
            FACTORY
        ]
        .mode()
        .iloc[0]
    )


# ==========================================================
# Best Division
# ==========================================================

def best_division(df):

    summary = division_summary(df)

    return summary.loc[
        summary["Profit"].idxmax(),
        DIVISION
    ]


# ==========================================================
# Best Region
# ==========================================================

def best_region(df):

    summary = region_summary(df)

    return summary.loc[
        summary["Profit"].idxmax(),
        REGION
    ]


# ==========================================================
# Best City
# ==========================================================

def best_city(df):

    summary = city_summary(df)

    return summary.loc[
        summary["Profit"].idxmax(),
        CITY
    ]


# ==========================================================
# Best State
# ==========================================================

def best_state(df):

    summary = state_summary(df)

    return summary.loc[
        summary["Profit"].idxmax(),
        STATE
    ]


# ==========================================================
# Generate Business Summary
# ==========================================================

def generate_business_summary(df):

    return {

        "Revenue": df[SALES].sum(),

        "Cost": df[COST].sum(),

        "Profit": df[PROFIT].sum(),

        "Margin": round(
            df[PROFIT].sum() /
            df[SALES].sum() * 100,
            2
        ),

        "Orders": df[ORDER].nunique(),

        "Products": df[PRODUCT].nunique(),

        "Factories": df[FACTORY].nunique(),

        "Regions": df[REGION].nunique(),

        "Divisions": df[DIVISION].nunique(),

        "Best Revenue Product": best_revenue_product(df),

        "Best Profit Product": best_profit_product(df),

        "Highest Margin Product": highest_margin_product(df),

        "Highest Selling Product": highest_selling_product(df),

        "Factory of Best Product": factory_of_best_product(df),

        "Best Factory": best_factory(df),

        "Best Division": best_division(df),

        "Best Region": best_region(df),

        "Best City": best_city(df),

        "Best State": best_state(df)

    }


# ==========================================================
# Business Health
# ==========================================================

def business_health(df):

    margin = (
        df[PROFIT].sum()
        /
        df[SALES].sum()
        *100
    )

    if margin >= 60:
        return "Excellent"

    elif margin >= 45:
        return "Healthy"

    elif margin >= 30:
        return "Average"

    return "Needs Improvement"


# ==========================================================
# Executive Highlights
# ==========================================================

def executive_highlights(df):

    summary = generate_business_summary(df)

    return [

        f"Overall Margin : {summary['Margin']:.2f}%",

        f"Best Revenue Product : {summary['Best Revenue Product']}",

        f"Best Profit Product : {summary['Best Profit Product']}",

        f"Best Factory : {summary['Best Factory']}",

        f"Best Division : {summary['Best Division']}",

        f"Best Region : {summary['Best Region']}",

        f"Best City : {summary['Best City']}"

    ]


# ==========================================================
# Executive Recommendations
# ==========================================================

def executive_recommendations(df):

    recommendations = []

    if business_health(df) == "Excellent":

        recommendations.append(
            "Maintain current pricing strategy."
        )

    else:

        recommendations.append(
            "Review pricing strategy and production costs."
        )

    recommendations.append(
        f"Increase inventory of '{best_revenue_product(df)}'."
    )

    recommendations.append(
        f"Expand production capacity in '{best_factory(df)}'."
    )

    recommendations.append(
        f"Focus marketing investment in '{best_region(df)}'."
    )

    recommendations.append(
        f"Improve profitability in underperforming regions."
    )

    recommendations.append(
        "Monitor low-margin products for cost optimization."
    )

    return recommendations

