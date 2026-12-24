
import polars as pl


def calculate_total_coding_time(df: pl.DataFrame) -> pl.DataFrame:
    return (
        df.filter(pl.col("activity_type") == "coding")
        .group_by("developer_id")
        .agg(pl.col("duration").sum().alias("total_coding_time"))
    )


def calculate_average_activity_duration(df: pl.DataFrame) -> float:
    if df.is_empty():
        return 0.0

    return float(df.select(pl.col("duration").mean()).item())


def count_coding_activities(df: pl.DataFrame) -> int:
    return df.filter(
        pl.col("activity_type") == "coding"
    ).height


def count_debugging_activities(df: pl.DataFrame) -> int:
    return df.filter(
        pl.col("activity_type") == "debugging"
    ).height


def generate_productivity_summary(df: pl.DataFrame) -> pl.DataFrame:
    return (
        df.group_by("developer_id")
        .agg([
            pl.col("duration")
            .filter(pl.col("activity_type") == "coding")
            .sum()
            .alias("total_coding_time"),

            pl.col("duration")
            .mean()
            .alias("average_activity_duration"),

            (pl.col("activity_type") == "coding")
            .sum()
            .alias("coding_activities"),

            (pl.col("activity_type") == "debugging")
            .sum()
            .alias("debugging_activities")
        ])
    )
