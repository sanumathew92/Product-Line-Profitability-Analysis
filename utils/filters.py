"""
=========================================================
Sidebar Filters
=========================================================
Reusable filters for all Streamlit pages
=========================================================
"""

import streamlit as st
import pandas as pd 

def sidebar_filters(df):
    """
    Apply common sidebar filters to the dataframe.
    """

    st.sidebar.header("🔎 Filters")

    # -----------------------------
    # Date Filter
    # -----------------------------
    if "Order_Date" in df.columns:

    # Ensure datetime dtype
        df["Order_Date"] = pd.to_datetime(df["Order_Date"])

        start_date = df["Order_Date"].min().date()
        end_date = df["Order_Date"].max().date()

        date_range = st.sidebar.date_input(
        "Order Date",
        value=(start_date, end_date)
    )

        if len(date_range) == 2:

            start, end = date_range

        # Convert Python date -> Pandas Timestamp
            start = pd.Timestamp(start)
            end = pd.Timestamp(end)

            df = df[
            (df["Order_Date"] >= start)
            &
            (df["Order_Date"] <= end)
        ]
    # -----------------------------
    # Division Filter
    # -----------------------------
    if "Division" in df.columns:

        divisions = st.sidebar.multiselect(
            "Division",
            sorted(df["Division"].dropna().unique()),
            default=sorted(df["Division"].dropna().unique())
        )

        if divisions:
            df = df[df["Division"].isin(divisions)]

    # -----------------------------
    # Factory Filter
    # -----------------------------
    if "Factory" in df.columns:

        factories = st.sidebar.multiselect(
            "Factory",
            sorted(df["Factory"].dropna().unique()),
            default=sorted(df["Factory"].dropna().unique())
        )

        if factories:
            df = df[df["Factory"].isin(factories)]

    # -----------------------------
    # Region Filter
    # -----------------------------
    if "Region" in df.columns:

        regions = st.sidebar.multiselect(
            "Region",
            sorted(df["Region"].dropna().unique()),
            default=sorted(df["Region"].dropna().unique())
        )

        if regions:
            df = df[df["Region"].isin(regions)]

    # -----------------------------
    # Margin Filter
    # -----------------------------
    if "Gross_Margin" in df.columns:

        margin = st.sidebar.slider(
            "Minimum Margin %",
            0,
            100,
            0
        )

        df = df[df["Gross_Margin"] >= margin]

    # -----------------------------
    # Product Search
    # -----------------------------
    if "Product_Name" in df.columns:

        product = st.sidebar.text_input(
            "Search Product"
        )

        if product:

            df = df[
                df["Product_Name"]
                .str.contains(
                    product,
                    case=False,
                    na=False
                )
            ]

    return df