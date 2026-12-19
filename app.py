
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="PromoCentral | Customer Dashboard",
    layout="wide"
)

st.title("PromoCentral – Customer Segmentation Dashboard")
st.caption("Customer profiles, purchasing behaviour, revenue and AR risk")

# Use your existing merged_summary_df
df = pd.read_csv("merged_summary_df.csv")

# Sidebar filters
st.sidebar.header("Filters")

search = st.sidebar.text_input("Search customer")

if "revenue_segment" in df.columns:
    revenue_options = sorted(df["revenue_segment"].dropna().unique())
    selected_revenue = st.sidebar.multiselect(
        "Revenue Segment",
        revenue_options,
        default=revenue_options
    )
    df = df[df["revenue_segment"].isin(selected_revenue)]

if "behaviour_segment" in df.columns:
    behaviour_options = sorted(df["behaviour_segment"].dropna().unique())
    selected_behaviour = st.sidebar.multiselect(
        "Behaviour Segment",
        behaviour_options,
        default=behaviour_options
    )
    df = df[df["behaviour_segment"].isin(selected_behaviour)]

if "master_company_name" in df.columns and search:
    df = df[
        df["master_company_name"].astype(str).str.contains(
            search, case=False, na=False
        )
    ]

# Summary metrics
col1, col2, col3 = st.columns(3)

col1.metric("Customers", f"{len(df):,}")

if "total_sales" in df.columns:
    col2.metric(
        "Total Sales",
        f"₱{df['total_sales'].sum():,.2f}"
    )

if "total_overdue" in df.columns:
    col3.metric(
        "Total Overdue AR",
        f"₱{df['total_overdue'].sum():,.2f}"
    )

st.divider()

# Full customer table
st.subheader("Complete Customer Profile")

st.caption(
    f"Showing {len(df):,} customers and {len(df.columns):,} columns"
)

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True,
    height=650
)

# Download filtered data
csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Customer Data (CSV)",
    data=csv,
    file_name="promocentral_customer_profiles.csv",
    mime="text/csv"
)
