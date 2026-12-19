
import streamlit as st
import pandas as pd

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PromoCentral | Customer Dashboard",
    layout="wide"
)

st.title("PromoCentral – Customer Segmentation Dashboard")
st.caption("Customer profiles, purchasing behaviour, revenue and AR risk")


# --------------------------------------------------
# LOAD CUSTOMER DATA
# --------------------------------------------------

df = pd.read_csv("merged_summary_df_db.csv")


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Filters")

# 1. Employee Name Filter
if "employee_name" in df.columns:

    employee_options = sorted(
        df["employee_name"].dropna().unique()
    )

    selected_employee = st.sidebar.multiselect(
        "Employee Name",
        employee_options,
        default=employee_options
    )

    df = df[df["employee_name"].isin(selected_employee)]


# 2. Search Customer Name
search = st.sidebar.text_input("Search Customer Name")

if "master_company_name" in df.columns and search:

    df = df[
        df["master_company_name"].astype(str).str.contains(
            search,
            case=False,
            na=False
        )
    ]


# 3. Revenue Segment Filter
if "revenue_segment" in df.columns:

    revenue_options = sorted(
        df["revenue_segment"].dropna().unique()
    )

    selected_revenue = st.sidebar.multiselect(
        "Revenue Segment",
        revenue_options,
        default=revenue_options
    )

    df = df[df["revenue_segment"].isin(selected_revenue)]


# 4. Behaviour Segment Filter
if "behaviour_segment" in df.columns:

    behaviour_options = sorted(
        df["behaviour_segment"].dropna().unique()
    )

    selected_behaviour = st.sidebar.multiselect(
        "Behaviour Segment",
        behaviour_options,
        default=behaviour_options
    )

    df = df[df["behaviour_segment"].isin(selected_behaviour)]


# 5. Cash Flow Risk Segment Filter
if "cashflow_risk_segment" in df.columns:

    risk_options = sorted(
        df["cashflow_risk_segment"].dropna().unique()
    )

    selected_risk = st.sidebar.multiselect(
        "Cash Flow Risk Segment",
        risk_options,
        default=risk_options
    )

    df = df[df["cashflow_risk_segment"].isin(selected_risk)]


# --------------------------------------------------
# SUMMARY METRICS
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

col1.metric(
    "Customers",
    f"{len(df):,}"
)

if "total_sales" in df.columns:

    col2.metric(
        "Total Sales",
        f"₱{df['total_sales'].sum():,.2f}"
    )

if "amount_overdue" in df.columns:

    col3.metric(
        "Total Overdue AR",
        f"₱{df['amount_overdue'].sum():,.2f}"
    )


st.divider()


# --------------------------------------------------
# CUSTOMER PROFILE TABLE
# --------------------------------------------------

st.subheader("Complete Customer Profile")

st.caption(
    f"Showing {len(df):,} customers and {len(df.columns):,} columns"
)


# --------------------------------------------------
# COLUMN FORMATTING
# --------------------------------------------------

column_config = {}

# All numeric columns
for col in df.select_dtypes(include="number").columns:

    column_config[col] = st.column_config.NumberColumn(
        col,
        format="localized"
    )


# Philippine Peso formatting
currency_columns = [
    "total_untaxed",
    "total_sales",
    "total_taxed"
]

for col in currency_columns:

    if col in df.columns:

        column_config[col] = st.column_config.NumberColumn(
            col,
            format="₱%,.2f"
        )


# --------------------------------------------------
# CASH FLOW RISK COLORS
# --------------------------------------------------

risk_colors = {
    "Very Healthy": "#006400",
    "Healthy": "#90EE90",
    "Low Risk": "#FFFFE0",
    "High Risk": "#FF0000"
}


def color_cashflow_risk(value):

    color = risk_colors.get(str(value), "white")

    text_color = (
        "white"
        if str(value) in ["Very Healthy", "High Risk"]
        else "black"
    )

    return (
        f"background-color: {color}; "
        f"color: {text_color}; "
        f"font-weight: bold"
    )


# Apply risk colors
if "cashflow_risk_segment" in df.columns:

    styled_df = df.style.map(
        color_cashflow_risk,
        subset=["cashflow_risk_segment"]
    )

else:

    styled_df = df


# --------------------------------------------------
# DISPLAY TABLE
# --------------------------------------------------

st.dataframe(
    styled_df,
    column_config=column_config,
    use_container_width=True,
    hide_index=True,
    height=650
)


# --------------------------------------------------
# DOWNLOAD FILTERED DATA
# --------------------------------------------------

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Customer Data (CSV)",
    data=csv,
    file_name="promocentral_customer_profiles.csv",
    mime="text/csv"
)
