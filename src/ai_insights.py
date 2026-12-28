import json
import requests


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:1b"


REVIEW_ACTIONS = {
    "high_priority": (
        "Prioritize high-priority claims for human review."
    ),
    "multiple_flags": (
        "Review claims that trigger multiple exception rules."
    ),
    "data_quality": (
        "Verify incomplete or inconsistent claims data."
    ),
    "extended_opening": (
        "Review claims with extended opening intervals."
    ),
    "high_value": (
        "Review high-value payment records against "
        "supporting documentation."
    )
}


def build_operational_summary(metrics):
    """Generate a factual summary using verified metrics."""

    total = metrics["total_claims"]
    flagged = metrics["flagged_claims"]
    exceptions = metrics["total_exceptions"]
    high_priority = metrics["high_priority_claims"]

    exception_rate = (
        flagged / total * 100 if total > 0 else 0
    )

    return (
        f"The selected dataset contains {total:,} claims "
        f"records. Of these, {flagged:,} unique claims "
        f"were flagged for additional operational review, "
        f"representing {exception_rate:.2f}% of records. "
        f"A total of {exceptions:,} exception records "
        f"were identified, with {high_priority:,} claims "
        f"classified as high priority. A single claim "
        f"may trigger multiple exception rules."
    )


def get_fallback_actions(metrics, exception_counts):
    """Select applicable review actions without AI."""

    actions = []

    if metrics["high_priority_claims"] > 0:
        actions.append("high_priority")

    if (
        metrics["total_exceptions"]
        > metrics["flagged_claims"]
    ):
        actions.append("multiple_flags")

    data_quality_types = [
        "Missing Payment Data",
        "Negative Payment Component",
        "Invalid Opening Chronology",
        "Invalid Payment Chronology"
    ]

    if any(
        exception_counts.get(name, 0) > 0
        for name in data_quality_types
    ):
        actions.append("data_quality")

    if exception_counts.get(
        "Extended Opening Interval", 0
    ) > 0:
        actions.append("extended_opening")

    if exception_counts.get(
        "High-Value Payment", 0
    ) > 0:
        actions.append("high_value")

    return actions


def build_ai_prompt(metrics, exception_counts, allowed):
    """Build a constrained prompt for the local model."""

    available_actions = {
        key: REVIEW_ACTIONS[key]
        for key in allowed
    }

    return f"""
You are an operational review assistant.

Verified claims metrics:
{json.dumps(metrics, indent=2)}

Exception counts:
{json.dumps(exception_counts, indent=2)}

Available review actions:
{json.dumps(available_actions, indent=2)}

Select and rank up to three applicable review actions
based on the supplied metrics.

Place high_priority first when it is available.

Return only a JSON object containing action identifiers.

Example response:
{{"actions": ["high_priority", "data_quality"]}}

Use only identifiers from the available review actions.
Do not provide explanations, statistics or additional text.
"""


def generate_ai_insights(metrics, exception_counts):
    """Generate validated AI-assisted review priorities."""

    summary = build_operational_summary(metrics)

    allowed = get_fallback_actions(
        metrics, exception_counts
    )

    fallback = {
        "summary": summary,
        "actions": [
            REVIEW_ACTIONS[key] for key in allowed[:3]
        ],
        "source": "Rule-based fallback"
    }

    if not allowed:
        fallback["source"] = "Rule-based summary"
        return fallback

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL_NAME,
                "prompt": build_ai_prompt(
                    metrics,
                    exception_counts,
                    allowed
                ),
                "stream": False,
                "format": "json",
                "options": {
                    "temperature": 0,
                    "num_predict": 150,
                    "num_ctx": 2048
                }
            },
            timeout=60
        )

        response.raise_for_status()

        result = json.loads(
            response.json()["response"]
        )

        if not isinstance(result, dict):
            return fallback

        selected = result.get("actions", [])

        if not isinstance(selected, list):
            return fallback

        if not 1 <= len(selected) <= 3:
            return fallback

        if not all(
            isinstance(key, str) and key in allowed
            for key in selected
        ):
            return fallback

        if len(selected) != len(set(selected)):
            return fallback

        if (
            "high_priority" in allowed
            and selected[0] != "high_priority"
        ):
            return fallback

        return {
            "summary": summary,
            "actions": [
                REVIEW_ACTIONS[key] for key in selected
            ],
            "source": "AI-assisted (Ollama)"
        }

    except (
        requests.RequestException,
        ValueError,
        KeyError,
        TypeError
    ):
        return fallback