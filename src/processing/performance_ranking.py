
import polars as pl


def generate_performance_ranking(df: pl.DataFrame) -> pl.DataFrame:
    """
    Rank developers based on total coding time.

    Invalid, negative, NaN and infinite durations are excluded.
    Equal coding times receive equal ranks.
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
        )
    )

    coding_df = clean_df.filter(
        pl.col("activity_type") == "coding"
    )

    ranking = (
        coding_df
        .group_by("developer_id")
        .agg(
            pl.col("duration_seconds")
            .sum()
            .alias("total_coding_time_seconds")
        )
        .with_columns(
            pl.col("total_coding_time_seconds")
            .rank(method="min", descending=True)
            .alias("rank")
        )
        .sort(
            ["rank", "developer_id"]
        )
    )

    return ranking


def get_top_performers(
    df: pl.DataFrame,
    top_n: int = 3,
) -> pl.DataFrame:
    """Return the top N ranked developers."""

    if top_n < 1:
        raise ValueError("top_n must be at least 1.")

    ranking = generate_performance_ranking(df)

    return ranking.filter(
        pl.col("rank") <= top_n
    )
