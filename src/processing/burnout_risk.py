
import polars as pl
import math


def generate_burnout_risk_report(
    df: pl.DataFrame,
    high_activity_threshold: int = 5,
    high_switching_threshold: int = 10,
    long_session_threshold: int = 3600
) -> dict:
    """
    Generate developer-wise burnout risk analytics.

    Risk is estimated using activity frequency,
    context switching, and long activity sessions.
    """

    required_columns = [
        "developer_id",
        "duration_seconds",
        "event_type",
        "event_timestamp"
    ]

    if not isinstance(df, pl.DataFrame):
        raise ValueError("Input must be a Polars DataFrame.")

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    thresholds = {
        "high_activity_threshold": high_activity_threshold,
        "high_switching_threshold": high_switching_threshold,
        "long_session_threshold": long_session_threshold
    }

    for name, value in thresholds.items():
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            or value <= 0
        ):
            raise ValueError(f"{name} must be a positive finite number.")

    if high_switching_threshold > 100:
        raise ValueError(
            "high_switching_threshold cannot exceed 100."
        )

    if df.is_empty():
        return {
            "total_records": 0,
            "valid_records": 0,
            "invalid_records": 0,
            "developer_report": []
        }

    cleaned_df = df.with_columns([
        pl.col("duration_seconds")
        .cast(pl.Float64, strict=False)
        .alias("duration_seconds"),

        pl.col("event_timestamp")
        .cast(pl.String)
        .str.to_datetime(strict=False)
        .alias("event_timestamp")
    ])

    cleaned_df = cleaned_df.filter(
        pl.col("developer_id").is_not_null()
        & pl.col("duration_seconds").is_not_null()
        & pl.col("duration_seconds").is_finite()
        & (pl.col("duration_seconds") >= 0)
        & pl.col("event_type").is_not_null()
        & pl.col("event_timestamp").is_not_null()
    )

    developer_report = []

    for developer in cleaned_df["developer_id"].unique().sort().to_list():

        dev_df = cleaned_df.filter(
            pl.col("developer_id") == developer
        )

        total_activities = dev_df.height

        long_sessions = dev_df.filter(
            pl.col("duration_seconds") >= long_session_threshold
        ).height

        total_duration = dev_df["duration_seconds"].sum() or 0

        unique_activity_types = (
            dev_df["event_type"].n_unique()
        )

        # Count changes between consecutive activity types.
        sorted_df = dev_df.sort("event_timestamp")

        activity_types = sorted_df["event_type"].to_list()

        context_switches = sum(
            1 for i in range(1, len(activity_types))
            if activity_types[i] != activity_types[i - 1]
        )

        switching_percentage = (
            context_switches / (total_activities - 1) * 100
            if total_activities > 1 else 0
        )

        risk_score = 0

        if total_activities >= high_activity_threshold:
            risk_score += 1

        if switching_percentage >= high_switching_threshold:
            risk_score += 1

        if long_sessions >= 2:
            risk_score += 1

        if risk_score >= 2:
            risk_level = "High"
        elif risk_score == 1:
            risk_level = "Medium"
        else:
            risk_level = "Low"

        developer_report.append({
            "developer_id": developer,
            "total_activities": total_activities,
            "total_duration_seconds": total_duration,
            "long_sessions": long_sessions,
            "context_switches": context_switches,
            "switching_percentage": round(
                switching_percentage, 2
            ),
            "unique_activity_types": unique_activity_types,
            "risk_score": risk_score,
            "risk_level": risk_level
        })

    return {
        "total_records": df.height,
        "valid_records": cleaned_df.height,
        "invalid_records": df.height - cleaned_df.height,
        "developer_report": developer_report
    }
