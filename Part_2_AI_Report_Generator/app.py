import json
import html
from io import BytesIO

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from validation import load_and_validate_workbook
from analysis import (
    calculate_kpis,
    generate_evidence_based_insights,
    detect_anomalies,
    calculate_what_if,
    compare_results
)
from ai_report import (
    generate_executive_summary,
    ask_financial_ai,
    explain_insights,
    explain_anomalies,
    explain_scenario,
    explain_comparison
)
from report_builder import (
    build_management_report,
    build_pdf_management_report
)


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="FINSIGHT 360 | Banking Intelligence",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# PROFESSIONAL DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F4F7FB;
    color: #14243A;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

[data-testid="stSidebar"] {
    background: #10243E;
}

[data-testid="stSidebar"] * {
    color: #EAF1FA;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 7px 10px;
    border-radius: 8px;
}

.brand {
    font-size: 27px;
    font-weight: 800;
    letter-spacing: 1px;
    color: #FFFFFF;
    padding-top: 12px;
}

.brand span {
    color: #35C69A;
}

.sidebar-caption {
    color: #AFC2D8;
    font-size: 10px;
    letter-spacing: 2px;
    margin-bottom: 22px;
}

.hero {
    background: linear-gradient(115deg, #10243E, #1C4564);
    border-radius: 19px;
    padding: 30px 34px;
    margin-bottom: 24px;
    border-left: 5px solid #35C69A;
    box-shadow: 0 10px 25px rgba(16,36,62,0.10);
}

.hero h1 {
    color: #FFFFFF;
    font-size: 31px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #C7D7E9;
    font-size: 14px;
    margin-bottom: 0;
}

.section-label {
    color: #159B78;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 5px;
}

.section-title {
    color: #142D4B;
    font-size: 23px;
    font-weight: 800;
    margin-bottom: 18px;
}

.metric-card {
    background: #FFFFFF;
    border: 1px solid #E5EAF1;
    border-radius: 15px;
    padding: 19px;
    min-height: 132px;
    box-shadow: 0 5px 18px rgba(20,40,70,0.045);
    margin-bottom: 13px;
}

.metric-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.metric-icon {
    font-size: 22px;
    color: #169B78;
}

.metric-label {
    color: #52647A;
    font-size: 12px;
    font-weight: 600;
    margin-top: 10px;
}

.metric-value {
    color: #142D4B;
    font-size: 23px;
    font-weight: 800;
    margin-top: 6px;
    overflow-wrap: anywhere;
    line-height: 1.35;
}

.metric-note {
    color: #159B78;
    font-size: 10px;
    margin-top: 7px;
}

.panel {
    background: #FFFFFF;
    border: 1px solid #E5EAF1;
    border-radius: 15px;
    padding: 19px;
    margin-bottom: 18px;
}

.insight-card {
    background: #FFFFFF;
    border: 1px solid #E5EAF1;
    border-left: 4px solid #35C69A;
    border-radius: 12px;
    padding: 17px;
    margin-bottom: 12px;
}

.insight-heading {
    color: #142D4B;
    font-weight: 700;
    font-size: 14px;
}

.insight-text {
    color: #52647A;
    font-size: 13px;
    margin-top: 7px;
}

.status-pill {
    display: inline-block;
    background: #E4F7F0;
    color: #13835F;
    padding: 6px 11px;
    border-radius: 30px;
    font-size: 11px;
    font-weight: 700;
}

/* =====================================================
   EXCEL UPLOADER - HIGH CONTRAST FIX
   ===================================================== */

[data-testid="stSidebar"] [data-testid="stFileUploader"] {
    background: #FFFFFF !important;
    border: 2px solid #35C69A !important;
    border-radius: 13px !important;
    padding: 12px !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] * {
    color: #142D4B !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
    background: #EAF7F5 !important;
    border: 2px dashed #159B78 !important;
    border-radius: 10px !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] button {
    background: #159B78 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploaderFile"] {
    background: #EAF7F5 !important;
    border: 1px solid #B7E4D6 !important;
    border-radius: 8px !important;
}

[data-testid="stSidebar"] [data-testid="stFileUploaderFile"] * {
    color: #142D4B !important;
    font-weight: 700 !important;
}

/* Uploaded file name card */

.uploaded-file-card {
    background: #E4F7F0;
    border: 1px solid #35C69A;
    border-radius: 11px;
    padding: 12px;
    margin-top: 12px;
    margin-bottom: 12px;
}

.uploaded-file-label {
    color: #13835F;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1.5px;
}

.uploaded-file-name {
    color: #142D4B;
    font-size: 13px;
    font-weight: 800;
    overflow-wrap: anywhere;
    margin-top: 7px;
}

.uploaded-file-detail {
    color: #52647A;
    font-size: 11px;
    margin-top: 6px;
}

/* Buttons */

.stButton > button,
.stDownloadButton > button {
    border-radius: 9px;
    font-weight: 700;
    min-height: 40px;
}

.stButton > button {
    background: #159B78;
    color: #FFFFFF;
    border: none;
}

.stButton > button:hover {
    background: #117A60;
    color: #FFFFFF;
    border: none;
}

.stDownloadButton > button {
    background: #173F70;
    color: #FFFFFF;
    border: none;
}

.stDownloadButton > button:hover {
    background: #10243E;
    color: #FFFFFF;
}

/* Metric widgets */

[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E5EAF1;
    border-radius: 12px;
    padding: 15px;
}

[data-testid="stMetricLabel"] {
    color: #52647A !important;
}

[data-testid="stMetricValue"] {
    color: #142D4B !important;
    overflow-wrap: anywhere !important;
}

/* Tables */

[data-testid="stDataFrame"] {
    border: 1px solid #E5EAF1;
    border-radius: 10px;
}

/* Text inputs */

.stTextInput input,
.stTextArea textarea {
    background: #FFFFFF !important;
    color: #142D4B !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}

/* Select boxes */

[data-baseweb="select"] > div {
    background: #FFFFFF;
    border-radius: 8px;
}

/* Tabs */

.stTabs [aria-selected="true"] {
    color: #159B78 !important;
}

/* Insight and report areas */

[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #E5EAF1;
    border-radius: 10px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def indian_currency(value):

    try:
        number = int(round(float(value)))
    except Exception:
        return str(value)

    sign = "-" if number < 0 else ""
    number = abs(number)

    text = str(number)

    if len(text) <= 3:
        return sign + text

    last_three = text[-3:]
    remaining = text[:-3]
    parts = []

    while len(remaining) > 2:
        parts.insert(0, remaining[-2:])
        remaining = remaining[:-2]

    if remaining:
        parts.insert(0, remaining)

    return sign + ",".join(parts + [last_three])


def currency(value):
    return "₹" + indian_currency(value)


def metric_card(label, value, icon, note="Calculated from workbook"):

    safe_label = html.escape(str(label))
    safe_value = html.escape(str(value))
    safe_icon = html.escape(str(icon))
    safe_note = html.escape(str(note))

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-top">
            <div class="metric-icon">{safe_icon}</div>
            <span class="status-pill">VERIFIED</span>
        </div>
        <div class="metric-label">{safe_label}</div>
        <div class="metric-value">{safe_value}</div>
        <div class="metric-note">{safe_note}</div>
    </div>
    """, unsafe_allow_html=True)


def section_heading(label, title):

    st.markdown(
        f"""
        <div class="section-label">{html.escape(str(label))}</div>
        <div class="section-title">{html.escape(str(title))}</div>
        """,
        unsafe_allow_html=True
    )


def make_chart(fig, height=390):

    fig.update_layout(
        height=height,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Inter",
            color="#52647A",
            size=12
        ),
        title=dict(
            x=0.02,
            xanchor="left",
            y=0.98,
            yanchor="top",
            font=dict(
                size=16,
                color="#142D4B"
            )
        ),
        margin=dict(
            l=25,
            r=25,
            t=85,
            b=95
        ),
        legend=dict(
            orientation="h",
            yanchor="top",
            y=-0.20,
            xanchor="center",
            x=0.5,
            font=dict(size=11),
            title=dict(text="")
        )
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor="#E5EAF1",
        automargin=True
    )

    fig.update_yaxes(
        gridcolor="#EDF1F5",
        zeroline=False,
        automargin=True
    )

    return fig


def context_for_ai(result):

    return {
        "Financial KPIs": result["kpis"],
        "Loan Category Summary":
            result["loan_category_summary"].to_dict("records"),
        "Branch Summary":
            result["branch_summary"].to_dict("records"),
        "Risk Summary":
            result["risk_summary"].to_dict("records"),
        "Definitions": {
            "Overdue Loans":
                "Distinct Loan_ID values with at least one overdue repayment record.",
            "Overdue Percentage":
                "Distinct overdue loans divided by distinct loans in repayment history.",
            "Outstanding Amount":
                "Sum of Outstanding_Amount at repayment-record level."
        },
        "Important Notes": [
            "Python calculations are the source of truth.",
            "The workbook uses synthetic training data.",
            "Risk labels are simplified project indicators.",
            "AI explanations require human review."
        ]
    }


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.markdown(
        '<div class="brand">FIN<span>SIGHT</span> 360</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-caption">BANKING INTELLIGENCE PLATFORM</div>',
        unsafe_allow_html=True
    )

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Executive Overview",
            "Loan Portfolio",
            "Risk Intelligence",
            "Branch Performance",
            "Insights & Recommendations",
            "Anomaly Detection",
            "What-if Analysis",
            "Period Comparison",
            "Data Explorer",
            "AI Financial Assistant",
            "Management Reports"
        ]
    )

    st.divider()

    st.markdown("**PROJECT INFORMATION**")
    st.caption("Banking & Financial Risk Analytics")
    st.caption("FINSIGHT 360 | Capstone Part 2")

    st.markdown("---")

    st.caption("DATA SOURCE")

    upload = st.file_uploader(
        "Upload Part 1 Excel workbook",
        type=["xlsx"],
        help="Upload Banking_Risk_Analysis_Final.xlsx"
    )


# =========================================================
# MAIN HEADER
# =========================================================

st.markdown("""
<div class="hero">
    <div style="font-size:11px;letter-spacing:2px;color:#55D8AD;font-weight:800;">
        FINSIGHT 360 | COMMAND CENTER
    </div>
    <h1>Banking Financial Intelligence</h1>
    <p>
        Enterprise portfolio monitoring · Repayment analytics ·
        Financial risk intelligence · AI-powered reporting
    </p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# WORKBOOK UPLOAD AND VALIDATION
# =========================================================

if upload is None:

    st.info(
        "Upload your Banking_Risk_Analysis_Final.xlsx workbook "
        "using the sidebar to access the dashboard."
    )

    section_heading(
        "PLATFORM OVERVIEW",
        "Your Financial Intelligence Workspace"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="panel">
            <h3>📊 Portfolio Analytics</h3>
            <p>Explore loan categories, application performance and financial KPIs.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="panel">
            <h3>🛡️ Risk Intelligence</h3>
            <p>Investigate outstanding balances, overdue loans and data-quality flags.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="panel">
            <h3>🤖 AI Financial Copilot</h3>
            <p>Ask management questions and generate Word and PDF reports.</p>
        </div>
        """, unsafe_allow_html=True)

    st.stop()


try:

    file_bytes = upload.getvalue()

    data = load_and_validate_workbook(
        BytesIO(file_bytes)
    )

    result = calculate_kpis(data)

except Exception as exc:

    st.error(f"Workbook validation failed: {exc}")
    st.stop()


# =========================================================
# UPLOADED FILE DETAILS
# =========================================================

safe_filename = html.escape(upload.name)

st.sidebar.success("Workbook successfully loaded")

st.sidebar.markdown(
    f"""
    <div class="uploaded-file-card">
        <div class="uploaded-file-label">
            UPLOADED EXCEL FILE
        </div>
        <div class="uploaded-file-name">
            📊 {safe_filename}
        </div>
        <div class="uploaded-file-detail">
            Excel Workbook · Ready for Analysis
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown("**WORKBOOK INFORMATION**")

for sheet in [
    "Customer_Details",
    "Loan_Applications",
    "Repayment_History",
    "Branch_Details"
]:

    st.sidebar.write(
        f"📄 {sheet}: {len(data[sheet]):,} rows"
    )

if data.get("_validation_issues"):

    with st.expander("Workbook Validation Warnings"):

        for issue in data["_validation_issues"]:
            st.warning(issue)


# =========================================================
# COMMON DATA
# =========================================================

k = result["kpis"]

loan_df = result["loan_category_summary"].copy()
risk_df = result["risk_summary"].copy()
branch_df = result["branch_summary"].copy()

insights = generate_evidence_based_insights(result)
anomalies = detect_anomalies(data)

context = context_for_ai(result)

context_text = json.dumps(
    context,
    indent=2,
    default=str
)


# =========================================================
# EXECUTIVE OVERVIEW
# =========================================================

if page == "Executive Overview":

    section_heading(
        "MANAGEMENT DASHBOARD",
        "Executive Overview"
    )

    st.caption(
        "A consolidated view of loan portfolio size, "
        "repayment activity and financial exposure."
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        metric_card(
            "Total Customers",
            f"{k['Total Customers']:,}",
            "👥"
        )

    with c2:
        metric_card(
            "Total Loans",
            f"{k['Total Loans']:,}",
            "💳"
        )

    with c3:
        metric_card(
            "Approved Loans",
            f"{k['Approved Loans']:,}",
            "✓"
        )

    c1, c2, c3 = st.columns(3)

    with c1:
        metric_card(
            "Total Loan Amount",
            currency(k["Total Loan Amount"]),
            "₹"
        )

    with c2:
        metric_card(
            "Repayments Received",
            currency(k["Repayments Received"]),
            "↗"
        )

    with c3:
        metric_card(
            "Outstanding Amount",
            currency(k["Outstanding Amount"]),
            "◈"
        )

    c1, c2, c3 = st.columns(3)

    with c1:
        metric_card(
            "Pending Loans",
            f"{k['Pending Loans']:,}",
            "◷"
        )

    with c2:
        metric_card(
            "Overdue Loans",
            f"{k['Overdue Loans']:,}",
            "⚠"
        )

    with c3:
        metric_card(
            "Overdue Percentage",
            f"{k['Overdue Percentage']}%",
            "%"
        )

    st.divider()

    section_heading(
        "FINANCIAL BREAKDOWN",
        "Portfolio & Risk Snapshot"
    )

    left, right = st.columns(2)

    with left:

        fig = px.pie(
            loan_df,
            names="Loan_Category",
            values="Total_Loans",
            hole=0.58,
            title="Loan Distribution by Category",
            color_discrete_sequence=[
                "#0875C9",
                "#2BB39B",
                "#F04444",
                "#F5A5AC",
                "#83C5F5"
            ]
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent",
            hovertemplate=(
                "<b>%{label}</b><br>"
                "Loans: %{value}<br>"
                "Share: %{percent}"
                "<extra></extra>"
            )
        )

        st.plotly_chart(
            make_chart(fig, 410),
            use_container_width=True
        )

    with right:

        fig = px.bar(
            risk_df,
            x="Risk_Category",
            y="Outstanding_Amount",
            color="Risk_Category",
            title="Outstanding Amount by Risk Category",
            color_discrete_sequence=[
                "#0875C9",
                "#83C5F5",
                "#F04444",
                "#F5A5AC"
            ]
        )

        fig.update_traces(
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Outstanding: ₹%{y:,.0f}"
                "<extra></extra>"
            )
        )

        st.plotly_chart(
            make_chart(fig, 410),
            use_container_width=True
        )

    section_heading(
        "MANAGEMENT ATTENTION",
        "Key Business Observations"
    )

    for index, item in enumerate(insights, 1):

        observation = html.escape(str(item["observation"]))
        recommendation = html.escape(str(item["recommendation"]))

        st.markdown(f"""
        <div class="insight-card">
            <div class="insight-heading">
                Observation {index}
            </div>
            <div class="insight-text">
                {observation}
            </div>
            <div class="insight-text">
                <b>Suggested review:</b>
                {recommendation}
            </div>
        </div>
        """, unsafe_allow_html=True)


# =========================================================
# LOAN PORTFOLIO
# =========================================================

elif page == "Loan Portfolio":

    section_heading(
        "PORTFOLIO MANAGEMENT",
        "Loan Portfolio Analysis"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Loan Amount",
        currency(k["Total Loan Amount"])
    )

    c2.metric(
        "Approved Loan Amount",
        currency(k["Approved Loan Amount"])
    )

    c3.metric(
        "Total Loan Categories",
        loan_df["Loan_Category"].nunique()
    )

    left, right = st.columns(2)

    with left:

        fig = px.pie(
            loan_df,
            names="Loan_Category",
            values="Total_Loans",
            hole=0.5,
            title="Loan Category Distribution"
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent"
        )

        st.plotly_chart(
            make_chart(fig),
            use_container_width=True
        )

    with right:

        fig = px.bar(
            loan_df.sort_values(
                "Total_Loan_Amount",
                ascending=False
            ),
            x="Loan_Category",
            y="Total_Loan_Amount",
            color="Loan_Category",
            title="Loan Amount by Category"
        )

        st.plotly_chart(
            make_chart(fig),
            use_container_width=True
        )

    section_heading(
        "DETAILED BREAKDOWN",
        "Category-wise Financial Summary"
    )

    st.dataframe(
        loan_df,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# RISK INTELLIGENCE
# =========================================================

elif page == "Risk Intelligence":

    section_heading(
        "RISK MONITORING",
        "Repayment Risk Intelligence"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Overdue Loans",
        f"{k['Overdue Loans']:,}"
    )

    c2.metric(
        "Loans in Repayment",
        f"{k['Loans in Repayment']:,}"
    )

    c3.metric(
        "Overdue Percentage",
        f"{k['Overdue Percentage']}%"
    )

    left, right = st.columns(2)

    with left:

        fig = px.pie(
            risk_df,
            names="Risk_Category",
            values="Total_Records",
            hole=0.55,
            title="Repayment Record Distribution"
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent"
        )

        st.plotly_chart(
            make_chart(fig),
            use_container_width=True
        )

    with right:

        fig = px.bar(
            risk_df,
            x="Risk_Category",
            y="Outstanding_Amount",
            color="Risk_Category",
            title="Outstanding Exposure by Risk Category"
        )

        st.plotly_chart(
            make_chart(fig),
            use_container_width=True
        )

    section_heading(
        "RISK DETAILS",
        "Risk Category Summary"
    )

    st.dataframe(
        risk_df,
        use_container_width=True,
        hide_index=True
    )

    st.warning(
        "Risk categories are simplified project indicators, "
        "not official credit-risk grades."
    )


# =========================================================
# BRANCH PERFORMANCE
# =========================================================

elif page == "Branch Performance":

    section_heading(
        "NETWORK PERFORMANCE",
        "Branch Intelligence"
    )

    left, right = st.columns(2)

    with left:

        fig = px.bar(
            branch_df.sort_values(
                "Total_Loans",
                ascending=False
            ),
            x="Branch_Name",
            y="Total_Loans",
            title="Loan Volume by Branch",
            color="Total_Loans"
        )

        st.plotly_chart(
            make_chart(fig, 420),
            use_container_width=True
        )

    with right:

        fig = px.bar(
            branch_df.sort_values(
                "Outstanding_Amount",
                ascending=False
            ),
            x="Branch_Name",
            y="Outstanding_Amount",
            title="Outstanding Amount by Branch",
            color="Outstanding_Amount"
        )

        st.plotly_chart(
            make_chart(fig, 420),
            use_container_width=True
        )

    fig = px.bar(
        branch_df.sort_values(
            "Overdue_Loans",
            ascending=False
        ),
        x="Branch_Name",
        y="Overdue_Loans",
        title="Overdue Loan Count by Branch"
    )

    st.plotly_chart(
        make_chart(fig, 420),
        use_container_width=True
    )

    section_heading(
        "BRANCH SCORECARD",
        "Branch-wise Performance Details"
    )

    st.dataframe(
        branch_df,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# INSIGHTS AND RECOMMENDATIONS
# =========================================================

elif page == "Insights & Recommendations":

    section_heading(
        "BUSINESS INTELLIGENCE",
        "Evidence-based Insights"
    )

    st.caption(
        "Python identifies measurable observations. "
        "AI explains possible business relevance for human review."
    )

    for index, item in enumerate(insights, 1):

        with st.expander(
            f"Observation {index}",
            expanded=True
        ):

            st.markdown("**Observed result**")
            st.write(item["observation"])

            st.markdown("**Suggested management action**")
            st.write(item["recommendation"])

    if st.button(
        "Explain Insights with FINSIGHT AI",
        type="primary"
    ):

        with st.spinner("AI is reviewing the insights..."):

            explanation = explain_insights(
                insights,
                context
            )

        st.markdown("### AI Management Interpretation")
        st.write(explanation)


# =========================================================
# ANOMALY DETECTION
# =========================================================

elif page == "Anomaly Detection":

    section_heading(
        "DATA QUALITY INTELLIGENCE",
        "Anomaly Detection Studio"
    )

    st.caption(
        "Rule-based checks identify unusual values "
        "that may require investigation."
    )

    if anomalies:

        anomaly_df = pd.DataFrame(anomalies)

        c1, c2 = st.columns(2)

        c1.metric(
            "Detected Rule Flags",
            len(anomalies)
        )

        c2.metric(
            "Total Flagged Records",
            int(anomaly_df["count"].sum())
        )

        st.dataframe(
            anomaly_df,
            use_container_width=True,
            hide_index=True
        )

        if st.button(
            "Explain Flags with AI",
            type="primary"
        ):

            with st.spinner("Explaining data-quality flags..."):

                explanation = explain_anomalies(
                    anomalies
                )

            st.markdown("### AI Explanation")
            st.write(explanation)

    else:

        st.success(
            "No configured anomaly rules were triggered."
        )

    st.info(
        "A data-quality flag is not proof of fraud, "
        "misconduct or loan default."
    )


# =========================================================
# WHAT-IF ANALYSIS
# =========================================================

elif page == "What-if Analysis":

    section_heading(
        "SCENARIO PLANNING",
        "Financial What-if Analysis"
    )

    st.write(
        "Explore the hypothetical impact of reducing "
        "the current outstanding balance."
    )

    percentage = st.slider(
        "Hypothetical reduction in outstanding amount (%)",
        min_value=0,
        max_value=100,
        value=10,
        step=5
    )

    scenario = calculate_what_if(
        k["Outstanding Amount"],
        percentage
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Current Outstanding",
        currency(scenario["Current Outstanding"])
    )

    c2.metric(
        "Hypothetical Reduction",
        currency(scenario["Hypothetical Reduction"])
    )

    c3.metric(
        "Remaining Outstanding",
        currency(scenario["Remaining Outstanding"])
    )

    chart_df = pd.DataFrame({
        "Scenario": [
            "Current Outstanding",
            "Remaining Outstanding"
        ],
        "Amount": [
            scenario["Current Outstanding"],
            scenario["Remaining Outstanding"]
        ]
    })

    fig = px.bar(
        chart_df,
        x="Scenario",
        y="Amount",
        color="Scenario",
        title="Hypothetical Outstanding Comparison"
    )

    st.plotly_chart(
        make_chart(fig),
        use_container_width=True
    )

    st.info(
        "This is a hypothetical calculation, not a forecast "
        "or guarantee of actual collections."
    )

    if st.button(
        "Explain Scenario with AI",
        type="primary"
    ):

        with st.spinner("Preparing scenario explanation..."):

            explanation = explain_scenario(
                scenario
            )

        st.markdown("### AI Scenario Interpretation")
        st.write(explanation)


# =========================================================
# PERIOD COMPARISON
# =========================================================

elif page == "Period Comparison":

    section_heading(
        "PERFORMANCE COMPARISON",
        "Compare Two Reporting Workbooks"
    )

    st.info(
        "Upload a second workbook with the same four required "
        "sheets. Make sure both workbooks use compatible "
        "reporting periods and KPI definitions."
    )

    second_upload = st.file_uploader(
        "Upload second reporting workbook",
        type=["xlsx"],
        key="second_reporting_file"
    )

    if second_upload:

        try:

            second_data = load_and_validate_workbook(
                BytesIO(second_upload.getvalue())
            )

            second_result = calculate_kpis(
                second_data
            )

            comparison = compare_results(
                result,
                second_result
            )

            st.markdown("### KPI Comparison")

            st.dataframe(
                comparison,
                use_container_width=True,
                hide_index=True
            )

            fig = go.Figure()

            fig.add_trace(
                go.Bar(
                    name="Workbook 1",
                    x=comparison["Metric"],
                    y=comparison["Workbook 1"]
                )
            )

            fig.add_trace(
                go.Bar(
                    name="Workbook 2",
                    x=comparison["Metric"],
                    y=comparison["Workbook 2"]
                )
            )

            fig.update_layout(
                barmode="group",
                title="Financial KPI Comparison"
            )

            st.plotly_chart(
                make_chart(fig, 450),
                use_container_width=True
            )

            if st.button(
                "Explain Comparison with AI",
                type="primary"
            ):

                with st.spinner("Reviewing KPI differences..."):

                    explanation = explain_comparison(
                        comparison.to_dict("records")
                    )

                st.markdown("### AI Comparison Explanation")
                st.write(explanation)

        except Exception as exc:

            st.error(
                f"Second workbook validation failed: {exc}"
            )


# =========================================================
# DATA EXPLORER
# =========================================================

elif page == "Data Explorer":

    section_heading(
        "WORKBOOK EXPLORATION",
        "Banking Data Explorer"
    )

    sheet_names = [
        "Customer_Details",
        "Loan_Applications",
        "Repayment_History",
        "Branch_Details"
    ]

    selected_sheet = st.selectbox(
        "Select worksheet",
        sheet_names
    )

    df = data[selected_sheet]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Records",
        f"{len(df):,}"
    )

    c2.metric(
        "Total Columns",
        len(df.columns)
    )

    c3.metric(
        "Missing Values",
        int(df.isna().sum().sum())
    )

    st.markdown("### Data Preview")

    st.dataframe(
        df.head(100),
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### Column Information")

    info_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Missing Values": df.isna().sum().values,
        "Unique Values": df.nunique().values
    })

    st.dataframe(
        info_df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Selected Sheet as CSV",
        csv_data,
        file_name=f"{selected_sheet}.csv",
        mime="text/csv"
    )


# =========================================================
# AI FINANCIAL ASSISTANT
# =========================================================

elif page == "AI Financial Assistant":

    section_heading(
        "FINSIGHT AI COPILOT",
        "Financial Management Assistant"
    )

    st.caption(
        "Ask natural-language questions using aggregated "
        "financial summaries calculated by Python."
    )

    st.info(
        "Ollama must be running locally. "
        "Only aggregated financial context is provided to AI."
    )

    example_questions = [
        "Which branch has the highest outstanding amount?",
        "Which loan category has the largest loan amount?",
        "How many loans are overdue?",
        "Which risk category has the largest outstanding amount?",
        "What business actions can improve repayment follow-up?"
    ]

    with st.expander("Example Management Questions"):

        for question in example_questions:
            st.write("• " + question)

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    if st.button("Clear Chat History"):

        st.session_state.chat_history = []
        st.rerun()

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_question = st.chat_input(
        "Ask your financial question..."
    )

    if user_question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": user_question
        })

        with st.chat_message("user"):
            st.markdown(user_question)

        with st.chat_message("assistant"):

            with st.spinner(
                "FINSIGHT AI is analyzing the financial summaries..."
            ):

                answer = ask_financial_ai(
                    user_question,
                    context
                )

            st.markdown(answer)

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })


