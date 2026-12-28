
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data/processed/florida_claims.csv"
OUTPUT_FILE = PROJECT_ROOT / "data/processed/cleaned_claims.csv"

PAYMENT_COLUMNS = [
    "amountPaidOnBuildingClaim",
    "amountPaidOnContentsClaim",
    "amountPaidOnIncreasedCostOfComplianceClaim"
]

DAMAGE_COLUMNS = [
    "buildingDamageAmount",
    "contentsDamageAmount"
]

COVERAGE_COLUMNS = [
    "totalBuildingInsuranceCoverage",
    "totalContentsInsuranceCoverage"
]

DATE_COLUMNS = [
    "dateOfLoss",
    "openDate",
    "mostRecentPaymentDate",
    "asOfDate"
]


def clean_claims(df):
    """Clean claims data and create operational features."""

    df = df.copy()

    # Convert financial fields to numeric values
    financial_columns = (
        PAYMENT_COLUMNS +
        DAMAGE_COLUMNS +
        COVERAGE_COLUMNS
    )

    for column in financial_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Convert year of loss to numeric
    df["yearOfLoss"] = pd.to_numeric(
        df["yearOfLoss"],
        errors="coerce"
    ).astype("Int64")

    # Convert date fields
    for column in DATE_COLUMNS:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce",
            utc=True
        )

    # Handle missing geographic categories
    geographic_columns = [
        "reportedCity",
        "countyCode",
        "ratedFloodZone"
    ]

    for column in geographic_columns:
        df[column] = df[column].fillna("Unknown")

    # Calculate combined financial amounts
    df["totalPayment"] = df[PAYMENT_COLUMNS].sum(
        axis=1,
        min_count=len(PAYMENT_COLUMNS)
    )

    df["totalDamage"] = df[DAMAGE_COLUMNS].sum(
        axis=1,
        min_count=len(DAMAGE_COLUMNS)
    )

    df["totalCoverage"] = df[COVERAGE_COLUMNS].sum(
        axis=1,
        min_count=len(COVERAGE_COLUMNS)
    )

    # Calculate operational timing metrics
    df["daysToOpen"] = (
        df["openDate"] - df["dateOfLoss"]
    ).dt.days

    df["daysToRecentPayment"] = (
        df["mostRecentPaymentDate"] - df["openDate"]
    ).dt.days

    # Identify complete payment information
    df["paymentDataAvailable"] = (
        df[PAYMENT_COLUMNS].notna().all(axis=1)
    )

    return df


if __name__ == "__main__":

    print("Loading extracted claims...")

    df = pd.read_csv(INPUT_FILE, dtype="string")

    print("Records before cleaning:", len(df))

    cleaned_df = clean_claims(df)

    print("\n--- CLEANING RESULTS ---")
    print("Records after cleaning:", len(cleaned_df))
    print("Total columns:", len(cleaned_df.columns))

    print("\n--- PAYMENT DATA AVAILABILITY ---")
    print(cleaned_df["paymentDataAvailable"].value_counts())

    print("\n--- FINANCIAL METRICS ---")
    print("Total recorded payments:",
          round(cleaned_df["totalPayment"].sum(min_count=1), 2))
    print("Average recorded payment:",
          round(cleaned_df["totalPayment"].mean(), 2))
    print("Median recorded payment:",
          round(cleaned_df["totalPayment"].median(), 2))

    print("\n--- OPERATIONAL TIMING ---")
    print("Days from loss to opening:")
    print(cleaned_df["daysToOpen"].describe())

    print("\nDays from opening to most recent payment:")
    print(cleaned_df["daysToRecentPayment"].describe())

    print("\n--- TIMING EXCEPTIONS ---")
    print("Negative days to open:",
          (cleaned_df["daysToOpen"] < 0).sum())

    print("Negative days to recent payment:",
          (cleaned_df["daysToRecentPayment"] < 0).sum())

    cleaned_df.to_csv(OUTPUT_FILE, index=False)

    print("\nCleaning complete!")
    print("Output file:", OUTPUT_FILE)
