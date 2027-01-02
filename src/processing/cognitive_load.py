
import polars as pl


def generate_cognitive_load_report(
    df: pl.DataFrame,
    high_load_threshold: float = 70.0
) -> dict:
    """
    Generate rule-based developer workload analytics.

    Workload score is based on activity switching frequency.
    It is an estimate, not a direct measurement of mental workload.
    """

    required_columns = [
        "developer_id",
        "event_type",
        "event_timestamp"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if not 0 <= high_load_threshold <= 100:
        raise ValueError(
            "High load threshold must be between 0 and 100"
        )

    # Convert all timestamps into a consistent format.
    # Remove timezone suffix before parsing so both
    # timezone-aware and timezone-naive strings work.
    timestamp_string = (
        pl.col("event_timestamp")
        .cast(pl.String)
        .str.replace(r"Z$", "")
        .str.replace(r"[+-]\d{2}:\d{2}$", "")
    )

    valid_df = (
        df.with_columns([
            pl.col("developer_id")
            .cast(pl.String)
            .str.strip_chars(),

            pl.col("event_type")
            .cast(pl.String)
            .str.strip_chars()
            .str.to_lowercase(),

            timestamp_string
            .str.to_datetime(strict=False)
            .alias("event_timestamp")
        ])
        .filter(
            pl.col("developer_id").is_not_null()
            & (pl.col("developer_id") != "")
            & pl.col("event_type").is_not_null()
            & (pl.col("event_type") != "")
            & pl.col("event_timestamp").is_not_null()
        )
        .sort(["developer_id", "event_timestamp"])
    )

    developer_report = []
    total_switches = 0

    for developer_id in valid_df["developer_id"].unique(
        maintain_order=True
    ).to_list():

        developer_df = valid_df.filter(
            pl.col("developer_id") == developer_id
        )

        activities = developer_df["event_type"].to_list()

        context_switches = sum(
            1 for previous, current in zip(
                activities, activities[1:]
            )
            if previous != current
        )

        activity_count = len(activities)
        possible_switches = max(activity_count - 1, 0)

        switching_frequency = (
            context_switches / possible_switches * 100
            if possible_switches > 0 else 0.0
        )

        workload_score = round(switching_frequency, 2)

        high_load = workload_score >= high_load_threshold

        total_switches += context_switches

        developer_report.append({
            "developer_id": developer_id,
            "activity_count": activity_count,
            "context_switches": context_switches,
            "switching_frequency": round(
                switching_frequency, 2
            ),
            "workload_score": workload_score,
            "high_load": high_load
        })

    return {
        "total_records": df.height,
        "valid_records": valid_df.height,
        "invalid_records": df.height - valid_df.height,
        "total_context_switches": total_switches,
        "high_load_threshold": high_load_threshold,
        "high_load_developers": [
            item for item in developer_report
            if item["high_load"]
        ],
        "developer_report": developer_report
    }
