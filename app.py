
import streamlit as st
import pandas as pd
import altair as alt
import os
from datetime import datetime
from matplotlib.colors import LinearSegmentedColormap, to_hex


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="PromoCentral | Customer Dashboard",
    page_icon="📊",
    layout="wide"
)


# ==================================================
# PROMOCENTRAL VISUAL THEME
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F5F6F8;
    color: #252B33;
}

.block-container {
    padding-top: 3rem !important;
    padding-bottom: 1rem;
    padding-left: 1.5rem;
    padding-right: 1.5rem;
    max-width: 100%;
}

h1 {
    font-family: 'Inter', sans-serif !important;
    font-size: 28px !important;
    font-weight: 800 !important;
    color: #252B33 !important;
    line-height: 1.35 !important;
    margin-top: 0 !important;
    margin-bottom: 5px !important;
}

h2 {
    font-family: 'Inter', sans-serif !important;
    font-size: 19px !important;
    font-weight: 700 !important;
    color: #252B33 !important;
}

h3 {
    font-family: 'Inter', sans-serif !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    color: #252B33 !important;
}

.section-heading {
    font-family: 'Inter', sans-serif;
    font-size: 20px;
    font-weight: 700;
    color: #252B33;
    line-height: 1.4;
    margin-top: 12px;
    margin-bottom: 9px;
}

p, label, .stCaption {
    font-family: 'Inter', sans-serif !important;
    font-size: 12px !important;
    color: #6B7280;
}

.stCaption {
    margin-bottom: 6px !important;
}

.header-subtitle {
    color: #737B86;
    font-size: 13px;
    margin-top: 5px;
}

.header-date {
    color: #737B86;
    font-size: 11px;
    text-align: right;
    line-height: 1.7;
}

.section-blue {
    border-left: 4px solid #2878B5;
    padding-left: 9px;
}

.section-red {
    border-left: 4px solid #E85D4A;
    padding-left: 9px;
}

.section-green {
    border-left: 4px solid #2E8B57;
    padding-left: 9px;
}

.section-neutral {
    border-left: 4px solid #AAB2BD;
    padding-left: 9px;
}


/* ==================================================
   CONSISTENT KPI CARD STYLING
   ================================================== */

div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E6E9ED;
    border-radius: 9px;
    padding: 8px 11px !important;
    min-height: 68px;
    box-shadow: 0 1px 2px rgba(20, 30, 40, 0.025);
}

/* KPI LABELS */

div[data-testid="stMetricLabel"],
div[data-testid="stMetricLabel"] * {
    font-family: 'Inter', sans-serif !important;
    font-size: 11px !important;
    font-weight: 500 !important;
    color: #737B86 !important;
}

/* KPI VALUES */

div[data-testid="stMetricValue"],
div[data-testid="stMetricValue"] *,
div[data-testid="stMetricValue"] p {
    font-family: 'Inter', sans-serif !important;
    font-size: 18px !important;
    font-weight: 700 !important;
    color: #252B33 !important;
    line-height: 1.2 !important;
}

div[data-testid="stMetric"] button {
    color: #2878B5 !important;
}


/* ==================================================
   GENERAL COMPONENT STYLING
   ================================================== */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #E6E9ED !important;
    border-radius: 10px !important;
    box-shadow: 0 1px 3px rgba(20, 30, 40, 0.025);
}

div[data-testid="stHorizontalBlock"] {
    gap: 0.5rem !important;
}

div[data-testid="stVerticalBlock"] {
    gap: 0.4rem !important;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: #FFFFFF !important;
    border-color: #DDE1E6 !important;
    border-radius: 7px !important;
}

div[data-baseweb="select"] span,
.stTextInput input {
    font-family: 'Inter', sans-serif !important;
    font-size: 12px !important;
}

.stMultiSelect [data-baseweb="tag"] {
    background-color: #E8F1F8 !important;
    color: #205E8C !important;
}

.stButton button,
.stDownloadButton button {
    background-color: #2878B5;
    color: #FFFFFF;
    border: none;
    border-radius: 7px;
    font-family: 'Inter', sans-serif;
    font-weight: 600;
    font-size: 12px;
    padding: 7px 14px;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #205E8C;
    color: #FFFFFF;
    border: none;
}

[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E6E9ED;
}

[data-testid="stSidebar"] h2 {
    font-family: 'Inter', sans-serif !important;
    font-size: 16px !important;
    font-weight: 700 !important;
    color: #252B33 !important;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] input {
    font-family: 'Inter', sans-serif !important;
    font-size: 11px !important;
}


/* ==================================================
   OVERDUE AR KPI CARD
   Same value size, weight, and color as other KPIs
   ================================================== */

.overdue-kpi {
    box-sizing: border-box;
    width: 100%;
    height: 100%;
    min-height: 68px;
    background: #FFFFFF;
    border: 1px solid #E6E9ED;
    border-radius: 9px;
    padding: 8px 11px;
    box-shadow: 0 1px 2px rgba(20, 30, 40, 0.025);
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
}

.overdue-kpi-label {
    font-family: 'Inter', sans-serif;
    font-size: 11px;
    line-height: 1.3;
    font-weight: 500;
    color: #737B86;
    margin-bottom: 7px;
}

