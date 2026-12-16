
import polars as pl


def generate_quality_report(df: pl.DataFrame):

    report = {
        "total_records": df.height,
        "missing_values": {},
        "duplicate_records": df.height - df.unique().height,
    }

    for column in df.columns:
        report["missing_values"][column] = df[column].null_count()

    return report
