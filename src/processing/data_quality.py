
import polars as pl


def generate_quality_report(df: pl.DataFrame):

    total_records = df.height

    missing_values = {}

    for column in df.columns:
        missing_values[column] = df[column].null_count()

    if df.columns:
        invalid_records = df.select(
            pl.any_horizontal(
                [pl.col(column).is_null() for column in df.columns]
            ).sum()
        ).item()
    else:
        invalid_records = 0

    valid_records = total_records - invalid_records

    duplicate_records = total_records - df.unique().height

    quality_percentage = (
        (valid_records / total_records) * 100
        if total_records > 0 else 0.0
    )

    report = {
        "total_records": total_records,
        "valid_records": valid_records,
        "invalid_records": invalid_records,
        "missing_values": missing_values,
        "duplicate_records": duplicate_records,
        "quality_percentage": round(quality_percentage, 2),
    }

    return report
