
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

from src.data_cleaning import clean_claims
from src.data_processing import SELECTED_COLUMNS
from src.reporting import generate_exception_report
from src.ai_insights import generate_ai_insights

from src.analytics import (
    calculate_kpis,
    claims_by_year,
    claims_by_county,
    claims_by_flood_zone,
    payment_breakdown
)

from src.exception_monitoring import (
    detect_exceptions,
    summarize_exceptions,
    calculate_exception_kpis
)

# Page configuration
st.set_page_config(
    page_title="ClaimOps AI",
    page_icon="📊",
    layout="wide"
)

PROJECT_ROOT = Path(__file__).resolve().parent

DATA_FILE = (
    PROJECT_ROOT / "data/processed/florida_claims.csv"
)


@st.cache_data
def load_data(source):
    """Load and prepare claims data."""

    df = pd.read_csv(source, dtype="string")

    missing_columns = [
        column for column in SELECTED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )

    return clean_claims(df)


def format_currency(value):
    """Format financial metrics for display."""

    if pd.isna(value):
        return "N/A"

    if abs(value) >= 1_000_000_000:
        return f"${value / 1_000_000_000:,.2f}B"

    elif abs(value) >= 1_000_000:
        return f"${value / 1_000_000:,.2f}M"

    return f"${value:,.0f}"


def format_days(value):
    """Format timing metrics for display."""

    if pd.isna(value):
        return "N/A"

    return f"{value:,.1f} days"


# Application header
st.title("ClaimOps AI")

st.caption(
    "Intelligent Claims Operations & Monitoring"
)

st.write(
    "An interactive decision-support tool for "
    "insurance claims analytics, operational "
    "monitoring and reporting."
)


# Sidebar data source
st.sidebar.header("Data Source")

uploaded_file = st.sidebar.file_uploader(
    "Upload a compatible claims CSV",
    type=["csv"]
)

try:

    if uploaded_file is not None:
        df = load_data(uploaded_file)
        st.sidebar.success("Uploaded dataset loaded")

    elif DATA_FILE.exists():
        df = load_data(DATA_FILE)
        st.sidebar.info("Florida NFIP claims dataset")

    else:
        st.warning("Please upload a compatible claims CSV.")
        st.stop()

except Exception as error:
    st.error(f"Unable to load dataset: {error}")
    st.stop()


# Dashboard filters
st.sidebar.header("Dashboard Filters")

states = sorted(
    df["state"].dropna().unique().tolist()
)

selected_states = st.sidebar.multiselect(
    "State",
    options=states,
    default=states
)

years = sorted(
    df["yearOfLoss"].dropna().unique().tolist()
)

selected_years = st.sidebar.multiselect(
    "Year of Loss",
    options=years,
    default=years
)

filtered_df = df.loc[
    df["state"].isin(selected_states) &
    df["yearOfLoss"].isin(selected_years)
].copy()


# Handle empty filter results
if filtered_df.empty:
    st.warning("No records match the selected filters.")
    st.stop()


# Calculate operational metrics
kpis = calculate_kpis(filtered_df)

st.header("Claims Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Claims Records",
    f"{kpis['total_claims']:,}"
)

col2.metric(
    "Total Recorded Payments",
    format_currency(kpis["total_payments"])
)

col3.metric(
    "Average Recorded Payment",
    format_currency(kpis["average_payment"])
)

col4.metric(
    "Payment Data Completeness",
    f"{kpis['payment_completeness']:.2f}%"
)

col5, col6, col7, col8 = st.columns(4)

col5.metric(
    "Median Recorded Payment",
    format_currency(kpis["median_payment"])
)

col6.metric(
    "Missing Payment Records",
    f"{kpis['missing_payment_records']:,}"
)

col7.metric(
    "Median Loss to Opening",
    format_days(kpis["median_days_to_open"])
)

col8.metric(
    "Median Opening to Recent Payment",
    format_days(kpis["median_days_to_payment"])
)

st.caption(
    "Payment metrics use complete payment records. "
    "Timing metrics exclude negative intervals and "
    "do not represent claim settlement times."
)

st.divider()


# Annual claims trends
st.header("Claims Trends")

annual_data = claims_by_year(filtered_df)

annual_data["yearOfLoss"] = (
    annual_data["yearOfLoss"].astype(str)
)

left, right = st.columns(2)

