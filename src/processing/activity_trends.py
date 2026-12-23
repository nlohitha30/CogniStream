import polars as pl


def _validate_columns(df: pl.DataFrame) -> None:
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


def _prepare_activity_data(df: pl.DataFrame) -> pl.DataFrame:
    _validate_columns(df)

    return df.with_columns(
        pl.col("event_timestamp")
        .cast(pl.String)
        .str.to_datetime(strict=False)
        .alias("event_timestamp")
    ).filter(
        pl.col("event_timestamp").is_not_null()
        & pl.col("developer_id").is_not_null()
        & (pl.col("developer_id").cast(pl.String).str.strip_chars() != "")
        & pl.col("event_type").is_not_null()
    )


def generate_daily_activity_trends(
    df: pl.DataFrame
) -> pl.DataFrame:
    """Calculate daily activity counts for each developer."""

    prepared_df = _prepare_activity_data(df)

    return (
        prepared_df
        .with_columns(
            pl.col("event_timestamp")
            .dt.date()
            .alias("activity_date")
        )
        .group_by(["developer_id", "activity_date"])
        .agg(
            pl.len().alias("activity_count")
        )
        .sort(["developer_id", "activity_date"])
    )


def identify_most_active_day(
    df: pl.DataFrame
) -> pl.DataFrame:
    """Identify the day with the highest total activity."""

    daily_trends = generate_daily_activity_trends(df)

    return (
        daily_trends
        .group_by("activity_date")
        .agg(
            pl.col("activity_count")
            .sum()
            .alias("total_activities")
        )
        .sort(
            ["total_activities", "activity_date"],
            descending=[True, False]
        )
        .head(1)
    )


def generate_activity_type_trends(
    df: pl.DataFrame
) -> pl.DataFrame:
    """Compare coding, debugging and other activities."""

    prepared_df = _prepare_activity_data(df)

    return (
        prepared_df
        .group_by(["developer_id", "event_type"])
        .agg(
            pl.len().alias("activity_count")
        )
        .sort(["developer_id", "event_type"])
    )


def generate_activity_trend_report(
    df: pl.DataFrame
) -> dict:
    """Generate a complete developer activity trend report."""

    daily_trends = generate_daily_activity_trends(df)

    most_active_day = identify_most_active_day(df)

    activity_type_trends = generate_activity_type_trends(df)

    return {
        "daily_trends": daily_trends,
        "most_active_day": most_active_day,
        "activity_type_trends": activity_type_trends,
        "total_records": df.height
    }