"""
===========================================================
Data Loader Utility
===========================================================
Loads the feature engineered dataset and applies dashboard
filters for the Streamlit application.
===========================================================
"""

import pandas as pd
import streamlit as st


# ==========================================================
# Load Dataset
# ==========================================================

@st.cache_data
def load_data():

    df = pd.read_csv("data/processed/feature_engineered_sales.csv")

    # Convert dates
    df["Order_Date"] = pd.to_datetime(df["Order_Date"])
    df["Ship_Date"] = pd.to_datetime(df["Ship_Date"])

    return df


# ==========================================================
# Apply Dashboard Filters
# ==========================================================

def filter_data(
    df,
    start_date=None,
    end_date=None,
    divisions=None,
    regions=None,
    factories=None,
    margin_threshold=0,
    product_search=""
):

    filtered_df = df.copy()

    # -----------------------------
    # Date Filter
    # -----------------------------

    if start_date is not None:
        filtered_df = filtered_df[
            filtered_df["Order_Date"] >= pd.to_datetime(start_date)
        ]

    if end_date is not None:
        filtered_df = filtered_df[
            filtered_df["Order_Date"] <= pd.to_datetime(end_date)
        ]

    # -----------------------------
    # Division Filter
    # -----------------------------

    if divisions:
        filtered_df = filtered_df[
            filtered_df["Division"].isin(divisions)
        ]

    # -----------------------------
    # Region Filter
    # -----------------------------

    if regions:
        filtered_df = filtered_df[
            filtered_df["Region"].isin(regions)
        ]

    # -----------------------------
    # Factory Filter
    # -----------------------------

    if factories:
        filtered_df = filtered_df[
            filtered_df["Factory"].isin(factories)
        ]

    # -----------------------------
    # Margin Filter
    # -----------------------------

    filtered_df = filtered_df[
        filtered_df["Gross_Margin"] >= margin_threshold
    ]

    # -----------------------------
    # Product Search
    # -----------------------------

    if product_search:

        filtered_df = filtered_df[
            filtered_df["Product_Name"]
            .str.contains(product_search,
                          case=False,
                          na=False)
        ]

    return filtered_df