with left:

    volume_chart = px.bar(
        annual_data,
        x="yearOfLoss",
        y="claim_count",
        title="Annual Claims Volume",
        labels={
            "yearOfLoss": "Year of Loss",
            "claim_count": "Claims Records"
        }
    )
    volume_chart.update_xaxes(type="category")
    st.plotly_chart(
        volume_chart,
        use_container_width=True
    )

with right:

    payment_chart = px.bar(
        annual_data,
        x="yearOfLoss",
        y="total_payments",
        title="Annual Recorded Payments",
        labels={
            "yearOfLoss": "Year of Loss",
            "total_payments": "Recorded Payments ($)"
        }
    )
    payment_chart.update_xaxes(type="category")
    st.plotly_chart(
        payment_chart,
        use_container_width=True
    )



# Geographic and financial analysis
st.header("Claims Distribution")

left, right = st.columns(2)

with left:

    county_data = claims_by_county(filtered_df)

    if county_data.empty:

        st.info("County information is unavailable.")

    else:

        county_chart = px.bar(
            county_data.sort_values("claim_count"),
            x="claim_count",
            y="countyCode",
            orientation="h",
            title="Top 10 Counties by Claims Volume",
            labels={
                "countyCode": "County Code",
                "claim_count": "Claims Records"
            },
            hover_data={
                "total_payments": ":$,.2f"
            }
        )

        county_chart.update_yaxes(type="category")

        st.plotly_chart(
            county_chart,
            use_container_width=True
        )

with right:

    breakdown = payment_breakdown(filtered_df)

    breakdown_chart = px.bar(
        breakdown,
        x="Payment Type",
        y="Amount",
        title="Payment Breakdown by Component",
        labels={"Amount": "Recorded Payments ($)"}
    )

    st.plotly_chart(
        breakdown_chart,
        use_container_width=True
    )


# Flood zone analysis
st.header("Flood Zone Analysis")

flood_zone_data = claims_by_flood_zone(filtered_df)

flood_zone_chart = px.bar(
    flood_zone_data,
    x="ratedFloodZone",
    y="claim_count",
    title="Top 10 Rated Flood Zones by Claims Volume",
    labels={
        "ratedFloodZone": "Rated Flood Zone",
        "claim_count": "Claims Records"
    },
    hover_data={
        "total_payments": ":$,.2f"
    }
)

st.plotly_chart(
    flood_zone_chart,
    use_container_width=True
)

st.caption(
    "Claims volume reflects historical records, "
    "not the probability of future losses."
)

# Claims record explorer
st.header("Claims Record Explorer")

display_columns = [
    "id",
    "state",
    "countyCode",
    "reportedZipCode",
    "ratedFloodZone",
    "yearOfLoss",
    "totalPayment",
    "totalDamage",
    "totalCoverage",
    "daysToOpen",
    "daysToRecentPayment",
    "paymentDataAvailable"
]

st.dataframe(
    filtered_df[display_columns].head(1000),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Displaying up to 1,000 records. "
    "Dashboard calculations use all matching records."
)

st.divider()


# Operational exception monitoring
st.header("Operational Exception Monitoring")

st.write(
    "Identify and prioritize claims records "
    "requiring additional operational review."
)

st.subheader("Monitoring Thresholds")

left, right = st.columns(2)

with left:

    high_payment_threshold = st.number_input(
        "High-Value Payment Threshold ($)",
        min_value=0,
        value=500_000,
        step=50_000
    )

with right:

    opening_days_threshold = st.number_input(
        "Extended Opening Threshold (Days)",
        min_value=0,
        value=30,
        step=5
    )

st.caption(
    "Configurable demonstration thresholds. "
    "These are not official insurer standards."
)


# Run exception detection
exceptions = detect_exceptions(
    filtered_df,
    high_payment_threshold=high_payment_threshold,
    opening_days_threshold=opening_days_threshold
)

exception_summary = summarize_exceptions(exceptions)

exception_kpis = calculate_exception_kpis(
    filtered_df,
    exceptions
)


# Exception metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Unique Flagged Claims",
    f"{exception_kpis['flagged_claims']:,}"
)

col2.metric(
    "Total Exceptions",
    f"{exception_kpis['total_exceptions']:,}"
)

col3.metric(
    "High-Priority Claims",
    f"{exception_kpis['high_priority_claims']:,}"
)

col4.metric(
    "Exception Rate",
    f"{exception_kpis['exception_rate']:.2f}%"
)

st.caption(
    "A single claim may trigger multiple rules. "
    "Exception flags require human review and "
    "do not establish fraud or policy violations."
)


# Exception distribution chart
st.subheader("Exception Distribution")

if exception_summary.empty:

    st.success(
        "No exceptions detected under the current rules."
    )

