
import streamlit as st
import pandas as pd

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PromoCentral | Customer Dashboard",
    layout="wide"
)


# --------------------------------------------------
# STYLING
# --------------------------------------------------

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 1rem;
        padding-left: 2rem;
        padding-right: 2rem;
    }

    h1 {
        font-size: 2rem !important;
        line-height: 1.3 !important;
        margin-top: 0 !important;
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

    div[data-testid="stHorizontalBlock"] {
        gap: 0.5rem !important;
    }

    div[data-testid="stMetric"] {
        padding: 12px 14px;
        border: 1px solid rgba(128,128,128,0.2);
        border-radius: 7px;
    }

    div[data-testid="stMetricLabel"] {
        font-size: 0.9rem !important;
    }

    div[data-testid="stMetricValue"] {
        font-size: 1.75rem !important;
        font-weight: 600 !important;
    }

    div[data-testid="stVerticalBlock"] {
        gap: 0.6rem;
    }

    [data-testid="stSidebar"] {
        font-size: 0.75rem !important;
    }

    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] div[data-baseweb="select"] {
        font-size: 0.75rem !important;
    }

    [data-testid="stSidebar"] h2 {
        font-size: 1rem !important;
    }

    /* Developer watermark */
    .developer-watermark {
        position: fixed;
        bottom: 12px;
        right: 20px;
        z-index: 999999;
        font-size: 11px;
        color: rgba(100, 100, 100, 0.65);
        letter-spacing: 0.3px;
        pointer-events: none;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# PROMOCENTRAL HEADER
# --------------------------------------------------

col1, col2 = st.columns([1.3, 5], vertical_alignment="center")

with col1:
    st.image("promo_central_logo.webp", width=220)

with col2:
    st.markdown(
        """
        <div style="
            padding-top: 12px;
            padding-bottom: 12px;
            overflow: visible;
        ">
            <h1 style="
                font-size: 2rem;
                line-height: 1.3;
                margin: 0;
                white-space: normal;
            ">
                Customer Segmentation Dashboard
            </h1>
            <p style="
                font-size: 0.95rem;
                margin-top: 8px;
                margin-bottom: 0;
                color: gray;
            ">
                Customer profiles, purchasing behaviour, revenue and AR risk
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# --------------------------------------------------
# LOAD CUSTOMER DATA
# --------------------------------------------------

df = pd.read_csv("merged_summary_df_db.csv")


# --------------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Filters")


# 1. Search Customer Name
search = st.sidebar.text_input("Search Customer Name")

if search:
    df = df[
        df["master_company_name"].astype(str).str.contains(
            search,
            case=False,
            na=False
        )
    ]


# 2. Payment Terms Filter
if "payment_terms" in df.columns:

    payment_options = sorted(
        df["payment_terms"].dropna().unique()
    )

    selected_payment = st.sidebar.multiselect(
        "Payment Terms",
        payment_options,
        default=payment_options
    )

    df = df[df["payment_terms"].isin(selected_payment)]


# 3. Employee Name Filter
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


# 4. Revenue Segment Filter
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


# 5. Behaviour Segment Filter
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


# 6. Cash Flow Risk Segment Filter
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


# 7. Profile Grade Filter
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
# DASHBOARD TABS
# --------------------------------------------------

tab1, tab2 = st.tabs([
    "Customer Portfolio",
    "Accounts Receivable"
])


# ==================================================
# TAB 1: CUSTOMER PORTFOLIO
# ==================================================

with tab1:

    # ----------------------------------------------
    # 1. BUSINESS PERFORMANCE
    # ----------------------------------------------

    st.subheader("Business Performance")

    col1, col2, col3 = st.columns(3, gap="small")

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


    # ----------------------------------------------
    # 2. CUSTOMER PORTFOLIO OVERVIEW
    # ----------------------------------------------

    st.subheader("Customer Portfolio Overview")

    overall_profile_score = df["profile_score"].mean()
    cashflow_score = df["cashflow_risk_scores"].mean()
    revenue_score = df["revenue_scores"].mean()
    loyalty_score = df["loyalty_scores"].mean()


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

    col1, col2 = st.columns(2, gap="small")

    col1.metric(
        "Overall Profile Score",
        f"{overall_profile_score:.2f}"
        if pd.notna(overall_profile_score) else "N/A"
    )

    col2.metric(
        "Overall Profile Grade",
        overall_profile_grade
    )

    col1, col2, col3 = st.columns(3, gap="small")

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


    # ----------------------------------------------
    # 3. CUSTOMER PROFILE TABLE
    # ----------------------------------------------

    st.subheader("Complete Customer Profile")

    st.caption(
        f"Showing {len(df):,} customers and {len(df.columns):,} columns"
    )


    # Column formatting
    column_config = {}

    for col in df.select_dtypes(include="number").columns:

        column_config[col] = st.column_config.NumberColumn(
            col,
            format="%,.2f"
        )


    # Sales rank: whole number
    if "sales_rank" in df.columns:

        column_config["sales_rank"] = st.column_config.NumberColumn(
            "Sales Rank",
            format="%d"
        )


    # Currency formatting
    currency_columns = [
        "total_untaxed_sales",
        "total_sales",
        "total_taxed_sales",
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


    # Cash flow risk colors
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


    if "cashflow_risk_segment" in df.columns:

        styled_df = df.style.map(
            color_cashflow_risk,
            subset=["cashflow_risk_segment"]
        )

    else:
        styled_df = df


    st.dataframe(
        styled_df,
        column_config=column_config,
        use_container_width=True,
        hide_index=True,
        height=600
    )


    # Download filtered data
    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Customer Data (CSV)",
        data=csv,
        file_name="promocentral_customer_profiles.csv",
        mime="text/csv"
    )


# ==================================================
# TAB 2: ACCOUNTS RECEIVABLE
# ==================================================

with tab2:

    st.subheader("Accounts Receivable Overview")

    # Calculate AR totals
    total_ar = df["ar_amount"].sum()
    unpaid_ar = df["unpaid_ar"].sum()
    paid_ar = df["paid_ar"].sum()
    total_overdue = df["amount_overdue"].sum()

    # Calculate percentages relative to total AR
    if total_ar != 0:
        unpaid_pct = (unpaid_ar / total_ar) * 100
        paid_pct = (paid_ar / total_ar) * 100
        overdue_pct = (total_overdue / total_ar) * 100
    else:
        unpaid_pct = 0
        paid_pct = 0
        overdue_pct = 0

    # Four topline AR cards
    col1, col2, col3, col4 = st.columns(4, gap="small")

    col1.metric(
        "Total AR",
        f"₱{total_ar:,.2f}"
    )

    col2.metric(
        "Unpaid AR",
        f"₱{unpaid_ar:,.2f} ({unpaid_pct:.1f}%)"
    )

    col3.metric(
        "Paid AR",
        f"₱{paid_ar:,.2f} ({paid_pct:.1f}%)"
    )

    col4.metric(
        "Total Overdue",
        f"₱{total_overdue:,.2f} ({overdue_pct:.1f}%)"
    )


# --------------------------------------------------
# DEVELOPER WATERMARK
# --------------------------------------------------

st.markdown("""
<div class="developer-watermark">
    Developed by: Paolo Magalona
</div>
""", unsafe_allow_html=True)
