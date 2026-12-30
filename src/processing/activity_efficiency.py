
import polars as pl


def generate_activity_efficiency_report(
    df: pl.DataFrame,
) -> pl.DataFrame:
    """
    Analyze developer activity distribution and coding efficiency.
    """

    required_columns = {
        "developer_id",
        "activity_type",
        "duration_seconds",
    }

    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {sorted(missing_columns)}"
        )

    clean_df = (
        df.select([
            pl.col("developer_id")
            .cast(pl.String, strict=False)
            .str.strip_chars()
            .alias("developer_id"),

            pl.col("activity_type")
            .cast(pl.String, strict=False)
            .str.to_lowercase()
            .str.strip_chars()
            .alias("activity_type"),

            pl.col("duration_seconds")
            .cast(pl.Float64, strict=False)
            .alias("duration_seconds"),
        ])
        .filter(
            pl.col("developer_id").is_not_null()
            & (pl.col("developer_id") != "")
            & pl.col("activity_type").is_not_null()
            & pl.col("duration_seconds").is_finite()
            & (pl.col("duration_seconds") >= 0)
            & pl.col("activity_type").is_in([
                "coding",
                "debugging",
                "testing",
            ])
        )
    )

    report = (
        clean_df
        .group_by("developer_id")
        .agg([
            pl.col("duration_seconds")
            .filter(pl.col("activity_type") == "coding")
            .sum()
            .alias("coding_time_seconds"),

            pl.col("duration_seconds")
            .filter(pl.col("activity_type") == "debugging")
            .sum()
            .alias("debugging_time_seconds"),

            pl.col("duration_seconds")
            .filter(pl.col("activity_type") == "testing")
            .sum()
            .alias("testing_time_seconds"),
        ])
        .with_columns(
            (
                pl.col("coding_time_seconds")
                + pl.col("debugging_time_seconds")
                + pl.col("testing_time_seconds")
            ).alias("total_tracked_time_seconds")
        )
        .with_columns(
            pl.when(
                pl.col("total_tracked_time_seconds") > 0
            )
            .then(
                pl.col("coding_time_seconds")
                / pl.col("total_tracked_time_seconds")
                * 100
            )
            .otherwise(0.0)
            .alias("coding_percentage")
        )
        .with_columns(
            pl.when(
                (pl.col("coding_time_seconds") >= pl.col("debugging_time_seconds"))
                & (pl.col("coding_time_seconds") >= pl.col("testing_time_seconds"))
            )
            .then(pl.lit("coding"))
            .when(
                pl.col("debugging_time_seconds") >= pl.col("testing_time_seconds")
            )
            .then(pl.lit("debugging"))
            .otherwise(pl.lit("testing"))
            .alias("most_time_consuming_activity")
        )
        .sort("developer_id")
    )

    return report
