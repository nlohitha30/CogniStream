
import polars as pl


def generate_duration_report(
    df: pl.DataFrame,
    long_activity_threshold: float = 3600
) -> dict:
    """
    Generate developer activity duration analytics.

    Duration is measured in seconds.
    """

    required_columns = ["developer_id", "duration_seconds"]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if long_activity_threshold < 0:
        raise ValueError("Threshold cannot be negative")

    valid_df = df.with_columns(
        pl.col("duration_seconds").cast(
            pl.Float64, strict=False
        )
    ).filter(
        pl.col("developer_id").is_not_null()
        & (pl.col("developer_id").cast(pl.String).str.strip_chars() != "")
        & pl.col("duration_seconds").is_not_null()
        & pl.col("duration_seconds").is_finite()
        & (pl.col("duration_seconds") >= 0)
    )

    report = (
        valid_df.group_by("developer_id")
        .agg([
            pl.col("duration_seconds").sum().alias("total_duration"),
            pl.col("duration_seconds").mean().alias("average_duration"),
            pl.col("duration_seconds").min().alias("minimum_duration"),
            pl.col("duration_seconds").max().alias("maximum_duration"),
        ])
        .sort("developer_id")
    )

    long_activities = valid_df.filter(
        pl.col("duration_seconds") > long_activity_threshold
    )

    return {
        "total_records": df.height,
        "valid_records": valid_df.height,
        "invalid_records": df.height - valid_df.height,
        "developer_report": report.to_dicts(),
        "long_activity_count": long_activities.height,
        "long_activities": long_activities.to_dicts(),
        "long_activity_threshold": long_activity_threshold,
    }
