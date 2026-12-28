
import pandas as pd


def detect_exceptions(
    df,
    high_payment_threshold=500_000,
    opening_days_threshold=30
):
    """Identify claims records requiring additional review."""

    payment_columns = [
        "amountPaidOnBuildingClaim",
        "amountPaidOnContentsClaim",
        "amountPaidOnIncreasedCostOfComplianceClaim"
    ]

    rules = {
        "Missing Payment Data": (
            ~df["paymentDataAvailable"],
            "Medium"
        ),

        "Invalid Opening Chronology": (
            df["daysToOpen"] < 0,
            "High"
        ),

        "Invalid Payment Chronology": (
            df["daysToRecentPayment"] < 0,
            "High"
        ),

        "Negative Payment Component": (
            df[payment_columns].lt(0).any(axis=1),
            "Medium"
        ),

        "High-Value Payment": (
            df["totalPayment"] >= high_payment_threshold,
            "Medium"
        ),

        "Building Payment Exceeds Coverage": (
            df["amountPaidOnBuildingClaim"]
            > df["totalBuildingInsuranceCoverage"],
            "High"
        ),

        "Contents Payment Exceeds Coverage": (
            df["amountPaidOnContentsClaim"]
            > df["totalContentsInsuranceCoverage"],
            "High"
        ),

        "Extended Opening Interval": (
            df["daysToOpen"] > opening_days_threshold,
            "Medium"
        )
    }

    review_columns = [
        "id",
        "state",
        "countyCode",
        "yearOfLoss",
        "totalPayment",
        "totalCoverage",
        "daysToOpen",
        "daysToRecentPayment"
    ]

    exception_frames = []

    for exception_type, (condition, priority) in rules.items():

        flagged = df.loc[
            condition.fillna(False),
            review_columns
        ].copy()

        flagged["exceptionType"] = exception_type
        flagged["reviewPriority"] = priority

        exception_frames.append(flagged)

    exceptions = pd.concat(
        exception_frames,
        ignore_index=True
    )

    return exceptions


def summarize_exceptions(exceptions):
    """Summarize exception counts by type and priority."""

    return (
        exceptions.groupby(
            ["exceptionType", "reviewPriority"]
        )
        .size()
        .reset_index(name="exception_count")
        .sort_values(
            "exception_count",
            ascending=False
        )
        .reset_index(drop=True)
    )


def calculate_exception_kpis(df, exceptions):
    """Calculate operational exception metrics."""

    flagged_claims = exceptions["id"].nunique()

    high_priority_claims = exceptions.loc[
        exceptions["reviewPriority"] == "High",
        "id"
    ].nunique()

    exception_rate = (
        flagged_claims / len(df) * 100
        if len(df) > 0
        else 0
    )

    return {
        "total_exceptions": len(exceptions),
        "flagged_claims": flagged_claims,
        "high_priority_claims": high_priority_claims,
        "exception_rate": exception_rate
    }

if __name__ == "__main__":

    from pathlib import Path
    from data_cleaning import clean_claims

    project_root = Path(__file__).resolve().parent.parent

    data_path = (
        project_root
        / "data/processed/florida_claims.csv"
    )

    print("Loading claims data...")

    df = pd.read_csv(data_path, dtype="string")
    df = clean_claims(df)

    print("Running exception monitoring...")

    exceptions = detect_exceptions(df)

    summary = summarize_exceptions(exceptions)

    kpis = calculate_exception_kpis(df, exceptions)

    print("\n--- EXCEPTION OVERVIEW ---")

    for metric, value in kpis.items():
        print(f"{metric}: {value:,.2f}")

    print("\n--- EXCEPTION SUMMARY ---")

    print(summary.to_string(index=False))

    print("\n--- SAMPLE FLAGGED RECORDS ---")

    print(exceptions.head(10).to_string(index=False))

    print("\nException monitoring complete!")
