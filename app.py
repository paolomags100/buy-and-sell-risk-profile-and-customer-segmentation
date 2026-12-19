
import streamlit as st
import pandas as pd

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PromoCentral | Customer Dashboard",
    layout="wide"
)

# Compact styling
st.markdown("""
<style>
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 1rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }

    h1 {
        font-size: 1.65rem !important;
        margin-bottom: 0.2rem !important;
    }

    h2 {
        font-size: 1.2rem !important;
        margin-top: 0.5rem !important;
        margin-bottom: 0.5rem !important;
    }

    h3 {
        font-size: 1rem !important;
        margin-bottom: 0.3rem !important;
    }

    p, label, .stCaption {
        font-size: 0.82rem !important;
    }

    div[data-testid="stMetric"] {
        padding: 8px 12px;
        border: 1px solid rgba(128,128,128,0.2);
        border-radius: 7px;
    }

    div[data-testid="stMetricLabel"] {
        font-size: 0.75rem !important;
    }

    div[data-testid="stMetricValue"] {
        font-size: 1.35rem !important;
    }

    div[data-testid="stVerticalBlock"] {
        gap: 0.6rem;
    }

    [data-testid="stSidebar"] {
        font-size: 0.85rem;
    }
</style>
""", unsafe_allow_html=True)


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


# 6. Profile Grade Filter
if "profile_grade" in df.columns:

    grade_order = [
        "A - Ideal",
        "B - Develop",
        "C - Needs Attention",
        "D - Unhealthy",
        "Ungraded"
    ]

    grade_options = [
        grade for grade in grade_order
        if grade in df["profile_grade"].dropna().unique()
    ]

    selected_grade = st.sidebar.multiselect(
        "Profile Grade",
        grade_options,
        default=grade_options
    )

    df = df[df["profile_grade"].isin(selected_grade)]


# --------------------------------------------------
# 1. BUSINESS PERFORMANCE
# --------------------------------------------------

st.subheader("Business Performance")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Customers",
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
# 2. CUSTOMER PORTFOLIO OVERVIEW
# --------------------------------------------------

st.subheader("Customer Portfolio Overview")


# Calculate average scores, excluding nulls
overall_profile_score = df["profile_score"].mean()
cashflow_score = df["cashflow_risk_scores"].mean()
revenue_score = df["revenue_scores"].mean()
loyalty_score = df["loyalty_scores"].mean()


# Determine overall profile grade
def assign_grade(score):

    if pd.isna(score):
        return "Ungraded"
    elif score >= 90:
        return "A - Ideal"
    elif score >= 70:
        return "B - Develop"
    elif score >= 50:
        return "C - Needs Attention"
    else:
        return "D - Unhealthy"


overall_profile_grade = assign_grade(overall_profile_score)


# Overall profile metrics
col1, col2 = st.columns(2)

col1.metric(
    "Overall Profile Score",
    f"{overall_profile_score:.2f}"
    if pd.notna(overall_profile_score) else "N/A"
)

col2.metric(
    "Overall Profile Grade",
    overall_profile_grade
)


# Component scores
col1, col2, col3 = st.columns(3)

col1.metric(
    "Cash Flow Risk Score",
    f"{cashflow_score:.2f}"
    if pd.notna(cashflow_score) else "N/A"
)

col2.metric(
    "Revenue Score",
    f"{revenue_score:.2f}"
    if pd.notna(revenue_score) else "N/A"
)

col3.metric(
    "Loyalty Score",
    f"{loyalty_score:.2f}"
    if pd.notna(loyalty_score) else "N/A"
)


st.divider()


# --------------------------------------------------
# 3. CUSTOMER PROFILE TABLE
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
    "total_taxed",
    "total_tax",
    "ar_amount",
    "ar_tax",
    "ar_untaxed",
    "paid_ar",
    "unpaid_ar",
    "amount_overdue",
    "avg_order_value"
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
    height=600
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
