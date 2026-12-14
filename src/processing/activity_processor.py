
import polars as pl


def clean_activity_data(df: pl.DataFrame) -> pl.DataFrame:
    """
    Clean and preprocess CogniStream developer activity data.
    """

    required_columns = [
        "developer_id",
        "event_type",
        "event_timestamp"
    ]

    # Check required columns
    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Standardize text columns
    df = df.with_columns([
        pl.col("developer_id")
        .cast(pl.String)
        .str.strip_chars(),

        pl.col("event_type")
        .cast(pl.String)
        .str.strip_chars()
        .str.to_lowercase()
    ])

    # Convert timestamp into datetime
    df = df.with_columns(
        pl.col("event_timestamp")
        .cast(pl.String)
        .str.to_datetime(strict=False)
    )

    # Remove records with missing required values
    df = df.filter(
        pl.col("developer_id").is_not_null()
        & (pl.col("developer_id") != "")
        & pl.col("event_type").is_not_null()
        & (pl.col("event_type") != "")
        & pl.col("event_timestamp").is_not_null()
    )

    # Remove duplicate activity records
    df = df.unique(
        subset=[
            "developer_id",
            "event_type",
            "event_timestamp"
        ],
        keep="first",
        maintain_order=True
    )

    # Convert duration if the column exists
    if "duration_seconds" in df.columns:
        df = df.with_columns(
            pl.col("duration_seconds")
            .cast(pl.Float64, strict=False)
        )

        # Remove negative durations
        df = df.filter(
            pl.col("duration_seconds").is_null()
            | (pl.col("duration_seconds") >= 0)
        )

    return df


def validate_activity_data(df: pl.DataFrame) -> None:
    """Validate the processed activity dataset."""

    print("\n--- CogniStream Data Validation ---")
    print("Total records:", df.height)
    print("Columns:", df.columns)
    print("Data types:")
    print(df.schema)

    print("\nMissing values:")
    print(df.null_count())

    print("\nDuplicate records:")
    print(df.is_duplicated().sum())

    print("\nValidation completed!")


if __name__ == "__main__":

    # Sample data for testing only
    sample_data = pl.DataFrame({
        "developer_id": [
            "DEV001", "DEV001", "DEV002", "DEV002"
        ],
        "event_type": [
            "CODING", "debugging", "coding", "meeting"
        ],
        "event_timestamp": [
            "2026-12-14 10:00:00",
            "2026-12-14 10:15:00",
            "2026-12-14 10:30:00",
            "2026-12-14 11:00:00"
        ],
        "duration_seconds": [
            900, 300, 1200, 600
        ]
    })

    print("Original data:")
    print(sample_data)

    cleaned_data = clean_activity_data(sample_data)

    print("\nCleaned data:")
    print(cleaned_data)

    validate_activity_data(cleaned_data)

    # Save sample output
    cleaned_data.write_csv(
        "sample_cleaned_activity.csv"
    )

    print("\nSample output saved successfully!")
