import pandas as pd
from pathlib import Path

# Project file paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_FILE = PROJECT_ROOT / "data/raw/NfipClaimsV3 (1).csv"
OUTPUT_FILE = PROJECT_ROOT / "data/processed/florida_claims.csv"

# Select relevant insurance claims fields
SELECTED_COLUMNS = [
    "id",
    "state",
    "reportedCity",
    "countyCode",
    "reportedZipCode",
    "dateOfLoss",
    "yearOfLoss",
    "openDate",
    "mostRecentPaymentDate",
    "amountPaidOnBuildingClaim",
    "amountPaidOnContentsClaim",
    "amountPaidOnIncreasedCostOfComplianceClaim",
    "buildingDamageAmount",
    "contentsDamageAmount",
    "totalBuildingInsuranceCoverage",
    "totalContentsInsuranceCoverage",
    "ratedFloodZone",
    "occupancyType",
    "causeOfDamage",
    "nonPaymentReasonBuilding",
    "nonPaymentReasonContents",
    "primaryResidenceIndicator",
    "asOfDate"
]


def extract_claims(
    input_file,
    output_file,
    state="FL",
    start_year=2020,
    end_year=2025,
    chunk_size=100000
):
    """Extract insurance claims by state and reporting period."""

    total_processed = 0
    total_retained = 0

    output_file.parent.mkdir(parents=True, exist_ok=True)

    print("Starting data extraction...")
    print("Source:", input_file.name)
    print("State:", state)
    print("Years:", start_year, "-", end_year)

    # Open a new output file
    with output_file.open("w", encoding="utf-8", newline="") as output:

        # Write column headers
        pd.DataFrame(columns=SELECTED_COLUMNS).to_csv(
            output,
            index=False
        )

        # Process the dataset in manageable chunks
        for chunk in pd.read_csv(
            input_file,
            usecols=SELECTED_COLUMNS,
            chunksize=chunk_size,
            dtype="string"
        ):

            total_processed += len(chunk)

            years = pd.to_numeric(
                chunk["yearOfLoss"],
                errors="coerce"
            )

            # Filter by state and year
            filtered = chunk.loc[
                (chunk["state"] == state) &
                (years.between(start_year, end_year))
            ]

            # Save matching records
            filtered[SELECTED_COLUMNS].to_csv(
                output,
                header=False,
                index=False
            )

            total_retained += len(filtered)

            print(
                "Processed:", total_processed,
                "| Retained:", total_retained
            )

    print("\nExtraction complete!")
    print("Total records processed:", total_processed)
    print("Total records retained:", total_retained)
    print("Output file:", output_file)


if __name__ == "__main__":
    extract_claims(RAW_FILE, OUTPUT_FILE)