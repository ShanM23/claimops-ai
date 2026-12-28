
import pandas as pd


def calculate_kpis(df):
    """Calculate key claims operations metrics."""

    valid_opening = df.loc[
        df["daysToOpen"] >= 0,
        "daysToOpen"
    ]

    valid_payment_timing = df.loc[
        df["daysToRecentPayment"] >= 0,
        "daysToRecentPayment"
    ]

    return {
        "total_claims": len(df),

        "total_payments": df["totalPayment"].sum(
            min_count=1
        ),

        "average_payment": df["totalPayment"].mean(),

        "median_payment": df["totalPayment"].median(),

        "payment_completeness": (
            df["paymentDataAvailable"].mean() * 100
        ),

        "missing_payment_records": (
            ~df["paymentDataAvailable"]
        ).sum(),

        "median_days_to_open": valid_opening.median(),

        "median_days_to_payment": (
            valid_payment_timing.median()
        )
    }


def claims_by_year(df):
    """Summarize claims volume and payments by year."""

    return (
        df.groupby("yearOfLoss")
        .agg(
            claim_count=("id", "size"),
            total_payments=(
                "totalPayment",
                lambda x: x.sum(min_count=1)
            ),
            average_payment=("totalPayment", "mean")
        )
        .reset_index()
        .sort_values("yearOfLoss")
    )



def claims_by_county(df, top_n=10):
    """Identify counties with the highest claims volume."""

    valid_counties = df.loc[
        df["countyCode"].str.fullmatch(
            r"\d{5}", na=False
        )
    ]

    return (
        valid_counties.groupby("countyCode")
        .agg(
            claim_count=("id", "size"),
            total_payments=(
                "totalPayment",
                lambda x: x.sum(min_count=1)
            )
        )
        .reset_index()
        .sort_values("claim_count", ascending=False)
        .head(top_n)
    )


def claims_by_flood_zone(df, top_n=10):
    """Summarize claims by rated flood zone."""

    return (
        df.groupby("ratedFloodZone")
        .agg(
            claim_count=("id", "size"),
            total_payments=(
                "totalPayment",
                lambda x: x.sum(min_count=1)
            )
        )
        .reset_index()
        .sort_values("claim_count", ascending=False)
        .head(top_n)
    )



def payment_breakdown(df):
    """Summarize payments by coverage component."""

    complete = df.loc[df["paymentDataAvailable"]]

    return pd.DataFrame({
        "Payment Type": [
            "Building",
            "Contents",
            "Increased Cost of Compliance"
        ],
        "Amount": [
            complete["amountPaidOnBuildingClaim"].sum(min_count=1),
            complete["amountPaidOnContentsClaim"].sum(min_count=1),
            complete[
                "amountPaidOnIncreasedCostOfComplianceClaim"
            ].sum(min_count=1)
        ]
    })
