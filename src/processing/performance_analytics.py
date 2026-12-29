
import polars as pl

from src.processing.productivity_insights import (
    generate_productivity_insights,
    compare_developer_productivity,
    detect_unusual_activity,
)

from src.processing.productivity_metrics import (
    calculate_total_coding_time,
    calculate_average_activity_duration,
    count_coding_activities,
    count_debugging_activities,
    generate_productivity_summary,
)


def _prepare_performance_data(df: pl.DataFrame) -> pl.DataFrame:
    """
    Standardize activity data for combined performance analytics.

    Supports:
    - activity_type or event_type
    - duration or duration_seconds
    """

    activity_column = (
        "activity_type" if "activity_type" in df.columns
        else "event_type" if "event_type" in df.columns
        else None
    )

    duration_column = (
        "duration_seconds" if "duration_seconds" in df.columns
        else "duration" if "duration" in df.columns
        else None
    )

    required_columns = ["developer_id"]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if activity_column is None:
        missing_columns.append("activity_type or event_type")

    if duration_column is None:
        missing_columns.append("duration or duration_seconds")

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    return (
        df.select([
            pl.col("developer_id")
            .cast(pl.String, strict=False)
            .str.strip_chars()
            .alias("developer_id"),

            pl.col(activity_column)
            .cast(pl.String, strict=False)
            .str.to_lowercase()
            .str.strip_chars()
            .alias("activity_type"),

            pl.col(duration_column)
            .cast(pl.Float64, strict=False)
            .alias("duration_seconds"),
        ])
        .filter(
            pl.col("developer_id").is_not_null()
            & (pl.col("developer_id") != "")
            & pl.col("activity_type").is_not_null()
            & (pl.col("activity_type") != "")
            & pl.col("duration_seconds").is_not_null()
            & (pl.col("duration_seconds") >= 0)
        )
    )


def generate_performance_analytics(
    df: pl.DataFrame,
    unusual_activity_threshold: float = 8 * 3600,
) -> dict:
    """
    Generate combined developer performance analytics.

    Includes productivity insights, developer comparison,
    unusual activity detection, and productivity metrics.
    """

    if unusual_activity_threshold < 0:
        raise ValueError(
            "Unusual activity threshold cannot be negative."
        )

    clean_df = _prepare_performance_data(df)

    metrics_df = clean_df.rename({
        "duration_seconds": "duration"
    })

    return {
        "total_records": clean_df.height,

        "total_coding_time": calculate_total_coding_time(
            metrics_df
        ),

        "average_activity_duration": (
            calculate_average_activity_duration(metrics_df)
        ),

        "coding_activity_count": count_coding_activities(
            metrics_df
        ),

        "debugging_activity_count": count_debugging_activities(
            metrics_df
        ),

        "productivity_summary": generate_productivity_summary(
            metrics_df
        ),

        "productivity_insights": generate_productivity_insights(
            clean_df
        ),

        "developer_comparison": compare_developer_productivity(
            clean_df
        ),

        "unusual_activity": detect_unusual_activity(
            clean_df,
            threshold_seconds=unusual_activity_threshold,
        ),
    }
