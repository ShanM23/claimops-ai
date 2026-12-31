
# ClaimOps AI

### Intelligent Claims Operations & Monitoring

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analytics-150458)
![Streamlit](https://img.shields.io/badge/Streamlit-Application-FF4B4B)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75)
![Ollama](https://img.shields.io/badge/Ollama-Local%20AI-black)
![Status](https://img.shields.io/badge/Status-Functional%20Prototype-green)

## Project Overview

ClaimOps AI is an interactive, AI-assisted decision-support application designed to streamline insurance claims analytics, operational exception monitoring, and reporting.

The application transforms historical claims data into actionable operational insights through automated data processing, interactive visualizations, configurable monitoring rules, prioritized review queues, and AI-assisted recommendations.

The project uses publicly available FEMA National Flood Insurance Program (NFIP) redacted claims data to demonstrate how analytics, automation, and artificial intelligence can support insurance operations.

## Product Demonstration

Watch a full walkthrough of ClaimOps AI, showcasing interactive claims analytics, geographic validation, automated exception monitoring, configurable thresholds, prioritized review queues, CSV reporting, and AI-assisted operational insights with a rule-based fallback mechanism.

[▶ Watch the ClaimOps AI Product Demonstration](https://www.loom.com/share/1f88ac4b611547eebfcc3cbe47ce39a7)

**Additional Functionality:** The application also supports uploading compatible claims datasets in CSV format, with built-in validation to verify that required data fields are available before processing. This feature enables the application to be reused with compatible datasets beyond the default FEMA NFIP demonstration dataset.

### Dataset at a Glance

| Metric | Value |
|---|---:|
| Claims records analyzed | 152,742 |
| Total recorded payments | $13.90 billion |
| Average recorded payment | $96,966 |
| Payment data completeness | 93.87% |
| Geographic scope | Florida |
| Analysis period | 2020–2025 |

Payment metrics reflect complete payment records within the selected dataset.

## Business Problem

Insurance operations teams must manage large volumes of claims data while maintaining data accuracy, identifying exceptions, monitoring operational trends, and prioritizing records requiring additional review.

Manual review and fragmented reporting processes can make it difficult to:

- Identify incomplete or inconsistent claims records.
- Monitor payment and claims activity across reporting periods.
- Detect records requiring additional operational review.
- Prioritize review workloads.
- Translate large datasets into actionable recommendations.
- Produce consistent operational reports for stakeholders.

## Proposed Solution

ClaimOps AI consolidates claims analytics, exception monitoring, reporting, and AI-assisted recommendations into a centralized decision-support application.

The application is designed to support operational teams by reducing reliance on repetitive manual analysis and providing a structured approach to identifying and prioritizing review opportunities.

These benefits represent intended use cases rather than measured production outcomes.

## Key Features

### Claims Analytics Dashboard

- Interactive state and year-of-loss filters.
- Claims volume and recorded payment metrics.
- Payment data completeness monitoring.
- Annual claims and payment trends.
- Claims timing interval analysis.
- Interactive data visualizations.

### Operational Exception Monitoring

- Automated, rule-based exception identification.
- Configurable high-value payment thresholds.
- Configurable extended opening interval thresholds.
- Exception classification and review prioritization.
- Unique flagged claims and exception rate calculations.
- Exception distribution visualizations.

### Exception Review Queue

- Filterable exception records.
- Review priority filtering.
- Claim-level operational details.
- Identification of claims triggering multiple exception rules.
- Downloadable CSV reports for further analysis.

### AI-Assisted Operational Insights

- Automatically generated executive summaries.
- AI-assisted selection of recommended review actions.
- Local language model integration using Ollama.
- Rule-based fallback when the AI service is unavailable.
- Transparent identification of the recommendation source.
- Human-in-the-loop decision support.

### Reusable Data Processing

- Support for compatible uploaded CSV datasets.
- Required-column validation.
- Data cleaning and transformation.
- Missing-data handling.
- User-friendly validation messages.
- Graceful handling of empty filter selections.

## Operational Workflow

1. Load the default demonstration dataset or upload a compatible claims CSV.
2. Validate and prepare the claims data.
3. Apply dashboard filters.
4. Calculate claims and payment metrics.
5. Evaluate records against operational monitoring rules.
6. Classify and prioritize identified exceptions.
7. Review and export exception records.
8. Generate operational summaries and recommended review actions.

## System Architecture

The application uses a modular Python architecture that separates data processing, analytics, exception monitoring, AI integration, reporting, and the user interface.

### Application Architecture

```mermaid
graph TD
    A["FEMA NFIP Claims Dataset"] --> C["Data Preparation"]
    B["Compatible CSV Upload"] --> C

    C --> D["Data Cleaning and Validation"]
    D --> E["Dashboard Filters"]

    E --> F["Claims Analytics"]
    E --> G["Operational Exception Monitoring"]

    F --> H["Interactive KPIs and Visualizations"]
    G --> I["Prioritized Exception Review Queue"]
    I --> J["Downloadable CSV Report"]

    F --> K["Operational Metrics and Statistics"]
    G --> K

    K --> L{"AI Service Available?"}

    L -->|Yes| M["Ollama - Llama 3.2 1B"]
    L -->|No| N["Rule-Based Fallback"]

    M --> O["Recommended Review Actions"]
    N --> O

    K --> P["Executive Summary"]
    P --> Q["Human Operational Review"]
    O --> Q
    J --> Q

    classDef source fill:#475569,color:#ffffff,stroke:#334155;
    classDef processing fill:#2563eb,color:#ffffff,stroke:#1d4ed8;
    classDef analytics fill:#0d9488,color:#ffffff,stroke:#0f766e;
    classDef monitoring fill:#d97706,color:#ffffff,stroke:#b45309;
    classDef aiLayer fill:#7c3aed,color:#ffffff,stroke:#6d28d9;
    classDef output fill:#166534,color:#ffffff,stroke:#14532d;

    class A,B source;
    class C,D,E processing;
    class F,H,K analytics;
    class G,I,J monitoring;
    class L,M,N aiLayer;
    class O,P,Q output;
```

The architecture separates deterministic data processing and analytical calculations from AI-assisted recommendation selection. This supports consistent operational metrics, application reliability, and human oversight.

### Repository Structure

```
claimops-ai/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── assets/
│   └── screenshots/
├── data/
│   ├── raw/
│   └── processed/
└── src/
    ├── __init__.py
    ├── data_processing.py
    ├── data_cleaning.py
    ├── data_validation.py
    ├── analytics.py
    ├── exception_monitoring.py
    ├── ai_insights.py
    └── reporting.py
```

## Application Screenshots

### Claims Overview

A consolidated view of claims volume, recorded payments, payment data completeness, and operational timing metrics.

![Claims Overview](assets/screenshots/claims_overview.png)

### Claims Trends

Interactive visualizations of annual claims volume and recorded payments across the selected reporting period.

![Claims Trends](assets/screenshots/claims_trends.png)

### Operational Exception Monitoring

Configurable monitoring thresholds and automated exception identification support operational risk monitoring and review prioritization.

![Operational Exception Monitoring](assets/screenshots/exception_monitoring.png)

### Exception Distribution

Visual breakdown of detected exceptions by category and assigned review priority.

![Exception Distribution](assets/screenshots/exception_distribution.png)

### Exception Review Queue

An interactive, filterable review queue with prioritized exception records and downloadable CSV reporting.

![Exception Review Queue](assets/screenshots/exception_review_queue.png)

### AI-Assisted Operational Insights

Python-calculated operational metrics combined with local AI-assisted review recommendations through Ollama, with a rule-based fallback when the AI service is unavailable.

![AI-Assisted Operational Insights](assets/screenshots/ai_operational_insights.png)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and automation |
| Pandas | Data processing and analytical calculations |
| NumPy | Numerical operations |
| Streamlit | Interactive application interface |
| Plotly | Interactive data visualizations |
| Requests | Communication with the local AI service |
| Ollama | Local language model inference |
| Llama 3.2 1B | AI-assisted recommendation selection |
| Git and GitHub | Version control and project management |

## Data Source and Methodology

The project uses publicly available redacted claims data from the Federal Emergency Management Agency (FEMA) National Flood Insurance Program.

Source: [OpenFEMA NFIP Redacted Claims V3](https://www.fema.gov/openfema-data-page/fima-nfip-redacted-claims-v3)

The demonstration dataset focuses on Florida claims records with years of loss between 2020 and 2025.

Data preparation includes:

- Geographic and reporting-period filtering.
- Selection of relevant claims attributes.
- Date and numerical data transformations.
- Missing-value handling.
- Calculation of derived operational metrics.
- Dataset compatibility validation.

Payment metrics are calculated using complete payment records. Timing metrics exclude negative intervals and do not represent claim settlement times.

## Operational Exception Rules

The monitoring framework identifies records that may require additional operational review.

Examples include:

- High-value recorded payments.
- Extended loss-to-opening intervals.
- Missing payment data.
- Negative payment components.
- Building payments exceeding recorded building coverage.
- Contents payments exceeding recorded contents coverage.

Monitoring thresholds are configurable demonstration parameters and do not represent official insurer standards.

A single claim may trigger multiple exception rules. Unique flagged claims are therefore tracked separately from total exception records.

Exception flags indicate review opportunities and do not establish fraud, improper payments, or policy violations.

## AI Integration and Safeguards

ClaimOps AI uses a hybrid approach that combines deterministic Python calculations with local language model assistance.

Python is responsible for calculating claims metrics, evaluating monitoring rules, and generating the underlying operational statistics.

The local Llama 3.2 model assists with selecting relevant review recommendations based on the calculated operational information.

This design separates numerical calculations from language model assistance to reduce the risk of inaccurate AI-generated statistics.

### Reliability and Responsible AI

- Operational metrics are calculated programmatically.
- AI assistance does not determine claims eligibility.
- Recommendations require human review.
- The recommendation source is displayed to the user.
- A rule-based fallback maintains functionality when Ollama is unavailable.
- The application does not require a paid external AI API.

## Testing and Validation

Manual functional testing was performed to evaluate application behavior across multiple scenarios.

| Test Scenario | Result |
|---|---|
| Default dataset loading | Passed |
| Dashboard filter updates | Passed |
| Empty filter selection handling | Passed |
| Configurable monitoring thresholds | Passed |
| Exception review queue filtering | Passed |
| CSV report generation | Passed |
| CSV report record-count verification | Passed |
| Compatible CSV upload | Passed |
| Invalid CSV rejection | Passed |
| Recovery after invalid file removal | Passed |
| AI-assisted recommendation generation | Passed |
| Rule-based fallback when Ollama is unavailable | Passed |
| AI service recovery | Passed |
| Python compilation check | Passed |
| Dependency compatibility check | Passed |

Testing reflects manual functional validation of the prototype rather than comprehensive production or automated test coverage.

## Installation and Usage

### Prerequisites

- Python 3.12
- Git
- Ollama (optional for AI-assisted recommendations)
- A compatible claims dataset

### Clone the Repository

```bash
git clone https://github.com/ShanM23/claimops-ai.git
cd claimops-ai
```

### Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Optional: Configure Local AI

Install Ollama from https://ollama.com.

Download the language model:

```bash
ollama pull llama3.2:1b
```

Ensure the Ollama service is running before generating AI-assisted recommendations.

The application can generate rule-based recommendations without Ollama.
### Prepare the Demonstration Dataset

The raw and processed datasets are excluded from version
control due to their file sizes.

1. Visit the [OpenFEMA NFIP Redacted Claims V3 dataset](https://www.fema.gov/openfema-data-page/fima-nfip-redacted-claims-v3).
2. Download the complete CSV dataset.
3. Create a `data/raw/` directory in the project root.
4. Place the downloaded CSV in that directory and rename
   it to `NfipClaimsV3 (1).csv`.

The expected raw dataset location is:

```text
data/raw/NfipClaimsV3 (1).csv
```

From the project root, run the data extraction script:

```bash
python src/data_processing.py
```

The extraction script:

- Processes the source dataset in chunks of 100,000 records.
- Selects 23 relevant insurance claims attributes.
- Filters Florida claims records from 2020 through 2025.
- Automatically creates the processed data directory.
- Displays extraction progress and final record counts.

The resulting demonstration dataset is saved to:

```text
data/processed/florida_claims.csv
```

The original dataset is not modified during extraction.

Record counts and calculated metrics may vary as FEMA
updates the source dataset.
### Launch the Application

After preparing the required dataset:

```bash
streamlit run app.py
```

The application will open in your web browser.

## Project Limitations

- The demonstration dataset contains historical NFIP flood claims rather than proprietary homeowners insurance claims.
- Dataset completeness and accuracy depend on the underlying public data source.
- Monitoring thresholds are illustrative and require business-specific validation before production use.
- Exception flags do not establish fraud, policy violations, or claims eligibility.
- Historical timing intervals do not necessarily represent processing delays or settlement durations.
- AI recommendations require human oversight.
- The application is a functional prototype and has not been validated in a production insurance environment.
- Operational efficiency improvements have not been measured in a live business setting.

## Future Enhancements

Potential future development opportunities include:

- Automated unit and integration testing.
- SQL-based claims data storage and retrieval.
- Scheduled data ingestion and reporting.
- Historical exception trend monitoring.
- Review assignment and resolution tracking.
- Role-based access controls.
- Operational audit logging.
- Integration with enterprise claims management systems.

## About the Author

**Shankeria Mathews**

Operations professional and Data Science student with experience across financial services, operational analytics, process improvement, project management, and risk-sensitive business workflows.

ClaimOps AI was developed as an independent portfolio project to demonstrate the practical application of data analytics, automation, and artificial intelligence to operational challenges within the insurance industry.

The project reflects an interest in building scalable, data-driven solutions that connect technical capabilities with business needs.

---

*ClaimOps AI is an independent demonstration project using publicly available FEMA NFIP redacted claims data. It is not affiliated with FEMA or Kin Insurance.*