.overdue-kpi-value {
    display: flex;
    align-items: baseline;
    flex-wrap: nowrap;
    white-space: nowrap;
    gap: 5px;
    font-family: 'Inter', sans-serif;
    font-size: 18px;
    line-height: 1.2;
    font-weight: 700;
    color: #252B33;
    letter-spacing: 0;
}

.overdue-kpi-amount,
.overdue-kpi-percentage {
    flex: 0 1 auto;
    min-width: 0;
    font-family: 'Inter', sans-serif;
    font-size: 18px;
    line-height: 1.2;
    font-weight: 700;
    color: #252B33;
    letter-spacing: 0;
}

.overdue-kpi-help {
    font-family: 'Inter', sans-serif;
    font-size: 10px;
    line-height: 1.3;
    color: #737B86;
    margin-top: 3px;
}


/* ==================================================
   DATAFRAME
   ================================================== */

div[data-testid="stDataFrame"] {
    border: 1px solid #E6E9ED;
    border-radius: 9px;
    overflow: visible !important;
}

hr {
    border-color: #E1E5EA !important;
    margin-top: 12px !important;
    margin-bottom: 12px !important;
}

.developer-watermark {
    position: fixed;
    bottom: 10px;
    right: 18px;
    z-index: 999999;
    font-family: 'Inter', sans-serif;
    font-size: 10px;
    color: #A0A7B0;
    pointer-events: none;
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# LOAD CUSTOMER DATA
# ==================================================

data_file = "merged_summary_df_db.csv"
logo_file = "promo_central_logo.webp"

df = pd.read_csv(data_file)

df["snapshot_date"] = pd.to_datetime(
    df["snapshot_date"],
    errors="coerce"
).dt.normalize()

snapshot_dates = sorted(
    df["snapshot_date"].dropna().unique(),
    reverse=True
)

if not snapshot_dates:
    st.error(
        "No valid snapshot dates found in merged_summary_df_db.csv. "
        "Please check your snapshot_date column."
    )
    st.stop()

latest_snapshot_date = snapshot_dates[0]

if "recommended_action" in df.columns:
    nurture_mask = (
        df["recommended_action"]
        .astype(str)
        .str.contains("Nurture", case=False, na=False)
    )
    df.loc[nurture_mask, "recommended_action"] = ""


# ==================================================
# GLOBAL FILTERS
# ==================================================

st.sidebar.header("Global Filters")

selected_snapshot_date = st.sidebar.selectbox(
    "Snapshot Date",
    options=snapshot_dates,
    index=0,
    format_func=lambda date: pd.Timestamp(date).strftime(
        "%B %d, %Y"
    ),
    key="snapshot_date_filter"
)

df = df[
    df["snapshot_date"] == selected_snapshot_date
].copy()

base_df = df.copy()


# CUSTOMER NAME SEARCH

search = st.sidebar.text_input(
    "Customer Name Search",
    placeholder="Type customer name..."
)

if search.strip():
    df = df[
        df["master_company_name"].astype(str).str.contains(
            search.strip(),
            case=False,
            na=False,
            regex=False
        )
    ]


# AE NAME

if "employee_name" in base_df.columns:

    ae_options = sorted(
        base_df["employee_name"].dropna().unique()
    )

    selected_ae_global = st.sidebar.selectbox(
        "AE Name",
        options=["All"] + ae_options,
        index=0
    )

    if selected_ae_global != "All":
        df = df[
            df["employee_name"] == selected_ae_global
        ]


# PAYMENT TERMS

if "payment_terms" in base_df.columns:

    payment_options = sorted(
        base_df["payment_terms"].dropna().unique()
    )

    selected_payment_global = st.sidebar.selectbox(
        "Payment Terms",
        options=["All"] + payment_options,
        index=0
    )

    if selected_payment_global != "All":
        df = df[
            df["payment_terms"] == selected_payment_global
        ]


# REVENUE SEGMENT

if "revenue_segment" in base_df.columns:

    revenue_options = sorted(
        base_df["revenue_segment"].dropna().unique()
    )

    selected_revenue_global = st.sidebar.selectbox(
        "Revenue Segment",
        options=["All"] + revenue_options,
        index=0
    )

    if selected_revenue_global != "All":
        df = df[
            df["revenue_segment"] == selected_revenue_global
        ]


# BEHAVIOUR SEGMENT

if "behaviour_segment" in base_df.columns:

    behaviour_options = sorted(
        base_df["behaviour_segment"].dropna().unique()
    )

    selected_behaviour_global = st.sidebar.selectbox(
        "Behaviour Segment",
        options=["All"] + behaviour_options,
        index=0
    )

    if selected_behaviour_global != "All":
        df = df[
            df["behaviour_segment"] == selected_behaviour_global
        ]


# CASH FLOW RISK

if "cashflow_risk_segment" in base_df.columns:

    cashflow_options = sorted(
        base_df["cashflow_risk_segment"].dropna().unique()
    )

    selected_cashflow_global = st.sidebar.selectbox(
        "Cash Flow Risk",
        options=["All"] + cashflow_options,
        index=0
    )

    if selected_cashflow_global != "All":
        df = df[
            df["cashflow_risk_segment"] == selected_cashflow_global
        ]


# ==================================================
# DASHBOARD HEADER
# ==================================================

header_col1, header_col2, header_col3 = st.columns(
    [2, 7, 2],
    vertical_alignment="center"
)

with header_col1:
    if os.path.exists(logo_file):
        st.image(logo_file, width=240)
    else:
        st.warning("PromoCentral logo file not found.")

with header_col2:
    st.markdown(
        """
        <div style="padding-top:5px; padding-bottom:5px;">
            <h1>Customer Segmentation Dashboard</h1>
            <div class="header-subtitle">
                Review recommended actions and customer profile health
                based on purchasing behaviour, revenue and cash-flow risk.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with header_col3:
    st.markdown(
        f"""
        <div class="header-date">
            <b>SELECTED SNAPSHOT</b><br>
            {pd.Timestamp(selected_snapshot_date).strftime("%B %d, %Y")}
        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()


# ==================================================
# 1. CUSTOMER SEGMENT BREAKDOWN
# ==================================================

st.markdown(
    '<div class="section-heading">Customer Segment Breakdown</div>',
    unsafe_allow_html=True
)

st.caption("Executive Overview")

metric_option = st.radio(
    "View by:",
    ["Customer Count", "Revenue Contribution (₱)"],
    horizontal=True
)

if metric_option == "Customer Count":
    axis_title = "Number of Customers"
    number_format = ",.0f"
else:
    axis_title = "Untaxed Sales (₱)"
    number_format = ",.0f"


segment_sort_orders = {
    "profile_grade": [
        "A - Ideal",
        "B - Stable",
        "C - Risky",
        "D - Low Value"
    ],
    "revenue_segment": ["Whale", "Dolphin", "Fish"],
    "behaviour_segment": [
        "Established Bulk",
        "Developing High-Value",
        "Developing Mid-Value",
        "High Value-First Time",
        "Small First-Time"
    ],
    "cashflow_risk_segment": [
        "Very Healthy",
        "Healthy",
        "Low Risk",
        "High Risk"
    ]
}


segment_columns = [
    ("Profile Grade", "profile_grade"),
    ("Revenue Segments", "revenue_segment"),
    ("Loyalty Segments", "behaviour_segment"),
    ("Cash Flow Risk Segments", "cashflow_risk_segment")
]


chart_information = {

    "profile_grade": """
    **Overall customer profile**

    Combines revenue contribution, cash-flow risk,
    and purchasing behaviour.

    - **A – Ideal:** Strong overall customer profile.
    - **B – Stable:** Generally healthy and stable customer profile.
    - **C – Risky:** Requires closer attention due to weaknesses
      across one or more customer profile dimensions.
    - **D – Low Value:** Limited overall contribution based on
      the customer scoring model.
    """,

    "revenue_segment": """
    **Revenue contribution**

    Groups customers by their total untaxed sales.

    - **Whale:** ₱3M and above.
    - **Dolphin:** ₱500K to below ₱3M.
    - **Fish:** Below ₱500K.
    """,

    "behaviour_segment": """
    **Purchasing behaviour**

    Groups customers by order frequency,
    average order value, and basket size.

    - **Established Bulk:** Established repeat bulk buyers.
    - **Developing High-Value:** Repeat buyers with high-value purchases.
    - **Developing Mid-Value:** Repeat buyers with mid-value purchases.
    - **High Value-First Time:** First-time buyers with high-value purchases.
    - **Small First-Time:** First-time buyers with smaller purchases.

    **High-value:** AOV ≥ ₱150K or basket size ≥ 1,000 units.

    **Established:** More than 10 orders and over 5 months active.
    """,

    "cashflow_risk_segment": """
    **Cash-flow exposure**

    Based on two equally weighted factors:

    - **Payment terms (50%):** Longer terms increase exposure.
    - **Overdue AR (50%):** Higher overdue balances increase risk.

    - **Very Healthy:** Score 0–20.
    - **Healthy:** Score 21–40.
    - **Low Risk:** Score 41–60.
    - **High Risk:** Score 61–100.
    """
}


# FOUR CHARTS IN ONE ROW

chart_cols = st.columns(4, gap="small")

for chart_col, (chart_title, segment_column) in zip(
    chart_cols,
    segment_columns
):

    with chart_col:

        with st.container(border=True):

            title_col, info_col = st.columns(
                [5, 1],
                vertical_alignment="center"
            )

            with title_col:
                st.markdown(
                    f"""
                    <div style="
                        font-size:14px;
                        font-weight:700;
                        color:#252B33;
                        margin-bottom:4px;
                    ">
                        {chart_title}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with info_col:
                with st.popover("ⓘ"):
                    st.markdown(chart_information[segment_column])

            if segment_column not in df.columns:
                st.warning(f"Missing column: {segment_column}")
                continue

            if metric_option == "Customer Count":
                chart_df = (
                    df.groupby(segment_column, dropna=False)[
                        "master_company_name"
                    ]
                    .nunique()
                    .reset_index()
                )
            else:
                chart_df = (
                    df.groupby(segment_column, dropna=False)[
                        "total_untaxed_sales"
                    ]
                    .sum()
                    .reset_index()
                )

            chart_df.columns = ["Segment", "Value"]

            chart_df["Segment"] = (
                chart_df["Segment"].fillna("Unclassified")
            )

            total_value = chart_df["Value"].sum()

            if total_value != 0:
                chart_df["Share"] = (
                    chart_df["Value"] / total_value
                ) * 100
            else:
                chart_df["Share"] = 0

            sort_order = segment_sort_orders[segment_column]

            additional_segments = [
                segment
                for segment in chart_df["Segment"].tolist()
                if segment not in sort_order
            ]

            sort_order = sort_order + additional_segments

            max_value = (
                chart_df["Value"].max()
                if not chart_df.empty
                else 0
            )

            x_max = max_value * 1.45 if max_value > 0 else 1

            chart_df["Value_Label"] = chart_df["Value"].apply(
                lambda x: f"{x:,.0f}"
            )

            chart_df["Share_Label"] = chart_df["Share"].apply(
                lambda x: f"({x:.0f}%)"
            )

            chart_df["Share_Position"] = chart_df.apply(
                lambda row: (
                    row["Value"]
                    + x_max * (
                        (len(row["Value_Label"]) * 7 + 10) / 260
                    )
                ),
                axis=1
            )

            base = alt.Chart(chart_df).encode(

                x=alt.X(
                    "Value:Q",
                    title=axis_title,
                    scale=alt.Scale(
                        domain=[0, x_max],
                        nice=False
                    ),
                    axis=alt.Axis(
                        titleFontSize=11,
                        titleFontWeight="normal",
                        titleColor="#737B86",
                        titlePadding=7,
                        labelFontSize=10,
                        labelColor="#737B86",
                        format=number_format,
                        grid=False,
                        ticks=False,
                        domain=False
                    )
                ),

                y=alt.Y(
                    "Segment:N",
                    sort=sort_order,
                    title=None,
                    axis=alt.Axis(
                        labelFontSize=10,
                        labelColor="#5F6873",
                        labelPadding=4,
                        labelLimit=125,
                        ticks=False,
                        domain=False,
                        grid=False
                    )
                ),

                tooltip=[
                    alt.Tooltip("Segment:N", title="Segment"),
                    alt.Tooltip(
                        "Value:Q",
                        title=axis_title,
                        format=number_format
                    ),
                    alt.Tooltip(
                        "Share:Q",
                        title="Share",
                        format=".0f"
                    )
                ]
            )

            bar_color = (
                "#2E8B57"
                if segment_column == "profile_grade"
                else "#2878B5"
            )

            bars = base.mark_bar(
                color=bar_color,
                size=13,
                cornerRadiusEnd=3
            )

            value_labels = base.mark_text(
                align="left",
                baseline="middle",
                dx=4,
                fontSize=10,
                fontWeight="bold",
                color="#252B33",
                clip=False
            ).encode(
                text=alt.Text("Value_Label:N")
            )

            percentage_labels = alt.Chart(chart_df).mark_text(
                align="left",
                baseline="middle",
                dx=4,
                fontSize=9,
                fontWeight="bold",
                color="#E85D4A",
                clip=False
            ).encode(

                x=alt.X(
                    "Share_Position:Q",
                    scale=alt.Scale(
                        domain=[0, x_max],
                        nice=False
                    )
                ),

                y=alt.Y(
                    "Segment:N",
                    sort=sort_order
                ),

                text=alt.Text("Share_Label:N")
            )

            chart = (
                alt.layer(
                    bars,
                    value_labels,
                    percentage_labels
                )
                .properties(
                    height=245,
                    padding={
                        "left": 2,
                        "right": 12,
                        "top": 5,
                        "bottom": 5
                    }
                )
                .configure_view(stroke=None)
                .configure_axis(grid=False)
            )

            st.altair_chart(
                chart,
                use_container_width=True
            )


st.divider()


# ==================================================
# 2. CUSTOMER PROFILE SCORES
# ==================================================

st.markdown(
    '<div class="section-heading">Customer Profile Scores</div>',
    unsafe_allow_html=True
)

st.caption(
    "Average customer scores across the currently selected portfolio."
)

overall_profile_score = df["priority_score"].mean()
cashflow_score = df["cashflow_risk_scores"].mean()
revenue_score = df["revenue_scores"].mean()
loyalty_score = df["loyalty_scores"].mean()


def assign_grade(score):

    if pd.isna(score):
        return "Ungraded"
    elif score >= 90:
        return "A - Ideal"
    elif score >= 70:
        return "B - Stable"
    elif score >= 50:
        return "C - Risky"
    else:
        return "D - Low Value"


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
    if pd.notna(cashflow_score) else "N/A",
    help="Measures customer payment terms and overdue receivables exposure."
)

col2.metric(
    "Revenue Score",
    f"{revenue_score:.2f}"
    if pd.notna(revenue_score) else "N/A",
    help="Measures the customer's contribution to total revenue."
)

col3.metric(
    "Loyalty Score",
    f"{loyalty_score:.2f}"
    if pd.notna(loyalty_score) else "N/A",
    help="Measures purchasing frequency and customer loyalty."
)

st.divider()


# ==================================================
# 3. CUSTOMER PRIORITY & ACTION CENTER
# ==================================================

st.markdown(
    '<div class="section-heading">Customer Priority & Action Center</div>',
    unsafe_allow_html=True
)


# ==================================================
# CUSTOMER OVERVIEW
# ==================================================

st.markdown(
    '<div class="section-neutral" style="font-size:14px; '
    'font-weight:700; margin-top:10px; margin-bottom:8px;">'
    'Customer Overview</div>',
    unsafe_allow_html=True
)

total_customers = df["master_company_name"].nunique()

repeat_customers = (
    df[
        df["total_orders"].fillna(0) >= 2
    ]["master_company_name"].nunique()
)

active_customers = df["l90d_active"].fillna(0).sum()

inactive_customers = (
    df[
        df["days_since_last_purchase"].fillna(0) > 90
    ]["master_company_name"].nunique()
)

new_customers = df["new_customer_l30d"].fillna(0).sum()


col1, col2, col3, col4, col5 = st.columns(5, gap="small")

col1.metric("Total Customers", f"{total_customers:,.0f}")

col2.metric(
    "Repeat Customers",
    f"{repeat_customers:,.0f}",
    help="Customers with at least 2 orders."
)

col3.metric(
    "Active Customers",
    f"{active_customers:,.0f}",
    help="Customers who placed an order in the last 90 days."
)

col4.metric(
    "Inactive Customers",
    f"{inactive_customers:,.0f}",
    help="Customers with no purchase in the last 90 days."
)

col5.metric(
    "New Customers",
    f"{new_customers:,.0f}",
    help="Customers whose first purchase was within the last 30 days."
)


# ==================================================
# REVIEW ACTIVE QUOTATIONS
# ==================================================

st.markdown(
    '<div class="section-blue" style="font-size:14px; '
    'font-weight:700; margin-top:16px; margin-bottom:8px;">'
    'Review Active Quotations</div>',
    unsafe_allow_html=True
)

customers_with_active_quotations = df[
    df["active_quotation_count"].fillna(0) > 0
]["master_company_name"].nunique()

active_quotation_count = (
    df["active_quotation_count"].fillna(0).sum()
)

expiring_quotation_count = (
    df["expiring_quotation_count"].fillna(0).sum()
)

active_quotation_amount = (
    df["active_quotation_amount"].fillna(0).sum()
)


col1, col2, col3, col4 = st.columns(4, gap="small")

col1.metric(
    "Customers with Active Quotations",
    f"{customers_with_active_quotations:,.0f}",
    help="Number of unique customers with at least one active quotation."
)

col2.metric(
    "Active Quotations Count",
    f"{active_quotation_count:,.0f}",
    help="Total number of active quotations."
)

col3.metric(
    "Quotations Expiring in 7 Days",
    f"{expiring_quotation_count:,.0f}",
    help="Active quotations with a validity date within the next 7 days."
)

col4.metric(
    "Active Quotation Amount",
    f"₱{active_quotation_amount:,.0f}",
    help="Total untaxed amount of active quotations."
)


# ==================================================
# COLLECT OVERDUE PAYMENTS
# ==================================================

st.markdown(
    '<div class="section-red" style="font-size:14px; '
    'font-weight:700; margin-top:16px; margin-bottom:8px;">'
    'Collect Overdue Payments</div>',
    unsafe_allow_html=True
)

overdue_customers = df[
    df["amount_overdue"].fillna(0) > 0
]["master_company_name"].nunique()

overdue_invoices = (
    df["count_invoices_overdue"].fillna(0).sum()
)

overdue_ar = (
    df["amount_overdue"].fillna(0).sum()
)

total_ar = df["ar_amount"].fillna(0).sum()

overdue_ar_percentage = (
    overdue_ar / total_ar * 100
    if total_ar > 0
    else 0
)

overdue_df = df[
    (df["amount_overdue"].fillna(0) > 0) &
    (df["count_invoices_overdue"].fillna(0) > 0)
].copy()

total_overdue_invoice_count = (
    overdue_df["count_invoices_overdue"].sum()
)

if total_overdue_invoice_count > 0:

    avg_days_overdue_ar = (
        (
            overdue_df["avg_days_overdue"].fillna(0) *
            overdue_df["count_invoices_overdue"]
        ).sum()
        / total_overdue_invoice_count
    )

else:
    avg_days_overdue_ar = 0


col1, col2, col3, col4 = st.columns(4, gap="small")

col1.metric(
    "Customers with Overdue AR",
    f"{overdue_customers:,.0f}",
    help="Unique customers with an outstanding overdue balance."
)

col2.metric(
    "Overdue Invoices",
    f"{overdue_invoices:,.0f}",
    help="Total number of invoices currently overdue."
)

with col3:
    st.markdown(
        f"""
        <div class="overdue-kpi">
            <div class="overdue-kpi-label">Overdue AR</div>
            <div class="overdue-kpi-value">
                <span class="overdue-kpi-amount">
                    ₱{overdue_ar:,.0f}
                </span>
                <span class="overdue-kpi-percentage">
                    ({overdue_ar_percentage:.1f}%)
                </span>
            </div>
            <div class="overdue-kpi-help">
                Percentage of total AR
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

col4.metric(
    "Avg Days Overdue AR",
    f"{avg_days_overdue_ar:,.0f} days",
    help="Weighted average days overdue across overdue invoices."
)


# ==================================================
# ENGAGE GROWTH OPPORTUNITIES
# ==================================================

st.markdown(
    '<div class="section-green" style="font-size:14px; '
    'font-weight:700; margin-top:16px; margin-bottom:8px;">'
    'Engage Growth Opportunities</div>',
    unsafe_allow_html=True
)

growth_opportunity_segments = [
    "Developing High-Value",
    "Developing Mid-Value",
    "High Value-First Time"
]

normalized_behaviour = (
    df["behaviour_segment"]
    .astype(str)
    .str.strip()
    .str.lower()
    .str.replace("_", " ", regex=False)
    .str.replace("-", " ", regex=False)
    .str.replace(r"\s+", " ", regex=True)
)

normalized_growth_segments = [
    segment.lower().replace("-", " ")
    for segment in growth_opportunity_segments
]

growth_opportunity_df = df[
    normalized_behaviour.isin(normalized_growth_segments)
].copy()

growth_opportunity_customers = (
    growth_opportunity_df["master_company_name"].nunique()
)

inactive_growth_opportunity_customers = (
    growth_opportunity_df[
        growth_opportunity_df[
            "days_since_last_purchase"
        ].fillna(0) > 90
    ]["master_company_name"].nunique()
)


col1, col2 = st.columns(2, gap="small")

col1.metric(
    "Growth Opportunity Customers",
    f"{growth_opportunity_customers:,.0f}",
    help=(
        "Includes Developing High-Value, Developing Mid-Value, "
        "and High Value-First Time customers."
    )
)

col2.metric(
    "Inactive Growth Opportunity Customers",
    f"{inactive_growth_opportunity_customers:,.0f}",
    help=(
        "Growth opportunity customers with no purchase "
        "in the last 90 days."
    )
)


# ==================================================
# COMPLETE CUSTOMER PROFILE
# ==================================================

st.markdown(
    """
    <div style="
        font-size:17px;
        font-weight:700;
        color:#252B33;
        margin-top:14px;
        margin-bottom:4px;
    ">
        Complete Customer Profile
    </div>
    <div style="
        font-size:11px;
        color:#737B86;
        margin-bottom:8px;
    ">
        Search, filter, and explore individual customer profiles.
    </div>
    """,
    unsafe_allow_html=True
)


# ==================================================
# CUSTOMER TABLE FILTERS
# EXACTLY TWO ROWS
# ==================================================

table_df = df.copy()


# ROW 1: SIX FILTERS

filter_row1 = st.columns(
    [1.4, 1, 1, 1, 1, 1],
    gap="small"
)


# Recommended Action

with filter_row1[0]:

    if "recommended_action" in table_df.columns:

        action_options = sorted(
            table_df["recommended_action"]
            .dropna()
            .astype(str)
            .loc[lambda s: s.str.strip() != ""]
            .unique()
        )

        selected_actions = st.multiselect(
            "Recommended Action",
            options=action_options,
            default=[],
            key="table_recommended_action_filter"
        )

    else:
        selected_actions = []


# AE Name

with filter_row1[1]:

    if "employee_name" in table_df.columns:

        ae_options = sorted(
            table_df["employee_name"].dropna().unique()
        )

        selected_ae = st.multiselect(
            "AE Name",
            options=ae_options,
            default=[],
            key="table_ae_filter"
        )

    else:
        selected_ae = []


# Active Quotations

with filter_row1[2]:

    active_quotation_filter = st.selectbox(
        "Active Quotations",
        ["All", "Yes", "No"],
        key="table_quotation_filter"
    )


# Quotations Expiring in 7 Days

with filter_row1[3]:

    expiring_quotation_filter = st.selectbox(
        "Quotations Expiring in 7 Days",
        ["All", "Yes", "No"],
        key="table_expiring_quotation_filter"
    )


# Customer Status

with filter_row1[4]:

    customer_status_filter = st.selectbox(
        "Customer Status (L90D)",
        ["All", "Active", "Inactive"],
        key="table_status_filter"
    )


# New Customers

with filter_row1[5]:

    new_customer_filter = st.selectbox(
        "New Customers (L30D)",
        ["All", "Yes", "No"],
        key="table_new_customer_filter"
    )


# ROW 2: FIVE FILTERS

filter_row2 = st.columns(
    [1, 1, 1, 1, 1],
    gap="small"
)


# Overdue AR

with filter_row2[0]:

    overdue_ar_filter = st.selectbox(
        "W/ Overdue AR",
        ["All", "Yes", "No"],
        key="table_overdue_filter"
    )


# Profile Grade

with filter_row2[1]:

    grade_options = sorted(
        table_df["profile_grade"].dropna().unique()
    )

    selected_grades = st.multiselect(
        "Profile Grade",
        options=grade_options,
        default=[],
        key="table_grade_filter"
    )


# Revenue Segment

with filter_row2[2]:

    revenue_options = sorted(
        table_df["revenue_segment"].dropna().unique()
    )

    selected_revenue_segments = st.multiselect(
        "Revenue Segment",
        options=revenue_options,
        default=[],
        key="table_revenue_filter"
    )


# Behaviour Segment

with filter_row2[3]:

    behaviour_options = sorted(
        table_df["behaviour_segment"].dropna().unique()
    )

    selected_behaviour_segments = st.multiselect(
        "Behaviour Segment",
        options=behaviour_options,
        default=[],
        key="table_behaviour_filter"
    )


# Cash Flow Risk

with filter_row2[4]:

    cashflow_options = sorted(
        table_df["cashflow_risk_segment"].dropna().unique()
    )

    selected_cashflow_segments = st.multiselect(
        "Cash Flow Risk Segment",
        options=cashflow_options,
        default=[],
        key="table_cashflow_filter"
    )


# ==================================================
# APPLY TABLE FILTERS
# ==================================================

if selected_actions:
    table_df = table_df[
        table_df["recommended_action"].isin(selected_actions)
    ]

if selected_ae:
    table_df = table_df[
        table_df["employee_name"].isin(selected_ae)
    ]

if active_quotation_filter == "Yes":
    table_df = table_df[
        table_df["active_quotation_count"].fillna(0) > 0
    ]

elif active_quotation_filter == "No":
    table_df = table_df[
        table_df["active_quotation_count"].fillna(0) == 0
    ]

if expiring_quotation_filter == "Yes":
    table_df = table_df[
        table_df["expiring_quotation_count"].fillna(0) > 0
    ]

elif expiring_quotation_filter == "No":
    table_df = table_df[
        table_df["expiring_quotation_count"].fillna(0) == 0
    ]

if customer_status_filter == "Active":
    table_df = table_df[
        table_df["l90d_active"].fillna(0) == 1
    ]

elif customer_status_filter == "Inactive":
    table_df = table_df[
        table_df["l90d_active"].fillna(0) == 0
    ]

if new_customer_filter == "Yes":
    table_df = table_df[
        table_df["new_customer_l30d"].fillna(0) == 1
    ]

elif new_customer_filter == "No":
    table_df = table_df[
        table_df["new_customer_l30d"].fillna(0) == 0
    ]

if overdue_ar_filter == "Yes":
    table_df = table_df[
        table_df["amount_overdue"].fillna(0) > 0
    ]

elif overdue_ar_filter == "No":
    table_df = table_df[
        table_df["amount_overdue"].fillna(0) <= 0
    ]

if selected_grades:
    table_df = table_df[
        table_df["profile_grade"].isin(selected_grades)
    ]

if selected_revenue_segments:
    table_df = table_df[
        table_df["revenue_segment"].isin(
            selected_revenue_segments
        )
    ]

if selected_behaviour_segments:
    table_df = table_df[
        table_df["behaviour_segment"].isin(
            selected_behaviour_segments
        )
    ]

if selected_cashflow_segments:
    table_df = table_df[
        table_df["cashflow_risk_segment"].isin(
            selected_cashflow_segments
        )
    ]


# ==================================================
# CUSTOMER TABLE DISPLAY
# ==================================================

# Sort the full filtered dataset by Priority Score.
# Keep missing scores at the bottom.

table_df["priority_score"] = pd.to_numeric(
    table_df["priority_score"],
    errors="coerce"
)

table_df = table_df.sort_values(
    by="priority_score",
    ascending=False,
    na_position="last",
    kind="mergesort"
).reset_index(drop=True)


# --------------------------------------------------
# DEFAULT VISIBLE COLUMNS
# --------------------------------------------------

priority_columns = [
    "sales_rank",
    "master_company_name",
    "priority_score",
    "recommended_action",
    "profile_grade",
    "total_orders",
    "total_untaxed_sales",
    "amount_overdue",
    "active_quotation_count",
    "expiring_quotation_count",
    "active_quotation_amount",
    "days_since_last_purchase",
    "revenue_segment",
    "behaviour_segment",
    "cashflow_risk_segment"
]

# Only use default columns that exist in the dataset.

default_visible_columns = [
    col for col in priority_columns
    if col in table_df.columns
]

# All other dataset columns remain in table_df.
# They are not removed from the underlying dataframe.


# --------------------------------------------------
# TABLE INFORMATION
# --------------------------------------------------

st.caption(
    f"Showing {len(table_df):,} of {len(df):,} customers "
    f"| {len(default_visible_columns):,} default columns displayed "
    "| Sorted by Priority Score (Highest to Lowest)"
)


# --------------------------------------------------
# COLUMN FORMATTING
# --------------------------------------------------

column_config = {}

# Apply numeric formatting to all numeric columns.

for col in table_df.select_dtypes(
    include="number"
).columns:

    column_config[col] = st.column_config.NumberColumn(
        col,
        format="%,.2f"
    )


# Currency formatting

currency_columns = [
    "total_untaxed_sales",
    "amount_overdue",
    "active_quotation_amount"
]

for col in currency_columns:

    if col in table_df.columns:

        column_config[col] = st.column_config.NumberColumn(
            col,
            format="₱%,.2f"
        )


# Whole-number columns

integer_columns = [
    "sales_rank",
    "priority_score",
    "total_orders",
    "active_quotation_count",
    "expiring_quotation_count"
]

for col in integer_columns:

    if col in table_df.columns:

        column_config[col] = st.column_config.NumberColumn(
            col,
            format="%d"
        )


# Hide columns outside the default 15.
# They remain available in the native column selector.

for col in table_df.columns:

    if col not in default_visible_columns:
        column_config[col] = None


# --------------------------------------------------
# CONDITIONAL CELL COLORS
# --------------------------------------------------

risk_colors = {
    "Very Healthy": "#D9F0E2",
    "Healthy": "#E7F3E9",
    "Low Risk": "#FFF0CC",
    "High Risk": "#FCE0DC",
    "Unspecified Payment Terms": "#E9E9EC",
    "Unspecified Terms": "#E9E9EC"
}


def color_cashflow_risk(value):

    color = risk_colors.get(str(value).strip(), "")

    if not color:
        return ""

    text_color = (
        "#A93226"
        if str(value).strip() == "High Risk"
        else "#252B33"
    )

    return (
        f"background-color: {color}; "
        f"color: {text_color}; "
        "font-weight: 600;"
    )


def color_recommended_action(value):

    value = str(value).lower()

    if "collect" in value:
        return (
            "background-color: #FCE0DC; "
            "color: #A93226; "
            "font-weight: 600;"
        )

    if "review terms" in value or "renegotiate" in value:
        return (
            "background-color: #FFF0CC; "
            "color: #805B10; "
            "font-weight: 600;"
        )

    if "re-engage" in value or "reassess" in value:
        return (
            "background-color: #E9E9EC; "
            "color: #454B54; "
            "font-weight: 600;"
        )

    if "retain" in value or "grow" in value or "develop" in value:
        return (
            "background-color: #E7F3E9; "
            "color: #276749; "
            "font-weight: 600;"
        )

    return ""


def color_overdue_amount(value):

    try:
        if pd.notna(value) and float(value) > 0:
            return (
                "background-color: #FCE0DC; "
                "color: #A93226; "
                "font-weight: 700;"
            )
    except (ValueError, TypeError):
        pass

    return ""


def color_purchase_recency(value):

    try:
        if pd.notna(value) and float(value) > 90:
            return (
                "background-color: #FCE0DC; "
                "color: #A93226; "
                "font-weight: 600;"
            )
    except (ValueError, TypeError):
        pass

    return ""


def color_active_quotation_count(value):

    try:
        if pd.notna(value) and float(value) >= 1:
            return (
                "background-color: #D9F0E2; "
                "color: #276749; "
                "font-weight: 700;"
            )
    except (ValueError, TypeError):
        pass

    return ""


# --------------------------------------------------
# PRIORITY SCORE COLOR SCALE
# PALE BLUE → DEEP CORPORATE BLUE
# --------------------------------------------------

priority_cmap = LinearSegmentedColormap.from_list(
    "blue_gradient",
    [
        "#EAF3FB",
        "#B8D4ED",
        "#6FA8D8",
        "#2878B5",
        "#174A78"
    ]
)


def color_priority_score(value):

    if pd.isna(value):
        return ""

    try:
        value = float(value)
    except (ValueError, TypeError):
        return ""

    if not 0 <= value <= 100:
        return ""

    color = to_hex(priority_cmap(value / 100))

    if value >= 65:
        text_color = "#FFFFFF"
    else:
        text_color = "#17324A"

    return (
        f"background-color: {color}; "
        f"color: {text_color}; "
        "font-weight: 700;"
    )


# --------------------------------------------------
# APPLY STYLES
# --------------------------------------------------

styled_df = table_df.style

styled_df = styled_df.map(
    color_priority_score,
    subset=["priority_score"]
)

styled_df = styled_df.map(
    color_cashflow_risk,
    subset=["cashflow_risk_segment"]
)

styled_df = styled_df.map(
    color_recommended_action,
    subset=["recommended_action"]
)

styled_df = styled_df.map(
    color_overdue_amount,
    subset=["amount_overdue"]
)

styled_df = styled_df.map(
    color_purchase_recency,
    subset=["days_since_last_purchase"]
)

styled_df = styled_df.map(
    color_active_quotation_count,
    subset=["active_quotation_count"]
)


# --------------------------------------------------
# DISPLAY NATIVE STREAMLIT TABLE
# --------------------------------------------------

st.dataframe(
    styled_df,
    column_config=column_config,
    column_order=default_visible_columns,
    use_container_width=True,
    hide_index=True,
    height=750,
    key="customer_master_table"
)


# --------------------------------------------------
# DOWNLOAD COMPLETE FILTERED CUSTOMER DATA
# --------------------------------------------------

# The underlying dataframe retains all columns.
# Export the complete filtered and sorted dataset.

csv = table_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Complete Customer Data (CSV)",
    data=csv,
    file_name="promocentral_customer_profiles.csv",
    mime="text/csv"
)


# ==================================================
# DEVELOPER WATERMARK
# ==================================================

st.markdown("""
<div class="developer-watermark">
    Developed by: Paolo Magalona
</div>
""", unsafe_allow_html=True)
