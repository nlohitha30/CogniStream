
import polars as pl

from src.processing.activity_processor import clean_activity_data
from src.processing.data_quality import generate_quality_report
from src.processing.activity_duration import generate_duration_report
from src.processing.cognitive_load import generate_cognitive_load_report


def generate_analytics_summary(
    df: pl.DataFrame,
    long_activity_threshold: float = 3600,
    high_load_threshold: float = 70.0
) -> dict:
    """
    Generate a combined developer activity analytics summary.
    """

    # Step 1: Clean activity data
    cleaned_df = clean_activity_data(df)

    # Step 2: Generate data quality report
    quality_report = generate_quality_report(cleaned_df)

    # Step 3: Generate activity duration report
    duration_report = generate_duration_report(
        cleaned_df,
        long_activity_threshold
    )

    # Step 4: Generate cognitive load report
    cognitive_load_report = generate_cognitive_load_report(
        cleaned_df,
        high_load_threshold
    )

    # Step 5: Return combined analytics
    return {
        "cleaned_data": cleaned_df,
        "quality_report": quality_report,
        "duration_report": duration_report,
        "cognitive_load_report": cognitive_load_report,
        "total_cleaned_records": cleaned_df.height
    }