# =========================================================
# MANAGEMENT REPORTS
# =========================================================

elif page == "Management Reports":

    section_heading(
        "REPORTING CENTER",
        "Management Report Generator"
    )

    st.caption(
        "Generate a structured management report "
        "with Python-calculated KPIs and AI-generated explanations."
    )

    st.info(
        "Your Word and PDF download buttons are available below. "
        "You can generate the AI summary first, or download the "
        "reports using the verified Python calculations."
    )

    reporting_period = st.text_input(
        "Reporting Period",
        value="Not specified",
        placeholder="Example: January 2026"
    )

    if "finsight_summary" not in st.session_state:
        st.session_state.finsight_summary = ""

    if st.button(
        "Generate AI Executive Summary",
        type="primary"
    ):

        with st.spinner(
            "FINSIGHT AI is preparing the executive summary..."
        ):

            st.session_state.finsight_summary = (
                generate_executive_summary(context)
            )

    if st.session_state.finsight_summary:

        st.markdown("### Executive Summary")

        st.write(
            st.session_state.finsight_summary
        )

    else:

        st.info(
            "AI summary has not been generated yet. "
            "You can still download the reports."
        )

    ai_text = (
        st.session_state.finsight_summary
        or
        "AI summary was not generated. "
        "Refer to the verified Python-calculated tables."
    )

    try:

        word_bytes = build_management_report(
            k,
            loan_df,
            risk_df,
            branch_df,
            ai_text,
            insights,
            anomalies,
            reporting_period
        )

        pdf_bytes = build_pdf_management_report(
            k,
            loan_df,
            risk_df,
            branch_df,
            ai_text,
            insights,
            anomalies,
            reporting_period
        )

        st.divider()

        section_heading(
            "DOWNLOAD CENTER",
            "Export Management Reports"
        )

        left, right = st.columns(2)

        with left:

            st.download_button(
                "📄 Download Word Report",
                data=word_bytes,
                file_name="FINSIGHT_360_Management_Report.docx",
                mime=(
                    "application/vnd.openxmlformats-officedocument."
                    "wordprocessingml.document"
                ),
                use_container_width=True
            )

        with right:

            st.download_button(
                "📕 Download PDF Report",
                data=pdf_bytes,
                file_name="FINSIGHT_360_Management_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        st.success(
            "Word and PDF management reports are ready to download."
        )

    except Exception as exc:

        st.error(
            f"Unable to generate reports: {exc}"
        )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown("""
<div style="text-align:center;padding:12px;color:#718096;font-size:11px;">
    <b style="color:#17365D;">FINSIGHT 360</b>
    | Banking & Financial Risk Analytics
    | Capstone Project Part 2
    <br><br>
    Synthetic training data · Python is the calculation source of truth
    · AI interpretations require human review
    <br>
    No automated loan approval or rejection decisions
</div>
""", unsafe_allow_html=True)