else:

    exception_chart = px.bar(
        exception_summary.sort_values("exception_count"),
        x="exception_count",
        y="exceptionType",
        color="reviewPriority",
        orientation="h",
        title="Exceptions by Type and Review Priority",
        color_discrete_map={
            "High": "#DC6262",
            "Medium": "#E5A34B"
        },
        labels={
            "exception_count": "Exception Count",
            "exceptionType": "Exception Type",
            "reviewPriority": "Review Priority"
        }
    )

    exception_chart.update_layout(height=450)

    st.plotly_chart(
        exception_chart,
        use_container_width=True
    )


# Exception review queue
st.subheader("Exception Review Queue")

left, right = st.columns(2)

with left:

    exception_types = sorted(
        exceptions["exceptionType"].unique().tolist()
    )

    selected_types = st.multiselect(
        "Exception Type",
        options=exception_types,
        default=exception_types
    )

with right:

    selected_priorities = st.multiselect(
        "Review Priority",
        options=["High", "Medium"],
        default=["High", "Medium"]
    )

review_queue = exceptions.loc[
    exceptions["exceptionType"].isin(selected_types)
    &
    exceptions["reviewPriority"].isin(selected_priorities)
].copy()

review_queue = review_queue.sort_values(
    ["reviewPriority", "exceptionType"]
)

st.write(
    f"**{len(review_queue):,} exception records** "
    f"across **{review_queue['id'].nunique():,} "
    "unique claims** in the current review queue."
)

st.dataframe(
    review_queue.head(1000),
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Displaying up to 1,000 exception records. "
    "Downloads include the entire filtered review queue."
)


# Download exception report
report_data = generate_exception_report(review_queue)

st.download_button(
    label="Download Exception Report (CSV)",
    data=report_data,
    file_name="claimops_exception_report.csv",
    mime="text/csv",
    disabled=review_queue.empty
)


st.divider()


# AI-assisted operational insights
st.header("AI-Assisted Operational Insights")

st.write(
    "Generate an operational summary and recommended "
    "review actions based on the current claims dataset "
    "and monitoring thresholds."
)

st.caption(
    "Claim metrics are calculated using Python. "
    "A local AI model assists with selecting review "
    "recommendations, with a rule-based fallback "
    "when the AI service is unavailable."
)


# Prepare operational metrics
ai_metrics = {
    "total_claims": len(filtered_df),
    "flagged_claims": exception_kpis["flagged_claims"],
    "total_exceptions": exception_kpis["total_exceptions"],
    "high_priority_claims": exception_kpis["high_priority_claims"]
}


# Count exceptions by type
ai_exception_counts = (
    exceptions["exceptionType"]
    .value_counts()
    .to_dict()
)


# Identify the current analysis context
ai_context = (
    int(pd.util.hash_pandas_object(
        filtered_df, index=True
    ).sum()),
    len(filtered_df),
    high_payment_threshold,
    opening_days_threshold
)


# Clear outdated insights when the analysis changes
if st.session_state.get("ai_context") != ai_context:

    st.session_state.pop("ai_result", None)
    st.session_state["ai_context"] = ai_context


# Generate insights only when requested
if st.button(
    "Generate Operational Insights",
    type="primary",
    disabled=filtered_df.empty
):

    with st.spinner("Generating operational insights..."):

        st.session_state["ai_result"] = generate_ai_insights(
            ai_metrics,
            ai_exception_counts
        )


# Display generated insights
if "ai_result" in st.session_state:

    ai_result = st.session_state["ai_result"]

    st.subheader("Executive Summary")

    st.write(ai_result["summary"])

    st.subheader("Recommended Review Actions")

    for action in ai_result["actions"]:

        st.markdown(f"- {action}")

    if ai_result["source"] == "AI-assisted (Ollama)":

        st.success(
            "Recommendation source: AI-assisted (Ollama)"
        )

    else:

        st.info(
            "Recommendation source: Rule-based fallback"
        )

else:

    st.info(
        "Select Generate Operational Insights to "
        "analyze the current claims selection."
    )


st.caption(
    "Insights reflect the dashboard filters and monitoring "
    "thresholds, not the additional exception review queue filters."
)

st.caption(
    "Operational decision-support only. All recommendations "
    "require human review and do not establish fraud, "
    "policy violations, or claims eligibility."
)


st.divider()

st.caption(
    "Demonstration project using public FEMA NFIP "
    "redacted claims data. Not affiliated with FEMA "
    "or Kin Insurance."
)