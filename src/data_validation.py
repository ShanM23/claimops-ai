import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_ROOT / "data/processed/florida_claims.csv"


def validate_data(file_path):
    """Inspect claims data for quality and consistency."""

    df = pd.read_csv(file_path, dtype="string")

    print("\n--- DATASET OVERVIEW ---")
    print("Total records:", len(df))
    print("Total columns:", len(df.columns))

    print("\n--- GEOGRAPHIC VALIDATION ---")
    print(df["state"].value_counts(dropna=False))

    print("\n--- GEOGRAPHIC FIELD AVAILABILITY ---")

    geographic_columns = [
    "reportedCity",
    "reportedZipCode",
    "countyCode",
    "ratedFloodZone"
    ]

    for column in geographic_columns:

        print("\nField:", column)

        print("Unique values:",
          df[column].nunique())

        print("Top 10 values:")

        print(
            df[column]
            .value_counts(dropna=False)
            .head(10)
        )

    print("\n--- CLAIMS BY YEAR ---")
    print(df["yearOfLoss"].value_counts(dropna=False).sort_index())

    print("\n--- DUPLICATE RECORDS ---")
    print("Exact duplicate rows:", df.duplicated().sum())
    print("Duplicate nonmissing IDs:",
          df["id"].dropna().duplicated().sum())
    print("Missing IDs:", df["id"].isna().sum())

    print("\n--- MISSING VALUES ---")

    missing = pd.DataFrame({
        "Missing Count": df.isna().sum(),
        "Missing Percentage": (df.isna().mean() * 100).round(2)
    })

    print(missing.sort_values(
        "Missing Percentage",
        ascending=False
    ).to_string())

    print("\n--- PAYMENT FIELD VALIDATION ---")

    payment_columns = [
        "amountPaidOnBuildingClaim",
        "amountPaidOnContentsClaim",
        "amountPaidOnIncreasedCostOfComplianceClaim"
    ]

    for column in payment_columns:

        numeric_values = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        print("\nField:", column)
        print("Missing values:", df[column].isna().sum())
        print("Invalid numeric values:",
              (df[column].notna() & numeric_values.isna()).sum())
        print("Negative values:", (numeric_values < 0).sum())
        print("Zero values:", (numeric_values == 0).sum())
        print("Minimum:", numeric_values.min())
        print("Maximum:", numeric_values.max())
        print("Mean:", round(numeric_values.mean(), 2))


if __name__ == "__main__":
    validate_data(DATA_FILE)