"""
===========================================================
Helper Functions
===========================================================

Reusable helper functions for the Product Line
Profitability Analysis Dashboard.

===========================================================
"""

import pandas as pd

from utils.constants import *


# ==========================================================
# Formatting Functions
# ==========================================================

def format_currency(value):
    """Format value as currency."""
    return f"${value:,.2f}"


def format_number(value):
    """Format integer values."""
    return f"{value:,}"


def format_percentage(value):
    """Format percentage."""
    return f"{value:.2f}%"


# ==========================================================
# KPI Calculator
# ==========================================================

def get_business_kpis(df):
    """Return all executive KPIs."""

    revenue = df[SALES].sum()
    profit = df[PROFIT].sum()
    cost = df[COST].sum()

    margin = 0

    if revenue > 0:
        margin = profit / revenue * 100

    return {
        "Revenue": revenue,
        "Profit": profit,
        "Cost": cost,
        "Margin": margin,
        "Orders": df[ORDER].nunique(),
        "Products": df[PRODUCT].nunique(),
        "Factories": df[FACTORY].nunique(),
        "Regions": df[REGION].nunique()
    }


# ==========================================================
# Division Summary
# ==========================================================

def division_summary(df):

    summary = (
        df.groupby(DIVISION, as_index=False)
        .agg(
            Revenue=(SALES, "sum"),
            Profit=(PROFIT, "sum"),
            Cost=(COST, "sum")
        )
    )

    summary["Margin"] = (
        summary["Profit"] /
        summary["Revenue"] * 100
    )

    return summary


# ==========================================================
# Factory Summary
# ==========================================================

def factory_summary(df):

    summary = (
        df.groupby(FACTORY, as_index=False)
        .agg(
            Revenue=(SALES, "sum"),
            Profit=(PROFIT, "sum"),
            Cost=(COST, "sum")
        )
    )

    summary["Margin"] = (
        summary["Profit"] /
        summary["Revenue"] * 100
    )

    return summary


# ==========================================================
# Region Summary
# ==========================================================

def region_summary(df):

    summary = (
        df.groupby(REGION, as_index=False)
        .agg(
            Revenue=(SALES, "sum"),
            Profit=(PROFIT, "sum"),
            Cost=(COST, "sum")
        )
    )

    summary["Margin"] = (
        summary["Profit"] /
        summary["Revenue"] * 100
    )

    return summary


# ==========================================================
# Product Summary
# ==========================================================

def product_summary(df):

    summary = (
        df.groupby(PRODUCT, as_index=False)
        .agg(
            Revenue=(SALES, "sum"),
            Profit=(PROFIT, "sum"),
            Cost=(COST, "sum"),
            Units=(UNITS, "sum")
        )
    )

    summary["Margin"] = (
        summary["Profit"] /
        summary["Revenue"] * 100
    )

    return summary


# ==========================================================
# City Summary
# ==========================================================

def city_summary(df):

    summary = (
        df.groupby(CITY, as_index=False)
        .agg(
            Revenue=(SALES, "sum"),
            Profit=(PROFIT, "sum"),
            Cost=(COST, "sum")
        )
    )

    summary["Margin"] = (
        summary["Profit"] /
        summary["Revenue"] * 100
    )

    return summary


# ==========================================================
# Sidebar Filters
# ==========================================================

def apply_filters(
    df,
    divisions=None,
    factories=None,
    regions=None,
    margin=0
):
    """Apply common dashboard filters."""

    filtered = df.copy()

    if divisions:
        filtered = filtered[
            filtered[DIVISION].isin(divisions)
        ]

    if factories:
        filtered = filtered[
            filtered[FACTORY].isin(factories)
        ]

    if regions:
        filtered = filtered[
            filtered[REGION].isin(regions)
        ]

    filtered = filtered[
        filtered[MARGIN] >= margin
    ]

    return filtered


# ==========================================================
# Executive Insights
# ==========================================================

def executive_summary(df):

    kpi = get_business_kpis(df)

    return {
        "Best Product":
            df.groupby(PRODUCT)[PROFIT]
              .sum()
              .idxmax(),

        "Best Factory":
            df.groupby(FACTORY)[PROFIT]
              .sum()
              .idxmax(),

        "Best Division":
            df.groupby(DIVISION)[PROFIT]
              .sum()
              .idxmax(),

        "Best Region":
            df.groupby(REGION)[PROFIT]
              .sum()
              .idxmax(),

        "Best City":
            df.groupby(CITY)[PROFIT]
              .sum()
              .idxmax(),

        **kpi
    }