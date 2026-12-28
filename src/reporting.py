
def generate_exception_report(exceptions):
    """Prepare exception records for CSV export."""

    report = exceptions.rename(columns={
        "id": "Claim ID",
        "state": "State",
        "countyCode": "County Code",
        "yearOfLoss": "Year of Loss",
        "totalPayment": "Total Recorded Payment",
        "totalCoverage": "Total Coverage",
        "daysToOpen": "Days to Opening",
        "daysToRecentPayment": "Days to Recent Payment",
        "exceptionType": "Exception Type",
        "reviewPriority": "Review Priority"
    })

    return report.to_csv(index=False).encode("utf-8")
