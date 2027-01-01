
import polars as pl


def generate_workload_distribution_report(df: pl.DataFrame) -> dict:
    """
    Generate workload distribution analytics for developers.

    Required columns:
        developer_id
        duration_seconds

    Returns:
        Workload summary and individual developer workload details.
    """

    if not isinstance(df, pl.DataFrame):
        raise TypeError("Input must be a Polars DataFrame")

    required_columns = ["developer_id", "duration_seconds"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing required column: {column}")

    total_records = df.height

    # Remove invalid records
    cleaned_df = df.filter(
        pl.col("developer_id").is_not_null()
        & pl.col("duration_seconds").is_not_null()
        & pl.col("duration_seconds").is_finite()
        & (pl.col("duration_seconds") >= 0)
    )

    valid_records = cleaned_df.height
    invalid_records = total_records - valid_records

    if cleaned_df.is_empty():
        return {
            "total_developers": 0,
            "total_activities": 0,
            "total_working_duration": 0.0,
            "average_workload": 0.0,
            "highest_workload_developer": None,
            "lowest_workload_developer": None,
            "developer_workloads": [],
            "total_records": total_records,
            "valid_records": valid_records,
            "invalid_records": invalid_records,
        }

    # Calculate workload for each developer
    developer_workloads = (
        cleaned_df.group_by("developer_id")
        .agg(
            pl.len().alias("total_activities"),
            pl.col("duration_seconds")
            .sum()
            .alias("total_working_duration"),
            pl.col("duration_seconds")
            .mean()
            .alias("average_activity_duration"),
        )
        .sort(
            "total_working_duration",
            descending=True
        )
    )

    workload_data = developer_workloads.to_dicts()

    total_developers = len(workload_data)
    total_activities = valid_records

    total_working_duration = float(
        cleaned_df["duration_seconds"].sum()
    )

    average_workload = (
        total_working_duration / total_developers
        if total_developers else 0.0
    )

    highest_workload_developer = workload_data[0]
    lowest_workload_developer = min(
        workload_data,
        key=lambda item: item["total_working_duration"]
    )

    return {
        "total_developers": total_developers,
        "total_activities": total_activities,
        "total_working_duration": total_working_duration,
        "average_workload": average_workload,
        "highest_workload_developer": highest_workload_developer,
        "lowest_workload_developer": lowest_workload_developer,
        "developer_workloads": workload_data,
        "total_records": total_records,
        "valid_records": valid_records,
        "invalid_records": invalid_records,
    }
