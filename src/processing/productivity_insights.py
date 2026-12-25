import polars as pl


def _validate_columns(df: pl.DataFrame, required_columns: set):
    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )


def _clean_activity_data(df: pl.DataFrame) -> pl.DataFrame:
    required_columns = {
        "developer_id",
        "activity_type",
        "duration_seconds",
    }

    _validate_columns(df, required_columns)

    return (
        df.with_columns([
            pl.col("developer_id")
            .cast(pl.String, strict=False)
            .str.strip_chars(),

            pl.col("activity_type")
            .cast(pl.String, strict=False)
            .str.to_lowercase()
            .str.strip_chars(),

            pl.col("duration_seconds")
            .cast(pl.Float64, strict=False),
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


def generate_productivity_insights(
    df: pl.DataFrame,
) -> pl.DataFrame:
    """
    Generate productivity insights and recommendations
    for each developer.
    """

    clean_df = _clean_activity_data(df)

    output_schema = {
        "developer_id": pl.String,
        "total_coding_time": pl.Float64,
        "total_activity_hours": pl.Float64,
        "coding_activity_count": pl.Int64,
        "productivity_level": pl.String,
        "insight": pl.String,
        "recommendation": pl.String,
    }

    if clean_df.is_empty():
        return pl.DataFrame(schema=output_schema)

    summary = (
        clean_df.group_by("developer_id")
        .agg([
            (
                pl.col("duration_seconds")
                .filter(pl.col("activity_type") == "coding")
                .sum()
                .fill_null(0)
                / 3600
            ).alias("total_coding_time"),

            (
                pl.col("duration_seconds").sum() / 3600
            ).alias("total_activity_hours"),

            (
                pl.col("activity_type") == "coding"
            ).sum().alias("coding_activity_count"),
        ])
        .sort("developer_id")
    )

    records = []

    for row in summary.to_dicts():
        coding_hours = row["total_coding_time"]

        if coding_hours >= 6:
            level = "High"
            insight = "Strong coding activity detected."
            recommendation = (
                "Maintain a balanced schedule and take regular breaks."
            )

        elif coding_hours >= 2:
            level = "Medium"
            insight = "Moderate coding activity detected."
            recommendation = (
                "Improve focus time and maintain consistent coding habits."
            )

        else:
            level = "Low"
            insight = "Low coding activity detected."
            recommendation = (
                "Consider increasing focused coding sessions."
            )

        records.append({
            "developer_id": row["developer_id"],
            "total_coding_time": coding_hours,
            "total_activity_hours": row["total_activity_hours"],
            "coding_activity_count": row["coding_activity_count"],
            "productivity_level": level,
            "insight": insight,
            "recommendation": recommendation,
        })

    return pl.DataFrame(records, schema=output_schema)


def compare_developer_productivity(
    df: pl.DataFrame,
) -> pl.DataFrame:
    """
    Compare all developers according to their total coding time.
    Developers without coding activity receive zero coding hours.
    """

    clean_df = _clean_activity_data(df)

    output_schema = {
        "developer_id": pl.String,
        "coding_time_hours": pl.Float64,
    }

    if clean_df.is_empty():
        return pl.DataFrame(schema=output_schema)

    return (
        clean_df.group_by("developer_id")
        .agg(
            (
                pl.col("duration_seconds")
                .filter(pl.col("activity_type") == "coding")
                .sum()
                .fill_null(0.0)
                / 3600
            ).alias("coding_time_hours")
        )
        .sort(
            ["coding_time_hours", "developer_id"],
            descending=[True, False],
        )
    )


def detect_unusual_activity(
    df: pl.DataFrame,
    threshold_seconds: float = 8 * 3600,
) -> pl.DataFrame:
    """
    Detect unusually high developer activity durations.
    Default threshold: 8 hours.
    """

    required_columns = {"developer_id", "duration_seconds"}
    _validate_columns(df, required_columns)

    if threshold_seconds < 0:
        raise ValueError("Threshold cannot be negative.")

    output_schema = {
        "developer_id": pl.String,
        "duration_seconds": pl.Float64,
        "activity_status": pl.String,
    }

    if df.is_empty():
        return pl.DataFrame(schema=output_schema)

    clean_df = (
        df.with_columns([
            pl.col("developer_id")
            .cast(pl.String, strict=False)
            .str.strip_chars(),

            pl.col("duration_seconds")
            .cast(pl.Float64, strict=False),
        ])
        .filter(
            pl.col("developer_id").is_not_null()
            & (pl.col("developer_id") != "")
            & pl.col("duration_seconds").is_not_null()
            & (pl.col("duration_seconds") >= 0)
        )
    )

    return (
        clean_df.with_columns(
            pl.when(
                pl.col("duration_seconds") > threshold_seconds
            )
            .then(pl.lit("Unusually High"))
            .otherwise(pl.lit("Normal"))
            .alias("activity_status")
        )
        .select([
            "developer_id",
            "duration_seconds",
            "activity_status",
        ])
    )