"""
=========================================================
Metrics Utility
=========================================================
Reusable KPI calculations
=========================================================
"""

from utils.constants import *


def calculate_kpis(df):
    """
    Calculate executive KPIs.
    """

    revenue = df[SALES].sum()

    cost = df[COST].sum()

    profit = df[PROFIT].sum()

    margin = 0

    if revenue != 0:
        margin = (profit / revenue) * 100

    return {

        "Revenue": revenue,

        "Cost": cost,

        "Profit": profit,

        "Margin": round(margin, 2),

        "Orders": df["Order_ID"].nunique(),

        "Products": df[PRODUCT].nunique(),

        "Factories": df[FACTORY].nunique(),

        "Regions": df[REGION].nunique(),

        "Divisions": df[DIVISION].nunique(),

        "Cities": df["City"].nunique()

    }

def top_product_kpis(df):
    """
    Returns the KPI strip shown below the executive KPIs.
    """

    # Revenue by Product
    revenue = (
        df.groupby(PRODUCT, as_index=False)
          .agg(
              Revenue=(SALES, "sum"),
              Profit=(PROFIT, "sum"),
              Units=(UNITS, "sum"),
              Margin=(MARGIN, "mean")
          )
    )

    # Highest Revenue Product
    best_revenue = revenue.loc[
        revenue["Revenue"].idxmax(),
        PRODUCT
    ]

    # Highest Profit Product
    best_profit = revenue.loc[
        revenue["Profit"].idxmax(),
        PRODUCT
    ]

    # Highest Margin Product
    best_margin = revenue.loc[
        revenue["Margin"].idxmax(),
        PRODUCT
    ]

    # Highest Selling Product
    best_units = revenue.loc[
        revenue["Units"].idxmax(),
        PRODUCT
    ]

    # Factory of Best Revenue Product
    factory = (
        df.loc[
            df[PRODUCT] == best_revenue,
            FACTORY
        ]
        .mode()
        .iloc[0]
    )

    return {

        "Best Revenue Product": best_revenue,

        "Best Profit Product": best_profit,

        "Highest Margin Product": best_margin,

        "Highest Selling Product": best_units,

        "Factory": factory

    }